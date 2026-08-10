---
title: "Build Your Own Reports Overview"
type: reference
domain: commvault
slug: web-documentation-commvault-com-build-your-own-reports-overview-html
tier: reference
source: https://documentation.commvault.com/11.40/software/build_your_own_reports_overview.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Create customized reports in your CommCell environment to view the data that is most useful to you. Administrators build reports and end users consume reports. Administrators can deploy reports to the Dashboard on the Web Console where the report is built, publish reports to the"
---

# Build Your Own Reports Overview

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.40/software/build_your_own_reports_overview.html (capture: 2026-04-08, via wayback).
> Cite as `web:https://documentation.commvault.com/11.40/software/build_your_own_reports_overview.html (Commvault product documentation, fetched 2026-04-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Create customized reports in your CommCell environment to view the data that is most useful to you.

Administrators build reports and end users consume reports. Administrators can deploy reports to the Dashboard on the Web Console where the report is built, publish reports to the Download Center for end users in remote CommCell environments, and export reports in XML format for end users in offline CommCell environments. Administrators can also clone reports and use the cloned report as the basis for new reports. In the Commvault Store, you can find the same report or a similar report that you want to create, and then customize it.

Note

The Reports Builder feature is not available by default. It can be accessed only by installing the add-on Web Console package, which is available upon request. To obtain access, use the [Request WebConsole Package Access](https://cloud.commvault.com/commandcenter/#/forms?workflowName=Request+WebConsole+Package+Access) workflow.

For instructions about how to submit the request, see [KB article 89689](https://kb.commvault.com/article/?id=89689).

To create and deploy custom reports, the user must have administrative permissions on the CommServe server. Tenant administrators cannot create custom reports. End users who have access to a custom report can only view the report.

Caution

-

By design, there is no restriction on the queries an administrator can create, so report creators must be careful to not include sensitive information in their report queries.

-

In custom report builder, the admin users can write custom Java Script and custom CSS. Caution must be taken to ensure no vulnerabilities are introduced by the custom JavaScript code added to the report.

## Key Features

-

Create reports from data in any Commvault databases, such as the CommServe database.

-

Create reports from data in your organization's databases, such as SQL, MySQL, and Oracle.

-

Include data from multiple databases in the same report.

-

Use the intuitive drag-and-drop interface to create reports.

-

Add a variety of charts and tables—including line charts, horizontal charts, vertical charts, bar charts, and pie charts—in a single report.

-

Preview reports before deploying them.

-

Personalize reports to include data for specific users for a multi-tenant environment.

If you need help building reports, contact your Account Representative.

## Related Topic

Building and Deploying Reports

#### Page contents

- Key Features
- Related Topic

×

Loading...
