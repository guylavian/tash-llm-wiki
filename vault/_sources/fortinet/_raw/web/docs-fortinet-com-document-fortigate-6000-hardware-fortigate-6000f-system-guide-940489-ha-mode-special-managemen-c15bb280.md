Home FortiGate-6000 FortiGate-6000F System Guide

### FortiGate-6000F System Guide

- FortiGate-6000F hardware description

- Front panel interfaces
- Front panel LEDs
- Front panel connectors
- Supported transceivers
- Console port
- NMI switch and NMI reset commands
- FortiGate-6000F back panel
- FortiGate-6000F schematic
- FortiGate-6000F hardware information
- Cooling fan trays
- FortiGate-6000F AC power supply units (PSUs)

- Connecting generation 2 FortiGate-6000F PSUs to high line AC power
- Connecting generation 1 or 2 FortiGate-6000F PSUs to low line AC power
- AC PSU LED states
- Connecting FortiGate-6000F PSUs to AC power
- Hot swapping an AC PSU

- Connecting the FortiGate-6000F to ground

- FortiGate-6000F hardware assembly and rack mounting

- Cautions and warnings
- Cooling air flow and required minimum air flow clearance
- FortiGate-6000F four post rack-mount installation
- Surface-mount installation
- Installing QSFP28, SFP28, SFP+, and SFP transceivers

- Getting started with FortiGate-6000

- Confirming startup status
- Default VDOM configuration and configuring the management interfaces
- Changing data interface network settings
- Adding a password to the admin administrator account
- Resetting to factory defaults
- Restarting the FortiGate-6000

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- ** HA mode special management port numbers **
- Connecting to individual FPC consoles
- Connecting to individual FPC CLIs
- Performing other operations on individual FPCs

- Firmware upgrades

- Firmware upgrade basics
- Installing firmware on an individual FPC
- Installing firmware from the BIOS after a reboot
- Synchronizing the FPCs with the management board

- Cautions and warnings
- Regulatory notices
- Change log

## HA mode special management port numbers

In an HA configuration consisting of two FortiGate-6000s in an HA cluster, you can connect to individual FPCs or to the management board in chassis 1 (chassis ID = 1) using the same special port numbers as for a standalone FortiGate-6000.

You use different special port numbers to connect to individual FPCs or the management board in the FortiGate-6000 with chassis ID 2 (chassis ID = 2).

###### FortiGate-6000 special management port numbers (chassis ID = 2)

| Slot Address | HTTP (80) | HTTPS (443) | Telnet (23) | SSH (22) | SNMP (161)
| Slot 0, (MBD) | 8020 | 44320 | 2320 | 2220 | 16120
| Slot 1 (FPC01) | 8021 | 44321 | 2321 | 2221 | 16121
| Slot 2 (FPC02) | 8022 | 44322 | 2322 | 2222 | 16122
| Slot 3 (FPC03) | 8023 | 44323 | 2323 | 2223 | 16123
| Slot 4 (FPC04) | 8024 | 44324 | 2324 | 2224 | 16124
| Slot 5 (FPC05) | 8025 | 44325 | 2325 | 2225 | 16125
| Slot 6 (FPC06) | 8026 | 44326 | 2326 | 2226 | 16126
| Slot 7 (FPC07) | 8027 | 44327 | 2327 | 2227 | 16127
| Slot 8 (FPC08) | 8028 | 44328 | 2328 | 2228 | 16128
| Slot 9 (FPC09) | 8029 | 44329 | 2329 | 2229 | 16129
| Slot 10 (FPC10) | 8030 | 44330 | 2330 | 2230 | 16130 HA mode special management port numbers FortiGate-6000 special management port numbers (chassis ID = 2)

## HA mode special management port numbers

In an HA configuration consisting of two FortiGate-6000s in an HA cluster, you can connect to individual FPCs or to the management board in chassis 1 (chassis ID = 1) using the same special port numbers as for a standalone FortiGate-6000.

You use different special port numbers to connect to individual FPCs or the management board in the FortiGate-6000 with chassis ID 2 (chassis ID = 2).

###### FortiGate-6000 special management port numbers (chassis ID = 2)

| Slot Address | HTTP (80) | HTTPS (443) | Telnet (23) | SSH (22) | SNMP (161)
| Slot 0, (MBD) | 8020 | 44320 | 2320 | 2220 | 16120
| Slot 1 (FPC01) | 8021 | 44321 | 2321 | 2221 | 16121
| Slot 2 (FPC02) | 8022 | 44322 | 2322 | 2222 | 16122
| Slot 3 (FPC03) | 8023 | 44323 | 2323 | 2223 | 16123
| Slot 4 (FPC04) | 8024 | 44324 | 2324 | 2224 | 16124
| Slot 5 (FPC05) | 8025 | 44325 | 2325 | 2225 | 16125
| Slot 6 (FPC06) | 8026 | 44326 | 2326 | 2226 | 16126
| Slot 7 (FPC07) | 8027 | 44327 | 2327 | 2227 | 16127
| Slot 8 (FPC08) | 8028 | 44328 | 2328 | 2228 | 16128
| Slot 9 (FPC09) | 8029 | 44329 | 2329 | 2229 | 16129
| Slot 10 (FPC10) | 8030 | 44330 | 2330 | 2230 | 16130
