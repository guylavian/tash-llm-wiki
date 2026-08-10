---
title: "Get started with OpenSSH Server for Windows | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-openssh-install-firstuse-wt-mc-id-m365-mvp-6771-tabs-powershell-pivots-windows-server-2025
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/OpenSSH/openssh_install_firstuse?WT.mc_id=M365-MVP-6771&tabs=powershell&pivots=windows-server-2025
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/OpenSSH/OpenSSH_Install_FirstUse.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access"
---

# Get started with OpenSSH Server for Windows | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/OpenSSH/openssh_install_firstuse?WT.mc_id=M365-MVP-6771&tabs=powershell&pivots=windows-server-2025 (capture: 2026-02-14, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/OpenSSH/openssh_install_firstuse?WT.mc_id=M365-MVP-6771&tabs=powershell&pivots=windows-server-2025 (Microsoft Learn — Windows Server documentation, fetched 2026-02-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/OpenSSH/OpenSSH_Install_FirstUse.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Get started with OpenSSH for Windows

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client)

OpenSSH is a connectivity tool for remote sign-in that uses the SSH protocol. It encrypts all traffic between client and server to eliminate eavesdropping, connection hijacking, and other attacks.

An OpenSSH-compatible client can be used to connect to Windows Server and Windows client devices.

Important

