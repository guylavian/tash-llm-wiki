# network — private subnets, VPC endpoints, and a NAT egress allowlist (SPEC-deploy D-15/D-16).

terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.60" }
  }
}

variable "name" { type = string }
variable "vpc_mode" { type = string }
variable "vpc_cidr" { type = string }
variable "existing_vpc_id" { type = string }
variable "existing_private_subnet_ids" { type = list(string) }
variable "egress_allowed_hosts" { type = list(string) }
variable "aws_region" { type = string }
variable "manage_vpc_endpoints" { type = bool }

locals {
  create = var.vpc_mode == "create"
  vpc_id = local.create ? aws_vpc.this[0].id : var.existing_vpc_id
  # Two AZs minimum: EKS refuses a single-AZ control plane, and a single-AZ node group turns
  # one AZ event into a total outage of a service that already cannot scale horizontally (D-4).
  azs                = local.create ? slice(data.aws_availability_zones.available.names, 0, 2) : []
  private_subnet_ids = local.create ? aws_subnet.private[*].id : var.existing_private_subnet_ids
  vpc_cidr           = local.create ? var.vpc_cidr : data.aws_vpc.existing[0].cidr_block
  private_route_table_ids = local.create ? [aws_route_table.private[0].id] : distinct([
    for route_table in data.aws_route_table.existing_private : route_table.id
  ])
}

data "aws_availability_zones" "available" {
  state = "available"
}

data "aws_vpc" "existing" {
  count = local.create ? 0 : 1
  id    = var.existing_vpc_id
}

data "aws_route_table" "existing_private" {
  for_each  = local.create ? toset([]) : toset(var.existing_private_subnet_ids)
  subnet_id = each.value
}

# --- created VPC ------------------------------------------------------------------------------

resource "aws_vpc" "this" {
  count                = local.create ? 1 : 0
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true
  tags                 = { Name = var.name }
}

resource "aws_subnet" "private" {
  count             = local.create ? 2 : 0
  vpc_id            = aws_vpc.this[0].id
  cidr_block        = cidrsubnet(var.vpc_cidr, 4, count.index)
  availability_zone = local.azs[count.index]
  tags = {
    Name                              = "${var.name}-private-${count.index}"
    "kubernetes.io/role/internal-elb" = "1"
  }
}

resource "aws_subnet" "public" {
  count                   = local.create ? 2 : 0
  vpc_id                  = aws_vpc.this[0].id
  cidr_block              = cidrsubnet(var.vpc_cidr, 4, count.index + 8)
  availability_zone       = local.azs[count.index]
  map_public_ip_on_launch = true
  tags                    = { Name = "${var.name}-public-${count.index}" }
}

resource "aws_internet_gateway" "this" {
  count  = local.create ? 1 : 0
  vpc_id = aws_vpc.this[0].id
  tags   = { Name = var.name }
}

resource "aws_eip" "nat" {
  count  = local.create ? 1 : 0
  domain = "vpc"
}

# ONE NAT gateway, not one per AZ. This deployment is a single pod (D-4); paying for
# cross-AZ NAT redundancy would buy availability for a workload that has none by design.
resource "aws_nat_gateway" "this" {
  count         = local.create ? 1 : 0
  allocation_id = aws_eip.nat[0].id
  subnet_id     = aws_subnet.public[0].id
  tags          = { Name = var.name }
  depends_on    = [aws_internet_gateway.this]
}

resource "aws_route_table" "public" {
  count  = local.create ? 1 : 0
  vpc_id = aws_vpc.this[0].id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.this[0].id
  }
}

resource "aws_route_table_association" "public" {
  count          = local.create ? 2 : 0
  subnet_id      = aws_subnet.public[count.index].id
  route_table_id = aws_route_table.public[0].id
}

resource "aws_route_table" "private" {
  count  = local.create ? 1 : 0
  vpc_id = aws_vpc.this[0].id
  route {
    cidr_block     = "0.0.0.0/0"
    nat_gateway_id = aws_nat_gateway.this[0].id
  }
}

resource "aws_route_table_association" "private" {
  count          = local.create ? 2 : 0
  subnet_id      = aws_subnet.private[count.index].id
  route_table_id = aws_route_table.private[0].id
}

# --- VPC endpoints (D-15) ----------------------------------------------------------------------
# ECR + S3 so image pulls never traverse NAT. S3 is in there because ECR layers LIVE in S3 — an
# ECR endpoint without it silently sends every layer download through the NAT gateway, which is
# both the bandwidth bill and a hole in the "egress is only the allowlist" story.

resource "aws_security_group" "endpoints" {
  count       = 1
  name        = "${var.name}-vpce"
  description = "Interface endpoints: HTTPS from the VPC only"
  vpc_id      = local.vpc_id

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = [local.vpc_cidr]
  }
}

resource "aws_vpc_endpoint" "ecr_api" {
  count               = var.manage_vpc_endpoints ? 1 : 0
  vpc_id              = local.vpc_id
  service_name        = "com.amazonaws.${var.aws_region}.ecr.api"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = local.private_subnet_ids
  security_group_ids  = [aws_security_group.endpoints[0].id]
  private_dns_enabled = true
}

resource "aws_vpc_endpoint" "ecr_dkr" {
  count               = var.manage_vpc_endpoints ? 1 : 0
  vpc_id              = local.vpc_id
  service_name        = "com.amazonaws.${var.aws_region}.ecr.dkr"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = local.private_subnet_ids
  security_group_ids  = [aws_security_group.endpoints[0].id]
  private_dns_enabled = true
}

resource "aws_vpc_endpoint" "s3" {
  count             = var.manage_vpc_endpoints ? 1 : 0
  vpc_id            = local.vpc_id
  service_name      = "com.amazonaws.${var.aws_region}.s3"
  vpc_endpoint_type = "Gateway"
  route_table_ids   = local.private_route_table_ids
}

# --- the egress allowlist (D-16) -----------------------------------------------------------------
# A Network Firewall rule group, not a security group: security groups cannot express "this
# hostname" (they are CIDR-only), and the archive backends sit behind CDNs whose address sets
# change without notice. Pinning CIDRs would break the harvester quietly, which is the worst
# possible failure mode for an allowlist — it looks like the archive is down.
#
# The firewall itself is deliberately NOT created here when attaching to an existing VPC: an
# org that already runs a VPC already has an egress control plane, and a second one fighting
# the first is worse than either. In that mode the list is an OUTPUT for the network team.

resource "aws_networkfirewall_rule_group" "egress_allowlist" {
  count    = local.create ? 1 : 0
  capacity = 100
  name     = "${var.name}-egress-allowlist"
  type     = "STATEFUL"

  rule_group {
    rules_source {
      rules_source_list {
        generated_rules_type = "ALLOWLIST"
        target_types         = ["TLS_SNI", "HTTP_HOST"]
        targets              = var.egress_allowed_hosts
      }
    }
  }
}

output "vpc_id" { value = local.vpc_id }
output "private_subnet_ids" { value = local.private_subnet_ids }

output "egress_allowed_hosts" {
  description = "The allowlist. In existing-VPC mode this is what the network team must apply."
  value       = var.egress_allowed_hosts
}

output "ecr_api_endpoint_id" { value = try(aws_vpc_endpoint.ecr_api[0].id, null) }
output "ecr_dkr_endpoint_id" { value = try(aws_vpc_endpoint.ecr_dkr[0].id, null) }
output "s3_endpoint_id" { value = try(aws_vpc_endpoint.s3[0].id, null) }
output "endpoint_security_group_id" { value = aws_security_group.endpoints[0].id }
