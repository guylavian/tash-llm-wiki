---
title: "Managing vSphere Bitfusion with the vSphere Bitfusion Plug-In"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-3b92b902-4368-4135-8b5e-a3353c7259eb-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-3B92B902-4368-4135-8B5E-A3353C7259EB.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can manage, configure, and monitor vSphere Bitfusion by using the vSphere Bitfusion Plug-in. After a vSphere Bitfusion server starts for the first time, the server registers a plug-in with vCenter Server. Any additional vSphere Bitfusion servers and clients must be enabled to"
---

# Managing vSphere Bitfusion with the vSphere Bitfusion Plug-In

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-3B92B902-4368-4135-8B5E-A3353C7259EB.html (capture: 2021-12-07, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/User-Guide/GUID-3B92B902-4368-4135-8B5E-A3353C7259EB.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-12-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can manage, configure, and monitor vSphere Bitfusion by using the vSphere Bitfusion Plug-in.

After a vSphere Bitfusion server starts for the first time, the server registers a plug-in with vCenter Server. Any additional vSphere Bitfusion servers and clients must be enabled to join a vSphere Bitfusion cluster and to use the vSphere Bitfusion Plug-in.

The vSphere Bitfusion Plug-in provides a graphical user interface (GUI) in the main navigation pane and the drop-down menu of vCenter Server. The GUI displays the following data.

- GPU allocation
- Memory and compute resources use
- Network traffic
- Logging reports
- Health reports

You can use the plug-in to manage allocation limits and idle intervals. You can also perform other management functions, such as ending client connections, gracefully taking servers offline, and removing hosts from the vSphere Bitfusion cluster.

## Managing vSphere Bitfusion with the vSphere Client

- You can create a snapshot of a vSphere Bitfusion server virtual machine (VM), but first you must power off the VM. Taking a snapshot while the VM is powered on may result in failure of the operation due to the pass-through devices that are connected to the server.
- You can perform a graceful shutdown or restart of a server VM by using the Shut Down Guest OS and Restart Guest OS options in the vSphere Client. Using the power on, power off, suspend, and reset options may result in failure of the vSphere Bitfusion appliance.

**

#####

#####

:

#####

|

x

#####

" "?
