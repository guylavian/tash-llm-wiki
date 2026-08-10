---
title: "application-aware-access-list-fields | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-application-aware-access-list-fields-edit-accounting-options-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/application-aware-access-list-fields-edit-accounting-options.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Hierarchy Level - Description - Options - Required Privilege Level - Release Information application-aware-access-list-fields Syntax Hierarchy Level Desc"
---

# application-aware-access-list-fields | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/application-aware-access-list-fields-edit-accounting-options.html (capture: 2026-07-20, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/application-aware-access-list-fields-edit-accounting-options.html (Juniper Junos OS documentation, fetched 2026-07-20)`. Prefer a vendor/RH ground-truth source for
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

# application-aware-access-list-fields

## Syntax

## Hierarchy Level

## Description

Define the statistics to collect in a data log file.

## Options

`field-name`—Name of the field:

-

`address`—IP address

-

`application`—Application name

-

`application-group`—Application group name

-

`input-bytes`—Number of input bytes

-

`input-interface`—Input interface name

-

`input-packets`—Number of input packets

-

`mask`—Netmask

-

`output-bytes`—Number of output bytes

-

`output-packets`—Number of output packets

-

`subscriber-name`—Subscriber name

-

`timestamp`—Timestamp

-

`vrf-name`—VPN routing and forwarding (VRF) name

## Required Privilege Level

interface—To view this statement in the configuration.

interface-control—To add this statement to the configuration.

## Release Information

Statement introduced in Junos OS Release 9.5.

### Related Documentation

- Configuring Statistics Profiles
