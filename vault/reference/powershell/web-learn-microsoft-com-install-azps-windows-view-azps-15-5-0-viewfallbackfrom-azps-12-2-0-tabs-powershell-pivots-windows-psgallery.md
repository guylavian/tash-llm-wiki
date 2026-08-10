---
title: "Install Azure PowerShell on Windows | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-install-azps-windows-view-azps-15-5-0-viewfallbackfrom-azps-12-2-0-tabs-powershell-pivots-windows-psgallery
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/install-azps-windows?view=azps-15.5.0&viewFallbackFrom=azps-12.2.0&tabs=powershell&pivots=windows-psgallery
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.5.0/install-azps-windows.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page"
---

# Install Azure PowerShell on Windows | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/install-azps-windows?view=azps-15.5.0&viewFallbackFrom=azps-12.2.0&tabs=powershell&pivots=windows-psgallery (capture: 2026-04-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/install-azps-windows?view=azps-15.5.0&viewFallbackFrom=azps-12.2.0&tabs=powershell&pivots=windows-psgallery (Microsoft Learn — PowerShell documentation, fetched 2026-04-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.5.0/install-azps-windows.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Install Azure PowerShell on Windows

The Az PowerShell module is a rollup module. Installing the Az PowerShell module downloads the generally available modules and makes their cmdlets available for use.

The recommended installation method and PowerShell version for the Az PowerShell module:

- Install from the PowerShell Gallery
- Use with PowerShell version 7 or higher

This article explains how to install the Az PowerShell module on Windows from the PowerShell Gallery.

## Prerequisites

-

Run the following command from PowerShell to determine your PowerShell version:

```
$PSVersionTable.PSVersion

```

-

Determine if you have the AzureRM PowerShell module installed:

```
Get-Module -Name AzureRM -ListAvailable

```

Important

If you have the AzureRM PowerShell module installed, see Az and AzureRM coexistence before proceeding.

- PowerShell 7
- Windows PowerShell

- Install a supported version of PowerShell version 7 or higher

-

Set the PowerShell execution policy to remote signed or less restrictive

-

Check the PowerShell execution policy:

```
Get-ExecutionPolicy -List

```

-

Set the PowerShell execution policy to remote signed:

```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

```

For more information about execution policies, see about_Execution_Policies.

## Installation

Use the Install-Module cmdlet to install the Az PowerShell module:

```
Install-Module -Name Az -Repository PSGallery -Force

```

## Update the Az PowerShell module

Use Update-Module to update to the latest version of the Az PowerShell module:

```
Update-Module -Name Az -Force

```

Updating the Az PowerShell module using `Update-Module` doesn't remove old versions of the Az PowerShell module from your system.

## Uninstallation

To remove the Az PowerShell module, see Uninstall the Azure PowerShell module.

This article explains how to install the Az PowerShell module on Windows using an MSI installer. The MSI installer is provided for environments where the PowerShell Gallery might be blocked by a firewall, or an offline installer is needed.

Important

The MSI installation option can only be used to install the Az PowerShell module for use with Windows PowerShell 5.1.

## Prerequisites

-

Run the following command from PowerShell to determine your PowerShell version:

```
$PSVersionTable.PSVersion

```

-

Determine if you have the AzureRM PowerShell module installed

```
Get-Module -Name AzureRM -ListAvailable

```

Important

If you have the AzureRM PowerShell module installed, see Az and AzureRM coexistence before proceeding.

-

Update to Windows PowerShell 5.1

-

Install .NET Framework 4.7.2 or later

-

Set the PowerShell script execution to remote signed or less restrictive

-

Check the PowerShell execution policy:

```
Get-ExecutionPolicy -List

```

-

Set the PowerShell execution policy to remote signed:

```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

```

For more information about execution policies, see [about_Execution_Policies][execution-poliicies].

## Installation and update

The MSI package for Azure PowerShell is available from [GitHub][azps-github]:

1. Visit [github.com/Azure/azure-powershell/releases](https://github.com/Azure/azure-powershell/releases)
2. Locate the most recent Az PowerShell module. They're listed chronologically with no name. For example, `13.3.0`
3. Scroll down to the end of the patch notes and select the arrow next to "Assets" to reveal the MSI options.
4. Select the Az-Cmdlets MSI of your choice to start the download

The installer automatically removes older versions of the Az PowerShell module that were installed using an MSI. The MSI package installs modules in `"${env:ProgramFiles}\WindowsPowerShell\Modules"`

## Sign in

To start managing your Azure resources with the Az PowerShell module, launch a PowerShell session and run `Connect-AzAccount` to sign in to Azure:

```
Connect-AzAccount

```

Use your Azure account login credentials to log into the browser window that opens.

You need to repeat this step for every new PowerShell session you start. To learn how to persist your Azure sign-in across PowerShell sessions, see Azure PowerShell context objects.

## Troubleshooting

For solutions to common installation issues with the Az PowerShell module, see Troubleshoot installation problems with the Az PowerShell module.

## Provide feedback

To file an issue about the Az PowerShell module, see: [File an issue on GitHub](https://github.com/Azure/azure-powershell/issues)

To provide feedback from within a PowerShell session, use the Send-Feedback cmdlet.

## Next Steps

To learn more about managing your Azure resources with the Az PowerShell module, see Get Started with Azure PowerShell.

Collaborate with us on GitHub The source for this content can be found on GitHub, where you can also create and review issues and pull requests. For more information, see [our contributor guide](https://learn.microsoft.com/powershell/azure/azps-docs-style-guide).

Azure PowerShell

Open a documentation issue [Provide product feedback](https://github.com/Azure/azure-powershell/issues/new/choose)

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2026-04-07
