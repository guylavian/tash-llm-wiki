# Example tfvars, derived from _meta/specs/DEPLOY-INPUTS.md. Copy to <env>.tfvars, fill the
# placeholders, and keep the filled copy out of git. Placeholders are obviously fake so a
# half-filled file fails at plan rather than applying against something real.

aws_account_id = "000000000000"
aws_region     = "il-central-1"
name           = "wikikb"

# --- network (D-15) ---
vpc_mode                    = "existing"
existing_vpc_id             = "vpc-REPLACE"
existing_private_subnet_ids = ["subnet-REPLACE-a", "subnet-REPLACE-b"]
# vpc_mode = "create" # only in accounts whose SCPs permit VPC/subnet creation
# vpc_cidr = "10.42.0.0/16"

# --- egress allowlist (D-16) ---
# Derived from scrape/archives.py + scrape/commoncrawl.py. Widen ONLY in the same PR as the
# upstream change that adds a backend; drill D2 catches drift.
egress_allowed_hosts = [
  "web.archive.org",
  "arquivo.pt",
  "vefsafn.is",
  "index.commoncrawl.org",
  "data.commoncrawl.org",
]

# true is the D-15 contract. Set false only when an organization SCP requires the central
# platform team to create the endpoints; that environment remains red on D-15 until it does.
manage_vpc_endpoints = true

# --- ingress (D-17) ---
# The internal ALB is source-restricted to these. No default exists on purpose.
corp_cidrs = ["10.0.0.0/8"]

# --- cluster ---
kubernetes_version = "1.36"
node_instance_type = "t3.large"
node_count         = 2
node_min_size      = 0
node_max_size      = 3
namespace          = "wikikb"

# AWS-managed control-plane endpoint only; workload ingress remains internal.
cluster_endpoint_public_access       = true
cluster_endpoint_public_access_cidrs = ["203.0.113.10/32"]
