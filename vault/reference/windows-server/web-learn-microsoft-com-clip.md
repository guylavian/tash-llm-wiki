---
title: "clip | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-clip
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/clip.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires aut"
---

# clip | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip (capture: 2026-05-10, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip (Microsoft Learn — Windows Server documentation, fetched 2026-05-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/clip.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# clip

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Redirects the command output from the command line to the Windows clipboard. You can use this command to copy data directly into any application that can receive text from the Clipboard. You can also paste this text output into other programs.

## Syntax

```
<command> | clip
clip < <filename>

```

### Parameters

| Parameter | Description
| `<command>` | Specifies a command whose output you want to send to the Windows clipboard.
| `<filename>` | Specifies a file whose contents you want to send to the Windows clipboard.
| /? | Displays help at the command prompt.

## Examples

To copy the current directory listing to the Windows clipboard, type:

```
dir | clip

```

To copy the output of a program called *generic.awk* to the Windows clipboard, type:

```
awk -f generic.awk input.txt | clip

```

To copy the contents of a file called *readme.txt* to the Windows clipboard, type:

```
clip < readme.txt

```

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
