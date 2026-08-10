---
title: "Add an L2 VPN Client Session"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-4c59f6fa-4334-4488-9a0c-2260b9fa3d9f-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4C59F6FA-4334-4488-9A0C-2260B9FA3D9F.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You must add an L2 VPN Client session after creating an L2 VPN Client service, and attach it to an existing segment. The following steps use the L2 VPN Sessions tab on the NSX Manager UI to create an L2 VPN Client session. You also select an existing local endpoint and segment to"
---

# Add an L2 VPN Client Session

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4C59F6FA-4334-4488-9A0C-2260B9FA3D9F.html (capture: 2022-08-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-4C59F6FA-4334-4488-9A0C-2260B9FA3D9F.html (VMware NSX-T Data Center documentation, fetched 2022-08-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You must add an L2 VPN Client session after creating an L2 VPN Client service, and attach it to an existing segment.

##

The following steps use the L2 VPN Sessions tab on the NSX Manager UI to create an L2 VPN Client session. You also select an existing local endpoint and segment to attach to the L2 VPN Client session.

Note:

You can also add an L2 VPN Client session immediately after you have successfully configured the L2 VPN Client service. Click Yes when prompted to continue with the L2 VPN Client configuration and select Sessions > Add Sessions on the Add L2 VPN Client panel. The first few steps in the following procedure assume you selected No to the prompt to continue with the L2 VPN Client configuration. If you selected Yes, proceed to step 3 in the following steps to guide you with the rest of the L2 VPN Client session configuration.

## Prerequisites

- You must have configured an L2 VPN Client service before proceeding. See Add an L2 VPN Client Service.
- Obtain the IP addresses information for the local IP and remote IP to use with the L2 VPN Client session you are adding.
- Obtain the peer code that was generated during the L2 VPN server configuration. See Download the Remote Side L2 VPN Configuration File.
- Obtain the name of the existing segment you want to attach to the L2 VPN Client session you are creating. See Add a Segment.

## Procedure

1. From your browser, log in with admin privileges to an NSX Manager at https://<nsx-manager-ip-address>.
2. Select the Networking > VPN > L2 VPN Sessions.
3. Select Add L2 VPN Session > L2 VPN Client.
4. Enter a name for the L2 VPN Client session.
5. From the VPN Service drop-down menu, select the L2 VPN Client service with which the L2 VPN session is to be associated. Note: If you are adding this L2 VPN Client session from the Set L2VPN Client Sessions dialog box, the L2 VPN Client service is already indicated above the Add L2 Session button.
6. In the Local IP address text box, enter the IP address of the L2 VPN Client session.
7. Enter the remote IP address of the IPSec tunnel to be used for the L2 VPN Client session.
8. In the Peer Configuration text box, enter the peer code generated when you configured the L2 VPN Server service.
9. Enable or disable Admin Status. By default, the value is set to Enabled, which means the L2 VPN Server session is to be configured down to the NSX Edge node.
10. Click Save and click Yes when prompted if you want to continue with the VPN service configuration.
11. Attach an existing segment to the L2 VPN Client session.

1. Select Segments > Add Segments.
2. In the Set Segments dialog box, click Add Segment.
3. From the Segment drop-down menu, select the VNI-based or VLAN-based segment you want to attach to the L2 VPN Client session.
4. Enter a unique value in the VPN Tunnel ID that is used to identify the segment that you selected.
5. Click Close.

12. To finish the L2 VPN Client session configuration, click Close Editing.

## Results

In the VPN Services tab, the sessions count is updated for the L2 VPN Client service that you configured.

**

#####

#####

:

#####

|

x

#####

" "?
