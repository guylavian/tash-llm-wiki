---
title: "Adding an Automatic Database Log Backup Schedule to a Schedule Policy"
type: reference
domain: commvault
slug: web-documentation-commvault-com-adding-automatic-database-log-backup-schedule-to-schedule-policy-html
tier: reference
source: https://documentation.commvault.com/11.16/adding_automatic_database_log_backup_schedule_to_schedule_policy.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Applies to: Microsoft SQL Server, Oracle, Oracle RAC, SAP for Oracle, Notes Database traditional log backups You can automatically run a database log backup by adding an automatic schedule to a schedule policy. The database log backup is automatically run when specific criteria a"
---

# Adding an Automatic Database Log Backup Schedule to a Schedule Policy

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/adding_automatic_database_log_backup_schedule_to_schedule_policy.html (capture: 2024-05-24, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/adding_automatic_database_log_backup_schedule_to_schedule_policy.html (Commvault product documentation, fetched 2024-05-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Applies to: Microsoft SQL Server, Oracle, Oracle RAC, SAP for Oracle, Notes Database traditional log backups

You can automatically run a database log backup by adding an automatic schedule to a schedule policy. The database log backup is automatically run when specific criteria are met, for example, run a backup when the archive log destination fills up to a specified capacity. Automatic backups of database log files use the data protection resources more efficiently because they only run backup jobs when there is enough data to back up. A non-automatic schedule runs the backup at the specified date and time, even if there is not enough data to back up.

Take the following into consideration when planning your log backup schedule:

-

The number of transactions that the database generates

-

The disk size for the log file destination

Note

If you use a client from a previous Commvault release and the client is associated to this schedule type, then the log backups are initiated based on the minimum interval (**Schedule Pattern** tab, **Detect file or log activity every** box) set for the schedule policy.

The **Detect file or log activity every** parameter ensures that the software does not frequently run the job. The software does not check the database threshold options during this interval.

The **Run the backup every** parameter ensures that the software backs up the logs even when the database threshold options have not been met. For example, if the parameter is set to 24 hours and the software has not run an automatic log backup in that time, the software will start a backup without checking the database options.

When the **Detect file or log activity every** interval expires, the software checks to see if the database qualifies for a backup based on the log disk usage.

When the **Run the backup every** interval expires, the software checks to see if the database has been backed up. The software looks at the finish time and if it happened during the **Detect file or log activity every** interval.

If you assign this schedule type to a subclient that has no backups prior to the assignment, the first backup runs irrespective of the database threshold options.

The following best practices apply to all the agents:

-

Set a low **Detect file or log activity every** interval. For example, set a minimum interval of 15 minutes.

-

Set a **Run the backup every** interval that is less than the time interval between running two backup

-

Set the option to perform a back up when the log destination fills up to 50%-80%. The actual value depends on your storage size.

You can also configure a schedule when you perform a backup on a subclient. For information on how to configure a schedule, see Creating an Automatic Schedule for Database Log Backups.

For the Oracle agent, if an ArchiveLog subclient exists and an automatic database log backup schedule is associated with a client group, client, or agent, an archive log backup is run for the ArchiveLog subclient only. If an ArchiveLog subclient does not exist, a log phase backup is run for the Default subclient.

**Best Practice:** For some agents, such as Oracle, the Commvault software creates a default archive log subclient. Do not modify the properties of the default archive log subclient.

## Before You Begin

Create a data protection schedule policy for your database agents.

## Procedure

1.

Open your schedule policy:

1.

From the CommCell Browser, expand **Policies > Schedule Policies**.

2.

From the Schedule Policies pane on the right, right-click the *schedule_policy*, and then click **Edit**.

2.

Under **Tasks**, click **Add**.

The **Backup Task Options** dialog box appears.

3.

On the **Schedule Pattern tab**, select **Automatic**.

4.

In the **Detect file or log activity every** box, enter the interval that the software detects if the database qualifies for a backup. When this time expires, the Commvault software checks the criteria and automatically starts a backup if any of the criteria are met.

5.

In the **Run the backup every** box, enter the interval when the software checks to see if the database has been backed up. If this value is met, the job starts regardless of whether the database criteria are met.

6.

On the **Databases** sub-tab, select the criteria to use to run backup jobs:

7.

|

Database

|

Option

|

Oracle

Oracle RAC

SAP for Oracle

Notes

|

To run backup jobs when the number of log files on the disk use a specified amount of the storage space, select the **Start backup when disk at log destination is** option.

To run backup jobs when the number of log files on the disk reach a specified number, select the **Number of Archived Logs in Log destination** option.

|

SQL

|

To run backup jobs when a specified percentage of the log file's storage space is used, select the **Start the backup when the log file is** option.

Note

Only databases that use the full recovery model are eligible for the automatic log backups.

8.

Click **OK**.

## What to Do Next

To view the jobs associated with this schedule policy, see Viewing Jobs Associated with a Schedule Policy.

- Before You Begin
- Procedure
- What to Do Next

Loading...
