---
title: "Select a Default Connectivity Strategy"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-2a5a2f99-fb26-4a0e-95da-ea9014cbfb5c-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-2A5A2F99-FB26-4A0E-95DA-EA9014CBFB5C.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can select a default connectivity strategy to enforce your security model. The default connectivity strategy creates either an allow-all (blacklist) or deny-all (whitelist) firewall policy on top of the other firewall rules you create, instead of having to modifying individua"
---

# Select a Default Connectivity Strategy

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-2A5A2F99-FB26-4A0E-95DA-EA9014CBFB5C.html (capture: 2022-06-26, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-2A5A2F99-FB26-4A0E-95DA-EA9014CBFB5C.html (VMware NSX-T Data Center documentation, fetched 2022-06-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can select a default connectivity strategy to enforce your security model.

The default connectivity strategy creates either an allow-all (blacklist) or deny-all (whitelist) firewall policy on top of the other firewall rules you create, instead of having to modifying individual rules. To set a default connectivity strategy, go to Distributed Firewall. At the top of the page, click the connectivity status to select another option.

Firewall policy and rules must have already been created to change the default selected connectivity strategy, and have it to go into effect immediately. If no policy or rules are created, the default connectivity strategy remains until a ploicy and rules are created.

The following options are available:

- Blacklist (with or without logging): This is the default option and creates an allow-all rule on the DFW.
- Whitelist (with or without logging): Creates a deny-all traffic firewall rule. Only communication from sites or applications that have been defined in firewall rules is allowed, and all other communication is denied access, including DHCP traffic.
- None: Select this option to disable both blacklisting or whitelisting of firewall rules. This is useful if you have a set of rules already configured using previous versions of NSX-T Data Center.

**

#####

#####

:

#####

|

x

#####

" "?
