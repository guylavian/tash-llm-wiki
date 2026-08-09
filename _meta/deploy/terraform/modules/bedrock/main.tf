# bedrock — the model layer's IAM and network additions (SPEC-llm L-15/L-16).
#
# ADDITIVE ONLY, by design. Every resource here is NEW: a policy, an attachment onto the
# existing IRSA role, and a VPC endpoint. Attaching via a separate
# aws_iam_role_policy_attachment rather than editing the role inline is what keeps the plan
# create-only — an inline policy edit would show as a `change` on the role and fall outside the
# auto-apply gate.
#
# NOTE: this module is not wired into the root module yet. The SCP denies bedrock:InvokeModel
# (p-eo8v6y7a), so granting IAM permission today would produce a role that still cannot invoke
# and an audit trail suggesting otherwise. Wire it in the same change that lands the exception.

terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.60" }
  }
}

variable "name" { type = string }
variable "aws_region" {
  type = string

  # Pinned, not merely defaulted. Residency is the constraint the whole model layer is shaped
  # around (SPEC-llm L-3): no cross-region inference profiles, model ARNs region-qualified. A
  # module that accepts any region lets one tfvars line move inference out of the country, and
  # nothing downstream would notice — the ARNs would simply be built for somewhere else.
  validation {
    condition     = var.aws_region == "il-central-1"
    error_message = "Bedrock is pinned to il-central-1 for data residency (SPEC-llm L-3)."
  }
}
variable "irsa_role_name" { type = string }
variable "vpc_id" { type = string }
variable "private_subnet_ids" { type = list(string) }
variable "vpc_cidr" { type = string }

# The two model ARNs, region-qualified. NO inference profile ARNs: a profile routes inference to
# another region, which is the residency line this deployment must not cross (L-3).
locals {
  model_arns = [
    "arn:aws:bedrock:${var.aws_region}::foundation-model/anthropic.claude-haiku-4-5-20251001-v1:0",
    "arn:aws:bedrock:${var.aws_region}::foundation-model/amazon.nova-pro-v1:0",
  ]
}

data "aws_iam_policy_document" "bedrock" {
  statement {
    sid       = "InvokeTheTwoTierModels"
    actions   = ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]
    resources = local.model_arns
  }

  statement {
    sid = "BatchInference"
    actions = [
      "bedrock:CreateModelInvocationJob",
      "bedrock:GetModelInvocationJob",
      "bedrock:ListModelInvocationJobs",
      "bedrock:StopModelInvocationJob",
    ]
    resources = local.model_arns
  }
}

resource "aws_iam_policy" "bedrock" {
  name        = "${var.name}-bedrock-invoke"
  description = "Invoke + batch on the two in-region tier models (SPEC-llm L-1)"
  policy      = data.aws_iam_policy_document.bedrock.json
}

resource "aws_iam_role_policy_attachment" "bedrock" {
  role       = var.irsa_role_name
  policy_arn = aws_iam_policy.bedrock.arn
}

# Keeps model traffic off the NAT gateway and inside the VPC — the same argument as the ECR
# endpoints, and the reason the egress allowlist (D-16) does not need a Bedrock entry.
resource "aws_security_group" "bedrock_endpoint" {
  name        = "${var.name}-bedrock-vpce"
  description = "Bedrock runtime endpoint: HTTPS from the VPC only"
  vpc_id      = var.vpc_id

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = [var.vpc_cidr]
  }
}

resource "aws_vpc_endpoint" "bedrock_runtime" {
  vpc_id              = var.vpc_id
  service_name        = "com.amazonaws.${var.aws_region}.bedrock-runtime"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = var.private_subnet_ids
  security_group_ids  = [aws_security_group.bedrock_endpoint.id]
  private_dns_enabled = true
}

output "policy_arn" { value = aws_iam_policy.bedrock.arn }
output "endpoint_id" { value = aws_vpc_endpoint.bedrock_runtime.id }
