---
title: "Troubleshooting application deployment technical reference - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-app-deployment-technical-reference
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/apps/understand/app-deployment-technical-reference
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Troubleshooting application deployment technical reference - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/apps/understand/app-deployment-technical-reference (capture: 2025-03-14, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/apps/understand/app-deployment-technical-reference (Microsoft Learn — Configuration Manager documentation, fetched 2025-03-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/apps/understand/app-deployment-technical-reference.md)

---

#### Share via

---

# Technical Reference for Application Deployment in Configuration Manager

- Article
- 10/04/2022
-

*Applies to: Configuration Manager (current branch)*

In this article, you'll learn how application deployments work.

## Before You Begin

When troubleshooting application deployments, there are multiple items that can be useful when reviewing client logs. These items include:

- Application CI ID
- Application Unique ID
- Deployment Type Unique ID
- Application Deployment Unique ID (also known as Assignment Unique ID)
- Application Deployment Purpose
- Content Unique ID
- Collection ID and Name
- Collection Type

To simplify troubleshooting, you can run a SQL query similar to below against the Configuration Manager database to obtain the information listed above.

```
SELECT APP.CI_ID [App CI ID], APP.CI_UniqueID [App Unique ID], APP.DisplayName [App Name],
DT.CI_UniqueID [DT Unique ID], DT.ContentId [DT Content ID],
CIA.Assignment_UniqueID [Assignment ID], CIA.CollectionID, CIA.CollectionName,
CASE CIA.OfferTypeID WHEN 0 THEN 'Required' WHEN 2 THEN 'Available' WHEN 3 THEN 'Simulate' ELSE 'Unknown' END AS [Deployment Purpose],
CASE C.CollectionType WHEN 1 THEN 'User Collection' WHEN 2 THEN 'Device Collection' ELSE 'Unknown' END AS [Collection Type],
DT.Technology, DT.DisplayName [DT Name]
FROM fn_ListApplicationCIs(1033) APP
JOIN fn_ListDeploymentTypeCIs(1033) DT ON DT.AppModelName = APP.ModelName AND DT.IsLatest = 1
LEFT JOIN v_CIAssignmentToCI CIACI ON CIACI.CI_ID = APP.CI_ID
LEFT JOIN v_CIAssignment CIA ON CIACI.AssignmentID = CIA.AssignmentID
LEFT JOIN v_Collection C ON C.CollectionID = CIA.CollectionID
WHERE APP.IsLatest = 1 AND APP.DisplayName = 'Application Name' -- Replace Application Name

```

Important

When you execute this query, you **must** use the Application Name listed in the General Information tab of Application Properties, instead of using the Localized application name listed in the Software Center tab of Application properties.

## Next Steps

- Application Deployment Policy

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)
