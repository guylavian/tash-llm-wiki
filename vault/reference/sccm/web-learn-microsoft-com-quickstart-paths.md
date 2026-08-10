---
title: "Paths to co-management - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-quickstart-paths
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/comanage/quickstart-paths
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Paths to co-management - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/comanage/quickstart-paths (capture: 2025-03-08, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/comanage/quickstart-paths (Microsoft Learn — Configuration Manager documentation, fetched 2025-03-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/comanage/quickstart-paths.md)

---

#### Share via

---

# Paths to co-management

- Article
- 11/16/2023
-

There are two primary ways for you to set up co-management. It's important to understand the prerequisites for each path. They each require some combination of Microsoft Entra ID, Configuration Manager, Microsoft Intune, and Windows 10 or later.

1.

Auto-enroll existing Configuration Manager-managed devices into Intune

2.

Bootstrap the Configuration Manager client with modern provisioning

Tip

As we talk with our customers that are using Microsoft Intune to deploy, manage, and secure their client devices, we often get questions regarding co-managing devices and Microsoft Entra hybrid joined devices. Many customers confuse these two topics – the first is a management option, while the second is an identity option. See the blog post [Understanding hybrid Microsoft Entra ID and co-management scenarios](https://techcommunity.microsoft.com/t5/microsoft-endpoint-manager-blog/understanding-hybrid-azure-ad-join-and-co-management/ba-p/2221201). This blog aims to clarify Microsoft Entra hybrid join and co-management, how they work together but are not the same thing.

## Path 1: Auto-enroll existing clients

Taking this path can get your existing Configuration Manager-managed devices quickly enrolled into Intune. The management of these devices from Configuration Manager is no different from before you enable co-management. Now you get all the cloud-based benefits. This path is transparent to your users.

Here's what you need to set it up:

- Hybrid Microsoft Entra ID

- One of the following Microsoft Entra hybrid identity options:

- Password hash synchronization with Seamless Single Sign-on (SSO)
- Pass-through authentication with Seamless Single Sign-on (SSO)
- Federated SSO (with Active Directory Federation Services (AD FS))

- Microsoft Entra Connect
- Microsoft Entra ID P1 or P2 license
- Configure Microsoft Entra hybrid join (choose one option):

- For managed domains
- For federated domains

- Client agent setting for Microsoft Entra hybrid join
- Configure auto-enrollment of devices to Intune
- Enable co-management in Configuration Manager

For a tutorial on this path, see Tutorial: Enable co-management for existing Configuration Manager clients.

## Path 2: Bootstrap with modern provisioning

This path is for those devices that are first enrolled with Intune. They are cloud-first devices and use Intune to install the Configuration Manager client.

Here's what you need to set it up:

1. Setup enhanced HTTP
2. Create the cloud services in Azure
3. Configure the management point and clients to use the cloud management gateway
4. Use Intune to deploy the Configuration Manager client

For a tutorial on this path, see Tutorial: Enable co-management for new internet-based devices.

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)
