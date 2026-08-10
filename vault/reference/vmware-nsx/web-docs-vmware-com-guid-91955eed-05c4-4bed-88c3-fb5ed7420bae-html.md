---
title: "NSX Controller"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-91955eed-05c4-4bed-88c3-fb5ed7420bae-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-91955EED-05C4-4BED-88C3-FB5ED7420BAE.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX Controller is an advanced distributed state management system that controls virtual networks and overlay transport tunnels. NSX Controller is deployed as a cluster of highly available virtual appliances that are responsible for the programmatic deployment of virtual networks"
---

# NSX Controller

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-91955EED-05C4-4BED-88C3-FB5ED7420BAE.html (capture: 2021-05-15, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-91955EED-05C4-4BED-88C3-FB5ED7420BAE.html (VMware NSX-T Data Center documentation, fetched 2021-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX Controller is an advanced distributed state management system that controls virtual networks and overlay transport tunnels.

NSX Controller is deployed as a cluster of highly available virtual appliances that are responsible for the programmatic deployment of virtual networks across the entire NSX-T architecture. The NSX-T Central Control Plane (CCP) is logically separated from all data plane traffic, meaning any failure in the control plane does not affect existing data plane operations. Traffic doesn’t pass through the controller; instead the controller is responsible for providing configuration to other NSX Controller components such as the logical switches, logical routers, and edge configuration. Stability and reliability of data transport are central concerns in networking. To further enhance high availability and scalability, the NSX Controller is deployed in a cluster of three instances.

**

#####

#####

:

#####

|

x

#####

" "?
