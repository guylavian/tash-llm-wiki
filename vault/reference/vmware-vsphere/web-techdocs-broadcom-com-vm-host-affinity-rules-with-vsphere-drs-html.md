---
title: "VM-Host Affinity Rules with vSphere DRS"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-vm-host-affinity-rules-with-vsphere-drs-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/2-0/vm-host-affinity-rules-with-vsphere-drs.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "A VM-Host affinity rule specifies whether or not the members of a selected virtual machine DRS group can run on the members of a specific host DRS group. This topic describes using affinity rules for DRS. You can also use affinity rules without DRS.Unlike a VM-VM affinity rule, w"
---

# VM-Host Affinity Rules with vSphere DRS

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/2-0/vm-host-affinity-rules-with-vsphere-drs.html (capture: 2025-01-11, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/2-0/vm-host-affinity-rules-with-vsphere-drs.html (Broadcom TechDocs — VMware vSphere, fetched 2025-01-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A VM-Host affinity rule specifies whether or not the members of a selected virtual machine DRS group can run on the members of a specific host DRS group. This topic describes using affinity rules for DRS. You can also use affinity rules without DRS.Unlike a VM-VM affinity rule, which specifies affinity (or anti-affinity) between individual virtual machines, a VM-Host affinity rule specifies an affinity relationship between a group of virtual machines and a group of hosts. There are 'required' rules (designated by "must") and 'preferential' rules (designated by "should".)A VM-Host affinity rule includes the following components.

- One virtual machine DRS group.
- One host DRS group.
- A designation of whether the rule is a requirement ("must") or a preference ("should") and whether it is affinity ("run on") or anti-affinity ("not run on").

Because VM-Host affinity rules are cluster-based, the virtual machines and hosts that are included in a rule must all reside in the same cluster. If a virtual machine is removed from the cluster, it loses its DRS group affiliation, even if it is later returned to the cluster.

---

Content feedback and comments
