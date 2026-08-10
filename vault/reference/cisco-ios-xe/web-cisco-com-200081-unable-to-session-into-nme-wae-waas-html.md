---
title: "Unable to session into NME-WAE WAAS - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-200081-unable-to-session-into-nme-wae-waas-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-appliances/200081-Unable-to-session-into-NME-WAE-WAAS.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Unable to session into NME-WAE WAAS Available Languages Download Options - PDF (22.3 KB) View with Adobe Reader on a variety of devices - ePub (70.6 KB) View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone - Mobi (Kindle) (63.6 KB) View on Kindle dev"
---

# Unable to session into NME-WAE WAAS - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-appliances/200081-Unable-to-session-into-NME-WAE-WAAS.html (capture: 2026-06-08, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/application-networking-services/wide-area-application-services-waas-appliances/200081-Unable-to-session-into-NME-WAE-WAAS.html (Cisco support tech notes & troubleshooting docs, fetched 2026-06-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Unable to session into NME-WAE WAAS

### Available Languages

### Download Options

- PDF (22.3 KB)
View with Adobe Reader on a variety of devices
- ePub (70.6 KB)
View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone
- Mobi (Kindle) (63.6 KB)
View on Kindle device or Kindle app on multiple devices

Updated:August 24, 2015 Document ID:200081

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionProblemSolutionRelated Cisco Support Community Discussions

## Introduction

This document describes a problem where authentication to a Network Module Engine (NME) appears to fail.

Trying to session into a NME-WAE-502 from the router shows a login prompt, but login with WAAS (Wide Area Application Services) credentials fails as follows (in the example the NME-WAE is in slot 1):

```
router# service-module integrated-Service-Engine 1/0 session
Trying 192.0.2.2, 2066 ... Open

User Access Verification

Username: admin
Password:

% Authentication failed

```

## Problem

If you're already entering the correct WAAS credentials, this issue could be due to authentication configuration on the router.  Observe the login banner does NOT have "Cisco Wide Area Application Services Engine Console", check if the router has AAA (Authentication, Authorization, Accounting) configured, see below sample router configuration.

```
router# show run | inc aaa
aaa new-model
aaa authentication login default group tacacs+ enable
```

In this case you first need to login using the router credentails, press <ENTER> and only then a second login prompt will be shown were you can login using the WAAS credentials.

## Solution

The login prompt shown is coming from the router, not the NME-WAE. You first need to give the router credentials, then press <ENTER> and only then the actual WAAS login prompt will appear:

```
router# service-module integrated-Service-Engine 1/0 session
Trying 192.0.2.2, 2066 ... Open

User Access Verification

Username: <-- router-username
Password: <-- router-password

<-- Hit <ENTER>

Cisco Wide Area Application Services Engine Console

Username: <-- waas-username
Password: <-- waas-password

Device is configured with a (well known) default username/password for ease
of initial configuration.This default username/password should be changed in
order to avoid unwanted access to the device.

System Initialization Finished.
WAAS#
```

At the login prompt after seeing the Cisco Wide Area Application Services Engine Console line normal WAAS credentials can be used (defaults: username: admin / password: default).

### Contributed by Cisco Engineers

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
