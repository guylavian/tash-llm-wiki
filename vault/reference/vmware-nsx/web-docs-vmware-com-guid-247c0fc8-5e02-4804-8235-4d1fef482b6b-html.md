---
title: "Associate a Custom Profile with a Logical Port"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-247c0fc8-5e02-4804-8235-4d1fef482b6b-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-247C0FC8-5E02-4804-8235-4D1FEF482B6B.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A logical port provides a logical connection point for a VIF, a patch connection to a router, or a Layer 2 gateway connection to an external network. Logical ports also expose switching profiles, port statistics counters, and a logical link status. You can change the inherited sw"
---

# Associate a Custom Profile with a Logical Port

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-247C0FC8-5E02-4804-8235-4D1FEF482B6B.html (capture: 2021-06-24, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-247C0FC8-5E02-4804-8235-4D1FEF482B6B.html (VMware NSX-T Data Center documentation, fetched 2021-06-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A logical port provides a logical connection point for a VIF, a patch connection to a router, or a Layer 2 gateway connection to an external network. Logical ports also expose switching profiles, port statistics counters, and a logical link status.

You can change the inherited switching profile from the logical switch to a different custom switching profile for the child logical port.

## Prerequisites

-

Verify that a logical port is configured. See Connecting a VM to a Logical Switch.

-

Verify that a custom switching profile is configured. See Switching Profiles for Logical Switches and Logical Ports.

## Procedure

1. From your browser, log in to an NSX Manager at https://nsx-manager-ip-address.
2. Click Switching in the navigation panel.
3. Click the Ports tab.
4. Click the logical port to apply the custom switching profile.
5. Click the Manage tab.
6. Select the custom switching profile type from the drop-down menu.

-

QoS

-

Port Mirroring

-

IP Discovering

-

SpoofGuard

-

Switch Security

-

MAC Management

7. Click Change.
8. Select the previously created custom switching profile from the drop-down menu.
9. Click Save.

The logical port is now associated with the custom switching profile.

10. Verify that the new custom switching profile with the modified configuration appears under the Manage tab.

## What to do next

You can monitor the activity on the logical switch port to troubleshoot problems. See "Monitor a Logical Switch Port Activity" in the NSX-T Administration Guide.

**

#####

#####

:

#####

|

x

#####

" "?
