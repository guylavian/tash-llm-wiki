---
title: "cacls | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-cacls
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cacls
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/cacls.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires au"
---

# cacls | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cacls (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cacls (Microsoft Learn — Windows Server documentation, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/cacls.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# cacls

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Important

This command has been deprecated. Please use icacls instead.

Displays or modifies discretionary access control lists (DACL) on specified files.

## Syntax

```
cacls <filename> [/t] [/m] [/l] [/s[:sddl]] [/e] [/c] [/g user:<perm>] [/r user [...]] [/p user:<perm> [...]] [/d user [...]]

```

### Parameters

| Parameter | Description
| `<filename>` | Required. Displays ACLs of specified files.
| /t | Changes ACLs of specified files in the current directory and all subdirectories.
| /m | Changes ACLs of volumes mounted to a directory.
| /l | Works on the Symbolic Link itself instead of the target.
| /s:sddl | Replaces the ACLs with those specified in the SDDL string. This parameter is not valid for use with the **/e**, **/g**, **/r**, **/p**, or **/d** parameters.
| /e | Edit an ACL instead of replacing it.
| /c | Continue after access denied errors.
| `/g user:<perm>` | Grants specified user access rights, including these valid values for permission:

- **n** - None
- **r** - Read
- **w** - Write
- **c** - Change (write)
- **f** - Full control

| /r user [...] | Revoke specified user's access rights. Only valid when used with the **/e** parameter.
| `[/p user:<perm> [...]` | Replace specified user's access rights, including these valid values for permission:

- **n** - None
- **r** - Read
- **w** - Write
- **c** - Change (write)
- **f** - Full control

| [/d user [...] | Deny specified user access.
| /? | Displays help at the command prompt.

#### Sample output

| Output | Access control entry (ACE) applies to
| OI | Object inherit. This folder and files.
| CI | Container inherit. This folder and subfolders.
| IO | Inherit only. The ACE does not apply to the current file/directory.
| No output message | This folder only.
| (OI)(CI) | This folder, subfolders, and files.
| (OI)(CI)(IO) | Subfolders and files only.
| (CI)(IO) | Subfolders only.
| (OI)(IO) | Files only.

#### Remarks

-

You can use wildcards (**?** and *****) to specify multiple files.

-

You can specify more than one user.

## Related links

-

Command-Line Syntax Key

-

icacls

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
