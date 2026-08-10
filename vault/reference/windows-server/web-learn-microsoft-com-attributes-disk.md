---
title: "attributes disk | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-attributes-disk
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attributes-disk
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/attributes-disk.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page r"
---

# attributes disk | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attributes-disk (capture: 2026-07-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attributes-disk (Microsoft Learn — Windows Server documentation, fetched 2026-07-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/attributes-disk.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# attributes disk

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Displays, sets, or clears the attributes of a disk. When this command is used to display the current attributes of a disk, the startup disk attribute denotes the disk used to start the computer. For a dynamic mirror, it displays the disk that contains the boot plex of the boot volume.

Important

A disk must be selected for the **attributes disk** command to succeed. Use the **select disk** command to select a disk and shift the focus to it.

## Syntax

```
attributes disk [{set | clear}] [readonly] [noerr]

```

### Parameters

| Parameter | Description
| set | Sets the specified attribute of the disk with focus.
| clear | Clears the specified attribute of the disk with focus.
| readonly | Specifies that the disk is read-only.
| noerr | For scripting only. When an error is encountered, DiskPart continues to process commands as if the error did not occur. Without this parameter, an error causes DiskPart to exit with an error code.

## Examples

To view the attributes of the selected disk, type:

```
attributes disk

```

To set the selected disk as read-only, type:

```
attributes disk set readonly

```

## Related links

-

Command-Line Syntax Key

-

select disk command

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
