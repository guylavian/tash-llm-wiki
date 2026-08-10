---
title: "Install Azure PowerShell on Linux | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-install-azps-linux-view-azps-15-3-0-viewfallbackfrom-azps-12-4-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/install-azps-linux?view=azps-15.3.0&viewFallbackFrom=azps-12.4.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/install-azps-linux.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page re"
---

# Install Azure PowerShell on Linux | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/install-azps-linux?view=azps-15.3.0&viewFallbackFrom=azps-12.4.0 (capture: 2026-02-09, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/install-azps-linux?view=azps-15.3.0&viewFallbackFrom=azps-12.4.0 (Microsoft Learn — PowerShell documentation, fetched 2026-02-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/install-azps-linux.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Install Azure PowerShell on Linux

This article explains how to install the Az PowerShell module from the PowerShell Gallery on Linux.

The Az PowerShell module is a rollup module. Installing it downloads the generally available Az PowerShell modules and makes their cmdlets available for use.

## Prerequisites

- Install a supported version of PowerShell version 7 or higher

## Installation

Open the Terminal or other shell host application and run `pwsh` to start PowerShell.

Use the Install-Module cmdlet to install the Az PowerShell module:

```
Install-Module -Name Az -Repository PSGallery -Force

```

## Update the Az PowerShell module

Use the Update-Module cmdlet to update to the latest version of the Az PowerShell module:

```
Update-Module -Name Az -Force

```

Updating the Az PowerShell module using `Update-Module` doesn't remove old versions of the Az PowerShell module from your system.

## Uninstallation

To remove the Az PowerShell module from your system, see Uninstall the Azure PowerShell module.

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

To file an issue about the Az PowerShell module, see [file an issue on GitHub](https://github.com/Azure/azure-powershell/issues). To provide feedback from within a PowerShell session, use the Send-Feedback cmdlet.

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

- Last updated on 2026-02-03
