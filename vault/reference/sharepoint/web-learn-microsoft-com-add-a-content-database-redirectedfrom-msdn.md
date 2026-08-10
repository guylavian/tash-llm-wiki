---
title: "Add content databases in SharePoint Server - SharePoint Server | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-add-a-content-database-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/administration/add-a-content-database?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Add content databases in SharePoint Server - SharePoint Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/administration/add-a-content-database?redirectedfrom=MSDN (capture: 2024-12-05, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/administration/add-a-content-database?redirectedfrom=MSDN (Microsoft Learn — SharePoint Server documentation, fetched 2024-12-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English

---

#### Share via

---

# Add content databases in SharePoint Server

- Article
- 01/20/2023
-

**APPLIES TO:** 2013 2016 2019 Subscription Edition SharePoint in Microsoft 365

You can add a content database to a SharePoint Server farm by using the SharePoint Central Administration website or Microsoft PowerShell. The tool that you use depends on the kind of environment that you have deployed, your schedule requirements, and service level agreements that you have made with your organization.

## Before you begin

You can add a new content database or attach an existing content database from a backup file.

Before you begin this operation, review the following information about prerequisites:

-

The user account that is performing this operation must be a member of the Farm Administrators SharePoint group.

-

If you use Windows authentication to connect to SQL Server, the user account must be a member of the **dbcreator** fixed server role on the SQL Server instance where the database is to be created.

## Adding a content database to a SharePoint Server web application

You can use the procedures that are described in this article to create a new content database and attach it to a web application. If you are using Windows authentication to connect to SQL Server, the user account must also be a member the SQL Server **dbcreator** fixed server role on the SQL Server instance where the database will be created. If you are using SQL authentication to connect to SQL Server, the SQL authentication account that you specify when you create the content database must have **dbcreator** permission on the SQL Server instance where the database will be created.

### To add a content database to a web application by using Central Administration

1.

Verify that the user account that is performing this operation is a member of the Farm Administrators SharePoint group.

2.

Start Central Administration.

3.

On the SharePoint Central Administration website, click **Application Management**.

4.

In the **Databases** section, click **Manage content databases**.

5.

On the **Manage Content Databases** page, click **Add a content database**.

6.

On the **Add Content Database** page:

-

Specify a web application for the new database.

-

Specify a database server to host the new database.

-

Specify the authentication method that the new database will use and supply an account name and password, if they're necessary.

Important

The account name and password must already exist as a SQL Server login.

-

Specify the name of the failover database server, if one exists.

-

Specify the number of top-level sites that can be created before a warning is issued. By default, this is 2,000.

-

Specify the total number of top-level sites that can be created in the database. By default, this is 5,000.

7.

Click **OK**.

### To add a content database to a web application by using PowerShell

1.

Verify that you have the following memberships:

-

**securityadmin** fixed server role on the SQL Server instance.

-

**db_owner** fixed database role on all databases that are to be updated.

-

Administrators group on the server on which you are running the PowerShell cmdlets.

An administrator can use the **Add-SPShellAdmin** cmdlet to grant permissions to use SharePoint Server cmdlets.

Note

If you do not have permissions, contact your Setup administrator or SQL Server administrator to request permissions. For additional information about PowerShell permissions, see Add-SPShellAdmin.

2.

Open **SharePoint Management Shell**.

3.

At the PowerShell command prompt, type the following command:

```
New-SPContentDatabase -Name <ContentDbName> -WebApplication <WebApplicationName>

```

Where:

-

*<ContentDbName>* is the name of the content database to create.

-

*<WebApplicationName>* is the name of the web application to which the new database is attached.

For more information, see New-SPContentDatabase.

Note

To attach an existing content database to a web application, use the Microsoft PowerShell cmdlet **Mount-SPContentDatabase**. For more information, see Mount-SPContentDatabase.

Note

We recommend that you use Microsoft PowerShell when performing command-line administrative tasks. The Stsadm command-line tool has been deprecated, but is included to support compatibility with previous product versions.

## See also

#### Concepts

Attach or detach content databases in SharePoint Server

Move site collections between databases in SharePoint Server
