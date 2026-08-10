---
title: "Administering the system using the GNOME desktop environment Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-33
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/administering_the_system_using_the_gnome_desktop_environment/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Note For user convenience, `bash` completion is provided as a part of the package. All these commands are native GIO clients, there is no need for the fallback FUSE daemon to be running. Their purpose is not to be dro"
---

# Administering the system using the GNOME desktop environment Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/administering_the_system_using_the_gnome_desktop_environment/index (capture: 2024-04-24, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/administering_the_system_using_the_gnome_desktop_environment/index (RHEL 9 documentation (html-single), fetched 2024-04-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge Note

For user convenience, `bash` completion is provided as a part of the package.

All these commands are native GIO clients, there is no need for the fallback FUSE daemon to be running. Their purpose is not to be drop-in replacements for POSIX commands, in fact, a very little range of switches is supported. In their basic form, these commands take an URI string as an argument instead of a local path.

**Additional resources**

- The `gio(1)` man page.

## 12.7. Sample GIO commands

The following section provides a few examples of the GIO commands usage.

**Example 12.3. List all files in the local `/tmp` directory**

```
$ gio list file:///tmp
```

**Example 12.4. List the content of a text file from a remote system**

```
$ gio cat ssh://joe@ftp.myserver.net/home/joe/todo.txt
```

**Example 12.5. Copy the previous text file to a local `/tmp` directory**

```
$ gio copy ssh://joe@ftp.myserver.net/home/joe/todo.txt /tmp/
```

**Additional resources**

- The `gio` man page.

## 12.8. Overview of GVFS metadata

The GVFS metadata storage is implemented as a set of key-and-value pairs that bind information to a particular file. Thus, there is a tool for a user or application to save small data designed for runtime information such as icon position, last-played location, position in a document, emblems, notes, and so on.

Whenever you move a file or directory, GVFS moves the metadata accordingly so that metadata stays connected to the respective file. The GVFS stores all metadata privately, so metadata is available only on the machine. However, GVFS tracks mounts and removable media as well.

Note

GVFS mounts removable media in the `/run/media/` directory.

To view and manipulate with metadata, you can use:

- the `gio info` command,
- the `gio set` command, or
- any other native GIO way of working with attributes.

**Additional resources**

- The `gio` man page.

## 12.9. Setting custom GIO metadata attribute

This procedure describes how to set a custom metadata attribute.

Notice the differences between particular `gio info` calls and data persistence after a move or rename. Note the `gio info` command output.

**Procedure**

1.

Create an empty file:

```
$ touch /tmp/myfile
```

2.

View the metadata of this file:

```
$ gio info -a 'metadata::*' /tmp/myfile
uri: file:///tmp/myfile
attributes:
```

3.

Set a string to this file:

```
$ gio set -t string /tmp/myfile 'metadata::mynote' 'Please remember to delete this file!'
```

4.

View the metadata:

```
$ gio info -a 'metadata::*' /tmp/myfile
uri: file:///tmp/myfile
attributes:
metadata::mynote: Please remember to delete this file!
```

5.

Move this file to a new location:

```
$ gio move /tmp/myfile /tmp/newfile
```

6.

View the metadata:

```
$ gio info -a 'metadata::*' /tmp/newfile
uri: file:///tmp/newfile
attributes:
metadata::mynote: Please remember to delete this file!
```

The metadata persists when you move the file using the GIO API.

**Additional resources**

- The `gio` man page.

## 12.10. Password management of GVFS mounts

Learn more about the GVFS mount authentication.

A typical GVFS mount authenticates on its activation unless the resource allows anonymous authentication or does not require any authentication at all.

In a standard GTK+ dialog, you can choose whether to store the password.

When you select the persistent storage, the password is stored in the user keyring. **GNOME Keyring** is a central place for secrets storage. The password is encrypted and automatically unlocked on desktop session start using the password provided on login. For protecting it by a different password, you can set the password at the first use.

The **Passwords and Keys** application helps to manage the stored password and **GNOME Keyring**. It allows removing individual records or changing passwords.

## 12.11. GVFS back ends

Back ends in GVFS provide access to a specific type of resource. This section provides a list of available GVFS back ends and their specifications.

Note

Some back ends are packaged separately and not installed by default. For installing additional back ends, use the `dnf` package manager.

**Table 12.1. Available back ends**

| Back end | Description
|

`admin`

|

Provides administrator access to the local file system.

|

`burn`

|

A virtual back end that burning applications use as a temporary storage for new CD, DVD, or BD medium content.

