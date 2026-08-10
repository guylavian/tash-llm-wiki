---
title: "Troubleshooting Certificate Expiry alert of Smart Call Home Certificate on Collaboration Products - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-215210-troubleshooting-certficate-exipry-alert-html
tier: reference
source: http://www.cisco.com/c/en/us/support/docs/cloud-systems-management/smart-call-home/215210-troubleshooting-certficate-exipry-alert.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Troubleshooting Certificate Expiry alert of Smart Call Home Certificate on Collaboration Products Available Languages Download Options - PDF (3.2 MB) View with Adobe Reader on a variety of devices - ePub (3.4 MB) View in various apps on iPhone, iPad, Android, Sony Reader, o"
---

# Troubleshooting Certificate Expiry alert of Smart Call Home Certificate on Collaboration Products - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://www.cisco.com/c/en/us/support/docs/cloud-systems-management/smart-call-home/215210-troubleshooting-certficate-exipry-alert.html (capture: 2023-01-19, via wayback).
> Cite as `web:http://www.cisco.com/c/en/us/support/docs/cloud-systems-management/smart-call-home/215210-troubleshooting-certficate-exipry-alert.html (Cisco support tech notes & troubleshooting docs, fetched 2023-01-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Troubleshooting Certificate Expiry alert of Smart Call Home Certificate on Collaboration Products

### Available Languages

### Download Options

- PDF (3.2 MB)
View with Adobe Reader on a variety of devices
- ePub (3.4 MB)
View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone
- Mobi (Kindle) (1.2 MB)
View on Kindle device or Kindle app on multiple devices

Updated:February 13, 2020 Document ID:215210

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionPrerequisitesRequirementsComponents UsedBackground InformationProblemSolutionWorkaround for 11.0(1) and higher versionsFor all other versionsSmart Call Home Certificates Renewal ProcedureFor Cisco Prime License ManagerFor Prime License Manager 10.5For Prime License Manager 11.5

##

## Introduction

This document describes the solutions for Certificate Expiry alert of Verisign certificate(VeriSign_Class_3_Secure_Server_CA_-_G3.der) provided for Smart Call Home which is set to expire on Feb 2020 in the following Cisco Unified Collaboration Products that are covered in this document.

| Cisco Unified Communications Manager (UCM)
| Cisco Unified Communications Manager Session Management Edition
| Cisco IM and Presence Service (CUPS)
| Cisco Unity Connection
| Cisco Finesse
| Cisco SocialMiner
| Cisco MediaSense
| Cisco Unified Contact Center Express
|

Cisco Unified Intelligence Center (CUIC)

| Cisco Virtualized Voice Browser
| Cisco Prime License Manager

## Prerequisites

### Requirements

There are no specific requirements for this document.

##

### Components Used

The information in this document was created from the devices in a specific lab environment. All of the devices used in this document started with a cleared (default) configuration. If your network is live, make sure that you understand the potential impact of any command.

### Background Information

Smart Call Home is an automated support capability that monitors Cisco devices on your network. The Call Home feature allows you to communicate and send the diagnostic alerts, inventory, and other messages to the Smart Call Home backend server.

Use this section to verify if Smart Call Home is enabled

Step 1. From the Cisco Unified Serviceability page, choose CallHome > Configuration.

Step 2. Check if the Call Home field is set to Disabled or Enabled

## Problem

The VeriSign certificate(VeriSign_Class_3_Secure_Server_CA_-_G3.der) provided by default as tomcat-trust certificate for Smart Call Home on Cisco Unified Collaboration Products is set to expire on Feb 2020. The following expiration alert may be seen below:

```
%UC_CERT-4-CertValidLessThanMonth: %[Message=Certificate expiration Notification.
Certificate name:**VeriSign_Class_3_Secure_Server_CA_-_G3.der**
Unit:tomcat-trust Type:own-cert ]
[AppID=Cisco Certificate Monitor][ClusterID=][NodeID=UCM-PUB.ciscolab.com]

```

##

## Solution

This issue is documented by Cisco bug ID [CSCvs64158](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCvs64158) .

### Workaround for 11.0(1) and higher versions

We need to perform below steps to Delete the expired certificate (VeriSign_Class_3_Secure_Server_CA_-_G3.der)

Step 1. Browse to the Cisco Unified OS Administration GUI on the Publisher and Click on **Security** > **Certificate Management**

Step 2. Find Certificate List where Common Name contains VeriSign

Step 3. Click on **VeriSign_Class_3_Secure_Server_CA_-_G3** and you will see the pop-up window highlighting the details of the certificate

Step 4. Click on **Delete** button and warning prompted Click **OK**. The certificate should be deleted from all nodes in the cluster.

###

### For all other versions

We need to perform below steps before we delete the certificate

Step 1. Navigate to **Cisco Unified Serviceability** > **Tools** > **Control Center - Network Services**

Step 2. Stop **Cisco Certificate Change Notification** on all node in the cluster

Step 3. Incase of IM and Presence Server Stop **Platform Administration Web Services** and **Cisco Intercluster Sync Agent**

Step 4. Delete the certificate on all the nodes including IM and Presence as described in Section *Workaround for 11.0(1) and higher *in this document

Step 5. Start the service which were stopped in Step 2. and Step 3.

**Note**: If you delete the certificate and you do an upgrade prior to 7 Feb 2020, the certificate will reappear after the upgrade and which has to be removed again. Any upgrades after 7 Feb 2020 will not re-add the certificate

### Smart Call Home Certificates Renewal Procedure

If Smart Call Home is disabled, no further action is required after deleting the certificate. If Smart Call Home is enabled, follow the steps

Step 1. Copy the certificate content from [UCM Administration Guide](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/admin/12_5_1SU1/adminGd/cucm_b_administration-guide-1251SU1/cucm_b_test-adminguide_chapter_010101.html) Section *Information for Smart Call Home Certificates*

**Note**: Same certificate is valid for 10.5 and higher version

Step 2. Upload the .pem file as tomcat-trust in Cisco Unified OS Administration GUI **Certificate Management** Page per the screenshot

Step 3. Verify **QuoVadis_Root_CA_2** is listed as tomcat-trust by finding Certificate where Common Name contains QuoVadis

###

### For Cisco Prime License Manager

#### For Prime License Manager 10.5

The expired certificate (VeriSign_Class_3_Secure_Server_CA_-_G3) can be deleted from system by applying this COP file ([ciscocm.plm-CSCvs64158_remove_sch_cert_C0050-1.k3.cop.sgn)](https://software.cisco.com/download/redirect?i=!y&mdfid=286265616&softwareid=282204704&release=COP-Files&os=&beta=n). Please review the Readme file for installation instructions.

#### For Prime License Manager 11.5

The expired certificate (VeriSign_Class_3_Secure_Server_CA_-_G3) can be deleted from system by applying this COP file ([ciscocm.plm-CSCvs64158_remove_sch_cert_C0050-1.k3.cop.sgn](https://software.cisco.com/download/redirect?i=!y&mdfid=286308839&softwareid=282204704&release=COP-Files&os=&beta=n)). Please review the Readme file for installation instructions.

### Contributed by Cisco Engineers

- Mohammed Noorulla Khan

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Prime License Manager
- Smart Call Home
- Unified Communications Manager (CallManager)

© 2023 Cisco and/or its affiliates. All rights reserved.
