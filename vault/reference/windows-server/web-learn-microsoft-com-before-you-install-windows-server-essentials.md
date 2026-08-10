---
title: "Before You Install Windows Server Essentials | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-before-you-install-windows-server-essentials
tier: reference
source: https://learn.microsoft.com/en-us/windows-server-essentials/install/before-you-install-windows-server-essentials
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Before You Install Windows Server Essentials | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server-essentials/install/before-you-install-windows-server-essentials (capture: 2024-12-07, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server-essentials/install/before-you-install-windows-server-essentials (Microsoft Learn — Windows Server documentation, fetched 2024-12-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/install/Before-You-Install-Windows-Server-Essentials.md)

---

#### Share via

---

# Before You Install Windows Server Essentials

- Article
- 05/19/2022
-

>

Applies To: Windows Server 2016 Essentials, Windows Server 2012 R2 Essentials, Windows Server 2012 Essentials

## Before you begin your installation of Windows Server Essentials, perform the following tasks:

- **Ensure that your computer meets the minimum hardware requirements**. This includes determining if you need additional hardware and verifying that the drivers for your hardware are supported by Windows Server Essentials. For more information, see System Requirements for Windows Server Essentials.

Important

Before you install Windows Server Essentials on a pre-existing computer, we recommend that you fully format and then repartition the hard disks of the pre-existing computer. By formatting and repartitioning the hard disks, you remove the possibility that hidden partitions remain on the hard disks.

-

**Prepare your network** To prepare your network to install Windows Server Essentials, do the following:

-

**Upgrade operating system on your client computers** Windows Server Essentials supports the following operating systems: Windows 8, Windows 7, Windows 10, and Macintosh OS X Lion or greater. These operating systems provide the necessary security features, reliability, performance, and functionality for the local network.

-

**Configure your router** Verify that your router is configured as follows:

-

The UPnP framework is enabled on your router.

-

The Dynamic Host Configuration Protocol (DHCP) Server service for the LAN can be enabled or disabled. Windows Server Essentials ensures that DHCP is not running on both the server and the router ? when DHCP is enabled on the router, DHCP is not enabled on the server during installation.

-

You have an IP address for the external interface of your router, which is supplied by your Internet service provider (ISP). The IP address can be dynamically assigned by the DHCP Server service at your ISP, or you must manually configure a static IP address by using the router management console.

-

If your Internet connection requires a user name and password, also called Point-to-Point Protocol over Ethernet (PPPoE), these settings are configured on your router, even if the device supports the UPnP framework.

-

The router is connected to the LAN and the Internet, it is turned on, and it is functioning properly.

If your router does not support the UPnP framework, or if your router cannot be configured during installation, you must manually configure it with the settings for your network. Ensure that the following ports are open and are directed to the IP address of the Destination Server:

| Port Number | Application
| Port 80 | HTTP Web traffic
| Port 443 | HTTPS Web traffic
-

**Read the Windows Server Essentials release documentation**. The release documentation contains the latest information that may be critical to properly installing and configuring Windows Server Essentials. To view or print release documentation, see Release Documentation for Windows Server Essentials.

## Additional References

- Install Windows Server Essentials
