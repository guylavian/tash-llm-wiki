---
title: "Attempts to Authenticate User Fail with an Error"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-0ab0df93-11c7-4686-abdc-e06b25d356f2-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-0AB0DF93-11C7-4686-ABDC-E06B25D356F2.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Problem When attempting to set VM permissions without setting up enterprise federation, you might see an error similar to the following: `Unsupported vCenter version- Please upgrade the vCenter to 7.0.3g or select a vCenter 7.03.g or above to create VM` If your vCenter version is"
---

# Attempts to Authenticate User Fail with an Error

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-0AB0DF93-11C7-4686-ABDC-E06B25D356F2.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere+/services/vsphereplus-using-managing/GUID-0AB0DF93-11C7-4686-ABDC-E06B25D356F2.html (VMware vSphere documentation (docs.vmware.com), fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

## Problem

When attempting to set VM permissions without setting up enterprise federation, you might see an error similar to the following:

`Unsupported vCenter version- Please upgrade the vCenter to 7.0.3g or select a vCenter 7.03.g or above to create VM`

If your vCenter version is 7.0 Update 3g or later, you might see an error similar to the following:

`Failed to authenticate user`

## Cause

This issue occurs when enterprise federation is not set for your domain.

## Solution

Ensure that the Active Directory (AD), that contains the vCenter roles and privileges, is federated with VMware Cloud Services. See the [Setting Up Enterprise Federation with VMware Cloud Services](https://docs.vmware.com/en/VMware-Cloud-services/services/setting-up-enterprise-federation-cloud-services/GUID-76FAECB3-CFAA-461E-B9C9-2A49C39CD17F.html) guide.

**

#####

#####

:

#####

|

x

#####

" "?
