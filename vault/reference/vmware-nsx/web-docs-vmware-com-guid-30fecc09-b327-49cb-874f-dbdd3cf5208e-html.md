---
title: "Overview of NSX-T Container Plug-in"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-30fecc09-b327-49cb-874f-dbdd3cf5208e-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.0/com.vmware.nsxt.ncp_openshift.doc/GUID-30FECC09-B327-49CB-874F-DBDD3CF5208E.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX-T Container Plug-in (NCP) provides integration between NSX-T and container orchestrators such as Kubernetes, as well as integration between NSX-T and container-based PaaS (platform as a service) software products such as OpenShift. This guide describes setting up NCP with Ope"
---

# Overview of NSX-T Container Plug-in

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.0/com.vmware.nsxt.ncp_openshift.doc/GUID-30FECC09-B327-49CB-874F-DBDD3CF5208E.html (capture: 2021-05-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.0/com.vmware.nsxt.ncp_openshift.doc/GUID-30FECC09-B327-49CB-874F-DBDD3CF5208E.html (VMware NSX-T Data Center documentation, fetched 2021-05-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX-T Container Plug-in (NCP) provides integration between NSX-T and container orchestrators such as Kubernetes, as well as integration between NSX-T and container-based PaaS (platform as a service) software products such as OpenShift. This guide describes setting up NCP with OpenShift.

The main component of NCP runs in a container and communicates with NSX Manager and with the OpenShift control plane. NCP monitors changes to containers and other resources and manages networking resources such as logical ports, switches, routers, and security groups for the containers by calling the NSX API.

The NSX CNI plug-in runs on each OpenShift node. It monitors container life cycle events, connects a container interface to the guest vSwitch, and programs the guest vSwitch to tag and forward container traffic between the container interfaces and the VNIC.

In this release, NCP supports a single OpenShift cluster.

**

#####

#####

:

#####

|

x

#####

" "?
