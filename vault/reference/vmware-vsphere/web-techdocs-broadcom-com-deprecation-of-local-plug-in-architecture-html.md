---
title: "Deprecation of Local Plug-in Architecture"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-deprecation-of-local-plug-in-architecture-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/developing-local-plug-ins-client-sdk/about-this-book-local/deprecation-of-local-plug-in-architecture.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "VMware vSphere SDKs and Tools 8.0 CHANGE VERSION ** Overview - Release Notes ** - An Introduction: Getting Started with vSphere APIs and SDKs ** - vSphere Web Services SDK Developer’s Setup Guide ** - vSphere Web Services SDK Programming Guide ** - VMware Storage Policy SDK Progr"
---

# Deprecation of Local Plug-in Architecture

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/developing-local-plug-ins-client-sdk/about-this-book-local/deprecation-of-local-plug-in-architecture.html (capture: 2026-06-11, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/developing-local-plug-ins-client-sdk/about-this-book-local/deprecation-of-local-plug-in-architecture.html (Broadcom TechDocs — VMware vSphere, fetched 2026-06-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

VMware vSphere SDKs and Tools 8.0 CHANGE VERSION ** Overview

- Release Notes **

- An Introduction: Getting Started with vSphere APIs and SDKs **

- vSphere Web Services SDK Developer’s Setup Guide **

- vSphere Web Services SDK Programming Guide **

- VMware Storage Policy SDK Programming Guide **

- vCenter Single Sign-On Programming Guide **

- Using a Proxy with vSphere Virtual Serial Ports **

- Developing and Deploying vSphere Solutions, vServices, and ESX Agents **

- VMware vSphere Automation REST API Programming Guide **

- VMware vSphere Automation SDKs Programming Guide **

- Developing Remote Plug-ins with the vSphere Client SDK **

- Developing Local Plug-ins with the vSphere Client SDK **

- About This Book **

- Deprecation of Local Plug-in Architecture

- Revision History
- About the vSphere Web Client and the vSphere Client **

- About the vSphere Client **

- vSphere Client SDK Setup **

- Using the vSphere Client SDK Samples **

- Creating a vSphere Client SDK Solution **

- Extension Points in the vSphere Client **

- Using the vSphere Client JavaScript API **

- Using Themes with vSphere Client Plug-ins **

- Developing HTML-Based User Interface Extensions **

- Developing for the vSphere Client Service Layer **

- Creating and Deploying Plug-In Packages **

- Best Practices for Developing Extensions for the vSphere Client **

- VMware Guest SDK Programming Guide **

- Virtual Disk Development Kit (VDDK) Programming Guide **

- HTML Console SDK Programming Guide **

- Getting Started with ESXCLI **

- ESXCLI Concepts and Examples **

- OVF Tool User Guide **

- Help and Support for vSphere SDKs and APIs
- Documentation Legal Notice

Deprecation of Local Plug-in Architecture As of the vSphere 8.0 release, we are announcing the deprecation of the local plug-in architecture. **

# Deprecation of Local Plug-in Architecture

As of the vSphere 8.0 release, we are announcing the deprecation of the local plug-in architecture. The legacy local plug-in architecture was introduced with vSphere 6.5 and is compatible with versions 6.7, 7.0 and relevant updates. Since vSphere 7.0 VMware is not investing in new features for the local plug-ins as their evolution is completed.The remote plug-in architecture was introduced with vSphere 6.7U1 and is compatible with any subsequent version. This is the only architecture that will be supported in future vSphere releases. Starting from version 7.0U1 remote plug-ins have full feature parity with local plug-ins and with vSphere 7.0U3 the capabilities they offer already surpass those of the legacy local plug-ins.Local plug-ins will continue to function in the current release, but certain considerations apply:

- Local plug-ins will no longer be part of the vSphere Client plug-in certification program.
- Local plug-ins must be FIPS-compliant. See [https://developer.vmware.com/docs/13385/preparing-local-plug-ins-for-fips-compliance](https://developer.vmware.com/docs/13385/preparing-local-plug-ins-for-fips-compliance)
- Local plug-ins must bundle third-party libraries and install them in a separate directory. See [https://vdc-download.vmware.com/vmwb-repository/dcr-public/77dd6491-bb96-47f3-8c2e-a5a4655f078b/b916bc3c-0168-4487-a9e5-c89b50373c18/Local-Plugins-Library-Isolation.pdf](https://vdc-download.vmware.com/vmwb-repository/dcr-public/77dd6491-bb96-47f3-8c2e-a5a4655f078b/b916bc3c-0168-4487-a9e5-c89b50373c18/Local-Plugins-Library-Isolation.pdf)

For more information about the deprecation of local plug-in technology, see the following resources:

- [https://core.vmware.com/blog/deprecating-local-plugins-next-step-vsphere-client-extensibility-evolution](https://core.vmware.com/blog/deprecating-local-plugins-next-step-vsphere-client-extensibility-evolution)
- [https://kb.vmware.com/s/article/87880](https://kb.vmware.com/s/article/87880)
- [https://blogs.vmware.com/code/2022/07/15/vsphere-client-sdk-changes-in-the-upcoming-major-release-of-vsphere/](https://blogs.vmware.com/code/2022/07/15/vsphere-client-sdk-changes-in-the-upcoming-major-release-of-vsphere/)

About This Book Was this page helpful?

Last Updated May 5, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated May 5, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
