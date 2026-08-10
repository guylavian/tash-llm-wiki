---
title: "https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-7ED5CEFD-8FBF-4C5E-A723-83858ECB6BEE.html"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-7ed5cefd-8fbf-4c5e-a723-83858ecb6bee-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-7ED5CEFD-8FBF-4C5E-A723-83858ECB6BEE.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "SE Group UUID can be obtained by the GET /api/serviceenginegroup API. The followings are the additional options for SE group upgrade: - Disruptive — This is used to disable non-disruptive mechanism to facilitate a faster upgrade. If enabled, the SE(s) are upgraded in a disruptive"
---

# https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-7ED5CEFD-8FBF-4C5E-A723-83858ECB6BEE.html

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-7ED5CEFD-8FBF-4C5E-A723-83858ECB6BEE.html (capture: 2022-05-20, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-7ED5CEFD-8FBF-4C5E-A723-83858ECB6BEE.html (VMware NSX documentation, fetched 2022-05-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

SE Group UUID can be obtained by the GET /api/serviceenginegroup API.

The followings are the additional options for SE group upgrade:

-

Disruptive — This is used to disable non-disruptive mechanism to facilitate a faster upgrade. If enabled, the SE(s) are upgraded in a disruptive manner. The default value is false.

-

Suspend-on-failure — This option suspends the upgrade of subsequent SE(s) within a SE-group when a failure is encountered in the SE upgrade path. The default value is false.

The followings are the different APIs for the SE group upgrade:

-

Use the following API to upgrade the SE group to the Controller image.

API:`/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'se_group_uuids': [
'serviceenginegroup-e553b1a6-4851-4e82-ad12-cecc4bbda6c7'
]
}

```

-

Use the following with the additional SE Group options — Disruptive and Suspend_on_failure.

API: `/api/upgrade`

Method: `POST`

`JSON Data:`

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'se_group_uuids': [
'serviceenginegroup-e553b1a6-4851-4e82-ad12-cecc4bbda6c7'
],
'disruptive':true,
'suspend_on_failure': true
}

```

-

Use the following API to upgrade the SE group to the Controller image and the SE patch image.

API: `/api/upgrade`

Method: `POST`

`JSON Data:`

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'se_patch_uuid': 'image-e3aaad68-5aaf-485a-8bd9-1db3ec562d6a',
'se_group_uuids': [
'serviceenginegroup-e553b1a6-4851-4e82-ad12-cecc4bbda6c7'
]
}
```

**

#####

#####

:

#####

|

x

#####

" "?
