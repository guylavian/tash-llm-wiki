---
title: "Compliance-Based Configuration"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-4dc676d9-de14-403e-a861-3aa2eca56fdf-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4DC676D9-DE14-403E-A861-3AA2ECA56FDF.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX-T Data Center can be configured to use FIPS 140-2 validated cryptographic modules to run in FIPS-compliant mode. The modules are validated to FIPS 140-2 standards by the NIST Cryptographic Module Validation Program (CMVP). All exceptions to FIPS compliance can be retrieved us"
---

# Compliance-Based Configuration

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4DC676D9-DE14-403E-A861-3AA2ECA56FDF.html (capture: 2022-01-24, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4DC676D9-DE14-403E-A861-3AA2ECA56FDF.html (VMware NSX-T Data Center documentation, fetched 2022-01-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX-T Data Center can be configured to use FIPS 140-2 validated cryptographic modules to run in FIPS-compliant mode. The modules are validated to FIPS 140-2 standards by the NIST Cryptographic Module Validation Program (CMVP).

All exceptions to FIPS compliance can be retrieved using the compliance report. See View Compliance Status Report for more information.

The following validated modules are used in NSX-T Data Center 2.5:

- VMware OpenSSL FIPS Object Module version 2.0.9: [Certificate #2839](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/Certificate/2839)
- VMware’s OpenSSL FIPS Object Module version 2.0.20-vmw: [Certificate #3550](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/Certificate/3550)
- BC-FJA (Bouncy Castle FIPS Java API) version 1.0.1: [Certificate #3152](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/Certificate/3152)
- VMware’s IKE Crypto Module version 1.1.0: [Certificate #3435](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/Certificate/3435)
- VMware’s VPN Crypto Module version 1.0: [Certificate #3542](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/Certificate/3542)

You can find more information about the cryptographic modules that VMware has validated against the FIPS 140-2 standard here: [https://www.vmware.com/security/certifications/fips.html](https://www.vmware.com/security/certifications/fips.html).

By default, load balancer uses modules that have FIPS mode turned off. You can turn on FIPS mode for the modules used by load balancer. See Configure Global FIPS Compliance Mode for Load Balancer for more information.

**

#####

#####

:

#####

|

x

#####

" "?
