---
title: "Manage Backup and Restore in Windows Server Essentials | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-manage-backup-and-restore-in-windows-server-essentials
tier: reference
source: https://learn.microsoft.com/en-US/windows-server-essentials/manage/manage-backup-and-restore-in-windows-server-essentials
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Manage Backup and Restore in Windows Server Essentials | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-US/windows-server-essentials/manage/manage-backup-and-restore-in-windows-server-essentials (capture: 2023-02-07, via wayback).
> Cite as `web:https://learn.microsoft.com/en-US/windows-server-essentials/manage/manage-backup-and-restore-in-windows-server-essentials (Microsoft Learn — Windows Server documentation, fetched 2023-02-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/manage/Manage-Backup-and-Restore-in-Windows-Server-Essentials.md)

# Manage Backup and Restore in Windows Server Essentials

- Article
- 05/19/2022
- 2 minutes to read
-

>

Applies To: Windows Server 2016 Essentials, Windows Server 2012 R2 Essentials, Windows Server 2012 Essentials

Windows Server Essentials provides reliable ways to perform regular backups of your server and backups of your network computers. In the event of data loss, you can restore data from a successful backup on the server without restoring the entire computer. If necessary, you can perform a full system restore to your server or client computers in the network. The following table describes the different backup options available to you along with their advantages.

| Backup Feature | Description | Advantages
| Server Backup | Backs up your server running Windows Server Essentials. The data is backed up to an external USB drive.

For more information, see Manage Server Backup and Restore or repair your server. | - Can restore files and folders on your server.

- Can perform full system restore of your server.
| Client Computer Backup | Backs up your client computers in the network. The data is backed up on the server running Windows Server Essentials.

For more information, see Manage Client Backup and Restore a full system from an existing client computer backup. | - Can restore files and folders from your server.

- Can perform full system restore of your client computer.
| Microsoft Azure Backup | Performs an online backup of files or folders on your server. When you use Azure Backup to back up server data, the information is encrypted by using your passphrase before it is uploaded to a secure datacenter on the Internet.

For more information, see Manage Online Backup. | - Can restore files and folders from your server.

- With incremental backups, only changes to files are transferred to the cloud.

- Backups are stored in Microsoft Azure and are offsite, reducing the need to secure and protect onsite backup media.

## Additional References

-

Manage Windows Server Essentials

-

Use Windows Server Essentials

---

## Additional resources
