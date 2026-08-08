# Root module — four thin modules, no logic beyond wiring. Anything that needed a decision
# was made in SPEC-deploy and is probed in Python; HCL here only expresses the result.

module "network" {
  source = "./modules/network"

  name                        = var.name
  vpc_mode                    = var.vpc_mode
  vpc_cidr                    = var.vpc_cidr
  existing_vpc_id             = var.existing_vpc_id
  existing_private_subnet_ids = var.existing_private_subnet_ids
  egress_allowed_hosts        = var.egress_allowed_hosts
  aws_region                  = var.aws_region
}

module "ecr" {
  source = "./modules/ecr"
  name   = var.name
}

module "eks" {
  source = "./modules/eks"

  name               = var.name
  kubernetes_version = var.kubernetes_version
  private_subnet_ids = module.network.private_subnet_ids
  vpc_id             = module.network.vpc_id
  node_instance_type = var.node_instance_type
  node_count         = var.node_count
}

module "iam" {
  source = "./modules/iam"

  name                 = var.name
  oidc_provider_arn    = module.eks.oidc_provider_arn
  oidc_provider_url    = module.eks.oidc_provider_url
  namespace            = var.namespace
  service_account_name = var.service_account_name
  ecr_repository_arn   = module.ecr.repository_arn
}

output "cluster_name" {
  value = module.eks.cluster_name
}

output "ecr_repository_url" {
  value = module.ecr.repository_url
}

output "irsa_role_arn" {
  description = "Annotate the chart's ServiceAccount with this."
  value       = module.iam.role_arn
}

output "private_subnet_ids" {
  value = module.network.private_subnet_ids
}

output "alb_source_cidrs" {
  description = "Passed to the chart as ingress.corpCidrs — the ALB is internal AND source-restricted (D-17)."
  value       = var.corp_cidrs
}
