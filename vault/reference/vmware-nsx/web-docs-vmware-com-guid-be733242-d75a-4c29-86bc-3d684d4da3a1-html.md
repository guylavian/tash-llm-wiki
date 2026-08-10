---
title: "Using the VMware NSX Advanced Load Balancer UI"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-be733242-d75a-4c29-86bc-3d684d4da3a1-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-BE733242-D75A-4C29-86BC-3D684D4DA3A1.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "This task helps you to configure the tenant settings using the NSX Advanced Load Balancer UI. To configure the tenant settings using the NSX Advanced Load Balancer UI: Procedure 1. Navigate to Administration > Settings> Tenant Settings. 2. Click the Edit button. 3. Select Per Ten"
---

# Using the VMware NSX Advanced Load Balancer UI

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-BE733242-D75A-4C29-86BC-3D684D4DA3A1.html (capture: 2022-07-05, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-BE733242-D75A-4C29-86BC-3D684D4DA3A1.html (VMware NSX documentation, fetched 2022-07-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

This task helps you to configure the tenant settings using the NSX Advanced Load Balancer UI.

##

To configure the tenant settings using the NSX Advanced Load Balancer UI:

## Procedure

1. Navigate to Administration > Settings> Tenant Settings.
2. Click the Edit button.
3. Select Per Tenant IP route domain to configure the IP route domain per tenant, or select Share IP route Domain.
4. Select the context mode as applicable:

-

Service Engines are managed within the tenant context, not shared across tenants to enable the Tenant Context Mode.

-

Service Engines are managed within the provider context, shared across tenants to enable the Provider Context Mode.

5. Enable Read Access to Service Engines in the provider context, if required.
6. Click Save.

## Results

Note:

The configuration made via the UI will remain as the global configuration when creating a tenant. These values can be overridden for a specific tenant via the CLI or API.

**

#####

#####

:

#####

|

x

#####

" "?
