---
title: "Create vSphere Bitfusion Server Logs"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-dd2e4ac1-bf02-4b08-8b3f-37acce3c60d9-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-DD2E4AC1-BF02-4B08-8B3F-37ACCE3C60D9.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Since vSphere Bitfusion 2.5, you can run a support script that gathers essential server information and creates a bundle of the server logs. These logs provide important information when troubleshooting a server. The support script gathers information about the setup and configur"
---

# Create vSphere Bitfusion Server Logs

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-DD2E4AC1-BF02-4B08-8B3F-37ACCE3C60D9.html (capture: 2021-02-24, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-DD2E4AC1-BF02-4B08-8B3F-37ACCE3C60D9.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-02-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Since vSphere Bitfusion 2.5, you can run a support script that gathers essential server information and creates a bundle of the server logs. These logs provide important information when troubleshooting a server.

##

The support script gathers information about the setup and configuration of vSphere Bitfusion, driver versions, health check output, status of all servers and the server's hardware, Cassandra configuration and status, and others. Typically, you need the support bundle when working with VMware support.

## Procedure

1. Log into the terminal of a running vSphere Bitfusion server.
2. Run `sudo bitfusion-supportbundle.sh`.

## Results

You created a support bundle in /tmp/bitfusion-supportbundle.tar.gz.

**

#####

#####

:

#####

|

x

#####

" "?
