---
title: "Traffic Shaping with the Cisco 2600 and 3600 Router Series E3/T3/OC3 ATM Interfaces - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-10529-traffic-shape-3600-html-referring-site-bodynav
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-traffic-management/10529-traffic-shape-3600.html?referring_site=bodynav
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Traffic Shaping with the Cisco 2600 and 3600 Router Series E3/T3/OC3 ATM Interfaces Available Languages Download Options - PDF (34.0 KB) View with Adobe Reader on a variety of devices Updated:December 12, 2005 Document ID:10529 Bias-Free Language The documentation set for t"
---

# Traffic Shaping with the Cisco 2600 and 3600 Router Series E3/T3/OC3 ATM Interfaces - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-traffic-management/10529-traffic-shape-3600.html?referring_site=bodynav (capture: 2024-04-22, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-traffic-management/10529-traffic-shape-3600.html?referring_site=bodynav (Cisco support tech notes & troubleshooting docs, fetched 2024-04-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Traffic Shaping with the Cisco 2600 and 3600 Router Series E3/T3/OC3 ATM Interfaces

### Available Languages

### Download Options

- PDF (34.0 KB)
View with Adobe Reader on a variety of devices

Updated:December 12, 2005 Document ID:10529

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Prerequisites Requirements Components Used Conventions Features and Benefits Service Classes UBR VBR-rt VBR-nrt CBR ABR UBR+ Related Information

## Introduction

This document describes how to configure ATM traffic shaping on Cisco 2600, 3600, 4000, and 4500 Router Series. The main difference in the support of ATM traffic shaping on the 4000/4500 in comparison to the 2600/3600 router series is that the 4000/4500 platforms support only three service classes while the 2600/3600 Router Series support all traffic types. Other differences are discussed in the Features and Benefits section of this document.

The service classes supported on the 4000/4500 Router Series are:

-

Unspecified Bit Rate (UBR)

-

Non-real time variable bit rate (VBR-nrt)

-

Unspecified Bit Rate Plus (UBR+)

Cisco 2600/3600 Router Series support real time variable bit rate (VBR-rt), Constant Bit Rate (CBR), and Available Bit Rate (ABR) in addition to UBR, VBR-nrt, and UBR+.

The table below shows the Network Modules (NPs) for 2600/3600 Router Series and Network Processor Modules (NPMs) for 4000/4500 Router Series that support ATM traffic shaping.

| 2600 and 3600 Router Series NMs | 4000 and 4500 Router Series NPMs
| NM-1A-E3 | NP-1A-E3
| NM-1A-T3 | NP-1A-DS3
| NM-1A-OC3 | NP-1A-SM
|   | NP-1A-MM
|   | NP-1A-SM-LR

For background information on how these modules work with Cisco 2600 and 3600 routers, please see the Related Information section of this document. See the Related Information

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 12-Dec-2005 | Initial Release

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- ATM Traffic Management
