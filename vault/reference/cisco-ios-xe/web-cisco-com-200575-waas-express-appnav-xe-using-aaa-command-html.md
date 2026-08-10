---
title: "WAAS Express/APPNAV XE using AAA Command Authorization - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-200575-waas-express-appnav-xe-using-aaa-command-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-express/200575-WAAS-Express-APPNAV-XE-using-AAA-Command.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - WAAS Express/APPNAV XE using AAA Command Authorization Available Languages Download Options - PDF (122.3 KB) View with Adobe Reader on a variety of devices - ePub (95.3 KB) View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone - Mobi (Kindle) (188.7 K"
---

# WAAS Express/APPNAV XE using AAA Command Authorization - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-express/200575-WAAS-Express-APPNAV-XE-using-AAA-Command.html (capture: 2023-04-01, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-express/200575-WAAS-Express-APPNAV-XE-using-AAA-Command.html (Cisco support tech notes & troubleshooting docs, fetched 2023-04-01)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# WAAS Express/APPNAV XE using AAA Command Authorization

### Available Languages

### Download Options

- PDF (122.3 KB)
View with Adobe Reader on a variety of devices
- ePub (95.3 KB)
View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone
- Mobi (Kindle) (188.7 KB)
View on Kindle device or Kindle app on multiple devices

Updated:July 19, 2016 Document ID:200575

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionPrerequisitesRequirementsComponents UsedBackground InformationExample TACACs setupExample HTTPS configurationCommands run by CM on WAAS Express/APPNAV-XE via HTTPConfig Mode CLIsEXEC Mode CLIsWAASX - StatusWAASX - ConfigurationWAASX - StatisticsRegistrationAppNav-XETroubleshootOn WAAS Central Manager CLITest HTTPS access from browserDebug on WAAS Express router

## Introduction

This document provides details of configuring the Wide Area Application (WAAS) Express/APPNAV-XE using Terminal Access Controller Access Control Systems (TACACS) and Authentication, Authorization and Accounting (AAA) command authorization.

## Prerequisites

### Requirements

Cisco recommends that you have knowledge of these topics:

- Cisco WAAS
- AAA authorization
- TACACS

### Components Used

The information in this document is based on these software and hardware versions:

- WAAS 6.1.1x
- 2900 Routers
- IOS Versoin 15.2(4)M3

The information in this document was created from the devices in a specific lab environment. All of the devices used in this document started with a cleared (default) configuration. If your network is live, make sure that you understand the potential impact of any command.

## Background Information

The WAAS Central Manager requires Secure Shell (SSH) and Secure HTTPS in order to access WAAS Express and APPNAV - XE routers.

Secure Shell (SSH) is used for initial configuration/registratoin.

HTTPS is used for ongoing configuration and monitoring.

Often the combination of HTTPS and AAA configuration on the device prevents the central manager from communicating with these devices correctly.

## Example TACACs setup

```
aaa new-model
!
!
aa group server tacacs+ tacacsgroup
 server name server1
 server name server2

aaa authentication login AUTH group AAA-Servers
aaa authorization commands 1 PRIV1 group AAA-Servers
aaa authorization commands 15 PRIV15 group AAA-Servers
aaa authorization exec **AUTHLIST** group AAA-Servers
```

## Example HTTPS configuration

```
ip http server
ip http authentication aaa exec-authorization AUTHLIST
ip http authentication aaa command-authorization 1 PRIV1
ip http authentication aaa command-authorization 15 PRIV15
ip http authentication aaa login-authentication AUTH
ip http secure-server
ip http secure-trustpoint TP-self-signed-2945720990
ip http client source-interface GigabitEthernet0/0
ip http client secure-trustpoint TP-self-signed-2945720990
```

## Commands run by CM on WAAS Express/APPNAV-XE via HTTP

This is a list of the commands that the central manager needs in order to be able to run on the remote device.

### Config Mode CLIs

```
do show running-config | section crypto pki trustpoint

crypto pki export
```

### EXEC Mode CLIs

#### WAASX - Status

```
show waas token | format
show waas status | format
show waas alarms | format
show running-config | section hostname
show ip interface brief | format
show interfaces  | include line protocol | Internet address | address is | *uplex
show running-config brief | include clock timezone
show clock
show crypto pki trustpoints | include Trustpoint
show inventory
```

#### WAASX - Configuration

```
show parameter-map type waas waas_global | format
show class-map type waas | format
show policy-map type waas | format
write memory
```

