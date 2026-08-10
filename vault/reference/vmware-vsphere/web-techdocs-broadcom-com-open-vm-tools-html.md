---
title: "Open VM Tools"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-open-vm-tools-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-0-0/vmware-tools-administration-12-0-0/introduction-to-vmware-tools/open-vm-tools.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "VMware Tools 12.0.0 CHANGE VERSION ** Overview - Release Notes ** - VMware Tools Administration ** - Introduction to VMware Tools ** - VMware Tools Services - VMware Tools Lifecycle Management - VMware Tools Device Drivers - VMware User Process - Open VM Tools - Operating System"
---

# Open VM Tools

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-0-0/vmware-tools-administration-12-0-0/introduction-to-vmware-tools/open-vm-tools.html (capture: 2026-06-11, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-0-0/vmware-tools-administration-12-0-0/introduction-to-vmware-tools/open-vm-tools.html (Broadcom TechDocs — VMware vSphere, fetched 2026-06-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

VMware Tools 12.0.0 CHANGE VERSION ** Overview

- Release Notes **

- VMware Tools Administration **

- Introduction to VMware Tools **

- VMware Tools Services
- VMware Tools Lifecycle Management
- VMware Tools Device Drivers
- VMware User Process
- Open VM Tools
- Operating System Specific Packages for Linux Guest Operating Systems

- Installing VMware Tools **

- Upgrading VMware Tools **

- Installing and Automatically Upgrading VMware Tools Component
- Configuring VMware Tools Components **

- Uninstalling VMware Tools
- Configuring Customer Experience Improvement Program **

- VMware Tools Install and Upgrade Issues **

- Troubleshooting VMware Tools Components **

- VMware Tools FAQs

- Published Windows Drivers **

- Documentation Legal Notice

Open VM Tools Open VM Tools (open-vm-tools) is the open source implementation of VMware Tools for Linux guest operating systems. **

# Open VM Tools

Open VM Tools (open-vm-tools) is the open source implementation of VMware Tools for Linux guest operating systems. The open-vm-tools suite is bundled with some Linux operating systems and is installed as a part of the OS, eliminating the need to separately install the suite on guest operating systems. All leading Linux vendors support the open-vm-tools suite on vSphere, Workstation, and Fusion, and bundle open-vm-tools with their product releases. For information about OS compatibility check for the open-vm-tools suite, see the VMware Compatibility Guide at [http://www.vmware.com/resources/compatibility](http://www.vmware.com/resources/compatibility). Use of open-vm-tools with a OS distribution which is not listed under VMware Compatibility Guide must be certified by VMware. Bundling open-vm-tools with Linux OS releases reduces virtual machine downtime because all updates to the open-vm-tools suite are included with the OS maintenance patches and updates. You do not have to maintain separate maintenance cycles for open-vm-tools suite updates. This is also applicable for VMware guest operating system drivers. In some cases, open-vm-tools is installed by default when you install your guest operating systems. In other cases, the open-vm-tools suite is not installed by default, unless specifically selected during installation. Follow the installation instructions provided by your OS vendor for your specific release or check the partner Web site at [http://partnerweb.vmware.com/GOSIG/home.html](http://partnerweb.vmware.com/GOSIG/home.html). VMware fully supports open-vm-tools that are developed in collaboration with OS vendors and open source communities and recommends using open-vm-tools that are redistributed by your OS vendors. For support on open-vm-tools, you must contact the Linux OS vendors.

## Open VM Tools Packages

For better managing guest operating systems, the open-vm-tools suite includes the following packages:

- The core open-vm-tools package contains the core open-vm-tools user space utilities, application programs, and libraries, including vmtoolsd, to help effectively manage communication between your host and guest OSs. This package includes features as, synchronizing guest OS clocks with the virtualization platform, transferring files between hosts and guests, sending heartbeat information from guest OSs to the virtualization infrastructure to support vSphere High Availability (HA), publishing resource utilization and networking information of the guest OSs to the virtualization platform, and so on.
- The open-vm-tools-desktop package is optional and includes additional user programs and libraries to improve the interactive functionality of desktop operations of your virtual machines. The package enables you to resize a guest display to match its host console window or the VMware Remote Console Window for vSphere. The package also allows you to copy and paste between host and guest OSs, as well as to drag and drop between guests and a host for the VMware Workstation and VMware Fusion products.
- The open-vm-tools-devel package contains libraries and additional documentation for developing vmtoolsd plug-ins and applications.
- The open-vm-tools-debuginfo package contains the source code for open-vm-tools and binary files. For the latest copy of the Open VM Tools source code, see the GitHub Web site at [https://github.com/vmware/open-vm-tools](https://github.com/vmware/open-vm-tools).

List of operating systems with open-vm-tools

- Red Hat Enterprise Linux 7.0 and later releases
- SUSE Linux Enterprise 12 and later releases
- Ubuntu 14.04 and later releases
- CentOS 7 and later releases
- FreeBSD 10.3, 10.4 & 11.1
- Debian 7.x and later releases
- Oracle Linux 7 and later
- Fedora 19 and later releases
- openSUSE 11.x and later releases

To manually install open-vm-tools on a FreeBSD virtual machine, see [FreeBSD 10.x](http://partnerweb.vmware.com/GOSIG/FreeBSD_10x.html) and [FreeBSD 11.x](http://partnerweb.vmware.com/GOSIG/FreeBSD_11x.html) . If you use an open-vm-tools, the VMware Tools status is Guest Managed on the virtual machine Summary tab. The status Guest Managed means that you cannot use the vCenter Server to manage VMware Tools and you cannot use vSphere Update Manager to upgrade VMware Tools. For information about the open-vm-tools support policy and availability, see the VMware knowledge base article at [http://kb.vmware.com/kb/2073803](http://kb.vmware.com/kb/2073803). Introduction to VMware Tools Was this page helpful?

Last Updated May 7, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated May 7, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
