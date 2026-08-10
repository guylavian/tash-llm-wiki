---
title: "Import a Certificate Revocation List"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-0c669734-1edf-4838-904a-037ea8ca45fd-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-0C669734-1EDF-4838-904A-037EA8CA45FD.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A certificate revocation list (CRL) is a list of subscribers and their certificate status. When a potential user attempts to access a server, the server denies access based on the CRL entry for that particular user. The list contains the following items: - Revoked certificates an"
---

# Import a Certificate Revocation List

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-0C669734-1EDF-4838-904A-037EA8CA45FD.html (capture: 2022-05-26, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-0C669734-1EDF-4838-904A-037EA8CA45FD.html (VMware NSX-T Data Center documentation, fetched 2022-05-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A certificate revocation list (CRL) is a list of subscribers and their certificate status. When a potential user attempts to access a server, the server denies access based on the CRL entry for that particular user.

##

The list contains the following items:

- Revoked certificates and the reasons for revocation
- Dates the certificates are issued
- Entities that issued the certificates
- Proposed date for the next release

## Prerequisites

Verify that a CRL is available.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select System > Certificates.
3. Click the CRLs tab.
4. Click Import and add the CRL details.
| Option | Description
| Name | Assign a name to the CRL.
| Certificate Contents |

Copy all of the items in the CRL and paste them in this section.

A sample CRL.

```
-----BEGIN X509 CRL-----
MIIBODCB4zANBgkqhkiG9w0BAQQFADBgMQswCQYDVQQGEwJBVTEMMAoGA1UECBMD
UUxEMRkwFwYDVQQKExBNaW5jb20gUHR5LiBMdGQuMQswCQYDVQQLEwJDUzEbMBkG
A1UEAxMSU1NMZWF5IGRlbW8gc2VydmVyFw0wMTAxMTUxNjI2NTdaFw0wMTAyMTQx
NjI2NTdaMFIwEgIBARcNOTUxMDA5MjMzMjA1WjASAgEDFw05NTEyMDEwMTAwMDBa
MBMCAhI0Fw0wMTAxMTUxNjE5NDdaMBMCAhI1Fw0wMTAxMTUxNjIzNDZaMA0GCSqG
SIb3DQEBBAUAA0EAHPjQ3M93QOj8Ufi+jZM7Y78TfAzG4jJn/E6MYBPFVQFYo/Gp
UZexfjSVo5CIyySOtYscz8oO7avwBxTiMpDEQg==
-----END X509 CRL--
```

| Description | Enter a summary of what is included in this CRL.
5. Click Import.

## Results

The imported CRL appears as a link.

**

#####

#####

:

#####

|

x

#####

" "?
