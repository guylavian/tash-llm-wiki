---
title: "Intelligent context-aware command completion with Az Predictor | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-az-predictor-view-azps-15-3-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/az-predictor?view=azps-15.3.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/az-predictor.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires"
---

# Intelligent context-aware command completion with Az Predictor | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/az-predictor?view=azps-15.3.0 (capture: 2026-03-06, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/az-predictor?view=azps-15.3.0 (Microsoft Learn — PowerShell documentation, fetched 2026-03-06)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/az-predictor.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Intelligent context-aware command completion with Az Predictor

## Overview

[Az Predictor](https://www.powershellgallery.com/packages/Az.Tools.Predictor/) is a PowerShell module that helps you navigate the cmdlets and parameters of the Az PowerShell module. It provides intelligent context-aware suggestions for command completion when using Azure PowerShell.

Az Predictor uses the subsystem plugin model available in PowerShell 7.2. This updated version requires [PSReadLine 2.2.2](https://www.powershellgallery.com/packages/PSReadLine/) or higher to display suggestions.

## Prerequisites

Required configuration for Az Predictor:

- PowerShell 7.2 or higher
- [PSReadline 2.2.2](https://www.powershellgallery.com/packages/PSReadLine/) or higher

Install the latest version of PSReadLine:

```
Install-Module -Name PSReadline

```

## Getting started

### Install Az Predictor

Install the **Az.Tools.Predictor** PowerShell module

```
Install-Module -Name Az.Tools.Predictor

```

### Enable Az Predictor

1.

Enable Az Predictor for the current and future PowerShell sessions.

```
Enable-AzPredictor -AllSession

```

2.

Set your preferred view for suggestions.

Enable list view:

```
Set-PSReadLineOption -PredictionViewStyle ListView

```

Enable inline view:

```
Set-PSReadLineOption -PredictionViewStyle InlineView

```

Note

You can switch between view modes with the F2 key.

## Uninstallation

Once installed and enabled, Az Predictor is loaded in the PowerShell profile. To uninstall the **Az.Tools.Predictor** module:

1.

Close **all** PowerShell sessions, including VS Code.

2.

Launch a PowerShell session with no profile.

```
pwsh -noprofile

```

3.

Uninstall Az Predictor

```
Uninstall-Module -Name Az.Tools.Predictor -Force

```

4.

Close PowerShell

## Privacy and data collection

### Privacy

Az predictor uses the previous two Az cmdlets to make suggestions and ignores any cmdlet that's not part of the Az PowerShell module. Only the names of cmdlets and parameters are sent to our API to obtain the suggestion. Parameter values are discarded. The resource group name and location used are kept locally and reused with subsequent cmdlets for convenience but are never sent to the API. In the preview version, the module generates and sends anonymized information about the current session used for predictions to the API. This information is used to assess the quality of suggestions.

### Data collection

The current version of Az Predictor collects anonymized information about its usage to identify common issues and improve the experience of future releases. Az Predictor doesn't collect any private or personal data.

For example, the usage data helps identify inaccurate suggestions and issues like interferences with PSReadLine. While we appreciate the insights this data provides, we understand not everyone wants to send usage data. You can disable data collection with the Disable-AzDataCollection cmdlet. You can also read our [privacy statement](https://go.microsoft.com/fwlink/?LinkID=528096&clcid=0x409) to learn more.

---

## Additional resources

---

- Last updated on 2026-03-03
