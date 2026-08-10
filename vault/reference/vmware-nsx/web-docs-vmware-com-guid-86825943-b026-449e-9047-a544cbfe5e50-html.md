---
title: "Switching Between Tenants"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-86825943-b026-449e-9047-a544cbfe5e50-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-86825943-B026-449E-9047-A544CBFE5E50.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "User accounts that have access to multiple tenants are placed into a single, default tenant after login. To switch the management session to another tenant: Procedure 1. In the web interface, navigate to Applications > Dashboard. 2. Click on your username in the upper right corne"
---

# Switching Between Tenants

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-86825943-B026-449E-9047-A544CBFE5E50.html (capture: 2022-07-05, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-86825943-B026-449E-9047-A544CBFE5E50.html (VMware NSX documentation, fetched 2022-07-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

User accounts that have access to multiple tenants are placed into a single, default tenant after login.

##

To switch the management session to another tenant:

## Procedure

1. In the web interface, navigate to Applications > Dashboard.
2. Click on your username in the upper right corner of the display, and select Tenant View.
3. Select the tenant and click Done.

Now the resources that can be accessed in the web interface are those that belong to the newly selected tenant, instead of the previously selected tenant.

## Results

Note:

If you are logged in with a superuser account, a read-only All Tenants tenant also is available.

Note:

In NSX Advanced Load Balancer, a separate drop-down is available on the NSX Advanced Load Balancer UI. Also, when you switch the tenant, the corresponding Application dashboard opens.

**

#####

#####

:

#####

|

x

#####

" "?
