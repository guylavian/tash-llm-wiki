---
title: "Stateless Flow Latency Monitoring | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-stateless-flow-latency-monitoring-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/stateless-flow-latency-monitoring.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Stateless Flow Latency Monitoring Overview - Configure Stateless Flow Latency Monitoring Stateless Flow Latency Monitoring This document describes what stateless"
---

# Stateless Flow Latency Monitoring | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/stateless-flow-latency-monitoring.html (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/topic-map/stateless-flow-latency-monitoring.html (Juniper Junos OS documentation, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Stateless Flow Latency Monitoring Overview

-

Configure Stateless Flow Latency Monitoring

# Stateless Flow Latency Monitoring

This document describes what stateless flow latency monitoring is and how you can configure it for your system.

## Stateless Flow Latency Monitoring Overview

Stateless flow latency monitoring enables you to troubleshoot network flows that have unusually high travel time between their input and output interfaces on your switch.

- Benefits of Stateless Flow Latency Monitoring
- How Does Stateless Flow Latency Monitoring Work?
- Caveats and Limitations of the Stateless Flow Latency Monitoring Feature
- How to View Your Monitoring Configuration and Outputs
- WHAT's NEXT
- Platform-Specific Stateless Flow Latency Monitoring Behavior

Stateless flow latency monitoring **monitors** packet *residence time*—the time a packet takes to travel from the input interface to the output interface on the switch. You configure a residence-time range comprising values that significantly exceed expected latency values. The software mirrors (copies) packets whose latency falls within your configured residence-time range to an external collector for analysis.

*Stateless * monitoring mirrors all packets that fall within the configured latency range to the collector.

Latency monitoring is supported for BUM traffic.

