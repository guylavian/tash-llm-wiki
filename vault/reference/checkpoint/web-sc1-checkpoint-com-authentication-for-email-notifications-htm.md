---
title: "Authentication for Email Notifications"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-authentication-for-email-notifications-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/Authentication_for_Email_Notifications.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Authentication for Email Notifications Email Security allows administrators to select the authentication methods requirements for end users interacting with the lin"
---

# Authentication for Email Notifications

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/Authentication_for_Email_Notifications.htm (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/Authentication_for_Email_Notifications.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Authentication for Email Notifications

Email Security allows administrators to select the authentication methods requirements for end users interacting with the links in the email notifications, such as restoring quarantined emails.

If you enable authentication for email notifications, Email Security requests that all users authenticate before proceeding with the request. After successful authentication, Email Security adds a cookie to the user's browser, with an option to configure its expiration period.

For example, if you configure the period as 2, Email Security does not request the user to authenticate after successful authentication in the same browser for the next two days.

**To enable the authentication for email notifications:**

1.

Go to > > > .

2.

In the section, select checkbox.

3.

Select the time frame for .

4.

Click .

|

|

Note - If you allow end users to restore quarantined emails without authentication, the email security solutions might mistakenly trigger the restore link during the automated scanning process. You must make sure that only authorized users can restore the quarantined emails.

26 May 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
