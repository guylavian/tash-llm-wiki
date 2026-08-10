---
title: "Weighted Packet Spray | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-weighted-packet-spray-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/weighted-packet-spray.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Overview - Configuration Weighted Packet Spray Overview Weighted Packet Spray (WPS) is a load balancing technique that distributes traffic unevenly across multipl"
---

# Weighted Packet Spray | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/weighted-packet-spray.html (capture: 2026-02-13, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/weighted-packet-spray.html (Juniper Junos OS documentation, fetched 2026-02-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Overview

-

Configuration

# Weighted Packet Spray

## Overview

Weighted Packet Spray (WPS) is a load balancing technique that distributes traffic unevenly across multiple links based on their configured link bandwidth values. It operates at the route level: weighted packet spray applies only when all paths for a given route have valid link bandwidth (LBW) attributes. If any path in that route lacks LBW information, that route alone falls back to regular ECMP, while other routes remain unaffected. WPS can be selectively applied through firewall filters using the `weighted-packet-spray` option, allowing specific flows to be sprayed while other flows continue to use flow‑based Weighted ECMP. Consistent implementation across network tiers ensures compatibility and stable load balancing.

Use [Feature Explorer](https://apps.juniper.net/feature-explorer/) to confirm platform and release support for specific features.

### Benefits

-

Enhances traffic distribution by allocating flows proportionally to link bandwidth.

-

Improves efficiency and resilience during link failures.

-

Reduces packet loss and congestion across the network.

-

Allows selective application through firewall filters for tailored traffic management.

-

Complements Weighted ECMP by distributing packets proportionally to link bandwidth, instead of evenly across all links.

Ensures consistent performance and bandwidth utilization when applied uniformly across tiers.

## Configuration

Use the `weighted-packet-spray` firewall filter action to selectively enable Packet Spray only for certain flows while the rest will use flow based weighted ECMP. In the `weighted-packet-spray` load balancing method the packets will be randomly placed on the member links according to the weights. Hence, the behavior will be similar to the Packet Spray load balancing technique but with the additional feature of also honoring the weights of the links. This is especially useful when for example in a network topology involving multiple spines and leaves, if a link is down, then this link will receive less or no traffic compared to the links that are up.

The following is an example of a configuration where the `weighted-packet-spray` action is applied to packets matching an `rdma-opcode` range
