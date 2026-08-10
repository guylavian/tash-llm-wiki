---
title: "NSX Manager"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-6788ec72-9562-45ad-ad94-7d883b90de69-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-6788EC72-9562-45AD-AD94-7D883B90DE69.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX Manager provides the graphical user interface (GUI) and the REST APIs for creating, configuring, and monitoring NSX-T components, such as controllers, logical switches, and edge services gateways. NSX Manager is the management plane for the NSX-T eco-system. NSX Manager provi"
---

# NSX Manager

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-6788EC72-9562-45AD-AD94-7D883B90DE69.html (capture: 2021-05-09, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-6788EC72-9562-45AD-AD94-7D883B90DE69.html (VMware NSX-T Data Center documentation, fetched 2021-05-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX Manager provides the graphical user interface (GUI) and the REST APIs for creating, configuring, and monitoring NSX-T components, such as controllers, logical switches, and edge services gateways.

NSX Manager is the management plane for the NSX-T eco-system. NSX Manager provides an aggregated system view and is the centralized network management component of NSX-T. It provides a method for monitoring and troubleshooting workloads attached to virtual networks created by NSX-T. It provides configuration and orchestration of:

-

Logical networking components – logical switching and routing

-

Networking and Edge services

-

Security services and distributed firewall - Edge services and security services can be provided by either built-in components of NSX Manager or by integrated 3rd party vendors.

NSX Manager allows seamless orchestration of both built-in and external services. All security services, whether built-in or 3rd party, are deployed and configured by the NSX-T management plane. The management plane provides a single window for viewing services availability. It also facilitates policy based service chaining, context sharing, and inter-service events handling. This simplifies the auditing of the security posture, streamlining application of identity-based controls (for example, AD and mobility profiles).

NSX Manager also provides REST API entry-points to automate consumption. This flexible architecture allows for automation of all configuration and monitoring aspects via any cloud management platform, security vendor platform, or automation framework.

The NSX-T Management Plane Agent (MPA) is an NSX Manager component that lives on each and every node (hypervisor). The MPA is in charge of persisting the desired state of the system and for communicating non-flow-controlling (NFC) messages such as configuration, statistics, status and real time data between transport nodes and the management plane.

**

#####

#####

:

#####

|

x

#####

" "?
