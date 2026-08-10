---
title: "Frame Relay to ATM Service Interworking (FRF.8) on the 7200 Series Router Using Inverse Multiplexing Over ATM (IMA) - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-42147-frf8-ima-42147-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-to-frame-relay-interworking/42147-frf8-ima-42147.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Frame Relay to ATM Service Interworking (FRF.8) on the 7200 Series Router Using Inverse Multiplexing Over ATM (IMA) Available Languages Updated:November 15, 2007 Document ID:42147 Bias-Free Language The documentation set for this product strives to use bias-free language. F"
---

# Frame Relay to ATM Service Interworking (FRF.8) on the 7200 Series Router Using Inverse Multiplexing Over ATM (IMA) - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-to-frame-relay-interworking/42147-frf8-ima-42147.html (capture: 2025-02-18, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/asynchronous-transfer-mode-atm/atm-to-frame-relay-interworking/42147-frf8-ima-42147.html (Cisco support tech notes & troubleshooting docs, fetched 2025-02-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Frame Relay to ATM Service Interworking (FRF.8) on the 7200 Series Router Using Inverse Multiplexing Over ATM (IMA)

### Available Languages

Updated:November 15, 2007 Document ID:42147

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Prerequisites Requirements Components Used Conventions Configure Network Diagram Configurations Verify Troubleshoot Troubleshooting Commands Related Information

## Introduction

The [Broadband Forum](http://www.broadband-forum.org/) (formerly the Frame Relay Forum) defines the Frame Relay-to-ATM service interworking function in its FRF.8 implementation agreement. A typical configuration of FRF.8 consists of a Frame Relay endpoint, an ATM endpoint, and an interworking (IWF) device. A Cisco 7200 series router with a PA-A3 port adapter can provide the interworking functions as of Cisco IOS® Software Release 12.1(5)T. Cisco 2600 and 3600 series routers and the MC3810 also can provide the interworking functions as well. The Frame Relay-to-ATM Service Interworking (FRF.8) feature benefits internet service providers that need to link Frame Relay and ATM networks, especially those networks with ATM backbones and Frame Relay end users.

Inverse Multiplexing over ATM (IMA) is a [Broadband Forum](http://www.broadband-forum.org/) specification (af-phy-0086.000). It involves inverse multiplexing and de-multiplexing of ATM cells in a cyclical fashion among physical links grouped to form a higher-bandwidth and logical link. The rate of the logical link is approximately the sum of the rate of the physical links in the IMA group. Streams of cells are distributed in a round-robin manner across the multiple T1/E1 links and reassembled at the destination to form the original cell stream. Sequencing is provided using IMA Control Protocol (ICP) cells.

This document presents a sample configuration for FRF.8 on a 7200 series router with a PA-8T1-IMA.

## Prerequisites

### Requirements

Before attempting this configuration, ensure that you meet these requirements:

-

Understand router configurations for both Frame-Relay and ATM / IMA.

-

Familiar with encapsulation types, frame, cell formats and layer 1 troubleshooting.

-

Understand cabling.

Related topics not covered in this document can be found in the Related Information

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- ATM to Frame Relay Interworking
