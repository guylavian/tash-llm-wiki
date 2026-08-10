---
title: "Enable the vSphere Bitfusion Client"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-c15c7063-09f6-4c86-8a34-04d350f0d0d4-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-C15C7063-09F6-4C86-8A34-04D350F0D0D4.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You enable the vSphere Bitfusion client on the client virtual machine (VM). Note: Bitfusion clients must be part of the same vCenter Server instance as the Bitfusion servers. To add a client that is installed outside of the vCenter Server instance, see Generate a Client Authentic"
---

# Enable the vSphere Bitfusion Client

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-C15C7063-09F6-4C86-8A34-04D350F0D0D4.html (capture: 2021-02-25, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-C15C7063-09F6-4C86-8A34-04D350F0D0D4.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-02-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You enable the vSphere Bitfusion client on the client virtual machine (VM).

##

Note: Bitfusion clients must be part of the same vCenter Server instance as the Bitfusion servers. To add a client that is installed outside of the vCenter Server instance, see Generate a Client Authentication Token.

## Prerequisites

- Install the vSphere Bitfusion client for your Linux distribution. See Install the vSphere Bitfusion Client on CentOS and Red Hat and Install the vSphere Bitfusion Client on Ubuntu.
- Power off the vSphere Bitfusion client VM.

## Procedure

1. In the vCenter Server inventory, right-click the vSphere Bitfusion client VM and select Bitfusion > Enable Bitfusion.
2. In the Bitfusion Enablement dialog box, select the For a client, this will allow users to run Bitfusion workloads radio button, and click Enable.
3. Power on the client VM.
4. In the virtual machine terminal, add users to the vSphere Bitfusion group by using the `sudo usermod -aG bitfusion username` command.
5. **(Optional) ** Verify that the users were successfully added to the vSphere Bitfusion group.

1. Log out and log in the vSphere Bitfusion virtual machine terminal. Note: If you do not log out and back in to the virtual machine terminal, the new users and their group assignments do not register.
2. In the virtual machine terminal, run the groups command to list users and their associated groups.

```
groups
testuser bitfusion
```

6. **(Optional) ** Verify that the vSphere Bitfusion client is working by listing the available GPUs in the vSphere Bitfusion deployment by running the bitfusion list_gpus command.

```
/home/bitfusion$ bitfusion list_gpus
- server 0 [10.202.8.185:56001]: running 0 tasks
|- GPU 0: free memory 16160 MiB / 16160 MiB
|- GPU 1: free memory 16160 MiB / 16160 MiB
|- GPU 2: free memory 16160 MiB / 16160 MiB
|- GPU 3: free memory 16160 MiB / 16160 MiB
```

## Results

You have successfully enabled the vSphere Bitfusion client.

## What to do next

Start an application in the vSphere Bitfusion client. After the first run, the vSphere Bitfusion client joins the cluster.

**

#####

#####

:

#####

|

x

#####

" "?