Use [Feature Explorer](https://apps.juniper.net/feature-explorer/) to confirm platform and release support for specific features.

Review Platform-Specific Stateless Flow Latency Monitoring Behavior for notes related to your platform.

### Benefits of Stateless Flow Latency Monitoring

-

Help monitor packets that cross a desired latency threshold.

-

AI-ML data center administrators might find this feature particularly useful for monitoring RDMA over Converged Ethernet version 2 (ROCEv2) flows.

### How Does Stateless Flow Latency Monitoring Work?

The packet forwarding pipeline on the switch has three main stages:

-

Ingress pipeline

-

MMU

-

Egress pipeline

Packet latency occurs at all three stages, but the latency from the ingress and egress pipelines is typically (1) minimal and (2) consistent. Any significant switch latency usually occurs at the MMU stage, primarily due to packet buffering and scheduling delays.

*Residence time* is measured as Tx timestamp - Rx timestamp. The Rx timestamp is inserted at the beginning of packet ingress. The Tx timestamp is inserted at the end of the MMU pipeline.

The stateless flow latency monitoring feature operates as follows:

1.

It detects a packet flow that has a residence-time value in the range you configured.

-

The packet flow is emitted from the output interface.

-

The packets in this flow can be L2 or L3 packets.

-

You can control the exported data rate by configuring an optional sample rate. See Configure Stateless Flow Latency Monitoring.

2.

It mirrors (copies) packets from that flow, encapsulates the packets in IPFIX format, and sends the mirrored packets to the collector address that you've assigned.

-

Mirroring occurs through a port-mirroring and firewall-filter–based part of the configuration. Match-condition actions for this setup are `residence-time` and `port-mirror-instance`. You can also assign an optional `count` action; see details in Configure Stateless Flow Latency Monitoring.

-

Residence time (in nanoseconds) and the egress queue number are included with the mirrored packet as part of IPFIX; these values can also help with the flow analysis.

-

Original packet headers are included in the IPFIX export. An original packet is truncated to the size of a single cell—which is 208 bytes—and exported. The export includes L2, L3, L4, and IB BTH (the last in the case of RoCEv2). If the packet size is less than 208 bytes, the full packet is exported.

After the packet flows have been copied to the collector, you'll be able to use the data to troubleshoot the latency issue.

### Caveats and Limitations of the Stateless Flow Latency Monitoring Feature

**Caveats**

-

If the closing value of the latency range you configure is less than the normal pipeline latency, **all** packets are mirrored to the collector. See Platform-Specific Stateless Flow Latency Monitoring Behavior for our recommendation of how to configure range values to capture just the packets you need to capture.

-

If you enable this feature on multiple egress ports, when those ports are congested, an egress mirror port might get congested and tail drops could happen.

-

If packets are dropped due to congestion at the MMU, those flows or packets are not eligible for latency monitoring.

-

Hardware resources used for this feature such as TCAM, mirror MTP, and loopback profile are shared resources and are used in an FCFS manner. If the required hardware resources are unavailable, this feature doesn't work.

-

A filter with a `residence-time` match can interface-bind only in the output direction. Also, the bindpoint cannot be under a VLAN.

**Limitations**

-

The collector device must have an **IPv4 **address.

-

As egress filters (output direction) are not supported over VxLAN ports, flow latency monitoring is not supported on those ports.

-

For packets that fall in the configured latency range, only `port-mirror-instance` and `count` actions are supported in the firewall filter configuration. The software doesn't do a commit check on those filter actions.

- On the collector port, queue transmit statistics for flow latency monitoring IPFIX packets do not behave as expected. Although these packets are sent through a multicast queue, they are counted under unicast queue 0 (best-effort). This discrepancy is due to a hardware limitation. However, drop counters are correctly incremented on the corresponding multicast queues.
- The maximum bandwidth for flow latency monitoring IPFIX traffic is capped at 100 Gbps per switch. This figure includes the additional internal loopback header overhead introduced between the first and second pass. The limitation arises because the EPRC bandwidth is set to 100 Gbps in the default profile.

### How to View Your Monitoring Configuration and Outputs

Use the following `show` commands to view your monitoring configuration and to see information related to latency monitoring.

-

No link title

-

show forwarding-options port-mirroring

-

show firewall (QFX)

-

show configuration | display set | match filter

### WHAT's NEXT

Configure Stateless Flow Latency Monitoring

### Platform-Specific Stateless Flow Latency Monitoring Behavior

Use the following table to review platform-specific behaviors for your platforms.

Table 1: Platform-Specific Stateless Flow Latency Monitoring Behavior
|

Platform

|

Difference

|

QFX Series

|

-

QFX5240 has a maximum expected pipeline latency of 1000 ns in store and forward mode without congestion. We recommend that you set the latency range to start at 1200 ns, which is 20 percent greater than the maximum expected pipeline latency. With a range start of 1200 ns, your configuration does not mirror traffic that would unnecessarily be sent to the collector.

-

The maximum number of latency ranges allowed on QFX5240 is four, so as many as four filter terms with different latency ranges are allowed in total. If you configure more than four ranges, then the fifth range configuration fails and a syslog error is logged.

## Configure Stateless Flow Latency Monitoring

Use the information in this task to set up your monitoring configuration.

To configure this feature, you configure the following elements, each shown with its CLI hierarchy:

Table 2: Stateless Flow Monitoring CLI Configuration Hierarchies
|

Element

|

CLI Hierarchy

|

mirror profile

|

`[edit forwarding-options mirror-profile]`

|

interface

|

`[edit interfaces]`

|

port-mirror instance

|

`[edit forwarding-options port-mirroring instance]`

|

firewall filter

|

`[edit firewall filter]`

1.

Configure the mirror profile:

1.

Configure the IPv4 address of the collector (the device that you have packets mirrored to for analysis). Configure the mode of latency monitoring as `stateless`.

Important:

-

The collector IP address must be an IPv4 address.

Note:

-

Ensure that the collector devices that you include in the configuration are capable of decoding the flow latency monitoring IPFIX export records based on the given IPFIX record format.

- The collector IP address can be any reachable IP address. Ensure that ARP has been resolved already for the collector IP address.

2. (Optional) You can configure one, two, or three of these values:

-

The collector's Layer 4 UDP port number on the collector device

-

Observation domain ID, a number that helps the collector identify an individual switch in a multiswitch topology

-

Sampling rate, a ratio of matched packets to mirrored packets; allows you to reduce the flow/packet export rate to the collector

Note:

When stateless flow latency monitoring is enabled on multiple switches in a topology, we recommend that you configure a unique observation domain ID. That ID can help the collector identify the switch that generated the latency monitoring record.

2.

Configure the port-mirror instance:

1.

Use **one** of these families: `inet`, `inet6`, or `ethernet-switching`:

2. (Optional) Change the default mirror queue:Note: If you intend to use CoS-based traffic control, you might need to change the default mirror queue.

3.

Configure the firewall filter:

1.

Configure the firewall family, filter name, term name, the family, the filter name, the term name, and the residence-time range (in the format minimum-maximum, with both numbers representing nanoseconds):

Important:

See Platform-Specific Behavior Information for our recommendation for the starting point of the `residence-time range `value for your switch.

Note: `residence-time range` is a firewall filter match condition. The possible range values are 1–1000000000 nanoseconds. You specify range values to match as input. Alternatively, you can specify a single `residence-time` value. In that case, monitoring is enabled from the configured `residence-time` value to the maximum supported `residence-time` value (1 sec).
2.

Configure the action as `port-mirror-instance` and provide an instance name:

3.

(Optional) If you want to get a count of how many packets match the residence time, configure the `count` action in addition to the `port-mirror-instance` action.

Note:

-

You can apply a `count` action without applying the `port-mirror-instance` action if you want to get a count of latency-exceeded flows without mirroring those flows.

-

You can issue the `show firewall` command to see the counter value.

4.

Apply the port-mirroring instance over the interface:

Sample Configuration

### See Also

- No link title
