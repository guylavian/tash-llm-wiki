---
title: "Create a web application in SharePoint Server - SharePoint Server | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-create-a-web-application-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/administration/create-a-web-application?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Create a web application in SharePoint Server **APPLIES TO:** 2013"
---

# Create a web application in SharePoint Server - SharePoint Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/administration/create-a-web-application?redirectedfrom=MSDN (capture: 2026-03-10, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/administration/create-a-web-application?redirectedfrom=MSDN (Microsoft Learn — SharePoint Server documentation, fetched 2026-03-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Create a web application in SharePoint Server

**APPLIES TO:** 2013 2016 2019 Subscription Edition SharePoint in Microsoft 365

The following articles provide information about how to create web applications.

**Introduction**

A SharePoint Server web application is composed of an Internet Information Services (IIS) web site that acts as a logical unit for the site collections that you create. Before you can create a site collection, you must first create a Web application. Each web application is represented by a different IIS web site with a unique or shared application pool. You can assign each web application a unique domain name. This helps prevent cross-site scripting attacks. When you create a new web application, you also create a new content database and define the authentication method used to connect to the database. In addition, you define an authentication method to be used by the IIS Web site in SharePoint Server.

| ** ** | **Content** | **Description**
| | Configure Basic authentication for a claims-based Web application
| Explains how to configure basic authentication for a web application that uses claims-based authentication in SharePoint Server.

| | Configure Digest authentication for a claims-based Web application
| Explains how to configure digest authentication for a web application that uses claims-based authentication in SharePoint Server.

| | Edit general settings on a web application in SharePoint 2013
| Illustrates how to change general settings for a SharePoint Server web application in Central Administration.

---

## Additional resources

---

- Last updated on 2023-01-20
