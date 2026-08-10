---
title: "Introduction"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-introduction-htm-tocpath-3
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Introduction.htm?tocpath=_____3
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Introduction Quantum Maestro Orchestrator A scalable Network Security System that connects multiple Check Point Security Appliances into a unified system. Synonyms:"
---

# Introduction

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Introduction.htm?tocpath=_____3 (capture: 2024-10-13, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Introduction.htm?tocpath=_____3 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2024-10-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Introduction

Quantum Maestro Orchestrator A scalable Network Security System that connects multiple Check Point Security Appliances into a unified system. Synonyms: Orchestrator, Quantum Maestro Orchestrator, Maestro Hyperscale Orchestrator. Acronym: MHO. is a scalable Network Security System built to secure the largest networks in the world by orchestrating See "Maestro Orchestrator". multiple Check Point Security Appliances into a unified system.

The Quantum Maestro Orchestrator provides:

-

Security of infinite scale

-

Redundancy - Quantum Maestro Orchestrator automatically distributes traffic between the Security Appliances assigned to Security Groups A logical group of Security Appliances that provides Active/Active cluster functionality. A Security Group can contain one or more Security Appliances. Security Groups work separately and independently from each other. To the production networks, a Security Group appears a single Security Gateway. Every Security Group contains: (A) Applicable Uplink ports, to which your production networks are connected; (B) Security Appliances (the Quantum Maestro Orchestrator determines the applicable Downlink ports automatically); (C) Applicable management port, to which the Check Point Management Server is connected.

-

Ability to connect more Security Appliances and use their resources easily in the existing Security Groups

## Overview

Quantum Maestro Orchestrator 1U systems are ideal for leaf and spine data center network solutions that provide maximum flexibility, with port speeds from 1 Gbit/sec to 100 Gbit/sec per port, and port density that enables full rack connectivity to any server at any speed. The ports allow a variety of blocking ratios that suit all application requirements.

Quantum Maestro Orchestrator 1U systems enable the use of 1, 10, 40 and 100 GbE port speeds in a large scale without the need to change power infrastructure facilities.

## Shipping Carton Contents

This section describes the contents of the shipping carton.

Table: Shipping Carton Contents
|

Item

|

Description

|

Appliance

|

Quantum Maestro Orchestrator

|

Rack Mounting Accessories

|

-

2 static (fixed) rack mount rails

-

2 rack mount blades

-

2 rack mount ears

-

8 M6 standard cage nuts

-

8 M6 standard pan-head Phillips screws

-

4 flat head Phillips screws with a round patch

(6-32x1/4", 100-Deg, Patch 360)

|

Cables and Adapters

|

-

2 power cables (Type C13-C14)

-

2 cable retainers

-

1 DB9 to RJ45 serial console cable

-

1 DAC cable Direct Attach Copper cable. A form of the high-speed shielded twinax copper cable with pluggable transceivers on both ends. Used to connect to network devices (switches, routers, or servers)., 3m

|

Documentation

|

-

Quick Start Guide

-

Port Mapping

-

User license agreement

Notes:

-

DB9 connectors are also known as DE9 connectors.

-

Before installing your new Quantum Maestro Orchestrator, unpack it and check the parts list to make sure that all the parts are in the package.

Check the parts for visible damage that may have occurred during shipping.

## Features

-

Throughput and processing capacity:

-

MHO-175 - Throughput of up to 3200 Gbit/sec and processing capacity up to 4.76 Bpps

-

MHO-170 - Throughput of up to 3200 Gbit/sec and processing capacity up to 4.76 Bpps

-

MHO-140 - Throughput of up to 1280 Gbit/sec and processing capacity up to 2.97 Bpps

-

Flat latency in the cut-through mode:

-

MHO-175 - 425 ns

-

MHO-170 - 300 ns

-

MHO-140 - 300 ns

-

Speeds of 1, 10, 40, and 100 GbE

-

Dynamically-shared, flexible packet buffering:

-

MHO-175 - 42 MB

-

MHO-170 - 16 MB

-

MHO-140 - 16 MB

-

Lowest power, under 5 W per 100 GbE port

-

Enhanced scalability

-

1+1 hot-swappable power supplies

-

4 N+1 hot-swap fans

-

Color coded PSUs and fans

## Speed and Throughput

The table below lists maximum throughput and interface speed for each Quantum Maestro Orchestrator model:

|

Orchestrator
Model

|

10 GbE
SFP28 Interfaces

|

40 / 100 GbE
QSFP28 Interfaces

|

Maximal
Throughput

|

MHO-175

|

128

(use QSFP to SFP
breakout cables An optical fiber cable that contains several jacketed simplex optical fibers that are packaged together inside an outer jacket. Synonyms: Fanout cable, Fan-Out cable, Splitter cable.)

|

32

|

3.2 Tbit/sec

|

MHO-170

|

64

(use QSFP to SFP
breakout cables)

|

32

|

3.2 Tbit/sec

|

MHO-140

|

Total 64

48 SFP+ 8 QSFP28

(use QSFP to SFP
breakout cables)

|

8

|

1.28 Tbit/sec

Quantum Maestro Orchestrator supports different interfaces and speed rates when you use QSFP to SFP adapters, or hybrid cables. For more information, see Splitting the Ports with Breakout Cables.

## Ports, Power Supply Units, and Fan Units

|

Orchestrator Model

|

MGMT Ports

|

USB Ports

|

Console Ports

|

PSUs

|

Fans

|

MHO-175

|

1 on the front panel

|

1 on the front panel

|

1 on the front panel

|

2 units

|

4 units

|

MHO-170

|

1 on the front panel

|

1 on the front panel

|

1 on the front panel

|

2 units

|

4 units

|

MHO-140

|

2 on the rear panel

|

1 on the rear panel

|

1 on the rear panel

|

2 units

|

4 units

18 July 2024 [© 2019 - 2024 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
