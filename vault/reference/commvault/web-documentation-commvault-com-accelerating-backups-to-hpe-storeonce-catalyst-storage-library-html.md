---
title: "Accelerating Backups to HPE StoreOnce Catalyst Storage Library"
type: reference
domain: commvault
slug: web-documentation-commvault-com-accelerating-backups-to-hpe-storeonce-catalyst-storage-library-html
tier: reference
source: https://documentation.commvault.com/11.20/accelerating_backups_to_hpe_storeonce_catalyst_storage_library.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "When client computers are configured to back up data to a HPE Catalyst Storage Library the data is routed through the storage policy configured in the subclient from which the backup is started. Thus the data is sent to the MediaAgent first and then from the MediaAgent it is tran"
---

# Accelerating Backups to HPE StoreOnce Catalyst Storage Library

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.20/accelerating_backups_to_hpe_storeonce_catalyst_storage_library.html (capture: 2025-01-02, via wayback).
> Cite as `web:https://documentation.commvault.com/11.20/accelerating_backups_to_hpe_storeonce_catalyst_storage_library.html (Commvault product documentation, fetched 2025-01-02)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

When client computers are configured to back up data to a HPE Catalyst Storage Library the data is routed through the storage policy configured in the subclient from which the backup is started. Thus the data is sent to the MediaAgent first and then from the MediaAgent it is transmitted to the HPE Catalyst Storage library. If necessary, the client can be configured to directly send the data to the configured HPE Catalyst Storage library. This will speed-up the backup, and may be useful for roaming clients, like laptop backups.

Note

Support:

-

Storage Accelerator can be installed on 64-bit Windows and Linux clients. (All the agents supported on Windows and Linux clients is supported.) However, you can back up data directly to the cloud on all the platforms that support MediaAgent.

-

Storage Accelerator is not supported on 32-bit operating systems.

-

Storage Accelerator is not supported for Edge Endpoint offline backups.

## Before You Begin

Enable the **Auto push install storage accelerator package** parameter to automatically install the Storage Accelerator package on the clients. For more information on this parameter, see Media Management Configuration: Service Configuration.

## Procedure

1.

Configure a HPE Catalyst Storage library using an appropriate MediaAgent as described in HPE StoreOnce Catalyst Library - Configuration.

2.

Create a Storage Policy using the MediaAgent / HPE Catalyst Storage library as the data path in the storage library.

See Storage Policy - Getting Started for more information.

3.

Associate the Storage Policy with the sub client used to backup data from the client.

4.

Run a backup from the subclient.

## Result

The backup data will be sent directly to the HPE Catalyst Storage library.

- Before You Begin
- Procedure
- Result

Loading...
