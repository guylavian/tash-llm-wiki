---
title: "Introduction to vSphere Networking"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-introduction-to-vsphere-networking-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/7-0/esxcli-concepts-and-examples-7-0/managing-vsphere-networking/introduction-to-vsphere-networking.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "VMware vSphere SDKs and Tools 7.0 CHANGE VERSION Overview - Release Notes ** - vSphere Web Services SDK Developer’s Setup Guide ** - vSphere Web Services SDK Programming Guide ** - CIM SMASH/Server Management API Programming Guide ** - VMware Storage Policy SDK Programming Guide"
---

# Introduction to vSphere Networking

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/7-0/esxcli-concepts-and-examples-7-0/managing-vsphere-networking/introduction-to-vsphere-networking.html (capture: 2026-06-13, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/7-0/esxcli-concepts-and-examples-7-0/managing-vsphere-networking/introduction-to-vsphere-networking.html (Broadcom TechDocs — VMware vSphere, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

VMware vSphere SDKs and Tools 7.0 CHANGE VERSION Overview

- Release Notes **

- vSphere Web Services SDK Developer’s Setup Guide **

- vSphere Web Services SDK Programming Guide **

- CIM SMASH/Server Management API Programming Guide **

- VMware Storage Policy SDK Programming Guide **

- vCenter Single Sign-On Programming Guide **

- Using a Proxy with vSphere Virtual Serial Ports **

- Developing and Deploying vSphere Solutions, vServices, and ESXi Agents **

- vSphere Automation SDKs Programming Guide **

- vCenter Server Management Programming Guide **

- Developing Remote Plug-ins with the vSphere Client SDK **

- Developing Local Plug-ins with the vSphere Client SDK **

- vSphere SDK for Perl Installation Guide **

- vSphere SDK for Perl Programming Guide **

- Guest and HA Application Monitoring SDK Programming Guide **

- Virtual Disk Development Kit Programming Guide **

- Getting Started with ESXCLI **

- ESXCLI Concepts and Examples **

- ESXCLI Commands Overview **

- Managing Hosts **

- Managing Files **

- Managing Storage **

- Managing iSCSI Storage **

- Managing Third-Party Storage Arrays **

- Managing Users **

- Managing Virtual Machines **

- Managing vSphere Networking **

- Introduction to vSphere Networking **

- Networking Using vSphere Standard Switches
- Networking Using vSphere Distributed Switches

- Retrieving Basic Networking Information
- Troubleshoot a Networking Setup
- Setting Up vSphere Networking with vSphere Standard Switches **

- Managing Standard Networking Services in the vSphere Environment
- Setting the DNS Configuration with ESXCLI **

- Setting Up IPsec **

- Manage the ESXi Firewall
- Monitor VXLAN

- Monitoring ESXi Hosts **

- Managing Security **

- Managing Configuration Settings **

- OVF Tool User’s Guide **

- Documentation Legal Notice

Introduction to vSphere Networking At the core of vSphere Networking are virtual switches.

# Introduction to vSphere Networking

At the core of vSphere Networking are virtual switches. vSphere supports standard switches (VSS) and distributed switches (VDS). Each virtual switch has a preset number of ports and one or more port groups. Virtual switches allow your virtual machines to connect to each other and to connect to the outside world.

- When two or more virtual machines are connected to the same virtual switch, and those virtual machines are also on the same port group or VLAN, network traffic between them is routed locally.
- When virtual machines are connected to a virtual switch that is connected to an uplink adapter, each virtual machine can access the external network through that uplink. The adapter can be an uplink connected to a standard switch or a distributed uplink port connected to a distributed switch.

Virtual switches allow your ESXi host to migrate virtual machines with VMware vMotion and to use IP storage through VMkernel network interfaces.

- Using vMotion, you can migrate running virtual machines with no downtime. You cannot enable vMotion with ESXCLI.
- IP storage refers to any form of storage that uses TCP/IP network communication as its foundation and includes iSCSI and NFS for ESXi. Because these storage types are network based, they can use the same VMkernel interface and port group.

The network services that the VMkernel provides (iSCSI, NFS, and vMotion) use a TCP/IP stack in the VMkernel. The VMkernel TCP/IP stack is also separate from the guest operating system's network stack. Each of these stacks accesses various networks by attaching to one or more port groups on one or more virtual switches. Managing vSphere Networking Networking Using vSphere Standard SwitchesNetworking Using vSphere Distributed Switches Was this page helpful?

Last Updated May 12, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated May 12, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
