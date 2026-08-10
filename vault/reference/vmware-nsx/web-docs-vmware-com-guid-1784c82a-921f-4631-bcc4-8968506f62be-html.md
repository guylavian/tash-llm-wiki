---
title: "TCP Ports Used by Key Manager"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-1784c82a-921f-4631-bcc4-8968506f62be-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.install.doc/GUID-1784C82A-921F-4631-BCC4-8968506F62BE.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Key Manager uses certain TCP ports to communicate with other components and products. These ports must be open in the firewall. Table 1. TCP Ports Used by Key Manager | Source | Target | Port | Protocol | Description | Any | Key Manager | 22 | TCP | SSH | MP | Key Manager | 8992"
---

# TCP Ports Used by Key Manager

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.install.doc/GUID-1784C82A-921F-4631-BCC4-8968506F62BE.html (capture: 2021-05-09, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.install.doc/GUID-1784C82A-921F-4631-BCC4-8968506F62BE.html (VMware NSX-T Data Center documentation, fetched 2021-05-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Key Manager uses certain TCP ports to communicate with other components and products. These ports must be open in the firewall.

Table 1. TCP Ports Used by Key Manager
|

Source

|

Target

|

Port

|

Protocol

|

Description

|

Any

|

Key Manager

|

22

|

TCP

|

SSH

|

MP

|

Key Manager

|

8992

|

TCP

|

Management plane to Key Manager communication

|

Hypervisor

|

Key Manager

|

8443

|

TCP

|

Hypervisor to Key Manager communication

|

Key Manager

|

Any

|

22

|

TCP

|

SSH

**

#####

#####

:

#####

|

x

#####

" "?
