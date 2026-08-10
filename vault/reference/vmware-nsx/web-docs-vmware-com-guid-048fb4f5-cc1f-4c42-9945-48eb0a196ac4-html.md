---
title: "Extended Granular RBAC"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-048fb4f5-cc1f-4c42-9945-48eb0a196ac4-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-048FB4F5-CC1F-4C42-9945-48EB0A196AC4.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "This section explains extended granular Role Based Access Control (RBAC) feature. Note: The terms labels and markers are used interchangeably throughout the section. - Multiple values (value 1, value 2, value 3…), mapped to a single key for an object. Example: User 1 has to trans"
---

# Extended Granular RBAC

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-048FB4F5-CC1F-4C42-9945-48EB0A196AC4.html (capture: 2024-12-04, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-048FB4F5-CC1F-4C42-9945-48EB0A196AC4.html (VMware NSX documentation, fetched 2024-12-04)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

This section explains extended granular Role Based Access Control (RBAC) feature.

Note:

The terms labels and markers are used interchangeably throughout the section.

-

Multiple values (value 1, value 2, value 3…), mapped to a single key for an object.

Example:

User 1 has to transfer a pre-prod application to prod, for which User 2 has access.

The object has label “app”:[“pre-prod”].

User 1 has access to “app”:”pre-prod”.

User 1 needs to transfer this object to “prod“.

In this case, the object has to be configured with “key” : “list of labels” for transferring the application.

Any user who has access to the object with labels configured in the role, can use additional labels which the user does not have access to.

Here, an additional label has to be applied for the object.

“app“: [“pre-prod”, “prod”] After the transfer, the new app owner (User 2) can remove “app“: “pre-prod“ from the object to discontinue access to User 1.

-

The access privilege granted by setting the allow_unlabelled_ access to `true` in the role object depends on the privilege type of the role.

-

A new object, `LabelGroup` is introduced to track the labels allowed or suggested for a given tenant. For each tenant, there can be associated label groups. At the tenant level, the labels can either be enforced or deprecated.

**

#####

#####

:

#####

|

x

#####

" "?
