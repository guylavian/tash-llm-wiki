---
title: "AutoReseed: Exchange 2013 Help | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-autoreseed-exchange-2013-help-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/exchange/autoreseed-exchange-2013-help?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. AutoReseed ***Applies to:** Exchange Server 2013 SP1* Automatic Res"
---

# AutoReseed: Exchange 2013 Help | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/autoreseed-exchange-2013-help?redirectedfrom=MSDN (capture: 2026-02-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/autoreseed-exchange-2013-help?redirectedfrom=MSDN (Microsoft Learn — Exchange Server documentation, fetched 2026-02-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# AutoReseed

***Applies to:** Exchange Server 2013 SP1*

Automatic Reseed, or AutoReseed replaces the administrator-driven action in response to a disk failure, database corruption event, or other issue that necessitates a reseed of a database copy. AutoReseed is designed to automatically restore database redundancy after a disk failure by using spare disks that is provisioned on the system.

## Overview of Autoreseed

In an AutoReseed configuration, a standardized storage presentation structure is used, and the administrator picks the starting point. AutoReseed is about restoring redundancy as soon as possible after a drive fails. This configuration involves premapping a set of volumes (including spare volumes) and databases using mount points. If a disk failure occurs and the disk is no longer available to the operating system, or is no longer writable, the system allocates a spare volume, and the affected database copies are reseeded automatically.

1.

The Microsoft Exchange Replication service periodically scans for copies that have a status of FailedAndSuspended. If all database copies on a volume configured for AutoReseed are in a FailedandSuspended state for 15 consecutive minutes, the AutoReseed workflow begins.

2.

AutoReseed tries to resume the failed and suspended copies up to three times, with a 5-minute sleep in between each attempt. Sometimes, after a FailedandSuspended database copy is resumed, the copy remains in a Failed state. This behavior can happen for various of reasons, so this step is designed to handle those cases. AutoReseed automatically suspend a database copy that fails for 10 consecutive minutes to keep the workflow running. If the suspend and resume actions don't result in a healthy database copy, the workflow continues.

3.

When it finds a copy with that status, it does some prerequisite checks. For example, it verifies that a spare disk is available, that the database and its log files are configured on the same volume, and in the appropriate locations that match the required naming conventions.

4.

If the prerequisite checks pass successfully, the Disk Reclaimer function within the Microsoft Exchange Replication service allocates, remaps, and formats a spare disk according to the timelines in the following table. AutoReseed attempts to assign a spare volume up to five times, with one-hour sleeps in between each try.

5.

Once a spare is assigned, AutoReseed does an InPlaceSeed operation using the SafeDeleteExistingFiles seeding switch. All databases that were on the affected disk are reseeded using the active copy of the database as the seeding source.

6.

After the seeding operation is completed, the Microsoft Exchange Replication service verifies that the newly seeded copy is healthy.

Once all retries are exhausted, the workflow stops. If after three days the database copy is still FailedandSuspended, the workflow state is reset and it starts again from Step 1. This reset/resume behavior is useful (and intentional) since it can take a few days to replace a failed disk or controller.

At this point, if the failure was a disk failure, it would require manual intervention by an operator or administrator to remove and replace the failed disk and reconfigure the replacement disk as a spare.

AutoReseed is configured using three properties of the DAG. Two of the properties refer to the two mount points that are in use. Exchange 2013 uses the fact that Windows Server allows multiple mount points per volume. The *AutoDagVolumesRootFolderPath* property refers to the mount point that contains all of the available volumes, including volumes that host databases and spare volumes. The *AutoDagDatabasesRootFolderPath* property refers to the mount point that contains the databases. A third DAG property, *AutoDagDatabaseCopiesPerVolume*, is used to configure the number of database copies per volume.

An example AutoReseed configuration is in the following illustration.

In this example, there are three volumes, two of which contains databases (VOL1 and VOL2), and one of which is a blank, formatted spare (VOL3).

To configure AutoReseed:

1.

All three volumes are mounted under a single mount point. In this example, a mount point of C:\ExchVols is used. This directory is used to get storage for Exchange databases.

2.

The root directory of the mailbox databases is mounted as another mount point. In this example, a mount point of C:\ExchDBs is used. Next, a directory structure is created so that a parent directory is created for the database, and two subdirectories are created under the parent: one database file and one for the log files.

3.

Databases are created. The previous example illustrates a simple design using a single database per volume. On VOL1, there are three directories: the parent directory and two subdirectories (one for MDB1's database file, and one for its logs). Although not shown in the example image, on VOL2, there would also be three directories: the parent directory, and under that one, a directory for MDB2's database file, and one for its log files.

In this configuration, if MDB1 or MDB2 were to experience a failure, a copy of the failed database is automatically reseeded to VOL3.

## Disk Reclaimer

The AutoReseed component that allocates and formats spare disks is named the *Disk Reclaimer*. The Disk Reclaimer component automatically formats spare disks in preparation for automatic reseeding at different intervals, depending on the state of the disk. In order for the Disk Reclaimer to format a disk, certain conditions must be met:

-

The Disk Reclaimer must be enabled. It's enabled by default, but it can be disabled using Set-DatabaseAvailabilityGroup.

-

The volume must have a mount point in the root volumes path (by default, C:\ExchangeVolumes).

-

The volume must not have any mount points in the database volumes path (by default, C:\ExchangeDatabases).

-

If the volume contains any files, none of the files are touched for 24 hours.

In addition to the above conditions, the Disk Reclaimer only attempts to format a given volume once a day. The following table describes the formatting behavior of the Disk Reclaimer.

| State of Disk and Database Copies | Formatting Interval
| Disk is unformatted, or formatted and empty, or formatted but contains files that remain untouched for 24 hours, and there are healthy active database copies in the local Active Directory site that can be used as a seeding source. | One day
| Disk is unformatted, or formatted and empty, or formatted but contains files that remain untouched for 24 hours, but there are no healthy active database copies in the local Active Directory site that can be used as a seeding source. | Two days
| Disk is unformatted, or formatted and empty, or formatted but contains files that remain untouched for 24 hours, and there are healthy active database copies in the local Active Directory site that can be used as a seeding source, but there are unknown files outside of the database file (EDB file) and log files. | Two weeks
| Disk is unformatted, or formatted but empty, or formatted but contains files that remain untouched for 24 hours, and there are healthy active database copies in the local Active Directory site that can be used as a seeding source, but there are one or more database files (EDB files) for databases that aren't present in Active Directory. | Two weeks

---

## Additional resources

---

- Last updated on 2025-09-09
