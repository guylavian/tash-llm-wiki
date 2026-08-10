---
title: "Managing Tenants and MSPs"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-managing-tenants-msps-htm-tocpath-managing-20tenants-20and-20msps-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Avanan_MSP_Admin_Guide/Content/Topics-Avanan-MSP-Admin-Guide/Managing_Tenants_MSPs.htm?TocPath=Managing%20Tenants%20and%20MSPs%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Managing Tenants and MSPs The MSP Portal allows Managed Service Providers (MSP) to manage customer portals (tenants). In the page, you can create new tenants and se"
---

# Managing Tenants and MSPs

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Avanan_MSP_Admin_Guide/Content/Topics-Avanan-MSP-Admin-Guide/Managing_Tenants_MSPs.htm?TocPath=Managing%20Tenants%20and%20MSPs%7C_____0 (capture: 2026-05-21, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Avanan_MSP_Admin_Guide/Content/Topics-Avanan-MSP-Admin-Guide/Managing_Tenants_MSPs.htm?TocPath=Managing%20Tenants%20and%20MSPs%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Managing Tenants and MSPs

The MSP Portal allows Managed Service Providers (MSP) to manage customer portals (tenants).

In the page, you can create new tenants and set their license package, and perform license add-ons. For Top-level MSP,you can add child-MSP tenants (sub-tenant) that allows smaller service providers to manage their customers.

## Paying Customers

The widget shows the number of tenants and users that have a valid license.

## POCs

The widget shows the number of ongoing (along with the number of users) and expired POCs.

Avanan supports POCs with a full license that allows testing all the features except IRaaS and Archiving add-ons. This license lasts for 14 days, beginning at the time of the tenant's creation. If you need to extend the trial period, contact your Sales representative.

|

|

Note - Deleting a tenant permanently removes it, prevents recovery, and prohibits reusing its name.

## Tenant Issues

The widget shows the number of warnings and errors related to the tenant.

## Creating a New Tenant

1.

Go to .

2.

Click at the top of the page.

The Pop-up appears.

3.

In the field, enter the name of the tenant.

4.

In the field, select the required MSP under which you create the tenant.

5.

(Optional) In thee field, select the required configuration template.

|

|

Note - If you already set the configuration template as default, the system automatically selects it. See Setting a Template as a Default Template.

6.

In the list, select the country.

7.

In the list, select the data region.

8.

To add an admin user, select the checkbox.

9.

(Optional) To customize the predefined admin user, click next to the .

1.

In the field, enter the name of the tenant admin.

2.

In the field, enter the email address of the tenant admin.

3.

In the field, enter the phone number of the tenant admin.

4.

To use this admin as default for all the new tenants you create, select the checkbox.

10.

Click .

A new tenant gets created. By default, the tenant will be set to trial mode (POC) with an expiry date.

## Tenants in the Australian and Indian Region

The tenants (customer portals) added to the Australian and Indian regions look different from those added to other regions.

|

|

Note - These regions are relevant only for tenants created using the Avanan MSP Administrator Portal.

By default, the tenants (customer portals) added to the Australian and Indian region have these changes:

1.

Check Point logo is presented in the top left corner.

2.

Notifications and web pages have the Check Point logo.

3.

Notification's default text and name of some configuration items show the company name as Check Point instead of Avanan.

## Managing Tenant License

1.

Go to .

2.

In the table, click in the column for the tenant you want to set a limit.

The pop-up appears.

3.

From the drop-down list, select the required license.

4.

In the field, enter the maximum number of users to be protected.

5.

(Optional) From the field, select the required add-ons for the tenant.

|

|

Note - Add-ons are optional features that require additional licenses. The selected add-ons are billed automatically by Avanan.

6.

Click .

## Creating a New MSP

Top-Level MSPs can manage Child MSPs. Each Child MSP is a fully functional MSP that can create and manage its tenants. Top-Level MSPs can manage both direct tenants and Child MSP tenants.

To create a new MSP:

1.

Go to .

2.

Click .

3.

In the field, enter the MSP name.

4.

In the field, enter the website associated with the MSP.

5.

From the drop-down list, select the country the MSP is located in.

6.

From the drop-down list, select the state the MSP is located in.

|

|

Note - This option is available only if the MSP is created in the United States.

7.

In the field, enter the zip code of the area where the MSP is located.

8.

Click .

## Deleting a Tenant

1.

Go to .

2.

Hover over the tenant and click .

3.

Select .

The window appears.

4.

In the field, enter your justification.

5.

Click .

27 March 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
