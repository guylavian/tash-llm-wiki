---
title: "VoIP DSCP Rewrite Rules | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-alg-security-voip-dscp-rewrite-rules-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/alg/topics/topic-map/alg-security-voip-dscp-rewrite-rules.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Understanding VoIP DSCP Rewrite Rules - Example: Configuring VoIP DSCP Rewrite Rules VoIP DSCP Rewrite Rules The Vo IP rewrite rules modifies the appropriate clas"
---

# VoIP DSCP Rewrite Rules | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/alg/topics/topic-map/alg-security-voip-dscp-rewrite-rules.html (capture: 2026-05-21, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/alg/topics/topic-map/alg-security-voip-dscp-rewrite-rules.html (Juniper Junos OS documentation, fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Understanding VoIP DSCP Rewrite Rules

-

Example: Configuring VoIP DSCP Rewrite Rules

# VoIP DSCP Rewrite Rules

The Vo IP rewrite rules modifies the appropriate class of service (CoS) bits in an outgoing packets through Differentiated Services Code Point (DSCP) mechanism that improves the VoIP quality in a congested network.

## Understanding VoIP DSCP Rewrite Rules

This topic describes the voice over IP Application Layer Gateway (VoIP ALG) mechanism for modifying the Differentiated Services Code Point (DSCP) field of Real-Time Transport Protocol (RTP) packets. The VoIP ALG mechanism is applicable for the RTP session, which is recognized by the ALG.

DSCP is a modification of the type of service byte for class of service (CoS). Six bits of this byte are reallocated for use as the DSCP field, where each DSCP specifies a particular per-hop behavior that is applied to a packet.

A rewrite rule modifies the appropriate CoS bits in an outgoing packet to meet the requirements of the targeted peer. Each rewrite rule reads the current CoS value that is configured at the VoIP ALG level. Every packet that hits the VoIP ALG is marked by this CoS value.

This feature supports ALG DSCP marking for H323, Session Initiation Protocol (SIP), Media Gateway Control Protocol (MGCP), and Skinny Client Control Protocol (SCCP). It provides a 6-bit DSCP value configuration for each of these. When the first RTP packet hits the ALG, this feature receives the 6-bit DSCP value form the configuration and sets it to the RTP session that the packet has created. This first RTP packet and the following RTP packets passing through the RTP session are marked according to the 6-bit DSCP value in the session.

To avoid VoIP quality degradation caused by network congestion, the RTP packets are required to mark the DSCP bit to ensure they get higher routing priority. A downstream router can put those packets in a higher priority queue for faster forwarding. To provide this functionality, there needs to be a per-VoIP mechanism for modifying the DSCP field of RTP packets according to the specific configuration. This will ensure that all RTP packets based on User Datagram Protocol/Transport Control Protocol (UDP/TCP) that encounter the ALG will be assigned a specific DSCP bit.

## Example: Configuring VoIP DSCP Rewrite Rules

This example shows how to configure VoIP DSCP.

- Requirements
- Overview
- Configuration
- Verification

### Requirements

This example assumes that the VoIP ALG has been enabled. (Platform support depends on the Junos OS release in your installation.)

### Overview

This example shows how to configure four ALG DSCP markings; SIP, H323, MGCP, and SCCP. You set the 6-bit DSCP value configuration for each ALG DSCP.

### Configuration

#### Procedure

##### Step-by-Step Procedure

To configure VoIP DSCP rewrite rules:

1.

Set the DSCP for each VoIP ALG.

2.

If you are done configuring the device, commit the configuration.

### Verification

To verify that the configuration is working properly, enter the `show security alg` command.

### Related Documentation

- MGCP ALG
- SCCP ALG
- SIP ALG
