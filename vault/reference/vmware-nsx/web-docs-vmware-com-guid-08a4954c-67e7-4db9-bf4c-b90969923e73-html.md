---
title: "Management Plane"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-08a4954c-67e7-4db9-bf4c-b90969923e73-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-08A4954C-67E7-4DB9-BF4C-B90969923E73.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "The management plane provides a single API entry point to the system, persists user configuration, handles user queries, and performs operational tasks on all management, control, and data plane nodes in the system. For NSX-T anything dealing with querying, modifying, and persist"
---

# Management Plane

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-08A4954C-67E7-4DB9-BF4C-B90969923E73.html (capture: 2021-05-09, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-08A4954C-67E7-4DB9-BF4C-B90969923E73.html (VMware NSX-T Data Center documentation, fetched 2021-05-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

The management plane provides a single API entry point to the system, persists user configuration, handles user queries, and performs operational tasks on all management, control, and data plane nodes in the system.

For NSX-T anything dealing with querying, modifying, and persisting user configuration is a management plane responsibility, while dissemination of that configuration down to the correct subset of data plane elements is a control plane responsibility. This means that some data belongs to multiple planes depending on what stage of its existence it is in. The management plane also handles querying recent status and statistics from the control plane, and sometimes directly from the data plane.

The management plane is the one and only source-of-truth for the configured (logical) system, as managed by the user via configuration. Changes are made using either a RESTful API or the NSX-T UI.

In NSX there is also a management plane agent (MPA) running on all cluster and transport nodes. Example use cases are bootstrapping configurations such as central management node address(es) credentials, packages, statistics, and status. The MPA can run relatively independently of the control plane and data plane, and to be restarted independently if its process crashes or wedges, however, there are scenarios where fate is shared because they run on the same host. The MPA is both locally accessible and remotely accessible. MPA runs on transport nodes, control nodes, and management nodes for node management. On transport nodes it may perform data plane related tasks as well.

Tasks that happen on the management plan include:

-

Configuration persistence (desired logical state)

-

Input validation

-

User management -- role assignments

-

Policy management

-

Background task tracking

**

#####

#####

:

#####

|

x

#####

" "?
