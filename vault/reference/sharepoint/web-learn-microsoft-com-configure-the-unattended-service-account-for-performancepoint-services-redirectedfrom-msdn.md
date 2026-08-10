---
title: "Configure the unattended service account for PerformancePoint Services - SharePoint Server | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-configure-the-unattended-service-account-for-performancepoint-services-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/administration/configure-the-unattended-service-account-for-performancepoint-services?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Configure the unattended service account for PerformancePoint Servi"
---

# Configure the unattended service account for PerformancePoint Services - SharePoint Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/administration/configure-the-unattended-service-account-for-performancepoint-services?redirectedfrom=MSDN (capture: 2026-04-22, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/administration/configure-the-unattended-service-account-for-performancepoint-services?redirectedfrom=MSDN (Microsoft Learn — SharePoint Server documentation, fetched 2026-04-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Configure the unattended service account for PerformancePoint Services

**APPLIES TO:** 2013 2016 2019 Subscription Edition SharePoint in Microsoft 365

The unattended service account is an Active Directory account that is used for accessing PerformancePoint Services data sources. This account is used by PerformancePoint Services on behalf of authorized users to provide access to external data sources for the purposes of creating and using dashboards and other PerformancePoint Services content. To configure the unattended service account, see Configure the unattended service account for PerformancePoint Services in this article.

Note

PerformancePoint Services has been removed from SharePoint Server Subscription Edition. We recommend to explore Microsoft [Power BI](https://powerbi.microsoft.com/) as an alternative to PerformancePoint Services.

Note

The unattended service account is a universal account that provides equal data access to all authorized users. If you need more fine-grained data access, see Configure Secure Store for use with PerformancePoint Services.

PerformancePoint Services uses Secure Store Service to store the unattended service account password. Before using the Unattended Service Account, make sure that Secure Store has been configured.

## Configure the unattended service account for PerformancePoint Services

Use the following procedure to configure the unattended service account for PerformancePoint Services.

**To configure the unattended service account for PerformancePoint Services**

1.

On the SharePoint Central Administration Web site, in the **Application Management** section, click **Manage Service Applications**, and then click the PerformancePoint Services service application.

2.

On the Manage PerformancePoint Services page, click **PerformancePoint Service Application Settings**.

3.

In the **Secure Store and Unattended Service Account** section, enter the user name and password for the account that you want to use as the unattended service account.

4.

Click **OK**.

You will see the Secure Store Service name and the user name that represents the unattended service account.

Once the unattended service account has been configured, you must grant that account access to your data sources:

-

For SQL Server data, the account must have a SQL logon with **db_datareader** permissions on each database that you want to access.

-

For SQL Server Analysis Services data, the account must have read access to the cube or an appropriate portion of the cube, depending on your needs.

-

For Excel Services data, the account must have access to the Excel workbook in a SharePoint document library.

-

For data in a SharePoint list, the account must have read access to the list.

---

## Additional resources

---

- Last updated on 2023-01-20
