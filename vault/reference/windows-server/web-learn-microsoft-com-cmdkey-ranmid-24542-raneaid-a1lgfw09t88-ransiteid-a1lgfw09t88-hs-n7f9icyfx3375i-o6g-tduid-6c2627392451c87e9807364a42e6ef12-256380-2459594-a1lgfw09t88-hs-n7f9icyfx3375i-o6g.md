---
title: "cmdkey | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-cmdkey-ranmid-24542-raneaid-a1lgfw09t88-ransiteid-a1lgfw09t88-hs-n7f9icyfx3375i-o6g-tduid-6c2627392451c87e9807364a42e6ef12-256380-2459594-a1lgfw09t88-hs-n7f9icyfx3375i-o6g
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmdkey?ranMID=24542&ranEAID=a1LgFw09t88&ranSiteID=a1LgFw09t88-hS..n7f9iCyFX3375i.O6g&tduid=(6c2627392451c87e9807364a42e6ef12)(256380)(2459594)(a1LgFw09t88-hS..n7f9iCyFX3375i.O6g)()
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/cmdkey.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this p"
---

# cmdkey | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmdkey?ranMID=24542&ranEAID=a1LgFw09t88&ranSiteID=a1LgFw09t88-hS..n7f9iCyFX3375i.O6g&tduid=(6c2627392451c87e9807364a42e6ef12)(256380)(2459594)(a1LgFw09t88-hS..n7f9iCyFX3375i.O6g)() (capture: 2026-04-14, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmdkey?ranMID=24542&ranEAID=a1LgFw09t88&ranSiteID=a1LgFw09t88-hS..n7f9iCyFX3375i.O6g&tduid=(6c2627392451c87e9807364a42e6ef12)(256380)(2459594)(a1LgFw09t88-hS..n7f9iCyFX3375i.O6g)() (Microsoft Learn — Windows Server documentation, fetched 2026-04-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/cmdkey.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# cmdkey

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Creates, lists, and deletes stored user names and passwords or credentials.

## Syntax

```
cmdkey [{/add:<targetname>|/generic:<targetname>}] {/smartcard | /user:<username> [/pass:<password>]} [/delete{:<targetname> | /ras}] /list:<targetname>

```

### Parameters

| Parameters | Description
| /add:`<targetname>` | Adds a user name and password to the list.

Requires the parameter of `<targetname>` which identifies the computer or domain name that this entry will be associated with.

| /generic:`<targetname>` | Adds generic credentials to the list.

Requires the parameter of `<targetname>` which identifies the computer or domain name that this entry will be associated with.

| /smartcard | Retrieves the credential from a smart card. If more than one smart card is found on the system when this option is used, **cmdkey** displays information about all available smart cards, and then prompts the user to specify which one to use.
| /user:`<username>` | Specifies the user or account name to store with this entry. If `<username>` isn't supplied, it will be requested.
| /pass:`<password>` | Specifies the password to store with this entry. If `<password>` isn't supplied, it will be requested. Passwords are not displayed after they're stored.
| /delete:`{<targetname> \| /ras}` | Deletes a user name and password from the list. If `<targetname>` is specified, that entry is deleted. If `/ras` is specified, the stored remote access entry is deleted.
| /list:`<targetname>` | Displays the list of stored user names and credentials. If `<targetname>` isn't specified, all stored user names and credentials are listed.
| /? | Displays help at the command prompt.

## Examples

To display a list of all user names and credentials that are stored, type:

```
cmdkey /list

```

To add a user name and password for user *Mikedan* to access computer *Server01* with the password *Kleo*, type:

```
cmdkey /add:server01 /user:mikedan /pass:Kleo

```

To add a user name and password for user *Mikedan* to access computer *Server01* and prompt for the password whenever Server01 is accessed, type:

```
cmdkey /add:server01 /user:mikedan

```

To delete a credential stored by remote access, type:

```
cmdkey /delete /ras

```

To delete a credential stored for *Server01*, type:

```
cmdkey /delete:server01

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

- Last updated on 2024-11-01
