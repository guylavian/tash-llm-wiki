---
title: "Dashboards"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-dashboard-htm
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Overview/Dashboard.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Dashboards The CloudGuard Dashboard provides summary and aggregates data from different CloudGuard data sources, such as Events, Protected Assets, Intelligence, and"
---

# Dashboards

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Overview/Dashboard.htm (capture: 2026-05-15, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Overview/Dashboard.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Dashboards

The CloudGuard Dashboard provides summary and aggregates data from different CloudGuard data sources, such as Events, Protected Assets, Intelligence, and external integrations such as Tenable.io, Serverless, and Kubernetes Kubernetes, often abbreviated as “K8s”, orchestrates containerized applications to run on a cluster of hosts..

The dashboard shows widgets, which show specific CloudGuard statistics, such as alerts or assets. They can be graphical, showing, for example, the issuing of alerts by severity or account, or lists, showing, for example, the top protected asset types in an account.

You can create custom dashboards and set up the layout of widgets in them. You can customize the type of graphical display for widgets, such as pie charts, histograms, and gauges.

The Dashboards feature:

-

At-a-glance view of your cloud posture, assets, and alerts

-

Customizable layout and graphical widgets

-

Creating and sharing multiple, customized dashboards

-

Information display at the Organizational level

-

Click-thru interface to show more detail in applicable CloudGuard pages

## Home Dashboard

A preconfigured default Dashboard is included in CloudGuard. This is the Home Dashboard shown as the CloudGuard home page. It shows a broad summary of your CloudGuard statistics. You cannot change the preconfigured dashboards.

## Viewing and Configuring Dashboards

Viewing Dashboards

1.

Navigate to the and select to open the default Dashboard.

2.

Select one of the default Dashboards from the list in the top right corner, which includes all the Dashboards you create.

3.

Click an item in a widget to open the related page in CloudGuard and show more details.

4.

Widgets with no data may not be shown based on the settings for the widget (see below Adding Widgets to a Dashboard). You can override this and show all widgets. Select Show All, in the options bar at the top of the dashboard, to show all widgets.

Creating a Dashboard

You can create custom dashboards and include widgets of your choice to show custom information. You can share these dashboards with other users.

1.

On the page, click in the options menu.

2.

Enter a name for the dashboard. Click if it is necessary to share the dashboard with other users on the same CloudGuard account. A new dashboard page appears, without any widgets.

3.

Follow the steps below to add widgets and customize the layout of the dashboard.

4.

As an alternative, you can clone an existing dashboard, such as the Home dashboard, and make changes to the clone. Open the source dashboard and select from the options menu to clone the dashboard.

Adding Widgets to a Dashboard

You can add widgets to custom dashboards, but not to configured dashboards.

1.

In the top right corner of a Dashboard, click .

2.

Enter these details for the widget (the details can change based on the widget source and type):

-

- A title for the widget that appears at the top of the widget.

-

- The type of information to show, such as alerts, assets, events, or compliance statistics.

-

- The type of display (pie chart, histogram, etc). This varies based on the source type.

-

- The specific information that is shown in the widget. For example, for a widget showing assets, the aggregation is the *Asset Type*.

-

- The size of the widget as it appears on the page, in units. The dashboard page is 8 units wide.

-

- If the widget is displayed when there is no data for it.

-

- Filter the information shown in the widget to specific accounts, regions, platforms, etc.

-

- More information that appears next to the widget title (optional field).

-

- Small example of the widget appearance after you fill in all mandatory fields.

3.

Click . The widget appears on the dashboard page.

Changing a Dashboard Layout

Change the location and size of widgets on a custom dashboard.

1.

Click the options menu of a widget and then select .

2.

Change settings for the widget such as the size, type, and data source.

3.

Click .

To change the location of a widget, move it to a new location.

Saving Dashboards to a Preference List

Save custom dashboards to a list of preferred dashboards. This list appears in the Dashboard menu, for fast selection.

To set a dashboard as preferred, select from the options menu at the top of the dashboard page.

Setting the Default Dashboard

To set a dashboard as the Default dashboard, select from the options menu at the top of the dashboard page. The dashboard you set is saved as default only on the user level. Only one dashboard, built-in or custom, can be the default dashboard. Initially, the Home Dashboard is the default one.

14 September 2025 [© 2019 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
