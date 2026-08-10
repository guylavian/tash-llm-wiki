---
title: "Active Directory Restores"
type: reference
domain: commvault
slug: web-documentation-commvault-com-active-directory-restores-html
tier: reference
source: https://documentation.commvault.com/11.16/active_directory_restores.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "You can restore the Active Directory database that is protected by an application-aware backup. After restoring the database, you can use offline mining to recover specific objects. Note Offline mining is only supported from CommCell Console. Restoring the Active Directory Databa"
---

# Active Directory Restores

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/active_directory_restores.html (capture: 2024-04-25, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/active_directory_restores.html (Commvault product documentation, fetched 2024-04-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can restore the Active Directory database that is protected by an application-aware backup. After restoring the database, you can use offline mining to recover specific objects.

Note

Offline mining is only supported from CommCell Console.

## Restoring the Active Directory Database

To restore the Active Directory database, follow the steps in Performing File System Restores. Perform an out-of-place restore operation and include the following options:

-

Locate the server with the same name as the VM that runs the Active Directory domain controller.

-

In the **Agents** area, click **File System**.

-

Under **Backup sets**, in the row for **VSA_APP_AWARE_AD_BackupSet**, click **Restore**.

-

On the **Backup content** page, select the **NTDS** component as the item to recover.

- Restoring the Active Directory Database

Loading...
