# Phase 2 live-cluster verification — stopped at P1

- Session date: 2026-08-09 (Asia/Jerusalem)
- Evidence cutoff: 2026-08-09T00:59:07+0300 (2026-08-08T21:59:07Z)
- Requested scope: preconditions P1–P4, acceptance A1–A4, drills D1–D4
- Result: **STOPPED — P1 failed; no cluster operations or drills were run**
- Scaffold status: **not declared scaffold-live**

## Required-input review

Read before attempting the live preconditions:

- `_meta/specs/SPEC-deploy.md`
- `_meta/specs/DEPLOY-INPUTS.md`
- `_meta/deploy/drills/README.md` and D1–D4 scripts

The previous-session report requested by the runbook was not present in the working tree.
The search also found no `DEPLOY-INPUTS.local.md`, `.tfstate`, or non-example `.tfvars` file.
The tracked `DEPLOY-INPUTS.md` remains a template with `git_branch` marked
`UNRECORDED` and the git push URL, AWS account ID, and corporate CIDRs empty.

Terraform could therefore not supply live names from this checkout:

```console
$ cd _meta/deploy/terraform
$ terraform output -json
{}
```

No cluster name, ECR repository, IRSA role, namespace from applied state, or service push
branch was guessed or substituted. The checked-out Git branch is `factory`, but that is
not treated as the D-10 service-push-branch decision.

## Preconditions

### P1 — AWS identity and EKS reachability: FAIL / hard stop

Timestamp: before 2026-08-09T00:11:36+0300.

```console
$ aws sts get-caller-identity --output json

aws: [ERROR]: Could not connect to the endpoint URL: "https://il-central-1.signin.aws.amazon.com/v1/token"
```

The first P1 assertion did not succeed. Per the runbook's explicit hard stop, the session
ended without running `aws eks update-kubeconfig` or `kubectl get nodes`.

Classification: **operator/session prerequisite**. The configured AWS IAM Identity Center
session could not be used because its token endpoint was unreachable. This is not a chart,
application-code, or Terraform drift finding.

#### AWS CLI authentication retry

At the operator's direction, authentication was retried using AWS CLI v2.34.48. The
configured profiles are `default`, `Workload-Admin-PS-922384915313`, and
`horizon-workload-admin`; no credential values were printed.

The default profile uses the AWS CLI `login_session` flow:

```console
$ aws login

aws: [ERROR]: 46 (AWS_ERROR_SYS_CALL_FAILURE): System call failure.
```

The named workload profile uses IAM Identity Center. Its browserless callback flow could
not bind locally, and the suggested device-code flow could not reach AWS OIDC:

```console
$ aws sso login --profile Workload-Admin-PS-922384915313 --no-browser

aws: [ERROR]: Unable to initialize the OAuth 2.0 authorization callback handler: [Errno 1] Operation not permitted
 You may use --use-device-code to fall back to the device code flow which does not require the callback handler.

$ aws sso login --profile Workload-Admin-PS-922384915313 --no-browser --use-device-code

aws: [ERROR]: Could not connect to the endpoint URL: "https://oidc.il-central-1.amazonaws.com/client/register"
```

Direct STS checks confirmed that neither valid profile had usable cached credentials:

```console
$ aws sts get-caller-identity --profile Workload-Admin-PS-922384915313 --output json

aws: [ERROR]: Could not connect to the endpoint URL: "https://oidc.il-central-1.amazonaws.com/token"

$ aws sts get-caller-identity --profile default --output json

aws: [ERROR]: Could not connect to the endpoint URL: "https://il-central-1.signin.aws.amazon.com/v1/token"
```

The `horizon-workload-admin` profile is additionally malformed: its configured `region`
contains a shell command rather than an AWS region. It was not used as an identity source.
P1 remains failed after the AWS CLI retry.

#### Continuation using the `pki-eks` reference

The operator subsequently authorized building the cluster using
`/Users/guylavian/pki-eks` as the known-good account reference. Its README, runbook,
deployment script, Terraform configuration, applied outputs, and non-secret tfvars
established these target-account facts:

- account `922384915313`, region `il-central-1`;
- account SCPs deny VPC and subnet creation;
- existing spoke VPC `vpc-02263a9ee92b18800`;
- node subnets `subnet-019d747f8271ff77e` and `subnet-097333665916fc994`;
- spoke CIDR `10.2.192.0/22` for internal load-balancer callers;
- EKS 1.36 with STANDARD support;
- public AWS-managed EKS API restricted to the operator CIDR, with private nodes and
  internal workload load balancers;
