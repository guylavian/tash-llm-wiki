---
title: "Access Commvault Storage Using NFS and CIFS Protocols"
type: reference
domain: commvault
slug: web-documentation-commvault-com-access-commvault-storage-using-nfs-and-cifs-protocols-html
tier: reference
source: https://documentation.commvault.com/11.16/access_commvault_storage_using_nfs_and_cifs_protocols.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "NFS ObjectStore provides NFS, SMB, and CIFS interfaces to the Commvault Content Store so that UNIX and Windows Domain users can protect and recover their data by using native NFS, SMB, or CIFS client software. NFS ObjectStore does not require any dedicated Commvault Data Agent pa"
---

# Access Commvault Storage Using NFS and CIFS Protocols

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/access_commvault_storage_using_nfs_and_cifs_protocols.html (capture: 2024-05-27, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/access_commvault_storage_using_nfs_and_cifs_protocols.html (Commvault product documentation, fetched 2024-05-27)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NFS ObjectStore provides NFS, SMB, and CIFS interfaces to the Commvault Content Store so that UNIX and Windows Domain users can protect and recover their data by using native NFS, SMB, or CIFS client software.

NFS ObjectStore does not require any dedicated Commvault Data Agent package on clients, because after the share is mounted, it becomes part of the file system namespace and is accessible to applications through the native file system interface. Applications can seamlessly access their data directly from the backup media.

NFS ObjectStore can support powerful use cases, for example running SQL queries on database backups without actually recovering the entire database.

## Key Features

-

Provides native NFS, SMB, and CIFS interfaces for the Commvault ContentStore.

-

No need to install the Commvault data agent packages on the clients.

-

Supports multiple versions of files.

-

Windows client users can back up data to the Commvault ContentStore using the SMB and CIFS protocol.

-

Unix clients can backup and recover data using the NFS protocol.

## Solution Overview

The following components comprise an NFS ObjectStore system:

-

A CommServe server.

-

A Linux MediaAgent with the NFS ObjectStore software. The NFS ObjectStore software runs the service that provides an NFS server that interfaces with the ContentStore. A configured disk cache provides quick access to recently used data.

-

A client with Index Store installed and an Index Server configured for NFS ObjectStore in the CommCell Console. The Index Store package must be on the same machine as the Web Server.

-

A backup MediaAgent. You can install the MediaAgent on the same machine as NFS ObjectStore, or a different machine.

-

NFS clients. NFS clients are any machines that can mount an NFSv3 or NFSv4 share.

-

Windows clients. Windows clients are any Windows systems that can mount a remote share over the SMB and CIFS protocol.

Note

A minimal server install requires one Windows machine for the CommServe, and Index Store Server (with the Web Server package installed), and one Linux machine for the NFS ObjectStore software.

The table describes the requirements for each component.

|

Component

|

Requirements

|

CommServe

|

Windows

|

Index Store Server (packaged with the Web Serveror Index Gateway).

|

Windows or Linux

Web Server is not supported on Linux platforms, so the Index Gateway package must be installed along with the Index Store package.

|

NFS ObjectStore (packaged with the MediaAgent on Linux)

|

Linux

For information on disk size guidelines, see NFS ObjectStore Disk Cache Size Guidelines.

|

NFS Clients

|

Any Operating System with NFS support.

|

Windows clients

|

Any Windows systems that can mount a remote share over the SMB and CIFS protocol.

## NFS Protocol Support

You can choose the option to use versioning when you create an NFS ObjectStore client.

When you enable versioning, the software creates a new version every time the content changes.

Clients must use the NFSV4 protocol for a share that has versioning. NFSV3 clients cannot use a versioning share.

## Configuration Interfaces

You can add and manage NFS ObjectStore shares through the CommCell Console, or through a command line interface.

- Key Features
- Solution Overview
- NFS Protocol Support
- Configuration Interfaces

Loading...
