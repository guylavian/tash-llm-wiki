---
title: "bitsadmin setnotifycmdline | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-bitsadmin-setnotifycmdline
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-setnotifycmdline
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/bitsadmin-setnotifycmdline.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to"
---

# bitsadmin setnotifycmdline | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-setnotifycmdline (capture: 2026-06-15, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-setnotifycmdline (Microsoft Learn — Windows Server documentation, fetched 2026-06-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/bitsadmin-setnotifycmdline.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# bitsadmin setnotifycmdline

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Sets the command-line command that runs after the job finishes transferring data or after a job enters a specified state.

Note

This command isn't supported by BITS 1.2 and earlier.

## Syntax

```
bitsadmin /setnotifycmdline <job> <program_name> [program_parameters]

```

### Parameters

| Parameter | Description
| job | The job's display name or GUID.
| program_name | Name of the command to run when the job completes. You can set this value as NULL, but if you do, *program_parameters* must also be set to NULL.
| program_parameters | Parameters that you want to pass to *program_name*. You can set this value as NULL. If *program_parameters* isn't set to NULL, then the first parameter in *program_parameters* must match the *program_name*.

## Examples

To run Notepad.exe at the completion of the job named *myDownloadJob*:

```
bitsadmin /setnotifycmdline myDownloadJob c:\winnt\system32\notepad.exe NULL

```

To show the EULA text in Notepad.exe, at the completion of the job named myDownloadJob:

```
bitsadmin /setnotifycmdline myDownloadJob c:\winnt\system32\notepad.exe notepad c:\eula.txt

```

## Related links

-

Command-Line Syntax Key

-

bitsadmin command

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
