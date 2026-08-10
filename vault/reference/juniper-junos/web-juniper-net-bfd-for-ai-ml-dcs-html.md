---
title: "BFD for AI-ML Data Centers | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-bfd-for-ai-ml-dcs-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/bfd-for-ai-ml-dcs.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Hardware Assisted Inline BFD Overview - How to Adjust BFD Timers BFD for AI-ML Data Centers Hardware Assisted Inline BFD Overview The Bidirectional Forwarding Det"
---

# BFD for AI-ML Data Centers | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/bfd-for-ai-ml-dcs.html (capture: 2026-04-10, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/bfd-for-ai-ml-dcs.html (Juniper Junos OS documentation, fetched 2026-04-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Hardware Assisted Inline BFD Overview

-

How to Adjust BFD Timers

# BFD for AI-ML Data Centers

## Hardware Assisted Inline BFD Overview

The Bidirectional Forwarding Detection (BFD) protocol is a simple hello mechanism that detects failures in a network. BFD enables sub-second detection and convergence, preserving the continuity of AI-ML workloads. Hardware-assisted inline BFD sessions run on the ASIC firmware. The Routing Engine creates BFD sessions and passes them to the ASIC firmware for processing. The device uses existing paths to forward any BFD events that need to be processed by protocol processes.

With hardware-assisted inline BFD, the firmware handles most of the BFD protocol processing. The ASIC firmware processes the packets more quickly than the software, so hardware-assisted inline BFD is faster than regular inline BFD. We support this feature for single-hop and multihop IPv4 and IPv6 BFD sessions.

We support hardware-assisted inline BFD sessions for both underlay and overlay. For example, you can run BFD sessions between EVPN overlay BGP peers.

To enable hardware-assisted inline BFD, use the `set routing-options ppm inline-processing-enable` CLI command.

Use [Feature Explorer](https://apps.juniper.net/feature-explorer/) to confirm platform and release support for specific features.

### Benefits of Hardware-Assisted Inline BFD

-

BFD enables faster detection and recovery from link failures.

-

Hardware-assisted inline BFD reduces latency and decreases the load on the Routing Engine.

-

BFD timers are adaptive. You can adjust them to be more or less aggressive.

## How to Adjust BFD Timers

The BFD failure detection timers are adaptive and can be adjusted to be faster or slower. The lower the BFD failure detection timer value, the faster the failure detection and vice versa.

-

To specify the BFD timers, include the `detection-time` statement:

Specify the threshold value. This is the maximum time interval for detecting a BFD neighbor. If the transmit interval is greater than this value, the device triggers a trap. The range is 1 through 255,000 milliseconds.

-

A `holddown-interval` value sets the minimum time that the BFD session must remain up before sending a state change notification.

To specify the hold-down interval, include the `holddown-interval` statement:

You can configure a number in the range from 0 through 255,000 milliseconds, and the default is 0. If the BFD session goes down and then comes back up during the hold-down interval, the timer is restarted.

-

The `minimum-interval` value indicates the time interval for transmitting and receiving data.

This value represents the minimum interval at which the local routing device transmits BFD packets, as well as the minimum interval in which the routing device expects to receive a reply from a neighbor with which it has established a BFD session.

To specify the minimum transmit and receive intervals for failure detection, include the `minimum-interval` statement:

You can configure a number in the range from 1 through 255,000 milliseconds.

Note:

BFD is an intensive protocol that consumes system resources. Specifying a BFD minimum interval below 1 second on devices that do not support hardware assisted inline BFD can cause BFD flapping.

-

The `minimum-receive-interval` statement specifies the minimum interval in which the local routing device expects to receive a reply from a neighbor with which it has established a BFD session:

You can configure a number in the range from 1 through 255,000 milliseconds.

### See Also

- [Understanding How BFD Detects Network Failures](https://www.juniper.net/documentation/us/en/software/junos/high-availability/topics/topic-map/bfd.html)
