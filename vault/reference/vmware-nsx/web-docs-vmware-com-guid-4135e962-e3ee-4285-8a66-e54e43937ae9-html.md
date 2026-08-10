---
title: "Import a CA Certificate"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-4135e962-e3ee-4285-8a66-e54e43937ae9-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4135E962-E3EE-4285-8A66-E54E43937AE9.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can import a signed CA certificate. After the import and activation, other certificates signed by that CA will be trusted by NSX-T Data Center. Note that only RSA-based certificates are supported. Prerequisites Verify that a CA certificate is available. Procedure 1. From your"
---

# Import a CA Certificate

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4135E962-E3EE-4285-8A66-E54E43937AE9.html (capture: 2022-05-26, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4135E962-E3EE-4285-8A66-E54E43937AE9.html (VMware NSX-T Data Center documentation, fetched 2022-05-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can import a signed CA certificate. After the import and activation, other certificates signed by that CA will be trusted by NSX-T Data Center.

##

Note that only RSA-based certificates are supported.

## Prerequisites

Verify that a CA certificate is available.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select System > Certificates.
3. Select Import > Import CA Certificate and enter the certificate details.
| Option | Description
| Name | Assign a name to the CA certificate.
| Certificate Contents | Browse to the CA certificate file on your computer and add the file.
| Description | Enter a summary of what is included in this CA certificate.
| Service Certificate | Set to Yes to use this certificate for services such as a load balancer and VPN. Set to No if this certificate is for the NSX Manager nodes.
4. Click Import.

**

#####

#####

:

#####

|

x

#####

" "?
