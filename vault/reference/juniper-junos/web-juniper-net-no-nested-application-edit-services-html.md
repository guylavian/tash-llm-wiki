---
title: "no-nested-application | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-no-nested-application-edit-services-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/no-nested-application-edit-services.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Hierarchy Level - Description - Required Privilege Level - Release Information no-nested-application Syntax Hierarchy Level Description Sometimes there i"
---

# no-nested-application | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/no-nested-application-edit-services.html (capture: 2026-02-11, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/no-nested-application-edit-services.html (Juniper Junos OS documentation, fetched 2026-02-11)`. Prefer a vendor/RH ground-truth source for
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

Required Privilege Level

-

Release Information

# no-nested-application

## Syntax

## Hierarchy Level

## Description

Sometimes there is a need to identify multiple different applications running on the same Layer 7 protocols. For example, both Facebook and Yahoo Messenger can run over HTTP, but there is a need to identify them as two different applications. To do this, the application layer is split into two layers: Layer 7 applications and Layer 7 protocols. This function is turned on by default. Use the `no-nested-application` statement to turn it off.

## Required Privilege Level

system—To view this statement in the configuration.

system control—To add this statement to the configuration.

## Release Information

Statement introduced in Junos OS Release 10.2.

Statement deprecated in Junos OS Release 12.3X48-D10.

### Related Documentation

- Application Identification for Nested Applications
