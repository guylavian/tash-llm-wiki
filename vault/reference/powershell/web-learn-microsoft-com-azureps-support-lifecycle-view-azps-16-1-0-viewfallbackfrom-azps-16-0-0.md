---
title: "Azure PowerShell support lifecycle | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-azureps-support-lifecycle-view-azps-16-1-0-viewfallbackfrom-azps-16-0-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/azureps-support-lifecycle?view=azps-16.1.0&viewFallbackFrom=azps-16.0.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-16.1.0/azureps-support-lifecycle.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires"
---

# Azure PowerShell support lifecycle | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/azureps-support-lifecycle?view=azps-16.1.0&viewFallbackFrom=azps-16.0.0 (capture: 2026-07-15, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/azureps-support-lifecycle?view=azps-16.1.0&viewFallbackFrom=azps-16.0.0 (Microsoft Learn — PowerShell documentation, fetched 2026-07-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-16.1.0/azureps-support-lifecycle.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Azure PowerShell Support Lifecycle

Every Microsoft product has a lifecycle. The lifecycle begins when a product is released and ends when it's no longer supported. Knowing key dates in this lifecycle helps you make informed decisions about when to upgrade or make other changes to your software.

The Azure PowerShell support lifecycle is designed to provide clarity and predictability for customers regarding support for each release. The length of time and degree of support vary based on a few qualifications. The Azure PowerShell support lifecycle follows Microsoft's Modern Lifecycle Policy unless specified otherwise in this article.

*"Azure PowerShell"* consists of the PowerShell module named *"Az"* and the dependent PowerShell modules signed by *"Microsoft Corporation"*. For the current list of Az PowerShell modules, see [Azure PowerShell Modules](https://github.com/Azure/azure-powershell/blob/master/documentation/azure-powershell-modules.md).

## Versioning

Azure PowerShell follows [Semantic Versioning](https://semver.org/) for version numbering. Semantic versioning is a system that uses a three-part number format: `major.minor.patch`.

- **Major versions:** Breaking changes, including architectural and fundamental design changes.
- **Minor versions:** Backwards compatible feature updates and improved Azure services coverage.
- **Patch versions:** Backwards compatible security fixes without new features or functionality changes.

### Module version types

Releases of Azure PowerShell can include the following types of versions:

- **Generally available (GA):** Modules version 1.0.0 and higher without *preview* in the version. Adheres to breaking change policy.
- **Preview:** Modules less than version 1.0.0. Don't adhere to breaking change policy.
- **Feature preview:** Modules version 1.0.0 and higher with *preview* in the version. Don't adhere to breaking change policy.

Caution

Preview and Feature preview versions aren't recommended for production environments.

There are two Az PowerShell modules:

- [Az](https://www.powershellgallery.com/packages/Az/). Installs all GA service modules for managing Azure resources.
- [AzPreview](https://www.powershellgallery.com/packages/AzPreview/). Installs all GA and preview modules for managing Azure resources. Doesn't include feature preview modules.

The **AzPreview** module is always the same version and is released at the same time as the **Az** module.

## Release cadence

Azure PowerShell is updated monthly, with up to two annual releases introducing breaking changes. This release cadence is designed to provide customers with predictable release dates, empowering businesses, developers, and the community to make strategic decisions when planning their roadmaps.

Warning

Before upgrading to a major breaking change version of the **Az** PowerShell module, you should [**review the migration guide**](https://aka.ms/azps-migration-latest).

## Support of releases

Azure PowerShell currently ships only one type of generally available release: Standard Term Support (STS). All major versions are considered STS releases.

-

**Standard Term Support (STS) releases**

- STS versions are supported until the next major release of Azure PowerShell.
- Supported for approximately six months from the original major version release date.
- Receives minor version and patch updates until out of support.

Important

You must install the latest minor and patch version to qualify for support.

## Breaking changes

Major version releases of Azure PowerShell introduce breaking changes and occur up to two times per year. Various types of breaking changes can occur in cmdlets. For more information, see [Breaking Change Definition](https://github.com/Azure/azure-powershell/blob/preview/documentation/breaking-changes/breaking-changes-definition.md). Breaking changes may occur at any point for preview and feature preview modules. Non-GA modules aren't required to adhere to breaking change policies.

### Breaking change warning messages

Breaking change warning messages allow Azure PowerShell cmdlet authors to communicate upcoming breaking changes with end users.

### Suppress breaking change warning messages

To suppress breaking change warning messages, see Configure breaking change warning messages in global settings.

For more information, see [Breaking Changes Attribute Help](https://github.com/Azure/azure-powershell/blob/preview/documentation/breaking-changes/breaking-changes-attribute-help.md#supress-the-breaking-change-messages-at-runtime).

### List of breaking changes

For detailed information about breaking changes in major releases of the **Az** PowerShell module, see the following articles.

- Upcoming breaking changes
- Az 16.0.0 breaking changes
- Az 15.0.0 breaking changes
- Az 14.0.0 breaking changes
- Az 13.0.0 breaking changes
- Az 12.0.0 breaking changes
- Az 11.0.0 breaking changes
- Az 10.0.0 breaking changes
- Az 9.0.1 breaking changes
- Az 8.0.0 breaking changes
- Az 7.0.0 breaking changes
- Az 6.0.0 breaking changes
- Az 5.0.0 breaking changes
- Az 4.1.0 breaking changes
- Az 3.0.0 breaking changes
- Az 2.0.0 breaking changes

## Supported environments

The following table identifies the supported platforms for the Azure PowerShell modules.

Note

Azure PowerShell is supported only on versions of PowerShell that are still within their support lifecycle. For details, refer to the PowerShell end-of-support dates.

| Azure PowerShell | PowerShell
7.x (any supported version) | Windows PowerShell
5.1
| Az 15.x | |
| <= Az 14.x | |

- The icon indicates supported version combinations of Azure PowerShell and PowerShell.
- The icon indicates version combinations of Azure PowerShell and PowerShell that are no longer supported.
- The icon indicates unsupported version combinations of Azure PowerShell and PowerShell.

## Azure PowerShell application ID guidance

The Azure PowerShell application ID is reserved exclusively for that tool and must not be used for other purposes. For questions or concerns, use the official support channels.

Note

This application ID is subject to change or limitation at any time, and its continued availability isn't guaranteed.

## Other resources

- [Azure PowerShell releases demystified](https://techcommunity.microsoft.com/t5/azure-tools-blog/azure-powershell-releases-demystified/ba-p/1609863)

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

- Last updated on 2026-07-13
