---
title: "fsutil reparsepoint | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-fsutil-reparsepoint
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-reparsepoint
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/fsutil-reparsepoint.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Acc"
---

# fsutil reparsepoint | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-reparsepoint (capture: 2026-04-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-reparsepoint (Microsoft Learn — Windows Server documentation, fetched 2026-04-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/fsutil-reparsepoint.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# fsutil reparsepoint

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Queries or deletes reparse points. The **fsutil reparsepoint** command is typically used by support professionals.

Reparse points are NTFS file system objects that have a definable attribute, which contains user-defined data. They're used to:

-

Extend functionality in the input/output (I/O) subsystem.

-

Act as directory junction points and volume mount points.

-

Mark certain files as special to a file system filter driver.

## Syntax

```
fsutil reparsepoint [query] <filename>
fsutil reparsepoint [delete] <filename>

```

### Parameters

| Parameter | Description
| query | Retrieves the reparse point data that is associated with the file or directory identified by the specified handle.
| delete | Deletes a reparse point from the file or directory that is identified by the specified handle, but does not delete the file or directory.
| `<filename>` | Specifies the full path to the file including the file name and extension, for example *C:\documents\filename.txt*.

#### Remarks

- When a program sets a reparse point, it stores this data, plus a reparse tag, which uniquely identifies the data it is storing. When the file system opens a file with a reparse point, it attempts to find the associated file system filter. If the file system filter is found, the filter processes the file as directed by the reparse data. If no file system filter is found, the **File open** operation fails.

### Examples

To retrieve reparse point data associated with *c:\server*, type:

```
fsutil reparsepoint query c:\server

```

To delete a reparse point from a specified file or directory, use the following format:

```
fsutil reparsepoint delete c:\server

```

## Related links

-

Command-Line Syntax Key

-

fsutil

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
