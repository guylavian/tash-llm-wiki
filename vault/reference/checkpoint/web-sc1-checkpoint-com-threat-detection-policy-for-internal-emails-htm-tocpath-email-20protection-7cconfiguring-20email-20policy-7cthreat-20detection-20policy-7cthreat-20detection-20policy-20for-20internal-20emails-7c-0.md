---
title: "Threat Detection Policy for Internal Emails"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-threat-detection-policy-for-internal-emails-htm-tocpath-email-20protection-7cconfiguring-20email-20policy-7cthreat-20detection-20policy-7cthreat-20detection-20policy-20for-20internal-20emails-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/threat-detection-policy-for-internal-emails.htm?TocPath=Email%20Protection%7CConfiguring%20Email%20Policy%7CThreat%20Detection%20Policy%7CThreat%20Detection%20Policy%20for%20Internal%20Emails%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Threat Detection Policy for Internal Emails Internal emails refer to emails exchanged between employees of an organization. For internal emails, Avanan applies the"
---

# Threat Detection Policy for Internal Emails

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/threat-detection-policy-for-internal-emails.htm?TocPath=Email%20Protection%7CConfiguring%20Email%20Policy%7CThreat%20Detection%20Policy%7CThreat%20Detection%20Policy%20for%20Internal%20Emails%7C_____0 (capture: 2026-05-15, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/threat-detection-policy-for-internal-emails.htm?TocPath=Email%20Protection%7CConfiguring%20Email%20Policy%7CThreat%20Detection%20Policy%7CThreat%20Detection%20Policy%20for%20Internal%20Emails%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Threat Detection Policy for Internal Emails

Internal emails refer to emails exchanged between employees of an organization. For internal emails, Avanan applies the threat detection policy workflows of incoming emails.

By default, even if the Threat Detection policy is set to mode, it only applies to incoming emails. Internal emails are inspected in protection mode, see Fallback Workflows for Internal Traffic.

## Inline Protection for Internal Emails (Office 365 Mail)

To enable inline protection for internal emails:

1.

Access the Avanan Administrator Portal and click .

2.

Select and click on a Threat Detection policy in protection mode.

3.

Go to the section and select the checkbox.

4.

Click .

|

|

Notes:

-

If you enable protection mode for internal emails in a policy, it applies to all policies in mode, including the one you are editing.

-

In rare cases, as well as when customers onboard Microsoft 365 Mail in Manual Mode, some manual changes are required in your Microsoft 365 environment before enabling inline protection for internal emails. For more information, see Inline Protection for Internal Emails (Office 365 Mail) - Manual Configuration Required.

### Inline Protection for Internal Emails (Office 365 Mail) - Manual Configuration Required

After selecting the checkbox and saving the threat detection policy, a pop up appears stating that some manual configurations are required.

If that happens, follow these two steps:

1.

Add a Mail Flow rule named . For more information, see Avanan - Protect External

2.

Edit the and check the checkbox. For more information, see Avanan DLP Outbound Connector.

Only after completing these changes, Avanan protects the internal emails in protection mode.

### Fallback Workflows for Internal Traffic

In case Protect (Inline) protection for internal emails is not enabled, internal emails are inspected in mode.

As they share the policy with incoming emails, workflows defined for inline protection cannot be applied on the internal emails.

Therefore, for every inline workflow defined for incoming emails, these workflows are applied for internal traffic:

|

Threat Detection Policy Workflow for Incoming Emails

|

Threat Detection Policy Workflow for Internal Emails

|

Comments

|

Quarantine ( or protection mode)

|

Quarantine ( or protection mode)

|

N/A

|

Email is allowed. Deliver to Junk

|

Email is allowed. Deliver to Junk

|

N/A

|

Do nothing

|

Do nothing

|

N/A

|

Email is allowed, Header is added to the email

|

Do nothing

|

If you want the fallback workflow as Quarantine, contact *[Avanan Support](https://www.avanan.com/#supportModal/)*.

|

User receives the email with a warning

|

User receives the email with a warning

|

N/A

|

Require end users to enter the password

|

Require end users to enter the password

|

Workflow relevant for Password Protected Attachments Protection.

|

Add [SPAM] to subject

|

Add [SPAM] to subject

|

N/A

|

Deliver with Smart Banners

|

Do nothing

|

N/A

14 May 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
