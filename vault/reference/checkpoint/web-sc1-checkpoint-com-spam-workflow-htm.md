---
title: "Spam Protection"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-spam-workflow-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/spam-workflow.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Spam Protection Spam Workflows The administrators can select any of these workflows when spam is detected in emails. | | Note - Spam protection workflow is configur"
---

# Spam Protection

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/spam-workflow.htm (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/spam-workflow.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Spam Protection

## Spam Workflows

The administrators can select any of these workflows when spam is detected in emails.

|

|

Note - Spam protection workflow is configurable only for Office 365 email and Gmail.

|

Workflow

|

Description

|

Email is allowed. Deliver to Junk folder

(Available only for Office 365 Mail)

|

The Anti-Phishing engine marks the email as Spam by updating the Spam Confidence Level (SCL) to 9 (by setting the value of header **X-CLOUD-SEC-AV-SCL** to **True**). The email will be moved to the Spam folder by Office 365 (with the proper Mail Flow rules), based on the configured action for SCL=9 (by default set to deliver the message to the recipients' Junk Email folder).

For more information on SCL levels, see [SCL](https://docs.microsoft.com/en-us/microsoft-365/security/office-365-security/spam-confidence-levels?view=o365-worldwide).

|

Email is allowed. Move to Spam

(Available only for Gmail)

|

The Anti-Phishing engine delivers the email to the user's Spam folder.

|

Add [Spam] to subject

|

The email is delivered to the inbox, and the subject is modified to start with '[Spam]' (for example, the email subject 'Are you interested' will be delivered with a new subject: '[Spam] Are you interested').

|

Quarantine. User is alerted and allowed to restore the email

|

The email is quarantined, and the user is allowed to restore the email.

|

Quarantine. User is not alerted (admin can restore)

|

The email is quarantined, and the admin can restore the email.

|

Email is allowed. Header is added to the email

|

The detected email is delivered to the recipient with an additional header that can be configured in the policy.

|

Do nothing

|

The email is delivered to the end user mailbox.

For more information on who receives the restored emails, see Who Receives the Emails Restored from Quarantine.

## Trusted Senders

Administrators can allow end users to trust senders and domains, so that spam emails sent from these senders are delivered directly to the users' mailbox.

|

|

Note - If the emails are classified as phishing or contain malware, they will still be quarantined.

To allow end users to trust senders:

1.

Access the Email Security Administrator Portal and click .

2.

Open an existing Threat Detection policy or create a new one. See Threat Detection Policy for Incoming Emails.

3.

Scroll down to the section and select the checkbox.

4.

Click .

For information about how to manage senders trusted by end users, see Trusted Senders - End-User Allow-List.

### Automatic Trusted Sender Management

Email Security enhances trusted sender management by automatically learning from end-user mailbox activity.

When a user moves an email from the or folder to the , Email Security interprets the action as confirmation that the sender is legitimate for that specific user. The system automatically adds the sender to the user’s Trusted Senders list.

|

|

Notes:

-

This capability works only when the checkbox is enabled. See Trusted Senders.

-

For newly added users, the automatically trust senders action is not applied immediately. It may take up to 48 hours to become effective after the user is added to the User Directory.

-

This feature is not supported if mailbox operations do not generate audit logs in Microsoft 365. For more information, see [Managing Mailbox auditing in Microsoft 365](https://learn.microsoft.com/en-us/purview/audit-mailboxes?utm_source=chatgpt.com).

-

This capability is enabled by default. To disable it, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

### Automatic End User Block-List Management

Email Security enhances sender blocking capabilities by automatically learning from end-user mailbox activity.

When a user moves an email from the to the folder, future emails from that sender to the same user are marked as .

Similarly, when a user moves an email to the dedicated folder created by Check Point, future emails from that sender to the same user are marked as .

|

|

Notes:

-

At this stage, the list of block-listed senders per user is not visible in the Check Point Portal.

-

For newly added users, the automatically block-list senders action is not applied immediately. It may take up to 48 hours to become effective after the user is added to the User Directory.

### Trusting Senders - End User Experience

When the administrator has configured the policy such that the user is allowed to trust senders, the user will get an option in the [End-User Daily Quarantine Report (Digest)](https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?Highlight=end-user%20daily) to trust senders and their domains.

To allow users to trust senders, configure the policy in the Email Security Administrator Portal. See Trusted Senders.

To trust a sender or domain:

1.

Click in the [End-User Daily Quarantine Report (Digest)](https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?Highlight=end-user%20daily).

2.

Enter your email address and click .

The system sends an email notification with a verification code.

Enter the verification code received from the email and click .

After successful verification, the system shows the status.

Once an administrator approves the request, the system adds the sender to the trusted senders list.

## Graymail Workflows

Graymails are legitimate but often unwanted emails, such as newsletters and promotional emails, which many users find unnecessary, making it harder to find important messages.

The Graymail workflow moves these unwanted emails to a dedicated folder in the user's mailbox, ensuring a well-maintained inbox and enhancing productivity.

|

|

Note - This workflow is supported for Office 365 Mail and Google Gmail.

To configure the graymail workflow and customize the dedicated folder name:

1.

Access the Email Security Administrator Portal and click .

2.

Open an existing Threat Detection policy for Office 365 Mail or create a new one. See Threat Detection Policy for Incoming Emails.

The page appears.

3.

Go to the section.

4.

From the list, select the workflow:

-

-

For more information, see Spam Workflows.

-

.

-

In the field, enter the folder name. The default folder name is .

The system creates a dedicated folder in the user's mailbox.

|

|

Notes:

-

This workflow is supported only for Office 365 Mail.

-

To deliver graymail emails to a dedicated folder in Google Gmail, see Deliver to Dedicated Folder in Google Gmail.

5.

Click .

### Graymail Dedicated Folder

When the workflow is selected, the system creates a folder with the specified name in each user's inbox assigned to the policy.

If a user deletes the folder, the system recreates it within 24-48 hours. During this period, graymail emails are delivered to the user's inbox.

For new users added to the group associated with the policy, the system creates the folder within 24-48 hours. During this period, graymail emails are delivered to their mailbox.

|

|

Notes:

-

This option is available only for the policy mode.

-

After the initial configuration, you cannot change the folder name. To modify it, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

### Deliver to Dedicated Folder in Google Gmail

Email Security doesn't provide a built-in workflow for Google Gmail to deliver graymail emails to the dedicated folder, but you can still direct graymail emails to a dedicated folder.

To deliver graymail emails to the dedicated folder for Google Gmail:

1.

Access the Email Security Administrator Portal and click .

2.

Open an existing Threat Detection policy for Google Gmail or create a new policy. See Threat Detection Policy for Incoming Emails.

3.

In the page that appears, scroll-down to the section.

4.

From the drop-down list, select the workflow and click .

5.

Create a rule in the [Google Admin Console](https://admin.google.com/) to move emails with in the subject line to the dedicated folder for all users.

### Deliver to Dedicated Folder - End User Footprint

When the workflow is enabled. The following changes apply to the end user:

1.

The system creates a dedicated folder under the user's mailbox.

2.

The system adds *X-CLOUD-SEC-CP-GRAYMAIL* header to all the graymails.

3.

The system applies a mailbox rule to each protected user, routing emails with the *X-CLOUD-SEC-CP-GRAYMAIL* header to the new folder.

10 June 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
