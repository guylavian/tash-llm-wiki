# iam — the pod's identity (IRSA), scoped to the minimum that actually gets used.
#
# The service reads its image from ECR and writes to git over SSH. It does not read S3, does
# not call Bedrock, and does not touch any other AWS API — so the role grants ECR pull and
# nothing else. Every additional permission here would be one nobody could later prove was
# unnecessary.

terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.60" }
  }
}

variable "name" { type = string }
variable "oidc_provider_arn" { type = string }
variable "oidc_provider_url" { type = string }
variable "namespace" { type = string }
variable "service_account_name" { type = string }
variable "ecr_repository_arn" { type = string }

data "aws_iam_policy_document" "assume" {
  statement {
    actions = ["sts:AssumeRoleWithWebIdentity"]

    principals {
      type        = "Federated"
      identifiers = [var.oidc_provider_arn]
    }

    # Pinned to the exact namespace/serviceaccount pair. A wildcard here would let ANY pod in
    # the cluster assume this role, which is the standard IRSA footgun.
    condition {
      test     = "StringEquals"
      variable = "${var.oidc_provider_url}:sub"
      values   = ["system:serviceaccount:${var.namespace}:${var.service_account_name}"]
    }

    condition {
      test     = "StringEquals"
      variable = "${var.oidc_provider_url}:aud"
      values   = ["sts.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "this" {
  name               = "${var.name}-irsa"
  assume_role_policy = data.aws_iam_policy_document.assume.json
}

data "aws_iam_policy_document" "ecr_pull" {
  statement {
    actions   = ["ecr:GetAuthorizationToken"]
    resources = ["*"] # this action does not accept a resource scope
  }
  statement {
    actions = [
      "ecr:BatchGetImage",
      "ecr:GetDownloadUrlForLayer",
      "ecr:BatchCheckLayerAvailability",
    ]
    resources = [var.ecr_repository_arn]
  }
}

resource "aws_iam_role_policy" "ecr_pull" {
  role   = aws_iam_role.this.id
  policy = data.aws_iam_policy_document.ecr_pull.json
}

output "role_arn" { value = aws_iam_role.this.arn }
