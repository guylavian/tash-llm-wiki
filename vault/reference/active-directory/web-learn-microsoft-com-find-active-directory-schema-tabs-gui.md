---
title: "Find the Current Active Directory Schema Version | Microsoft Learn"
type: reference
domain: active-directory
slug: web-learn-microsoft-com-find-active-directory-schema-tabs-gui
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/find-active-directory-schema?tabs=gui
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/deploy/find-active-directory-schema.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Acce"
---

# Find the Current Active Directory Schema Version | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/find-active-directory-schema?tabs=gui (capture: 2025-10-12, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/find-active-directory-schema?tabs=gui (Microsoft Learn — Active Directory Domain Services, fetched 2025-10-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/identity/ad-ds/deploy/find-active-directory-schema.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Find the current Active Directory schema version

- 2025-07-21
- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info)

An Active Directory (AD) schema is a set of rules that defines what kinds of object classes you can create in an AD forest. For more information, see Active Directory schema (AD DS).

This article walks you through how to find the schema version and Exchange Services schema version that your forest uses.

## Prerequisites

To perform the tasks described in this article, ensure that your environment meets the following requirements:

- Your machine should run Microsoft Exchange Server 2016 or later.
- You must install the Active Directory Domain Services (AD DS) role. To learn more, see Install or uninstall roles, role services, or features.
- The server must be a domain controller (DC).
- Users must be part of the Domain Admins or Enterprise Admins group.

## Finding the schema version

To find the current Active Directory schema version:

Note

The internal root domain used in this demo is **contoso.local**. You need to modify the DC= field to correspond with the AD configuration in your own environment.

Depending on your configuration, you might also need to import the AD PowerShell module by running the `Import-Module ActiveDirectory` command before you can start running AD cmdlets.

- GUI
- CMD
- PowerShell

1.

Open the **Start** menu.

2.

Enter **ADSIEdit.msc**, and then select **Enter** to open **ADSI Edit**.

3.

In the pane on the left side of the window, right-click **ADSI Edit**, and then select **Connect to**.

4.

In the **Connection Settings** window, under **Select a well known Naming Context**, select **Schema**, and then select **OK**.

5.

In the pane on the left side of the window, expand the schema for your DC.

6.

Right-click **CN=Schema,CN=Configuration,DC=contoso,DC=local** and then select **Properties**.

7.

In the **Attribute** list, scroll down until you find the *objectvVersion* attribute. The value is the schema version.

When you finish, use the table in Mapping the objectVersion attribute to find which operating system (OS) version corresponds to your version number.

### Mapping the objectVersion attribute

The following table maps the number shown in the **objectVersion** attribute with its corresponding OS version:

| Version | Operating system
| 91 | Windows Server 2025
| 88 | Windows Server 2022
| 88 | Windows Server 2019
| 87 | Windows Server 2016
| 69 | Windows Server 2012 R2
| 56 | Windows Server 2012
| 47 | Windows Server 2008 R2
| 44 | Windows Server 2008 RTM
| 31 | Windows Server 2003 R2
| 30 | Windows Server 2003 RTM, Windows 2003 Service Pack 1, Windows 2003 Service Pack 2

## Find the current Exchange Schema version

To find the current Exchange Schema version, you can use one of the following methods:

- GUI
- CMD
- PowerShell

1.

Open the **Start** menu.

2.

Enter **ADSIEdit.msc**, and then select **Enter** to open **ADSI Edit**.

3.

In the pane on the left side of the window, right-click **ADSI Edit**, and then select **Connect to**.

4.

In the **Connection Settings** window, under **Select a well known Naming Context**, select **Schema**, and then select **OK**.

5.

In the pane on the left side of the window, expand the schema for your DC.

6.

Select **CN=Schema,CN=Configuration,DC=contoso,DC=local**.

7.

In the pane in the center of the window, scroll down the **Name** list and open **CN=ms-Exch-Schema-Version-Pt**.

8.

In the **Attribute** list, scroll down until you find the *rangeUpper* attribute. The value is the schema version.

When you finish, use the information in Mapping the rangeUpper attribute to determine which version of Exchange Schema corresponds to your attribute value.

### Mapping the rangeUpper attribute

The following articles show how to map the **rangeUpper** attribute value with its corresponding Exchange Schema version:

- Exchange 2016 Active Directory versions
- Exchange 2019 Active Directory versions

## Related content

- Windows Server Active Directory schema updates

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

Was this page helpful?

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources
