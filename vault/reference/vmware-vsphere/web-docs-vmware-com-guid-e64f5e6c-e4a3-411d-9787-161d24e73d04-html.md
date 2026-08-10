---
title: "Prepare Your vSphere Environment"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-e64f5e6c-e4a3-411d-9787-161d24e73d04-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-getting-started/GUID-E64F5E6C-E4A3-411D-9787-161D24E73D04.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Your vSphere environment must meet certain software and hardware requirements for vSphere Advantage. ESXi Host Requirements ESXi host 6.5 or later. vCenter Server Requirements Ensure that the vCenter Server meets the following requirements: - vCenter Server Appliance version must"
---

# Prepare Your vSphere Environment

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-getting-started/GUID-E64F5E6C-E4A3-411D-9787-161D24E73D04.html (capture: 2022-01-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-getting-started/GUID-E64F5E6C-E4A3-411D-9787-161D24E73D04.html (VMware vSphere documentation (docs.vmware.com), fetched 2022-01-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Your vSphere environment must meet certain software and hardware requirements for vSphere Advantage.

## ESXi Host Requirements

ESXi host 6.5 or later.

## vCenter Server Requirements

Ensure that the vCenter Server meets the following requirements:

- vCenter Server Appliance version must be 7.0 Update 3a and later.
- Configure the vCenter Server with a backup and restore mechanism.
- Dedicate at least three ESXi hosts for the vCenter Server. (Recommended)
- The vCenter Server must be self-managed. It must manage its own ESXi hosts and virtual machines.

For your vCenter Server deployment, take the appropriate action to convert it to a self-managed vCenter Server.

Table 1. Converting a vCenter Server to a Self-Managed vCenter Server
| vCenter Server Deployment | Action
| vCenter Server deployed on an unmanaged host. | Add the host to the management cluster. See [Add a Managed Host to a Cluster](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.resmgmt.doc/GUID-199B9DE8-498A-485D-9FE2-EA639B2C1F8A.html).
| vCenter Server deployed on a standalone host managed by a different vCenter Server. | Remove the host from the managing vCenter Server and add the host to the management cluster. See:

- [Remove the Host from a Cluster](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.resmgmt.doc/GUID-66258BE5-E947-40C9-BE5B-792F3785A1CC.html)
- [Add a Managed Host to a Cluster](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.resmgmt.doc/GUID-199B9DE8-498A-485D-9FE2-EA639B2C1F8A.html)

| vCenter Server deployed on a cluster managed by a different vCenter Server. | Perform either of the following tasks:

- Remove the host from the managing vCenter Server and add the host to the management cluster. See:

- [https://kb.vmware.com/s/article/1004775](https://kb.vmware.com/s/article/1004775)
- [https://kb.vmware.com/s/article/1029498](https://kb.vmware.com/s/article/1029498)

- Move the vCenter Server to the management cluster by using Cross vCenter vMotion. See [Migrating Between vCenter Server Systems](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.vcenterhost.doc/GUID-59C7D7FF-D17E-45BC-9145-06B2993880A2.html).

## Unsupported vCenter Server Configurations

vSphere Advantage does not support certain vCenter Server configurations:

- Ensure that the vCenter Server is not configured in High Availability mode.
- If the vCenter Server is configured in Enhanced Linked Mode (ELM), unlink it from ELM. See [Repoint a vCenter Server Node to a New Domain](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-9CB77874-D032-4C94-99AA-5340CB922F57.html). ELM is no longer required because with vSphere Advantage you can monitor your entire vSphere inventory in a single pane of glass.
- Ensure that the vCenter Server is not configured with NSX for vSphere, vRealize Operations Manager, Site Recovery Manager, vCloud Suite, or vSAN.

## Management Cluster Requirements

The cluster where you have deployed the vCenter Servers you plan to convert to subscription is the management cluster. You must install vCenter Cloud Gateway in the same cluster. Ensure that the management cluster meets the following requirements:

- The vCenter Server that you plan to convert to subscription must manage the cluster.
- For high reliability, the management cluster must meet DRS cluster requirements. See [DRS Cluster Requirements](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.resmgmt.doc/GUID-CAF3CDC4-469F-4FA4-ACFD-24F5F36847EA.html).

Note: vSphere Advantage uses the management cluster for future updates of vCenter Servers that you plan to convert to subscription. Do not move the vCenter Servers out of this cluster.

In addition to the above requirements, the management clusters on which you plan to install vCenter Cloud Gateway must also meet certain hardware requirements. The hardware requirements depend on the number of vCenter Servers you plan to convert to subscription.

The following hardware requirements are for a single instance of vCenter Cloud Gateway. The number of instances you must install depends on the number of vCenter Servers you want to convert to subscription. You can connect up to 4 vCenter Servers on each vCenter Cloud Gateway instance. Therefore, plan your hardware accordingly. Table 2. Hardware Requirements
| Hardware | Minimum Requirement
| vCPUs | 8
| Memory | 28 GB
| Storage | 190 GB **

#####

#####

:

#####

|

x

#####

" "?
