---
title: "Adding an Alibaba Cloud Hypervisor"
type: reference
domain: commvault
slug: web-documentation-commvault-com-adding-alibaba-cloud-hypervisor-html
tier: reference
source: https://documentation.commvault.com/11.16/adding_alibaba_cloud_hypervisor.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Add an Alibaba Cloud hypervisor to support data protection operations for all instances hosted or managed by an Alibaba Cloud Elastic Compute Service (ECS) account. Only streaming backups are supported. Backups are crash consistent. Note The image that was used to create an insta"
---

# Adding an Alibaba Cloud Hypervisor

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/adding_alibaba_cloud_hypervisor.html (capture: 2024-07-24, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/adding_alibaba_cloud_hypervisor.html (Commvault product documentation, fetched 2024-07-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Add an Alibaba Cloud hypervisor to support data protection operations for all instances hosted or managed by an Alibaba Cloud Elastic Compute Service (ECS) account.

Only streaming backups are supported. Backups are crash consistent.

Note

The image that was used to create an instance must be present when you perform a backup operation. If the image is not available when the backup is performed, a browse operation of guest files and folders from that backup fails.

## Before You Begin

Be prepared to enter a key pair (access key and secret key) obtained from the Alibaba Cloud website.

## Procedure

1.

From the navigation pane, go to **Solutions > Virtualization**.

The **Hypervisors** tab appears.

2.

Click **Add hypervisor**.

3.

For **Select vendor**, select **Alibaba Cloud**.

4.

For **Hypervisor name** or **Client name**, type a descriptive name for the hypervisor.

5.

Enter host or account information:

-

**Access key**: Type the Access Key ID that is associated with your Alibaba Cloud account.

-

**Secret key**: Type the Secret Access Key that is associated with your Alibaba Cloud account.

6.

From the **Access node** list, select a previously deployed Alibaba Cloud instance in the zone to be protected.

7.

Click **Save**.

## Related Topics

- Alibaba Cloud Restores

- Before You Begin
- Procedure
- Related Topics

Loading...
