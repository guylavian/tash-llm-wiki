---
title: "Email Security Portal"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-email-security-portal-htm-2
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_User_Guide/Content/Topics-HEC-EndUser-Guide/Email_Security_Portal.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Email Security Portal The provides you with a user-friendly interface to handle emails flagged as suspicious or potentially harmful, allowing you to manage them pro"
---

# Email Security Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_User_Guide/Content/Topics-HEC-EndUser-Guide/Email_Security_Portal.htm (capture: 2026-03-09, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_User_Guide/Content/Topics-HEC-EndUser-Guide/Email_Security_Portal.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Email Security Portal

The provides you with a user-friendly interface to handle emails flagged as suspicious or potentially harmful, allowing you to manage them proactively while ensuring a secure environment for your email communications.

In the Email Security Portal, you can preview the quarantined emails, restore them, or submit a restore request for them - all in accordance with your organization's policies.

## Benefits

-

Proactive Management: Handle suspicious emails proactively.

-

Enhanced Security: Reduce the risk of phishing and malware.

-

User Empowerment: Take immediate action without IT support.

-

Efficient Filtering: Quickly find and manage specific emails quarantined emails.

-

Trust Management: Add trusted senders to improve email delivery.

-

Clear Status Tracking: Track the status of your restore requests easily.

## Accessing the Email Security Portal

Depending on your organizational policy, you can access the Email Security Portal using any of these authentication methods:

-

-

-

To log in to the Email Security Portal:

1.

Access the Email Security Portal using [https://email-security-portal.checkpoint.com](https://email-security-portal.checkpoint.com/).

2.

To sign in using Microsoft credentials:

1.

Click .

2.

Follow the on-screen instructions and sign in with your organization's Microsoft credentials.

3.

To sign in using Google credentials:

1.

Click .

2.

Follow the on-screen instructions and sign in with your organization's Google credentials.

4.

To sign in using one-time password through email:

1.

In the field, enter your organizational email address.

2.

Click .

The system sends a verification code to your organizational email address.

3.

In the field, enter the verification code you received to your organizational email address.

4.

Click .

After successful authentication, the page appears.

## Viewing Quarantined Emails

The page shows all the quarantined emails.

|

|

Note - You can view only a preview of the quarantined emails.

-

By default, the portal shows the images as icons only. If your organizational policy allows you to view the images, option appears at the top-right corner of the previewed email. To view the images, click .

-

All the links are disabled in the preview.

To view the page, do one of these:

-

In the page, click .

-

From the left navigation panel, click and select the tab.

|

Legend

|

Item

|

Description

| 1 | Quarantined emails | All quarantined emails that you can take action on.
| 2 | Email Subject | Subject of the email.
| 3 | Date and Time | Day, date and time the email was received.
| 4 | Email body | Body of the email.
| 5 | Threat Category | Category of the quarantined email, such as malware and phishing.
|

6

|

User Actions

|

Shows the available user actions for the email.

|

Action

|

Description

|

Restore

|

Allows you to restore the email yourself without an administrator's approval.

|

Request Restore

|

Allows you to request to restore an email and an administrator must approve to restore the email.

|

Trust Sender

|

Allows you to add a sender to the Trusted Senders list.

When you add a sender to the list, the emails from the sender will be delivered to your mailbox instead of moving to the spam folder.

|

|

Note - These emails might still be flagged as phishing or containing malware and quarantined.

|

|

Note - Availability of these options depends on your organizational policies.

| 7

| Filters |

Available options to filter the emails.

|

Filter Type

|

Description

|

Email date

|

Shows all relevant emails matching the selected date or date range.

|

Last update

|

Shows all emails matching the status update date.

|

Subject

|

Shows all emails matching the text entered in the field.

|

Sender

|

Shows all relevant emails from senders matching the text entered in the field.

|

Recipients

|

Shows all emails matching the text entered in the field.

|

Status

|

Shows all emails matching the selected status:

-

- Emails that are quarantined, pending, declined, or restored.

-

- Emails that are pending for administrator's approval.

-

- Emails that are quarantined.

-

- Emails that are requested for release from quarantine, but are declined by the administrator.

-

- Emails that are restored to the mailbox.

## Restoring Quarantined Emails

Based on the threat category of an email, your organizational administrators would have configured policies that allows you to restore the email yourself or require administrator's approval for restoration.

-

- Allows you to restore the email yourself without an administrator's approval.

-

- Allows you to request to restore the email. The email will be delivered to your mailbox only when it is approved by an administrator.

### How to restore emails that do not need an administrator's approval

For emails that do not need an administrator's approval, the option appears. To restore these emails:

1.

Select the email you want to restore.

2.

Click .

The window appears.

3.

Click .

The email gets restored to your mailbox.

4.

Click .

Once restored, the email status changes from to .

### How to restore emails that need an administrator's approval

For emails that need an administrator's approval, the option appears. To restore these emails:

1.

Select the email that you want to restore.

2.

Click .

The window appears.

3.

In the field, enter your justification for restoring the email.

4.

Click .

The system sends a request to the administrator for review.

5.

Click .

The email status changes from to .

If the administrator approves the request, the email is restored to your mailbox and the email status changes to .

If the administrator declines the request, the email status changes to and the system shows the reason for declining the request.

## Viewing the Status of Restore Requests

This page shows the status of restore requests that have been declined, awaiting approval (pending), or have been successfully restored.

To view the page, do one of these:

-

In the page, click .

-

From the left navigation panel, click and select the tab.

## Trusted Senders

Trusted Senders are legitimate senders whose emails are sent to the spam folder of a user. When you see such an email from a legitimate person being moved to the spam folder, you can add them to the list.

When Harmony Email & Collaboration sees a sender in the list, it automatically moves the email to the inbox instead of the spam folder.

|

|

Note - Adding a sender to the does not guarantee that the email will always be delivered to your mailbox. Harmony Email & Collaboration scans these emails for potential threats and can quarantine them.

To view the page, from the left navigation panel, click .

### Adding Trusted Senders

1.

From the left navigation pane, click .

2.

Select the spam email you want to add to the trusted senders.

3.

Click .

The window appears.

4.

Select the required option:

-

- Emails sent from this sender's address are delivered directly to your mailbox.

-

- Emails sent from this sender's domain are delivered directly to your mailbox.

5.

Click .

The system adds this sender to the trusted senders list. To view the list of trusted domains or senders, see Viewing Trusted Senders.

6.

Click .

### Viewing Trusted Senders

The page shows the list of email address and domains that are added to the Trusted Senders.

To view the page, from the left navigation pane, click .

To delete a trusted sender, select the checkbox relevant to the sender and click .

To edit a trusted sender:

1.

Select the checkbox relevant to the sender.

2.

Click from the last column.

3.

Make the required changes and .

17 February 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
