---
title: "Onboarding Next Steps"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-onboarding-next-steps-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Onboarding-next-steps.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Onboarding Next Steps Learning Mode After activating Office 365 Mail or Gmail, Email Security performs several calibration processes for the Anti-Phishing engine. T"
---

# Onboarding Next Steps

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Onboarding-next-steps.htm (capture: 2026-04-17, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Onboarding-next-steps.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-04-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Onboarding Next Steps

## Learning Mode

After activating Office 365 Mail or Gmail, Email Security performs several calibration processes for the Anti-Phishing engine.

The processes include:

-

Scanning 13 months of email metadata (sender, recipient, subject, time) in users’ mailboxes to determine the communication patterns.

-

Automatic identification of MTAs placed before Microsoft or Google. It could affect SPF checks and other aspects of detection.

While these processes are running, Email Security will be in . You can see a banner at the top of the dashboard. Also you can see the progress of the in tab.

|

|

Note - To complete these processes, it takes a couple of minutes to 72 hours, depending on the number of protected mailboxes and the volume of their emails.

In , no email will be flagged as phishing or spam. All Anti-Phishing scans return as **Clean** and the as **Learning Mode**.

All other security engines work as usual in the and flag the malware, DLP, Shadow IT, and anomalies.

Email Security automatically exits after the calibration processes are complete.

|

|

Note - If a policy rule is added, automatically stops.

While in , and at times for a while after it is completed, Anti-Phishing engine automatically adjusts these parameters to fine tune the detection accuracy:

-

Upstream MTAs - In , Email Security automatically detects and adds MTAs to the list. It does not delete MTAs added manually by administrators. See Upstream Message Transfer Agents (MTAs).

-

Phishing Confidence Level (Threshold)

|

|

Note - If administrators configured the phishing confidence level to a value different from the default value, Email Security does not change this value.

## Live Scanning

After activating the SaaS application, Email Security starts scanning all the files and emails for any threats in real-time.

The page shows the security events found, if any. At the bottom of the overview screen, you can see the status of active scans of your SaaS applications. Depending on the amount of data, this stage may take time.

|

|

Note - The number of active users may exceed the number of licensed users in the SaaS and does not necessarily reflect the number of Email Security licenses required.

Click to review the list of users. This opens a query in the under tab.

For example, in Office 365, **Shared Mailboxes** do not require a separate license in Email Security but are counted as active users.

|

|

Note - By default, after activating a SaaS application, policy gets created for threats (phishing and malware). For DLP, there is no default policy.

14 April 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
