---
title: "Add an L2 VPN Server Service"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-09c33946-663f-4070-913b-ba72771d4652-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-09C33946-663F-4070-913B-BA72771D4652.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "To configure an L2 VPN Server service, you must configure the L2 VPN service in server mode on the destination NSX Edge to which the L2 VPN client is to be connected. Procedure 1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address"
---

# Add an L2 VPN Server Service

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-09C33946-663F-4070-913B-BA72771D4652.html (capture: 2022-07-07, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-09C33946-663F-4070-913B-BA72771D4652.html (VMware NSX-T Data Center documentation, fetched 2022-07-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

To configure an L2 VPN Server service, you must configure the L2 VPN service in server mode on the destination NSX Edge to which the L2 VPN client is to be connected.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. **(Optional) ** If an IPSec VPN service does not exist yet on the Tier-0 gateway that you want to configure as the L2 VPN server, create the service using the following steps.

1. Navigate to the Networking > VPN > VPN Services tab and select Add Service > IPSec.
2. Enter a name for the IPSec VPN service.
3. From the Tier-0 Gateway drop-down menu, select a Tier-0 gateway to use with the L2 VPN server.
4. If you want to use values different from the system defaults, set the rest of the properties on the Add IPSec Service pane, as needed.
5. Click Save and when prompted if you want to continue configuring the IPSec VPN service, select No.

3. Navigate to the Networking > VPN > VPN Services tab and select Add Service > L2 VPN Server to create an L2 VPN server.
4. Enter a name for the L2 VPN server.
5. From the Tier-0 Gateway drop-down menu, select the same Tier-0 gateway that you used with the IPSec service you created a moment ago.
6. Enter an optional description for this L2 VPN server.
7. Enter a value for Tags if you want to include this service in a tag group.
8. Enable or disable the Hub & Spoke property. By default, the value is set to `Disabled`, which means the traffic received from the L2 VPN clients is only replicated to the segments connected to the L2 VPN server. If this property is set to `Enabled`, the traffic from any L2 VPN client is replicated to all other L2 VPN clients.
9. Click Save. After the new L2 VPN server is created successfully, you are asked whether you want to continue with the rest of the L2 VPN service configuration. If you click Yes, you are taken back to the Add L2 VPN Server pane and the Session link is enabled. You can use that link to create an L2 VPN server session or use the Networking > VPN > L2 VPN Sessions tab.

## What to do next

Configure an L2 VPN server session for the L2 VPN server that you configured using information in Add an L2 VPN Server Session as a guide.

**

#####

#####

:

#####

|

x

#####

" "?
