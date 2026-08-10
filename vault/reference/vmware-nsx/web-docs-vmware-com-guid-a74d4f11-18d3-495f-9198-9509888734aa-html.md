---
title: "Debugging BGP-based Service Engine Configurations"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-a74d4f11-18d3-495f-9198-9509888734aa-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/21.1.4/Configuration_Guide/GUID-A74D4F11-18D3-495F-9198-9509888734AA.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "How to check if a BGP session doesn’t come up: 1. Doublecheck the configuration on the router and NSX Advanced Load Balancer. Make sure that the peer IPs, subnets, and AS numbers are correct. 2. Verify the MD5 passwords are the same on the router and NSX Advanced Load Balancer. 3"
---

# Debugging BGP-based Service Engine Configurations

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/21.1.4/Configuration_Guide/GUID-A74D4F11-18D3-495F-9198-9509888734AA.html (capture: 2023-02-01, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/21.1.4/Configuration_Guide/GUID-A74D4F11-18D3-495F-9198-9509888734AA.html (VMware NSX documentation, fetched 2023-02-01)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

How to check if a BGP session doesn’t come up:

1.

Doublecheck the configuration on the router and NSX Advanced Load Balancer. Make sure that the peer IPs, subnets, and AS numbers are correct.

2.

Verify the MD5 passwords are the same on the router and NSX Advanced Load Balancer.

3.

Run “show serviceengine bgp” to determine the state of the BGP session initiated by the NSX Advanced Load Balancer SE.

4.

Verify there are no ACLs/route maps on the router preventing the sessions/advertisements.

5.

Additionally, if needed, check the packet capture using tcpdump (tcpdump -M ) on the router and check BGP negotiations.

**

#####

#####

:

#####

|

x

#####

" "?
