---
title: "Using NSX Advanced Load Balancer REST API"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-8ad89219-b334-426b-9cf4-ecb768c21e0e-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-8AD89219-B334-426B-9CF4-ECB768C21E0E.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Image UUID can be obtained by Use the GET /api/image to obtain Iamge UUID. The following are the various REST API options available for NSX Advanced Load Balancer system upgrade. - Use the following API to upgrade the system to a base image. API:`/api/upgrade` Method: `POST` `JSO"
---

# Using NSX Advanced Load Balancer REST API

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-8AD89219-B334-426B-9CF4-ECB768C21E0E.html (capture: 2022-05-21, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-8AD89219-B334-426B-9CF4-ECB768C21E0E.html (VMware NSX documentation, fetched 2022-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Image UUID can be obtained by Use the GET /api/image to obtain Iamge UUID.

The following are the various REST API options available for NSX Advanced Load Balancer system upgrade.

-

Use the following API to upgrade the system to a base image.

API:`/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'system': true
}
```

-

Use the following API to upgrade the system to a base image and a controller patch.

API: `/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'controller_patch_uuid': 'image-e3aaad68-5aaf-485a-8bd9-1db3ec562d6a',
'system': true
}
```

-

Use the following API to upgrade the system to a base image and an SE patch.

API:`/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'system': true,
'se_patch_uuid': 'image-e3aaad68-5aaf-485a-8bd9-1db3ec562d6a',
'skip_warnings': True
}
```

-

Use the following API to upgrade the system to a base image, an NSX Advanced Load Balancer Controller patch, and an SE patch

API: `/api/upgrade`

Method: `POST`

`JSON` Data:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'controller_patch_uuid': 'image-e3aaad68-5aaf-485a-8bd9-1db3ec562d6a',
'system': true,
'se_patch_uuid': 'image-e88aaad68-5aaf-485a-8bd9-1db3ec562d6a'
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
