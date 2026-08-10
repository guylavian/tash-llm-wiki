---
title: "Introduction"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-introduction-htm-2
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Introduction.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Introduction The Check Point CPView service runs on a Check Point server. For information about CPView, see [sk101878](https://support.checkpoint.com/results/sk/sk1"
---

# Introduction

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Introduction.htm (capture: 2026-02-18, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Introduction.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-02-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Introduction

The Check Point CPView service runs on a Check Point server. For information about CPView, see [sk101878](https://support.checkpoint.com/results/sk/sk101878).

Skyline quickly and efficiently monitors your Security Gateways with industry-standard software and protocols (OpenTelemetry, Prometheus Server, and Grafana Server).

Skyline provides an OpenTelemetry Agent for the Check Point CPView service.

This OpenTelemetry Agent collects and exports health metrics from CPView.

## Skyline Architecture

The Skyline architecture includes three primary components:

|

Component

|

Description

|

CPView OpenTelemetry Agent

|

Runs on Check Point servers.

A service that queries CPView at defined intervals, collects the metrics, and exports them to an OpenTelemetry Collector.

See [sk181615 - OpenTelemetry Agent (OtlpAgent) Release Updates](https://support.checkpoint.com/results/sk/sk181615).

|

OpenTelemetry Collector

|

Runs on Check Point servers.

An open-source service that receives metrics from multiple agents and exports them to an external endpoint (a different OpenTelemetry Collector or a Prometheus Remote-Write).

See [sk180522 - OpenTelemetry Collector (CPotelcol) Release Updates](https://support.checkpoint.com/results/sk/sk180522).

|

Storage Location

|

Third-party software that runs on an external server, to which an OpenTelemetry Collector sends the exported metrics.

The Prometheus Server receives data from the OpenTelemetry Collector, saves it in a Timeseries Database, and visualizes the data with visualization tools like Grafana.

Other third-party monitoring tools are also supported.

In addition, see [sk180521 - OpenTelemetry CPviewExporter Release Updates](https://support.checkpoint.com/results/sk/sk180521).

Logical Diagram:

## Skyline Requirements

See [sk178566](https://support.checkpoint.com/results/sk/sk178566) > section "**Requirements**".

## Skyline Downloads

See [sk178566](https://support.checkpoint.com/results/sk/sk178566) > section "**Downloads**".

## Skyline Known Limitations

See [sk178566](https://support.checkpoint.com/results/sk/sk178566) > section "**Known Limitations**".

## Skyline Configuration

See:

-

Skyline Configuration on Check Point Servers that run Gaia OS - Prometheus with Grafana

-

Skyline Configuration on Check Point Servers that run Gaia OS - Other Monitoring Tools

-

Skyline Configuration on Quantum Spark Appliances

## Skyline Troubleshooting and FAQ

See [sk179870](https://support.checkpoint.com/results/sk/sk179870).

## Skyline Metrics

See Skyline Metrics Repository.

07 December 2025 [© 2022 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
