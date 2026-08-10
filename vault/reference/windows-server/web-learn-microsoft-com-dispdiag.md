---
title: "dispdiag | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-dispdiag
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dispdiag
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/dispdiag.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires"
---

# dispdiag | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dispdiag (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dispdiag (Microsoft Learn — Windows Server documentation, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/dispdiag.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# dispdiag

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Logs display information to a file.

## Syntax

```
dispdiag [-testacpi] [-d] [-delay <seconds>] [-out <filepath>]

```

#### Parameters

| Parameter | Description
| - testacpi | Runs hotkey diagnostics test. Displays the key name, code and scan code for any key pressed during the test.
| -d | Generates a dump file with test results.
| -delay `<seconds>` | Delays the collection of data by specified time in *seconds*.
| -out `<filepath>` | Specifies path and filename to save collected data. This must be the last parameter.
| -? | Displays available command parameters and provides help for using them.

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
