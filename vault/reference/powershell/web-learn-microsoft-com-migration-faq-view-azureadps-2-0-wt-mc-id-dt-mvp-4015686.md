---
title: "Azure AD PowerShell to Microsoft Graph PowerShell migration FAQ | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-migration-faq-view-azureadps-2-0-wt-mc-id-dt-mvp-4015686
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/active-directory/migration-faq?view=azureadps-2.0&WT.mc_id=DT-MVP-4015686
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Read in English Edit --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Azure AD PowerShell to Microsoft Graph PowerSh"
---

# Azure AD PowerShell to Microsoft Graph PowerShell migration FAQ | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/active-directory/migration-faq?view=azureadps-2.0&WT.mc_id=DT-MVP-4015686 (capture: 2025-05-16, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/active-directory/migration-faq?view=azureadps-2.0&WT.mc_id=DT-MVP-4015686 (Microsoft Learn — PowerShell documentation, fetched 2025-05-16)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Read in English Edit

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Azure AD PowerShell to Microsoft Graph PowerShell migration FAQ

- FAQ
-

This article answers common questions about migrating from Azure AD PowerShell to Microsoft Graph PowerShell.

## What happens to Azure AD PowerShell after March 30, 2024?

As of March 30, 2024, Azure AD, Azure AD Preview, and MS Online PowerShell modules are deprecated. Support will only be offered for critical security fixes. They will continue to function through March 30, 2025. Note: Only MSOnline versions 1.1.166.0 (2017) and later are assured to function through March 30, 2025. Use of versions earlier than 1.1.166.0 may experience disruptions after June 30, 2024.

## What is Microsoft doing about the gaps in functionality between Azure AD and Microsoft Graph PowerShell modules?

We've been updating Microsoft Graph PowerShell to match the old modules. To help with migration, see the cmdlet map of MSOnline and Azure AD PowerShell cmdlets to Microsoft Graph PowerShell.

We have also added tools such as the Find-MgGraphCommand and Find-MgGraphPermission to help you find and use the appropriate Microsoft Graph PowerShell cmdlets.

## What is Microsoft doing to improve the Microsoft Graph PowerShell user experience?

Microsoft Graph PowerShell cmdlets are created automatically from the API schema and are always up to date. However, they might not be as easy to use as those made by people. We're working to make them easier to use and better documented. We will also continue to add rich examples to the cmdlets.

The Microsoft Graph PowerShell SDK is open source, so you can help improve its usability or suggest new features for managing Microsoft Entra ID. Your contributions are welcome!

## How is Microsoft going to support users who are migrating to Microsoft Graph PowerShell?

We’re making substantial new and future investments in the PowerShell experience for managing Entra. Please continue to monitor this space as we announce exciting improvements in the coming months..

Send us your feedback or suggestions on how we can improve Microsoft Entra ID management within Microsoft Graph PowerShell SDK by [logging an issue](https://github.com/microsoftgraph/msgraph-sdk-powershell/issues/new).

---

## Feedback

Was this page helpful?

---

## Additional resources
