---
title: "Create a bootable USB flash drive | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-create-a-bootable-usb-flash-drive
tier: reference
source: https://learn.microsoft.com/en-us/windows-server-essentials/install/create-a-bootable-usb-flash-drive
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Create a bootable USB flash drive | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server-essentials/install/create-a-bootable-usb-flash-drive (capture: 2025-01-14, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server-essentials/install/create-a-bootable-usb-flash-drive (Microsoft Learn — Windows Server documentation, fetched 2025-01-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/install/Create-a-Bootable-USB-Flash-Drive.md)

---

#### Share via

---

# Create a bootable USB flash drive

- Article
- 08/29/2024
-

>

Applies to: Windows Server 2022 Essentials, Windows Server 2019 Essentials, Windows Server 2016 Essentials

You can create a bootable USB flash drive for deploying Windows Server Essentials. The first step is to prepare the USB flash drive by using DiskPart, which is a command-line utility. For information about DiskPart, see DiskPart Command-Line Options.

Tip

To create a bootable USB flash drive for recovering or reinstalling Windows on a PC instead of a server, see [Create a recovery drive](https://support.microsoft.com/help/4026852/windows-create-a-recovery-drive).

For additional scenarios in which you might want to create or use a bootable USB flash drive, see the following articles:

-

Restore a full system from an existing client computer backup

-

Restore or repair your server running Windows Server Essentials

## To create a bootable USB flash drive

1.

Insert a USB flash drive into a running computer.

2.

Open a Command Prompt window as an administrator.

3.

Type `diskpart`, and then select ENTER.

4.

In the new command line window that opens, determine the USB flash drive number or drive letter by typing `list disk`, and then select ENTER. The `list disk` command displays all the disks on the computer. Note the drive number or drive letter of the USB flash drive.

5.

At the command prompt, type `select disk <X>`, where X is the drive number or drive letter of the USB flash drive, and then select ENTER.

6.

Type `clean`, and then select ENTER. This command deletes all data from the USB flash drive.

7.

To create a new primary partition on the USB flash drive, type `create partition primary`, and then select ENTER.

8.

To select the partition that you just created, type `select partition 1`, and then select ENTER.

9.

To format the partition, type `format fs=ntfs quick`, and then select ENTER.

Important

If your server platform supports Unified Extensible Firmware Interface (UEFI), you should use the FAT32 format rather than NTFS. To format the partition as FAT32, type `format fs=fat32 quick`, and then select ENTER.

10.

Type `active`, and then select ENTER.

11.

Type `exit`, and then select ENTER.

12.

When you finish preparing your custom image, save it to the root folder of the USB flash drive.

## Related content

-

Getting Started with the Windows Server Essentials ADK

-

Creating and Customizing the Image

-

Additional Customizations

-

Preparing the Image for Deployment

-

Testing the Customer Experience

-

[Windows help and learning](https://windows.microsoft.com/windows/support)
