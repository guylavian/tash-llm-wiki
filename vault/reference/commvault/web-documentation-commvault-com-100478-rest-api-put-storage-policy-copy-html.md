---
title: "REST API - PUT Storage Policy Copy"
type: reference
domain: commvault
slug: web-documentation-commvault-com-100478-rest-api-put-storage-policy-copy-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/100478_rest_api_put_storage_policy_copy.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF REST API - PUT Storage Policy Copy ** PDF this page PDF more pages **Updated Tuesday, October 09, 2018 On this page ** This operation updates a storage policy copy. To create a storage policy copy, see REST API -"
---

# REST API - PUT Storage Policy Copy

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/100478_rest_api_put_storage_policy_copy.html (capture: 2023-09-24, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/100478_rest_api_put_storage_policy_copy.html (Commvault product documentation, fetched 2023-09-24)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# REST API - PUT Storage Policy Copy

**

PDF this page PDF more pages

**Updated Tuesday, October 09, 2018

## On this page **

This operation updates a storage policy copy. To create a storage policy copy, see REST API - POST Storage Policy Copy.

## Request

### Syntax

-

XML

```
PUT <webservice>/V2/StoragePolicy/{storagePolicyId}/Copy/{copyId}
Host: <host name>
Accept: application/xml
Authtoken: <authentication token>
Content-type: application/xml
<UpdateCopy.xml>
```

-

JSON

```
PUT <webservice>/V2/StoragePolicy/{storagePolicyId}/Copy/{copyId}
Host: <host name>
Accept: application/xml
Authtoken: <authentication token>
Content-type: application/xml
<UpdateCopy.json>
```

where *<webservice>* is the root path that routes the API requests to the Web Server.

For more information, see [Available Web Services for REST API](https://documentation.commvault.com/v11/essential/45592.htm).

### Request Body

|

Name

|

Description

|

Required

|

storagePolicyId

|

The system generated ID assigned to the parent storage policy in which the copy must be created. To retrieve the storage policy ID, you can use the POST Storage Policy Copy API.

|

Yes

|

storagepolicy

|

The name of the storage policy.

|

Yes

|

copyId

|

The system-generated ID of the copy.

|

Yes

|

mediaagent

|

The name of the MediaAgent that is associated with the storage policy.

|

Yes

|

library

|

The name of the library that is associated with the storage policy.

|

Yes

|

drivepool

|

The name of the drive pool that is associated with the storage policy.

|

No

|

scratchpool

|

The name of the scratch pool that is associated with the storage policy.

|

No

|

incstoragepolicy

|

The name of the incremental storage policy that is associated with the storage policy.

|

No

|

deduppath

|

The path of the deduplication database.

|

No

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

## Examples

### Sample Request

**XML**

```
PUT <webservice>/V2/StoragePolicy/1716/Copy/236 HTTP/1.1
Host: client.mydomain.com
Accept: application/xml
Authtoken: QSDK 38568012f4d1e8ee1841d283a47aa3ba78e124ea58354b5fc6
0f4dab8a63347d05cf5552484dafda3bfa4c5db84e580b1cb37bcf8e65b39f7f
8549a443e6f78a2c7be3f31b3d845e24776c835e498e8e883bb40c46bd15af4f
40ca94e823acedcdd4e9659e74b34a07a85c4586cd2ed914b6dce015874783ef7
68fda78183a4208930954a377f66eb56c8b92cexampl4s437a19317ca6ce7f323
3d5a01aca35dbad93468b833f2cf71010809006a937670adce711ca8be46638e8
<App_UpdateStoragePolicyCopyReq>
<storagePolicyCopyInfo>
<throttleNetworkBandWidthMBHR/>
<StoragePolicyCopy>
<copyName>Copy1</copyName>/>
<storagePolicyName>SP1</storagePolicyName>
</StoragePolicyCopy>
<copyFlags>
<archiveCheckAll>2</archiveCheckAll>
<archiveCheckFull>2</archiveCheckFull>
<preserveEncryptionModeAsInSource>2</preserveEncryptionModeAsInSource>
<auxCopyReencryptData>1</auxCopyReencryptData>
<storePlainText>2</storePlainText>
<encryptOnNetworkUsingSelectedCipher>2</encryptOnNetworkUsingSelectedCipher>
<storeKeyOnMedia>2</storeKeyOnMedia>
</copyFlags>
<dataEncryption>
<encryptData>1</encryptData>
<encryptionType>TWOFISH</encryptionType>/>
<encryptionKeyLength>128</encryptionKeyLength>/>
</dataEncryption>
</storagePolicyCopyInfo>
</App_UpdateStoragePolicyCopyReq>
```

**JSON**

```
PUT <webservice>/V2/StoragePolicy/1716/Copy/236 HTTP/1.1
Host: client.mydomain.com
Accept: application/xml
Authtoken: QSDK 38568012f4d1e8ee1841d283a47aa3ba78e124ea58354b5fc6
0f4dab8a63347d05cf5552484dafda3bfa4c5db84e580b1cb37bcf8e65b39f7f
8549a443e6f78a2c7be3f31b3d845e24776c835e498e8e883bb40c46bd15af4f
40ca94e823acedcdd4e9659e74b34a07a85c4586cd2ed914b6dce015874783ef7
68fda78183a4208930954a377f66eb56c8b92cexampl4s437a19317ca6ce7f323
3d5a01aca35dbad93468b833f2cf71010809006a937670adce711ca8be46638e8
{"storagePolicyCopyInfo":{"copyType":1,"active":1,"isDefault":0,"isSnapCopy":0,"isMirrorCopy":0,"throttleNetworkBandWidthMBHR":0,"copyPrecedence":3,"spareMediaGroup":{"spareMediaGroupId":0,"spareMediaGroupName":""},"sourceCopy":{"copyId":236,"copyName":"Copy1"},"dedupeFlags":{},"storagePool":{"storagePoolName":"","storagePoolId":0},"retentionRules":{"retainBackupDataForCycles":4,"jobs":0,"retainArchiverDataForDays":-1,"retainBackupDataForDays":30,"retentionFlags":{"dirtyExtendedRetention":1,"enableDataAging":1}},"StoragePolicyCopy":{"copyId":236,"copyName":"Copy1", "storagePolicyName":"SP1"},"extendedFlags":{},"drivePool":{"drivePoolName":"DrivePool(AUTOV11MA)13728","drivePoolId":13728},"copyFlags":{"roundRobbinDataPath":1,"auxCopyReencryptData":1,"storeKeyOnMedia":1,"autoAddDataPaths":1},"dataEncryption":{"encryptionKeyLength":128,"encryptData":1,"encryptionType":"twofish"},"library":{"libraryName":"new_auto","libraryId":13320},"startTime":{"time":-1},"mediaAgent":{"mediaAgentId":3,"mediaAgentName":"MA1"}}}
```

### Sample Response

**XML**

```
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<App_GenericArchiveGroupResp responseType="0">
<error errorCode="0"/>
</App_GenericArchiveGroupResp>
```

**JSON**

```
<?xml version="1.0" encoding="UTF-8" standalone="no" ?>
<App_GenericArchiveGroupResp responseType="0">
<error errorCode="0"/>
</App_GenericArchiveGroupResp>
```

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
