---
title: "Connect Your vCenter to VMware Cloud Gateway"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-6c814564-4694-43bd-b393-4f097ad07335-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-getting-started/GUID-6C814564-4694-43BD-B393-4F097AD07335.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Connect your vCenter to VMware Cloud Gateway to monitor your vSphere infrastructure from vSphere+. When you connect your vCenter to VMware Cloud Gateway, it establishes a connection between your vCenter and vSphere+. Prerequisites Ensure that the time is in sync between your vCen"
---

# Connect Your vCenter to VMware Cloud Gateway

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-getting-started/GUID-6C814564-4694-43BD-B393-4F097AD07335.html (capture: 2024-12-17, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-getting-started/GUID-6C814564-4694-43BD-B393-4F097AD07335.html (VMware vSphere documentation (docs.vmware.com), fetched 2024-12-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Connect your vCenter to VMware Cloud Gateway to monitor your vSphere infrastructure from vSphere+.

When you connect your vCenter to VMware Cloud Gateway, it establishes a connection between your vCenter and vSphere+.

## Prerequisites

Ensure that the time is in sync between your vCenter and VMware Cloud Gateway.

## Procedure

1. In a web browser, go to https://gw-address:5480/gw-platform/ where gw-address is the IP address or FQDN of VMware Cloud Gateway.
2. On the VMware Cloud card, click Launch.
3. On the Connect vCenter Servers card, click Connect. VMware Cloud Gateway uses the credentials only for authentication purposes and does not store the information.
4. Click Add vCenter Servers and enter your vCenter details.
5. (Optional) If you want to add multiple vCenter instances, click Add vCenter Servers again and enter your vCenter details.
6. Click Next.
7. Select the check box to accept your vCenter sending data to VMware Cloud.
8. Click Connect N vCenter Server where N is the number of vCenters that you want to connect.

## What to do next

When the registration is complete, you can monitor your vCenter instances from the VMware Cloud Console. To view all the vCenter instances, log in to [https://vmc.vmware.com](https://vmc.vmware.com) and click Inventory.

vSphere+ adds a few roles prefixed with CloudServicesGateway in your vCenter. These roles enable vSphere+ to manage your vCenter. Do not modify or delete these roles.

**

#####

#####

:

#####

|

x

#####

" "?
