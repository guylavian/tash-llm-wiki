---
title: "Using NSX Advanced Load Balancer REST API"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-728b809f-9554-4f26-9879-da46b8f51244-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-728B809F-9554-4F26-9879-DA46B8F51244.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "This section discusses about Using NSX Advanced Load Balancer REST API. - Use the following API to upgrade the NSX Advanced Load Balancer Controller to a base image. API: `/api/upgrade` Method: `POST` `JSON Data`: ``` { 'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4' }"
---

# Using NSX Advanced Load Balancer REST API

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-728B809F-9554-4F26-9879-DA46B8F51244.html (capture: 2022-08-17, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-728B809F-9554-4F26-9879-DA46B8F51244.html (VMware NSX documentation, fetched 2022-08-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

This section discusses about Using NSX Advanced Load Balancer REST API.

-

Use the following API to upgrade the NSX Advanced Load Balancer Controller to a base image.

API: `/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4'
}
```

-

Use the following API to upgrade an NSX Advanced Load Balancer Controller to a base image and an NSX Advanced Load Balancer Controller patch.

API: `/api/upgrade`

Method: `POST`

`JSON Data`:

```
{
'image_uuid': 'image-b8adc2bd-d27f-469d-b78d-5e2bc14a14e4',
'controller_patch_uuid': 'image-e3aaad68-5aaf-485a-8bd9-1db3ec562d6a'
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
