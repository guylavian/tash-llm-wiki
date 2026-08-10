---
title: "Connect the CSS 11000 to a Catalyst 6000 with the Gigabit Ethernet Interface - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-22005-css-cat6k-ge-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/application-networking-services/css-11500-series-content-services-switches/22005-css-cat6k-ge.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Connect the CSS 11000 to a Catalyst 6000 with the Gigabit Ethernet Interface Available Languages Updated:January 30, 2006 Document ID:22005 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation se"
---

# Connect the CSS 11000 to a Catalyst 6000 with the Gigabit Ethernet Interface - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/application-networking-services/css-11500-series-content-services-switches/22005-css-cat6k-ge.html (capture: 2023-09-27, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/application-networking-services/css-11500-series-content-services-switches/22005-css-cat6k-ge.html (Cisco support tech notes & troubleshooting docs, fetched 2023-09-27)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Connect the CSS 11000 to a Catalyst 6000 with the Gigabit Ethernet Interface

### Available Languages

Updated:January 30, 2006 Document ID:22005

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Before You Begin Conventions Prerequisites Components Used Configuration Steps CSS 11000 Catalyst 6000 Related Information

## Introduction

This document describes the proper procedure to connect the Content Services Switch (CSS) to a Catalyst 6000 series switch with a Gigabit Ethernet (GE) interface.

## Before You Begin

### Conventions

For more information on document conventions, see the Cisco Technical Tips Conventions.

### Prerequisites

Readers of this document should be knowledgeable of the following:

-

Basic CSS configuration fundamentals.

-

Basic Catalyst switch configuration fundamentals.

### Components Used

The information in this document is based on the software and hardware versions below.

-

CSS software version 5.0 build 33

-

All CSS hardware revisions.

-

Catalyst switch running Cisco IOS System Software.

The information presented in this document was created from devices in a specific lab environment. All of the devices used in this document started with a cleared (default) configuration. If you are working in a live network, ensure that you understand the potential impact of any command before using it.

## Configuration Steps

The following section provides the steps to configure the CSS and the Catalyst switch.

### CSS 11000

In light to normal load, set the CSS interface to 1Gbits-FD-no-pause. If this is done, make sure you set the Catalyst interface to disable port negotiation and turn off the send and receive flow control on the Catalyst (refer to the Catalyst configuration steps below).

>

```

CSS11800(config)# **interface 2/1 **
CSS11800(config-if[ 2/1])# **phy 1Gbits-FD-no-pause**

```

If expected to be heavily utilized, you should consider setting the CSS to 1Gbits-FD-sym-asym. If this is done, make sure you turn on the send and receive flow control on the Catalyst (refer to the Catalyst configuration steps below).

>

```

CSS11800(config)# **interface 2/1 **
CSS11800(config-if[ 2/1])# **phy 1Gbits-FD-sym-asym**

```

### Catalyst 6000

If you configured 1Gbits-FD-no-pause above, set the Catalyst to disable port negotiation and turn off the send and receive flow control.

>

```

cat(config)#**int GigabitEthernet 1/1 **
cat(config-if)#**speed 1000**
cat(config-if)#**flowcontrol send off **
cat(config-if)#**flowcontrol receive off**

```

If you configured 1Gbits-FD-sym-asym above, set the Catalyst to turn on the send and receive flow control.

>

```

cat(config)#**int GigabitEthernet 1/1**
cat(config-if)#**speed 1000 **
cat(config-if)#**flowcontrol send on**
cat(config-if)#**flowcontrol receive on**

```

## Related Information

- ** CSS 11000 Series Content Services Switches Hardware Support **
- ** CSS 11500 Series Content Services Switches Hardware Support **
- ** Download CSS 11000 Software **
- ** Download CSS 11500 Software **
- ** Technical Support - Cisco Systems **

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 30-Jan-2006 | Initial Release

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Catalyst 6500 Series Switches
