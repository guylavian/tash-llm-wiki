#!/usr/bin/env bash
# Install the cluster-scoped controller needed by the wikikb chart after Terraform apply.
# The version and IRSA pattern are the ones proven on EKS 1.36 by the local pki-eks stack.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
tf_dir="$here/terraform"
profile="${AWS_PROFILE:-Workload-Admin-PS-922384915313}"

expected_account="$(terraform -chdir="$tf_dir" output -raw aws_account_id)"
region="$(terraform -chdir="$tf_dir" output -raw aws_region)"
cluster="$(terraform -chdir="$tf_dir" output -raw cluster_name)"
vpc_id="$(terraform -chdir="$tf_dir" output -raw vpc_id)"
role_arn="$(terraform -chdir="$tf_dir" output -raw alb_controller_role_arn)"

actual_account="$(aws sts get-caller-identity --profile "$profile" --query Account --output text)"
if [[ "$actual_account" != "$expected_account" ]]; then
  echo "refusing: AWS profile resolves to account $actual_account, expected $expected_account" >&2
  exit 2
fi

aws eks update-kubeconfig --profile "$profile" --region "$region" --name "$cluster"
kubectl get nodes

helm repo add eks https://aws.github.io/eks-charts --force-update
helm upgrade --install aws-load-balancer-controller eks/aws-load-balancer-controller \
  --version 3.5.0 \
  --namespace kube-system \
  --set "clusterName=$cluster" \
  --set "region=$region" \
  --set "vpcId=$vpc_id" \
  --set serviceAccount.create=true \
  --set serviceAccount.name=aws-load-balancer-controller \
  --set "serviceAccount.annotations.eks\\.amazonaws\\.com/role-arn=$role_arn" \
  --wait --timeout 10m

kubectl -n kube-system rollout status deployment/aws-load-balancer-controller --timeout=5m
