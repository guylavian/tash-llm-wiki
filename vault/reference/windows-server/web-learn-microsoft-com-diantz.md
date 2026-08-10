---
title: "diantz | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-diantz
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diantz
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diantz.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires a"
---

# diantz | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diantz (capture: 2026-07-19, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diantz (Microsoft Learn — Windows Server documentation, fetched 2026-07-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diantz.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# diantz

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Package existing files into a cabinet (.cab) file. This command performs the same actions as the updated makecab command.

## Syntax

```
diantz [/v[n]] [/d var=<value> ...] [/l <dir>] <source> [<destination>]
diantz [/v[<n>]] [/d var=<value> ...] /f <directives_file> [...]

```

### Parameters

| Parameter | Description
| `<source>` | File to compress.
| `<destination>` | File name to give compressed file. If omitted, the last character of the source file name is replaced with an underscore (_) and used as the destination.
| /f `<directives_file>` | A file with **diantz** directives (may be repeated).
| /d var=`<value>` | Defines variable with specified value.
| /l `<dir>` | Location to place destination (default is current directory).
| /v[`<n>`] | Set debugging verbosity level (0=none,...,3=full).
| /? | Displays help at the command prompt.

## Related links

-

Command-Line Syntax Key

-

Microsoft Cabinet format

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2024-11-01
