---
title: "Manage DNE Settings"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-abc6ab75-59f3-4ed4-adc8-1d1b464f16a3-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-ABC6AB75-59F3-4ED4-ADC8-1D1B464F16A3.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "By default, DNE is disabled, and port mirroring for DNE-encrypted packets is also disabled. You can enable both from the NSX Manager GUI. Port mirroring for DNE-encrypted packets is disabled by default because the packets are assumed to be sensitive and require special considerat"
---

# Manage DNE Settings

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-ABC6AB75-59F3-4ED4-ADC8-1D1B464F16A3.html (capture: 2021-05-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-ABC6AB75-59F3-4ED4-ADC8-1D1B464F16A3.html (VMware NSX-T Data Center documentation, fetched 2021-05-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

By default, DNE is disabled, and port mirroring for DNE-encrypted packets is also disabled. You can enable both from the NSX Manager GUI.

Port mirroring for DNE-encrypted packets is disabled by default because the packets are assumed to be sensitive and require special consideration when doing port mirroring. This setting does not impact packets that are not DNE-encrypted.

## Procedure

1. From your browser, log in to an NSX Manager at https://nsx-manager-ip-address.
2. Select Encryption from the navigation panel.
3. Click the Settings tab.
4. To enable or disable DNE, click EDIT next to DNE Enablement.

1. Click the DNE Enablement toggle.

5. To enable or disable port mirroring, click EDIT next to Port Mirroring Enablement.

1. Click the Port Mirroring Enablement toggle.

6. Click Save.

## Results

Once disabled, DNE immediately suspends all policy enforcement operations (authentication and encryption). While disabled, existing policy configurations are not deleted - they are just not enforced.

**

#####

#####

:

#####

|

x

#####

" "?
