---
title: "Manage Protection in Virtual Machines"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-5fba889c-9ff0-4537-9637-31d7c6c02468-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-5FBA889C-9FF0-4537-9637-31D7C6C02468.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can now protect VMs and manage the protection status directly from the VMware Cloud Console, if you have the VMware Cloud DR subscription. For advanced configurations, you can use the VMware Cloud DR dashboard. Prerequisites | Requirement | Activate Protection | Protect VM |"
---

# Manage Protection in Virtual Machines

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-5FBA889C-9FF0-4537-9637-31D7C6C02468.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-5FBA889C-9FF0-4537-9637-31D7C6C02468.html (VMware vSphere documentation (docs.vmware.com), fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can now protect VMs and manage the protection status directly from the VMware Cloud Console, if you have the VMware Cloud DR subscription. For advanced configurations, you can use the VMware Cloud DR dashboard.

## Prerequisites

| Requirement | Activate Protection | Protect VM
| Set up the authentication mechanism. See Set Up vSphere+ Authentication. | Not applicable | Yes
| Ensure that you have either the Cloud Administrator or the DevOps User role in vSphere+. | Yes | Yes
| Ensure that you have the necessary permissions on the vCenter to view, create, and manage VMs. See [vCenter System Roles](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-security/GUID-18071E9A-EED1-4968-8D51-E0B4F526FDA3.html#vcenter-server-system-roles-2) and [Required Privileges for Common Tasks](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vsphere.security.doc/GUID-4D0F8E63-2961-4B71-B365-BBFA24673FDB.html). | Yes | Yes
| Ensure that you have access to VMware Cloud DR. If you do not have access to VMware Cloud DR, then Request Access. Verify whether you have one of these roles in VMware Cloud DR.

- Orchestrator Administrator
- DR Administrator
- Protection Administrator

For more information, see [VMware Cloud DR Service Roles](https://docs.vmware.com/en/VMware-Cloud-Disaster-Recovery/services/vmware-cloud-disaster-recovery/GUID-1709B0A8-7094-40E4-948D-6E105D9183FA.html). | Yes | Yes

## Activate Protection

If VMware Cloud Disaster Recovery is added to your Organization, you can activate protection for your virtual machines. You can activate protection by registering your vCenter.

### Procedure

1. Log in to the VMware Cloud Console at [https://vmc.vmware.com](https://vmc.vmware.com/).
2. On the left navigation panel, select Inventory. The Protection Status appears for each vCenter.
3. To activate protection for your vCenter, click Activate Protection. You are directed to VMware Cloud DR to register the vCenter.
4. Register the vCenter. For more information, see [Set up a Protected Site](https://docs.vmware.com/en/VMware-Cloud-Disaster-Recovery/services/vmware-cloud-disaster-recovery/GUID-A3AE1104-C869-44A3-9CB6-668E73DDAF6D.html), [Deploy the DRaaS Connector](https://docs.vmware.com/en/VMware-Cloud-Disaster-Recovery/services/vmware-cloud-disaster-recovery/GUID-7DF1B55E-ED40-4C25-B474-97AAFEC5B77A.html), and [Configure a Protection Group](https://docs.vmware.com/en/VMware-Cloud-Disaster-Recovery/services/vmware-cloud-disaster-recovery/GUID-A857FE4B-5E9E-4AD9-BEE1-610BF394971D.html).

### What to do next

You can protect your VMs using VMware Cloud DR.

## Protect Virtual Machines

You can initiate VM protection from the VMware Cloud Console.

### Procedure

1. Log in to the VMware Cloud Console at [https://vmc.vmware.com](https://vmc.vmware.com).
2. Click Workloads > Protection.
3. Select the VM and click Protect VM. Note: You can select multiple VMs from one vCenter at a time. The Protect VM dialog box appears. It displays a list of vCenter tags that are associated with VMware Cloud DR protection groups.
4. In the Protect VM dialog box, choose the protection tag and its associated protection groups. If you do not see any tag-based protection groups or if the existing protection groups are not suitable for your use, you can define a protection group in VMware Cloud DR. To learn more about protection groups, see [Configure Protection Groups](https://docs.vmware.com/en/VMware-Cloud-Disaster-Recovery/services/vmware-cloud-disaster-recovery/GUID-A857FE4B-5E9E-4AD9-BEE1-610BF394971D.html). Note: The vSphere Cluster Services (vCLS) agent or system VMs and Disaster recovery as a service (DRaaS) Connector are not protected by VMware Cloud DR. vSphere+ assigns tag to these VMs but they will not be protected by VMware Cloud DR.
5. (Optional) Click Go To VMware Cloud DR to define a protection group in VMware Cloud DR.
6. Click Assign Protection Tag to protect your VMs.

### Results

Your VM is protected.

**

#####

#####

:

#####

|

x

#####

" "?
