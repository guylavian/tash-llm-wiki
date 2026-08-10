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
  manage_vpc_endpoints        = var.manage_vpc_endpoints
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
  node_min_size      = var.node_min_size
  node_max_size      = var.node_max_size

  cluster_endpoint_public_access       = var.cluster_endpoint_public_access
  cluster_endpoint_public_access_cidrs = var.cluster_endpoint_public_access_cidrs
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

# The fresh cluster has no controller capable of realizing the chart's internal ALB Ingress.
# Reuse the same maintained IRSA policy module and controller line proven by pki-eks; the Helm
# release is installed after kubeconfig is live by _meta/deploy/bootstrap-cluster.sh.
module "alb_controller_irsa" {
  source  = "terraform-aws-modules/iam/aws//modules/iam-role-for-service-accounts-eks"
  version = "5.60.0"

  role_name                              = "${var.name}-alb-controller"
  attach_load_balancer_controller_policy = true

  oidc_providers = {
    main = {
      provider_arn               = module.eks.oidc_provider_arn
      namespace_service_accounts = ["kube-system:aws-load-balancer-controller"]
    }
  }
}

output "cluster_name" {
  value = module.eks.cluster_name
}

output "aws_account_id" {
  value = var.aws_account_id
}

output "aws_region" {
  value = var.aws_region
}

output "vpc_id" {
  value = module.network.vpc_id
}

output "namespace" {
  value = var.namespace
}

output "kubeconfig_command" {
  value = "aws eks update-kubeconfig --region ${var.aws_region} --name ${module.eks.cluster_name}"
}

output "ecr_repository_url" {
  value = module.ecr.repository_url
}

output "irsa_role_arn" {
  description = "Annotate the chart's ServiceAccount with this."
  value       = module.iam.role_arn
}

output "alb_controller_role_arn" {
  value = module.alb_controller_irsa.iam_role_arn
}

output "private_subnet_ids" {
  value = module.network.private_subnet_ids
}

output "alb_source_cidrs" {
  description = "Passed to the chart as ingress.corpCidrs — the ALB is internal AND source-restricted (D-17)."
  value       = var.corp_cidrs
}

output "egress_allowed_hosts" {
  description = "In existing-VPC mode, the central network team must enforce this list."
  value       = module.network.egress_allowed_hosts
}

output "vpc_endpoint_ids" {
  value = {
    ecr_api = module.network.ecr_api_endpoint_id
    ecr_dkr = module.network.ecr_dkr_endpoint_id
    s3      = module.network.s3_endpoint_id
  }
}

output "vpc_endpoint_security_group_id" {
  description = "Platform-team handoff SG when an SCP prevents this stack from creating D-15 endpoints."
  value       = module.network.endpoint_security_group_id
}
