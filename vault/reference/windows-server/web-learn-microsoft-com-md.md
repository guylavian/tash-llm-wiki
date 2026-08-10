---
title: "md | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-md
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/md
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/md.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page"
---

# md | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/md (capture: 2026-04-12, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/md (Microsoft Learn — Windows Server documentation, fetched 2026-04-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/md.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# md

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Creates a directory or subdirectory. Command extensions, which are enabled by default, allow you to use a single **md** command to create intermediate directories in a specified path.

Note

This command is the same as the mkdir command.

## Syntax

```
md [<drive>:]<path>

```

### Parameters

| Parameter | Description
| `<drive>`: | Specifies the drive on which you want to create the new directory.
| `<path>` | Specifies the name and location of the new directory. The maximum length of any single path is determined by the file system. This is a required parameter.
| /? | Displays help at the command prompt.

### Examples

To create a directory named *Directory1* within the current directory, type:

```
md Directory1

```

To create the directory tree *Taxes\Property\Current* within the root directory, with command extensions enabled, type:

```
md \Taxes\Property\Current

```

To create the directory tree *Taxes\Property\Current* within the root directory as in the previous example, but with command extensions disabled, type the following sequence of commands:

```
md \Taxes
md \Taxes\Property
md \Taxes\Property\Current

```

## Related links

-

Command-Line Syntax Key

-

mkdir command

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
