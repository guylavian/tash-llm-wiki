---
title: "Adding a New Domain to Microsoft 365"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-adding-new-domain-to-m365-htm-tocpath-email-20protection-7coffice-20365-20mail-7c-3
tier: reference
source: https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Activating-O365-Mail/Adding-New-Domain-to-M365.htm?tocpath=Email%20Protection%7COffice%20365%20Mail%7C_____3
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Adding a New Domain to Microsoft 365 At times, organizations might add new domains to their Microsoft 365 account. To provide continuous protection for the users in"
---

# Adding a New Domain to Microsoft 365

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Activating-O365-Mail/Adding-New-Domain-to-M365.htm?tocpath=Email%20Protection%7COffice%20365%20Mail%7C_____3 (capture: 2026-04-19, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Activating-O365-Mail/Adding-New-Domain-to-M365.htm?tocpath=Email%20Protection%7COffice%20365%20Mail%7C_____3 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-04-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Adding a New Domain to Microsoft 365

At times, organizations might add new domains to their Microsoft 365 account.

To provide continuous protection for the users in these domains using Avanan, these users must not have policies with protection mode for the first 48 hours after the transition.

To do that:

-

For all the existing policies (Threat Detection, DLP and Click-Time Protection) that are in protection mode, change the scope to exclude the users from the new domain.

-

For the users in the new domain, assign new policies with protection mode.

|

|

Note - After 48 hours from the transition, you can change the policy scope so that it protects all domains in the protection mode.

If you have any queries about how to apply these changes in the configuration, contact *[Avanan Support](https://www.avanan.com/#supportModal/)*.

14 April 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
