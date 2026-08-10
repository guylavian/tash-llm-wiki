---
title: "End-User Daily Quarantine Report (Digest)"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-end-user-quarantine-digest-htm-tocpath-managing-20quarantine-7cend-user-20daily-20quarantine-20report-20-digest-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x End-User Daily Quarantine Report (Digest) The is an email notification sent to end users at least once per day. It provides a summary of emails that were delivered"
---

# End-User Daily Quarantine Report (Digest)

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____0 (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# End-User Daily Quarantine Report (Digest)

The is an email notification sent to end users at least once per day. It provides a summary of emails that were delivered to them that were either quarantined or moved to the Junk/Spam folder within the last 24 hours.

This digest enables users to quickly identify important emails that require action, such as:

-

Restoring messages from quarantine

-

Trusting senders, so future emails are delivered to the inbox

-

Reviewing suspicious emails

The quarantine digest serves as a more user-friendly alternative to receiving individual notifications for every quarantined email.

## Enabling the End-User Quarantine Digest

To enable the End-User Quarantine Report (Digest):

1.

Access the AvananAdministrator Portal.

2.

From the left navigation panel, go to > > .

3.

In the section, enable the toggle.

4.

(Optional) If you want end users to receive only a single periodic summary of all quarantined emails instead of individual notifications for each quarantined email, you can disable individual quarantine notifications. To do that:

1.

Go to > > .

2.

In the section, enable the required option:

-

-

|

|

Note - Even if a policy is configured to notify users, enabling the option prevents immediate notifications when an email is quarantined and ensures users only receive the daily quarantine digest.

5. Click .

## Emails Included in the Quarantine Digest

The includes emails that were quarantined or sent to the Junk folder, depending on your configuration.

|

|

Note - In some cases, if administrators or end users have configured advanced rules that move Junk emails to other folders, emails shown in the digest as Junk may no longer be present in the Junk folder.

An email appears in the digest if the following conditions are met:

-

Emails Quarantined by Avanan

Included if the policy allows the end user to restore the email or request its restoration.

-

Emails Quarantined by Microsoft

Included if:

-

The checkbox is enabled under > > > .

-

The email detection workflow allows the end user to restore the email or request its restoration.

-

Block-Listed Emails

Included if the checkbox is enabled under > > > > .

-

Spam Emails Delivered to the Junk Folder

Included if the checkbox is enabled under > > > > .

-

Graymail Emails Delivered to a Dedicated Folder

Included if the checkbox is enabled under > > > > . See Graymail Workflows.

-

Reporting Time Period

Includes only emails that are received within the configured digest reporting time period. See Scheduling and Coverage Timeframe for the Quarantine Digest.

## Configuring Recipients for the End‑User Quarantine Digest

By default, the is enabled and sent to all protected users assigned with a or policy.

|

|

Notes:

-

If a group filter is configured (see Limiting license consumption and security inspection to a specific group), users outside the group filter do not receive the digest.

-

Users assigned a monitoring-only policy do not receive the digest by default.

### Restricting End Users from Receiving the Digest

To send the digest to specific users or groups:

1.

Go to > > .

2.

In the section, expand .

3.

Select option.

4.

Add required users/groups and click .

5.

Click .

|

|

Notes:

-

Restricting users is supported only for Office 365 users, and not for Google users

-

Users or groups that are manually selected receive the digest even if they are assigned a monitoring-only policy.

## Configuring the Available End User Actions in the Daily Quarantine Digest

The actions available to end users in the Daily Quarantine Report (Digest) depend on how the email was quarantined and the configuration defined in policy.

-

**Emails Quarantined by Avanan** - The permitted actions are defined in the relevant policies.

For example, if the Threat Detection policy is set to allow users to request a restore for phishing emails, the action appears next to quarantined phishing emails in the digest.

-

**Emails Quarantined by Microsoft** - Users can perform actions based on Microsoft’s detection settings.

To configure these permissions:

1.

Go to > > .

2.

In the section, click > .

The default settings are:

-

- Can request a restore (admin needs to approve)

-

- Can request a restore (admin needs to approve)

-

- Can request a restore (admin needs to approve)

-

- Can restore on their own

-

- Can restore on their own

-

- Can restore

-

- Can restore

-

- Can restore

-

**Emails Flagged as Spam** – The Trust sender action appears if the Threat Detection policy is configured to allow users to trust senders. See Trusted Senders.

This behavior applies regardless of whether the email is quarantined or delivered to the Junk folder.

-

– This action allows users to preview quarantined emails in their End-User Portal. See End-User Portal (Avanan Portal).

This action appears if the checkbox is enabled under > > > > .

|

|

Note - For this action to work, ensure the End-User Portal is enabled for your users.

-

**Restrict All Actions to the End‑User Portal** – When you enable the action, you can also enable under > > > > .

This ensures that users interact with quarantined emails only through the End‑User Portal.

-

**Required Authentication** – In some cases, users may need to authenticate to perform actions from the digest. See Authentication for Email Notifications.

## Scheduling and Coverage Timeframe for the Quarantine Digest

By default, the Daily Quarantine Report (Digest) is sent once per day at 12:00 AM (GMT +00:00).

You can configure additional daily delivery times to provide users with more frequent visibility into quarantined emails and allow faster restoration of important messages.

To configure scheduling for the digest:

1.

Go to > > .

2.

In the section, expand .

3.

Select the time and time zone to send the report.

-

In the section, select a specific time of the day to send the report.

-

To send the report multiple times a day, click and select the required time.

-

If required, you can configure the report to be sent every hour, up to 24 times per day.

-

In the section, select the required time zone.

4.

Click .

|

|

Notes:

-

Every digest includes emails received since the last digest was generated.

-

If there are no emails to report, the system does not send a digest.

## Allowing End Users to Manually Request a Quarantine Digest on Demand

You can allow end users to request a new on-demand digest that includes emails from the previous 24 hours up to the time of the request.

To allow users to request a digest:

1.

Go to > > .

2.

In the section, expand .

3.

Enable the checkbox.

A request link appears at the bottom of the digest email.

|

|

Note - Manually requested digests are sent to end users even if they do not contain any quarantined or junk emails.

4. Click .

## Configuring a Custom Sender for the Quarantine Digest

To configure a custom sender for the digest:

1.

Go to > > .

2.

In the section, expand .

3.

Configure the required sender email address for the daily quarantine digest.

-

-

If no friendly-from name is required, select .

|

|

Note - Some email clients duplicate the sending address to the .

-

To use a customized name, select and enter the sender name.

-

-

To use the default email address, select . The default email address is *no-reply@checkpoint.com*.

-

To use a custom email address, select and enter the email address.

|

|

Notes:

-

If you use the default sender or any email address under your domain, you must add the Avanan statement to the custom domain's DNS to prevent SPF and DMARC failures.

`include:spfa.cpmails.com`

-

The custom domain must be one of the protected domains in your Check Point Portal tenant.

-

-

To use as the Reply-to address, select .

-

To use a custom email address, select and enter the email address.

4.

Click .

## Customizing the Text of the Quarantine Digest

You can customize the email subject and body of the End User Quarantine Report (Digest) to include organization‑specific messaging and links.

To customize the digest text:

1.

Go to > > .

2.

In the section, expand .

3.

In the section, configure the subject and the body of the daily quarantine digest email.

-

In the field, enter the email subject for the daily quarantine digest email notification.

-

In the field, enter the required information in the email notification.

To add links to the email footer:

1.

Place the cursor where you want to add the link.

2.

Click the icon.

or

Right-click and select Link.

3.

In the field, enter the URL.

4.

In the field, enter the text that should appear for the link.

5.

If required, enter a for the link.

6.

In the list, select or .

7.

Click .

4.

Click .

## Customizing Action Labels

You can customize the names of the actions that end users see in the digest (for example, Request restore).

To customize action labels:

1.

Go to > > .

2.

In the section, expand .

3.

In the section, enter the required labels for the following.

-
-
-
-

4.

Click .

To manage end user authentication on web browser, see Authentication for Email Notifications.

10 June 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
