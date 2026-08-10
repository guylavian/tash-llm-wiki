---
title: "Get started with Azure PowerShell | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-get-started-azureps-view-azps-15-4-0-viewfallbackfrom-azps-15-2-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/get-started-azureps?view=azps-15.4.0&viewFallbackFrom=azps-15.2.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.4.0/get-started-azureps.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page r"
---

# Get started with Azure PowerShell | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/get-started-azureps?view=azps-15.4.0&viewFallbackFrom=azps-15.2.0 (capture: 2026-03-07, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/get-started-azureps?view=azps-15.4.0&viewFallbackFrom=azps-15.2.0 (Microsoft Learn — PowerShell documentation, fetched 2026-03-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.4.0/get-started-azureps.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Get started with Azure PowerShell

Azure PowerShell is a powerful tool for managing and administering Azure resources directly from PowerShell. It's ideal for building automated workflows and managing resources using the Azure Resource Manager model. You can try it out in your browser using Azure Cloud Shell or install it locally on your machine.

This article helps you get started with Azure PowerShell and teaches its core concepts.

## Install or run in Azure Cloud Shell

The easiest way to try Azure PowerShell is through Azure Cloud Shell, a browser-based environment that requires no installation. To get started, see Get started with Azure Cloud Shell. Cloud Shell runs PowerShell on a Linux container, so Windows-specific features aren't available.

When you're ready to install Azure PowerShell locally, follow the steps in How to install Azure PowerShell.

## Sign in to Azure

To sign in, use the `Connect-AzAccount` cmdlet. If you're using Cloud Shell, you can skip this step since you're already authenticated for your environment, subscription, and tenant.

```
Connect-AzAccount

```

Important

Starting in September 2025, Azure PowerShell will require multifactor authentication (MFA) when signing in with a Microsoft Entra ID user identity. This change enhances security but might affect automation workflows that rely on username and password authentication. For more information, see [**The impact of multifactor authentication on Azure PowerShell in automation scenarios**](https://aka.ms/azps-mfa).

For regional environments that require specific compliance, for example, Azure China 21Vianet, use the **Environment** parameter:

```
Connect-AzAccount -Environment AzureChinaCloud

```

Azure PowerShell defaults to Web Account Manager (WAM) for authentication on Windows systems, while other platforms use browser-based login. For more information, see Web Account Manager (WAM).

If you have access to multiple subscriptions, you're prompted to select one upon login. Learn more about this process in Login experience.

Once signed in, you can use Azure PowerShell cmdlets to manage your resources. For more information on authentication, see Sign in with Azure PowerShell.

## Find commands

Azure PowerShell cmdlets follow the standard PowerShell naming convention of `Verb-Noun`. The verb describes the action, for instance, `New`, `Get`, `Set`, and `Remove`, while the noun represents the resource type, for example, `AzVM`, `AzKeyVaultCertificate`, `AzFirewall`, and `AzVirtualNetworkGateway`. Nouns in Azure PowerShell start with the prefix `Az`.

To discover commands, use the `Get-Command` cmdlet. For instance, to list all commands related to virtual machines:

```
Get-Command -Verb Get -Noun AzVM* -Module Az.Compute

```

Here's a quick reference table of common resources and their associated modules:

| Resource Type | Azure PowerShell Module | Noun Prefix
| Resource Groups | Az.Resources | AzResourceGroup
| Virtual Machines | Az.Compute | AzVM
| Storage Accounts | Az.Storage | AzStorageAccount
| Key Vault | Az.KeyVault | AzKeyVault
| Web Applications | Az.Websites | AzWebApp
| SQL Databases | Az.Sql | AzSqlDatabase

For a complete list of Azure PowerShell modules, see the [Azure PowerShell modules list](https://github.com/Azure/azure-powershell/blob/master/documentation/azure-powershell-modules.md) hosted on GitHub.

## Data collection

By default, Azure PowerShell collects telemetry data to improve user experience by identifying usage patterns and issues. No private or personal data is collected. However, you can opt out using the `Disable-AzDataCollection` cmdlet if you prefer. For more information, see our [privacy statement](https://privacy.microsoft.com/privacystatement).

## Quickstarts and tutorials

Get hands-on with Azure PowerShell through our guided tutorials:

- Create a storage account
- Transfer objects to/from Azure Blob storage
- Create and retrieve secrets from Azure Key Vault
- Create an Azure SQL database and firewall
- Run a container in Azure Container Instances
- Create a Virtual Machine Scale Set
- Create a standard load balancer

## Next steps

Explore more Azure PowerShell capabilities:

- Sign in with Azure PowerShell
- Manage Azure subscriptions with Azure PowerShell
- Create service principals with Azure PowerShell

For more help, connect with the community:

- [Azure Tools Community](https://techcommunity.microsoft.com/t5/azure-tools/bd-p/AzureTools)
- [Stack Overflow](https://go.microsoft.com/fwlink/?LinkId=320213)

## References

- Connect-AzAccount
- Get-AzEnvironment
- Get-Command
- Disable-AzDataCollection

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

- Last updated on 2026-03-03
