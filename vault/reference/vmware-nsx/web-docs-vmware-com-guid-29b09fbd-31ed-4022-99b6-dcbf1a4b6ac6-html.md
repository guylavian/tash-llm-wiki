---
title: "Configure DNS Servers"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-29b09fbd-31ed-4022-99b6-dcbf1a4b6ac6-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-29B09FBD-31ED-4022-99B6-DCBF1A4B6AC6.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can configure external DNS servers to which NSX Edge can relay name resolution requests from clients. NSX Edge will relay client application requests to the DNS servers to fully resolve a network name and cache the response from the servers. Procedure 1. Log in to the vSphere"
---

# Configure DNS Servers

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-29B09FBD-31ED-4022-99B6-DCBF1A4B6AC6.html (capture: 2021-12-07, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Data-Center-for-vSphere/6.2/com.vmware.nsx.admin.doc/GUID-29B09FBD-31ED-4022-99B6-DCBF1A4B6AC6.html (VMware NSX documentation, fetched 2021-12-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can configure external DNS servers to which NSX Edge can relay name resolution requests from clients. NSX Edge will relay client application requests to the DNS servers to fully resolve a network name and cache the response from the servers.

## Procedure

1. Log in to the vSphere Web Client.
2. Click Networking & Security and then click NSX Edges.
3. Double-click a NSX Edge.
4. Click the Manage tab and then click the Settings tab.
5. In the DNS Configuration panel, click Change.
6. Click Enable DNS Service to enable the DNS service.
7. Type IP addresses for both DNS servers.
8. Change the default cache size if required.
9. Click Enable Logging to log DNS traffic and select the log level.

Generated logs are sent to the syslog server.

10. Click Ok.

**

#####

#####

:

#####

|

x

#####

" "?
