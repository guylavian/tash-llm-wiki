---
title: "Integration Hub"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-integrations-htm-tocpath-integrations-20-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Integrations/Integrations.htm?tocpath=Integrations%20%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Integration Hub The CloudGuard Integrations central hub enables seamless integration with internal and external third-party applications, APIs, and services. Integr"
---

# Integration Hub

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Integrations/Integrations.htm?tocpath=Integrations%20%7C_____0 (capture: 2026-03-09, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Integrations/Integrations.htm?tocpath=Integrations%20%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Integration Hub

The CloudGuard Integrations central hub enables seamless integration with internal and external third-party applications, APIs, and services. Integrations enhance CloudGuard functionality to provide a unified security view of your cloud environments.

On the page, you can create, search, edit, and delete CloudGuard integrations.

On the page, you can view, search, edit, and delete configured CloudGuard integrations.

Editing or deleting an Integration

1.

From the left menu, click .

2.

Click on the icon for the integration.

The sliding window opens.

3.

Edit the integration, or click the delete (trash can) icon to delete it.

|

|

Note - You cannot delete an integration that is currently in use.

4.

Click .

### Integrations that Can Be Configured on the  Page

Events and Logging

-

is a data collection, monitoring, and analysis system. You can configure CloudGuard to send Posture findings to it, from where they can be seen, searched, and analyzed. See [Configure Splunk as a Log system for CloudGuard](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk161974)

-

**IBM QRadar** is an enterprise security information and event management (SIEM) system. It collects log data from an enterprise, its network devices, host assets and operating systems, applications, vulnerabilities, and user activities and behaviors. See Sending Findings to QRadar

-

is a cloud-native, real-time, unified logs, and metrics analytic platform. You can configure CloudGuard to send Posture findings to Sumo with an HTTP endpoint. See [Configure Sumo Logic as a Log system for CloudGuard](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk162613)

Ticketing Systems

-

is a SaaS incident response system. You can configure CloudGuard to send alerts to ServiceNow, with a custom application, available in the ServiceNow Store. See Sending Alerts to ServiceNow and [Use CloudGuard as a ServiceNow Provider](https://youtu.be/WYtCVrqR2YE)

-

is a platform that combines issue collection and agile project management capabilities. You can configure CloudGuard to send Posture findings to Jira with an HTTP endpoint. See Sending Reports to Jira

-

is a SaaS-based incident response system. You can configure CloudGuard to send Posture findings to PagerDuty, from where they can be managed as incidents. See [How to configure PagerDuty with CloudGuard](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk144573)

Collaborations and Messaging

-

Generic Webhook

-

, which stands for Simple Notification Service, is a cloud-based web service that sends messages. You can configure CloudGuard to send its system events to an SNS target and then configure SNS to forward these messages to different destinations (emails included). See Sending System Notifications to AWS SNS

-

is a business communication platform developed by Microsoft that offers workspace chat and videoconferencing, file storage, and application integration. You can configure CloudGuard to send summaries of Posture findings to Teams through a Notification that connects to Teams with an HTTP webhook. See Integration with Microsoft Teams

-

is a Data Security Posture Management (DSPM) platform that classifies cloud assets by data sensitivity. See Classifying Assets with Sentra.

-

is a SaaS-based collaboration and messaging tool. You can configure CloudGuard to send summaries of Compliance findings to Slack, with a Notification that connects to Slack with an HTTP webhook. See [How to configure CloudGuard to send events to Slack](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk166433)

-

Email

Vulnerability Security Scanner

-

provides information about vulnerabilities in cloud environments. It can be configured to provide this information to CloudGuard, where it can be seen on the Events page. See Configuring Tenable.io as a Provider for CloudGuard.

Cloud Services

-

**Microsoft Defender for Cloud** - Microsoft solution for cloud security posture management (CSPM) and cloud workload protection (CWP) that finds weak spots across your cloud configuration, helps strengthen the overall security posture of your environment, and can protect workloads across multi-cloud and hybrid environments from evolving threats. You can configure CloudGuard to send Compliance findings to the Defender. See Sending Findings to Azure Defender for Cloud

-

- The [Google Cloud Security Command Center](https://cloud.google.com/security-command-center/) is a GCP Google® Cloud Platform - a suite of cloud computing services that runs on the same infrastructure that Google uses internally for its end-user products, such as Google Search, Gmail, Google Drive, and YouTube. service for security management and data risk assessment. It aggregates information security issues and risks on your GCP resources and gives centralized visibility and control of your cloud data and services. You can configure CloudGuard to send Compliance findings to the Command Center. See [Configure CloudGuard as a source for the Google Cloud Security Command Center (CSCC)](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk154412)

-

- AWS Amazon® Web Services. Public cloud platform that offers global compute, storage, database, application and other cloud services. Security Hub provides you with a comprehensive view of your security state in AWS and helps you assess your AWS environment against security industry standards and best practices.Security Hub collects security data across AWS accounts, AWS services, and supported third-party products and helps you analyze your security trends and identify the highest priority security issues. See Configuring CloudGuard as an AWS Security Hub Provider.

System Audit

-

- see Sending System Notifications to AWS SNS.

### Other Integrations

Data Sensitivity (DSPM)

-

- see Data Sensitivity.

-

- see Data Sensitivity.

Cloud Services

-

is an automated vulnerability management service that continually scans AWS workloads for software vulnerabilities and unintended network exposure. See AWS Policies and Permissions.

-

is an Amazon threat-detection service that continuously monitors logs for signs of malicious activity, infected hosts, and unauthorized behavior in your AWS account. See Integrating Amazon GuardDuty Findings with CloudGuard

-

is a Google Cloud Platform service that allows you to asynchronously send events from other Google services, SaaS, and your apps. See Sending Findings to Eventarc

-

**Microsoft Defender for Cloud** - Microsoft solution for cloud security posture management (CSPM) and cloud workload protection (CWP) that finds weak spots across your cloud configuration, helps strengthen the overall security posture of your environment, and can protect workloads across multi-cloud and hybrid environments from evolving threats. You can configure CloudGuard to send Compliance findings to the Defender. See Sending Findings to Azure Defender for Cloud

-

- The [Google Cloud Security Command Center](https://cloud.google.com/security-command-center/) is a GCP service for security management and data risk assessment. It aggregates information security issues and risks on your GCP resources and gives centralized visibility and control of your cloud data and services. You can configure CloudGuard to send Compliance findings to the Command Center. See [Configure CloudGuard as a source for the Google Cloud Security Command Center (CSCC)](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk154412)

Platforms (Cloud providers)

-

- see Unified Onboarding of AWS Environments.

-

- see Onboarding an Azure Subscription.

-

- see Onboarding a Google Cloud Platform (GCP) Project and Google Workspace.

-

- see Onboarding Alibaba Cloud Accounts.

-

- see Onboarding Oracle Cloud Infrastructure Environments.

-

- see Onboarding Kubernetes Clusters.

-

- see Onboarding Container Registries.

-

ShiftLeft - see Create a ShiftLeft Environment and Service Account.

14 September 2025 [© 2019 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
