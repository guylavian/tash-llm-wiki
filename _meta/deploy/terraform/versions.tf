terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.60"
    }
  }
}

provider "aws" {
  region = var.aws_region

  # The account is asserted, not assumed. `terraform apply` against the wrong account is the
  # one mistake in this file with no undo, and a plan that silently targets whatever the
  # ambient credentials point at is how that happens.
  allowed_account_ids = [var.aws_account_id]

  default_tags {
    tags = {
      Project   = "llm-wiki"
      ManagedBy = "terraform"
      Spec      = "SPEC-deploy"
    }
  }
}
