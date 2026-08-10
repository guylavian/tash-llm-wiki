---
title: "Configure Windows Server Core Windows Update | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-server-core-servicing
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-servicing
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/server-core/server-core-servicing.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page"
---

# Configure Windows Server Core Windows Update | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-servicing (capture: 2026-07-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/server-core/server-core-servicing (Microsoft Learn — Windows Server documentation, fetched 2026-07-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/server-core/server-core-servicing.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Configure Windows Server Core Windows Update

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client)

Configuring Windows Update settings on a Windows Server Core installation can be performed using the SConfig menu or via the command line. This article describes the steps and commands needed to configure the Windows Update settings. Server Core allows for Windows updates to be installed in the following ways:

-

**Using automatic Windows Update** or with **Windows Server Update Services** (WSUS). By using Windows Update, either automatically or with the WSUS command-line tool, you can service servers running a Server Core installation.

-

**Manually**. Even in organizations that don't use Windows update or WSUS, you can apply updates manually.

## Prerequisites

- Your device must have an active internet connection.
- The user account performing Windows updates should be a member of the **Administrators**, **Domain Admins**, or **Enterprise Admins** group.
- If the server is a member of a domain, the Windows Update Agent must be configured properly through Group Policy. Server Core devices only support option 4, **Auto download and schedule the install**, as mentioned in Configuring Automatic Updates by using Group Policy. See also the [Group Policy Settings Reference for Windows and Windows Server](https://www.microsoft.com/download/details.aspx?id=25250).

## View the installed updates

Before you add a new update to Server Core, check that the latest Windows updates are installed by running one of the following commands:

```
Get-Hotfix | Sort-Object InstalledOn

```

```
Get-ComputerInfo -Property OsHotFixes

```

```
systeminfo

```

```
wmic qfe list

```

## Configure Windows updates via SConfig

Beginning with Windows Server 2002, the SConfig menu loads once you sign in. If the SConfig menu doesn't appear, run `sconfig` and select **Enter**. Once the menu loads, perform the following steps to configure your settings:

1.

Type **5**, select **Enter**. Select one of these options, then select **Enter**.

1. **1**) Automatic
2. **2**) Download only
3. **3**) Manual

2.

Type **6**, select **Enter**. Select one of these options, then select **Enter**.

1. **1**) All quality updates
2. **2**) Recommended quality updates only
3. **3**) Feature updates

## Configure Windows updates via command line

- Command Prompt
- PowerShell

Tip

VBScript is deprecated. VBScript remains available as a feature on demand (FoD) and is preinstalled in Windows Server 2025, however consider using PowerShell or the SConfig menu to configure Windows Update settings. To learn more about the deprecation of VBScript, see [https://techcommunity.microsoft.com/blog/windows-itpro-blog/vbscript-deprecation-timelines-and-next-steps/4148301](https://techcommunity.microsoft.com/blog/windows-itpro-blog/vbscript-deprecation-timelines-and-next-steps/4148301).

To verify the current Windows Update setting, run the following command:

```
%systemroot%\system32\cscript %systemroot%\system32\scregedit.wsf /AU /v

```

To enable automatic updates, run the following command:

```
Net stop wuauserv
%systemroot%\system32\cscript %systemroot%\system32\scregedit.wsf /AU /v 4
Net start wuauserv

```

To disable automatic updates, run the following command:

```
Net stop wuauserv
%systemroot%\system32\cscript %systemroot%\system32\scregedit.wsf /AU /v 1
Net start wuauserv

```

To force Windows Update to immediately detect and install any available updates, run the following command:

```
wuauclt /detectnow

```

Depending on the updates that are installed, you might need to restart the computer. The system doesn't notify which updates require a reboot. To determine if the installation process completed, open **Task Manager** by running `taskmgr` and verify that either the **wuauclt**, or **Trusted Installer** processes aren't actively running.

## Manually apply a Windows Server update

To remove the Latest Cumulative Update (LCU) after installing the combined Servicing Stack Updates (SSU) and LCU package, use the `Remove-WindowsPackage` cmdlet or the `Dism /Remove-Package` command line option with the LCU package name as the argument. You can find the package name by using this command: DISM /online /get-packages.

Download the `.msu` update file and pick your preferred method to install the update.

- PowerShell
- Dism

From an elevated PowerShell prompt, run the following command:

```
Add-WindowsPackage -Online -Path "<folder_path>" -PackagePath "\<update_file>.msu" -PreventPending

```

The `-PreventPending` parameter skips the installation of the package if the package or Windows image has pending online actions.

To manually uninstall an update, first determine the update name by running the following command:

```
Get-WindowsPackage -online -PackageName "*KB<NUM>*"

```

Then, run the following command to uninstall the update:

```
Remove-WindowsPackage -Online -PackageName "<package_name>"

```

## Update with Azure Update Manager

You can also update your Windows Server Core installation using Azure Update Manager from the Azure portal.

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2025-03-10
