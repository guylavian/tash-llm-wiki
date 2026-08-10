---
title: "Adding Required HMAC to the Allowed HMACs Lists using NSX Advanced Load Balancer UI"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-0b5fe8dd-cab8-4c03-a88f-7d153560674c-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-0B5FE8DD-CAB8-4C03-A88F-7D153560674C.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Sometimes the virtual machine (VM) for the NSX Advanced Load Balancer Controller is accessible through the UI but is not accessible through SSH, for example, Putty (Windows) and Microsoft Certification Test Tool for Azure (Windows). By default, NSX Advanced Load Balancer does not"
---

# Adding Required HMAC to the Allowed HMACs Lists using NSX Advanced Load Balancer UI

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-0B5FE8DD-CAB8-4C03-A88F-7D153560674C.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/22.1/Administration_Guide/GUID-0B5FE8DD-CAB8-4C03-A88F-7D153560674C.html (VMware NSX documentation, fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Sometimes the virtual machine (VM) for the NSX Advanced Load Balancer Controller is accessible through the UI but is not accessible through SSH, for example, Putty (Windows) and Microsoft Certification Test Tool for Azure (Windows).

By default, NSX Advanced Load Balancer does not allow hmac-sha1-96 for management access to NSX Advanced Load Balancer Controller and Service Engines. To access the NSX Advanced Load Balancer Controller through an SSH Client (for example, Putty), which needs to use hmac-sha1-96, add hmac-sha1-96 to the Allowed HMACs using UI. If there is no entry in the Allowed HMACs, all the default HMACs are allowed.

1.

Navigate to Administration > System Settings, and click edit.

2.

Under Access, add hmac-sha1-96 to the Allowed HMACs option.

3.

Click Save.

Once the required HMAC is allowed for the management access to the NSX Advanced Load Balancer Controller, SSH will be accessible to the various SSH clients. For the list of allowed HMACs for the management access of the NSX Advanced Load Balancer Controller, see Restricting the Allowed HMACs.

**

#####

#####

:

#####

|

x

#####

" "?
