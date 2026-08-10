---
title: "SCTP on the AGF | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-agf-sctp-amf-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/agf-user-guide/topics/concept/agf-sctp-amf.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? SCTP on the AGF Next Generation Application Protocol (NGAP) on the Access Gateway Function (AGF) uses the Stream Control Transmission Protocol (SCTP) to transport NGAP messages."
---

# SCTP on the AGF | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/agf-user-guide/topics/concept/agf-sctp-amf.html (capture: 2026-06-11, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/agf-user-guide/topics/concept/agf-sctp-amf.html (Juniper Junos OS documentation, fetched 2026-06-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

# SCTP on the AGF

Next Generation Application Protocol (NGAP) on the Access Gateway Function (AGF) uses the Stream Control Transmission Protocol (SCTP) to transport NGAP messages. NGAP messages provide control plane signaling between the AGF and the Access and Mobility Management Functions (AMFs). NGAP support TNLA usage type and weight factor. SCTP is a transport layer protocol that provides the mechanism for reliable, in-sequence transport of data between endpoints. The endpoints form a unique Transport Layer Network Association (TNLA), that enables seamless communication between nodes. For more information on SCTP, see SCTP Overview.

The AGF uses the configured values in the `services agf amf` hierarchy to initiate a static TNLA with the AMF.

The AMF can dynamically request TNLAs to be added or deleted between the AGF and AMF by sending an NGAP AMF configuration update message. The TNLA specifies whether the TNLA will be used for NGAP UE associated signaling, non-UE associated signaling, or both. The AMF specifies the TNLA’s usage type and the weight factor when the TNLA is established. The AMF can dynamically modify the TNLAs usage type or weight factor as needed.

AGF supports the following :

- Multihoming support where one or both endpoints of a SCTP association can have more than one bound IP address.
-

Separate routing instances for each AMF. SCTP communications occurs in the configured AMF routing instance. If a routing instance is not configured, AGF uses the default routing-instance.

-

Up to 10 TNLAs with each AMF. The initial TNLA is a static TNLA. Subsequent TNLAs added by the AMF are dynamic TNLAs.

-

Load balancing of user equipment (UE) across all TNLAs that support UE-associated signaling.

Figure 1: SCTP Multihoming

Figure 1 shows a multihomed AGF SCTP endpoint and a single-homed AMF SCTP endpoint. SCTP maintains multiple packet paths between SCTP endpoints. One of the packet paths is designated as the primary path by the SCTP implementation. If the primary path fails, SCTP switches to the secondary path.

Configure the initial TNLA with the AMFs in the `[edit services agf amf]` hierarchy.

The following sample configuration shows AGF requesting a TNLA that supports both UE and non-UE associated signalling with a default weight factor of 128.
