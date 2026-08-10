---
title: "vCenter Server Updates"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-ab325b28-a781-451e-90a6-27dabaa3b6ae-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-AB325B28-A781-451E-90A6-27DABAA3B6AE.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "After you convert your vCenter Server to subscription, you can manage your vCenter Server updates from the VMC Console. Whenever an update is available, vSphere Advantage displays a notification in the VMC Console. Prerequisites - Ensure that your vSphere environment meets all th"
---

# vCenter Server Updates

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-AB325B28-A781-451E-90A6-27DABAA3B6AE.html (capture: 2022-06-30, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-AB325B28-A781-451E-90A6-27DABAA3B6AE.html (VMware vSphere documentation (docs.vmware.com), fetched 2022-06-30)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

After you convert your vCenter Server to subscription, you can manage your vCenter Server updates from the VMC Console. Whenever an update is available, vSphere Advantage displays a notification in the VMC Console.

## Prerequisites

- Ensure that your vSphere environment meets all the requirements. See Prepare Your vSphere Environment.
- Enter the network configuration settings for your vCenter Server. See Enable Updates for Your vCenter Server.
- Download the latest version of the vCenter Server by using the Downloads option in the VMC Console. See Download Software Binaries.
- Back up your vCenter Server. See [File-Based Backup and Restore of vCenter Server](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-3EAED005-B0A3-40CF-B40D-85AD247D7EA4.html).

Important: To continue using vSphere Advantage seamlessly, you must update your vCenter Server within 8 weeks from the day you receive the first notification. Otherwise, you cannot use vSphere Advantage.

## Procedure

1. Log in to the VMC Console at [https://vmc.vmware.com](https://vmc.vmware.com).
2. Go to Inventory, select the vCenter Server, and then click Maintenance.
3. Click Check Prerequisites to check whether the vCenter Server meets all the requirements. It takes a while to complete checking all prerequisites. However, you can still use your vCenter Server while this operation in progress.
4. Click Update Now to update the vCenter Server. While the update is in progress, you cannot use the vCenter Server. However, you can continue to use other vSphere Advantage services.

## Results

The update process takes a while to complete. When the update is complete, you can continue to use the vCenter Server. If the update is not succesful, vSphere Advantage reverts your vCenter Server to the previous version.

## What to do next

- If the update is not successful, power off and preserve the vCenter Server VM on which the update failed. Create a support request or contact [VMware Support](https://customerconnect.vmware.com/) for further assistance.
- If the auto-revert also fails, please use the backup you created to restore your vCenter Server. See [Restore vCenter Server from a File-Based Backup](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-F02AF073-7CFD-45B2-ACC8-DE3B6ED28022.html).

**

#####

#####

:

#####

|

x

#####

" "?
