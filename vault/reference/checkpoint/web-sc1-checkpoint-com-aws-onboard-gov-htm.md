---
title: "Onboard an AWS GovCloud or AWS China Environment"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-aws-onboard-gov-htm
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/AWS-Onboard-GOV.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Onboard an AWS GovCloud or AWS China Environment This topic explains how to add an AWS GovCloud or AWS China environment to CloudGuard. This onboarding process adds"
---

# Onboard an AWS GovCloud or AWS China Environment

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/AWS-Onboard-GOV.htm (capture: 2021-10-16, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/AWS-Onboard-GOV.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2021-10-16)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Onboard an AWS GovCloud or AWS China Environment

This topic explains how to add an AWS GovCloud or AWS China environment to CloudGuard. This onboarding process adds all regions and Security Groups in the AWS environment to the CloudGuard console and enables you to manage the AWS Security Groups from CloudGuard.

The onboarding process for these environments is similar to that for regular accounts (see Onboard an AWS Environment for details), except that permissions to CloudGuard to access the account are user-based, while for regular accounts they are role-based. An IAM user is created in the AWS GovCloud or China account, which CloudGuard uses to access the account.

You can manage AWS GovCloud or China accounts in CloudGuard as *Read-Only* or *Full-Protection*, as for regular AWS accounts.

Onboarding steps

1. In the CloudGuard portal, navigate to **Assets** > , click and select **AWS Environment**.
2.

Select platform and mode. Select **GovCloud** or **AWS China** as the platform, and select the operation mode, Read-Only or Full-Protection.

3.

Follow these steps to prepare an IAM policy for CloudGuard.

4.

Follow these steps to create an IAM user for CloudGuard - GovCloud or AWS China.

5. Optionally, select the Organizational Units in CloudGuard with which the onboarded environment is associated. These associations can always be modified later on, from the Organizational Units page.
6. Click **Finish**. The onboarding process starts. It can take a few minutes, based on the number of entities in the environment.

15 September 2021 [© 2019 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
