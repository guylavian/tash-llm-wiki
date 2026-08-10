---
title: "Ransomware Protection"
type: reference
domain: commvault
slug: web-documentation-commvault-com-ransomware-protection-01-html
tier: reference
source: https://documentation.commvault.com/11.40/commcell-console/ransomware_protection_01.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Protecting your data from ransomware attacks is critically important. Commvault proactively monitors the client computer for any unexpected activity and alert the user with the type of activity. In addition, you can secure the mount path from being accessed by external processes"
---

# Ransomware Protection

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.40/commcell-console/ransomware_protection_01.html (capture: 2026-05-15, via wayback).
> Cite as `web:https://documentation.commvault.com/11.40/commcell-console/ransomware_protection_01.html (Commvault product documentation, fetched 2026-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Protecting your data from ransomware attacks is critically important. Commvault proactively monitors the client computer for any unexpected activity and alert the user with the type of activity.

In addition, you can secure the mount path from being accessed by external processes thereby protecting the backed up data. Commvault provides different methods to protect your data.

## Storing Data in Offline Storage

We recommend that you store a copy of data in a secondary storage like Hyperscale appliance, tape or on cloud storage. These media can help in storing data in ransomware protection mode, which is not easily accessible to Ransomware attacks .

## Support

-

You must have the **File System Core** **Package** installed on your client computer to use this feature.

-

You can configure ransomware protection for restore-only clients in your CommCell environment. A restore-only client is a computer where you install an agent in restore-only mode if you want to use the client only as a destination to restore backup data.

-

You can enable ransomware protection on a Windows MediaAgent in the Command Center. For more information, see Enabling Ransomware Protection on a MediaAgent.

-

You can view the Threat Indicators Dashboard using the Command Center.

-

You can use the Enable Ransomware Protection app to monitor and turn on ransomware protection features in the CommCell Console. To download the app on the Commvault Store, see [Enable Ransomware Protection](https://cloud.commvault.com/commandcenter/#/softwareStore/15365).

#### Page contents

- Storing Data in Offline Storage
- Support

×

Loading...
