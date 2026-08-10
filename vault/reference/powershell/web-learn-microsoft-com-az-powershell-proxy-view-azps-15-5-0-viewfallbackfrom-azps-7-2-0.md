---
title: "Use the Az PowerShell module behind a proxy | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-az-powershell-proxy-view-azps-15-5-0-viewfallbackfrom-azps-7-2-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/az-powershell-proxy?view=azps-15.5.0&viewFallbackFrom=azps-7.2.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.5.0/az-powershell-proxy.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires author"
---

# Use the Az PowerShell module behind a proxy | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/az-powershell-proxy?view=azps-15.5.0&viewFallbackFrom=azps-7.2.0 (capture: 2026-05-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/az-powershell-proxy?view=azps-15.5.0&viewFallbackFrom=azps-7.2.0 (Microsoft Learn — PowerShell documentation, fetched 2026-05-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.5.0/az-powershell-proxy.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Use the Az PowerShell module behind a proxy

If a proxy is necessary for HTTP request, the Azure PowerShell team recommends the following proxy configuration for different platforms:

| **Platform** | **Recommended Proxy Settings** | **Comment**
| Windows PowerShell 5.1 | System proxy settings | Use the system proxy settings (internet options).
| PowerShell 7 on Windows | System proxy settings | Proxy could be configured by setting both HTTP_PROXY and HTTPS_PROXY environment variables, plus optional NO_PROXY.
| PowerShell 7 on macOS | System proxy settings | Proxy could be configured by setting both HTTP_PROXY and HTTPS_PROXY environment variables, plus optional NO_PROXY.
| PowerShell 7 on Linux | Set both HTTP_PROXY and HTTPS_PROXY environment variables, plus optional NO_PROXY | The environment variables should be set before starting PowerShell, otherwise they may not be respected.

The environment variables used are:

- HTTP_PROXY: the proxy server used on HTTP requests.
- HTTPS_PROXY: the proxy server used on HTTPS requests.
- NO_PROXY: a comma-separated list of hostnames that should be excluded from proxying.

On systems where environment variables are case-sensitive, the variable names may be all lowercase or all uppercase. The lowercase names are checked first.

## See also

- HttpClient.DefaultProxy Property API reference

---

## Additional resources

---

- Last updated on 2026-05-05
