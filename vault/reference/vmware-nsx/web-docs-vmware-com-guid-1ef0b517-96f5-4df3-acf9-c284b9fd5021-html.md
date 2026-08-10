---
title: "Configure Switch Address Bindings"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-1ef0b517-96f5-4df3-acf9-c284b9fd5021-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-1EF0B517-96F5-4DF3-ACF9-C284B9FD5021.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Address bindings allow a range of IP and MAC addresses and VLANs to be bound to switch. In SpoofGuard, address bindings provide the allowed MAC/VLAN/IP whitelist. With the corresponding SpoofGuard enabled, SpoofGuard ensures that the specified address bindings are enforced in the"
---

# Configure Switch Address Bindings

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-1EF0B517-96F5-4DF3-ACF9-C284B9FD5021.html (capture: 2021-05-11, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.1/com.vmware.nsxt.admin.doc/GUID-1EF0B517-96F5-4DF3-ACF9-C284B9FD5021.html (VMware NSX-T Data Center documentation, fetched 2021-05-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Address bindings allow a range of IP and MAC addresses and VLANs to be bound to switch.

In SpoofGuard, address bindings provide the allowed MAC/VLAN/IP whitelist. With the corresponding SpoofGuard enabled, SpoofGuard ensures that the specified address bindings are enforced in the data path.

## Procedure

1. In NSX Manager, navigate to Switching > Switches.
2. Click the logical switch to which you want apply address binding.

In the right-hand window the switch summary appears.

3. Under the Summary tab, expand Address Bindings.
4. Click Add.

The Add Address Binding dialogue box appears.

5. Enter the MAC addresses and the IP range of the switch (and VLAN if applicable) in the switch address binding.

After the IP range/subnet is specified, the data path will apply bindings across all ports on the switch.

6. Click Save.

## What to do next

Now you'll Configure a SpoofGuard Switching Profileand add the address bindings to the SpoofGuard whitelist.

**

#####

#####

:

#####

|

x

#####

" "?
