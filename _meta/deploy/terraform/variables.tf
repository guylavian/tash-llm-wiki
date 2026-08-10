# Inputs. Every one of these is a value only the operator can supply — see
# _meta/specs/DEPLOY-INPUTS.md. Nothing here has a default that could be wrong in a way you
# would not notice: the region and the instance type do, because a wrong one fails loudly at
# apply; the account, CIDRs and branch do not, because a wrong one succeeds quietly.

variable "aws_account_id" {
  description = "Target AWS account. Asserted by the provider — no ambient-credential surprises."
  type        = string
}

variable "aws_region" {
  description = "Target region."
  type        = string
  default     = "il-central-1"
}

variable "name" {
  description = "Name prefix for every resource."
  type        = string
  default     = "wikikb"
}

# --- network (D-15) --------------------------------------------------------------------------

variable "vpc_mode" {
  description = "create = build a VPC; existing = attach to one the org already runs."
  type        = string
  default     = "existing"

  validation {
    condition     = contains(["create", "existing"], var.vpc_mode)
    error_message = "vpc_mode must be \"create\" or \"existing\"."
  }
}

variable "existing_vpc_id" {
  description = "Required when vpc_mode = existing."
  type        = string
  default     = ""
}

variable "existing_private_subnet_ids" {
  description = "Required when vpc_mode = existing; at least two AZs (EKS requirement)."
  type        = list(string)
  default     = []
}

variable "vpc_cidr" {
  description = "CIDR for the created VPC (vpc_mode = create)."
  type        = string
  default     = "10.42.0.0/16"
}

# --- egress allowlist (D-16) -----------------------------------------------------------------

variable "egress_allowed_hosts" {
  description = <<-EOT
    The ONLY hosts this deployment may reach on the internet. Derived from the harvester's own
    backend list (scrape/archives.py + scrape/commoncrawl.py) — not invented here, and not
    widened without the upstream change that needs it. Drill D2 is what catches drift between
    this list and what the code actually contacts.
  EOT
  type        = list(string)
  default = [
    "web.archive.org",
    "arquivo.pt",
    "vefsafn.is",
    "index.commoncrawl.org",
    "data.commoncrawl.org",
  ]
}

variable "manage_vpc_endpoints" {
  description = <<-EOT
    Whether this stack creates the D-15 ECR API/Docker and S3 endpoints. Keep true unless an
    organization SCP reserves ec2:CreateVpcEndpoint for the central platform team. Setting
    false does not satisfy D-15: Terraform retains the endpoint security group as a handoff
    asset and reports null endpoint IDs until the platform team provisions them.
  EOT
  type        = bool
  default     = true
}

# --- ingress (D-17) ---------------------------------------------------------------------------

variable "corp_cidrs" {
  description = <<-EOT
    Source CIDRs allowed to reach the INTERNAL ALB. No default: an empty or wrong value here
    either locks out the operator (loud, fine) or admits the whole VPC (silent, not fine).
  EOT
  type        = list(string)
}

# --- cluster ----------------------------------------------------------------------------------

variable "kubernetes_version" {
  type    = string
  default = "1.36"
}

variable "node_instance_type" {
  type    = string
  default = "m6i.large"
}

variable "node_count" {
  description = "Nodes in the single node group. This is NOT the replica count — see D-4."
  type        = number
  default     = 2
}

variable "node_min_size" {
  description = "Minimum managed-node-group size. Zero permits the account's nightly after-hours shutdown automation."
  type        = number
  default     = 0
}

variable "node_max_size" {
  description = "Maximum managed-node-group size; this is operational headroom, not application replica count."
  type        = number
  default     = 3
}

variable "cluster_endpoint_public_access" {
  description = "Expose the AWS-managed EKS API endpoint so the operator can run kubectl; workload ingress remains internal."
  type        = bool
  default     = true
}

variable "cluster_endpoint_public_access_cidrs" {
  description = "Operator CIDRs allowed to reach the public EKS API endpoint. Required and non-empty when public access is enabled."
  type        = list(string)

  validation {
    condition     = length(var.cluster_endpoint_public_access_cidrs) > 0 && !contains(var.cluster_endpoint_public_access_cidrs, "0.0.0.0/0")
    error_message = "cluster_endpoint_public_access_cidrs must be non-empty and must not expose the EKS API to 0.0.0.0/0."
  }
}

variable "namespace" {
  description = "Kubernetes namespace; also scopes the IRSA trust policy."
  type        = string
  default     = "wikikb"
}

variable "service_account_name" {
  type    = string
  default = "wikikb"
}
