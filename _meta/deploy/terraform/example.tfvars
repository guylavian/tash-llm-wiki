# Example tfvars, derived from _meta/specs/DEPLOY-INPUTS.md. Copy to <env>.tfvars, fill the
# placeholders, and keep the filled copy out of git. Placeholders are obviously fake so a
# half-filled file fails at plan rather than applying against something real.

aws_account_id = "000000000000"
aws_region     = "il-central-1"
name           = "wikikb"

# --- network (D-15) ---
vpc_mode = "create"
vpc_cidr = "10.42.0.0/16"
# vpc_mode = "existing"
# existing_vpc_id             = "vpc-REPLACE"
# existing_private_subnet_ids = ["subnet-REPLACE-a", "subnet-REPLACE-b"]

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

# --- ingress (D-17) ---
# The internal ALB is source-restricted to these. No default exists on purpose.
corp_cidrs = ["10.0.0.0/8"]

# --- cluster ---
kubernetes_version = "1.31"
node_instance_type = "m6i.large"
node_count         = 2
namespace          = "wikikb"
