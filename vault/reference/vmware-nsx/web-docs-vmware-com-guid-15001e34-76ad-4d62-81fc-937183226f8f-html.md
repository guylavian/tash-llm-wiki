---
title: "Add a DHCP Profile"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-15001e34-76ad-4d62-81fc-937183226f8f-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-15001E34-76AD-4D62-81FC-937183226F8F.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Before you can configure DHCP on a segment, you must add a DHCP profile in your network. You can create two types of DHCP profiles: DHCP server profile and DHCP relay profile. A DHCP profile can be used simultaneously by multiple segments and gateways in your network. The followi"
---

# Add a DHCP Profile

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-15001E34-76AD-4D62-81FC-937183226F8F.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-15001E34-76AD-4D62-81FC-937183226F8F.html (VMware NSX-T Data Center documentation, fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Before you can configure DHCP on a segment, you must add a DHCP profile in your network. You can create two types of DHCP profiles: DHCP server profile and DHCP relay profile.

A DHCP profile can be used simultaneously by multiple segments and gateways in your network. The following conditions apply when you attach a DHCP profile to a segment or a gateway:

- On a tier-0 or tier-1 gateway or a gateway-connected segment, you can attach either a DHCP server profile or a DHCP relay profile.
- On a standalone segment that is not connected to a gateway, you can attach only a DHCP server profile. Standalone segment supports only a local DHCP server.

**

#####

#####

:

#####

|

x

#####

" "?
