---
title: "Device Certificate Management"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-device-certificate-management-html
tier: reference
source: https://techdocs.f5.com/en-us/big-ip-system-ssl-administration-ditamap/device-certificate-management.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Device Certificate Management Applies To: Show Versions Device Certificate Management About BIG-IP device certificates and keys Before BIG-IP systems can exchange data with one another, they need to exchange device certificates, that is, digital certificates"
---

# Device Certificate Management

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/big-ip-system-ssl-administration-ditamap/device-certificate-management.html (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/big-ip-system-ssl-administration-ditamap/device-certificate-management.html (F5 BIG-IP TechDocs, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Device Certificate Management

## Applies To:

Show Versions

# Device Certificate Management

## About BIG-IP device certificates and keys

Before BIG-IP systems can exchange data with one another, they need to exchange device certificates, that is, digital certificates and keys used for secure communication. For example, multiple BIG-IP systems might need to verify credentials before communicating with each other to collect performance data over a wide area network, for global traffic management. A default device certificate and key are located in these directories on the BIG-IP system: Device certificate file /config/httpd/conf/ssl.crt/server.crt Device key file /config/httpd/conf/ssl.key/server.key The BIG-IP system offers a certificate management user role for managing digital certificates on the BIG-IP system.

## Device certificate requirements

BIG-IP devices use SSL certificates for authentication and communication among BIG-IP devices on the network. For this authentication and communication between BIG-IP devices to function properly, you should be aware of the following:

- Device certificates must reside in the correct locations on each BIG-IP system.
- Device certificates must be valid and must not be expired.
- BIG-IP device group members require unique device certificates that you must maintain and renew independently.
- You must manage device certificates for any BIG-IP DNS (previously Global Traffic Manager) deployment.
- You must manage device certificates for any BIG-IP Application Acceleration Manager (AAM) symmetric deployment.
- For BIG-IP DNS deployments and AAM symmetric deployments, if you update or renew device certificates after they have expired, you must ensure that you copy the new certificates to the remote BIG-IP devices. BIG-IP devices exchange device certificates when running these scripts:

```
bigip_add (BIG-IP DNS and AAM)
big3d_install (BIG-IP DNS only)
```

## About trusted device certificates

The BIG-IP system uses a trusted device certificate or a certificate chain to authenticate another system. For example, a BIG-IP system running BIG-IP DNS might send a request to a Local Traffic Manager system. In this case, the Local Traffic Manager system receiving the request checks its trusted device certificate or certificate chain to authenticate the request.

## BIG-IP Device Certificate Management

### Importing a device certificate

You can use the Configuration utility to import a device certificate from a management workstation.

1. From the Main tab, click System Certificate Management Device Certificate Management Device Certificate .
2. From the Import Type list, select Certificate.
3. For the Certificate Source setting, select Upload File and browse to select the certificate to upload.
4. Click Import.

### Renewing a device certificate

You can use the Configuration utility to renew a device certificate that has expired.

1. From the Main tab, click SystemCertificate ManagementDevice Certificate ManagementDevice Certificate.
2. Click Renew.
3. Modify or retain the device certificate properties.
4. Click Finished.

### Exporting a device certificate

You can use the Configuration utility to export a device certificate to a management workstation.

1. From the Main tab, click System Certificate Management Device Certificate Management Device Certificate .
2. Click Export.
3. Click Download server.crt to export a copy of the device certificate to the management workstation.

### Importing a device certificate/key pair

You can use the Configuration utility to import a device certificate/key pair from a management workstation.

1. From the Main tab, click System Certificate Management Device Certificate Management Device Key .
2. Click Import.
3. From the Import Type list, select Certificate and Key.
4. For the Certificate Source setting, select Upload File and browse to select the certificate to upload.
5. For the Key Source setting, select Upload File and browse to select the key to upload.
6. Click Import.

[Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

#### Have a Question?

[Support and Sales >](https://www.f5.com/company/contact)

---

#### About F5

- [Corporate Information](https://f5.com/about-us)
- [Newsroom](https://f5.com/about-us/news)
- [Investor Relations](https://f5.com/about-us/investor-relations)
- [Careers](https://f5.com/careers)
- [About AskF5](https://support.f5.com/csp/about)

#### Education

- [Training](https://f5.com/education/training)
- [Certification](https://f5.com/education/certification)
- [F5 University](https://university.f5.com/)
- [Free Online Training](https://f5.com/education/training/free-courses)

#### F5 Sites

- [F5.com](https://f5.com/)
- [DevCentral](https://devcentral.f5.com/)
- [Support Portal](https://support.f5.com/csp/home)
- [Partner Central](https://partners.f5.com/)
- [F5 Labs](https://www.f5.com/labs)

#### Support Tasks

- [Read Support Policies](https://f5.com/support/support-policies)
- [Create Service Request](https://support.f5.com/csp/my-support/service-request)
- [Leave feedback [+]](https://support.f5.com/csp/siteFeedback)

©2023 F5, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
