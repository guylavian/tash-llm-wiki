---
title: "Linux Software Repository for Microsoft Products | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-linux-package-repository-for-microsoft-software
tier: reference
source: http://learn.microsoft.com/en-us/windows-server/administration/linux-package-repository-for-microsoft-software
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Linux Software Repository for Microsoft Products | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://learn.microsoft.com/en-us/windows-server/administration/linux-package-repository-for-microsoft-software (capture: 2023-01-13, via wayback).
> Cite as `web:http://learn.microsoft.com/en-us/windows-server/administration/linux-package-repository-for-microsoft-software (Microsoft Learn — Windows Server documentation, fetched 2023-01-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/Linux-Package-Repository-for-Microsoft-Software.md)

# Linux Software Repository for Microsoft Products

- Article
- 05/19/2022
- 2 minutes to read
-

## Overview

Microsoft builds and supports a variety of software products for Linux systems and makes them available via standard APT and YUM package repositories. This document describes how to configure the repository on your Linux system, so that you can then install/upgrade Microsoft's Linux software using your distribution's standard package management tools.

Microsoft's Linux Software Repository is comprised of multiple sub-repositories:

-

prod – The Production sub-repository is designated for packages intended for use in production. These packages are commercially supported by Microsoft under the terms of the applicable support agreement or program that you have with Microsoft.

-

mssql-server - These repositories contain packages for Microsoft SQL Server on Linux - See also: SQL Server on Linux.

Note

Packages in the Linux software repositories are subject to the license terms located in the packages. Please read the license terms prior to using the package. Your installation and use of the package constitutes your acceptance of these terms. If you do not agree with the license terms, do not use the package.

## Configuring the repositories

Repositories can be configured automatically by installing the Linux package that applies to your Linux distribution and version. The package will install the repository configuration, along with the GPG public key used by tools such as apt, yum, or zypper to validate the signed packages and/or repository metadata.

Note that not all supported distributions are listed here. See the current supported package repositories at [https://packages.microsoft.com/](https://packages.microsoft.com/) and the instructions for manual configuration below.

### Debian

- Debian 10 (Buster)

`curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo apt-key add -`

`sudo apt-add-repository https://packages.microsoft.com/debian/10/prod`

`sudo apt-get update`

### Enterprise Linux (RHEL and variants)

-

Enterprise Linux 6 (EL6)

`sudo rpm -Uvh https://packages.microsoft.com/config/rhel/6/packages-microsoft-prod.rpm`

-

Enterprise Linux 7 (EL7)

`sudo rpm -Uvh https://packages.microsoft.com/config/rhel/7/packages-microsoft-prod.rpm`

-

Enterprise Linux 8 (EL8)

`sudo rpm -Uvh https://packages.microsoft.com/config/rhel/8/packages-microsoft-prod.rpm`

### SUSE

-

SUSE Linux Enterprise Server 12

`sudo rpm -Uvh https://packages.microsoft.com/config/sles/12/packages-microsoft-prod.rpm`

-

SUSE Linux Enterprise Server 15

`sudo rpm -Uvh https://packages.microsoft.com/config/sles/15/packages-microsoft-prod.rpm`

### Ubuntu

-

Ubuntu 16.04 (Xenial)

`curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo apt-key add -`

`sudo apt-add-repository https://packages.microsoft.com/ubuntu/16.04/prod`

`sudo apt-get update`

-

Ubuntu 18.04 (Bionic)

`curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo apt-key add -`

`sudo apt-add-repository https://packages.microsoft.com/ubuntu/18.04/prod`

`sudo apt-get update`

-

Ubuntu 20.04 (Focal)

`curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo tee /etc/apt/trusted.gpg.d/microsoft.asc`

`sudo apt-add-repository https://packages.microsoft.com/ubuntu/20.04/prod`

`sudo apt-get update`

## Manual Configuration

The repository configuration files are available from [packages.microsoft.com/config](https://packages.microsoft.com/config/). The name and location of these files can be located using the following URI naming convention:

`https://packages.microsoft.com/config/<Distribution>/<Version>/prod.(repo|list)`

### Package and Repository Signing Key

- Microsoft's GPG public key may be downloaded here: [https://packages.microsoft.com/keys/microsoft.asc](https://packages.microsoft.com/keys/microsoft.asc)
- Public Key ID: Microsoft (Release signing) gpgsecurity@microsoft.com
- Public Key Fingerprint: `BC52 8686 B50D 79E3 39D3 721C EB3E 94AD BE12 29CF`

### Examples

- RHEL/CentOS 7

```
# Install repository configuration
curl -sSL https://packages.microsoft.com/config/rhel/7/prod.repo | sudo tee /etc/yum.repos.d/microsoft-prod.repo

# Install Microsoft's GPG public key
curl -sSL https://packages.microsoft.com/keys/microsoft.asc > ./microsoft.asc
sudo rpm --import ./microsoft.asc

```

- Ubuntu 20.04

```
# Install repository configuration
curl -sSL https://packages.microsoft.com/config/ubuntu/20.04/prod.list | sudo tee /etc/apt/sources.list.d/microsoft-prod.list

# Install Microsoft GPG public key
curl -sSL https://packages.microsoft.com/keys/microsoft.asc | sudo tee /etc/apt/trusted.gpg.d/microsoft.asc

# Update package index files
sudo apt-get update

```

## See Also

- Frequently Asked Questions about Windows Subsystem for Linux
- How do I uninstall a WSL Distribution?
- Windows Subsystem for Linux Installation Guide for Windows 10
- Windows Subsystem for Linux Documentation

## Feedback

Submit and view feedback for

[This product](https://techcommunity.microsoft.com/t5/windows-server/ct-p/Windows-Server) This page [View all page feedback](https://github.com/MicrosoftDocs/windowsserverdocs/issues)

---

## Additional resources
