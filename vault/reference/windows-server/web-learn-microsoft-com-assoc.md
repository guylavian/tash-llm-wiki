---
title: "assoc | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-assoc
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/assoc
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/assoc.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires au"
---

# assoc | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/assoc (capture: 2026-06-06, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/assoc (Microsoft Learn — Windows Server documentation, fetched 2026-06-06)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/assoc.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# assoc

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Displays or modifies file name extension associations. If used without parameters, **assoc** displays a list of all the current file name extension associations.

Note

This command is only supported within cmd.exe and is not available from PowerShell. Though you can use `cmd /c assoc` as a workaround.

## Syntax

```
assoc [<.[ext]>[=[<filetype>]]]

```

### Parameters

| Parameter | Description
| `<.ext>` | Specifies the file name extension.
| `<filetype>` | Specifies the file type to associate with the specified file name extension.
| /? | Displays help at the command prompt.

### Remarks

-

To make changes in associations, you need administrator privileges.

-

To remove the file type association for a file name extension, add a white space after the equal sign by pressing the SPACEBAR.

-

To associate files without extension to a file type, use just a dot (see the examples).

-

To view current file types that have open command strings defined, use the **ftype** command.

-

To redirect the output of **assoc** to a text file, use the `>` redirection operator.

## Examples

To view the current file type association for the file name extension .txt, type:

```
assoc .txt

```

To remove the file type association for the file name extension .bak, type:

```
assoc .bak=

```

Note

Make sure you add a space after the equal sign.

To view the output of **assoc** one screen at a time, type:

```
assoc | more

```

To send the output of **assoc** to the file assoc.txt, type:

```
assoc>assoc.txt

```

Associate **.log** to text files:

```
assoc .log=txtfile

```

Associate files with no extension to text files:

```
assoc .=txtfile

```

## Related links

-

Command-Line Syntax Key

-

ftype command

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
