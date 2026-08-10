---
title: "Accessing the Commvault Application for ServiceNow"
type: reference
domain: commvault
slug: web-documentation-commvault-com-101210-accessing-commvault-application-for-servicenow-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/101210_accessing_commvault_application_for_servicenow.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Accessing the Commvault Application for ServiceNow ** ** PDF this page PDF more pages **Updated Tuesday, July 21, 2020 On this page ** You can launch the Commvault application from ServiceNow Navigator. The Commv"
---

# Accessing the Commvault Application for ServiceNow

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/101210_accessing_commvault_application_for_servicenow.html (capture: 2022-08-12, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/101210_accessing_commvault_application_for_servicenow.html (Commvault product documentation, fetched 2022-08-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Accessing the Commvault Application for ServiceNow

** **

PDF this page PDF more pages

**Updated Tuesday, July 21, 2020

## On this page **

You can launch the Commvault application from ServiceNow Navigator. The Commvault Web Console URL you enter to log on provides access to the associated Commvault deployment.

You can specify multiple Web Console URLs to provide access to different Commvault deployments.

## Before You Begin

-

Configure a Management, Instrumentation, and Discovery Server (MID Server) by following the instructions in ServiceNow documentation pages for the ServiceNow release you are using. For example, you can use the [MID Server installation (London)](https://docs.servicenow.com/bundle/london-servicenow-platform/page/product/mid-server/concept/c_MIDServerInstallation.html) page to configure a MID Server for the London release.

-

The MID Server machine must have access to the Commvault Web Console.

-

Be prepared to enter the following information:

-

MID Server name. If you do not have the MID Server name, you can search for "MID Server" in the ServiceNow Navigator and get the name from the Servers list.

-

Commvault Web Console URL

## Procedure

1.

From ServiceNow Navigator, select the Commvault application.

2.

In the ServiceNow navigation pane, click System Applications > Studio.

The Load Application window appears.

3.

Click Commvault.

The Studio window appears.

4.

Click cv_script_include in the left pane.

The cv_script_include record appears.

5.

In the cv_script_include record, enter the following information:

-

For each Commvault CommCell deployment, add a this.endpoint array that includes the user credentials, the display name to be shown in ServiceNow, and the Commvault Web Console URL (as the epLink value).

-

Enter the MID Server name as the value for this.MIDServerName.

6.

Click Update.

7.

In the ServiceNow navigation pane, click any option.

The Commvault Login dialog box appears.

8.

Enter your user name and password, and select the CommCell from the Endpoint list.

9.

Click Login.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
