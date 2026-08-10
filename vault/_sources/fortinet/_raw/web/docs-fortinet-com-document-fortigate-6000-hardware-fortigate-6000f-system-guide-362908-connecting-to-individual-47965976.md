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
- HA mode special management port numbers
- ** Connecting to individual FPC consoles **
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

## Connecting to individual FPC consoles

From the management board CLI, you can use the `execute system console-server` command to access individual FPC consoles. Console access can be useful for troubleshooting. For example, if an FPC does not boot properly, you can use console access to view the state of the FPC and enter commands to fix the problem or restart the FPC.

From the console, you can also perform BIOS-related operations, such as rebooting the FPC, interrupting the boot process, and installing new firmware.

For example, from the management board CLI, use the following command to log in to the console of the FPC in slot 3:

execute system console-server connect 3

Authenticate to log in to the console and use CLI commands to view information, make changes, or restart the FPC. When you are done, use **Ctrl-X** to exit from the console back to the management board CLI. Using **Ctrl-X** may not work if you are accessing the CLI console from the GUI. Instead you may need to log out of the GUI and then log in again.

Also, from the management board CLI you can use the `execute system console-server showline` command to list any active console server sessions. Only one console session can be active for each FPC, so before you connect to an FPC console, you can use the following command to verify whether or not there is an active console session. The following command output shows an active console session with the FPC in slot 4:

execute system console-server showline

MB console line connected - 1

Telnet-to-console line connected - 4

To clear an active console session, use the `execute system console-server clearline` command. For example, to clear an active console session with the FPC in slot 4, enter:

execute system console-server clearline 4

| | In an HA configuration, the `execute system console-server` commands only allow access to FPCs in the FortiGate-6000 that you are logged into. You can't use this command to access FPCs in the other FortiGate-6000 in an HA cluster Connecting to individual FPC consoles

## Connecting to individual FPC consoles

From the management board CLI, you can use the `execute system console-server` command to access individual FPC consoles. Console access can be useful for troubleshooting. For example, if an FPC does not boot properly, you can use console access to view the state of the FPC and enter commands to fix the problem or restart the FPC.

From the console, you can also perform BIOS-related operations, such as rebooting the FPC, interrupting the boot process, and installing new firmware.

For example, from the management board CLI, use the following command to log in to the console of the FPC in slot 3:

execute system console-server connect 3

Authenticate to log in to the console and use CLI commands to view information, make changes, or restart the FPC. When you are done, use **Ctrl-X** to exit from the console back to the management board CLI. Using **Ctrl-X** may not work if you are accessing the CLI console from the GUI. Instead you may need to log out of the GUI and then log in again.

Also, from the management board CLI you can use the `execute system console-server showline` command to list any active console server sessions. Only one console session can be active for each FPC, so before you connect to an FPC console, you can use the following command to verify whether or not there is an active console session. The following command output shows an active console session with the FPC in slot 4:

execute system console-server showline

MB console line connected - 1

Telnet-to-console line connected - 4

To clear an active console session, use the `execute system console-server clearline` command. For example, to clear an active console session with the FPC in slot 4, enter:

execute system console-server clearline 4

| | In an HA configuration, the `execute system console-server` commands only allow access to FPCs in the FortiGate-6000 that you are logged into. You can't use this command to access FPCs in the other FortiGate-6000 in an HA cluster
