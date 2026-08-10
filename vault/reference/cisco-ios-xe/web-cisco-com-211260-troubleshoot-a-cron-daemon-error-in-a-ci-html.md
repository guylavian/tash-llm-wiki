---
title: "Troubleshoot Cron Daemon Error in Cisco CloudCenter Environment - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-211260-troubleshoot-a-cron-daemon-error-in-a-ci-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/cloudcenter/211260-Troubleshoot-a-Cron-Daemon-Error-in-a-Ci.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Troubleshoot Cron Daemon Error in Cisco CloudCenter Environment Available Languages Download Options - PDF (50.8 KB) View with Adobe Reader on a variety of devices - ePub (68.0 KB) View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone - Mobi (Kindle)"
---

# Troubleshoot Cron Daemon Error in Cisco CloudCenter Environment - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/cloudcenter/211260-Troubleshoot-a-Cron-Daemon-Error-in-a-Ci.html (capture: 2026-04-15, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/cloudcenter/211260-Troubleshoot-a-Cron-Daemon-Error-in-a-Ci.html (Cisco support tech notes & troubleshooting docs, fetched 2026-04-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Troubleshoot Cron Daemon Error in Cisco CloudCenter Environment

### Available Languages

### Download Options

- PDF (50.8 KB)
View with Adobe Reader on a variety of devices
- ePub (68.0 KB)
View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone
- Mobi (Kindle) (68.5 KB)
View on Kindle device or Kindle app on multiple devices

Updated:January 13, 2018 Document ID:211260

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionPrerequisitesRequirementsComponents UsedBackground InformationKey FilesError MessageWorkAroundSolution

## Introduction

This document describes how to solve Cronjob error autoupgrade in Cisco CloudCenter (CCC).

## Prerequisites

### Requirements

Cisco recommends that you have knowledge of these topics:

- CCC
- Linux
- Virtual Machines (VM)

### Components Used

The information in this document is based on these softwares:

- CCC version 4.3
- CCC version 4.6

The information in this document was created from the devices in a specific lab environment. All of the devices used in this document started with a cleared (default) configuration. If your network is live, ensure that you understand the potential impact of any command.

## Background Information

Cron deamon executes every 20 minutes every hour inside every Virtual Machine (VM) deployed from CCC. This cron file fails because the variable used to fetch the update URL is missing from the time of the deployment. The variable **agentAutoUpgradeURL** was used in versions 4.2 and before, but it's not used anymore from 4.5 and up. This is the reason why this variable is set to null on these deployments. Every 20 minutes the error output of this cron file is recorded into **/var/spool/mail/root.**

The same script also fills **/var/log/messages** with some constant logs if jetty agent is down. Such as:

```
Nov 15 12:58:01 cliqr-centos6-base-image OSMOSIX: Is user data ready + 000
Nov 15 12:58:06 cliqr-centos6-base-image OSMOSIX: Is user data ready + 000
Nov 15 12:58:11 cliqr-centos6-base-image OSMOSIX: Is user data ready + 000

```

## Key Files

```
/etc/cron.d/agent-upgrade
```

Tells the system to run this file every 20 minutes:

```
/root/agent-auto-upgrade.sh
```

The output of this is recorded to this file every 20 minutes, quickly fills up:

```
/var/spool/mail/root
```

Which is the default directory of all mail messages of user root:

```
/usr/local/osmosix/etc/user-data
```

The file where this variable was declared on older versions, It is now set to **NULL**. Look for **agentAutoUpgradeURL**:null.

## Error Message

##

```
% Total % Received % Xferd Average Speed Time Time Time Current
Dload Upload Total Spent Left Speed
0 0 0 0 0 0 0 0 -::- -::- -::- 0
100 421 100 421 0 0 74924 0 -::- -::- -::- 84200
% Total % Received % Xferd Average Speed Time Time Time Current
Dload Upload Total Spent Left Speed
0 0 0 0 0 0 0 0 -::- -::- -::- 0curl: (6) Could not resolve host: agentAutoUpgradeURL; Unknown error
```

## WorkAround

Comment the schedule line from the file **/etc/cron.d/agent-upgrade**

```
vi /etc/cron.d/agent-upgrade

SHELL=/bin/bash
PATH=/sbin:/bin:/usr/sbin:/usr/bin
MAILTO=root
HOME=/root
#18,38,58 * * * * root source /root/agent-auto-upgrade.sh && upgrade

```

## Solution

This is planned to be fixed on version 4.8.0

### Contributed by Cisco Engineers

- Jose SolisCisco TAC Engineer
- Elvis OurfaliCisco TAC Engineer

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- CloudCenter