|

`cdda`

|

Exposes Audio CD through separate Waveform Audio File Format (WAV) files.

|

`computer`

|

A virtual back end consolidating active mounts and physical volumes. Acts similarly to a signpost. Previously used by **Files** for its **Computer** view.

|

`dav`, `davs`

|

A WebDAV client, including secure variant. Authentication is possible only during mount. The back end does not support later re-authentication on per-folder basis.

|

`dns-sd`

|

DNS Service Discovery: An Avahi client, used during network browsing, forms persistent URIs to discovered services.

|

`ftp`

|

A fully featured File Transfer Protocol (FTP) client. Supports passive transfers by default. Also, handles secure mode over `ftps` (explicit mode) and `ftpis` (implicit mode) schemes.

|

`gphoto2`

|

A Picture Transfer Protocol (PTP) client to access your camera attached by USB or FireWire.

|

`google`

|

Provides access to Google Drive. The Google Drive account needs to be configured in the **Online Accounts** settings.

|

`http`

|

Handles all HTTP requests. Useful for easy downloading files from web in client applications.

|

`locatest`

|

A simple testing back end that proxies the `file://` URI. The back end supports error injection.

|

`mtp`

|

A Media Transfer Protocol (MTP) back end for accessing media player and smart phone memory.

|

`network`

|

Allows you to browse Window Network and show shares discovered over Avahi.

|

`recent`

|

A back end used in the file chooser dialog to list recent files used by GNOME applications.

|

`sftp`

|

A fully-featured SSH File Transfer Protocol (SFTP) client.

|

`smb`

|

Accesses Samba and Windows shares.

|

`trash`

|

A trash back end that allows to restore deleted files.

# Chapter 13. Troubleshooting volume management in GNOME

Following are some common errors of volume management in GNOME and ways to resolve them.

## 13.1. Troubleshooting access to GVFS locations from non-GIO clients

If you have problems accessing GVFS locations from your application, it might mean that it is not native GIO client. Native GIO clients are typically all GNOME applications using GNOME libraries (`glib`, `gio`). The `gvfs-fuse` service is provided as a fallback for non-GIO clients.

**Prerequisite**

-

The `gvfs-fuse` package is installed.

```
$ dnf install gvfs-fuse
```

**Procedure**

1.

Ensure that `gvfs-fuse` is running.

```
$ ps ax | grep gvfsd-fuse
```

If `gvfs-fuse` is not running, log out and log back in. Red Hat does not recommend starting `gvfs-fuse` manually.

2.

Find the system user ID (UID) for the `/run/user/*UID*/gvfs/` path.

The `gvfsd-fuse` daemon requires a path where it can expose its services. When the `/run/user/*UID*/gvfs/` path is unavailable, `gvfsd-fuse` uses the `~/.gvfs` path.

```
$ id -u
```

3.

If `gvfsd-fuse` is still not running, start the `gvfsd-fuse` daemon:

```
$ /usr/libexec/gvfsd-fuse -f /run/user/_UID_/gvfs
```

Now, the FUSE mount is available, and you can manually browse for the path in your application.

4. Find the GVFS mounts under the `/run/user/*UID*/gvfs/` or `~/.gvfs` locations.

## 13.2. Troubleshooting an invisible connected USB disk

Under certain circumstances, when you connect a flash drive, the GNOME Desktop might not display it. If your flash drive is not visible in **Files**, but you can see it in the **Disks** application, you can attempt to set the **Show in user interface** option in **Disks**.

**Procedure**

1. Open the **Disks** application.
2. Select the disk in the side bar.
3. Below **Volumes**, Click Additional partition options (⚙) → Edit Mount Options…​.
4. Click **Show in user interface**.
5. Confirm by clicking OK.
6. If the flash drive is still not visible, you can try to physically remove the drive and try connecting it again.

## 13.3. Troubleshooting unknown or unwanted partitions listed in Files

Sometimes, you might see unknown or unwanted partitions when you plug a disk in. For example, when you plug in a flash disk, it is automatically mounted and its volumes are shown in the **Files** side bar. Some devices have a special partition with backups or help files, which you might not want to see each time you plug in the device.

**Procedure**

1. Open the **Disks** application.
2. Select the disk in the side bar.
3. Below **Volumes**, Click Additional partition options (⚙) → Edit Mount Options…​.
4. Uncheck **Show in user interface**.
5. Confirm by clicking OK.

