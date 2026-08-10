---
title: "Full Protection Mode"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-fullprotectionmode-htm
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Network-Security/FullProtectionMode.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Full Protection Mode In CloudGuard, there are two modes to manage Amazon AWS Amazon® Web Services. Public cloud platform that offers global compute, storage, databa"
---

# Full Protection Mode

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Network-Security/FullProtectionMode.htm (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Network-Security/FullProtectionMode.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Full Protection Mode

In CloudGuard, there are two modes to manage Amazon AWS Amazon® Web Services. Public cloud platform that offers global compute, storage, database, application and other cloud services. Security Groups:

-

Full Protection

-

Read-Only

Full Protection provides the CloudGuard administrator with full control of AWS security policy definition, access leases, and can interact with dynamic policy objects.

## Full Protection

In Full Protection mode, you can manage an AWS Security Group A set of access control rules that acts as a virtual firewall for your virtual machine instances to control incoming and outgoing traffic. only through CloudGuard. CloudGuard detects attempts to change a security group from the AWS environment (such as the AWS console), which starts and can send an alert/notification. CloudGuard overrides the change that is made and reverts to the definition of the Security Group defined in CloudGuard.

The alerts and notifications initiated from Tamper Protection occur when you start Full Protection for the necessary regions in your cloud account. CloudGuard locks down the configuration of the security groups in that region to make sure that the security group stays correctly configured.

Configure a Security Group that has Tamper Protection enabled

To make a change in a Security Group that has Tamper Protection enabled, the change is made in CloudGuard.

1.

Navigate to the Security Groups page in the Network Security menu.

2.

Select the Security Group to be modified.

3.

Make the necessary changes to the Security Group (for example, add or change Inbound or Outbound services). See AWS Security Groups for details on how to create or change Security Groups.

4.

Save the changes.

Troubleshooting Workflow

When you receive an alert or notification in regards to Tamper Protection, this is seen in the CloudGuard Audit Log. To view and verify the action of CloudGuard Tamper Protection and its associated information, you can navigate to the System Audit Log and view the CloudTrail details.

1.

From the menu, select > > .

2.

Filter events by the Event Name .

3.

Select the event to see its details.

14 September 2025 [© 2019 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
