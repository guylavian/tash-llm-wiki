---
title: "Working with Events and Alarms"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-2c022ed8-075e-48f1-8f0c-648f038af68a-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2C022ED8-075E-48F1-8F0C-648F038AF68A.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "NSX-T Data Center provides alarms to call your attention to events that can potentially affect performance and system operation. Alarms provide detailed event information such as which component is affected, the type of event, and then recommends a corrective action. For example,"
---

# Working with Events and Alarms

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2C022ED8-075E-48F1-8F0C-648F038AF68A.html (capture: 2024-12-19, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-T-Data-Center/3.0/administration/GUID-2C022ED8-075E-48F1-8F0C-648F038AF68A.html (VMware NSX-T Data Center documentation, fetched 2024-12-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

NSX-T Data Center provides alarms to call your attention to events that can potentially affect performance and system operation. Alarms provide detailed event information such as which component is affected, the type of event, and then recommends a corrective action.

For example, one of the NSX Edge nodes can be experiencing unusually high CPU usage or low available disk space.

Note: Alarms are system events with a severity level greater than LOW.

If an alarm (for example, Certificate About to Expire) is raised and later a higher-severity alarm (for example, Certificate Expired) is raised about the same issue, the lower-severity alarm is not automatically resolved. You must take the recommended action to resolve the alarm.

Alarm information displays in several locations within the NSX Manager interface.

**

#####

#####

:

#####

|

x

#####

" "?
