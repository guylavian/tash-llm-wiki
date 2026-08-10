---
title: "SIEM / SOAR Integration"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-siem-htm-tocpath-managing-20security-20events-7csiem-20integration-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/SIEM.htm?TocPath=Managing%20Security%20Events%7CSIEM%20Integration%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x SIEM / SOAR Integration Email Security allows to integrate with multiple Security Information and Event Management (SIEM) platforms and Cortex XSOAR by Palo Alto Ne"
---

# SIEM / SOAR Integration

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/SIEM.htm?TocPath=Managing%20Security%20Events%7CSIEM%20Integration%7C_____0 (capture: 2026-04-17, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Managing-Security-Events/SIEM.htm?TocPath=Managing%20Security%20Events%7CSIEM%20Integration%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-04-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# SIEM / SOAR Integration

Email Security allows to integrate with multiple Security Information and Event Management (SIEM) platforms and Cortex XSOAR by Palo Alto Networks.

Encryption - For SIEM, unless configured otherwise, all events are forwarded over HTTPS.

## Source IP Address

Email Security can be deployed in one of several geographic regions. The security events get forwarded from a unique static IP for each region.

The static IP address for different regions:

-

Australia - `52.63.125.59`

-

Canada - `35.182.23.24`

-

Europe - `54.247.106.52`

-

India - `15.207.123.24`

-

United Arab Emirates - `51.112.39.93`

-

United Kingdom - `3.9.211.100`

-

United States - `34.192.247.192`

## Configuring SIEM Integration

To configure SIEM integration from the Check Point Portal:

1.

Click > .

2.

Click for .

3.

Select the required method and enter the relevant details.

Supported Transport methods
|

Transport Method

|

Required Fields

|

Splunk HTTP Event Collector (HEC)

|

HTTP Event Collector Host / URI

|

HTTP Event Collector Token

|

(Optional) To use Indexer acknowledgment, select the checkbox and enter the Channel ID.

|

(Optional) To use Splunk Index, select the checkbox and enter the Splunk index name.

|

HTTP Collector

|

HTTP Collector URL (HTTP/HTTPS)

For example, *https://myconnector.mycompany.com*

|

AWS S3

|

AWS IAM Role ARN

|

AWS S3 Bucket Name

|

AWS S3 Bucket Region

|

AWS S3 Bucket Directory Path

|

(Optional) To use External ID, select the checkbox and enter the External ID.

|

AWS SQS

|

AWS SQS Queue URL

|

Azure Log Workspace

|

Azure Log Workspace ID

|

Azure Log Workspace Shared Key

|

TCP

|

TCP Host

|

TCP Port

|

Google Chronicle

|

Customer ID - Unique identifier (UUID) corresponding to your Chronicle instance.

|

Account Region - Region where your Chronicle instance is created.

|

Credentials JSON - Google Service Account credentials.

|

|

Note - If the Credentials JSON is not available, contact Google support.

|

Ingestion API - Google Chronicle Ingestion API type

-

Unified Data Model (UDM) event

-

Unstructured log

|

Crowdstrike NG-SIEM

|

CrowdStrike Event Collector Host / URL

|

Bearer Token

4.

Select the required log .

-

JSON (Splunk HEC/CIM compatible)

-

JSON (CIM compatible)

-

JSON

-

JSON Flat (dot notation)

-

JSON (Rapid7, <8k characters)

-

JSON (Elastic ECS compatible)

-

JSON (Crowdstrike ECS compatible)

-

JSON (Google UDM compatible)

-

Syslog (See Forwarding Logs in Syslog Format)

-

Google Chronicle Unstructured logs

5.

(Optional) If you need to add custom fields to every event forwarded from Email Security to your SIEM platform:

1.

Select the checkbox.

2.

Enter the required .

3.

Enter the required .

|

|

Note - You can add only up to five custom fields.

6.

Click .

|

|

Note - After you configured the SIEM integration, Email Security starts sending logs. You have to configure your SIEM platform to receive Email Security logs.

### Forwarding Logs in Syslog Format

-

Syslog messages are RFC 5424 compliant.

-

If you need to limit the syslog message size, select the checkbox, and under , enter the message limit in bytes.

-

If you need to add authentication token to all the syslog messages, enter the token under .

-

You can configure TLS when using TCP transport. To define the certificate, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

-

Supported certificate types:

-

CA certificate:

-

Use the CA certificate for our servers to validate the remote server that forwards events.

-

Ensure the certificate includes all necessary components: Root CA, Intermediate Certificates, and Server Certificate, all in .pem format.

-

List the certificates in the following order: Server Certificate, Intermediate Certificates, Root CA.

-

The Common Name (CN) of the server certificate must match the domain or IP address specified in the SIEM configuration.

-

Client certificate:

-

Use the Client certificate when the remote server needs to validate the client (our SIEM server) for TLS.

-

The certificate must be in .pem format and include two parts: the client certificate and the unencrypted private key.

## Supported Security Events for SIEM

Email Security supports to send these security events to the integrated SIEM platforms.

-

Phishing

-

Suspected Phishing

-

User Reported Phishing

-

Malware

-

Suspected Malware

-

Malicious URL

-

Malicious URL Click

-

DLP

-

Anomaly

-

Shadow IT

-

Spam

|

|

Notes:

-

Email Security generates logs for each one of these security events.

-

Email Security does not add sensitive data to the DLP SIEM logs.

-

ERM security events are sent to the SIEM. After activating the ERM feature, the system displays leaked credentials from the past six months but do not generate security events. Only credentials detected after enabling ERM or starting a POC generate security events of the Anomaly type.

-

To export system audit logs directly to SIEM platforms, use Email Security's public APIs. See Retrieving System (Audit) Logs.

## SIEM Integration Field Mapping Reference

This table provides a comprehensive reference for fields that can be mapped during SIEM integrations. Each entry includes the field name and its corresponding description, enabling accurate alignment of data between your security tools and the SIEM platform.

|

Field Name

|

Description

| Event Time | Timestamp when the event occurs.
| Event ID | Unique identifier of the event.
| Entity Type | Type of the entity (for example, security_event).
| Event Subtype | Subtype of the event (for example , shadow_it).
| Customer Domain | Domain of the affected organization.
|

Customer Region

| Region of the customer.
|

OEM

|

Security OEM vendor (for example, Check Point).

|

SaaS Product

|

SaaS product involved (for example, Google Mail, Office 365 Mail).

|

Severity

|

Severity level of the event.

|

Current State

|

Current processing state of the event (for example, new, remediated).

|

Event Category

|

Category of the event (for example, shadow_it).

|

Description

|

Description related to the event.

|

Confidence Level

|

Confidence score assigned to the event.

|

Confidence Indicator

|

Indicator used for confidence assessment.

|

Sender Address

|

Email address of the sender.

|

Matched Security Tool

|

Security engine or tool that detected the issue.

|

Policy Rule ID

|

ID of the policy rule that triggered the event.

|

User Email

|

Email address of the affected user.

|

User Department

|

Department of the affected user.

|

User Title

|

Title or role of the affected user.

|

User Full Name

|

Full name of the affected user.

|

Subject

|

Subject of the suspicious email.

|

Malicious URL

|

The malicious URL that the user clicked.

|

|

Note - Applicable for Malicious URL proceed events.

|

Clicking IP

|

IP address from which the user accesses the malicious URL.

|

|

Note - Applicable for Malicious URL proceed events.

|

User Agent

|

The user agent string of the device used to access the malicious URL.

|

|

Note - Applicable for Malicious URL proceed events.

|

Attachment Name

|

Name of the file detected as malicious.

|

|

Note - Applicable for Malware, User reported phishing, and Threat extraction events.

|

Attachment MD5

|

MD5 hash of the malicious attachment.

|

|

Note - Applicable for Malware, User reported phishing, and Threat extraction events.

|

Verdict

|

Security tool verdict for the attachment.

|

|

Note - Applicable for Malware events.

|

AV Verdict

|

Final verdict from AV engine.

|

|

Note - Applicable for Suspected malware events.

|

Detection Reasons

|

Reasons the system detects the issue (for example, text obfuscation, link patterns and more).

|

|

Note - Applicable for Graymail, Phishing, Spam, Suspected phishing events.

|

Application Domain

|

Domain of the detected application.

|

|

Note - Applicable for Shadow it events.

|

App Category

|

Category of the application (for example, Collaboration, HR Software, Search Engine, Financial, Transcription, Software Source Control, Online Data Storage, Graphic Design, Application Development, Remote Access, Event Management ,File Transfer, Single Sign On, Social Network, Project Management, CRM, Scheduling, Expense Reports, Electronic Signature, Construction Software, Password Keeper, Cloud Computing, Time Tracking).

|

|

Note - Applicable for Shadow it events.

|

App Display Name

|

User-friendly display name of the application.

|

|

Note - Applicable for Shadow it events.

|

App Risk Level

|

Risk level assigned to the application.

|

|

Note - Applicable for Shadow it events.

## Forwarding Events to AWS S3

### Configuring AWS S3 to Receive Email Security Logs

1.

Go to AWS IAM: [https://console.aws.amazon.com/iam/home#/home](https://console.aws.amazon.com/iam/home#/home).

2. Create a new user.

To create a new user:

1.

Click on .

2.

Select a user name, enable as and click .

3.

Click or select the group if already created.

4.

Click or select the policy if already created.

5.

On the new tab, click and copy this over.

Copy

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::YOUR_S3_BUCKET"
      ]
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:GetObjectAcl",
        "s3:PutObject"
      ],
      "Resource": [
        "arn:aws:s3:::YOUR_S3_BUCKET/THE_LOG_FOLDER_IF_ANY/*"
      ]
    }
  ]
}
```

6.

Click on and select the policy you just created.

7.

Enter the required name to the policy and click .

8.

After the policy is created, go back to the previous tab and click .

9.

On the next screen, select the policy name you created and click .

10.

Go back to the screen and confirm that the group you created is selected and then click .

11. Add the necessary Tags (in accordance with your environment directives) and click .
12.

Confirm all the configurations and click .

Note - Download the CSV file or copy the Access Key and Secret access key to a safe location. This information won’t be available again.

13. Click .

3.

Click .

4.

Select .

5.

Insert the 12 digit number of the user created in step 2 and click .

- To find the 12 digit number, open the user on another screen.

6.

Select the policy created and click .

7.

Add the necessary Tags (in accordance with your environment directives), select a role name and click .

8.

Search for the role you created and click on its name.

9.

Select and click .

10.

Copy the following JSON code and click .

Copy

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::731485868276:user/checkpoint-s3-log-uploader"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "checkpoint-s3-logs"
        }
      }
    }
  ]
}
```

