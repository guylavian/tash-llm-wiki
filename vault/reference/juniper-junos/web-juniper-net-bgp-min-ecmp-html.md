---
title: "Improve Network Resiliency Using Multiple ECMP BGP Peers | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-bgp-min-ecmp-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/bgp/topics/topic-map/bgp-min-ecmp.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Overview - Configuration Improve Network Resiliency Using Multiple ECMP BGP Peers Overview Equal-cost multipath (ECMP) is a network routing strategy that allows f"
---

# Improve Network Resiliency Using Multiple ECMP BGP Peers | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/bgp/topics/topic-map/bgp-min-ecmp.html (capture: 2026-04-20, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/bgp/topics/topic-map/bgp-min-ecmp.html (Juniper Junos OS documentation, fetched 2026-04-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Overview

-

Configuration

# Improve Network Resiliency Using Multiple ECMP BGP Peers

## Overview

Equal-cost multipath (ECMP) is a network routing strategy that allows for traffic of the same session, or flow, to be transmitted across multiple paths of equal cost. A flow is traffic with the same source and destination. The ECMP process identifies routers that are legitimate equal-cost next hops toward the flow's destination. The device then uses load balancing to evenly distribute traffic across these multiple equal-cost next hops. ECMP is a mechanism that enables you (the network administrator) to load-balance traffic and increase bandwidth by fully utilizing otherwise unused bandwidth on links to the same destination.

You often use ECMP with BGP. Each BGP route can have multiple ECMP next hops. The BGP export policy determines whether to advertise the BGP route to these next hops. As the network administrator, you can control the advertisement and withdrawal of BGP prefixes to and from these ECMP peers. The BGP export policy determines whether to advertise a BGP prefix based on the number of ECMP BGP peers the policy receives the prefix from.

You can configure the BGP export policy to withdraw a BGP route unless it receives the BGP route prefix from a minimum number of ECMP BGP peers. Requiring the BGP route to have multiple ECMP BGP peers creates better resiliency in case of link failures.

### Benefits

-

Improves resiliency of your network

-

Prevents accidental overloading of links

-

Assists with load balancing

## Configuration

The BGP export policy compares the number of ECMP next hops for the BGP route against the value you configure with the `from nexthop-ecmp` statement at either of these hierarchies: `[edit policy-options policy-statement policy-name]` or ` [edit policy-options policy-statement policy-name term term-name]`.

The options for this statement are:

-

`value`: The exact number of ECMP gateways (1 through 512) required to meet the condition.

-

`equal`: The number of gateways must be equal to the configured value.

-

`greater-than`: The number of gateways must be greater than the configured value.

-

`greater-than-equal`: The number of gateways must be greater than or equal to the configured value.

-

`less-than`: The number of gateways must be less than the configured value.

-

`less-than-equal`: The number of gateways must be less than or equal to the configured value.

1. Configure the BGP export policy to compare the number of ECMP next hops for the BGP route against the value you configure with the `from nexthop-ecmp` statement. In this example, the policy term `min-ecmp` finds a match when a route has less than two ECMP BGP peers.
2. Configure the BGP export policy to stop advertising BGP route prefixes if the number of ECMP next hops doesn't match the conditions you configured.
3. Apply the policy to routes being exported from the routing table into BGP.
4. Confirm that you have validated the value to be in line with the configured BGP ECMP peers in the policy.
5. Check whether the BGP route has been advertised to or withdrawn from the desired upstream BGP peer.

### Related Documentation

- [Configuring Consistent Load Balancing for ECMP Groups](https://www.juniper.net/documentation/us/en/software/junos/bgp/topics/topic-map/load-balancing-bgp-session.html#id-configuring-consistent-load-balancing-for-ecmp-groups)