#### WAASX - Statistics

```
show waas statistics peer | format
show waas statistics application | format
show waas connection brief
show waas statistics accelerator http-express | format
show waas statistics accelerator http-express https | format
show waas statistics accelerator ssl-express | format
show waas statistics class | format
show waas statistics accelerator cifs-express detail | format
```

#### Registration

```
registration
show waas status extended | format
```

#### AppNav-XE

```
show service-insertion token | format
show service-insertion status | format
show class-map type appnav | format
show ip int br | format
show service-insertion service-context | format
show service-insertion service-node-group | format
show service-insertion statistics service-node-group | format
show policy-map type appnav | format
show policy-map target service-context | format
show service-insertion config service-context | format
show service-insertion config service-node-group | format
show service-insertion config appnav-controller-group | format
show service-insertion alarms | format
show ip access-list
show vrf
show running-config | section interface
show running-config | include service-insertion swap src-ip
```

## Troubleshoot

Incorrect AAA or HTTP configuration on the end device can cause failures in registration and status update failures.

**Note**: The simplest way to test if there is an authorization issue is to setup a local WAAS user, local AAA authentication and **ip http authentication local**. If this test configuration works it means you likely have an issue with your remote user command authorization.

### On WAAS Central Manager CLI

Confirm that you can ssh from the CM CLI to the remote device.

```
#ssh <device-name>
```

enable cms debug on CM and review the **cms.log** and **waasx-audit.log** files during registration, pushing out config and statistic gathering.

```
# debug cms waasx-regis
# debug cms router-config
# debug cms stats
(config)# logging disk priority 7

# cd errorlog
**# type-tail cms.log follow
# type-tail waasx-audit.log follow**
```

Example log entries when the CM fails to push commands to WAAS-Express or AppNav-XE.

```
05/27/2016 00:14:03.760 [I] cdm(RtrSync-40)** Configuration commands failed on the device** CeConfig_2875943/USNY25W39-R02. Not Taking backup of complete device configuration.
05/27/2016 00:14:03.774 [W] cdm(RtrSync-64) 700001 Failed configuration commands are ...
05/27/2016 00:14:03.774 [W] cdm(RtrSync-64) 700001
class-map type appnav match-any HTTPS
CLI:class-map type appnav match-any HTTPS
Status:8
Output:**Command authorization failed**.
```

### Test HTTPS access from browser

You can log in to the HTTP interface.

https://<IP_ADDRESS>/level/15/exec/-/

---

---

Then type your commands into the  section.

Example of a working **show invetory** command

---

---

Example of a failing **show Inventory **command

---

---

### Debug on WAAS Express router

**#debug aaa authorization**

**Command running successfully**

```
Jul  5 07:09:19.161: AAA/AUTHOR/TAC+: (2935402750): **user=waasx**
Jul  5 07:09:19.161: AAA/AUTHOR/TAC+: (2935402750): send AV service=shell
Jul  5 07:09:19.161: AAA/AUTHOR/TAC+: (2935402750): send AV cmd=**show**
Jul  5 07:09:19.161: AAA/AUTHOR/TAC+: (2935402750): send AV cmd-arg=**vrf**
Jul  5 07:09:19.161: AAA/AUTHOR/TAC+: (2935402750): send AV cmd-arg=
Jul  5 07:09:19.365: AAA/AUTHOR (2935402750): **Post authorization status = PASS_ADD**
```

**Authorization failure**

```
Jul  5 07:08:32.485: AAA/AUTHOR/TAC+: (819547031): user=**waasx**
Jul  5 07:08:32.485: AAA/AUTHOR/TAC+: (819547031): send AV service=shell
Jul  5 07:08:32.485: AAA/AUTHOR/TAC+: (819547031): send AV cmd=**show**
Jul  5 07:08:32.485: AAA/AUTHOR/TAC+: (819547031): send AV cmd-arg=**inventory**
Jul  5 07:08:32.485: AAA/AUTHOR/TAC+: (819547031): send AV cmd-arg=
Jul  5 07:08:32.685: AAA/AUTHOR (819547031): **Post authorization status = FAIL**
```

### Contributed by Cisco Engineers

- Neil Armstrong Cisco TAC Engineer

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Wide Area Application Services (WAAS) Express
- Wide Area Application Services (WAAS) Software

© 2023 Cisco and/or its affiliates. All rights reserved.
