---
title: "Attach a DHCP Server to a Logical Switch in Manager Mode"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-3585fa32-23c8-423f-acb8-5a2b93fa5170-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-3585FA32-23C8-423F-ACB8-5A2B93FA5170.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You must attach a DHCP server to a logical switch before the DHCP server can process DHCP requests from VMs connected to the switch. Prerequisites Verify that Manager mode is selected in the NSX Manager user interface. See NSX Manager. If you do not see the Policy and Manager mod"
---

# Attach a DHCP Server to a Logical Switch in Manager Mode

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-3585FA32-23C8-423F-ACB8-5A2B93FA5170.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-3585FA32-23C8-423F-ACB8-5A2B93FA5170.html (VMware NSX-T Data Center documentation, fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You must attach a DHCP server to a logical switch before the DHCP server can process DHCP requests from VMs connected to the switch.

## Prerequisites

Verify that Manager mode is selected in the NSX Manager user interface. See NSX Manager. If you do not see the Policy and Manager mode buttons, see Configure User Interface Settings.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select Networking > Logical Switches > Switches.

1. Select a logical switch.
2. Click Actions > Attach to a DHCP Server.

3. Alternatively, select Networking > DHCP > Servers .

1. Select a DHCP server.
2. Click Actions > Attach to Logical Switch.

**

#####

#####

:

#####

|

x

#####

" "?
