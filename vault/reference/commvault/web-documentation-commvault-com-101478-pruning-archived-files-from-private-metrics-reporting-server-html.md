---
title: "Pruning Archived Files From the Private Metrics Reporting Server"
type: reference
domain: commvault
slug: web-documentation-commvault-com-101478-pruning-archived-files-from-private-metrics-reporting-server-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/101478_pruning_archived_files_from_private_metrics_reporting_server.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Pruning Archived Files From the Private Metrics Reporting Server ** ** PDF this page PDF more pages **Updated Thursday, January 17, 2019 On this page ** You can configure the Private Metrics Reporting Server to p"
---

# Pruning Archived Files From the Private Metrics Reporting Server

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/101478_pruning_archived_files_from_private_metrics_reporting_server.html (capture: 2022-09-29, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/101478_pruning_archived_files_from_private_metrics_reporting_server.html (Commvault product documentation, fetched 2022-09-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Pruning Archived Files From the Private Metrics Reporting Server

** **

PDF this page PDF more pages

**Updated Thursday, January 17, 2019

## On this page **

You can configure the Private Metrics Reporting Server to prune all files from the Archive folder, Blocked folder, Failed folder, or the files that are waiting to be processed by using a Qscript that is available on the Commvault Store. This Qscript removes all files from the specified folder after the specified number of days to make space for new data on your Private Metrics Reporting Server.

Space is reclaimed from the Archive and Blocked folders first. After the Archive and Blocked folders are pruned, do not decrease the default values of the Failed folder or the files that are waiting to be processed unless you need to reclaim more space. Aggressively pruning files from the Failed folder and files that are waiting to be processed can interfere with troubleshooting efforts.

## Before You Begin

You must have the Administrative Management permission at the CommCell level to run QScripts.

## Procedure

1.

Download **SetKeyMetricsConfig.sqle** from the Commvault Store and save it to the CommServe computer.

2.

From the command prompt, run the qlogin command.

3.

Run the SetKeyMetricsConfig QScript using the following command:

```
qscript -f SetKeyMetricsConfig.sqle - i <Key> y <value>
```

Where: <Key> is the folder name

And <value> is the number of days to retain data before pruning

|

Goal

|

Key

|

Default Value

|

Set the pruning interval for the Archive Folder

|

ArchiveFilePruneInterval

|

15

|

Set the pruning interval for the Blocked Folder

|

BlockedFilePruneInterval

|

15

|

Set the pruning interval for the Failed Folder

|

FailedFilePruneInterval

|

60

|

Set the pruning interval for files that are waiting to be processed

|

ProcessFilePruneInterval

|

60

4.

On the Private Metrics Reporting server, restart the Commvault Communications Service (GxCVD) services.

## Result

The prune operation does not run immediately. The operation prunes the folders at 12:00 a.m.

## Related Topics

-

QScripts on the Command Line

-

qlogin Command

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
