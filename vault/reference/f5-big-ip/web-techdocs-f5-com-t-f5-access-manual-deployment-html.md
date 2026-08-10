---
title: "Manual Deployment"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-t-f5-access-manual-deployment-html
tier: reference
source: https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-macos-7-2-6/c_f5access_installation/t_f5_access_manual_deployment.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Manual Deployment Applies To: Show Versions Manual Deployment Follow these steps to manually install F5 Access on limited Mac devices. 1. Install the F5Access.pkg on the Mac using the native installation process. 2. Launch the application. You will receive sy"
---

# Manual Deployment

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-macos-7-2-6/c_f5access_installation/t_f5_access_manual_deployment.html (capture: 2026-05-12, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-macos-7-2-6/c_f5access_installation/t_f5_access_manual_deployment.html (F5 BIG-IP TechDocs, fetched 2026-05-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Manual Deployment

## Applies To:

Show Versions

# Manual Deployment

Follow these steps to manually install F5 Access on limited Mac devices.

1. Install the F5Access.pkg on the Mac using the native installation process.
2. Launch the application. You will receive system extension prompts twice (for PacketTunnel and DNSRelayProxy extensions). You must enable both the PacketTunnel and DNSRelayProxy extensions.
3. Click Details when prompted.The F5 Access extensions are displayed for enabling.
4. Enable the displayed extensions.
5. Provide your credentials.
6. Enable the displayed extensions.
7. Launch the App and Allow the below prompt to Add VPN configurations ( If you configure any via connectivity profile before downloading the package, Those VPN configurations also will be reflected here) **Note: **To add the VPN configurations in connectivity profile before downloading the MacF5Access.pkg, please refer point 11 in [https://techdocs.f5.com/en-us/edge-client-7-2-5-1/big-ip-access-policy-manager-edge-client-and-application-configuration-7-2-5-1/big-ip-edge-client-and-f5-access-for-macos.html](https://techdocs.f5.com/en-us/edge-client-7-2-5-1/big-ip-access-policy-manager-edge-client-and-application-configuration-7-2-5-1/big-ip-edge-client-and-f5-access-for-macos.html)
8. Add the VPN name and server details in the app. . .
9. Click Connect after adding the VPN details. The APM Virtual Server (VS) must be trusted, and the CA certificate should reside in the System keychain. If the certificate is in the Login keychain, delete it and reinstall it in the System keychain.

Overview: F5 Access for macOS Installation [Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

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
