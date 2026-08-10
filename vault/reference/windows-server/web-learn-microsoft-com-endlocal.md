---
title: "endlocal | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-endlocal
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/endlocal
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/endlocal.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires"
---

# endlocal | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/endlocal (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/endlocal (Microsoft Learn — Windows Server documentation, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/endlocal.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# endlocal

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Ends localization of environment changes in a batch file, and restores environment variables to their values before the corresponding **setlocal** command was run.

## Syntax

```
endlocal

```

### Parameters

| Parameter | Description
| /? | Displays help at the command prompt.

#### Remarks

-

The **endlocal** command has no effect outside a script or batch file.

-

There is an implicit **endlocal** command at the end of a batch file.

-

If command extensions are enabled (command extensions are enabled by default), the **endlocal** command restores the state of command extensions (that is, enabled or disabled) to what it was before the corresponding **setlocal** command was run.

Note

For more information about enabling and disabling command extensions, see the Cmd command.

### Examples

You can localize environment variables in a batch file. For example, the following program starts the *superapp* batch program on the network, directs the output to a file, and displays the file in Notepad:

```
@echo off
setlocal
path=g:\programs\superapp;%path%
call superapp>c:\superapp.out
endlocal
start notepad c:\superapp.out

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
