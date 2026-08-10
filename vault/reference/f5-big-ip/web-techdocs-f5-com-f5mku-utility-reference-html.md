---
title: "The f5mku utility: Reference"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-f5mku-utility-reference-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-secure-vault-administration/f5mku_utility_reference.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : The f5mku utility: Reference Applies To: Show Versions BIG-IP LTM - 21.1.0 , 21.0.0, 17.5.1, 17.5.0, 17.1.3, 17.1.2, 17.1.1, 17.1.0, 17.0.0, 16.1.6, 16.1.5, 16.1.4, 16.1.3, 16.1.2, 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.8, 15.1.7, 15.1.6, 15.1.5, 15.1.4, 15.1.3"
---

# The f5mku utility: Reference

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-secure-vault-administration/f5mku_utility_reference.html (capture: 2026-05-08, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-secure-vault-administration/f5mku_utility_reference.html (F5 BIG-IP TechDocs, fetched 2026-05-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : The f5mku utility: Reference

## Applies To:

Show Versions

### BIG-IP LTM

- 21.1.0 , 21.0.0, 17.5.1, 17.5.0, 17.1.3, 17.1.2, 17.1.1, 17.1.0, 17.0.0, 16.1.6, 16.1.5, 16.1.4, 16.1.3, 16.1.2, 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.8, 15.1.7, 15.1.6, 15.1.5, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.5, 14.1.4, 14.1.3, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.5, 13.1.4, 13.1.3, 13.1.1, 13.1.0

### BIG-IP DNS

- 21.1.0 , 21.0.0, 17.5.1, 17.5.0, 17.1.3, 17.1.2, 17.1.1, 17.1.0, 17.0.0, 16.1.6, 16.1.5, 16.1.4, 16.1.3, 16.1.2, 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.8, 15.1.7, 15.1.6, 15.1.5, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.5, 14.1.4, 14.1.3, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.5, 13.1.4, 13.1.3, 13.1.1, 13.1.0

# The f5mku utility: Reference

## The f5mku utility: Reference

The f5mku utility is a cryptographic tool for managing passwords and passphrases. The available command options that display when you type f5mku -h at a system prompt are listed below. F5 recommends not using the f5mku utility on a BIG-IQ system. F5 strongly recommends that you avoid using the -r option to reset a master key. Using -r without first decrypting the passwords or passphrases on configuration objects will cause any subsequent configuration load operation to fail. Use the TMOS Shell (tmsh) command modify /sys master-key prompt-for-passwordinstead.

```
[a2w@COSFL02:/S1-green-P:Active:Disconnected] ~ # f5mku -h

Usage: f5mku [d:?fhHi:r:t:uUvYZq:]

Required parameters: (one of these must be specified)
-d bits generate a base64 encoded RSA key and output to stdout
-f fetch unit key
-Z dump debug information
-i file import key saved via ---
-r key rekey with the specifed master key (b64 encoded). Use with caution.

Optional parameters:
-? -h this help
-q Query if given string matches current master key
-t # Timeout value in seconds (1-500)
-u Unit test posture (no HAL)
-U Test unit key functionality
-H Force I/O to HAL storage
-K Displays the master key
-v set verbose mode
-Y Answer Yes to any queries

```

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
