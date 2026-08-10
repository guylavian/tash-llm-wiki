---
title: "Install the vSphere Bitfusion Client on CentOS and Red Hat"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-75652354-8298-4f9b-bd0c-73269aa293b8-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-75652354-8298-4F9B-BD0C-73269AA293B8.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can install the vSphere Bitfusion client on CentOS and Red Hat. Prerequisites - Verify that the version of your CentOS or Red Hat operating system is supported. See Installing the vSphere Bitfusion Client. - Verify that the version of the vSphere Bitfusion client you install"
---

# Install the vSphere Bitfusion Client on CentOS and Red Hat

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-75652354-8298-4F9B-BD0C-73269AA293B8.html (capture: 2021-04-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Install-Guide/GUID-75652354-8298-4F9B-BD0C-73269AA293B8.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-04-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can install the vSphere Bitfusion client on CentOS and Red Hat.

##

## Prerequisites

- Verify that the version of your CentOS or Red Hat operating system is supported. See Installing the vSphere Bitfusion Client.
- Verify that the version of the vSphere Bitfusion client you install is the same as the version of your vSphere Bitfusion servers or earlier. See Upgrading vSphere Bitfusion.

## Procedure

1. For CentOS, install the Extra Packages for Enterprise Linux (EPEL), an additional package repository that provides access to install packages for commonly used software.

```
sudo yum install -y epel-release
```

2. Add the public key for VMware Bitfusion to the GNU Privacy Guard (GPG).

```
sudo rpm --import https://packages.vmware.com/bitfusion/vmware.bitfusion.key
```

3. Download your vSphere Bitfusion client version.
4. Install the client package by running the `sudo yum install -y ./bitfusion_client_version` command, where bitfusion_client_version is the filename of the vSphere Bitfusion client. For example, `sudo yum install -y ./bitfusion-client-centos8-2.5.0-10.x86_64.rpm`.
5. **(Optional) ** Verify the version of the vSphere Bitfusion client.

```
bitfusion version
Bitfusion version 2.5.0
```

## What to do next

Enable the vSphere Bitfusion client on the client virtual machine (VM). See Enable the vSphere Bitfusion Client. If the client is not installed on a VM that is a part of the same vCenter Server instance as the servers, see Generate a Client Authentication Token.

**

#####

#####

:

#####

|

x

#####

" "?
