---
title: "DEC and 802.1d BPDU Formats - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-10691-3-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/dec-net/10691-3.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - DEC and 802.1d BPDU Formats Available Languages Updated:May 2, 2005 Document ID:10691 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not impl"
---

# DEC and 802.1d BPDU Formats - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/dec-net/10691-3.html (capture: 2025-03-09, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/dec-net/10691-3.html (Cisco support tech notes & troubleshooting docs, fetched 2025-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# DEC and 802.1d BPDU Formats

### Available Languages

Updated:May 2, 2005 Document ID:10691

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Before You Begin Conventions Prerequisites Components Used Bpdu Formats Related Information

## Introduction

This document describes DEC and IEEE 802.1d Bridge Protocol Data Unit (Bpdu) formats.

## Before You Begin

### Conventions

For more information on document conventions, see the [Cisco Technical Tips Conventions](http://www.cisco.com/en/US/tech/tk801/tk36/technologies_tech_note09186a0080121ac5.shtml).

### Prerequisites

There are no specific prerequisites for this document.

### Components Used

This document is not restricted to specific software and hardware versions.

## Bpdu Formats

A DEC Bpdu has the following format:

>

```
DEC code: E1
bpdu type: 19 hello, 02 topology change notice
version: 01
bit field: 1 byte
1 : topology change notice
2 : topology change notice ack
3 : unused 0
4 : unused 0
5 : unused 0
6 : unused 0
7 : unused 0
8 : use short timers
root priority: 2 bytes
root id: 6 bytes
root path cost: 2 bytes
bridge priority: 2 bytes
bridge id: 6 bytes
port id: 1 byte
message age: 1 byte
hello time: 1 byte
max age: 1 byte
forward delay: 1 byte
```

An IEEE 802.1d Bpdu has the following format:

>

```
protocol id: 0000 IEEE 802.1d
version id: 00
bpdu type: 00 config bpdu, 80 tcn bpdu
bit field: 1 byte
1 : topology change flag
2 : unused 0
3 : unused 0
4 : unused 0
5 : unused 0
6 : unused 0
7 : unused 0
8 : topology change ack
root priority 2 bytes
root id: 6 bytes
root path cost: 4 bytes
bridge priority: 2 bytes
bridge id: 6 bytes
port id: 2 bytes
message age: 2 bytes in 1/256 secs
max age: 2 bytes in 1/256 secs
hello time: 2 bytes in 1/256 secs
forward delay: 2 bytes in 1/256 secs
```

## Related Information

- ** [Technical Support - Cisco Systems](http://www.cisco.com/en/US/customer/support/index.html?referring_site=bodynav) **

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Spanning Tree Protocol
