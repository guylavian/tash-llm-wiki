---
title: "Add a Communication Profile"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-014f596d-4397-49f0-8356-5dd44904a201-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-014F596D-4397-49F0-8356-5DD44904A201.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A communication profile is a reusable entity that specifies the action to be performed on specified services. It can be referenced by communication entries from different domains. Examples of a service are FTP, HTTP, AD Server, DHCP Server, Oracle Database, and so on. You can all"
---

# Add a Communication Profile

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-014F596D-4397-49F0-8356-5DD44904A201.html (capture: 2021-05-09, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-014F596D-4397-49F0-8356-5DD44904A201.html (VMware NSX-T Data Center documentation, fetched 2021-05-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A communication profile is a reusable entity that specifies the action to be performed on specified services. It can be referenced by communication entries from different domains.

Examples of a service are FTP, HTTP, AD Server, DHCP Server, Oracle Database, and so on. You can allow, drop, or reject traffic to services that you specify.

## Procedure

1. From your browser, log in to the NSX Policy Manager at https://nsx-policy-manager-IP-address.
2. Select Infra > Profiles from the navigation panel.
3. Click Add.
4. Specify a name for the profile.
5. Click Add to add a profile entry.

1. Specify a name for the profile entry.
2. Click the Services field to select one or more services, for example, HTTP, Oracle Database, and so on.
3. Click the Action field to select an action.

The available actions are Allow, Drop, and Reject.

You can add additional entries, click Delete to delete entries, or click Action to change the order of the entries.

6. Click Save.

**

#####

#####

:

#####

|

x

#####

" "?
