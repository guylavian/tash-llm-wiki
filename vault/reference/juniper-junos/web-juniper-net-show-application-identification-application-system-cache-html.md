---
title: "show services application-identification application-system-cache | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-show-application-identification-application-system-cache-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/command/show-application-identification-application-system-cache.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Description - Options - Required Privilege Level - Output Fields - Sample Output - Release Information show services application-identification applicati"
---

# show services application-identification application-system-cache | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/command/show-application-identification-application-system-cache.html (capture: 2026-04-15, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/command/show-application-identification-application-system-cache.html (Juniper Junos OS documentation, fetched 2026-04-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Syntax

-

Description

-

Options

-

Required Privilege Level

-

Output Fields

-

Sample Output

-

Release Information

# show services application-identification application-system-cache

## Syntax

## Description

Display the database of cached values stored by the application identification (APPID) system.

Note:

The `show services application-identification application-system-cache` command gives the information only when the application identifier (AI) is matched with the signature.

## Options

| `interface interface-name` |

Display the specified services interfaces to query.

## Required Privilege Level

view

## Output Fields

Table 1 lists the output fields for the `show services application-identification application-system-cache` command. Output fields are listed in the approximate order in which they appear.

Table 1: show services application-identification application-system-cache Output Fields
|

Field Name

|

Field Description

|

Level of Output

|

`IP address`

|

IP address.

|

All levels

|

`Port`

|

Port number.

|

All levels

|

`Protocol`

|

Protocol name.

|

All levels

|

`Application`

|

Application number.

|

All levels

|

`CPU`

|

CPU number

|

All levels

## Sample Output

### show services application-identification application-system-cache

## Release Information

Command introduced in Junos OS Release 9.5.

`interface` option added in Junos OS Release 10.1.
