---
title: "Add a Service Profile"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-20e8c9bd-9767-4f2f-abf8-f73016d3beb9-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-20E8C9BD-9767-4F2F-ABF8-F73016D3BEB9.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A service profile is an instance of a partner vendor template. Administrators can customize attributes of a vendor template to create an instance of the template. Note: You can create multiple service profile for a single vendor. For example, the service profile set for the forwa"
---

# Add a Service Profile

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-20E8C9BD-9767-4F2F-ABF8-F73016D3BEB9.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-20E8C9BD-9767-4F2F-ABF8-F73016D3BEB9.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A service profile is an instance of a partner vendor template. Administrators can customize attributes of a vendor template to create an instance of the template.

Note: You can create multiple service profile for a single vendor. For example, the service profile set for the forward path provides IDS protection, whereas the service profile set for the reverse path supports IPS protection. However, a single service profile can be set for both forward and reverse path.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Navigate to Security > Network Introspection Settings > Service Profiles.
3. From the Partner Service drop-down field, select a service. You can create a service profile for the selected service.
4. Enter the service profile name and select the vendor template.
5. The Redirection Action field inherits functionality from the vendor template. For example, if COPY is the functionality provided by the vendor template, then by default the redirection action when you create a service profile is COPY.
6. (Optional) Define any tags to filter out and manage service profiles.
7. Click Save.

## Results

A new service profile is created for the partner service.

## What to do next

Add a service chain. See Add a Service Chain.

**

#####

#####

:

#####

|

x

#####

" "?
