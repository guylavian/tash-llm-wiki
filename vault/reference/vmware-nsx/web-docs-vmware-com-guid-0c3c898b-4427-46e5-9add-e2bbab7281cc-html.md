---
title: "Tenancy"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-0c3c898b-4427-46e5-9add-e2bbab7281cc-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-0C3C898B-4427-46E5-9ADD-E2BBAB7281CC.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "This feature allows AKO to map each kubernetes / OpenShift cluster uniquely to a tenant in NSX Advanced Load Balancer. To enable this feature, set the field `ControllerSettings.tenantsPerCluster` to `true`. Avi non admin tenants primarily operate in 2 modes: 1. Provider context 2"
---

# Tenancy

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-0C3C898B-4427-46E5-9ADD-E2BBAB7281CC.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-0C3C898B-4427-46E5-9ADD-E2BBAB7281CC.html (VMware NSX documentation, fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

This feature allows AKO to map each kubernetes / OpenShift cluster uniquely to a tenant in NSX Advanced Load Balancer. To enable this feature, set the field `ControllerSettings.tenantsPerCluster` to `true`.

Avi non admin tenants primarily operate in 2 modes:

1.

Provider context

2.

Tenant context.

## Provider Context

Service Engine Groups are shared with admin tenant. All the other objects like virtual services and pools are created within the tenant.

This requires `config_settings.se_in_provider_context` flag to be set to `True` when creating tenant.

## Tenant Context

Service Engines are isolated from admin tenant. A new Default group is created within the tenant. All the objects including Service Engines are created in tenant context. It requires `config_settings.se_in_provider_context` flag to be set to `False` when creating tenant.

**

#####

#####

:

#####

|

x

#####

" "?
