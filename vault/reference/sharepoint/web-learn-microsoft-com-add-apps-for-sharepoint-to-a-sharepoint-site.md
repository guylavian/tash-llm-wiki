---
title: "Add apps for SharePoint to a SharePoint site - SharePoint Server | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-add-apps-for-sharepoint-to-a-sharepoint-site
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/administration/add-apps-for-sharepoint-to-a-sharepoint-site
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Add apps for SharePoint to a SharePoint site - SharePoint Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/administration/add-apps-for-sharepoint-to-a-sharepoint-site (capture: 2024-06-20, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/administration/add-apps-for-sharepoint-to-a-sharepoint-site (Microsoft Learn — SharePoint Server documentation, fetched 2024-06-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English

---

#### Share via

---

# Add apps for SharePoint to a SharePoint site

- Article
- 01/20/2023
-

**APPLIES TO:** 2013 2016 2019 Subscription Edition SharePoint in Microsoft 365

Site owners can add apps for SharePoint from the SharePoint Store or an App Catalog to their sites. Adding an app installs an instance of that app to the site. This article covers how to add apps to your sites.

Be sure you've configured your environment for SharePoint apps before you get started.

## Add apps for SharePoint to SharePoint sites

Site owners can add apps for SharePoint from the following sources to their sites:

-

from the list of apps already available for a site (default apps, such as standard lists and libraries, and apps that have been purchased already).

-

from the App Catalog.

-

from the SharePoint Store.

Note that a user logged in as the system account cannot install an app.

When you add an app for SharePoint, the app requests permissions that it needs to function (for example, access to Search, or to create a list). If you don't have those permissions, the app won't install. Contact your administrator to get the needed permissions or have someone with those permissions add the app.

The following procedures provide steps for adding apps from these sources.

**To add an app from the list of available apps in a site**

1.

Verify that the user account that is performing this procedure is a member of the site Owners group.

2.

On the home page, under **Get started with your site**, click **Add lists, libraries, and other apps.**

If the Get started with your site control does not appear on the home page, click the **Settings** icon, and click **View Site Contents**, and then on the **Site Contents** page, click **Add an App**.

3.

In the Your Apps list, click the app you want to add.

4.

Follow the instructions to Trust the app (if it is a custom component) or Name the app (if it is a SharePoint component).

The app for SharePoint is added and appears in the **Apps** section of your Site Contents list.

**To add an app from an App Catalog**

1.

Verify that the user account that is performing this procedure is a member of the site Owners group.

2.

On the home page, under **Get started with your site**, click **Add lists, libraries, and other apps.**

If the Get started with your site control does not appear on the home page, click the Settings icon, and click **View Site Contents**, and then on the Site Contents page, click **Add an App**.

3.

Click **From** *Name*.

Where *Name* is the name of your organization's App Catalog. For example, "From Contoso".

Tip

Apps marked as Featured in the App Catalog will also appear in the main list of Apps.

4.

Click the app you want to add.

5.

In the Grant Permission to an App dialog, if you trust the app, click **Allow Access**.

The app for SharePoint is added and appears in Apps section of your Site Contents list.

**To add an app from the SharePoint Store**

1.

Verify that the user account that is performing this procedure is a member of the site Owners group.

2.

On the home page, under **Get started with your site**, click **Add lists, libraries, and other apps.**

If the Get started with your site control does not appear on the home page, click the Settings icon, and click **View Site Contents**, and then on the Site Contents page, click **Add an App**.

3.

Click **SharePoint Store**.

4.

Browse the SharePoint Store to find an app that you want.

5.

Click the app you want to add.

6.

Click Details, and then click **Buy It**.

7.

Follow the steps to log in and purchase the app, if required.

8.

In the **Grant Permission to an App** dialog, if you trust the app, click **Allow Access**.

The app for SharePoint is added and appears in the Apps section of your Site Contents list.

## See also

#### Concepts

Install and manage apps for SharePoint Server

#### Other Resources

Import-SPAppPackage

Install-SPApp