- node-group minimum zero because account automation scales workloads down after hours;
- EBS CSI uses a dedicated IRSA role, and VPC CNI network-policy enforcement is enabled.

A local ignored `wikikb.tfvars` was prepared from those recorded values. The committed
Terraform was corrected to encode the same account-compatible behavior: existing-VPC
default, EKS 1.36/STANDARD support, source-restricted operator API access, node min/max
sizing compatible with shutdown automation, EBS CSI IRSA, VPC CNI network-policy
enforcement, and explicit namespace/kubeconfig/egress outputs.

Local checks:

```console
$ terraform fmt -check -recursive
# exit 0

$ helm lint ../chart --set image.repository=example.invalid/wikikb --set image.tag=test \
    --set git.branch=factory --set git.url=git@example.invalid:repo.git \
    --set 'ingress.corpCidrs[0]=10.2.192.0/22'
==> Linting ../chart
[INFO] Chart.yaml: icon is recommended

1 chart(s) linted, 0 chart(s) failed

$ PYTHONPATH=_meta python3 _meta/tests/ops_probe.py
------------------------------------------------------------------------------
42/42 passed
```

`terraform validate` could not complete in this managed execution environment because
Terraform provider subprocesses are not permitted to complete their plugin handshake. The
same failure occurs in the proven `pki-eks` checkout, so it is an execution-environment
limit rather than a configuration-specific validation finding.

AWS authentication is now cached far enough to attempt STS itself, but both the regional
and global STS network paths are unavailable from this execution environment:

```console
$ aws sts get-caller-identity --profile Workload-Admin-PS-922384915313 --output json

aws: [ERROR]: Could not connect to the endpoint URL: "https://sts.il-central-1.amazonaws.com/"

$ aws sts get-caller-identity --profile Workload-Admin-PS-922384915313 \
    --endpoint-url https://sts.amazonaws.com --output json

aws: [ERROR]: Could not connect to the endpoint URL: "https://sts.amazonaws.com/"
```

No AWS plan or apply was run. A home-directory search found no llm-wiki Terraform state or
D-apply report outside this checkout either. Because the earlier handoff claims the
infrastructure was already applied, an empty state must not be used for a blind apply:
existing `wikikb` EKS/ECR/IAM resources must first be inventoried and either matched to a
restored state or deliberately imported.

A further operator-requested retry at 2026-08-09T00:27:56+0300 produced the same regional
STS connection failure. No inventory or mutation followed it.

#### Operator-supplied AWS CLI inventory

The operator then ran the read-only inventory from a terminal with AWS endpoint access and
provided its verbatim results:

```console
$ export AWS_PROFILE=Workload-Admin-PS-922384915313
$ aws sts get-caller-identity
{
    "UserId": "AROA5NQTM3NYXA6GQC4CT:GLavian15@horizon285.com",
    "Account": "922384915313",
    "Arn": "arn:aws:sts::922384915313:assumed-role/AWSReservedSSO_Workload-Admin-PS_3421063ffd5a854d/GLavian15@horizon285.com"
}

$ aws eks list-clusters --region il-central-1
{
    "clusters": []
}

$ aws ecr describe-repositories --region il-central-1 \
    --query 'repositories[].{name:repositoryName,url:repositoryUri}'
[
    {
        "name": "ollama",
        "url": "922384915313.dkr.ecr.il-central-1.amazonaws.com/ollama"
    }
]

$ aws iam list-roles --query 'Roles[?starts_with(RoleName, `wikikb`)].RoleName'
[]
```

Result: the account identity is correct and there is no existing EKS cluster, `wikikb` ECR
repository, or `wikikb*` IAM role to reconcile. The absent llm-wiki state represents a
fresh deployment rather than orphaned resources for those resource classes. Terraform may
proceed to validate and plan; apply still requires plan review.

#### First fresh-deployment plan: REJECTED before apply

The operator ran `terraform init`, `terraform validate`, and a saved plan. Validation passed
and the plan was purely additive:

```console
Success! The configuration is valid.

Plan: 17 to add, 0 to change, 0 to destroy.
```

The plan correctly targeted account-derived inputs: cluster `wikikb`, EKS 1.36 STANDARD,
two `t3.large` nodes with min/desired/max `0/2/3`, the two recorded spoke subnets, operator
API CIDR `46.117.254.87/32`, ECR `wikikb`, EBS CSI IRSA, VPC CNI network-policy enforcement,
and no destructive actions.

It was nevertheless rejected before apply because the VPC endpoint inventory contained
only two central Gateway Load Balancer endpoints:

