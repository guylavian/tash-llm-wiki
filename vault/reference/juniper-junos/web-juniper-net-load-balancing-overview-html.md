---
title: "Load Balancing Overview for AI-ML Data Centers | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-load-balancing-overview-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/load-balancing-overview.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? Load Balancing Overview for AI-ML Data Centers Significant load balancing challenges arise when AI-ML data centers process elephant flows. If elephant flows are not load-balance"
---

# Load Balancing Overview for AI-ML Data Centers | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/load-balancing-overview.html (capture: 2026-04-14, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/load-balancing-overview.html (Juniper Junos OS documentation, fetched 2026-04-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

# Load Balancing Overview for AI-ML Data Centers

Significant load balancing challenges arise when AI-ML data centers process elephant flows. If elephant flows are not load-balanced properly across the network, they are likely to cause traffic congestion. When traffic congestion does occur, ineffective load balancing can compound the problem by inadvertently directing traffic to already congested links. Junos OS Evolved offers several types of load-balancing configurations that are optimized for the challenges of elephant flows.

As the network administrator, you can configure three main types of load balancing on your network:

-

**Static load balancing (SLB)**—In SLB, you configure certain types of traffic to always use certain links. SLB is the most basic type of load balancing.

-

**Dynamic load balancing (DLB)**—DLB dynamically chooses the link for a traffic flow based on the size of the traffic queue and the local link bandwidth utilization. DLB also checks the health of a link before rerouting traffic. DLB is more effective at avoiding traffic congestion than SLB.

DLB has several modes and types that allow for customization, including:

-

**Selective DLB**—Selectively enable DLB for certain per-packet scenarios and use SLB for others.

-

**Flowlet mode**—In *flowlet mode*, DLB tracks the status of flows using an inactivity timer. When the inactivity timer expires for a particular flow, DLB rechecks whether that link is still optimal for that flow. If the link is no longer optimal, DLB selects a new egress link.

-

**Reactive path rebalancing**—Use this enhancement to DLB to move the traffic to a better quality link even when *flowlet mode* is enabled.

-

**Global load balancing (GLB)**—GLB is an improvement on DLB. While DLB takes into account only the local link bandwidth utilization, GLB has visibility into the bandwidth utilization of links at the next-to-next-hop (NNH) level. GLB can reroute traffic flows to avoid traffic congestion farther out in the network than what DLB can detect.

You can use these different load balancing techniques in parallel within your AI-ML data center fabric.

### Related Documentation

- [Load Balancing for Aggregated Ethernet Interfaces](https://www.juniper.net/documentation/us/en/software/junos/interfaces-ethernet-switches/topics/topic-map/switches-interface-load-balancing.html)
- [Managing the Elephant in the Room for AI Data Centers](https://blogs.juniper.net/en-us/industry-solutions-and-trends/managing-the-elephant-in-the-room-for-ai-data-centers)
- [Load Balancing in the AI Data Center](https://www.juniper.net/us/en/the-feed/topics/ai-and-machine-learning/load-balancing-in-the-ai-data-center.html)