11.

Copy the .

Note - This is used while configuring SIEM Integration in the Email Security.

12.

Log in to Email Security and complete SIEM integration. For more details, see Configuring SIEM Integration.

- After this integration, Email Security starts sending the logs to the AWS S3 bucket. You have to configure your SIEM platform to receive logs from the AWS S3 bucket.

### Configuring AWS S3 to Send Email Security Logs to Splunk

1.

Go to AWS IAM: [https://console.aws.amazon.com/iam/home#/home](https://console.aws.amazon.com/iam/home#/home).

Note - To limit Email Security’s access to your AWS S3 bucket, you have to create a new user, group, policy, and role to use.

2. Create a new user.

To create a new user:

1.

Click .

2.

Select a name, enable , and click .

3.

Click or select the group if already created.

4.

On the new tab, click and copy this over.

Copy

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:GetObject",
        "s3:ListAllMyBuckets",
        "s3:GetBucketLocation",
        "kms:Decrypt"
      ],
      "Resource": "*"
    }
  ]
}
```

5.

Click , select the policy name and click .

6.

Go back to the previous tab and click .

7.

Select the policy created, give a group name and click .

8.

Go back to the screen, confirm that the group you just created is selected and click .

9.

Add the necessary Tags (in accordance with your environment directives) and click .

10.

Confirm all the configurations and click .

Note - Download the CSV file or copy the Access Key and Secret access key to a safe location. This information won’t be available again.

11.

Click .

3.

Click .

4.

Select .

5.

Insert the 12 digit number of your account and click .

Note - To find the 12 digit number, open the user on another screen.

6.

Select the policy created, and click .

7.

Add the necessary Tags (in accordance with your environment directives) and click on .

8.

Select a role name and click .

9.

Search for the role you created and click on its name.

10.

Copy the .

11.

Open Splunk and install the , if not already installed.

12.

Open .

13.

Click and enter the Key ID and Secret Key generated when the user was created and click .

14.

Click and enter the .

15.

Click .

16.

Select a name for the Input, the AWS Account and the Assume Role you configured above, the S3 Bucket Email Security is uploading the logs, a start datetime (ideally, a few minutes before you enabled Splunk on Email Security).

17.

Under , set the Polling Interval to 900 s (15 minutes) as Email Security uploads the logs every 15 minutes.

Note - By default, Email Security uploads the logs even before the polling interval when they reach 5 MB.

18.

Click .

Now, Splunk reads the logs from the S3 bucket while Email Security uploads them to the S3 bucket.

## Recommended Configuration for known SIEM Platforms

Email Security can integrate with a large number of SIEM platforms.

|

|

Note - If you need help in configuring your SIEM platform to integrate with Email Security, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

These are the recommended configuration for some of the SIEM platforms.

|

SIEM Platform

|

Transport Method

|

Log Format

|

Splunk

|

Splunk HTTP Event Collector (HEC)

-

HTTP Event Collector Host / URI - Host or URI value from Splunk HEC configuration

-

HTTP Event Collector Token - value from Splunk HEC configuration

|

JSON (Splunk HEC/CIM compatible)

|

Rapid7

|

AWS SQS

-

AWS SQS Queue URL - Contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)* to get this value

|

JSON (Rapid7, <8k characters)

|

Sumo Logic

|

HTTP Collector

-

HTTP Collector URL (HTTP/HTTPS) - value from Sumo Logic

For example, *https://myconnector.mycompany.com*

|

JSON

|

Azure Log Workspace

|

Azure Log Workspace

-

Azure Log Workspace ID - value from Azure configuration

-

Azure Log Workspace Shared Key - value from Azure configuration

|

JSON

|

LogRhythm

|

AWS S3

For the fields required for AWS S3, see Supported Transport methods.

If a new S3 Bucket is needed, you should follow specific instructions while configuring the S3 bucket. For more details, see Configuring AWS S3 to Receive Email Security Logs.

|

JSON

|

McAfee SIEM

|

AWS S3

For the fields required for AWS S3, see Supported Transport methods.

If a new S3 Bucket is needed, you should follow specific instructions while configuring the S3 bucket. For more details, see Configuring AWS S3 to Receive Email Security Logs.

To receive the logs from S3 bucket to McAfee SIEM, refer to [Configuration of Amazon S3 upload feature](https://kc.mcafee.com/corporate/index?page=content&id=KB94656&locale=en_US) and [McAfee Documentation](https://docs.mcafee.com/bundle/enterprise-security-manager-data-sources-configuration-reference-guide/page/GUID-7E2105B9-0E7A-449D-8683-1CF3B0F2D6EB.html).

|

JSON

|

Other

|

Email Security can integrate with any SIEM platform. If you need help in configuring your SIEM platform to integrate with Email Security, contact *[Check Point Support](https://www.checkpoint.com/support-services/contact-support/)*.

## Configuring Integration with Cortex XSOAR by Palo Alto Networks

Email Security allows to integrate with Cortex XSOAR to automatically trigger playbooks based on detected security events and other criteria.

For more information about the integration, see [Cortex XSOAR documentation](https://xsoar.pan.dev/docs/reference/integrations/check-point-hec).

14 April 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
