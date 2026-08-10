---
title: "Sign into Azure from Azure PowerShell | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-authenticate-azureps-view-azps-15-2-0-viewfallbackfrom-azurermps-6-5-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/authenticate-azureps?view=azps-15.2.0&viewFallbackFrom=azurermps-6.5.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.2.0/authenticate-azureps.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page"
---

# Sign into Azure from Azure PowerShell | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/authenticate-azureps?view=azps-15.2.0&viewFallbackFrom=azurermps-6.5.0 (capture: 2026-02-10, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/authenticate-azureps?view=azps-15.2.0&viewFallbackFrom=azurermps-6.5.0 (Microsoft Learn — PowerShell documentation, fetched 2026-02-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.2.0/authenticate-azureps.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Sign into Azure from Azure PowerShell

Azure PowerShell supports several authentication methods. This article describes the authentication methods for signing into Azure from Azure PowerShell. The method you choose depends on your use case.

For example, if you're using Azure PowerShell for ad hoc management of Azure resources, you can sign in using an interactive login. If you're writing a script for automation, you can sign in with a service principal. If you're running Azure PowerShell in an Azure resource, you can sign in with a managed identity.

## Authentication methods

Azure PowerShell supports signing in to Azure interactively for a more intuitive and flexible user experience or noninteractively for automation scenarios. For more information, see the linked articles.

- Interactive authentication
- Noninteractive authentication

Important

Starting in September 2025, Azure PowerShell will require multifactor authentication (MFA) when signing in with a Microsoft Entra ID user identity. This change enhances security but might affect automation workflows that rely on username and password authentication. For more information, see [**The impact of multifactor authentication on Azure PowerShell in automation scenarios**](https://aka.ms/azps-mfa).

In addition to these authentication methods, you can also use Azure PowerShell in Azure Cloud Shell, which logs you in automatically. It's the easiest way to get started with Azure PowerShell.

To keep your Azure resources secure, restrict permissions of the identity for the authentication method you chose using the principle of least privilege. Limiting sign-in permissions as much as possible for your use case helps keep your Azure resources secure. For more information, see Enhance security with the principle of least privilege.

## Select your Azure subscription

Once you sign in, Azure PowerShell commands run against your default Azure subscription. If you have multiple subscriptions, use the `Set-AzContext` cmdlet to select the appropriate subscription. For more information, see Use multiple Azure subscriptions.

## Refresh tokens

When you sign in with a user account, Azure PowerShell generates and stores an authentication refresh token. Because access tokens are valid for only a short period of time, a refresh token is issued at the same time the access token is issued. The client application can exchange this refresh token for a new access token when needed.

Note

Depending on your authentication method, your tenant may have Conditional Access policies restricting your access to specific resources.

For more information, see Refresh tokens in the Microsoft identity platform.

## See also

- Azure PowerShell context objects
- Create an Azure service principal with Azure PowerShell
- Set-AzContext

---

## Additional resources

---

- Last updated on 2026-01-13
