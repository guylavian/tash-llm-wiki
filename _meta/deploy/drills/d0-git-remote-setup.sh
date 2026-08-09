#!/usr/bin/env bash
# D0 — stand up the in-cluster git remote and seed it from the local branch.
#
# The prerequisite for D1/D3/D4 when the service's push branch has not been published: the pod's
# first boot step is `git clone`, so a reachable remote must exist. This creates one inside the
# namespace and loads it from a `git bundle` carried in by hand, so nothing leaves the machine.
#
# Idempotent: re-running re-seeds the bare repo from the current local branch.
#
#   ./d0-git-remote-setup.sh [branch]        # branch defaults to the D-10 value in the chart
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo="$(cd "$here/../../.." && pwd)"
tf="$here/../terraform"
NS="${NS:-wikikb}"
BRANCH="${1:-$(awk '/^  branch:/{gsub(/[",]/,"",$2); print $2; exit}' "$here/../chart/values.yaml")}"

[ -n "$BRANCH" ] || { echo "no branch given and none found in chart/values.yaml" >&2; exit 2; }
git -C "$repo" rev-parse --verify "$BRANCH" >/dev/null 2>&1 \
  || { echo "local branch '$BRANCH' does not exist" >&2; exit 2; }

# The fixture reuses the SERVICE's own image (it already contains git, and it pulls through the
# ECR VPC endpoint so this needs no internet egress). Take the tag from the deployed service
# rather than from the local HEAD: a commit does not imply a pushed image, and deriving the tag
# from `git rev-parse` produced an ImagePullBackOff on a tag that had never been built.
IMAGE="${IMAGE:-$(kubectl -n "$NS" get deploy wikikb -o jsonpath='{.spec.template.spec.containers[0].image}' 2>/dev/null)}"
if [ -z "$IMAGE" ]; then
  repo_url="$(terraform -chdir="$tf" output -raw ecr_repository_url)"
  tag="$(aws ecr describe-images --repository-name "${repo_url##*/}" --region "$(terraform -chdir="$tf" output -raw aws_region)" \
          --query 'sort_by(imageDetails,&imagePushedAt)[-1].imageTags[0]' --output text 2>/dev/null)"
  [ -n "$tag" ] && [ "$tag" != "None" ] || { echo "no image in ECR to run the fixture with" >&2; exit 2; }
  IMAGE="$repo_url:$tag"
fi
echo "== fixture image: $IMAGE"
echo "== seeding branch: $BRANCH"

# 1. the fixture. Image substituted here rather than templated into the manifest, so the manifest
#    stays readable and diffable as plain YAML.
sed "s#IMAGE_PLACEHOLDER#${IMAGE}#" "$here/git-remote.yaml" | kubectl -n "$NS" apply -f -
kubectl -n "$NS" rollout status deploy/git-remote --timeout=300s

POD="$(kubectl -n "$NS" get pod -l app=git-remote -o jsonpath='{.items[0].metadata.name}')"

# 2. a bundle is the whole branch in one file — no network, no partial clone, and it carries the
#    real history so the drills exercise real objects rather than a synthetic commit.
BUNDLE="$(mktemp -t factory-bundle-XXXX)"
git -C "$repo" bundle create "$BUNDLE" "$BRANCH" >/dev/null
echo "== bundle: $(du -h "$BUNDLE" | cut -f1)"

kubectl -n "$NS" cp "$BUNDLE" "$NS/$POD:/srv/seed.bundle"
rm -f "$BUNDLE"

# 3. clone the bundle into a bare repo the daemon will export. --bare so it can be pushed to;
#    the branch is renamed to its real name because a bundle clone lands on the bundle's HEAD.
kubectl -n "$NS" exec "$POD" -- sh -ec "
  rm -rf /srv/vault.git
  git clone --bare --branch '$BRANCH' /srv/seed.bundle /srv/vault.git
  git -C /srv/vault.git symbolic-ref HEAD refs/heads/'$BRANCH'
  git -C /srv/vault.git config core.sharedRepository group
  touch /srv/vault.git/git-daemon-export-ok
  echo '--- refs:'; git -C /srv/vault.git show-ref | head
"

URL="git://git-remote.${NS}.svc.cluster.local/vault.git"
cat <<EOF

== READY
Point the chart at the fixture and restart the service:

  helm upgrade wikikb $here/../chart -n $NS --reuse-values \\
    --set git.url=$URL

The D-10 decision in values.yaml is unchanged ($BRANCH) — only the REMOTE moves. When the branch
is published for real, drop --set git.url and the service goes back to the real remote.

Clean up when the drills are done:
  kubectl -n $NS delete -f $here/git-remote.yaml
EOF
