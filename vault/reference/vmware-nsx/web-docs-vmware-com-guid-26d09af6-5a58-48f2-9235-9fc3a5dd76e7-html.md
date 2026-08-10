---
title: "Networking in NSX Federation"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-26d09af6-5a58-48f2-9235-9fc3a5dd76e7-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-26D09AF6-5A58-48F2-9235-9FC3A5DD76E7.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Tier-0 gateways, tier-1 gateways, and segments can span one or more locations in the NSX Federation environment. When you plan your network topology, keep these requirements in mind: - Tier-0 and tier-1 gateways can have a span of one or more locations. - The span of a tier-1 gat"
---

# Networking in NSX Federation

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-26D09AF6-5A58-48F2-9235-9FC3A5DD76E7.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-26D09AF6-5A58-48F2-9235-9FC3A5DD76E7.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Tier-0 gateways, tier-1 gateways, and segments can span one or more locations in the NSX Federation environment.

When you plan your network topology, keep these requirements in mind:

-

Tier-0 and tier-1 gateways can have a span of one or more locations.

-

The span of a tier-1 gateway must be equal to, or a subset of, the span of the tier-0 gateway it is attached to.

-

A segment has the same span as the tier-0 or tier-1 gateway it is attached to. Isolated segments are not realized until they are connected to a gateway.

- NSX Edge nodes in the Edge Cluster selected on the Global Manager for tier-0 and tier-1 gateways must be configured with the Default TZ Overlay.

You can create different topologies to achieve different goals.

- You can create segments and gateways that are specific to a given location. Each site has its own configuration, but you can manage everything from the Global Manager interface.
-

You can create segments and gateways that span locations. These stretched networks provide consistent networking across sites.

**

#####

#####

:

#####

|

x

#####

" "?