## 13.4. Troubleshooting if a connection to the remote GVFS file system is unavailable

There are number of situations in which the client is unexpectedly and unwillingly disconnected from a virtual file system or a remote disk mount and is not reconnected automatically.

You might see the error messages in such situations. Several causes trigger such situations:

- The connection is interrupted. For example, your laptop is disconnected from the Wi-Fi.
- The user is inactive for some time and is disconnected by the server (idle timeout).
- The computer is resumed from sleep mode.

**Procedure**

1. Unmount file system.
2. Mount it again.
3. If the connection is getting disabled more often, check the settings in the **Network** panel in the GNOME **Settings**.

## 13.5. Troubleshooting a busy disk in GNOME

If you receive a notification about your disk being busy, determine the programs that are accessing the disk. Then, you can end the programs that are running. You can also use the **System Monitor** application to kill the programs forcefully.

**Prerequisites**

-

The `iotop` utility is installed:

```
# dnf install iotop
```

**Procedure**

1.

Examine the list of open files.

- Run the `lsof` command to get the list of open files.
- If `lsof` is not available, run the `ps ax` command.
- You can use **System Monitor** to display the running processes in a GUI.

2.

When you have determined the programs, terminate them using any of the following methods:

- On the command line, execute the `kill` command.
- In **System Monitor**, right-click the line with the program process name, and click **End** or **Kill** from the context menu.

**Additional resources**

- The `kill` man page.

# Chapter 14. Storing user settings over NFS

If you use GNOME on a system with NFS home directories, you must set the `keyfile` back end for the `dconf` database. Otherwise, `dconf` might not work correctly. With this configuration, `dconf` stores settings in the `~/.config/dconf-keyfile/user` file.

**Procedure**

1. Create or edit the `/etc/dconf/profile/user` file on every client.
2.

At the very beginning of the `/etc/dconf/profile/user` file, add the following line:

```
service-db:keyfile/user
```

3.

Users must log out and log back in.

`dconf` polls the `keyfile` back end to determine whether updates have been made, so settings might not be updated immediately.

# Legal Notice

Copyright © 2024 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.

###

- [Downloads](https://access.redhat.com/downloads/)
- [Subscriptions](https://access.redhat.com/management)
- [Support Cases](https://access.redhat.com/support)
- [Customer Service](https://access.redhat.com/support/customer-service)
- [Product Documentation](https://access.redhat.com/documentation)

### Help

- [Contact Customer Portal](https://access.redhat.com/support/contact/)
- [Customer Portal FAQ](https://access.redhat.com/articles/33844)
- [Log-in Assistance](https://access.redhat.com/help/login_assistance)

### Site Info

- [Trust Red Hat](https://www.redhat.com/en/trust)
- [Browser Support Policy](https://www.redhat.com/en/about/browser-support)
- [Accessibility](https://www.redhat.com/en/about/digital-accessibility)
- [Awards and Recognition](https://access.redhat.com/recognition/)
- [Colophon](https://access.redhat.com/help/colophon/)

### Related Sites

- [redhat.com](https://www.redhat.com/)
- [developers.redhat.com](http://developers.redhat.com/)
- [connect.redhat.com](https://connect.redhat.com/)
- [cloud.redhat.com](https://cloud.redhat.com/)

### Systems Status

-

### About

- [Red Hat Subscription Value](https://access.redhat.com/subscription-value)
- [About Red Hat](https://www.redhat.com/about/)
- [Red Hat Jobs](http://jobs.redhat.com)

### Red Hat legal and privacy links

- [About Red Hat](https://redhat.com/en/about/company)
- [Jobs](https://redhat.com/en/jobs)
- [Events](https://redhat.com/en/events)
- [Locations](https://redhat.com/en/about/office-locations)
- [Contact Red Hat](https://redhat.com/en/contact)
- [Red Hat Blog](https://redhat.com/en/blog)
- [Diversity, equity, and inclusion](https://redhat.com/en/about/our-culture/diversity-equity-inclusion)
- [Cool Stuff Store](https://coolstuff.redhat.com/)
- [Red Hat Summit](https://www.redhat.com/en/summit)

Copyright © 2024 Red Hat, Inc.

### Red Hat legal and privacy links

- [Privacy statement](https://redhat.com/en/about/privacy-policy)
- [Terms of use](https://redhat.com/en/about/terms-use)
- [All policies and guidelines](https://redhat.com/en/about/all-policies-guidelines)
- [Digital accessibility](https://redhat.com/en/about/digital-accessibility)
-
