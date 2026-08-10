---
title: "vCenter Single Sign-On Programming Guide"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-vcenter-single-sign-on-programming-guide-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/vcenter-single-sign-on-programming-guide.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "VMware vSphere SDKs and Tools 8.0 CHANGE VERSION ** Overview - Release Notes ** - An Introduction: Getting Started with vSphere APIs and SDKs ** - vSphere Web Services SDK Developer’s Setup Guide ** - vSphere Web Services SDK Programming Guide ** - VMware Storage Policy SDK Progr"
---

# vCenter Single Sign-On Programming Guide

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/vcenter-single-sign-on-programming-guide.html (capture: 2026-06-10, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/vcenter-single-sign-on-programming-guide.html (Broadcom TechDocs — VMware vSphere, fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

VMware vSphere SDKs and Tools 8.0 CHANGE VERSION ** Overview

- Release Notes **

- An Introduction: Getting Started with vSphere APIs and SDKs **

- vSphere Web Services SDK Developer’s Setup Guide **

- vSphere Web Services SDK Programming Guide **

- VMware Storage Policy SDK Programming Guide **

- vCenter Single Sign-On Programming Guide **

- Single Sign-On in the vSphere Environment **

- vCenter Single Sign-On API Reference **

- vCenter Single Sign-On Client Example (JAX-WS) **

- LoginByToken Example (JAX-WS) **

- Using a Proxy with vSphere Virtual Serial Ports **

- Developing and Deploying vSphere Solutions, vServices, and ESX Agents **

- VMware vSphere Automation REST API Programming Guide **

- VMware vSphere Automation SDKs Programming Guide **

- Developing Remote Plug-ins with the vSphere Client SDK **

- Developing Local Plug-ins with the vSphere Client SDK **

- VMware Guest SDK Programming Guide **

- Virtual Disk Development Kit (VDDK) Programming Guide **

- HTML Console SDK Programming Guide **

- Getting Started with ESXCLI **

- ESXCLI Concepts and Examples **

- OVF Tool User Guide **

- Help and Support for vSphere SDKs and APIs
- Documentation Legal Notice

vCenter Single Sign-On Programming Guide vCenter Single Sign-On Programming Guide describes how to use the VMware® vCenter Single Sign-On API. **

# vCenter Single Sign-On Programming Guide

vCenter Single Sign-On Programming Guide describes how to use the VMware® vCenter Single Sign-On API. VMware provides different APIs and SDKs for different applications and goals. The vCenter Single Sign-On SDK supports the development of vCenter clients that use SAML token authentication for access to vSphere environments.

## Revision History

This book is revised with each release of the product or when necessary. A revised version can contain minor or major changes. The Revision History table summarizes the significant changes in each version of this book. Revision History
| Revision Date | Description
| 11 OCT 2022 | vSphere 8.0 release.

- NET content removed.

| 06 OCT 2020 | Update for the vSphere 7.0 Update 1 release.
| 02 APR 2020 | Update for the vSphere 7.0 release.
| 17Apr2018 | Updates for the vSphere 6.7 release.
| 15Nov2016 | vSphere 6.5 release; vCenter Single Sign-On V2.0. Updated information about session creation sequence.
| 12Mar2015 | vSphere 6.0 release; vCenter Single Sign-On V2.0. Updated Chapter 6, “LoginByToken Example (JAX-WS),” to reflect the change in session logic. Updated the STS Service specification in the SSO server URL.
| 19Sep2013 | vSphere 5.5 release; vCenter Single Sign-On V2.0. Added documentation for C# (.NET) samples.
| 08Nov2012 | vCenter Single Sign-On SDK V1.0 documentation update – changed SOAP envelope description to identify SSL/TLS (Transport Layer Security) correctly.
| 10Sep2012 | vCenter Single Sign-On SDK V1.0 documentation.

## Intended Audience

This book is intended for anyone who needs to develop applications using the vCenter Single Sign-On SDK. An understanding of Web Services technology and some programming background in one of the stub languages (Java or C#) is required. Single Sign-On in the vSphere EnvironmentvCenter Single Sign-On API ReferencevCenter Single Sign-On Client Example (JAX-WS)LoginByToken Example (JAX-WS) Was this page helpful?

Last Updated May 5, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated May 5, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
