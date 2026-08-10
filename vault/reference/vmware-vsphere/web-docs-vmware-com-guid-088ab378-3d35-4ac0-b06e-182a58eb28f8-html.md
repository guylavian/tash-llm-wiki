---
title: "Activate VMware Aria Automation Free Tier"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-088ab378-3d35-4ac0-b06e-182a58eb28f8-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-088AB378-3D35-4AC0-B06E-182A58EB28F8.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can automate workload provisioning by setting up a self-service infrastructure for your DevOps users and also manage the infrastructure with governance policies. To automate workload provisioning, you must activate VMware Aria Automation Free Tier. The activation process invo"
---

# Activate VMware Aria Automation Free Tier

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-088AB378-3D35-4AC0-B06E-182A58EB28F8.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-088AB378-3D35-4AC0-B06E-182A58EB28F8.html (VMware vSphere documentation (docs.vmware.com), fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can automate workload provisioning by setting up a self-service infrastructure for your DevOps users and also manage the infrastructure with governance policies.

To automate workload provisioning, you must activate VMware Aria Automation Free Tier. The activation process involves providing access to Supervisors or traditional vSphere clusters, or both for DevOps users.

Important: From the VMware Cloud Console, you can activate VMware Aria Automation Free Tier only on one vCenter per Organization. To activate additional vCenter instances, use [Automation Assembler](https://docs.vmware.com/en/VMware-Aria-Automation/SaaS/Using-Automation-Assembler/GUID-06F4CC30-7FD2-495F-AA4F-BACC24261121.html) or the VMware Aria Automation [REST APIs](https://developer.vmware.com/docs/18201/GUID-23D1C7C4-835B-4F38-8B71-C52C91F3C15C.html).

## Prerequisites

- You must have the Organization Owner and the Cloud Administrator roles.
- Ensure that the vCenter is connected to VMware Cloud Gateway. See [Connect Your vCenter to VMware Cloud Gateway](https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-getting-started/GUID-6C814564-4694-43BD-B393-4F097AD07335.html).
- To use the Supervisor Namespaces functionality (Cloud Consumption Interface) in VMware Aria Automation Free Tier, you must have at least one Supervisor. A vSphere cluster that is activated with vSphere with Tanzu is called a Supervisor. For more information, see [Installing and Configuring vSphere with Tanzu](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-with-tanzu-installation-configuration/GUID-B09BFD99-DF1F-4831-BBA5-BAA78580AB47.html).

## Procedure

1. Log in to the VMware Cloud Console at [https://vmc.vmware.com](https://vmc.vmware.com).
2. Click Inventory and select a vCenter that is subscribed to vSphere+.
3. Click Integrated Services.
4. In the Developer Experience tile, click Activate. You see the list of vSphere clusters. If you activated vSphere with Tanzu for vSphere clusters, you can also see the list of Supervisors.
5. To provide access to Supervisors, click Add Access.
6. Select the users or user groups who need access to the Supervisors, and click Add.
7. To provide access to traditional vSphere clusters, click Add Access.
8. Select the users or user groups who need access to the traditional vSphere clusters, and click Add.
9. Click Finish.

## Results

- The activation process provisions access to the following VMware Aria Automation consolidated services to your role:

- VMware Aria Automation Assembler with Assembler User and Assembler Administrator roles.
- VMware Aria Automation Service Broker with Service Broker User and Service Broker Administrator roles.

- The activation process adds the VMware Aria Automation Service Broker service with the Service Broker User role to the selected users' role.
- The activation process sets up the appropriate projects and related infrastructure in Automation Assembler for users to provision workloads from Automation Service Broker.

## What to do next

See Deploy and Manage Resources.

**

#####

#####

:

#####

|

x

#####

" "?
