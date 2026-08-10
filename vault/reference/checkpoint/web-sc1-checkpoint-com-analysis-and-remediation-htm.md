---
title: "Analysis & Remediation"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-analysis-and-remediation-htm
tier: reference
source: http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-HEP/Analysis-and-Remediation.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Analysis & Remediation Automated Attack Analysis (Forensics) Harmony Endpoint Forensics analyzes attacks detected by other detection features like Anti-Ransomware o"
---

# Analysis & Remediation

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-HEP/Analysis-and-Remediation.htm (capture: 2024-06-30, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-HEP/Analysis-and-Remediation.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2024-06-30)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Analysis & Remediation

## Automated Attack Analysis (Forensics)

Harmony Endpoint Forensics analyzes attacks detected by other detection features like Anti-Ransomware or Behavioral Guard, and some third-party security products.

On detection of a malicious event or file, Forensics is informed and a Forensics analysis is automatically initiated. After the analysis is completed, the entire attack sequence is presented as a Forensics Analysis Report. If Endpoint Security Management Servers do not have internet connectivity, Forensics information is stored and sent for evaluation immediately when a server connects to the internet.

Use the Forensics Analysis Report to prevent future attacks and to make sure that all affected files and processes work correctly.

- Define in which confidence level the incident is analyzed: , ,, or . The confidence level is how sure Endpoint Security is that a file is malicious. High confidence means that it is almost certain that a file is malicious. Medium confidence means that it is very likely that a file is malicious. The default value is Always.

- Threat Hunting is enabled by default. To learn more about Threat Hunting, see Threat Hunting.

## Remediation & Response

The Harmony Endpoint File Remediation component applies Remediation to malicious files. When Harmony Endpoint components detect malicious files, they can quarantine those files automatically based on policy, and remediate them if necessary.

You can manually define the confidence level in which Remediation is performed: , ,, or . The confidence level is how sure Endpoint Security is that a file is malicious. High confidence means that it is almost certain that a file is malicious. Medium confidence means that it is very likely that a file is malicious. The default value is Medium & High.

### Advanced Remediation & Response Settings

#### File Quarantine

Define the settings for files that are quarantined. By default, items are kept in quarantine for 90 days and users can delete items from quarantine.

-

- Select the confidence level in which Remediation is performed: , , . The default value is Medium & HIgh.

-

- When selected, users can permanently delete items from the quarantine file on their computers.

-

- When selected, users can restore items from the quarantine file on their computers.

-

-Enter a central location to which the quarantined files from the client computers are copied.

#### File Remediation

Define what happens to the components of an attack that is detected by Forensics. When files are quarantined, they are deleted and put in a secure location from which they can be restored, if necessary.

You can manually edit the treatment for each category of file: , , or . For each category, you can select:

-

- Files are deleted and put in a secure location from which they can be restored, if necessary.

-

- Files are permanently deleted.

-

-- Delete the file and create an accessible duplicate.

-

-- No action is taken.

Trusted files s are those defined as trusted by the Check Point Reputation Service. The Remediation options for Trusted Files are:

-

- stop the suspicious process.

-

- Do not terminate processes. Activity is monitored.

26 June 2024 [© 2020 - 2024 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
