---
title: "Splitting the Ports with Breakout Cables"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-splitting-ports-with-breakout-cables-htm-tocpath-connecting-20cables-20to-20quantum-20maestro-20orchestrators-7csplitting-20the-20ports-20with-20breakout-20cables-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Splitting-Ports-with-Breakout-Cables.htm?tocpath=Connecting%20Cables%20to%20Quantum%20Maestro%20Orchestrators%7CSplitting%20the%20Ports%20with%20Breakout%20Cables%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Splitting the Ports with Breakout Cables Breakout Cables Quantum Maestro Orchestrators A scalable Network Security System that connects multiple Check Point Securit"
---

# Splitting the Ports with Breakout Cables

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Splitting-Ports-with-Breakout-Cables.htm?tocpath=Connecting%20Cables%20to%20Quantum%20Maestro%20Orchestrators%7CSplitting%20the%20Ports%20with%20Breakout%20Cables%7C_____0 (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/GSG_Maestro/EN/Topics/Splitting-Ports-with-Breakout-Cables.htm?tocpath=Connecting%20Cables%20to%20Quantum%20Maestro%20Orchestrators%7CSplitting%20the%20Ports%20with%20Breakout%20Cables%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Splitting the Ports with Breakout Cables

## Breakout Cables

Quantum Maestro Orchestrators A scalable Network Security System that connects multiple Check Point Security Appliances into a unified system. Synonyms: Orchestrator, Quantum Maestro Orchestrator, Maestro Hyperscale Orchestrator. Acronym: MHO. have 100 / 40 GbE ports.

With a breakout cable An optical fiber cable that contains several jacketed simplex optical fibers that are packaged together inside an outer jacket. Synonyms: Fanout cable, Fan-Out cable, Splitter cable., it is possible to split the supported 100 / 40 GbE port into four 25 / 10 GbE ports.

Insert the splitter cables to convert each applicable QSFP28 100 GbE port into four SFP28 25 / 10 GbE ports.

Example of a breakout cable:

## MHO-175 Splitting Options

Explanations

It is possible to split each of the QSFP28 ports 1 to 32 (colored green) into four SFP28 ports.

In MHO-175, all port LEDs are located on the right side.

There are 32 LEDs that correspond to the 32 physical ports.

You can connect 1-to-4 breakout cables to physical ports and get a maximum of 128 logical ports.

|

|
|

Item

|

Description

|

1

|

Button to select the LED indication mode.

|

2

|

LEDs that show the selected LED indication mode.

|

3

|

LEDs that show the port states.

After you connect a breakout cable to a physical port, you get *four* additional interfaces starting from the original interface name. You assign these interfaces to Security Groups A logical group of Security Appliances that provides Active/Active cluster functionality. A Security Group can contain one or more Security Appliances. Security Groups work separately and independently from each other. To the production networks, a Security Group appears a single Security Gateway. Every Security Group contains: (A) Applicable Uplink ports, to which your production networks are connected; (B) Security Appliances (the Quantum Maestro Orchestrator determines the applicable Downlink ports automatically); (C) Applicable management port, to which the Check Point Management Server is connected..

Example - When you connect a breakout cable to the top port 8 (interface "`eth1-29`"), you get:

|

Port
Number
on the
Front
Panel

|

Interface
Name
in Gaia OS

|

Port
Name
in Gaia OS

|

8

|

eth1-29

|

Port 1/8/1

|

eth1-30

|

Port 1/8/2

|

eth1-31

|

Port 1/8/3

|

eth1-32

|

Port 1/8/4

|

|

Note - For more information about the ports and interface names in Gaia, see Quantum Maestro Orchestrator Ports and Gaia OS Interfaces.

To see the state of split ports, it is necessary to use the control button to select the LED indication mode.

The control button (item ) selects one of the five available LED indication modes in a cycle.

The four LEDs in the section (item ) show the current LED indication mode.

The port LEDs (item ) show the port state - link (up or down) and traffic (flowing or not).

|

Indication Mode

|

LEDs in the section "SPLIT"

|

Description

|

0

|

All LEDs are off

|

Port LEDs show the state of physical ports.

Use this indication mode when no breakout cables are connected.

|

/1

|

Only the first LED from the left is lit (**/1**)

|

Port LEDs show the state of the **first** split port of the physical port.

Example:

If you connect a breakout cable to port 8 (interface `eth1-29`), then in this LED indication mode **/1**,
the port LED 8 shows the state of the interface `eth1-29` (`Port 1/8/1`).

|

/2

|

Only the second LED from the left is lit (**/2**)

|

Port LEDs show the state of the **second** split port of the physical port.

Example:

If you connect a breakout cable to port 8 (interface `eth1-29`), then in this LED indication mode **/2**,
the port LED 8 shows the state of the interface `eth1-30` (`Port 1/8/2`).

|

/3

|

Only the third LED from the left is lit (**/3**)

|

Port LEDs show the state of the **third** split port of the physical port.

Example:

If you connect a breakout cable to port 8 (interface `eth1-29`), then in this LED indication mode **/3**,
the port LED 8 shows the state of the interface `eth1-31` (`Port 1/8/3`).

|

/4

|

Only the fourth LED from the left is lit (**/4**)

|

Port LEDs show the state of the **fourth** split port of the physical port.

Example:

If you connect a breakout cable to port 8 (interface `eth1-29`), then in this LED indication mode **/4**,
the port LED 8 shows the state of the interface `eth1-32` (`Port 1/8/4`).

|

|

Important:

-

After you connect a breakout cable to port 31, the Dual Site External Synchronization works on the 4th split of this port:

-

On the first Orchestrator See "Maestro Orchestrator". - `Port 1/31/4`

-

On the second Orchestrator - `Port 2/31/4`

-

After you connect a breakout cable to port 32, the Single Site Internal Synchronization works on the 4th split of this port:

-

On the first Orchestrator - `Port 1/32/4`

-

On the second Orchestrator - `Port 2/32/4`

## MHO-170 Splitting Options

Explanations

It is possible to split only the **top** QSFP28 odd ports 1 to 29 (colored green) into four SFP28 ports, each.

When the top odd ports 1 to 29 (colored green) are in split mode, the corresponding bottom QSFP28 even ports 2 to 30 are **disabled** (colored red).

|

|

Important - It is not supported to connect a breakout cable to Port because it disables the dedicated synchronization Port .

After you connect breakout cables to the top ports, you get *four* additional interfaces starting from the original interface name. You assign these interfaces to Security Groups.

Example - When you connect a breakout cable to the top port 15 (interface "`eth1-29`"), you get:

|

Port
Number
on the
Front
Panel

|

Interface
Name
in Gaia OS

|

Port
Name
in Gaia OS

|

15

|

eth1-29

|

Port 1/15/1

|

eth1-30

|

Port 1/15/2

|

eth1-31

|

Port 1/15/3

|

eth1-32

|

Port 1/15/4

|

|

Note - For more information about the ports and interface names in Gaia, see Quantum Maestro Orchestrator Ports and Gaia OS Interfaces.

## MHO-140 Splitting Options

Explanations

It is possible to split only the **top** QSFP28 ports 49, 51, 53, and 55 (colored green) into four SFP28 ports, each.

When the top ports (colored green) are in a split mode, the corresponding bottom QSFP28 ports 50, 52, 54, and 56 are **disabled** (colored red).

After you connect breakout cables to the supported top ports, you get *four* additional interfaces starting from the original interface name. You assign these interfaces to Security Groups.

Example - When you connect a breakout cable to the top port 49 (`eth1-49`), you get:

|

Port
Number
on the
Front
Panel

|

Interface
Name
in Gaia OS

|

Port
Name
in Gaia OS

|

49

|

eth1-49

|

Port 1/49/1

|

eth1-50

|

Port 1/49/2

|

eth1-51

|

Port 1/49/3

|

eth1-52

|

Port 1/49/4

|

|

Note - For more information about the ports and interface names in Gaia, see Quantum Maestro Orchestrator Ports and Gaia OS Interfaces.

09 March 2026 [© 2019 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
