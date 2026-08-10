---
title: "Account Lockout"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-99baed85-d754-4589-9050-72a1ab528c10-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-99BAED85-D754-4589-9050-72A1AB528C10.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "After five consecutive failed login attempts, the administrator account is locked for 15 minutes. For NSX Manager, NSX Controller, and NSX Edge nodes the administrator account is locked out for 15 minutes after the fifth consecutive failed login attempt. To reset the locked accou"
---

# Account Lockout

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-99BAED85-D754-4589-9050-72A1AB528C10.html (capture: 2021-04-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/1.1/com.vmware.nsxt.admin.doc/GUID-99BAED85-D754-4589-9050-72A1AB528C10.html (VMware NSX-T Data Center documentation, fetched 2021-04-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

After five consecutive failed login attempts, the administrator account is locked for 15 minutes.

For NSX Manager, NSX Controller, and NSX Edge nodes the administrator account is locked out for 15 minutes after the fifth consecutive failed login attempt. To reset the locked account, wait 15 minutes to login again. This behavior is intentional, in that it prevents an attacker from learning of the existence of an account by observing the change in login failure messages from "incorrect password" to "account locked."

Note:

This applies to administrator logins via SSH, or via the console.

**

#####

#####

:

#####

|

x

#####

" "?
