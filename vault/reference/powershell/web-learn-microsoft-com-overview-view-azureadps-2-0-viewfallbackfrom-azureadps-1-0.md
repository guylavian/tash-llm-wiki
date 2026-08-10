---
title: "Azure AD PowerShell overview | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-overview-view-azureadps-2-0-viewfallbackfrom-azureadps-1-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/active-directory/overview?view=azureadps-2.0&viewFallbackFrom=azureadps-1.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Azure Active Directory PowerShell for Graph Important Azure AD and MSOnline"
---

# Azure AD PowerShell overview | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/active-directory/overview?view=azureadps-2.0&viewFallbackFrom=azureadps-1.0 (capture: 2026-06-17, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/active-directory/overview?view=azureadps-2.0&viewFallbackFrom=azureadps-1.0 (Microsoft Learn — PowerShell documentation, fetched 2026-06-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Azure Active Directory PowerShell for Graph

Important

Azure AD and MSOnline PowerShell modules are deprecated as of March 30, 2024. To learn more, read the [deprecation update](https://techcommunity.microsoft.com/t5/microsoft-entra-blog/important-update-deprecation-of-azure-ad-powershell-and-msonline/ba-p/4094536) After this date, support for these modules are limited to migration assistance to Microsoft Graph PowerShell SDK and security fixes. The deprecated modules will continue to function through March, 30 2025.

We recommend migrating to Microsoft Graph PowerShell to interact with Microsoft Entra ID (formerly Azure AD). For common migration questions, refer to the Migration FAQ. *Note:* Versions 1.0.x of MSOnline may experience disruption after June 30, 2024.

Azure Active Directory PowerShell for Graph (Azure AD PowerShell) is a module IT Pros commonly use to manage their Azure Active Directory. The cmdlets in the Azure AD PowerShell module enable you to retrieve data from the directory, create new objects in the directory, update existing objects, remove objects, as well as configure the directory and its features.

For more information about, or for the syntax of, any of the cmdlets, use the `Get-Help <cmdlet name>` command, where `<cmdlet name>` is the name of the cmdlet that you want to research. For more detailed information, you can run any of the following commands:

- `Get-Help <cmdlet name> -Detailed`
- `Get-Help <cmdlet name> -Examples`
- `Get-Help <cmdlet name> -Full`

If you are developing new PowerShell scripts with Azure AD cmdlets we advise you to use the newer Azure Active Directory PowerShell for Graph cmdlets.

Refer to the modules below for a full list of cmdlets and their functionality.

| Module | Description
| AzureAD | Azure Active Directory PowerShell for Graph
| MSOnline | MSOnline PowerShell
| Microsoft Graph PowerShell (Recommended) | Microsoft Graph PowerShell

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2024-04-25
