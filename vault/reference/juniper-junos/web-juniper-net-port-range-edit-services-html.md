---
title: "port-range | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-port-range-edit-services-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/port-range-edit-services.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Hierarchy Level - Description - Options - Required Privilege Level - Release Information port-range Syntax Hierarchy Level Description Define TCP and UDP"
---

# port-range | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/port-range-edit-services.html (capture: 2026-07-20, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/port-range-edit-services.html (Juniper Junos OS documentation, fetched 2026-07-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Syntax

-

Hierarchy Level

-

Description

-

Options

-

Required Privilege Level

-

Release Information

# port-range

## Syntax

## Hierarchy Level

## Description

Define TCP and UDP port numbers or numeric ranges. For port-mapping configurations, this entry is required if the parent node exists.

## Options

`ports-and-port-ranges`—Individual port numbers, numeric port ranges, or both. Separate the values with spaces. The format for numeric port ranges is `minimum-value–maximum-value`.

## Required Privilege Level

interface—To view this statement in the configuration.

interface-control—To add this statement to the configuration.

## Release Information

Statement introduced in Junos OS Release 9.5.

### Related Documentation

- Defining an Application Identification
- Configuring APPID Rules
