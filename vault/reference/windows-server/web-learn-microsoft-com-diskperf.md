---
title: "diskperf | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-diskperf
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskperf
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diskperf.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this"
---

# diskperf | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskperf (capture: 2026-04-20, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskperf (Microsoft Learn — Windows Server documentation, fetched 2026-04-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diskperf.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# diskperf

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

The **diskperf** command remotely enables or disables physical or logical disk performance counters on computers running Windows.

## Syntax

```
diskperf [-y[d|v] | -n[d|v]] [\\computername]

```

## Options

| Option | Description
| -y | Starts all disk performance counters when the computer restarts.
| -yd | Enables disk performance counters for physical drives when the computer restarts.
| -yv | Enables disk performance counters for logical drives or storage volumes when the computer restarts.
| -n | Disables all disk performance counters when the computer restarts.
| -nd | Disable disk performance counters for physical drives when the computer restarts.
| -nv | Disable disk performance counters for logical drives or storage volumes when the computer restarts.
| `\\<computername>` | Specifies the name of the computer where you want to enable or disable disk performance counters.
| -? | Displays context sensitive help.

## Related links

- Command-Line Syntax Key

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2023-02-03
