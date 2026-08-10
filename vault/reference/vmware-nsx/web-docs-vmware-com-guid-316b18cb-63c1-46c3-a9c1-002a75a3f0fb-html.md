---
title: "Enable and Disable L2 VPN Path MTU Discovery"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-316b18cb-63c1-46c3-a9c1-002a75a3f0fb-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-316B18CB-63C1-46C3-A9C1-002A75A3F0FB.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can enable or disable the L2 VPN path MTU (PMTU) discovery feature using CLI commands. By default L2 VPN PMTU discovery is enabled. Prerequisites You must have the user name and password for the admin account to log in to the NSX Edge node. Procedure 1. Log in with admin priv"
---

# Enable and Disable L2 VPN Path MTU Discovery

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-316B18CB-63C1-46C3-A9C1-002A75A3F0FB.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-316B18CB-63C1-46C3-A9C1-002A75A3F0FB.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can enable or disable the L2 VPN path MTU (PMTU) discovery feature using CLI commands. By default L2 VPN PMTU discovery is enabled.

## Prerequisites

You must have the user name and password for the admin account to log in to the NSX Edge node.

## Procedure

1. Log in with admin privileges to the CLI of the NSX Edge node .
2. To check the status of the L2 VPN PMTU discovery feature, use the following command.

```
Nsxedge> get dataplane l2vpn-pmtu config
```

If the feature is enabled, you see the following output: l2vpn_pmtu_enabled : True.

If the feature is disabled, you see the following output: l2vpn_pmtu_enabled : False.

3. To disable the L2 VPN PMTU discovery feature, use the following command.

```
nsxedge> set dataplane l2vpn-pmtu disabled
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
