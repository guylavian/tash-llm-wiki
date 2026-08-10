---
title: "Cisco WAAS Troubleshooting Guide for Release 4.1.3 and Later - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-index-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-software/413/index.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Cisco WAAS Troubleshooting Guide for Release 4.1.3 and Later Available Languages Updated:March 6, 2019 Document ID:1551882474399791 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-"
---

# Cisco WAAS Troubleshooting Guide for Release 4.1.3 and Later - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-software/413/index.html (capture: 2025-02-14, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-software/413/index.html (Cisco support tech notes & troubleshooting docs, fetched 2025-02-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Cisco WAAS Troubleshooting Guide for Release 4.1.3 and Later

### Available Languages

Updated:March 6, 2019 Document ID:1551882474399791

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

- 1 Audience
- 2 Organization
- 3 Related Documentation

This guide provides a systematic approach to identifying and remedying problems that may arise as you use your WAAS system over a period of time. This guide is not intended to replace configuration best practices or to be an all-inclusive guide for every application. Rather, it is an attempt to provide you with the knowledge and skills necessary to correct the most common issues that you may encounter.

This guide applies to WAAS version 4.1.3 and later releases.

##

## Audience

This article is intended for trained network administrators who have experience with the configuration and maintenance of the WAAS system.

## Organization

This article consists of the following major sections:

Understanding the WAAS Architecture and Traffic Flow

Preliminary WAAS Troubleshooting

Troubleshooting Optimization

Troubleshooting Application Acceleration

Troubleshooting the CIFS AO

Troubleshooting the HTTP AO

Troubleshooting the EPM AO

Troubleshooting the MAPI AO

Troubleshooting the NFS AO

Troubleshooting the SSL AO

Troubleshooting the Video AO

Troubleshooting the Generic AO

Troubleshooting Overload Conditions

Troubleshooting WCCP

Troubleshooting AppNav

Troubleshooting Disk and Hardware Problems

Troubleshooting Serial Inline Clusters

Troubleshooting vWAAS

Troubleshooting WAAS Express

Troubleshooting NAM Integration

## Related Documentation

- [Release Notes for Cisco Wide Area Application Services](http://www.cisco.com/en/US/products/ps6870/prod_release_notes_list.html)
- [Cisco Wide Area Application Services Quick Configuration Guide](http://www.cisco.com/en/US/products/ps6870/products_installation_and_configuration_guides_list.html)
- [Cisco Wide Area Application Services Configuration Guide](http://www.cisco.com/en/US/products/ps6870/products_installation_and_configuration_guides_list.html)
- [Cisco Wide Area Application Services vWAAS Installation and Configuration Guide](http://www.cisco.com/en/US/products/ps6870/products_installation_and_configuration_guides_list.html)
- [Cisco Wide Area Application Services Command Reference](http://www.cisco.com/en/US/products/ps6870/prod_command_reference_list.html)
- [Cisco Wide Area Application Services Upgrade Guide](http://www.cisco.com/en/US/products/ps6870/prod_installation_guides_list.html)
- [Cisco Wide Area Application Services API Reference](http://www.cisco.com/en/US/products/ps6870/products_programming_reference_guides_list.html)
- [Cisco Wide Area Application Services Monitoring Guide](http://www.cisco.com/en/US/products/ps6870/products_user_guide_list.html)
- [Using the Print Utilities to Troubleshoot and Fix Samba Driver Installation Problems](http://www.cisco.com/en/US/docs/app_ntwk_services/waas/waas/print_utility/troubleshooting/guide/PrntUtil.html)
- [Cisco WAAS Installation and Configuration Guide for Windows on a Virtual Blade](http://www.cisco.com/en/US/docs/app_ntwk_services/waas/waas/v411/wow/guide/wowguide.html)
- [Cisco WAAS Installation and Configuration Guide for ACNS on a Virtual Blade](http://www.cisco.com/en/US/docs/app_ntwk_services/waas/waas/v413/aow/guide/acnsvbguide.html)
- [Cisco WAAS on Service Modules for Cisco Access Routers](http://www.cisco.com/en/US/products/ps6870/products_installation_and_configuration_guides_list.html)
- [Cisco SRE Service Module Configuration and Installation Guide](http://www.cisco.com/en/US/docs/routers/access/interfaces/software/feature/guide/ism-sm-sre.html)
- [Configuring Cisco WAAS Network Modules for Cisco Access Routers](http://www.cisco.com/en/US/docs/app_ntwk_services/waas/waas/v403/module/configuration/guide/wsnmecfg.html)

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Wide Area Application Services (WAAS) Software
