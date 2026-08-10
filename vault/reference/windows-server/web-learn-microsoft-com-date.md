---
title: "date | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-date
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/date
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/date.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires aut"
---

# date | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/date (capture: 2026-06-06, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/date (Microsoft Learn — Windows Server documentation, fetched 2026-06-06)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/date.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# date

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Displays or sets the system date. If used without parameters, **date** displays the current system date setting and prompts you to enter a new date.

Important

You must be an administrator to use this command.

## Syntax

```
date [/t | <month-day-year>]

```

### Parameters

| Parameter | Description
| `<month-day-year>` | Sets the date specified, where *month* is the month (one or two digits, including values 1 through 12), *day* is the day (one or two digits, including values 1 through 31), and *year* is the year (two or four digits, including the values 00 through 99 or 1980 through 2099). You must separate values for *month*, *day*, and *year* with periods (.), hyphens (-), or slash marks (/).

**Note:** Be mindful if you use 2 digits to represent the year, the values 80-99 correspond to 1980 through 1999.

| /t | Displays the current date without prompting you for a new date.
| /? | Displays help at the command prompt.

## Examples

If command extensions are enabled, to display the current system date, type:

```
date /t

```

To change the current system date to August 3, 2007, you can type any of the following:

```
date 08.03.2007
date 08-03-07
date 8/3/07

```

To display the current system date, followed by a prompt to enter a new date, type:

```
date

```

To keep the current date and return to the command prompt, press **ENTER**. To change the current date, type the new date based on your current date configuration, as seen in the second example above, and then press **ENTER**.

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
