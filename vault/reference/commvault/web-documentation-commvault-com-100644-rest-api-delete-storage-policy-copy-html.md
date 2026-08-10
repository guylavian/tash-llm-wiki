---
title: "REST API - DELETE Storage Policy Copy"
type: reference
domain: commvault
slug: web-documentation-commvault-com-100644-rest-api-delete-storage-policy-copy-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/100644_rest_api_delete_storage_policy_copy.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF REST API - DELETE Storage Policy Copy ** ** PDF this page PDF more pages **Updated Thursday, March 19, 2020 On this page ** This operation deletes a storage policy copy. Request Syntax ``` DELETE <webservice>/V2/"
---

# REST API - DELETE Storage Policy Copy

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/100644_rest_api_delete_storage_policy_copy.html (capture: 2023-05-31, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/100644_rest_api_delete_storage_policy_copy.html (Commvault product documentation, fetched 2023-05-31)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# REST API - DELETE Storage Policy Copy

** **

PDF this page PDF more pages

**Updated Thursday, March 19, 2020

## On this page **

This operation deletes a storage policy copy.

## Request

### Syntax

```
DELETE <webservice>/V2/StoragePolicy/{storagePolicyId}/Copy/{copyId} HTTP/1.1
Host: <host name>
Accept: application/xml
Authtoken: <authentication token>
```

where *<webservice>* is the root path that routes the API requests to the Web Server.

For more information, see [Available Web Services for REST API](https://documentation.commvault.com/v11/essential/45592.htm).

### Request Parameters

|

Name

|

Description

|

Required

|

storagePolicyId

|

The system-generated ID of the parent storage policy with which the copy is associated. To retrieve the ID, you can use the POST Storage Policy Copy API.

|

Yes

|

copyId

|

The system-generated ID of the parent storage policy copy.

|

Yes

### Request Headers

|

Name

|

Description

|

Host

|

The host name of the Web Server or the Web Console that is used in the API request.

|

Accept

|

The format of the response. Valid values are: application/xml or application/json.

|

Authtoken

|

The authentication token that you receive after successfully logging on. For information about receiving an authentication token, see Authentication.

## Response

### Response Parameters

|

Parameter

|

Description

|

Element

|

storagePolicyId

|

The system-generated ID of the storage policy.

|

storagePolicy

|

storagePolicyName

|

The name of the storage policy.

|

storagePolicy

|

errorCode

|

The possible error codes.

Valid values are:

-

0, a successful completion.

-

1, a failure.

-

a specific error code.

|

error

|

errorMessage

|

The description of the error code. Not all error codes have an error message.

|

error

## Examples

### Sample Request

```
DELETE <webservice>/StoragePolicy/5642/Copy/10 HTTP/1.1
Host: client.mydomain.com
Accept: application/xml
Authtoken: QSDK 38568012f4d1e8ee1841d283a47aa3ba78e124ea58354b5fc6
0f4dab8a63347d05cf5552484dafda3bfa4c5db84e580b1cb37bcf8e65b39f7f
8549a443e6f78a2c7be3f31b3d845e24776c835e498e8e883bb40c46bd15af4f
40ca94e823acedcdd4e9659e74b34a07a85c4586cd2ed914b6dce015874783ef7
68fda78183a4208930954a377f66eb56c8b92cexampl4s437a19317ca6ce7f323
3d5a01aca35dbad93468b833f2cf71010809006a937670adce711ca8be46638e8
```

### Sample Response

```
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<App_GenericArchiveGroupResp responseType="0">
<error errorCode="0"/>
</App_GenericArchiveGroupResp>
```

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
