---
title: "Active Directory"
type: reference
domain: commvault
slug: web-documentation-commvault-com-active-directory-01-html
tier: reference
source: https://documentation.commvault.com/11.16/active_directory_01.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "The Active Directory iDataAgent provides granular backup and restore of individual Active Directory attributes. Key Features Comprehensive Data Protection and Recovery The Active Directory *i*DataAgent along with the Windows File System *i*DataAgent provides complete data protect"
---

# Active Directory

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/active_directory_01.html (capture: 2024-05-25, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/active_directory_01.html (Commvault product documentation, fetched 2024-05-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

The Active Directory iDataAgent provides granular backup and restore of individual Active Directory attributes.

## Key Features

### Comprehensive Data Protection and Recovery

The Active Directory *i*DataAgent along with the Windows File System *i*DataAgent provides complete data protection for a domain controller and other computers in a domain. It can also secure LDS/ADAM attributes.

### Point-in-Time Recovery

In the event of a serious system failure, such as the breakdown of hardware, software, or operating systems, the Active Directory *i*DataAgent provides point-in-time recovery of files at any given time.

### Efficient Job Management and Reporting

You can view and verify the status of the backup and recovery operations from the Job Controller and Event Viewer windows within the CommCell Console. You can also track the status of the jobs using reports, which can be saved and easily distributed. Reports can be generated for different aspects of data management. You also have the flexibility to customize the reports to display only the required data and save them to any specified location in different formats. For example, you can create a backup job summary report to view at-a-glance the completed backup jobs. In addition, you can also schedule these reports to be generated and send them on email without user intervention.

### Backup and Recovery Failovers

In the event that a MediaAgent used for the backup or recovery operation fails, it is automatically resumed on alternate MediaAgents. In such cases, the backup or restore job will not restart from the beginning, but will resume from the point of failure. This is especially useful for backups and restores on large directory server databases.

In the event, that a network goes down, the backup and recovery jobs are resumed on alternate data paths. Similarly, in the event of a device failure, the jobs are automatically switched to alternate disk and tape drives.

### Deduplication

Deduplication provides a smarter way of storing data by identifying and eliminating the duplicate items in a data protection operation.

Deduplication at the data block level compares blocks of data against each other. If an object (file, database, etc.) contains blocks of data that are identical to each other, then block level deduplication eliminates storing the redundant data and reduces the size of the object in storage. This way dramatically reduces the backup data copies on both the disk and tapes.

## Add-On Component

### Offline Mining

The Active Directory Offline Mining enables you to browse multiple versions of the directory server database from different points in time. This is useful if you want to compare different versions of a single object or attribute. The value of each attribute is visible in the offline copy, which allows you to easily compare attributes and recover the exact version you need.

## Terminology

The Active Directory documentation uses the following terminology:

|

Client

|

The computer in which the iDataAgent is installed and contains the data to be secured.

|

Backup Set

|

A group of subclients which includes all of the data backed up by the iDataAgent.

|

Subclient

|

The Active Directory Server data to be backed up.

- Key Features

- Comprehensive Data Protection and Recovery
- Point-in-Time Recovery
- Efficient Job Management and Reporting
- Backup and Recovery Failovers
- Deduplication

- Add-On Component

- Offline Mining

- Terminology

Loading...
