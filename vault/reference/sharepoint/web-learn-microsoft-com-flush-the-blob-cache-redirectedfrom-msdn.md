---
title: "Flush the BLOB cache in SharePoint Server - SharePoint Server | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-flush-the-blob-cache-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/administration/flush-the-blob-cache?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Flush the BLOB cache in SharePoint Server **APPLIES TO:** 2013 2016"
---

# Flush the BLOB cache in SharePoint Server - SharePoint Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/administration/flush-the-blob-cache?redirectedfrom=MSDN (capture: 2026-04-22, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/administration/flush-the-blob-cache?redirectedfrom=MSDN (Microsoft Learn — SharePoint Server documentation, fetched 2026-04-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Flush the BLOB cache in SharePoint Server

**APPLIES TO:** 2013 2016 2019 Subscription Edition SharePoint in Microsoft 365

A BLOB cache is a disk-based cache that stores binary large objects (BLOBs) such as frequently used image, audio, and video files, and other files that are used to display web pages. Each SharePoint front-end server maintains its own BLOB cache. When you enable a BLOB cache, you specify the file types to include in the cache and also the location of the BLOB cache. The first time that a BLOB file is requested, the file is copied from the database to the BLOB cache on the front-end server. Future requests to the front-end server for that same file are then served from the file that is stored in the BLOB cache, instead of being served from the database. This reduces the network traffic and the load on the database server.

For more information about BLOB caches, see Plan for caching and performance in SharePoint Server.

## Flush the BLOB cache

When you flush the BLOB cache, you clear the contents of the BLOB cache for a web application. This is useful if the BLOB cache becomes out of sync with the content. For example, after you restore a content database, the BLOB cache will be out of sync with the content. To correct that situation, you must flush the BLOB cache. The following procedure describes how to flush the BLOB cache for a web application.

Caution

Flushing the BLOB cache for a web application affects all site collections in the web application.

Note

You cannot use the user interface to flush the BLOB cache. Instead, you use Microsoft PowerShell and the SharePoint object model to complete this task.

**To flush the BLOB cache**

1. Verify that you have the following memberships:

-

**securityadmin** fixed server role on the SQL Server instance.

-

**db_owner** fixed database role on all databases that are to be updated.

-

Administrators group on the server on which you are running PowerShell cmdlets.

-

Add memberships that are required beyond the minimums above.

An administrator can use the **Add-SPShellAdmin** cmdlet to grant permissions to use SharePoint Server cmdlets.

Note

If you do not have permissions, contact your Setup administrator or SQL Server administrator to request permissions. For additional information about PowerShell permissions, see Permissions and Add-SPShellAdmin.

1. Copy the following code and paste it into a text editor, such as Notepad.

```
$webApp = Get-SPWebApplication "<WebApplicationURL>"
[Microsoft.SharePoint.Publishing.PublishingCache]::FlushBlobCache($webApp)
Write-Host "Flushed the BLOB cache for:" $webApp

```

1.

Replace *<WebApplicationURL>* with the URL of the web application whose BLOB cache you want to clear.

2.

Save the file, and name it FlushBLOBCache.ps1.

Note

You can use a different file name, but you must save the file as an ANSI-encoded text file that has the file name extension .ps1.

3.

Open **SharePoint Management Shell**.

4.

Change to the directory where you saved the file.

5.

At the Microsoft PowerShell command prompt, type the following command.

```
./FlushBLOBCache.ps1

```

## See also

#### Other Resources

Scripting with Windows PowerShell

---

## Additional resources

---

- Last updated on 2023-01-20
