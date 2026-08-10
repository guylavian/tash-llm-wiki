---
title: "Adding Profiles"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-3c8261e1-4b4a-44d0-a66e-f24cfecdf905-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-3C8261E1-4B4A-44D0-A66E-F24CFECDF905.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX-T Data Center provides the system-generated IPSec tunnel profile and an IKE profile that are assigned by default when you configure either an IPSec VPN or L2 VPN service. A system-generated DPD profile is created for an IPSec VPN configuration. The IKE and IPSec profiles prov"
---

# Adding Profiles

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-3C8261E1-4B4A-44D0-A66E-F24CFECDF905.html (capture: 2022-01-29, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-3C8261E1-4B4A-44D0-A66E-F24CFECDF905.html (VMware NSX-T Data Center documentation, fetched 2022-01-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX-T Data Center provides the system-generated IPSec tunnel profile and an IKE profile that are assigned by default when you configure either an IPSec VPN or L2 VPN service. A system-generated DPD profile is created for an IPSec VPN configuration.

The IKE and IPSec profiles provide information about the algorithms that are used to authenticate, encrypt, and establish a shared secret between network sites. The DPD profile provides information about the number of seconds to wait in between probes.

If you decide not to use the default profiles provided by NSX-T Data Center, you can configure your own using the information in the topics that follow in this section.

**

#####

#####

:

#####

|

x

#####

" "?
