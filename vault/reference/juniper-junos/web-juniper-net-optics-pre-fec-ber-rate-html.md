---
title: "Optics Pre-FEC BER Rate | Junos OS Evolved | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-optics-pre-fec-ber-rate-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/optics-pre-fec-ber-rate.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? Optics Pre-FEC BER Rate Pre-forward error correction (pre-FEC) bit error rate (BER) provides an insight into the link quality. Typically, the device uses FEC-corrected code word"
---

# Optics Pre-FEC BER Rate | Junos OS Evolved | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/optics-pre-fec-ber-rate.html (capture: 2026-06-15, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/ai-ml-evo/topics/concept/optics-pre-fec-ber-rate.html (Juniper Junos OS documentation, fetched 2026-06-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

# Optics Pre-FEC BER Rate

Pre-forward error correction (pre-FEC) bit error rate (BER) provides an insight into the link quality. Typically, the device uses FEC-corrected code words to calculate the pre-FEC BER. Certain devices with an ASIC serializer/deserializer (SerDes) support the FEC histogram, which provides a detailed view of link quality in terms of the number of symbol error corrections taking place per FEC code word.

With four-level pulse-amplitude modulation (PAM4) and a high-speed SerDes such as the 56G or 112G, the eye spacing is reduced to one third of the nonreturn to zero (NRZ). Due to less spacing between the voltage levels, the signal-to-noise ratio (SNR) is typically low, making the link very susceptible to noise.

To compensate for that, devices can use stricter FEC algorithms. When these algorithms are used, the FEC-corrected code words counter usually increments. In these conditions, you can use the pre-FEC BER and FEC histogram to forecast the link quality.

On devices that support this feature, it is enabled by default. To display the pre-FEC BER and the FEC histogram, use the `show interfaces interface-name` command. This command displays FEC corrected and un-corrected code words counters, the pre-FEC BER, and the FEC histogram.

Use [Feature Explorer](https://apps.juniper.net/feature-explorer/) to confirm platform and release support for specific features.

### Related Documentation

- [Understanding Pre-FEC BER Monitoring and BER Thresholds](https://www.juniper.net/documentation/us/en/software/connectivity-services-director5.3/csd-user-guide/connectivity-services-director-user-guide/topics/concept/monitor-understand.html)
