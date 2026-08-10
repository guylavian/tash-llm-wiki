---
title: "diskcopy | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-diskcopy
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskcopy
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diskcopy.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires"
---

# diskcopy | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskcopy (capture: 2026-05-21, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskcopy (Microsoft Learn — Windows Server documentation, fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/diskcopy.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# diskcopy

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Copies the contents of the floppy disk in the source drive to a formatted or unformatted floppy disk in the destination drive. If used without parameters, **diskcopy** uses the current drive for the source disk and the destination disk.

## Syntax

```
diskcopy [<drive1>: [<drive2>:]] [/v]

```

### Parameters

| Parameter | Description
| `<drive1>` | Specifies the drive that contains the source disk.
| /v | Verifies that the information is copied correctly. This option slows down the copying process.
| /? | Displays help at the command prompt.

#### Remarks

-

**Diskcopy** works only with removable disks such as floppy disks, which must be the same type. You cannot use **diskcopy** with a hard disk. If you specify a hard disk drive for *drive1* or *drive2*, **diskcopy** displays the following error message:

```
Invalid drive specification
Specified drive does not exist or is nonremovable

```

The **diskcopy** command prompts you to insert the source and destination disks and waits for you to press any key on the keyboard before continuing.

After it copies the disk, **diskcopy** displays the following message:

```
Copy another diskette (Y/N)?

```

If you press **Y**, **diskcopy** prompts you to insert source and destination disks for the next copy operation. To stop the **diskcopy** process, press **N**.

If you're copying to an unformatted floppy disk in *drive2*, **diskcopy** formats the disk with the same number of sides and sectors per track as are on the disk in *drive1*. **Diskcopy** displays the following message while it formats the disk and copies the files:

```
Formatting while copying

```

-

If the source disk has a volume serial number, **diskcopy** creates a new volume serial number for the destination disk and displays the number when the copy operation is complete.

-

If you omit the *drive2* parameter, **diskcopy** uses the current drive as the destination drive. If you omit both drive parameters, **diskcopy** uses the current drive for both. If the current drive is the same as *drive1*, **diskcopy** prompts you to swap disks as necessary.

-

Run **diskcopy** from a drive other than the floppy disk drive, for example the C drive. If floppy disk *drive1* and floppy disk *drive2* are the same, **diskcopy** prompts you to switch disks. If the disks contain more information than the available memory can hold, **diskcopy** cannot read all of the information at once. **Diskcopy** reads from the source disk, writes to the destination disk, and prompts you to insert the source disk again. This process continues until you have copied the entire disk.

-

Fragmentation is the presence of small areas of unused disk space between existing files on a disk. A fragmented source disk can slow down the process of finding, reading, or writing files.

Because **diskcopy** makes an exact copy of the source disk on the destination disk, any fragmentation on the source disk is transferred to the destination disk. To avoid transferring fragmentation from one disk to another, use the copy command or the xcopy command to copy your disk. Because **copy** and **xcopy** copy files sequentially, the new disk is not fragmented.

Note

You cannot use **xcopy** to copy a startup disk.

-

**diskcopy** exit codes:

| Exit code | Description
| 0 | Copy operation was successful
| 1 | Nonfatal Read/Write error occurred
| 3 | Fatal hard error occurred
| 4 | Initialization error occurred

To process the exit codes that are returned by **diskcomp**, you can use the *ERRORLEVEL* environment variable on the **if** command line in a batch program.

## Examples

To copy the disk in drive B to the disk in drive A, type:

```
diskcopy b: a:

```

To use floppy disk drive A to copy one floppy disk to another, first switch to the C drive and then type:

```
diskcopy a: a:

```

## Related links

-

Command-Line Syntax Key

-

xcopy command

-

copy command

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
