---
title: "MS Windows Load Balancing Server: Issues with Switching and Routing - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-10608-ms-wlbs-html-referring-site-bodynav
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/ms-windows-networking/10608-ms-wlbs.html?referring_site=bodynav
family: web-cisco-com
documentKind: "Web"
abstract: "- - - MS Windows Load Balancing Server: Issues with Switching and Routing Available Languages Download Options - PDF (7.3 KB) View with Adobe Reader on a variety of devices Updated:October 4, 2005 Document ID:10608 Bias-Free Language The documentation set for this product strives"
---

# MS Windows Load Balancing Server: Issues with Switching and Routing - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/ms-windows-networking/10608-ms-wlbs.html?referring_site=bodynav (capture: 2024-10-03, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/additional-legacy-protocols/ms-windows-networking/10608-ms-wlbs.html?referring_site=bodynav (Cisco support tech notes & troubleshooting docs, fetched 2024-10-03)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# MS Windows Load Balancing Server: Issues with Switching and Routing

### Available Languages

### Download Options

- PDF (7.3 KB)
View with Adobe Reader on a variety of devices

Updated:October 4, 2005 Document ID:10608

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Before You Begin Conventions Prerequisites Components Used Problem Description Solution Related Information

## Introduction

This document addresses a problem where Windows Load Balancing Server (WLBS) causes slow traffic through switches.

WLBS on Windows NT and Windows 2000 allows servers to load balance traffic between groups (clusters) of servers. WLBS operates by sharing a virtual IP address so that all servers see all traffic destined for the cluster's IP address. In certain configurations, WLBS can cause large quantities of unicast floods on a switch. This is not a switch problem but expected behavior.

## Before You Begin

### Conventions

Refer to Cisco Technical Tips Conventions for more information on document conventions.

### Prerequisites

There are no specific prerequisites for this document.

### Components Used

This document is not restricted to specific software and hardware versions.

## Problem Description

This problem appeared as a customer was monitoring traffic because there was a slow response across a specific switch. The customer saw unicast packets appearing on a Switched Port Analyzer (SPAN) port, where they should not appear. A SPAN is a feature of the Catalyst 5000 switch that extends the monitoring abilities of existing network analyzers into a switched Ethernet environment. SPAN mirrors the traffic at one switched segment onto a predefined SPAN port. A network analyzer attached to the SPAN port can monitor traffic from any of the other Catalyst switched ports. The unicast frames contained source addresses of the WLBSs.

A unicast frame is destined to one unique host, and the SPAN port should not see it, except in the situation of a flood. In the case of a flood, the switch will know the MAC address of the destination host after the first frame requesting this information comes back from the destination. The host on the particular port the customer in this situation was examining was not the destination for these frames. The problem may manifest itself in the following ways:

1.

Slow response on a given switch.

2.

Slow response on a given switch on a given Virtual LAN (VLAN).

3.

If the flooding gets bad enough, it could conceivably cause Spanning Tree problems if the switch loses Bridge Protocol Data Units (BPDUs) from other switches.

There are several ways an NT administrator can choose to configure WLBS. The implications of these choices need to be understood because configuring WLBS can impact an internetwork in negative ways. Once the WLBS configuration options are configured properly, per the Microsoft recommendation, problems that match the problems in this document should no longer be present on a switch.

## Solution

Refer to article 193602 on Microsoft's Web Site for WLBS Layer 2 configuration options:

[Configuration Options for WLBS Hosts Connected to a Layer 2 Switches](http://support.microsoft.com/default.aspx?scid=kb;en-us;193602)

Another workaround for multicast traffic is to disable IGMP snooping or turn off PIM if you do not require multicast routing or do not have much multicast traffic on the VLAN. If snooping is left on, the switch prgrams only the multicast MAC addresses into the MAC address table if it receives IGMP joins on those ports. Disabling snooping is not be recommended if you have a lot of generic multicast traffic; in this case, the best solution is to create static MAC address mappings for the ports to which the servers are connected.

There are also Layer 3 implications with regards to the Address Resolution Protocol (ARP).

Refer to article 244091 and 197862 on the Microsoft web site:

-

[WLBS Does Not Respond to ARP Requests](http://support.microsoft.com/default.aspx?scid=kb;en-us;244091)

-

[WLBS Cluster Is Unreachable from Outside Networks](http://support.microsoft.com/default.aspx?scid=kb;en-us;197862)

## Related Information

- ** LAN Product Support **
- ** LAN Switching Technology Support **
- ** Technical Support & Documentation - Cisco Systems **

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 04-Oct-2005 | Initial Release

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Catalyst 4500 Series Switches
- Catalyst 4900 Series Switches
- Catalyst 6500 Series Switches
