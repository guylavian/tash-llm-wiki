---
title: "Overview of PowerShell for information protection - Microsoft Learn | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-overview-view-azureipps
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/aip/overview?view=azureipps
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Information protection Use the following PowerShell modules with Azure Informatio"
---

# Overview of PowerShell for information protection - Microsoft Learn | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/aip/overview?view=azureipps (capture: 2026-05-12, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/aip/overview?view=azureipps (Microsoft Learn — PowerShell documentation, fetched 2026-05-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Information protection

Use the following PowerShell modules with Azure Information Protection and Purview Information Protection:

-

**AIPService**. Used to administer Azure Information Protection's Azure Rights Management protection service, and replaces the deprecated AADRM module.

-

**PurviewInformationProtection**. Used to support information protection client functionality, and replaces the deprecated AzureInformationProtection module.

## AIPService

These cmdlets let you administer the Azure Rights Management protection service for Azure Information Protection.

The AIPService module replaces the older module, AADRM, which is deprecated.

For more information about when to use these PowerShell cmdlets and to see groupings of cmdlets by administration tasks, see Administering protection from Azure Information Protection by using PowerShell.

For upgrading and installation instructions, see Installing the AIPService PowerShell module.

## PurviewInformationProtection

This module has cmdlets for the information protection client that are installed together with the client.

The PurviewInformationProtection module replaces the older module, AzureInformationProtection, which is deprecated.

For installation instructions, see Set up the information protection client using PowerShell.

- This module requires Windows PowerShell 4.0. The installation doesn't check for this prerequisite.
- The module installs automatically when you install the Purview Information Protection client.

## Deprecated modules

The AzureInformationProtection and AADRM modules are now deprecated and replaced with newer modules. The newer modules provide the same functionality with renamed cmdlets.

The renamed cmdlets in the current modules have aliases to the old cmdlets. Cmdlets from the old modules that were already deprecated and no longer used weren't carried forward to the newer modules.

-

The AzureInformationProtection module was replaced with the PurviewInformationProtection module. Support for this older module ended **May 13, 2024**.

-

The AADRM module was replaced with the AIPService module. Support for this older module ended **July 15, 2020**.

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2024-12-17
