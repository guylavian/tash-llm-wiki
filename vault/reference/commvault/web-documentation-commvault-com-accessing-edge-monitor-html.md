---
title: "Accessing Edge Monitor"
type: reference
domain: commvault
slug: web-documentation-commvault-com-accessing-edge-monitor-html
tier: reference
source: https://documentation.commvault.com/11.16/accessing_edge_monitor.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "After installing the Laptop Backup software, backup operations will be automatically performed based on the schedule set by the Administrator, but you can monitor the backup jobs on your laptop using Edge Monitor that runs on the system tray. You can also view, control and initia"
---

# Accessing Edge Monitor

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/accessing_edge_monitor.html (capture: 2024-05-18, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/accessing_edge_monitor.html (Commvault product documentation, fetched 2024-05-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

After installing the Laptop Backup software, backup operations will be automatically performed based on the schedule set by the Administrator, but you can monitor the backup jobs on your laptop using Edge Monitor that runs on the system tray. You can also view, control and initiate backup operations. Edge Monitor also includes a link to launch the Web Console.

## Before You Begin

- You must have the Data Protection Operations permission to view, start, and control backups using the Edge Monitor tool.

## Procedure

-

Start **Edge Monitor**:

Edge Monitor for Windows

On Windows laptops, in the notification area, double-click the **Edge Monitor** utility icon, .

You can also access the utility as follows:

1.

Click the **Start** button on the Windows task bar and then click **All Programs**.

2.

Select **Commvault** from the Programs menu, and then select **Commvault Edge Monitor**.

Note

If you do not see the utility shortcut in the notification area or in the list of programs, it means that the Administrator configured the laptop package to skip the shortcut creation. To access the utility, go to the *Installation_Directory*/Base folder and double-click the **CVEdgeMonitor.exe**.

The Laptop2TaksbarIcon.exe that was previously used to launch Edge Monitor, is no longer supported.

On Windows File Servers, you can access the utility using the **CVEdgeMonitor.exe** on the *Installation_Directory*/Base folder.

Edge Monitor for Macintosh

- On the Menu bar, double-click the **Edge Monitor** utility icon, .

## Result

-

The summary of the backup jobs previously run on your laptop is displayed in the **Edge Monitor** dialog box.

-

After a backup (scheduled by the Administrator) completes, you can perform your first restore. Restore operations are performed from the Web Console, which you can access from the Edge Monitor tool by clicking its **Open Web Console** link. For more information, see Accessing the Web Console.

- Before You Begin
- Procedure
- Result

Loading...
