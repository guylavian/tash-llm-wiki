---
title: "What's New in Windows Server 2016 Essentials | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-what-s-new
tier: reference
source: https://learn.microsoft.com/en-us/windows-server-essentials/get-started/what-s-new
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# What's New in Windows Server 2016 Essentials | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server-essentials/get-started/what-s-new (capture: 2024-12-07, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server-essentials/get-started/what-s-new (Microsoft Learn — Windows Server documentation, fetched 2024-12-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/get-started/what-s-new.md)

---

#### Share via

---

# What's New in Windows Server 2016 Essentials

- Article
- 05/19/2022
-

>

Applies To: Windows Server 2016 Essentials

Following are new and enhanced features in Windows Server 2016 Essentials.

## Integration with Azure Site Recovery Services

**What it does** --®When a virtual machine that is protected fails, or the host server that the protected virtual machine runs on fails, failing-over with Azure Site Recovery Services maintains business continuity until the on premises virtual machine or host server is repaired and available.

**How it works** -- Azure Site Recovery Services, offered in Microsoft Azure, enables real-time replication of your virtual machines (VM) to a backup vault in Azure. In the event that your server or site goes down due to a hardware or other failure, you can fail-over with Azure Site Recovery Services so that the VM image stored in your backup vault will be provisioned as a running VM in Azure. Combined with an Azure Virtual network, client PCs that previously connected to the on-premises server will transparently connect to the server running in Azure.

## Integration with Azure Virtual network

**What it does**-- As organizations make their way to cloud computing, they rarely move all of their resources at one time. Rather, they move some resources to the cloud and keep some on premises. That way, it's easy to move an organization to the cloud in stages over time. Azure virtual Network integration provides the network infrastructure that makes that process seamless and manageable.

**How it works** -- Azure Virtual networking is a service offered in Microsoft Azure that enables organizations to create a point-to-point (P2P) or site-to-site (S2S) virtual private network that makes the resources that are running in Azure (such as virtual machines and storage) look as though they are on the local network for seamless application and resource access.

## Support for Larger Deployments

Some larger small businesses need more functionality and capacity to implement Windows Server Essentials effectively. Windows Server 2016 Essentials provides increased manageability of domains, users and devices by adding support for larger deployments with:

- multiple domains
- multiple domain controllers
- ability to specify a designated domain controller

See also

- Get started with Windows Server Essentials