```console
[
    [
        "com.amazonaws.vpce.il-central-1.vpce-svc-097b9b80cda8975a8",
        "GatewayLoadBalancer",
        "available"
    ],
    [
        "com.amazonaws.vpce.il-central-1.vpce-svc-0a60c3a7873797006",
        "GatewayLoadBalancer",
        "available"
    ]
]
```

There was no ECR API endpoint, ECR Docker endpoint, or S3 gateway endpoint. Because
existing-VPC mode previously skipped all three, applying that plan would violate D-15 and
send image pulls through the central egress path. Review also found that a fresh cluster
would lack the requested `gp3` StorageClass and the AWS Load Balancer Controller needed to
realize the chart's internal ALB.

Corrections made after rejecting the plan:

- existing-VPC mode now creates ECR API/Docker interface endpoints plus an S3 gateway
  endpoint, deriving the VPC CIDR and subnet route tables from AWS rather than guessing;
- the chart now owns an encrypted `gp3` EBS CSI StorageClass with
  `WaitForFirstConsumer`;
- Terraform now creates the ALB controller's narrowly scoped IRSA role using the exact
  module/version proven by `pki-eks`;
- `_meta/deploy/bootstrap-cluster.sh` installs the proven AWS Load Balancer Controller
  3.5.0 only after verifying the Terraform-resolved account, cluster, VPC, and role;
- the Ingress names the central subnet IDs explicitly because this workload cannot tag the
  centrally owned subnets for ALB auto-discovery.

The rejected `/tmp/wikikb.tfplan` must not be applied. A new init/validate/plan is required.

#### Replacement fresh-deployment plan: APPROVED

After reinitializing the new ALB IRSA module and using the ignored `wikikb.tfvars`, the
replacement saved plan's compact action list contained only `read` and `create` actions.
There were no update, replacement, or destroy actions. In addition to the EKS/ECR/IAM
resources from the first plan, it now includes:

```console
create module.alb_controller_irsa.aws_iam_policy.load_balancer_controller[0]
create module.alb_controller_irsa.aws_iam_role.this[0]
create module.alb_controller_irsa.aws_iam_role_policy_attachment.load_balancer_controller[0]
create module.network.aws_security_group.endpoints[0]
create module.network.aws_vpc_endpoint.ecr_api[0]
create module.network.aws_vpc_endpoint.ecr_dkr[0]
create module.network.aws_vpc_endpoint.s3[0]
```

Result: **approved to apply the saved replacement `/tmp/wikikb.tfplan`**. This approval is
for that immutable saved plan only; regenerating it requires another action review.

#### Replacement-plan apply: PARTIAL / D-15 platform block

The saved plan was applied. AWS created and Terraform recorded the EKS cluster, managed
node group, ECR repository/lifecycle, EBS CSI and VPC CNI addons, OIDC provider, workload
and controller IAM roles/policies, and the endpoint security group. The three endpoint
creates each failed with the same explicit organization SCP denial:

```console
Error: creating EC2 VPC Endpoint (com.amazonaws.il-central-1.ecr.api):
api error UnauthorizedOperation: ... is not authorized to perform:
ec2:CreateVpcEndpoint ... with an explicit deny in a service control policy:
arn:aws:organizations::941377150311:policy/o-1vexp54m1t/service_control_policy/p-uya91w09

Error: creating EC2 VPC Endpoint (com.amazonaws.il-central-1.ecr.dkr):
api error UnauthorizedOperation: ... explicit deny in ... p-uya91w09

Error: creating EC2 VPC Endpoint (com.amazonaws.il-central-1.s3):
api error UnauthorizedOperation: ... explicit deny in ... p-uya91w09
```

Classification: **platform/SCP**, not transient IAM and not application code. D-15 remains
**FAIL**: the ECR API, ECR Docker, and S3 endpoints do not exist. The requirement is not
waived and central GWLB egress is not relabeled as an endpoint.

Recovery configuration sets `manage_vpc_endpoints = false` only in the ignored governed-
account tfvars. Terraform retains the successfully created endpoint security group and
outputs it for the central platform team; endpoint IDs remain null. The default and example
remain `true`, so an unconstrained environment still enforces D-15 by construction. A fresh
plan is required to prove the partial state is otherwise converged before continuing P1.

The reconciliation plan refreshed every created resource and proposed no real
infrastructure action. It only persists explicit null endpoint IDs and the handoff security
group:

```console
Changes to Outputs:
  + vpc_endpoint_ids               = {
      + ecr_api = null
      + ecr_dkr = null
      + s3      = null
    }
  + vpc_endpoint_security_group_id = "sg-02a5516df3f9cf181"

You can apply this plan to save these new output values to the Terraform state, without changing any real infrastructure.
```

