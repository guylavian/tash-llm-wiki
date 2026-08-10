---
title: "Front Panel"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-front-panel-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/GSG_V1/EN/Content/Topics-V1/Front-Panel.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Front Panel | **Wired / WiFi (antennas not shown)** | | **WiFi-LTE** | | **WiFi-DSL** | | | | | Note - There is only one set of LEDs. The LED color (blue / red / pr"
---

# Front Panel

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/GSG_V1/EN/Content/Topics-V1/Front-Panel.htm (capture: 2026-03-09, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/GSG_V1/EN/Content/Topics-V1/Front-Panel.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Front Panel

|

**Wired / WiFi (antennas not shown)**

|

|

**WiFi-LTE**

|

|

**WiFi-DSL**

|

|

|

|

|

Note - There is only one set of LEDs. The LED color (blue / red / pruple) depends on what activity occurs.

Table: LEDs
|

Key

|

Item

|

LED

|

Description

|

1

|

Power LED

|

|

-

**Solid Blue** – Normal operation

-

**Blinking Blue** – Boot in progress or installing firmware.

-

**Red** – Error/Alert

**Note** – This LED is red when the appliance is first turned on.

|

2

|

Internet LED

|

|

-

**Off** - No internet connection

-

**Blinking Blue** - Connecting to the Internet.

-

**Blue** - Connected

-

**Blinking Red** - Connection failure

|

3

|

Management LED

|

|

-

**Off** – No management

-

Colors - See below

|

4

|

WiFi LED

(WiFi models only)

|

|

-

**Off** - WiFi off

-

**Blue** - WiFi on and operates normally

-

**Red** - WiFi error/alert

|

5

|

LTE LED

(WiFi-LTE model only)

|

|

**In versions R81.10.05 and higher:**

-

**Off** - Cellular is off

-

**Slowly Blinking Blue** - Connecting to the cellular network

-

**Solid Blue** - Cellular internet connection is up and running on the LTE network

-

**Rapidly Blinking Blue** - Traffic on the LTE network

-

**Solid Purple** - Cellular internet connection is up and running on the 3G network

-

**Rapidly Blinking Purple** - Traffic on the 3G network

-

**Red** - Cellular modem issue (no SIM, SIM error, SIM tray open etc.)

**In earlier versions:**

-

**Off** - Cellular off

-

**Solid Blue** - Cellular modem is available (operating SIM must be inserted and activated)

-

**Blinking Blue** - Cellular data transfer

-

**Red** - Cellular modem issue (no SIM, modem off, no signal, etc.)

|

6

|

DSL LED

(WiFi-DSL model only)

|

|

-

**Off** - DSL off

-

**Blinking Blue** - DSL sync in progress

-

**Solid Blue** - DSL synced

-

**Flashing Red** (LED alternates between blue and pink) - Traffic

Table: Antennas
|

Key

|

Item

|

Description

|

7

|

WiFi Antennas

|

4 WiFi Antennas

|

8

|

LTE Antennas

|

2 LTE Antennas:

-

Main - Left

-

Diversity - Right

|

|

Best Practice -To improve the speed and reliability of the LTE communication link, attach the second LTE antenna (Aux).

|

|

Notes:

-

You must attach all provided WiFi antennas to the appliance.

-

Many mobile carriers require a minimum Total Radiated Power (TRP), which requires an efficient antenna. Make sure the product outputs sufficient power to meet the TRP minimum but does not exceed the FCC and IC EIRP limits.

## Management LED

The **Management LED** shows the status of the retries mechanism:

|

Action

|

Management LED Activity

|

Zero Touch is running.

|

Blinks red (slowly)

|

Successfully connected to Zero Touch Cloud Server and saved the deployment script.

|

Blinks red (rapidly)

|

Zero Touch process is completed. SMP activation is not needed.

|

Off

|

Activation sleeping time.

|

Blinks blue (slowly)

|

Reactivation.

|

Blinks blue (rapidly)

|

SMP is connected.

|

Solid blue

|

SMP mode is off.

|

Off

|

Gateway failed to connect to the SMP and will exit from the retry script.

|

Solid red

Wait times before retry:

|

Failure

|

Waiting Time

|

1st

|

2 minutes

|

2nd

|

4 minutes

|

3rd

|

8 minutes

|

4th

|

16 minutes

|

Subsequent

|

Retries every 16 minutes until Cloud Services are successfully activated

## Network LEDs

The table below describes the network LEDs (RJ45 WAN and LAN ports and the SFP).

Each port uses a bi-color LED to reflect the link/activity and speed.

|

RJ45 and 1G SFP

|

LED1 (Green)

|

LED2 (Amber)

|

No link

|

*Off*

|

*Off*

|

1G link

|

On

|

On

|

1G Act

|

Blink

|

On

|

100M link

|

On

|

*Off*

|

100M Act

|

Blink

|

*Off*

|

10M link

|

On

|

*Off*

|

10M Act

|

Blink

|

*Off*

06 April 2025 [© 2019 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
