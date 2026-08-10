---
title: "Automatic Ingestion of End User Reports"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-user-reported-phishing-emails-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/User-Reported-Phishing-Emails.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Automatic Ingestion of End User Reports Email Security automatically ingests end user phishing reports without requiring organizations to change existing phishing r"
---

# Automatic Ingestion of End User Reports

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/User-Reported-Phishing-Emails.htm (capture: 2026-04-19, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/User-Reported-Phishing-Emails.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-04-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Automatic Ingestion of End User Reports

Email Security automatically ingests end user phishing reports without requiring organizations to change existing phishing reporting methods.

-

If your organization uses Microsoft's Report Message Add-In, Email Security ingests all phishing reports automatically without any additional configuration. See Microsoft Report Message Add-in.

-

If your organization uses a dedicated mailbox where end users forward phishing emails to it, configure Email Security to scan such mailboxes. See Dedicated Phishing Reporting Mailboxes.

-

If your organization uses a third party solution with a phishing report button to report phishing emails, configure the solution to send reported emails to a dedicated folder and follow the steps in the Dedicated Phishing Reporting Mailboxes.

|

|

Note - If you have any queries about these configurations, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

## Reviewing User Reported Phishing Emails

Email users are key in fighting against phishing. Users can help detect missed attacks, let the security administrators remediate the detected attacks, and adjust the policies to prevent similar attacks in the future.

Email Security automatically ingests these reports, alerts administrators about them, and presents them in a dedicated dashboard. This allows administrators to investigate and take necessary actions.

## Benefits

-

Present potentially missed attacks in the Email Security Administrator Portal.

-

Integrated solution for the security admins to investigate and take actions.

-

Simple, powerful way to increase end-users involvement and interact with them.

## Phishing Reports Dashboard

The dashboard shows the suspected phishing emails from the end users. Whenever a user marks an email as suspected phishing, a new entry is created in the dashboard. This allows the administrator to review and take the relevant actions.

To see the user reported phishing emails, navigate to > .

### Acting on Phishing Reports

Administrators can perform one of these actions on phishing reports:

-

Decline - The report will be declined as the reported email does not seem to be malicious. The email remains in the user's mailbox.

-

Quarantine - The report will be approved and the email will be sent to quarantine.

-

Block-list/Allow-list rule - The administrator will choose to create an exception. See Anti-Phishing Exceptions.

|

|

Notes:

-

If the user action occurs beyond the data retention period, the system will exclude the emails and will not trigger any workflows.

For example, if a user reports an email as phishing after the data retention period, Email Security will not process the email or trigger the workflow.

-

If a user reports an email sent to multiple recipients as phishing, the section will show the reported phishing status only for the specific copy of the email reported by the user.

### Notifying End Users about Approving/Declining their Reports

Administrators can choose to notify end users whenever their phishing reports are approved or declined. To enable these notifications:

1.

Go to > > .

2.

In the section, select the checkbox.

3.

To change the notification message, click the icon next to the checkbox and make the required changes.

4.

Click .

|

|

Note - This will also enable end user notifications for rejected quarantine restore requests. See Managing Restore Requests.

To configure the notification subject and body:

1.

Go to > .

2.

To configure the templates for Office 365 Mail, click for Office 365 Mail.

3.

To configure the templates for Gmail, click for Gmail.

4.

Scroll-down to and edit these templates:

-

Phishing report decline:

-

Report Phishing decline subject

-

Report Phishing decline body

-

Phishing report approve:

-

Report Phishing approve subject

-

Report Phishing approve body

## Events for User Reported Phishing

When a user reports a phishing email, the administrators can determine the event type to be generated by the Email Security.

The available options are:

-

Create an "Alert" event

-

Create a "Phishing" event

-

Do nothing

To configure event type for the emails:

1.

Go to > > .

2.

In the section, in , select the event type to be generated.

3.

Click .

## Automatic Ingestion of End User Reports

### Dedicated Phishing Reporting Mailboxes

Some organizations provide one or more dedicated mailboxes to end-users to forward phishing emails to (for example, *phishing_reports@mycompany.com*). You can configure Email Security to scan such mailboxes, add every email forwarded to them to the dashboard and create a user-reported phishing event.

To add dedicated mailboxes to the dashboard:

1.

Go to > > .

2.

Select the checkbox.

3.

Enter the required mailbox email address.

|

|

Note - To add multiple mailboxes, enter the mailbox addresses separated by a comma.

4.

Click .

|

|

Notes

-

All emails sent by protected users to these mailboxes generate events for administrators to review in the dashboard. Make sure these are dedicated mailboxes to report phishing.

-

Single Phishing Reporting Mailbox - By default, a dedicated phishing reporting mailbox can ingest phishing reports for only one Email Security tenant. If you want a single dedicated phishing reporting mailbox to ingest reports from all the tenants connected to your Microsoft 365 account, contact [Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

### Microsoft Report Message Add-in

Microsoft offers a built-in option in Outlook. When a user clicks this option, Microsoft gets notified of the missed suspected phishing email and sends a reports to *report-phishing-checkpoint@<your domain>*.

Email Security integrates with the native add-in for Microsoft 365. When a user reports an email as phishing, Email Security immediately shows the email in the dashboard and creates a user-reported phishing event.

#### Enabling Report Message Add-in in Outlook

By default, in Outlook, the ability to report an email as phishing is enabled.

Office 365 administrators can add the *Report Message* add-in to their users’ desktop clients if it is not already enabled. To enable the *Report Message* add-in, refer to [Microsoft documentation](https://docs.microsoft.com/en-us/microsoft-365/security/office-365-security/enable-the-report-message-add-in?view=o365-worldwide).

#### Reporting Phishing Email from Outlook - End-User Experience

#### Web Client

In the web client, open the email and select .

#### Desktop Client

In the desktop client, go to tab, click and select .

## Check Point Report Phishing Button

Using the button is optional. Customers can continue reporting phishing emails using their existing methods, and those reports will be automatically ingested by the system.

### Reporting Phishing Emails through Outlook Add-In

If an administrator enables the checkbox in the , the system adds a button to Outlook. It allows users to report suspicious emails directly from their inbox using the button.

To view the supported devices for the Outlook Add-In, see Outlook Add-In - Supported Outlook Types and Platform.

#### Reporting Flow

When the button is clicked, the add-in performs the following actions:

1.

Re-analyzes the reported email in real time using Check Point’s AI-based security engine.

2.

The add-in displays a verdict within seconds:

-

Clean

-

Inconclusive

-

Phishing

3.

It also displays the reasons behind the verdict, providing transparency into the analysis.

|

|

Note - All phishing reports are handled according to the Reviewing Phishing Events settings configured in the Email Security Administrator Portal.

This functionality streamlines user reporting and enables faster and more accurate threat detection without requiring security expertise from end users.

#### Reporting Phishing Email through Outlook Add-In - End-User Experience

00:03: This guide explains how to report phishing emails from Outlook.

00:07: Once you're in your inbox, if you encounter a suspicious email that you believe might

00:11: be phishing, find the report message icon or click the ellipses

00:15: icon and locate the report option in the menu.

00:18: If you're using the Outlook mobile app on iOS or Android tap the

00:22: ellipses icon at the very top of the message view, do not click on any

00:26: links or download any attachments from the email.

00:28: If you believe the message is fraudulent reported as phishing if

00:33: the message is just unwanted marketing or bulk mail reported as junk

00:37: Outlook may prompt you to confirm your submission.

00:39: Select report and block or okay, this submission

00:43: will report the email to your organization's Microsoft and checkpoint email

00:47: security administrators.

00:49: That's it. You've successfully reported a phishing email.

00:52: Depending on your organization settings,

00:54: you may receive an automated follow-up mail regarding your submission.

00:59: Thank you for watching the video.

If an administrator has enabled the report phishing option in the Outlook Add-In, the Outlook application displays the add-in name (as configured by the administrator), allowing users to report phishing emails directly.

To report a phishing email from Outlook:

1.

Access the application.

2.

Select the suspected phishing email.

3.

Open the add-in and report the email as phishing.

After submitting the report, user will receive a confirmation email indicating that a support request has been created.

## Automatic Handling of User Reported Phishing Emails

With Email Security, you can automate the handling of user reported phishing email reports, significantly reducing administrator's workload.

Every time a user submits a phishing report, Email Security re-evaluates the email and gives a re-evaluated verdict (clean, phishing, or inconclusive).

|

|

Note - When a user reports a phishing email, the reported email is moved to the Deleted folder in the user's mailbox. If the phishing report is later declined, the email remains in the Deleted folder.

For each re-evaluated verdict, administrators can configure a workflow. To do that:

1.

Go to > > .

2.

Expand and from the list, select one of these:

1.

- Every report is manually reviewed by Administrator.

-

Clean: Send for admin review

-

Inconclusive: Send for admin review

-

Phishing: Send for admin review

2.

- Automated actions for some updated verdicts and manual review for others.

-

Clean: Decline report. Email remains in mailbox

-

Inconclusive: Send for admin review

-

Phishing: Approve report. Quarantine the email

3.

- Automatic recommendation is performed.

-

Clean: Decline report. Email remains in mailbox

-

Inconclusive: Approve report. Quarantine the email

-

Phishing: Approve report. Quarantine the email

3.

Expand .

4.

Select one of these from the list:

|

Re-evaluated Verdict

|

Available Workflows

| |

-

-

| |

-

-

-

| |

-

-

5.

Select whom to notify:

-

- The administrator gets a notification when a report is sent for their review.

-

-

- The end user gets a notification when the report is sent for review.

-

- The end user gets a notification when the report Is approved.

-

- The end user gets a notification when the report is declined.

|

|

Note - The availability of these options depends on the workflow selected.

6.

To customize an email notification (subject and body), click next to the specific notification, make the necessary changes, and then click .

7.

Click .

### Re-evaluated Verdict of User Reported Phishing Emails- Administrator Experience

Once the Email Security re-evaluates the user reported phishing email, you can find the re-evaluated verdict under .

## Reporting a Phishing Email in Google Gmail

Google provides a built-in option in Gmail. When a user clicks this option, the suspicious email is forwarded to Google for analysis. This helps enhance Google’s detection mechanisms and protects other users from similar threats.

Email Security integrates with Gmail’s native functionality. When a user reports an email as phishing using this option, Email Security immediately displays the email in the dashboard and generates a user-reported phishing event.

### Configuring Report Phishing in Google Gmail

By default, the option is available in Gmail's web interface. However, to ensure visibility and consistent usage across the organization, Email Security administrators must verify that the option is properly configured so the Email Security Administrator portal receives these reports.

1.

Access the Google Admin Console with a Super Admin account.

2.

Go to Gmail settings.

3.

From the Admin Console home page on the left navigation panel, click .

4.

In the page that appears, go to rule and click on it.

5.

In the rules details page that appears, go to section and click the edit icon.

6.

In the section, select these checkboxes:

-

-

7.

Click and enter the email address where you want phishing reports to be sent.

|

|

Note - Email Security recommends using a dedicated mailbox specifically for phishing reports to ensure proper tracking and efficient response management.

14 April 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
