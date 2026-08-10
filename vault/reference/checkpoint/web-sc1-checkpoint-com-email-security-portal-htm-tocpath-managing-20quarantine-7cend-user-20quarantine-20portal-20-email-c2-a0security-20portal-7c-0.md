---
title: "End-User Portal (Avanan Portal)"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-email-security-portal-htm-tocpath-managing-20quarantine-7cend-user-20quarantine-20portal-20-email-c2-a0security-20portal-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Security-Portal.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Quarantine%20Portal%20(Email%C2%A0Security%20Portal)%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x End-User Portal (Avanan Portal) Avanan offers an **Avanan Portal** for end users to access all quarantined emails. In this portal, end users can preview the quarant"
---

# End-User Portal (Avanan Portal)

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Security-Portal.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Quarantine%20Portal%20(Email%C2%A0Security%20Portal)%7C_____0 (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Avanan_Admin_Guide/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Security-Portal.htm?TocPath=Managing%20Quarantine%7CEnd-User%20Quarantine%20Portal%20(Email%C2%A0Security%20Portal)%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# End-User Portal (Avanan Portal)

Avanan offers an **Avanan Portal** for end users to access all quarantined emails. In this portal, end users can preview the quarantined emails, restore them, or submit a restore request for them - all in accordance with the defined organization's policies.

|

|

Notes:

-

The **Avanan Portal** only shows the quarantined emails that users can act on - either restore directly or request to restore.

-

The email's availability in the depends on its metadata retention period.

-

The availability of action buttons (Restore / Request Restore) and email body depends on the raw email's retention period. For more information, see Appendix G: Data Retention Policy.

-

For Microsoft quarantined emails:

-

Taking action might fail if the email is no longer retained in Microsoft's quarantine.

-

Once restored, the email body will not be visible.

To enable the Avanan portal for end users:

1.

Go to > > .

2.

In the section, select the toggle button.

3.

To allow end users to view images in the quarantined emails in the End User Portal, select the checkbox.

End users can now see the button when they preview quarantined emails in the End User Portal.

4.

Click .

After enabling the , all the end users can access it from this link: [https://email-security-portal.avanan.net](https://email-security-portal.avanan.net/).

To limit access to specific users, see Limiting End User Portal Access to Specific Users.

## Accessing the Avanan Portal

Administrators can enable end users to log in to the Avanan Portal using these authentication methods:

-

-

-

In addition,administrators can allow end users to access the Avanan Portal to manage quarantined emails and submit restore requests directly from their Outlook inbox using the Outlook Add-in, without re-authentication. See Accessing the Avanan Portal from Outlook.

To enable or disable an authentication method, do these:

1.

Access the Avanan Administrator Portal and click .

2.

Go to > > .

3.

In the section, select or deselect the required authentication methods:

-

-

-

4.

Click .

|

|

Note - After enabling the authorizing method (google/microsoft), an administrator must authorize the login for the entire organization by granting the necessary permission. For more information, see Authorizing Login Access for the Organization.

### Authorizing Login Access for the Organization

Avanan allows users to log in to the End User Portal (Avanan Portal) with Microsoft/Google credentials. To enable this option, the administrator must authorize the login for the entire organization by granting the necessary permissions.

To authorize Microsoft/Google login permissions:

1.

Access the Avanan Portal using [https://email-security-portal.avanan.net](https://email-security-portal.avanan.net/).

2.

To allow end users to sign in using Microsoft credentials, select .

3.

To allow end users to sign in using Google credentials, select .

4.

Enter the admin credentials.

The pop-up appears for application and requests for the necessary permissions. See Required Permissions for Microsoft/Google Login Authorization.

5.

To allow end users to sign in using Microsoft/Google credentials, select the checkbox.

6.

Click .

End users can now sign in to the Avanan Portal using the organization's Microsoft/Google credentials.

### Accessing the Avanan Portal from Outlook

If an administrator enables the checkbox in the , the system adds an button to Outlook, which provides:

-

Secure access to the Avanan Portal without re-authentication.

-

Real-time badge indicators for:

-

Newly quarantined emails since the last visit.

-

Updates on restore requests.

|

|

Note - This capability uses the same deployment and does not require a separate installation.

To view the supported devices for the Outlook Add-In, see Outlook Add-In - Supported Outlook Types and Platform.

#### Accessing the Avanan Portal from Outlook - End-User Experience

00:03: This tutorial guides you through how to access the Email Security Portal from Outlook

00:08: Open the Outlook application and locate the checkpoint email security portal in the add-ins.

00:14: If an administrator has enabled, the email security portal option in the Outlook, add in the Outlook application, displays the ad in name, as configured by the administrator, allowing secure access without reauthentication

00:27: Click, email security, portal to proceed.

00:29: The email security portal opens in a left side panel within Outlook.

00:34: From here, you can review and manage portal features.

00:37: To expand your view, click pop out.

00:40: The portal will open in a new window for easier, navigation and full screen access.

If an administrator has enabled the Avanan Portal option in the Outlook Add-In, the Outlook application displays the add-in name (as configured by the administrator), allowing secure access without re-authentication. For more information about the permissions requested during Outlook Add-In sign-in, see Outlook Add-In Permissions.

To access the Avanan Portal from Outlook:

1.

Access the application.

2.

Go to the section.

3.

Click the option to access the portal without re-authentication.

### Required Permissions for Microsoft/Google Login Authorization

|

Permissions required from Microsoft / Google

|

Functions performed by Avanan

| Sign you in and read your profile | Allows users to sign in to the app and allows the app to read the profile of signed-in users. It also allows the app to read basic company information of signed-in users.
| Maintain access to data you have given it access to | Allows the app to view and update the signed-in user data even when you are not currently using the app.

## Limiting End User Portal Access to Specific Users

By default, Avanan provides all users with access to the End User Portal.

To limit access to specific users or groups:

1.

Access the Avanan Administrator Portal.

2.

Go to > > .

3.

In the section, select the users you want to allow access to the End User Portal.

-

To allow access to all users in your organization, select .

-

To allow access to specific users or groups, select .

1.

In the section, select the required users or groups.

2.

Click .

4.

Scroll-down and click.

|

| Note - If Microsoft or Google login is configured in the authentication methods (see Authentication Methods for Accessing the Avanan Portal), administrators can also restrict end users access through Microsoft or Google.

## Including Blocklisted Emails in the End User Portal

Administrators can control the visibility of blocklisted emails in the End User Portal.

To include blocklisted emails in the End User Portal:

1.

Access the Avanan Administrator Portal.

2.

Go to > > > .

3.

In the section, select the checkbox.

4.

Scroll-down and click .

|

|

Note - Emails quarantined due to a blocklist appear in the End User Portal, where users can take action on them like non-blocklisted emails.

## Read and Unread Status of Emails in the End User Portal

The Read and Unread status in the End User Portal helps you efficiently track and manage emails that require your attention. This feature provides clear visibility into which emails you have already reviewed and which are still pending.

By default, the system marks all newly received emails as Unread. When you open an email, the system automatically marks it as read. This distinction allows you to quickly identify new items, avoid rechecking previously reviewed emails, and prioritize your workflow more effectively.

### Limitations

-

The system supports marking emails as Read only.

-

Once an email is marked as Read, the action cannot be reversed.

-

This functionality is not available in the mobile version of the End User Portal.

### Filtering Emails by their State

You can filter emails in the End User Portal based on their state to quickly locate relevant items.

To filter emails by state:

1.

Access the End User Portal.

2.

From the left navigation panel, click .

3.

Click the filter, and choose the required options.

-

– Displays all emails regardless of their status.

-

– Displays only emails that you already opened or marked as read.

-

– Displays only new or unreviewed emails that may require your attention.

### Acting on Emails

#### Automatically Marking an Email as Read

When you open an email, the system automatically marks it as read. This ensures that any email you view is immediately recognized as reviewed, without requiring any additional steps.

#### Manually Marking an Email as Read

In addition to automatic updates, you can manually mark one or more emails as read.

To manually mark emails as read:

1.

Access the End User Portal.

2.

From the left navigation panel, click .

3.

Select one or more emails from the list.

4.

Click .

The system immediately marks the selected emails as read.

08 June 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
