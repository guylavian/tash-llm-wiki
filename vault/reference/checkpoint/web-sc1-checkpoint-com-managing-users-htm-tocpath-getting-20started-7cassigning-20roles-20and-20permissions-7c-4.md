---
title: "Managing Users, Roles and their Permissions"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-managing-users-htm-tocpath-getting-20started-7cassigning-20roles-20and-20permissions-7c-4
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Managing-Users.htm?TocPath=Getting%20Started%7CAssigning%20Roles%20and%20Permissions%7C_____4
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Managing Users, Roles and their Permissions Email Security is hosted on the Check Point Portal, a web-based interface that hosts Check Point's security SaaS service"
---

# Managing Users, Roles and their Permissions

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Managing-Users.htm?TocPath=Getting%20Started%7CAssigning%20Roles%20and%20Permissions%7C_____4 (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Getting-Started/Managing-Users.htm?TocPath=Getting%20Started%7CAssigning%20Roles%20and%20Permissions%7C_____4 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Managing Users, Roles and their Permissions

Email Security is hosted on the Check Point Portal, a web-based interface that hosts Check Point's security SaaS services. Therefore, administrators that have access to Email Security (or any other Check Point service) are managed globally in the Check Point Portal.

All users and user groups that are protected using Email Security (or any other Check Point solution) are managed globally in the *[Check Point Portal](https://portal.checkpoint.com)*.

For more information about managing users, user groups, authentication and Single Sign-On, see *[Check Point Portal Administration Guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Infinity-Portal-Admin-Guide/Default.htm?cshid=ID015)*.

## Roles and Permissions

Each Check Point Portal user is assigned two types of roles:

-

– Default role for every application within your Check Point Portal.

-

– Roles that are specific for a service. These roles are an addition to the global roles and do not override them. (For example, only to Email Security).

|

|

Note - Only users assigned with an can add users, delete users and modify their permissions.

For more information about roles, see *[Check Point Portal Administration Guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Infinity-Portal-Admin-Guide/Default.htm?cshid=ID032)*.

### Specific Service Roles

Email Security has three out of the box - , and – and administrators can create custom roles to support their company’s minimal permissions policy.

For more information about modified permissions, see Modified Permissions.

Out of the box Specific Service Roles:

|

Role

|

SaaS Applications

|

SaaS Applications and Security Engines

|

Policy Rules

|

Custom Queries

|

Events, Quarantine, and Exceptions

|

Sensitive Data *

|

Admin

|

View and connect or disconnect

|

View and configure

|

View and configure

|

View, edit, and take actions

|

View, edit, and take actions

|

Can't view (explicit permissions required)

|

Read-Only

|

Can not view

|

Can not view

|

Can not view

|

View-Only

|

View-Only

|

Can't view (explicit permissions required)

|

Help Desk

|

Can not view

|

Can not view

|

Can not view

|

View and edit (no actions)

|

View and take actions

|

Can't view (explicit permissions required)

## Custom Service Specific Roles

Email Security allows administrators to create custom roles, so that different departments and individuals can view and perform only the actions permitted according to company policy.

### Creating and Editing a Custom Role

To create a new custom role:

1.

Log in to *[Check Point Portal](https://portal.checkpoint.com)* and access the Email Security Administrator Portal.

2.

Go to > .

3.

Click or select an existing one to clone it.

4.

In the field, enter the desired name.

5.

In the field, enter the description for the role.

6.

In the section, select the required permissions for the role. See Custom Roles – Configurable Permissions.

7.

Click .

To edit a custom role:

1. Go to > .

2. Select the existing role you want to edit and click the three-dot menu.

3. In the page that appears, modify the required fields and permission. See Custom Roles – Configurable Permissions.

4. Click .

### Custom Roles – Configurable Permissions

Email Security allows you to create custom roles by defining access permissions for various interface pages and managing access to additional features such as notifications and sensitive data.

#### Permissions for Interface Pages

Email Security allows you to configure access levels for various interface pages while defining a custom role using the following options:

1.

– Allows the user to view the page.

2.

– Allows the user to only view the page and export data, but cannot take actions on events, emails, or files etc.

3.

– Allows the user to perform any available actions in the page.

|

|

Note - Some actions are available from multiple interface pages. For example:

-

Users can quarantine an email from both > and page.

-

If a user have only permission to the > , they cannot quarantine emails from that page.

-

If a user have permission for page, they can quarantine emails from that page.

You can configure user access to the following sections in the interface:

|

Interface Page

|

Description

|

Available Settings

|

Overview

|

Access to the Overview page

|

Hidden, View, View and Actions

|

Events

|

Access to the Events page

|

Hidden, View, View and Actions

|

Entity Pages

|

Access to Entity Pages, including the details of individual emails, files, attachments, messages, users etc.

|

-

Hidden

-

View only with detections (User can view sensitive data only when the system detects the entity as malicious or a DLP leak)

-

View also without detections

|

Sensitive Data

|

Access to sensitive data, including email bodies, downloading emails as EML files, shared files, sent messages, and viewing strings from emails, files, or messages flagged as DLP violations.

|

Mail Explorer and Custom Queries

|

Access to the Mail Explorer page and Custom Queries

|

Hidden, View, View and Actions

|

**User Interaction**

|

Dashboard

|

Access to the Dashboard page

|

Hidden, View, View and Actions

|

Restore Requests

|

Access to the Restore Requests page

|

Hidden, View, View and Actions

|

Phishing Reports

|

Access to the Phishing Reports page

|

Hidden, View, View and Actions

|

Quarantined Items

|

Access to the Quarantined Items page

|

Hidden, View, View and Actions

|

Modified Attachments

|

Access to the Modified Attachments page

|

Hidden, View, View and Actions

|

Smart Banners

|

Access to the Smart Banners page

|

Hidden, View, View and Actions

|

**Analytics**

|

Dashboard

|

Access to the Dashboard page

|

Hidden, View, View and Actions

|

Partner Risk

|

Access to the Partner Risk page

|

Hidden, View, View and Actions

|

Shadow IT

|

Access to the Shadow IT page

|

Hidden, View, View and Actions

|

Security Checkup

|

Access to the Security Checkup page

|

Hidden, View, View and Actions

|

Report Scheduler

|

Access to the Report Scheduler page

|

Hidden, View, View and Actions

|

Summary Report

|

Access to the Summary Report page

|

Hidden, View, View and Actions

|

Periodic Reports

|

Access to the Periodic Reports page

|

Hidden, View, View and Actions

|

**Security Training**

|

Dashboard

|

Access to the Dashboard page

|

-

Hidden

-

View

-

View and export

-

View, export and import

|

Policy

|

Access to the Policy page

|

-

Hidden

-

View

-

View and export

-

View, export and import

|

DMARC

|

Access to the DMARC page

|

Hidden, View, View and Actions

|

Policy

|

Access to the Policy page

|

Hidden, View, View and Actions

|

**Security Settings**

|

SaaS Applications

|

Access to the SaaS Applications page

|

Hidden, View, View and Actions

|

Security Engines

|

Access to the Security Engines page

|

Hidden, View, View and Actions

|

DLP Data Types

|

Access to the DLP Data Types page

|

Hidden, View, View and Actions

|

Security Exceptions

|

Access to the Security Exceptions page

|

Hidden, View, View and Actions

|

User Interaction Settings

|

Access to the User Interaction Settings page

|

Hidden, View, View and Actions

|

**System Settings**

|

Roles

|

Access to the Roles page

|

Hidden, View, View and Actions

|

Others – all other pages under System Settings

|

Access to all other pages in the System Settings section

|

Hidden, View, View and Actions

#### Permissions for Notification Settings

Email Security allows you to configure the following settings in the section while defining a custom role:

|

Permission

|

Description

|

Available Settings

|

Overview

|

User will receive notifications from the system.

|

-

Receive

-

Don’t receive

|

Events

|

User will receive alerts from the system.

|

|

Note - Even when this role is applied, the user receives email alerts for security events only when is selected in the policy

|

-

Receive

-

Don’t receive

|

Checkup report

|

User will receive scheduled Security Checkup reports.

|

-

Receive

-

Don’t receive

## Assigning Roles to Users and Groups

Email Security allows you to assign and , including custom roles, to individual users, custom groups, or groups in Active Directory, Entra ID, or other IDP groups.

For more information, see *[Check Point Portal Administration Guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Infinity-Portal-Admin-Guide/Default.htm?cshid=ID032)*.

### Conflicts Between Multiple Assigned Roles

Each user or user group can be assigned multiple Global Roles and multiple service-specific roles (out-of-the-box or custom).

In this case, within Email Security, the user is granted the highest level of permissions from all assigned roles.

**Example 1**: A user has global role in the Check Point Portal and is assigned role specifically for Email Security. This allows the user to be an administrator responsible for Email Security service, while this user has only access to other services.

**Example 2**: A user has global role in the Check Point Portal and is assigned role specifically for Email Security. Then the user gets the permissions of the role in Email Security.

: A user has two custom service specific roles assigned: and . If allows performing actions on the page and hides the page, the user will see and be able to perform actions on the page.

## Additional Custom Roles Available for Veteran Customers

Custom Service Specific Roles were introduced in May 2025. Before May 2025, administrators could assign additional out of the box service specific roles whose sole purpose was to modify some permissions that could not be modified in a different manner:

|

Permission

|

Description

|

**Modified Permissions**

|

Disable Receiving Weekly Reports

|

The user will not receive Security Checkup reports.

|

Receive Alerts

|

Sends email alerts to users with this role.

|

|

Note - Even when this role is applied, the user receives email alerts for security events only when is selected in the policy.

|

View Sensitive Data only if Threats are Found

|

Allows the user to access the sensitive data* only for emails/files/messages flagged as containing threats.

|

View Policy

|

Allows the user to view the policy rules and does not allow to edit the rules.

|

View and Edit Policy

|

Allows the user to view, create and edit the policy rules.

|

View All Sensitive Data

|

Allows the user to access sensitive data*.

|

If None are Assigned

|

By default, all users regardless of the role, has these permissions:

-

No access to sensitive data

-

Does not receives alerts

-

Receive Security Checkup reports

|

* Sensitive data includes email body, ability to download email as an EML file, ability to download shared files and sent messages, and viewing strings from emails/files/messages caught as DLP violations.

When the Custom Role feature is released, if any users have one of these modified permissions, the system automatically creates and assigns a custom role to them. As a result, you may see the following predefined custom roles in your system, even if you didn’t create them in the page:

-

View Only with Detections

-

View Also Without Detections

-

Alerts

-

Checkup Reports

-

View and Edit Policy

-

View Policy

For example, if a user was assigned with the service-specific role prior to May 2025, an custom role was automatically created and assigned to that user.

You can remove these roles if they are unnecessary. However, ensure that other roles in your system provide the necessary permissions for all users before removing them.

08 June 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
