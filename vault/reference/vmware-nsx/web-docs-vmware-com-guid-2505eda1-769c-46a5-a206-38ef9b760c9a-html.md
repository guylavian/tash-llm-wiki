---
title: "Create a DHCP Relay Service in Manager Mode"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-2505eda1-769c-46a5-a206-38ef9b760c9a-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2505EDA1-769C-46A5-A206-38EF9B760C9A.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can create a DHCP relay service to relay traffic between DHCP clients and DHCP servers that are not created in NSX-T Data Center. Prerequisites Verify that Manager mode is selected in the NSX Manager user interface. See NSX Manager. If you do not see the Policy and Manager mo"
---

# Create a DHCP Relay Service in Manager Mode

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2505EDA1-769C-46A5-A206-38EF9B760C9A.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2505EDA1-769C-46A5-A206-38EF9B760C9A.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can create a DHCP relay service to relay traffic between DHCP clients and DHCP servers that are not created in NSX-T Data Center.

## Prerequisites

Verify that Manager mode is selected in the NSX Manager user interface. See NSX Manager. If you do not see the Policy and Manager mode buttons, see Configure User Interface Settings.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select Networking > DHCP > Relay Services > Add.
3. Enter a name and optional description.
4. Select a DHCP relay profile from the drop-down menu.

## What to do next

Add a DHCP service to a logical router port. See Add a DHCP Relay Service to a Logical Router Port in Manager Mode.

**

#####

#####

:

#####

|

x

#####

" "?
