---
title: "Attachment Cleaning (Threat Extraction)"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-attachment-cleaning-workflow-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/attachment-cleaning-workflow.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Attachment Cleaning (Threat Extraction) Attachment Cleaning (Threat Extraction) is a Content Disarm and Reconstruction (CDR) engine that serves as an additional lay"
---

# Attachment Cleaning (Threat Extraction)

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/attachment-cleaning-workflow.htm (capture: 2026-02-18, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Email-Protection/Configure-Email-Policy/attachment-cleaning-workflow.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-02-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Attachment Cleaning (Threat Extraction)

Attachment Cleaning (Threat Extraction) is a Content Disarm and Reconstruction (CDR) engine that serves as an additional layer of security for email attachments on top of the Anti-Malware engine.

After the Anti-Malware security engine determines an attachment is not malicious, Attachment Cleaning (Threat Extraction) delivers a secure version of the attachment to the end user, removing hyperlinks behind text, macros, and other active content that may contain malware.

Administrators can allow end-users to retrieve the original version of the attachment. This action does not require the help desk's intervention. To configure the attachment cleaning workflow, see Configuring Attachment Cleaning (Threat Extraction).

## File Sanitization Modes

Attachment Cleaning (Threat Extraction) can create a safe version of an email attachment in these ways:

-

- removes macros, embedded objects, and any active content from the attachment while maintaining the file type.

For example, if a DOC file is cleaned, the end user will get a modified DOC file.

-

- the file is converted into PDF format, regardless of its original file type, ensuring no active content can ever be a part of it.

For example, if a DOC file is converted, the end user will get the file in PDF format.

|

|

Notes:

-

While the option is considered to be secure, it has an impact on user experience and productivity. Unless there are strict regulatory or organizational policy requirements, we recommend using the option to deliver only PDF files.

-

The option is available only for attachment cleaning in emails.

## Configuring Attachment Cleaning (Threat Extraction)

To configure Attachment Cleaning (Threat Extraction) for Office 365 Mail or Gmail:

1.

Click on the left panel of the Infinity Portal.

2.

Open a threat detection policy for Office 365 Mail or Gmail if available, and continue from step 6.

or

Click .

3.

In the drop-down list, select the SaaS application (Office 365 Mail or Gmail).

4.

In the drop-down list, select and click .

5.

Select the protection mode.

6.

Scroll down to section and select the checkbox.

7.

In the field, select the option required.

-

To clean all the file types, select .

Note - When this option is selected, the option is disabled.

-

To clean only some file types, select and enter the required file types.

For the supported file types, see Supported file types for Attachment Cleaning (Threat Extraction)

-

To exclude some file types from cleaning, select and enter the required file types.

-

To stop cleaning the files, select .

8.

In the field, select the option required.

-

To convert all the file types, select .

Note - When this option is selected, the option is disabled.

-

To convert only some file types, select and enter the required file types.

For the supported file types, see Supported file types for Attachment Cleaning (Threat Extraction)

-

To exclude some file types from converting, select and enter the required file types.

-

To stop converting the files, select .

9.

In the field, select the workflow. See Attachment Cleaning (Threat Extraction) Workflows.

10.

Click .

To configure File Cleaning (Threat Extraction) for Office 365 OneDrive or Office 365 SharePoint, see File Cleaning (Threat Extraction) for Office 365 OneDrive and Office 365 SharePoint.

### Clean Attachments

Threat Extraction cleans an attachment and executes the configured workflow when these conditions are met:

-

The attachment is of a supported file type.

-

The attachment contains one of the supported active parts for removal.

-

The attachment is not detected as malicious (if malicious, the Anti-Malware workflow will take effect).

In addition, Threat Extraction excludes an attachment from cleaning when these conditions are met:

1.

Other attachments in the same email are password-protected.

2.

The workflow for password-protected attachments is configured as .

When an attachment is not cleaned, its original version is included in the email sent to the end user, and no restoration is required by the user.

|

|

Note - For standard email security actions like removing potentially risky attachments. To help maintain the integrity of digitally signed messages, Harmony Email & Collaboration offers the ability to avoid security modifications for S/MIME-signed emails. See Support for S/MIME-Signed Emails.

## Attachment Cleaning (Threat Extraction) Workflows

The administrators can select any of these workflows for attachment cleaning in emails.

|

Workflow

|

Description

|

User is allowed to request a restore for any attachment (admin must approve)

|

The use is allowed to request for restoring the original attachments. The attachments are restored only after the admin approves.

|

User is allowed to restore benign attachments only

|

The user can request to restore the attachments. If the attachments are benign, they are restored immediately.

|

User is allowed to restore any attachment

|

The user can request to restore the attachments and they are restored immediately.

## Supported file types for Attachment Cleaning (Threat Extraction)

|

File Type

|

File Extensions

|

Adobe FDF

|

FDF

|

Adobe PDF (all versions)

|

PDF

|

Microsoft Excel 2007 and later

|

XLSX, XLSB, XLSM, XLTX, XLTM, XLAM

|

Microsoft Excel 2007 Binary

|

XLSB

|

Microsoft Excel 97 - 2003

|

XLS

|

Microsoft PowerPoint 2007 and later

|

PPTX, PPTM, POTX, POTM, PPAM, PPSX, PPSM

|

Microsoft PowerPoint 97 - 2003

|

PPT, PPS, POT, PPA

|

Microsoft Word 2007 and later

|

DOCX, DOCM, DOTX, DOTM

|

Microsoft Word 97 - 2003

|

DOC, DOT

### Original Attachments vs Cleaned Attachments

In the Attachment Cleaning process, some components of the attachment are removed or disabled.

By default, these components of the attachment are cleaned and depending on the file type being cleaned, specific components of the attachment may be removed as shown in this table:

|

Code

|

File Type

|

Description

|

1018

|

All supported file types

|

Query to remote database

|

1019

|

All supported file types

|

Files and objects embedded in the documents

|

1021

|

All supported file types

|

Stored data for fast document saving

|

1026

|

All supported file types

|

Microsoft Office macros and PDF JavaScript code

|

1034

|

All supported file types

|

Links to network or local file paths

|

1137

|

PDF

|

Open other PDF files

|

1139

|

PDF

|

PDF launch action

|

1141

|

PDF

|

Open Uniform Resource Identifier (URI) resources

|

1142

|

PDF

|

Play sound objects

|

1143

|

PDF

|

Play movie files

|

1150

|

PDF

|

Execute JavaScript code

|

1151

|

PDF

|

Submit data to remote locations

To configure Harmony Email & Collaboration to clean additional part of attachments which are not cleaned by default, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

|

Code

|

File Type

|

File Part

|

500

|

All supported file types

|

Images embedded in documents

|

1017

|

All supported file types

|

Custom document properties

|

1025

|

All supported file types

|

Links to files that are reviewed by another application

|

1036

|

All supported file types

|

Statistic document properties

|

1037

|

All supported file types

|

Summary document properties

|

1178

|

PDF

|

Embedded 3D Artwork

## Viewing Emails with Cleaned Attachments

You can view these details in the page.

-

Emails with attachments, where the links in the attachments were replaced. See Click-Time Protection.

-

Emails with attachments that were cleaned. See Attachment Cleaning (Threat Extraction).

|

|

Note - The page does not show emails where links in the email body were replaced.

#### Sending the Unmodified Emails to End Users

To send the original email to the end-user, do one of these.

-

From the page.

1.

Go to > .

2.

To send a original email, click the icon for the email from the last column of the request table and select .

3.

To send multiple emails at a time, select the emails and click from the top-right corner of the page.

4.

Click .

-

From the Email profile page.

1.

Open the email profile page.

2.

In the section, click for .

3.

Click .

## Attachment Cleaning (Threat Extraction) - End-User Experience

If a policy is configured to clean the files and when a file is sent in an email, you will receive the email with a cleaned file. By default, the cleaned file will have mentioned before the file name.

If a policy is configured to convert the files and when a file is sent in an email, you will receive the email with a converted PDF file. By default, the converted PDF file will have mentioned before the file name.

To request to restore the original email by the end-user:

1.

Click the link below the attachment in the email.

2.

If prompted, enter the reason for restoring the attachment, and click .

|

|

Note - This screen appears only when the is configured such that the administrator must approve to restore the original attachment.

After you submit, the administrator receives the request.

After the administrator approves the request, the system delivers the original email to the user's mailbox.

3.

If the is configured such that it does not require administrator's approval to restore the attachment, the original email is delivered to the user immediately.

For more information on who receives the restored emails, see Who Receives the Emails Restored from Quarantine.

17 February 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
