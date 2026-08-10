---
title: "Add a Transport Zone"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-229d0501-836e-4788-a72e-4d3debf2b26d-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-229D0501-836E-4788-A72E-4D3DEBF2B26D.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A transport zone controls which hosts a logical switch can reach and can span one or more vSphere clusters. Transport zones dictate which clusters and, therefore, which VMs can participate in the use of a particular network. Universal transport zones can span vSphere cluster acro"
---

# Add a Transport Zone

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-229D0501-836E-4788-A72E-4D3DEBF2B26D.html (capture: 2021-12-07, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-229D0501-836E-4788-A72E-4D3DEBF2B26D.html (VMware NSX documentation, fetched 2021-12-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A transport zone controls which hosts a logical switch can reach and can span one or more vSphere clusters. Transport zones dictate which clusters and, therefore, which VMs can participate in the use of a particular network. Universal transport zones can span vSphere cluster across a cross-vCenter NSX environment.

You can have only one universal transport zone in a cross-vCenter NSX environment.

## Prerequisites

Determine the appropriate NSX Manager on which to make your changes.

-

In a standalone or single vCenter NSX environment there is only one NSX Manager so you do not need to select one.

-

Universal objects must be managed from the primary NSX Manager.

-

Objects local to an NSX Manager must be managed from that NSX Manager.

-

In a cross-vCenter NSX environment that does not have Enhanced Linked Mode enabled, you must make configuration changes from the vCenter linked to the NSX Manager that you want to modify.

-

In a cross-vCenter NSX environment in Enhanced Linked Mode, you can make configuration changes to any NSX Manager from any linked vCenter. Select the appropriate NSX Manager from the NSX Manager drop-down menu.

## Procedure

1. In vCenter, navigate to Home > Networking & Security > Installation and select the Logical Network Preparation tab.
2. Click Transport Zones and click the New Transport Zone () icon.
3. **(Optional) **To add a universal transport zone, select Mark this object for universal synchronization.
4. Select the replication mode:

-

Multicast: Multicast IP addresses in the physical network are used for the control plane. This mode is recommended only when you are upgrading from older VXLAN deployments. Requires PIM/IGMP in the physical network.

-

Unicast: The control plane is handled by an NSX controller. All unicast traffic leverages optimized headend replication. No multicast IP addresses or special network configuration is required.

-

Hybrid: Offloads local traffic replication to the physical network (L2 multicast). This requires IGMP snooping on the first-hop switch and access to an IGMP querier in each VTEP subnet, but does not require PIM. The first-hop switch handles traffic replication for the subnet.

Important:

If you create a universal transport zone and select hybrid as the replication mode, you must ensure that the multicast address used does not conflict with any other multicast addresses assigned on any NSX Manager in the environment.

5. Select the clusters to add to the transport zone

## Results

Transport-Zone is a transport zone local to the NSX Manager on which it was created.

Universal-Transport-Zone is a universal transport zone which is available on all NSX Managers in a cross-vCenter NSX environment.

## What to do next

If you added a transport zone, you can add logical switches.

If you added a universal transport zone, you can add universal logical switches.

If you added a universal transport zone, you can select the secondary NSX Managers and add their clusters to the universal transport zone.

**

#####

#####

:

#####

|

x

#####

" "?
