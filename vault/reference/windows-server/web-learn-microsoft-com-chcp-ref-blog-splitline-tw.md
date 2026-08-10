---
title: "chcp | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-chcp-ref-blog-splitline-tw
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chcp?ref=blog.splitline.tw
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/chcp.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this pag"
---

# chcp | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chcp?ref=blog.splitline.tw (capture: 2026-04-12, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chcp?ref=blog.splitline.tw (Microsoft Learn — Windows Server documentation, fetched 2026-04-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/chcp.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# chcp

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Changes the active console code page. If used without parameters, **chcp** displays the number of the active console code page.

## Syntax

```
chcp [<nnn>]

```

### Parameters

| Parameter | Description
| `<nnn>` | Specifies the code page.
| /? | Displays help at the command prompt.

The following table lists each supported code page and its country/region or language:

| Code page | Country/region or language
| 437 | United States
| 850 | Multilingual (Latin I)
| 852 | Slavic (Latin II)
| 855 | Cyrillic (Russian)
| 857 | Turkish
| 860 | Portuguese
| 861 | Icelandic
| 863 | Canadian-French
| 865 | Nordic
| 866 | Russian
| 869 | Modern Greek
| 936 | Chinese

#### Remarks

-

Only the original equipment manufacturer (OEM) code page that is installed with Windows appears correctly in a Command Prompt window that uses Raster fonts. Other code pages appear correctly in full-screen mode or in Command Prompt windows that use TrueType fonts.

-

You don't need to prepare code pages (as in MS-DOS).

-

Programs that you start after you assign a new code page use the new code page. However, programs (except Cmd.exe) that you started before assigning the new code page will continue to use the original code page.

## Examples

To view the active code page setting, type:

```
chcp

```

A message similar to the following appears: `Active code page: 437`

To change the active code page to 850 (Multilingual), type:

```
chcp 850

```

If the specified code page is invalid, the following error message appears: `Invalid code page`

## Related links

- Command-Line Syntax Key
- Code Page BitFields
- Code Page Identifiers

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
