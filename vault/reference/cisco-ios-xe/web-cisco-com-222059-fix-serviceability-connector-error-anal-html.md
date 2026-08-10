---
title: "Fix Serviceability Connector Error \"Analysis Cannot Be Completed\" - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-222059-fix-serviceability-connector-error-anal-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/conferencing/webex-control-hub/222059-fix-serviceability-connector-error-anal.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Fix Serviceability Connector Error \"Analysis Cannot Be Completed\" Available Languages Download Options - PDF (147.4 KB) View with Adobe Reader on a variety of devices - ePub (235.7 KB) View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone - Mobi (Kind"
---

# Fix Serviceability Connector Error "Analysis Cannot Be Completed" - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/conferencing/webex-control-hub/222059-fix-serviceability-connector-error-anal.html (capture: 2026-04-14, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/conferencing/webex-control-hub/222059-fix-serviceability-connector-error-anal.html (Cisco support tech notes & troubleshooting docs, fetched 2026-04-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Fix Serviceability Connector Error "Analysis Cannot Be Completed"

### Available Languages

### Download Options

- PDF (147.4 KB)
View with Adobe Reader on a variety of devices
- ePub (235.7 KB)
View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone
- Mobi (Kindle) (167.1 KB)
View on Kindle device or Kindle app on multiple devices

Updated:June 13, 2024 Document ID:222059

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionProblem: "Analysis Can Not Be Completed" When Analyzing Call Logs (CCUC)Solution: Increase The Number of Signal Distribution Layer (SDL) Trace FilesHow To Calculate Current Log Time Frame CapturedHow To Calculate Maximum Number of Log Files Based on Available Diskspace (Logging Partition)Related Information

##

## Introduction

This document describes how to fix Serviceability Connector error: "Analysis can not be completed" in CCUC.

##

## Problem: "Analysis Can Not Be Completed" When Analyzing Call Logs (CCUC)

After the call logs have been collected and you click **View Analysis** in Cloud Connected Unified Connector (CCUC), the call analysis window appears and shows an error after analyzing the call logs: "Analysis can not be completed. The specificed call could not be located within the logs. There is no match for SDL files or lines containing the provided call identifier."Error Message in Control Hub Connected UC

The error means that logs were overwritten and are no longer available.

##

## Solution: Increase The Number of Signal Distribution Layer (SDL) Trace Files

The solution is to increase the number of Cisco Unified Call Manager (CUCM) SDL trace files to increase the time window coverage of the logs.

To increase the number of SDL files, complete these steps:

1. Log in to CUCM Administration and under **Navigation**, select **Cisco Unified Serviceability**.
2. Click **Trace > Configuration > Service Group: CM Services > Service: Cisco CallManager**.CUCM Trace Configuration
3. Click **Related Links: SDL Configuration**.

SDL Configuration

4. Scroll down to **Trace Output Settings > Maximum No. of Files**.

Trace Output Settings
5. Increase the number of files.
6. Click **Save**.

### How To Calculate Current Log Time Frame Captured

On the call processing nodes, capture the output of the CLI command: **file list activelog cm/trace/ccm/sdl date detail**.
The difference between the time stamp of the first and last file tells you the time frame for which logs are available and calls can be analyzed.

### How To Calculate Maximum Number of Log Files Based on Available Diskspace (Logging Partition)

Take the output of the CLI command on each call processing node: **show status**.
You can check how much more free space there is for **Disk/logging**.

Based on this, you can calculate how many more files can be written to the logging partition.

## Related Information

- [Deployment guide for Serviceability Connector](https://help.webex.com/en-us/article/iyg20c/Deployment-guide-for-Serviceability-Connector)

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 14-Jun-2024 | Initial Release

### Contributed by Cisco Engineers

- Mariana CastanedaTechnical Consulting Engineer

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Webex Control Hub
