---
title: "bitsadmin util and setieproxy | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-bitsadmin-util-and-setieproxy
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-util-and-setieproxy
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/bitsadmin-util-and-setieproxy.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access"
---

# bitsadmin util and setieproxy | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-util-and-setieproxy (capture: 2026-05-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bitsadmin-util-and-setieproxy (Microsoft Learn — Windows Server documentation, fetched 2026-05-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/bitsadmin-util-and-setieproxy.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# bitsadmin util and setieproxy

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Set the proxy settings to use when transferring files using a service account. You must run this command from an elevated command prompt for it to complete successfully.

Note

This command isn't supported by BITS 1.5 and earlier.

## Syntax

```
bitsadmin /util /setieproxy <account> <usage> [/conn <connectionname>]

```

### Parameters

| Parameter | Description
| account | Specifies the service account whose proxy settings you want to define. Possible values include:

- LOCALSYSTEM
- NETWORKSERVICE
- LOCALSERVICE.

| usage | Specifies the form of proxy detection to use. Possible values include:

- **NO_PROXY.** Don't use a proxy server.
- **AUTODETECT.** Automatically detect the proxy settings.
- **MANUAL_PROXY.** Use a specified proxy list and bypass list. You must specify your lists immediately after the usage tag. For example, `MANUAL_PROXY proxy1,proxy2 NULL`.

- **Proxy list.** A comma-delimited list of proxy servers to use.
- **Bypass list.** A space-delimited list of host names or IP addresses, or both, for which transfers are not to be routed through a proxy. This can be <local> to refer to all servers on the same LAN. Values of NULL or may be used for an empty proxy bypass list.

- **AUTOSCRIPT.** Same as **AUTODETECT**, except it also runs a script. You must specify the script URL immediately after the usage tag. For example, `AUTOSCRIPT http://server/proxy.js`.
- **RESET.** Same as **NO_PROXY**, except it removes the manual proxy URLs (if specified) and any URLs discovered using automatic detection.

| connectionname | Optional. Used with the **/conn** parameter to specify which modem connection to use. If you don't specify the **/conn** parameter, BITS uses the LAN connection.

### Remarks

Each successive call using this switch replaces the previously specified usage, but not the parameters of the previously defined usage. For example, if you specify **NO_PROXY**, **AUTODETECT**, and **MANUAL_PROXY** on separate calls, BITS uses the last supplied usage, but keeps the parameters from the previously defined usage.

## Examples

To set the proxy usage for the LOCALSYSTEM account:

```
bitsadmin /util /setieproxy localsystem AUTODETECT

```

```
bitsadmin /util /setieproxy localsystem MANUAL_PROXY proxy1,proxy2,proxy3 NULL

```

```
bitsadmin /util /setieproxy localsystem MANUAL_PROXY proxy1:80

```

## Related links

-

Command-Line Syntax Key

-

bitsadmin util command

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
