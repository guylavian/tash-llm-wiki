---
title: "End-User Daily Quarantine Report (Digest)"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-end-user-quarantine-digest-htm-tocpath-managing-20quarantine-7cend-user-20daily-20quarantine-20report-20-digest-7c-1
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____1
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x End-User Daily Quarantine Report (Digest) allows you to send a email report daily to end-users about quarantined and junk/spam emails. The end-users get detailed re"
---

# End-User Daily Quarantine Report (Digest)

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____1 (capture: 2026-02-18, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Quarantine/End-user-quarantine-digest.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Daily%20Quarantine%20Report%20(Digest)%7C_____1 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-02-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# End-User Daily Quarantine Report (Digest)

allows you to send a email report daily to end-users about quarantined and junk/spam emails. The end-users get detailed report that has information about the emails sent to them and quarantined in the last 24 hours.

Global and targeted attacks can generate multiple phishing emails per day, and each one results in a quarantine notification email from Harmony Email & Collaboration based on the policy defined by the administrator. When the administrator activates the , the user receives a single, aggregated email report per day for the quarantined emails.

The report includes:

-

**Quarantined emails** - Emails quarantined by Check Point and Microsoft based on the policy workflows. Each quarantined email has an associated user action:

-

**Request to release** – Sends a notification to the admin to release the email. After the administrator approves, the email gets delivered to the inbox. For more details, see Managing Restore Requests.

-

**Release** – Delivers the email to the inbox immediately.

-

**Junk emails** (Optional) - Emails that were identified as junk/spam by the Anti-Phishing engine, Office 365 (Spam Confidence Level (SCL) >= 5) or Google. By default, these emails are sent to the Junk folder. Users can find any misclassified emails and move them to their inboxes, if required.

-

(Optional) - Adds a link at the bottom of the email. The end users can click this link to generate a new quarantine report for the last 24 hours.

|

|

Notes:

-

The report does not include quarantined emails that do not allow user action.

-

If there are no events that happened in the last 24 hours, the user will not receive the email.

## Configuring Daily Quarantine Report (Digest)

00:00: Harmony Email and Collaboration allows administrators to configure the Daily Quarantine Report, which sends an aggregated email report for the quarantined, junk, and spam emails in the last 24 hours. This video shows how to configure a daily quarantine report and allow end-users to generate a report on demand. 00:20: Log in to the Infinity Portal and access the Harmony Email and Collaboration Administrator Portal 00:27: From the left navigation pane, click Security Settings User Interaction and then Restore Requests. 00:34: Turn on the End User Quarantine Report toggle button. 00:38: Select the Include spam emails that are sent to the Junk folder checkbox. 00:42: Select the Allow end users to generate a quarantine report on demand checkbox. 00:47: To stop sending quarantine notification emails immediately after the emails are quarantined and send only this report, select the Stop sending immediate quarantine notification emails checkbox. 01:00: Select the time to send the report. 01:03: Select the recipients for the report. 01:06: Customize the sender details. 01:09: Customize the email subject and body. 01:12: To include Microsoft quarantined emails in the report, select the Daily quarantine report should include emails quarantined by Microsoft checkbox and then select actions the users can perform for different categories of emails. 01:26: Click Save and Apply. Now that the report is configured, the end users receive the quarantine report daily only when security events happened in the last 24 hours. 01:37: Here is a sample of the daily quarantine report. 01:40: To generate a new quarantine report of the last 24 hours, the end-user must scroll down to the end of the report and click the link. 01:48: Enter the end user email address and click Submit. 01:51: The system sends an email with a verification code. 01:55: Enter the verification code from the email and click Submit. 01:59: After successful verification, the end user receives a new report for the last 24 hours. 02:05: Thank you for watching the video.

1.

Click > > .

2.

In the section, select toggle button.

3.

In the , select the time and time zone to send the report.

-

In the section, select a specific time of the day to send the report.

-

To send the report multiple times a day, click and select the required time.

-

If required, you can configure the report to be sent every hour, up to 24 times per day.

-

In the section, select the required time zone.

4.

In the section, select the users to send the daily quarantine report.

-

To send the report to all Office 365 and Google users in your organization, select .

-

To send the report to all Google users in your organization and specific Office 365 users or groups, select .

1.

In the section, select the required users or groups.

2.

Click .

-

For Office 365 users, to stop sending alerts for individual quarantined emails, select ) checkbox.

-

For Google users, to stop sending alerts for individual quarantined emails, select checkbox.

|

|

Note - Users who receive the daily quarantine report will no longer get notifications about individual phishing attacks, even if the policy is configured to send them.

5.

In the section, configure the required sender email address for the daily quarantine digest.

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

If you use the default sender or any email address under your domain, you must add the Check Point statement to the custom domain's DNS to prevent SPF and DMARC failures.

`include:spfa.cpmails.com`

-

The custom domain must be one of the protected domains in your Infinity Portal tenant.

-

-

To use as the Reply-to address, select .

-

To use a custom email address, select and enter the email address.

6.

In the section, configure the content for daily quarantine report to end users:

-

To include spam emails sent to the Junk folder in the report, select the checkbox.

-

To allow end users to include a preview link next to each quarantined email, select the checkbox.

-

To allow end users to generate a new quarantine report for the last 24 hours, select the checkbox.

This option adds a link at the bottom of the email, enabling end users to generate a new quarantine report for the last 24 hours.

7.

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

8.

To select the actions end users can perform on Microsoft quarantined items in the daily quarantine report:

1.

Go to.

2.

In the section, select checkbox.

3.

In the section, you can specify the actions end users can perform on emails quarantined by Microsoft for the following threats:

-

Malware

-

High Confidence Phishing

-

Phishing

-

High Confidence Spam

-

Spam

-

Bulk

-

Data Loss Prevention

-

Transport Rule

4.

Select the supported actions for each type of threat:

-

Can restore on their own

-

Cannot restore

-

Can request a restore (admin needs to approve)

5.

To include blocklisted emails in the daily quarantine report, select the checkbox in the section.

|

|

Note - Emails quarantined due to a blocklist appear in the daily quarantine report and the End User Portal, where end users can take action on them like non-blocklisted emails.

9.

Click .

To manage end user authentication on web browser, seeAuthentication for Email Notifications.

17 February 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
