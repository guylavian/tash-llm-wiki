---
title: "Configure a Firewall Exclusion List"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-12617811-d760-48ef-a58e-8cb4aa227b21-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-12617811-D760-48EF-A58E-8CB4AA227B21.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "A logical port, logical switch, or NSGroup can be excluded from a firewall rule. After you've created a section with firewall rules you may want to exclude an NSX-T Data Center appliance port from the firewall rules. Note: NSX-T Data Center automatically adds NSX Manager and NSX"
---

# Configure a Firewall Exclusion List

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-12617811-D760-48EF-A58E-8CB4AA227B21.html (capture: 2022-06-09, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/2.5/administration/GUID-12617811-D760-48EF-A58E-8CB4AA227B21.html (VMware NSX-T Data Center documentation, fetched 2022-06-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

A logical port, logical switch, or NSGroup can be excluded from a firewall rule.

##

After you've created a section with firewall rules you may want to exclude an NSX-T Data Center appliance port from the firewall rules.

Note: NSX-T Data Center automatically adds NSX Manager and NSX Edge node virtual machines to the firewall exclusion list.

## Procedure

1. Select Advanced Networking & Security > Security > Distributed Firewall > Exclusion List > Add.
2. Select a type and an object. The available types are Logical Port, Logical Switch, and NSGroup.
3. Click OK.
4. To remove an object from the exclusion list, select the object and click Delete on the menu bar.

**

#####

#####

:

#####

|

x

#####

" "?
