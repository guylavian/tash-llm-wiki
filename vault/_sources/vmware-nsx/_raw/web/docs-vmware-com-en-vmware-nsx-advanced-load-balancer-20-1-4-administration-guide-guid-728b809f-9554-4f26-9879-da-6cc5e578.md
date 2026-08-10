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