If you downloaded the OpenSSH beta from the GitHub repo at [PowerShell/openssh-portal](https://github.com/PowerShell/openssh-portable), follow the instructions listed there, not the ones in this article. Some information in the Win32-OpenSSH repository relates to prerelease product that might be substantially modified before it's released. Microsoft makes no warranties, express or implied, with respect to the information provided there.

## Prerequisites

Before you start, your computer must meet the following requirements:

-

A device running at least Windows Server 2019 or Windows 10 (build 1809).

-

PowerShell 5.1 or later.

-

An account that is a member of the built-in Administrators group.

### Prerequisites check

To validate your environment, open an elevated PowerShell session and do the following:

-

Enter *winver.exe* and press enter to see the version details for your Windows device.

-

Run `$PSVersionTable.PSVersion`. Verify your major version is at least 5, and your minor version at least 1. Learn more about installing PowerShell on Windows.

-

To check when you're an administrator, run the following command. The output shows `True` when you're a member of the built-in Administrators group.

```
(New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

```

## Enable OpenSSH Server

Beginning with Windows Server 2025, OpenSSH is now installed by default. You can also enable or disable the `sshd` service in Server Manager.

- GUI
- PowerShell

To enable SSHD using Server Manager:

1.

In **Server Manager**, on the navigation pane to the left, select **Local Server**.

2.

In the **Properties** window, locate **Remote SSH Access**.

3.

Select **Disabled** to enable the OpenSSH service.

Note

If you need to allow or restrict specific users or groups from using OpenSSH for remote access, add them to the **OpenSSH Users** user group.

## Install OpenSSH Server & Client

- GUI
- PowerShell

To install the OpenSSH components on Windows Server devices:

1.

Select **Start**, type *Optional Features* in the search box, then select **Optional Features**.

2.

Scan the list to see if the OpenSSH is already installed. If not, at the top of the page, select **Views features**, then:

-

Search for and select **OpenSSH Client**, then select **Add**

-

Search for and select **OpenSSH Server**, then select **Add**

3.

Open the **Services** desktop app. (Select **Start**, type *services.msc* in the search box, and then select the **Services** app or press ENTER.)

4.

In the details pane, double-click **OpenSSH SSH Server**.

5.

On the **General** tab, from the **Startup type** drop-down menu, select **Automatic** and then select **Ok**.

6.

To start the service, select **Start**.

Note

Installing OpenSSH Server creates and enables a firewall rule named `OpenSSH-Server-In-TCP`. This rule allows inbound SSH traffic on port 22. If this rule isn't enabled and this port isn't open, connections are refused or reset.

## Install OpenSSH Server & Client

- GUI
- PowerShell

To install the OpenSSH components on Windows Server devices:

1.

Select **Start**, type *Optional Feature* in the search box, then select **Add an optional feature**.

2.

Scan the list to see if the OpenSSH is already installed. If not, at the top of the page, select **Add a feature**, then:

-

Search for **OpenSSH Client**, then select **Install**

-

Search for **OpenSSH Server**, then select **Install**

3.

Open the **Services** desktop app. (Select **Start**, type *services.msc* in the search box, and then select the **Services** app or press ENTER.)

4.

In the details pane, double-click **OpenSSH SSH Server**.

5.

On the **General** tab, from the **Startup type** drop-down menu, select **Automatic** and then select **Ok**.

6.

To start the service, select **Start**.

Note

Installing OpenSSH Server creates and enables a firewall rule named `OpenSSH-Server-In-TCP`. This rule allows inbound SSH traffic on port 22. If this rule isn't enabled and this port isn't open, connections are refused or reset.

## Install OpenSSH Server & Client

- GUI
- PowerShell

To install the OpenSSH components on Windows Server devices:

1.

Select **Start**, type *Optional Features* in the search box, then select **Optional Features** (also referred to as **Manage optional features**).

2.

Scan the list to see if the OpenSSH is already installed. If not, at the top of the page, select **Add a feature**, then:

-

Search for **OpenSSH Client**, then select **Install**

-

Search for **OpenSSH Server**, then select **Install**

3.

Open the **Services** desktop app. (Select **Start**, type *services.msc* in the search box, and then select the **Services** app or press ENTER.)

4.

In the details pane, double-click **OpenSSH SSH Server**.

5.

On the **General** tab, from the **Startup type** drop-down menu, select **Automatic** and then select **Ok**.

6.

To start the service, select **Start**.

Note

Installing OpenSSH Server creates and enables a firewall rule named `OpenSSH-Server-In-TCP`. This rule allows inbound SSH traffic on port 22. If this rule isn't enabled and this port isn't open, connections are refused or reset.

## Connect to OpenSSH Server

Once installed, you can connect to OpenSSH Server from a Windows or Windows Server device with the OpenSSH client installed. From a PowerShell prompt, run the following command.

```
ssh domain\username@servername

```

Once connected, you get a message similar to the following output.

```
The authenticity of host 'servername (10.00.00.001)' can't be established.
ECDSA key fingerprint is SHA256:(<a large string>).
Are you sure you want to continue connecting (yes/no)?

```

Entering *yes* adds that server to the list of known SSH hosts on your Windows client.

At this point, the service prompts you for your password. As a security precaution, the characters of your password aren't displayed as you enter them.

Once connected, you should see the following Windows command shell prompt:

```
domain\username@SERVERNAME C:\Users\username>

```

## Disable OpenSSH Server

You can disable the `sshd` service in Server Manager.

- GUI
- PowerShell

To disable SSHD using Server Manager:

1.

In **Server Manager**, on the navigation pane to the left, select **Local Server**.

2.

In the **Properties** window, locate **Remote SSH Access**.

3.

Select **Disabled** to disable the OpenSSH service.

Note

If you need to allow or restrict specific users or groups from using OpenSSH for remote access, add them to the **OpenSSH Users** user group.

## Uninstall OpenSSH Server & Client

- GUI
- PowerShell

To uninstall OpenSSH using Windows Settings:

1.

Select **Start**, type *Optional Features* in the search box, then select **Optional feature**.

2.

Scan the list to see if the OpenSSH is installed:

-

Search for and select **OpenSSH Client**, then select **Remove**

-

Search for and select **OpenSSH Server**, then select **Remove**

## Uninstall OpenSSH Server & Client

- GUI
- PowerShell

To uninstall OpenSSH using Windows Settings:

1.

Select **Start**, type *Optional Features* in the search box, then select **Optional features** (also referred to as **Manage optional features** or **See optional feature history**).

2.

In the list, select **OpenSSH Client** or **OpenSSH Server**.

3.

Select **Uninstall**.

If the service was in use when you uninstalled it, you should restart Windows.

## Next steps

Now that you're done installing OpenSSH Server for Windows, here are some articles that can help you learn how to use it:

-

Learn more about using key pairs for authentication in OpenSSH key management

-

Learn more about the OpenSSH Server configuration for Windows

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2025-09-04
