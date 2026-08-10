---
title: "del | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-del
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/del
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/del.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires auth"
---

# del | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/del (capture: 2026-06-06, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/del (Microsoft Learn — Windows Server documentation, fetched 2026-06-06)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/del.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# del

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Deletes one or more files. This command performs the same actions as the **erase** command.

The **del** command can also run from the Windows Recovery Console, using different parameters. For more information, see Windows Recovery Environment (WinRE).

Warning

If you use **del** to delete a file from your disk, you can't retrieve it.

## Syntax

```
del [/p] [/f] [/s] [/q] [/a[:]<attributes>] <names>
erase [/p] [/f] [/s] [/q] [/a[:]<attributes>] <names>

```

### Parameters

| Parameter | Description
| `<names>` | Specifies a list of one or more files or directories. Wildcards may be used to delete multiple files. If a directory is specified, all files within the directory will be deleted.
| /p | Prompts for confirmation before deleting the specified file.
| /f | Forces deletion of read-only files.
| /s | Deletes specified files from the current directory and all subdirectories. Displays the names of the files as they are being deleted.
| /q | Specifies quiet mode. You are not prompted for delete confirmation.
| /a[:]`<attributes>` | Deletes files based on the following file attributes:

- **r** Read-only files
- **h** Hidden files
- **i** Not content indexed files
- **s** System files
- **a** Files ready for archiving
- **l** Reparse points
- **-** Used as a prefix meaning 'not'

.
| /? | Displays help at the command prompt.

#### Remarks

-

If you use the `del /p` command, you'll see the following message:

`FileName, Delete (Y/N)?`

To confirm the deletion, press **Y**. To cancel the deletion and to display the next file name (if you specified a group of files), press **N**. To stop the **del** command, press CTRL+C.

-

If you disable command extension, the **/s** parameter will display the names of any files that weren't found ,instead of displaying the names of files that are being deleted.

-

If you specify specific folders in the `<names>` parameter, all of the included files will also be deleted. For example, if you want to delete all of the files in the *\work* folder, type:

```
del \work

```

-

You can use wildcards (***** and **?**) to delete more than one file at a time. However, to avoid deleting files unintentionally, you should use wildcards cautiously. For example, if you type the following command:

```
del *.*

```

The **del** command displays the following prompt:

`Are you sure (Y/N)?`

To delete all of the files in the current directory, press **Y** and then press ENTER. To cancel the deletion, press **N** and then press ENTER.

Note

Before you use wildcard characters with the **del** command, use the same wildcard characters with the **dir** command to list all the files that will be deleted.

## Examples

To delete all the files in a folder named Test on drive C, type either of the following:

```
del c:\test
del c:\test\*.*

```

To delete all the files in a folder where the folder has a space in its name, the full path needs to be wrapped in double quotes. Type either of the following:

```
del "c:\test folder\"
del "c:\test folder\*.*"

```

To delete all files with the .bat file name extension from the current directory, type:

```
del *.bat

```

To delete all read-only files in the current directory, type:

```
del /a:r *.*

```

## Related links

-

Command-Line Syntax Key

-

Windows Recovery Environment (WinRE)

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
