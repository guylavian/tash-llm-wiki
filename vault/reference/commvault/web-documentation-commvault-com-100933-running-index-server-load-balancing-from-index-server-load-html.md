---
title: "Running Index Server Load Balancing from the Index Server Load"
type: reference
domain: commvault
slug: web-documentation-commvault-com-100933-running-index-server-load-balancing-from-index-server-load-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/100933_running_index_server_load_balancing_from_index_server_load.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Running Index Server Load Balancing from the Index Server Load ** ** PDF this page PDF more pages **Updated Thursday, March 31, 2022 On this page ** You can run index server load balancing from the Index Server L"
---

# Running Index Server Load Balancing from the Index Server Load

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/100933_running_index_server_load_balancing_from_index_server_load.html (capture: 2022-06-27, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/100933_running_index_server_load_balancing_from_index_server_load.html (Commvault product documentation, fetched 2022-06-27)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Running Index Server Load Balancing from the Index Server Load

** **

PDF this page PDF more pages

**Updated Thursday, March 31, 2022

## On this page **

You can run index server load balancing from the Index Server Load Report. This redistributes loads across all Indexing Version 2 index servers in a CommCell in order to achieve optimal distribution of indexes across available disk space.

**

Note:

-

You can also perform Index Version 2 index server load balancing by running the Load Balance Index Servers Workflow in the CommCell Browser.

-

The CommCell also includes a default workflow called System created index cache load balancing, which runs automatically at midnight on the last Sunday of the month. You can modify this default workflow or run it immediately. For more information, see Managing Schedule Policies.

## Before You Begin

-

Download and deploy the Load Balance Index Servers Workflow in the CommCell environment.

## Procedure

1.

Log on to Web Console.

2.

Click Reports.

The Reports page appears.

3.

Click Index Server Load Report.

The Index Server Load Report appears.

4.

From the Index Server list, select the storage policy that applies to the Indexing Version 2 index servers you want to view in the report, or select All to select all Indexing Version 2 index servers in the CommCell.

5.

Click Apply.

The data is displayed according to the options you selected.

6.

Click the Run Load Balance button.

A confirmation dialog box appears.

7.

Click the OK button.

The Load Balance Index Servers job appears in the CommCell Console Job Controller tab. Once the job completes, it will take up to 24 hours for changes to be reflected in the Index Server Load Report - Data Views.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
