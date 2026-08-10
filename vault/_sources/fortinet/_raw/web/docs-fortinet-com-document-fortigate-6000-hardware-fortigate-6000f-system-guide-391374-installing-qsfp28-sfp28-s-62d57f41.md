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
- FortiGate-6000F hardware generations
- Cooling fan trays
- FortiGate-6000F AC power supply units (PSUs)

- Connecting generation 2 FortiGate-6000F PSUs to high line AC power
- Connecting generation 1 or 2 FortiGate-6000F PSUs to low line AC power
- AC PSU LED states
- Connecting FortiGate-6000F PSUs to AC power
- Hot swapping an AC PSU

- DC PSUs and supplying DC power to a FortiGate-6000F

- DC PSU LED States
- Crimping guidelines
- Connecting a FortiGate-6000F DC PSU to DC power
- Hot Swapping a DC PSU

- Connecting the FortiGate-6000F to ground

- FortiGate-6000F hardware assembly and rack mounting

- Cautions and warnings
- Cooling air flow and required minimum air flow clearance
- FortiGate-6000F four post rack-mount installation
- Surface-mount installation
- ** Installing QSFP28, SFP28, SFP+, and SFP transceivers **

- Getting started with FortiGate-6000

- Confirming startup status
- Default VDOM configuration and configuring the management interfaces
- Changing data interface network settings
- Resetting to factory defaults
- Restarting the FortiGate-6000

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- HA mode special management port numbers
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

## Installing QSFP28, SFP28, SFP+, and SFP transceivers

You must install QSFP28 or QSFP+ transceivers into the 25 to 28 interfaces before connecting them to 100Gbps or 40Gbps networks.

You must install SFP28, SFP+, or SPF transceivers into the 1 to 24 interfaces before connecting them to 25Gbps, 10Gbps. or Gigabit networks.

| | You may need to manually change interface speeds as described in Interface groups and changing data interface speeds.

You must install the following types of SFP+ or SFP transceivers into the MGMT3, HA1, and HA2 interfaces before connecting them to 10Gbps or Gigabit networks.

- 10GBASE-SR SFP+ (10Gbps)
- 10GBASE-LR SFP+ (10Gbps)
- 1000BASE SFP (1Gbps)

| | The HA1 and HA2 interfaces are used for heartbeat, session sync, and management communication between two and only two FortiGate-6000Fs in HA mode. This communication requires SFP+ 10 Gbps connections. Using to SFP 1 Gbps connections is not recommended.

### To install transceivers

To complete this procedure, you need:

- A FortiGate-6000F
- Transceivers to install
- An electrostatic discharge (ESD) preventive wrist strap with connection cord

| | FortiGate-6000Fs must be protected from static discharge and physical shock. Only handle or work with FortiGate-6000Fs at a static-free workstation. Always wear a grounded electrostatic discharge (ESD) preventive wrist strap when handling FortiGate-6000Fs.

| | Handling the transceivers by holding the release latch can damage the connector. Do not force transceivers into their cage slots. If the transceiver does not easily slide in and click into place, it may not be aligned correctly. If this happens, remove the transceiver, realign it and slide it in again.

1. Attach the ESD wrist strap to your wrist and to an available ESD socket or wrist strap terminal.
2. Remove the caps from the cage sockets on the FortiGate-6000F front panel.

3. Hold the sides of the transceiver and slide it into the cage socket until it clicks into place.

Installing QSFP28, SFP28, SFP+, and SFP transceivers To install transceivers

## Installing QSFP28, SFP28, SFP+, and SFP transceivers

You must install QSFP28 or QSFP+ transceivers into the 25 to 28 interfaces before connecting them to 100Gbps or 40Gbps networks.

You must install SFP28, SFP+, or SPF transceivers into the 1 to 24 interfaces before connecting them to 25Gbps, 10Gbps. or Gigabit networks.

| | You may need to manually change interface speeds as described in Interface groups and changing data interface speeds.

You must install the following types of SFP+ or SFP transceivers into the MGMT3, HA1, and HA2 interfaces before connecting them to 10Gbps or Gigabit networks.

- 10GBASE-SR SFP+ (10Gbps)
- 10GBASE-LR SFP+ (10Gbps)
- 1000BASE SFP (1Gbps)

| | The HA1 and HA2 interfaces are used for heartbeat, session sync, and management communication between two and only two FortiGate-6000Fs in HA mode. This communication requires SFP+ 10 Gbps connections. Using to SFP 1 Gbps connections is not recommended.

### To install transceivers

To complete this procedure, you need:

- A FortiGate-6000F
- Transceivers to install
- An electrostatic discharge (ESD) preventive wrist strap with connection cord

| | FortiGate-6000Fs must be protected from static discharge and physical shock. Only handle or work with FortiGate-6000Fs at a static-free workstation. Always wear a grounded electrostatic discharge (ESD) preventive wrist strap when handling FortiGate-6000Fs.

| | Handling the transceivers by holding the release latch can damage the connector. Do not force transceivers into their cage slots. If the transceiver does not easily slide in and click into place, it may not be aligned correctly. If this happens, remove the transceiver, realign it and slide it in again.

1. Attach the ESD wrist strap to your wrist and to an available ESD socket or wrist strap terminal.
2. Remove the caps from the cage sockets on the FortiGate-6000F front panel.

3. Hold the sides of the transceiver and slide it into the cage socket until it clicks into place.
