---
title: "Windows 11"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-windows-11-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/guest-operating-system-installation-guide/1-0/windows-operating-systems/windows-11.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "Guest Operating System Installation Guide CHANGE VERSION ** Overview - Introduction to Guest Operating System Installation ** - Windows Operating Systems ** - Windows Server 2025 - Windows Server 2022 - Windows Server 2019 - Windows Server 2016 - Windows 11 - Windows 10 - Windows"
---

# Windows 11

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/guest-operating-system-installation-guide/1-0/windows-operating-systems/windows-11.html (capture: 2026-06-10, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/guest-operating-system-installation-guide/1-0/windows-operating-systems/windows-11.html (Broadcom TechDocs — VMware vSphere, fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Guest Operating System Installation Guide CHANGE VERSION ** Overview

- Introduction to Guest Operating System Installation **

- Windows Operating Systems **

- Windows Server 2025
- Windows Server 2022
- Windows Server 2019
- Windows Server 2016
- Windows 11
- Windows 10
- Windows Server 2012 R2
- Windows Server 2012
- Windows 8.1
- Windows 8
- Windows Server 2008 R2
- Windows 7
- Windows Server 2008
- Windows Vista
- Windows Server 2003
- Windows XP
- Windows 2000

- UNIX and Other Operating Systems **

- Linux Operating Systems **

Windows 11 The Windows 11 documentation covers information on how to install the guest operating system in a virtual machine. For more information about the operating system, refer to the instructions included in the installation media. **

# Windows 11

The Windows 11 documentation covers information on how to install the guest operating system in a virtual machine. For more information about the operating system, refer to the instructions included in the installation media. You can install Windows 11 in a virtual machine by using the corresponding Windows 11 distribution CD.

## Prerequisites

- Read General Guidelines for Supported Guest Operating Systems.
- Configure the vSphere environment with a key provider. For more information, see [Create a Virtual Machine with a Virtual Trusted Platform Module](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/7-0/vsphere-security-7-0/securing-virtual-machines-with-virtual-trusted-platform-module/add-a-virtual-trusted-platform-module-to-a-virtual-machine.html).
- Read the Microsoft System Requirements for [Windows 11](https://www.microsoft.com/en-ie/windows/windows-11?r=1). The DirectX 12 and WDDM 2.0 graphics requirements do not apply to virtual machines.
- To support the guest operating system workloads, create and configure a virtual machine with UEFI firmware. Make sure to enable Secure Boot, vTPM device, and an appropriate amount of virtual CPUs, virtual memory, and virtual storage.
- Use the VMware Paravirtual SCSI (PVSCSI) storage controller.
- Windows 11 version 22H2 contains a PVSCI driver for easy installation of the operating system. You must update this driver to a newer version by using Windows Update or VMware Tools ISO.
- For Windows 11 version 21H2, see Broadcom knowledge base article [84200](https://knowledge.broadcom.com/external/article?legacyId=84200) on how to add the latest PVSCSI driver to Windows ISO or provide the driver to Windows during installation by following the process described in the To install PVSCSI drivers through CD/DVD drive (Recommended) section of Broadcom knowledge base article [1010398](https://knowledge.broadcom.com/external/article?legacyId=1010398).
- For a virtual adapter, select the VMXNET3 adapter.
- Windows 11 version 22H2 contains a driver for VMXNET3 for easy installation of the guest operating system. You must update this driver to a newer version by using Windows Update or VMware Tools ISO.
- For Windows 11 version 21H2, install the VMXNET3 driver through Windows Update or VMware Tools.
- During the VM configuration process, when you select the guest operating system for VMware vSphere 6.7 Update 2, 6.7 Update 3, or vSphere 7.0, if the Windows 11 (64-bit) option is not available, select Windows 10 (64-bit).

## Procedure

1. Attach the Windows 11 ISO image in the VM CD or DVD drive.
2. To start the Windows 11 installation, power on the virtual machine.
3. If Windows Setup displays the following information: "This PC does not meet the minimum system requirements to install this version of Windows", check the virtual machine configuration to meet the Windows 11 system requirements.
4. (Optional) If you use PVSCSI as a default SCSI controller, install the pvscsi driver. For more information, see the To install PVSCSI drivers through CD/DVD drive (Recommended) section of Broadcom knowledge base article [1010398](https://knowledge.broadcom.com/external/article?legacyId=1010398).
5. Follow the prompts to complete the installation.
6. Install VMware Tools.

## Installing VMware Tools in a Windows 11 Guest Operating System

For more information about the VMware Tools installation, see Broadcom knowledge base article [315363](https://knowledge.broadcom.com/external/article/315363).

## Knowledge Base Articles for Windows 11

The following links refer to KB articles on operating system-specific issues.

- For more information about the Windows 11 guest operating system option availability during the virtual machine creation, see Broadcom knowledge base article [85665](https://knowledge.broadcom.com/external/article?legacyId=85665).
- For more information about the list of known issues that are related to the guest operating system, see the [Broadcom Support Portal](https://support.broadcom.com/).

## Broadcom Compatibility Guide

The [Broadcom Compatibility Guide](https://compatibilityguide.broadcom.com/search?program=software&persona=live&column=osVendors&order=asc) lists supported guest and host operating systems and provides related support information. Windows Operating Systems Was this page helpful?

Last Updated April 21, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated April 21, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
