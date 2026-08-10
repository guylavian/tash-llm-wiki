---
title: "Troubleshoot Meeting Stuck in Calendar after Cancellation - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-224869-troubleshoot-meeting-stuck-in-calendar-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/conferencing/webex-meetings/224869-troubleshoot-meeting-stuck-in-calendar.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Troubleshoot Meeting Stuck in Calendar after Cancellation Available Languages Download Options - PDF (39.0 KB) View with Adobe Reader on a variety of devices Updated:September 11, 2025 Document ID:224869 Bias-Free Language The documentation set for this product strives to u"
---

# Troubleshoot Meeting Stuck in Calendar after Cancellation - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/conferencing/webex-meetings/224869-troubleshoot-meeting-stuck-in-calendar.html (capture: 2026-04-22, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/conferencing/webex-meetings/224869-troubleshoot-meeting-stuck-in-calendar.html (Cisco support tech notes & troubleshooting docs, fetched 2026-04-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Troubleshoot Meeting Stuck in Calendar after Cancellation

### Available Languages

### Download Options

- PDF (39.0 KB)
View with Adobe Reader on a variety of devices

Updated:September 11, 2025 Document ID:224869

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

IntroductionPrerequisitesRequirementsComponents UsedCauseSolutionPrevention

##

## Introduction

This document describes the issue where Webex meetings canceled on the Webex site (browser platform) persist in Microsoft Calendar.

##

## Prerequisites

-

Basic knowledge of scheduling and managing meetings in Webex.

-

Access to both Calendar and the Webex scheduling platform (Web, Desktop, or Outlook integration).

### Requirements

-

Microsoft Outlook / Google Calendar.

-

Webex account with scheduling permissions.

### Components Used

-

**Microsoft Outlook** (desktop application).

-

**Webex site (browser platform)**.

-

**Webex Desktop App** (optional).

The information in this document was created from the devices in a specific lab environment. All of the devices used in this document started with a cleared (default) configuration. If your network is live, ensure that you understand the potential impact of any command.

## Cause

This behavior occurs when a meeting is:

- Scheduled from **Outlook / Google Calendar **or the **Webex desktop app**,

- But later **canceled from the Webex site (browser platform)**.

Because Outlook does not synchronize cancellations made outside of its platform, the meeting continues to appear in the Outlook calendar.

When you attempt to delete the meeting from the Webex site, you can see a notification similar to this:

### Meeting Cancellation Window

###

###

###

## **Solution**

Cancel the meeting directly from the Calendar (Outlook) and send a cancellation to attendees.

**Cancellation Steps (if meeting persists in Outlook)**

-

Open **Outlook Calendar**.

-

Locate the canceled Webex meeting.

-

**Right-click** the meeting and select **Cancel meeting**.

-

In the window that opens, click **Send Cancellation**.

Cancellation Email

## **Prevention**

To avoid this issue in the future:

- Always cancel meetings from the same platform where they were created.
- If the meeting was scheduled in **Outlook**, cancel it in Outlook.
- If the meeting was scheduled on the **Webex site**, cancel it from the Webex site.

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 11-Sep-2025 | Initial Release

### Contributed by Cisco Engineers

- Mohammad BakirTechnical Consulting Engineer

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- WebEx Meetings
