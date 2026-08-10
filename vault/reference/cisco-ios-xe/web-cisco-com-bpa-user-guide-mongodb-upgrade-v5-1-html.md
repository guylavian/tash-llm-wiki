---
title: "BPA User Guide MongoDB Upgrade v5.1 - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-bpa-user-guide-mongodb-upgrade-v5-1-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/bpa/reference/bpa-user-guide-mongodb-upgrade-v5-1.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - BPA User Guide MongoDB Upgrade v5.1 Available Languages Updated:September 23, 2025 Document ID:1758553480097147 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as l"
---

# BPA User Guide MongoDB Upgrade v5.1 - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/bpa/reference/bpa-user-guide-mongodb-upgrade-v5-1.html (capture: 2026-04-12, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/bpa/reference/bpa-user-guide-mongodb-upgrade-v5-1.html (Cisco support tech notes & troubleshooting docs, fetched 2026-04-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# BPA User Guide MongoDB Upgrade v5.1

### Available Languages

Updated:September 23, 2025 Document ID:1758553480097147

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

BPA User Guide MongoDB Upgrade

- Introduction
- Updating Versions
- Depreciating Variables
- Removing Callback
- Updating the Delete Query
- Updating Query Changes
- Updating the db.addUser() Function
- Updating Methods
- Updating GridFS

## Introduction

BPA v4.1.2 includes an upgrade to MongoDB v7, as MongoDB v5 is approaching end of life. This document provides details for upgrading the MongoDB version in microservices.

## Updating Versions

Update the following package versions in microservices:

- “mongodb”: “^3.1.13” to “mongodb”: “^6.8.0”
- “mongoose”: “5.8.7” to “mongoose”: “^8.5.1”

## Depreciating Variables

The following variables are deprecated in MongoDB v7:

- ssl
- useNewUrlParser
- useUnifiedTopology
- useFindAndModify
- useCreateIndex
- sslValidate

Replace **ssl** with **tls** as shown in the following example:

```
if (process.env.MONGO_SSL == "true") {
//options.ssl = true;
options.tls = true;
options.tlsAllowInvalidCertificates = true;
}
```

## Removing Callback

Callback in MongoDB queries has been deprecated in MongoDB v7. The updated query displays in green below.

## Updating the Delete Query

After performing the delete query, the response variable should use *deletedCount* in place of *n* (e.g., replace *result.n* with *result.deletedCount*).

## Updating Query Changes

After performing the update operation, the response variable should use *modifiedCount* in place of *n/nModified* (e.g., Replace *devices.n / devices.nModified* to *devices.modifiedCount* in as shown below).

## Updating the db.addUser() Function

Replace the *db.addUser()* function with *db.command(createUse: “username”)* as shown in the following example.

## Updating Methods

Update the following methods deprecated in MongoDB v7 as indicated below.

| Deprecated Method | New Method
| update | updateOne or updateMany
| remove | delete or deleteMany
| count | countDocuments
| findOneAndRemove | findOneAndDelete

## Updating GridFS

In MongoDB v7, the GridFSBucket class is used to interact with GridFS, a specification for storing and retrieving large files. The GridFSBucket class provides methods to upload, download, and manage files in GridFS.

Replace *gridfs-stream* by importing GridFSBucket from MongoDB. Refer to the following images to view the changes.

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 23-Sep-2025 | Initial Release

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
