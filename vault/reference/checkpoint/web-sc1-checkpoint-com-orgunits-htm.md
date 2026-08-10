---
title: "Organizational Units"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-orgunits-htm
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/OrgUnits.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Organizational Units Overview You can organize your environments in CloudGuard into Organizational Units. Organizational Units are user-defined groupings of account"
---

# Organizational Units

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/OrgUnits.htm (capture: 2021-10-16, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Assets/OrgUnits.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2021-10-16)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Organizational Units

## Overview

You can organize your environments in CloudGuard into Organizational Units. Organizational Units are user-defined groupings of accounts. An Organizational Unit could represent, for example, the accounts for a business unit within an enterprise, or a geographical location. You can associate any of your accounts with an Organizational Unit, including accounts from different cloud providers. You can also create Organizational Units within existing Organizational Units, creating a logical hierarchy.

Initially, your account will have a 'root' Organizational Unit that includes all environments that have been onboarded to CloudGuard. From there, you can create additional Organizational Units and associate environments with them (they are moved from root). An account can be associated with only one Organizational Unit at any time, so Organizational Units cannot overlap each other (but one Organizational Unit can be a sub-unit of another).

You can label Organizational Units with any name, but sub-Organizational Units of the same parent cannot have the same name.

You can delete Organizational Units. All environments associated with it and its sub-Organizational Units will be moved to the 'root' unit, and all sub-Organizational Units will be deleted with it.

## Benefits

-

view your accounts according to logical groupings - e.g, business units, or geographical regions

-

improve your visibility of your account inventory by viewing them grouped logically and hierarchically (with collapsable views).

-

define & apply tailored compliance policies for groupings that are logical for your enterprise

-

apply user access (RBAC) policies to your accounts according to enterprise logical groupings

### Use Cases

-

streamline the view of environments & assets

-

apply a continuous compliance policy to a business unit

-

view assessment results for a business unit

## Actions

View OUs

1.

Navigate to the **Organizational Units** page in the **Settings** menu. This will show your Organizational Units. For each, the number of environments associated with it is shown, broken down according to the three cloud providers. Sub-Organizational Units are also shown. You can use the Filters pane, on the left, to filter the list.

2. Click or to expand or collapse the hierarchy of OUs.

Create an OU

1.

Navigate to the **Organizational Units** page.

2.

Click **CREATE OU**.

3.

Enter a name for the OU, and select its location within the hierarchy of OUs, then click **CREATE**.

4. Alternatively, to create a new OU as a sub-OU for an existing OU, click opposite the existing OU. (The existing OU can also be root).
5.

Enter a name for the OU, and click **ADD**.

Move OUs

You can change the location of an Organizational Unit within the hierarchy of OUs.

1. Hover over the OU to be moved, and click .
2.

Select the new OU under which the OU will be moved, and then click .

Associate Environments with an OU

Once you have created Organizational Units, you can associate environments with them. You can associate any number of accounts with an OU, including accounts from different cloud providers. An environment can be associated with a single OU (or with root).

1.

Navigate to the **Environments** page in the **Assets** menu. This will show your environments that have been onboarded to CloudGuard (from all providers).

2.

To associate a single account with an OU, click **ASSOCIATE TO OU** for the account.

3.

Select the Organizational Unit, and then click **ASSOCIATE**.

4.

The Organizational Unit for the account is updated.

5.

To move a number of accounts to the same Organizational Unit, select them in the list of accounts. The accounts can be from different cloud providers, and can be currently associated with other Organizational Units.

6. Click **ASSOCIATE TO OU**, and then select the Organizational Unit.

To move environments to a different Organizational Unit, follow the same steps (above).

Remove (disassociate) Environments from an OU

You can remove (disassociate) environments from an OU. You can do this by associating the environments with a different OU, or root. Follow the steps in the procedure above.

Delete OUs

When you delete an OU, the accounts associated with it are moved to root.

All sub-OUs for the Organizational Unit will also be deleted. You cannot delete root.

1. Navigate to the **Organizational Units** page.
2. Hover over the OU to be deleted, and then click .

15 September 2021 [© 2019 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
