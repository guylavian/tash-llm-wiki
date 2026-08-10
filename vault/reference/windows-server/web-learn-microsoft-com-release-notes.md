---
title: "Release Documentation for Windows Server Essentials | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-release-notes
tier: reference
source: https://learn.microsoft.com/en-US/windows-server-essentials/get-started/release-notes
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Release Documentation for Windows Server Essentials | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-US/windows-server-essentials/get-started/release-notes (capture: 2023-12-03, via wayback).
> Cite as `web:https://learn.microsoft.com/en-US/windows-server-essentials/get-started/release-notes (Microsoft Learn — Windows Server documentation, fetched 2023-12-03)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/get-started/release-notes.md)

# Release Documentation for Windows Server Essentials

- Article
- 05/19/2022
-

>

Applies To: Windows Server 2016 Essentials

Welcome to the Release Documentation for the Windows Server 2016 Essentials server software. This topic contains information about issues that you may encounter when you install and run the Windows 2016 Server Essentials server software. You should review this topic before you install and run Windows Server 2016 Essentials in your network.

## Client computers

### Install all available Critical and Security updates from Windows Update

Before you connect a client computer to the server, make sure that you open Windows Update on the client computer and install all available critical and security updates.

### Client computer restore may not succeed after migration to Windows 10

After updating a client computer from Windows 8.1 to Windows 10, client computer restore may not function correctly. You'll need to reconnect the client to the Windows Server 2016 Essentials.

## Enabling TLS 1.2 for Windows Server Essentials

In order to comply with the latest compliance standards for the Federal Risk and Authorization Management Program (FedRAMP), Microsoft plans to disable Transport Layer Security (TLS) versions 1.1 and 1.0 and enable TLS 1.2 in Windows Server Essentials. This would be done for both Client and Server computers.

To enable TLS 1.2, see How to enable TLS 1.2 on clients.

---

## Additional resources
