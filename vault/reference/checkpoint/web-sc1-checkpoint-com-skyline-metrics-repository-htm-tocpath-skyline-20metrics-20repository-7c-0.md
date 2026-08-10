---
title: "Skyline Metrics Repository"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-skyline-metrics-repository-htm-tocpath-skyline-20metrics-20repository-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-Metrics/Skyline-Metrics-Repository.htm?tocpath=Skyline%20Metrics%20Repository%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Skyline Metrics Repository This chapter contains a comprehensive list of all the data available from Skyline - exported from relevant devices using OpenTelemetry pr"
---

# Skyline Metrics Repository

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-Metrics/Skyline-Metrics-Repository.htm?tocpath=Skyline%20Metrics%20Repository%7C_____0 (capture: 2026-05-15, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-Metrics/Skyline-Metrics-Repository.htm?tocpath=Skyline%20Metrics%20Repository%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Skyline Metrics Repository

This chapter contains a comprehensive list of all the data available from Skyline - exported from relevant devices using OpenTelemetry protocols.

For each metric, a label representing the context is attached automatically (for example, VS ID in VSX).

To query, filter, and further analyze the trace data, each metric has a <key>:<value> pair known as "Attributes" or "Labels".

This pair represents the metadata of the metric.

Metric data may behave differently with time:

|

Behavior

|

Description

|

Constant

|

Data is not expected to change in the near future

|

Slow-Changing

|

Data might change in very slow intervals (for example, one time during a month)

|

Fast-Changing

|

Data is constantly changing

|

Accumulated

|

Data is accumulated based on a previous value until a restart

The sections below show:

-

Corresponding gauges in the Check Point utility CPView (see [sk101878](https://support.checkpoint.com/results/sk/sk101878)).

-

Summary table with the corresponding metric ID and applicable information about it.

References:

-

For the metric convention name, refer to [https://opentelemetry.io/docs/specs/semconv/general/metrics/](https://opentelemetry.io/docs/specs/semconv/general/metrics/).

-

For the metric types, refer to [https://uptrace.dev/opentelemetry/metrics.html](https://uptrace.dev/opentelemetry/metrics.html).

-

For the unit convention, refer to [https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/metrics.md#instrument-units](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/general/metrics.md#instrument-units).

04 May 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
