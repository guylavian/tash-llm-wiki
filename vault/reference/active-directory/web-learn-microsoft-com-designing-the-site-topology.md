---
title: "Designing the Site Topology | Microsoft Learn"
type: reference
domain: active-directory
slug: web-learn-microsoft-com-designing-the-site-topology
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/designing-the-site-topology
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/plan/Designing-the-Site-Topology.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page r"
---

# Designing the Site Topology | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/designing-the-site-topology (capture: 2026-07-21, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/designing-the-site-topology (Microsoft Learn — Active Directory Domain Services, fetched 2026-07-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/plan/Designing-the-Site-Topology.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Designing the Site Topology

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info)

A directory service site topology is a logical representation of your physical network. Designing a site topology for Active Directory Domain Services (AD DS) involves planning for domain controller placement and designing sites, subnets, site links, and site link bridges to ensure efficient routing of query and replication traffic.

Designing a site topology helps you efficiently route client queries and Active Directory replication traffic. A well-designed site topology helps your organization achieve the following benefits:

-

Minimize the cost of replicating Active Directory data.

-

Minimize administrative efforts that are required to maintain the site topology.

-

Schedule replication that enables locations with slow or dial-up network links to replicate Active Directory data during off-peak hours.

-

Optimize the ability of client computers to locate the nearest resources, such as domain controllers and Distributed File System (DFS) servers. This helps to reduce network traffic over slow wide area network (WAN) links, improve logon and logoff processes, and speed up file download operations.

Before you begin to design your site topology, you must understand your physical network structure. In addition, you must first design your Active Directory logical structure, including the administrative hierarchy, forest plan, and domain plan for each forest. You must also complete your Domain Name System (DNS) infrastructure design for AD DS. For more information about designing your Active Directory logical structure and DNS infrastructure, see Designing the Logical Structure for Windows Server 2008 AD DS.

After you complete your site topology design, you must verify that your domain controllers meet the hardware requirements for Windows Server 2008 Standard , Windows Server 2008 Enterprise , and Windows Server 2008 Datacenter .

## In this guide

-

Understanding Active Directory Site Topology

-

Collecting Network Information

-

Planning Domain Controller Placement

-

Creating a Site Design

-

Creating a Site Link Design

-

Creating a Site Link Bridge Design

-

Finding Additional Resources for Windows Server 2008 Active Directory Site Topology Design

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2025-05-12