### P1 — AWS identity and EKS reachability: PASS after cluster construction

The operator updated kubeconfig from the Terraform-resolved cluster name. Both managed
nodes were Ready, one in each recorded subnet/AZ, on EKS 1.36.2:

```console
$ aws eks update-kubeconfig --region il-central-1 --name wikikb
Updated context arn:aws:eks:il-central-1:922384915313:cluster/wikikb in /Users/guylavian/.kube/config

$ kubectl get nodes -o wide
NAME                                            STATUS   ROLES    AGE     VERSION
ip-10-2-193-60.il-central-1.compute.internal    Ready    <none>   7m55s   v1.36.2-eks-254016e
ip-10-2-194-196.il-central-1.compute.internal   Ready    <none>   7m55s   v1.36.2-eks-254016e
```

Kube-system posture at P1: two `aws-node` pods 2/2, two CoreDNS pods 1/1, two EBS CSI
controllers 6/6, two EBS CSI node pods 3/3, and two kube-proxy pods 1/1; all Running with
zero restarts.

The account-checked cluster bootstrap then installed AWS Load Balancer Controller 3.5.0.
Its deployment and both replicas were healthy:

```console
$ kubectl -n kube-system get deployment,pods -l app.kubernetes.io/name=aws-load-balancer-controller
NAME                                           READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/aws-load-balancer-controller   2/2     2            2           44s

NAME                                                READY   STATUS    RESTARTS   AGE
pod/aws-load-balancer-controller-5db7785884-7b82x   1/1     Running   0          44s
pod/aws-load-balancer-controller-5db7785884-dw25g   1/1     Running   0          44s
```

### P2 — ArgoCD Synced/Healthy: NOT RUN

Blocked by P1. The workstation also does not currently have the `argocd` CLI installed:

```console
$ argocd version --client --short
zsh: command not found: argocd
```

No sync was attempted.

### P3 — operator-managed Secrets: NOT RUN

Blocked by P1. Secret existence was not queried, so the P3 missing-secret stop condition
was not reached and no secret values or key material were generated or inspected.

### P4 — deploy-key branch scope: NOT RUN

Blocked by P1. The A3 round-trip that proves this condition was not attempted.

## Acceptance and drill matrix

| Check | Result | Reason |
|---|---|---|
| A1 liveness/page count/domains | NOT RUN | P1 hard stop |
| A2 static-auth posture | NOT RUN | P1 hard stop |
| A3 gitsync round-trip | NOT RUN | P1 hard stop |
| A4 debug-pod egress | NOT RUN | P1 hard stop |
| D1 kill-pod mid-chain | NOT RUN | P1 hard stop |
| D2 egress allowlist + SSRF guard | NOT RUN | P1 hard stop |
| D3 PVC loss | NOT RUN | P1 hard stop; no destructive action taken |
| D4 push rejection | NOT RUN | P1 hard stop; remote branch not advanced |

No recovery timings, remote content commits, or live pod restart counts exist for this
attempt because no cluster workload was reached or mutated.

## Operator action before re-fire

1. From a terminal with outbound access to the AWS sign-in and OIDC endpoints, run
   `aws sso login --profile Workload-Admin-PS-922384915313 --use-device-code`, then verify
   `aws sts get-caller-identity --profile Workload-Admin-PS-922384915313`. Alternatively,
   restore the default `aws login` session. Do not continue until STS succeeds.
2. Restore the applied Terraform state and the filled, ignored
   `DEPLOY-INPUTS.local.md` (or provide their actual locations). This is required to resolve
   the cluster, namespace, ECR repository, AWS account, corporate CIDRs, git push URL, and
   service content branch without guessing.
3. Make the previous D-apply session report available.
4. Install/authenticate the ArgoCD CLI, or record an approved equivalent for checking and
   synchronizing the Application.
5. Re-run from P1. Only if P3 then reports a missing Secret should the operator create the
   two named Secrets using the runbook templates and re-fire again.

## Phase 3 (Bedrock) cluster gaps

The current Phase 2 scaffold intentionally lacks all of the following:

- a Bedrock VPC endpoint/private network path;
- Bedrock permissions on the pod's IRSA role (the role grants only ECR image-pull actions);
- a deployed runtime path and configuration that invoke Bedrock;
- evidence that the intended model/region is enabled and reachable from this cluster.

Those are Phase 3 additions. They must not be inferred from this stopped Phase 2 run.
