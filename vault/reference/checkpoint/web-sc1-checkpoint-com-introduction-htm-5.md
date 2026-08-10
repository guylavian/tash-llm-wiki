---
title: "Introduction to Identity Awareness"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-introduction-htm-5
tier: reference
source: http://sc1.checkpoint.com/documents/Identity_Awareness_Clients_Admin_Guide/Content/Topics/Introduction.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Introduction to Identity Awareness Traditionally, firewalls use IP addresses to monitor traffic and are unaware of the user and computer identities behind those IP"
---

# Introduction to Identity Awareness

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Identity_Awareness_Clients_Admin_Guide/Content/Topics/Introduction.htm (capture: 2024-06-13, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Identity_Awareness_Clients_Admin_Guide/Content/Topics/Introduction.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2024-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Introduction to Identity Awareness

Traditionally, firewalls use IP addresses to monitor traffic and are unaware of the user and computer identities behind those IP addresses. Identity Awareness Check Point Software Blade on a Security Gateway that enforces network access and audits data based on network location, the identity of the user, and the identity of the computer. Acronym: IDA. lets you enforce rules based on user identities and computer identities.

Check Point Identity Awareness is an easy to deploy and scalable solution. It is applicable for both Active Directory and non Active Directory based networks, as well as for employees and guest users.

Check Point Identity Awareness uses the Source and Destination IP addresses of network traffic to identity users and computers.

You can use these elements as matching criteria in the Source and Destination fields of your Access Control policy rules:

-

The identity of users or user groups

-

The identity of computers or computer groups

Identity Awareness gets identities from the applicable identity sources. You must enable and configure at least on Identity Source in the Identity Awareness Security Gateway Dedicated Check Point server that runs Check Point software to inspect traffic and enforce Security Policies for connected network resources. object. See Identity Sources.

To start working with Identity Clients, see Getting Started with Identity Clients.

### Known Limitations

-

Identity Awareness does not support NAT.

19 December 2023 [© 2022 - 2023 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
