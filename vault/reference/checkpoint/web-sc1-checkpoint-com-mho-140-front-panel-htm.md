---
title: "MHO-140 Front Panel"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-mho-140-front-panel-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/MHO-140-Front-Panel.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x MHO-140 Front Panel | | Important - This section describes the default configuration. It is possible to change the port type (Management, Uplink, and Downlink) in t"
---

# MHO-140 Front Panel

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/MHO-140-Front-Panel.htm (capture: 2026-05-21, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/MHO-140-Front-Panel.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# MHO-140 Front Panel

|

|

Important - This section describes the default configuration. It is possible to change the port type (Management, Uplink, and Downlink) in the Gaia Operating System on the Quantum Maestro Orchestrator A scalable Network Security System that connects multiple Check Point Security Appliances into a unified system. Synonyms: Orchestrator, Quantum Maestro Orchestrator, Maestro Hyperscale Orchestrator. Acronym: MHO.. See the ***[Maestro Administration Guide for your version](https://support.checkpoint.com/product/520)*** > Chapter *Configuring Security Groups* > Section *Configuration Procedure* > Section *Configuring Security Groups in Gaia Clish* > Section *Configuring the Port Settings*.

Legend
|

Item

|

Description

|

1

|

**Ports 1 - 4** (colored green), through which you manage the Security Groups A logical group of Security Appliances that provides Active/Active cluster functionality. A Security Group can contain one or more Security Appliances. Security Groups work separately and independently from each other. To the production networks, a Security Group appears a single Security Gateway. Every Security Group contains: (A) Applicable Uplink ports, to which your production networks are connected; (B) Security Appliances (the Quantum Maestro Orchestrator determines the applicable Downlink ports automatically); (C) Applicable management port, to which the Check Point Management Server is connected..

To these ports you connect:

-

Check Point Management Servers.

-

Clients, from which you connect to the Gaia Operating System (Gaia Portal and Gaia Clish) on the Security Appliances connected to the Downlink ports Interfaces on the Quantum Maestro Orchestrator used to connect to Check Point Security Appliances. You use DAC cables, Fiber cables (with transceivers), or Breakout cables to connect between the Downlink ports and Security Appliances. The Check Point Management traffic (policy, logs, synchronization, and so on) co-exists with the data (user) traffic on the Downlink ports. Bandwidth is guaranteed for the Check Point Management traffic (portion of the downlink bandwidth). These ports form the system backplane (management, data plane, synchronization). ().

|

|

Important - It is possible to use only these four ports to manage the Security Groups.

Only these ports support the Gaia Clish command "`show maestro port <*ID*> type management`".

|

2

|

LEDs. See LEDs.

|

3

|

**Ports 5 - 26** (colored gray) are the Uplink ports Interfaces on the Quantum Maestro Orchestrator used to connect to external and internal networks. Gaia operating system shows these interfaces in Gaia Portal and in Gaia Clish. SmartConsole shows these interfaces in the corresponding SMO Security Gateway object. 1 Gbps / 10 Gbps.

To these ports you connect your external traffic and internal traffic networks.

You use DAC or Fiber cables (with transceivers).

|

|

Note - The 25 Gbps speed is available in:

-

Check Point R81.20 and higher

-

[R81.10 Jumbo Hotfix Accumulator](https://sc1.checkpoint.com/documents/Jumbo_HFA/R81.10/Default.htm) Take 110 and higher (MBS-14158)

|

4

|

**Ports 27 - 47** (colored orange) are the Downlink ports.

To these ports you connect your Check Point Security Appliances.

You use DAC or Fiber cables (with transceivers).

|

5

|

**Ports 49 - 55** (colored dark red) are the Uplink ports 25 Gbps / 40 Gbps / 100 Gbps.

To these ports you connect your external traffic and internal traffic networks.

You use DAC or Fiber cables (with transceivers).

|

|

Note - The 25 Gbps speed is available in:

-

Check Point R81.20 and higher

-

[R81.10 Jumbo Hotfix Accumulator](https://sc1.checkpoint.com/documents/Jumbo_HFA/R81.10/Default.htm) Take 110 and higher (MBS-14158)

|

6

|

LEDs that show the state of the split interfaces when you connect with Breakout cables An optical fiber cable that contains several jacketed simplex optical fibers that are packaged together inside an outer jacket. Synonyms: Fanout cable, Fan-Out cable, Splitter cable. to the 40 / 100 GbE Uplink ports ().

|

7

|

**Port 48** (colored blue) is the Internal Synchronization port.

You connect a DAC cable Direct Attach Copper cable. A form of the high-speed shielded twinax copper cable with pluggable transceivers on both ends. Used to connect to network devices (switches, routers, or servers). between ports 48 on two Quantum Maestro Orchestrators See "Maestro Orchestrator". MHO-140 for redundancy on the same site.

|

|

Important - It is not supported to change the default type of this port ("`ssm_sync`").

|

8

|

**Port 56** (colored yellow) is the External Synchronization port in the Dual Site configuration.

You connect a DAC cable between ports 56 on two Quantum Maestro Orchestrators MHO-140 for redundancy between different sites.

Note - In the R80.20SP version, Port 47 is the default External Synchronization port.

|

|

Note - It is possible to connect DAC or Fiber cable (with transceivers) to each port (from 1 to 56).

|

|

Warning - It is possible to connect Breakout cables only to the top ports 49, 51, 53, and 55.

In this case, the bottom ports 50, 52, 54, and 56 are disabled.

See MHO-140 Splitting Options.

09 March 2026 [© 2019 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
