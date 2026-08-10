---
title: "Active Directory Domain Services overview | Microsoft Learn"
type: reference
domain: active-directory
slug: web-learn-microsoft-com-active-directory-domain-services-overview-utm-source-cyberpath-hq-com-utm-medium-blog-utm-campaign-apts-3a-tactics-2c-techniques-2c-and-procedures-utm-content-active-directory
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview?utm_source=cyberpath-hq.com&utm_medium=blog&utm_campaign=APTs%3A+Tactics%2C+Techniques%2C+and+Procedures&utm_content=Active+Directory
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/get-started/virtual-dc/Active-Directory-Domain-Services-Overview.md) --- --- Note Access to this page requires authorization. You can try signing in or changing di"
---

# Active Directory Domain Services overview | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview?utm_source=cyberpath-hq.com&utm_medium=blog&utm_campaign=APTs%3A+Tactics%2C+Techniques%2C+and+Procedures&utm_content=Active+Directory (capture: 2026-05-18, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview?utm_source=cyberpath-hq.com&utm_medium=blog&utm_campaign=APTs%3A+Tactics%2C+Techniques%2C+and+Procedures&utm_content=Active+Directory (Microsoft Learn — Active Directory Domain Services, fetched 2026-05-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/get-started/virtual-dc/Active-Directory-Domain-Services-Overview.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Active Directory Domain Services overview

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info)

A directory is a hierarchical structure that stores information about objects on a network. A directory service, such as Active Directory Domain Services (AD DS), provides the methods for storing directory data and making this data available to network users and administrators. For example, AD DS stores information about user accounts, such as names, passwords, phone numbers, and so on. AD DS also provides a way for authorized users on the same network to access this information.

AD DS stores information about objects on the network and makes this information easy for administrators and users to find and use. AD DS uses a structured data store as the basis for a logical, hierarchical organization of directory information.

This data store, also known as the directory, contains information about AD DS objects. These objects typically include shared resources such as servers, volumes, printers, and the network user and computer accounts. For more information about the AD DS data store, see Directory data store.

Security is integrated with AD DS through sign-in authentication and access control to objects in the directory. With a single network username and password, administrators can manage directory data and organization throughout their network, and authorized network users can access resources anywhere on the network. Policy-based administration eases the management of even the most complex network. For more information about AD DS security, see Best practices for securing Active Directory.

AD DS also includes:

-

A set of rules, the **schema**, that defines the classes of objects and attributes contained in the directory, the constraints and limits on instances of these objects, and the format of their names. For more information about the schema, see Schema.

-

A **global catalog** that contains information about every object in the directory. Users and administrators can use the catalog to find directory information regardless of the directory domain that actually contains the data. For more information about the global catalog, see Global catalog.

-

A **query and index mechanism**, so that objects and their properties can be published and found by network users or applications. For more information about querying the directory, see Searching in Active Directory Domain Services.

-

A **replication service** that distributes directory data across a network. All domain controllers in a domain participate in replication and contain a complete copy of all directory information for their domain. Any change to directory data is replicated to all domain controllers in the domain. For more information about AD DS replication, see Active Directory Replication Concepts.

## Understand AD DS

This section provides links to core AD DS concepts:

- Active Directory Structure and Storage Technologies
- Domain Controller Roles
- Active Directory Schema
- Managing Trusts
- Active Directory Replication Technologies
- Active Directory Search and Publication Technologies
- DNS Group Policy Settings
- Active Directory Schema Technical Reference

For a detailed list of AD DS concepts, see Understanding Active Directory.

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2025-03-11
