---
title: "Create a Region from Global Manager"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-334997ca-6eb5-4b3c-854e-1385cc5033b8-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-334997CA-6EB5-4B3C-854E-1385CC5033B8.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "Each location added to the Global Manager automatically becomes a region. You can also create customized regions. Use regions to create focused groups for security and networking policies. Some regions are created automatically after you onboard locations in Global Manager. You c"
---

# Create a Region from Global Manager

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-334997CA-6EB5-4B3C-854E-1385CC5033B8.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-334997CA-6EB5-4B3C-854E-1385CC5033B8.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Each location added to the Global Manager automatically becomes a region. You can also create customized regions.

Use regions to create focused groups for security and networking policies. Some regions are created automatically after you onboard locations in Global Manager. You can add more regions as necessary. Note: Each location can be a part of only one customized region. The following regions are added by default:

- A Global region including all the locations added to the Global Manager.
- One region for each location added to the Global Manager.

For existing regions, you can view the following information:

- Name of the region.
- Locations included in the region.
- Groups the region belongs to.
- Security/Network policies the region is a part of.

## Prerequisites

Refer to Security in NSX Federation for details on the implication of the span of regions and groups in creating and maintaining security policies and rules.

## Procedure

1. Select Inventory > Regions.
2. Click Add Region.
3. Provide the following information:
| Option | Description
| Name | Provide a name for the region, for example, EMEA, or APAC.
| Locations | Select the locations that you want to include in this region.
4. Click Save. The region with the specified locations is created.

## What to do next

Create Groups from Global Manager.

**

#####

#####

:

#####

|

x

#####

" "?
