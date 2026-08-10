---
title: "Clustering Patched Controllers"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-d907bc98-b6f7-4097-9116-152c235a4a9f-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-D907BC98-B6F7-4097-9116-152C235A4A9F.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Consider the special circumstances of a patched Controller. - The patch process requires logging into the NSX Advanced Load Balancer CLI as the admin user. - Being able to log in as an admin user implies the factory-default admin password has been changed, as explained in the [St"
---

# Clustering Patched Controllers

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-D907BC98-B6F7-4097-9116-152C235A4A9F.html (capture: 2022-08-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-D907BC98-B6F7-4097-9116-152C235A4A9F.html (VMware NSX documentation, fetched 2022-08-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Consider the special circumstances of a patched Controller.

-

The patch process requires logging into the NSX Advanced Load Balancer CLI as the admin user.

-

Being able to log in as an admin user implies the factory-default admin password has been changed, as explained in the [Strong Default Admin Password](https://avinetworks.com/docs/20.1/strong-default-admin-password/) article.

-

A Controller which has had its admin password changed has a configuration.

-

As mentioned, follower nodes are expected to have no configuration, and no changes to the NSX Advanced Load Balancer login credentials. If follower nodes do have credentials, a message of the following form is displayed if one attempts to cluster them:

`Cluster configuration failed. Unable to add node 1.2.3.4: Login with default credentials failed, clean reboot the node and retry.`

Therefore, before joining two patched Controller followers to a patched Controller leader, run [reboot clean](https://avinetworks.com/docs/20.1/cli-top-level-commands/#reboot) commands on each follower.

**

#####

#####

:

#####

|

x

#####

" "?
