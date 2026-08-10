---
title: "clean | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-clean-utm-source-openai
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clean?utm_source=openai
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/clean.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires au"
---

# clean | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clean?utm_source=openai (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clean?utm_source=openai (Microsoft Learn — Windows Server documentation, fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/clean.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# clean

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Removes all partitions or volume formatting from the disk with focus.

Note

For a PowerShell version of this command, see clear-disk command.

## Syntax

```
clean [all]

```

### Parameters

| Parameter | Description
| all | Specifies that each and every sector on the disk is set to zero, which completely deletes all data contained on the disk.

#### Remarks

-

On master boot record (MBR) disks, only the MBR partitioning information and hidden sector information is overwritten.

-

On GUID Partition Table (gpt) disks, the gpt partitioning information, including the Protective MBR, is overwritten. There is no hidden sector information.

-

A disk must be selected for this operation to succeed. Use the **select disk** command to select a disk and shift the focus to it.

## Examples

To remove all formatting from the selected disk, type:

```
clean

```

## Related links

-

clear-disk command

-

Command-Line Syntax Key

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
