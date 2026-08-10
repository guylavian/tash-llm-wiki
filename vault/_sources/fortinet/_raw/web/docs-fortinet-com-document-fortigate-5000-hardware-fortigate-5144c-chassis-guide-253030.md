# Shelf Manager CLI

# Shelf Manager CLI

You can use the shelf manager command line interface (CLI) to communicate with the intelligent management controllers of the chassis, with boards in the chassis, and with the shelf manager itself. The CLI is an IPMI-based set of commands that can be accessed directly or through a higher-level management application or a script. Using the CLI, you can access information about the current state of the chassis including current board population, current sensor values, threshold settings, recent events, and overall chassis health.

The Shelf Manager communicates inside the chassis with Intelligent Platform Management Controllers (IPMCs), each of which is responsible for local management of one or more Field Replaceable Units (FRUs), such as boards, fan trays or power entry modules. Management communication within a chassis occurs primarily over the Intelligent Platform Management Bus (IPMB), which is implemented using radial bus technology.

The shelf manager CLI can be used to communicate with the intelligent management controllers of the shelf, with boards, and with the Shelf Manager itself. The CLI is an IPMI-based set of commands. The Intelligent Platform Management Interface specification (IPMI spec) can be found at [http://www.intel.com/design/servers/ipmi/spec.htm](http://www.intel.com/design/servers/ipmi/spec.htm).

PICMG 3.0 specifications (developed by the PCI Industrial Computer Manufacturers Group) define extensions to the IPMI specification. These specifications can be ordered from [http://www.picmg.org](http://www.picmg.org/).

This chapter contains the following sections:

- Connecting to the shelf manager CLI using a serial port and setting up passwords
- IPMB addresses, logical and physical slot numbers, and FRU ids
- Basic shelf manager CLI Commands
- Changing the shelf manager IP address and default gateway
- Sensor types
- Shelf manager CLI commands
- Generating SNMP traps for shelf manager system events
- Setting up SNMP polling for the shelf manager
- Using the shelf manager system event log (SEL)

## Connecting to the shelf manager CLI using the shelf manager console port

You can connect to the shelf manager CLI by connecting the console cable supplied with your chassis to a management PC console port and to the shelf manager serial port on the shelf manager front panel.

###### Connecting to a shelf manager serial port

###### To connect to the shelf manager CLI

1.

Using the USB to RJ-45 RS-232 console cable supplied with your FortiGate-5144C, connect the console port on the shelf manager to a USB port on your management computer.

2.

Start a terminal emulation program on the management computer. Use these settings:

Baud Rate (bps) 9600 or 115200, Data bits 8, Parity None, Stop bits 1, and Flow Control None.

3. Press Enter to connect to the CLI.
4. At the login prompt enter `root` as the user name with no password.
For security reasons, it is strongly recommended that you add a password for the root account.
5. When you log into the shelf manager CLI you are logging into a Linux shell as `root`. You can begin entering commands at the `#` prompt.

## Connecting to the shelf manager CLI from an Ethernet network

You can connect to the shelf manager CLI by connecting the shelf manager front panel front panel Ethernet interface to a network. If your chassis has two shelf managers, connect both of them to the same Ethernet network. Connect to the CLI by using Telnet to connect to the shelf manager IP address. The default shelf manager IP address is 192.168.0.2. If your chassis has two shelf managers, the active shelf manager is the only one that you can connect to. At the login prompt enter `root` as the user name with no password. For security reasons, it is strongly recommended that you add a password for the root account. When you log into the shelf manager CLI you are logging into a Linux shell as `root`. You can begin entering commands at the `#` prompt.

| | You can also connect to the shelf manager CLI through the chassis backplane but this requires a shelf manager configuration change (see Changing the shelf manager switch configuration to prevent Ethernet loops).

## Changing the shelf manager root account password

Use the following procedure to change the shelf manager root account password.

###### To add or change the shelf manager root account password

For enhanced security you should use the following steps to add a password for the shelf manager root account.

1. At the `#` prompt enter the following Linux command to add a password for the root account:
`# passwd`
2. Enter and confirm a new password for the root account.
The password should be between 5 and 8 characters long and should include a combination of upper and lower case letters and numbers.
You can use the `passwd `command to change the root account password at any time.
After setting up your own accounts, you can also use the `passwd` command to remove the root account. Enter the `passwd` command and when prompted for a password, press enter to add a blank password.

## Resetting a lost shelf manager password

In the shelf manager root account password becomes lost you can reset the password to its factory default using the `password_reset` U-Boot variable. Setting this variable to `y` and rebooting the shelf manager, removes the password and you can add a new one.

1. Connect to the shelf manager CLI using the shelf manger console port.
2. Cycle the Shelf Manager power.
You can do this by partially removing and then re-inserting the shelf manager to cycle its power or by cycling the power to the chassis.
3. Interrupt the boot when the following line or a similar line appears on the console:
`Hit any key to stop autoboot: 0`
A prompt similar to` shMM # or shmm500` appears.
4. Enter the following commands to set the `reset_password` U-Boot variable and save the change:
`shmm500 setenv password_reset y`
`shmm500 saveenv`
5. Enter one of the following commands to reboot the shelf manager:
`shmm500 boot`
or
`shMM # run bootcmd`
Output similar to the following appears as the shelf manager reboots:
`/etc/rc: hostname demo`
`/etc/rc: Restoring password file to factory default`
6. Enter the following command to add a new password for the root account:
`# passwd`

## The shelf manager command line interface agent (CLIA)

Once you have logged into the shelf manager CLI you use the Command Line Interface Agent (CLIA) to enter shelf manager commands. Usually you do this from the Linux command line by entering clia followed by the required CLIA command verb and parameters. The CLIA executable connects to the main Shelf Manager software process, passes the command information to it and retrieves the results.

For example, you can enter the following command to list the most commonly used CLIA commands:

clia help

You can also use the help command to get more information about specific CLIA commands. For example, use the following command display help for the `shelf pwrreorder` command:

clia help shelf pwrreorder

Pigeon Point Shelf Manager Command Line Interpreter

Change the order of FRU Activation and Power Descriptors

instead of <addr> <fru_id> user may use:

board <N>

shm <N>

power_supply <N> (valid in 2.x systems only)

fan_tray <N>

PwrReorder <addr1> <fru_id1> before/after <addr2> <fru_id2>

## Using CLIA interactive mode

You can also enter `clia `without parameters to enter interactive mode. In the interactive mode, the shelf manager CLI issues a prompt to the terminal, accepts user input as the next command with parameters, executes that command and shows the results on the terminal, until you enter the command `exit `or `quit`. For example:

# clia

Pigeon Point Shelf Manager Command Line Interpreter

CLI> version

Pigeon Point Shelf Manager ver. 2.5.1

Pigeon Point is a trademark of Pigeon Point Systems.

Copyright (c) 2002-2006 Pigeon Point Systems

Build date/time: Nov 3 2006 09:43:12

All rights reserved#

## IPMB addresses, logical and physical slot numbers, and FRU ids

The shelf manager manages the chassis over the Intelligent Platform Management Bus (IPMB). All of the chassis slots have IPMB addresses (as well as hardware addresses) on this bus. When you enter shelf manager CLI commands you indicate chassis slot numbers according to their IPMB addresses. The IPMB and hardware addresses are in hexadecimal format.

###### FortiGate-5144C chassis slot addresses

| | Node | Node | Node | Node | Node | Node | Hub | Hub | Node | Node | Node | Node | Node | Node
| Physical slot | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14
| Logical slot | 13 | 11 | 9 | 7 | 5 | 3 | 1 | 2 | 4 | 6 | 8 | 10 | 12 | 14
| Hardware address (Hex) | 4D | 4B | 49 | 47 | 45 | 43 | 41 | 42 | 44 | 46 | 48 | 4A | 4C | 4E
| IPMB address (Hex) | 9A | 96 | 92 | 8E | 8A | 86 | 82 | 84 | 88 | 8C | 90 | 94 | 98 | 9C

Boards installed in chassis slots are called field replaceable units (FRUs). Many CLI commands also require referencing a FRU. In most cases if a board is installed in a slot the slot will have one FRU with an ID of FRU 0. However, if a FortiGate-5001A board is installed in a slot with an AMC module, this slot has two FRUs (FRU 0 and FRU 1).

For example, a FortiGate-5001A board with an AMC module is installed in logical slot 4, then at IPMB address 88, there will be FRU 0 (the FortiGate-5001A board) and FRU 1 (the AMC module).

###### FortiGate-5144C chassis component FRU names, IPMB addresses, and hardware addresses

| FRU name | IPMB address (hex) | Hardware Address (hex)
| SHMC left (left shelf manager) | 10 | 08
| SHMC right (right shelf manager) | 12 | 09
| SFRU1 | 20 FRU 1 | 10
| SFRU2 | 20 FRU 2 | 10
| Fan Tray 1 | 20 FRU 3 | 10
| Fan Tray 2 | 20 FRU 4 | 10
| Fan Tray 3 | 20 FRU 5 | 10
| Fan Tray 4 | 20 FRU 6 | 10
| PEM1 (A1) | 20 FRU 7 | 10
| PEM1 (A2) | 20 FRU 8 | 10
| PEM1 (B1) | 20 FRU 9 | 10
| PEM1 (B2) | 20 FRU 10 | 10
| ATCA logical slot 1 | 82 | 41
| ATCA logical slot 2 | 84 | 42
| ATCA logical slot 3 | 86 | 43
| ATCA logical slot 4 | 88 | 44
| ATCA logical slot 5 | 8A | 45
| ATCA logical slot 6 | 8C | 46
| ATCA logical slot 7 | 8E | 47
| ATCA logical slot 8 | 90 | 48
| ATCA logical slot 9 | 92 | 49
| ATCA logical slot 10 | 94 | 4A
| ATCA logical slot 11 | 96 | 4B
| ATCA logical slot 12 | 98 | 4C
| ATCA logical slot 13 | 9A | 4D
| ATCA logical slot 14 | 9C | 4E

## Change IP address of the primary Shelf Manager

The default IP address of the primary shelf manager is 192.168.0.2. Use the following command to change this IP address.

# clia setlanconfig <channel> ip <ip_address>

`<channel>` is the shelf manager channel and can be 1 or 2. `<ip_address>` is the new IP address in dotted decimal notation. For example:

# clia setlanconfig 1 ip 192.168.0.2

## Display the shelf manager firmware version

# clia version

To display a complete list of all information enter version with no other parameters.

## List all FRUs in the chassis

# clia fru

## List all sensors on a FRU

# clia sensor <IPMB_address>

## List only sensors that are outside of established thresholds

# clia sensor -t

## Display sensor data for a FRU

# clia sensordata <IPMB_address> <sensor_number>

## Display the FRU information for a FRU

# clia fruinfo <IPMB_address> <FRU_id>

## Change the speed for a fan tray

# clia setfanlevel <IPMB-address> <FRU_id> <speed>

`<speed>` can be from 0 to 14.

## Display the contents of the system event log (sel)

# clia sel

## Clear the system event log (sel)

# clia sel clear

## Changing the shelf manager IP address and default gateway

You can configure the shelf manager IP address and gateway so that you can use telnet or ssh to access the Shelf Manager instead of the serial console port. You can view the current LAN configuration with the following command:

# clia getlanconfig 1

Pigeon Point Shelf Manager Command Line Interpreter

Authentication Type Support: 0x15 ( None MD5 Straight Password/Key )

Authentication Type Enables:

Callback level: 0x00

User level: 0x15 ( "None" "MD5" "Straight Password/Key" )

Operator level: 0x15 ( "None" "MD5" "Straight Password/Key" )

Administrator level: 0x15 ( "None" "MD5" "Straight Password/Key" )

OEM level: 0x00

IP Address: 192.168.0.2

IP Address Source: Static Address (Manually Configured) (0x01)

MAC Address: 00:50:c2:3f:f0:9a

Subnet Mask: 255.255.255.0

IPv4 Header Parameters: 0x40:0x40:0x10

Primary RMCP Port Number: 0x026f

Secondary RMCP Port Number: 0x0298

BMC-generated ARP Control: 0x02

Enable BMC-generated ARP Response

Gratuitous ARP Interval: 2.0 seconds

Default Gateway Address: 192.168.0.1

Default Gateway MAC Address: 00:09:0f:09:32:03

Backup Gateway Address: 0.0.0.0

Backup Gateway MAC Address: N/A

Community String: "public"

Number of Destinations: 16

Destination Type:

DST Type # 2, Type: Unacknowledged PET Trap Destination (0x00), ACK Timeout / Retry Interval: 0 seconds,

Retries: 0

Destination Address:

DST Addresses # 2, Address Format: IPv4 IP Address followed by DIX ethernet / 802.3 MAC Address (0x00) Gateway: Default (0x00), Alerting IP: 192.168.182.86, Alerting MAC: 00:09:0f:09:32:03

You can use `the clia setlanconfig` command to modify the shelf manager LAN configuration.

# clia setlanconfig

Pigeon Point Shelf Manager Command Line Interpreter

Error: too few parameters

Sets the LAN settings

parameter:

2 or "auth_enables"

3 or "ip"

6 or "subnet_mask"

7 or "ipv4_hdr_param"

10 or "arp_control"

11 or "arp_interval"

12 or "dft_gw_ip"

14 or "backup_gw_ip"

16 or "community"

18 or "destination_type"

19 or "destination_address"

setlanconfig <channel number> <parameter number> | parameter name <parameters ...>

To change the IP address, subnet mask, default gateway, enter the following commands:

# clia setlanconfig 1 12 x.x.x.x

## Sensor types

Access to monitoring information, such as temperatures and voltages, fan status, etc., is provided by the IPMI Sensor Module. Instead of providing direct access to the monitoring hardware, IPMI provides access by abstracted sensor commands implemented using a management controller. This approach isolates software from changes in the platform management hardware implementation.

Sensors are classified according to the type of readings they provide and/or the type of events they generate. A sensor can return either an analog or discrete reading. Sensor events can be discrete or threshold-based. The different event types, sensor types, and monitored entities are represented using numeric codes (in hexadecimal) defined in the IPMI specification.

Example of sensor type:

- 01 for temperature sensor
- 02 for voltage sensor
- C0-FF for OEM reserved sensors (F0 is the hot swap sensor and F1 is the IPMB link sensor).

## CLI command Reference

This section describes many of the commonly used shelf manager CLI commands in alphabetical order.

### activate/deactivate

clia activate <IPMB-address> <FRU-id>

clia deactivate <IPMB-address> <FRU-id>

Use these commands to activate and deactivate a specified FRU. After you enter the deactivate command to deactivate a FortiGate board the board’s IPM or hot swap LED changes to blue and the board will no longer be accessible. The board is ready to be hot-swapped.

For example, to deactivate a board in physical slot 11 of a chassis (IPMB address 90, logical slot 8), enter:

# clia deactivate 90 0

Pigeon Point Shelf Manager Command Line Interpreter

Command issued via IPMB, status = 0 (0x0)

Command executed successfully

You can re-activate this deactivated board with the following command:

# clia activate 90 0

Pigeon Point Shelf Manager Command Line Interpreter

Command issued via IPMB, status = 0 (0x0)

Command executed successfully

### alarm

clia alarm [clear | info| minor | major | critical]

This command provides access to the TELCO alarm outputs.

Enter `clia alarm` without parameters to view the current status of TELCO alarm outputs:

# clia alarm

Pigeon Point Shelf Manager Command Line Interpreter

alarm mask: 0x00

Alarm mask 0x00 means no alarm.

#### Clearing alarms

Enter `clia alarm` `clear `to clear the minor and major alarm outputs. By default, critical alarm outputs can be cleared because the `shelfman.conf` file contains the following lines:

# ALLOW_CLEARING_CRITICAL_ALARM: This parameter of boolean type enables the

# ability to clear the critical alarm condition without the alarm cutoff

# button. Default is FALSE.

#

ALLOW_CLEARING_CRITICAL_ALARM = TRUE

If you change` ALLOW_CLEARING_CRITICAL_ALARM` to `FALSE` the` clia alarm clear command` does not clear critical alarms.

Enter `clia alarm info `to display information about the last alarm that occurred:

# clia alarm info

Pigeon Point Shelf Manager Command Line Interpreter

Last saved alarm information:

Alarm mask: 0x00

Alarm date/time: Sun Jun 8 21:56:47 2009

Alarm source: Schroff Carrier

Alarm reason: Cooling state alert

| | Clearing the alarm changes the information displayed by the `clia alarm` command but not the information displayed by the` clia alarm info` command

#### Setting alarm output

Use minor, major and critical to set the corresponding alarm output. These actions are cumulative; that is, after the commands `clia alarm minor` and` clia alarm major`, both minor and major alarms will be set.

### board

clia board [-v] [<physical-slot-address>]

Enter `clia board` without any parameters to view information about each IPM controller and about each additional FRU controlled by these controllers.

This command is different from most of the rest of the commands because its works with ATCA boards and takes as arguments physical slot numbers, instead of IPM controller addresses and FRU device IDs.

This makes this command easier to use when boards may not include an IPM controller and therefore, are not easily addressable using the IPMB address – FRU device ID pair.

#### Viewing information about a board

Enter the following command to view information about a particular board, for example the board in physical slot 11 (logical slot 8, IPMB address 90):

# clia board 11

Pigeon Point Shelf Manager Command Line Interpreter

Physical Slot # 11

90: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

PICMG Version 2.1

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State

Change (0x0)

90: FRU # 0

Entity: (0xa0, 0x60)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State

Change (0x0)

Device ID String: "FG5005A"

Add` –v` to the command to display more information (verbose).

The command output includes the hot swap state. M4 is the normal hot swap state.

The following table lists the FRU states defined in the PICMG 3.0 specification as follows:

###### PICMG FRU states

| FRU state | Description
| M0 | Not Installed
| M1 | Inactive
| M2 | Activation Request
| M3 | Activation in Progress
| M4 | FRU Active
| M5 | Deactivation Request
| M6 | Deactivation in Progress
| M7 | Communication Lost

### clia

clia

Start the CLI interactive mode. Using the interactive mode you can enter commands without including the clia prefix. bd say something about the prompt changing.

### exit/quit

exit

quit

If you start the CLI interactive mode by entering `clia `without any parameters you can enter `exit `or `quit `to exit interactive mode.

### fans

clia fans [-v] [ <IPMB_address> [ <FRU_device_ID> ] ]

Display information about the specified fan FRU. If` <FRU_device_ID>` is omitted, the command displays information about all fan FRUs controlled by the IPM controller at the specified address. If `<IPMB_address>` is also omitted, the command displays information about all fan FRUs known to the shelf manager. The command displays the following information for each fan:

- IPMB address and FRU device ID
- Current Level
- Minimum Speed Level
- Maximum Speed Level

# clia fans

Pigeon Point Shelf Manager Command Line Interpreter

20: FRU # 6

Current Level: 30

Minimum Speed Level: 0, Maximum Speed Level: 0 Dynamic minimum fan level: 30

20: FRU # 5

Current Level: 30

Minimum Speed Level: 0, Maximum Speed Level: 0 Dynamic minimum fan level: 30

20: FRU # 4

Current Level: 30

Minimum Speed Level: 0, Maximum Speed Level: 0 Dynamic minimum fan level: 30

20: FRU # 3

Current Level: 30

Minimum Speed Level: 0, Maximum Speed Level: 0 Dynamic minimum fan level: 30

### fru

clia fru [-v] [<IPMB_address> [id=<fru_device_id> | type=<site_type>]] | [type=<site_type> [/<site_number>]]

This command displays information about a specific FRU. If `<FRU_device_ID>` is omitted, the command shows information about all FRUs controlled by the IPM controller at the specified address. If `<IPMB_address>` is also omitted, the command displays information about all FRUs known to the shelf manager.

#### Display information for a specific FRU

Enter this command with an IPMB address that refers to a physical slot to display information similar to that displayed by the clia board command (see board). For example, to display information about the board in physical slot11 (logical slot 8, IPMB address 90) enter:

# clia fru 90

Pigeon Point Shelf Manager Command Line Interpreter

90: FRU # 0

Entity: (0xa0, 0x60)

Hot Swap State: M4 (Active), Previous: M4 (Active), Last State Change Cause: Normal State Change (0x0)

Device ID String: "FG5005A"

### fruinfo

clia fruinfo [-v] [-x]<addr> <fru_id>

This command displays FRU Information in a user-friendly format.

For example to display FRU information for fan tray 0:

```
# clia fruinfo 20 3
```

```
Pigeon Point Shelf Manager Command Line Interpreter

20: FRU # 3, FRU Info
Common Header: Format Version = 1

Board Info Area:
Version = 1
Language Code = 25
Mfg Date/Time = Oct 9 14:02:00 2014 (9873482 minutes since 1996)
Board Manufacturer = Comtel Electronics GmbH
Board Product Name = Fan Tray Controller Board for ATCA CO14G4 14 Slot Shelf
Board Serial Number = 0701800C0001437131
Board Part Number = 370-07018
FRU Programmer File ID = 401-0706X(Rev1)

Product Info Area:
Version = 1
Language Code = 25
Manufacturer Name = Comtel Electronics GmbH
Product Name = Fan Unit for ATCA CO14G4 14 Slot Shelf
Product Part / Model# = 401-07065/66
Product Version = A
Product Serial Number = 0701800C0001437131
Asset Tag =
FRU Programmer File ID =
```

### getlanconfig

clia getlanconfig <channel> [[<parameter_name> [<additional_parameters>]] | [<parameter_number> [<additional_parameters>]]

This command displays the LAN configuration parameters on the specified` <channel>`. You can enter a `<parameter_name>` or the corresponding` <parameter_number>` number to display information for a configuration parameter. The following table lists some commonly used` <parameter_names>` and `<parameter_numbers>`.

#### Displaying all configuration parameters for a channel

If you do not include a `<parameter_name>` or `<parameter_number>` all configuration parameters for the specified channel are displayed. See Change IP address of the primary Shelf Manager for an example of using this command to display the shelf manager LAN configuration.

###### Commonly used getlanconfig parameter name and parameter numbers

| <parameter_name> | <parameter_number> | Description
| ip | 3 | A string value that contains the IP address assigned to the LAN channel in dotted decimal notation. For example,` 192.168.0.2`.
| subnet_mask | 6 | A string value that contains the subnet mask assigned to the LAN channel in dotted decimal notation. For example,` 255.255.255.0`.
| dft_gw_mac | 13 | A string value that contains the MAC address of the default gateway as 6 hexadecimal byte values delimited by ‘:’ symbols. For example,` 00 : 1A : a0 : 2F : BC : C6`.

#### Displaying specific parameters for a channel

Enter the following command to display the IP address associated with channel 1:

# clia getlanconfig 1 ip

Pigeon Point Shelf Manager Command Line Interpreter

IP Address: 192.168.0.2

The following command also displays the IP address associated with channel 1:

# clia getlanconfig 1 3

Pigeon Point Shelf Manager Command Line Interpreter

IP Address: 192.168.0.2

The following command displays the subnet mask associated with channel 1:

# clia getlanconfig 1 subnet_mask

Pigeon Point Shelf Manager Command Line Interpreter

Subnet Mask: 255.255.255.0

The following command also displays the subnet mask associated with channel 1:

# clia getlanconfig 1 6

Pigeon Point Shelf Manager Command Line Interpreter

Subnet Mask: 255.255.255.0

The following command displays the default gateway IP address associated with channel 1:

# clia getlanconfig 1 dft_gw_ip

Pigeon Point Shelf Manager Command Line Interpreter

Default Gateway Address: 192.168.0.1

The following command also displays the default gateway IP address associated with channel 1:

# clia getlanconfig 1 12

Pigeon Point Shelf Manager Command Line Interpreter

Default Gateway Address: 192.168.0.1

### getthreshold/threshold

clia getthreshold [<IPMB-address> [<sensor-name> | [<lun>:]<sensor-number>]]

clia threshold [<IPMB-address> [<sensor-name> | [<lun>:]<sensor-number>]]

This command displays the current threshold values for the supported thresholds of the specified sensor(s). The sensor must be a threshold-based sensor. Both raw and processed values are displayed. The following attributes for each sensor are also displayed:

- IPMB address of the owning IPM controller
- Sensor number, sensor name and the LUN by which the sensor can be accessed
- The Sensor type and Event/reading type code

#### Display threshold sensor values for a physical slot

For example, to display the values for threshold sensors on physical slot 411(in this example, a FortiGate-5005FA2), enter the following command:

# clia threshold 90

Pigeon Point Shelf Manager Command Line Interpreter

90: LUN: 0, Sensor # 4 ("CPU1 Voltage")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0x6c Processed data: 1.058400 Volts

Lower Critical Threshold, Raw Data: 0x67 Processed data: 1.009400 Volts

Lower Non-Recoverable Threshold, Raw Data: 0x61 Processed data: 0.950600 Volts

Upper Non-Critical Threshold, Raw Data: 0xa9 Processed data: 1.656200 Volts

Upper Critical Threshold, Raw Data: 0xae Processed data: 1.705200 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xb3 Processed data: 1.754200 Volts

90: LUN: 0, Sensor # 5 ("CPU2 Voltage")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0x6c Processed data: 1.058400 Volts

Lower Critical Threshold, Raw Data: 0x67 Processed data: 1.009400 Volts

Lower Non-Recoverable Threshold, Raw Data: 0x61 Processed data: 0.950600 Volts

Upper Non-Critical Threshold, Raw Data: 0xa9 Processed data: 1.656200 Volts

Upper Critical Threshold, Raw Data: 0xae Processed data: 1.705200 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xb3 Processed data: 1.754200 Volts

90: LUN: 0, Sensor # 6 ("+5.0V")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0xbe Processed data: 4.655000 Volts

Lower Critical Threshold, Raw Data: 0xb8 Processed data: 4.508000 Volts

Lower Non-Recoverable Threshold, Raw Data: 0xb0 Processed data: 4.312000 Volts

Upper Non-Critical Threshold, Raw Data: 0xdb Processed data: 5.365500 Volts

Upper Critical Threshold, Raw Data: 0xe1 Processed data: 5.512500 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xe9 Processed data: 5.708500 Volts

90: LUN: 0, Sensor # 7 ("+3.3V")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0xc0 Processed data: 3.110400 Volts

Lower Critical Threshold, Raw Data: 0xba Processed data: 3.013200 Volts

Lower Non-Recoverable Threshold, Raw Data: 0xb4 Processed data: 2.916000 Volts

Upper Non-Critical Threshold, Raw Data: 0xd9 Processed data: 3.515400 Volts

Upper Critical Threshold, Raw Data: 0xdf Processed data: 3.612600 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xe5 Processed data: 3.709800 Volts

90: LUN: 0, Sensor # 8 ("+2.5V CPU 1")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0xbd Processed data: 2.305800 Volts

Lower Critical Threshold, Raw Data: 0xb5 Processed data: 2.208200 Volts

Lower Non-Recoverable Threshold, Raw Data: 0xad Processed data: 2.110600 Volts

Upper Non-Critical Threshold, Raw Data: 0xde Processed data: 2.708400 Volts

Upper Critical Threshold, Raw Data: 0xe6 Processed data: 2.806000 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xee Processed data: 2.903600 Volts

90: LUN: 0, Sensor # 9 ("+2.5V CPU 2")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0xbd Processed data: 2.305800 Volts

Lower Critical Threshold, Raw Data: 0xb5 Processed data: 2.208200 Volts

Lower Non-Recoverable Threshold, Raw Data: 0xad Processed data: 2.110600 Volts

Upper Non-Critical Threshold, Raw Data: 0xde Processed data: 2.708400 Volts

Upper Critical Threshold, Raw Data: 0xe6 Processed data: 2.806000 Volts

Upper Non-Recoverable Threshold, Raw Data: 0xee Processed data: 2.903600 Volts

90: LUN: 0, Sensor # 10 ("+1.2V 1")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0x76 Processed data: 1.156400 Volts

Lower Critical Threshold, Raw Data: 0x71 Processed data: 1.107400 Volts

Lower Non-Recoverable Threshold, Raw Data: 0x6c Processed data: 1.058400 Volts

Upper Non-Critical Threshold, Raw Data: 0x80 Processed data: 1.254400 Volts

Upper Critical Threshold, Raw Data: 0x85 Processed data: 1.303400 Volts

Upper Non-Recoverable Threshold, Raw Data: 0x8a Processed data: 1.352400 Volts

90: LUN: 0, Sensor # 11 ("+1.2V 2")

Type: Threshold (0x01), "Voltage" (0x02)

Lower Non-Critical Threshold, Raw Data: 0x76 Processed data: 1.156400 Volts

Lower Critical Threshold, Raw Data: 0x71 Processed data: 1.107400 Volts

Lower Non-Recoverable Threshold, Raw Data: 0x6c Processed data: 1.058400 Volts

Upper Non-Critical Threshold, Raw Data: 0x80 Processed data: 1.254400 Volts

Upper Critical Threshold, Raw Data: 0x85 Processed data: 1.303400 Volts

Upper Non-Recoverable Threshold, Raw Data: 0x8a Processed data: 1.352400 Volts

90: LUN: 0, Sensor # 12 ("Incoming Air-Flo")

Type: Threshold (0x01), "Temperature" (0x01)

Upper Non-Critical Threshold, Raw Data: 0x28 Processed data: 40.000000 degrees C

Upper Critical Threshold, Raw Data: 0x2d Processed data: 45.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x32 Processed data: 50.000000 degrees C

90: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Upper Non-Critical Threshold, Raw Data: 0x4b Processed data: 75.000000 degrees C

Upper Critical Threshold, Raw Data: 0x51 Processed data: 81.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x55 Processed data: 85.000000 degrees C

90: LUN: 0, Sensor # 14 ("CPU1 Temp")

Type: Threshold (0x01), "Temperature" (0x01)

90: LUN: 0, Sensor # 15 ("CPU2 Temp")

Type: Threshold (0x01), "Temperature" (0x01)

#### Display threshold sensor values for a specific sensor

Enter the following command to display the threshold for sensor 13, which for the FortiGate-5005FA2 is the CPU board temperature:

# clia threshold 90 13

Pigeon Point Shelf Manager Command Line Interpreter

90: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Upper Non-Critical Threshold, Raw Data: 0x4b Processed data: 75.000000 degrees C

Upper Critical Threshold, Raw Data: 0x51 Processed data: 81.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x55 Processed data: 85.000000 degrees C

You can also enter the name of the sensor in quotes:

# clia threshold 90 "CPU Board Temp"

Pigeon Point Shelf Manager Command Line Interpreter

90: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Upper Non-Critical Threshold, Raw Data: 0x4b Processed data: 75.000000 degrees C

Upper Critical Threshold, Raw Data: 0x51 Processed data: 81.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x55 Processed data: 85.000000 degrees C

### help

clia help [<command> [<sub_command>] ]

This command displays help information about supported commands and their syntax. Enter the command with no parameters to display all commands:

# clia help

```
Pigeon Point Shelf Manager Command Line Interpreter

Command Line Interface command set:
Parameters are case insensitive

In general:
IPMB address is hexadecimal ALWAYS.
All other numbers may be either decimal and hexadecimal (0x notation required for hexadecimal notation)
-v turns on verbose output

activate <addr> <fru_id>
alarm <alarm status/action>
amcgetlanconf <address> [ amc <N> | <fru_id> ] <channel number> <parameter number> | <parameter name>
amcgetsolconf <address> [ amc <N> | <fru-id> ] <channel number> <parameter number> | <parameter name>
amcportstate [-v] <ipmc> [ amc <N> | <fru_id> ]
amcsetlanconf <address> [ amc <N> | <fru-id> ] <channel number> <parameter number> | parameter name <parameters ...>
amcsetsolconf <address> [ amc <N> | <fru-id> ] <channel number> <parameter number> | parameter name <parameters ...>
axie sequencing
board [slot_number]
boardreset <slot number>
busres force <res>
busres info [<res>]
busres lock <res>
busres query [-v] <res> [<target> [noupdate]]
busres release <res>
busres sendbusfree <res> <target>
busres setowner <res> <target>
busres unlock <res>
deactivate <addr> <fru_id>
debuglevel [<mask> [<console mask>] ]
dhcp <restart> | <status>
exit
fans <addr> <fru id>
firewall [<info [[[[<channel>]:<LUN>]:<NetFn>]:<command>] | <[all]>> | <stop> | <start>]
fru [<addr> [id=<fru_id> | type=<site_type>]] | [type=<site_type> [/<site_number>]]
frucontrol <addr> <fru_id> <command>
frudata [<addr>] [<fru id>] [<block number>]
frudata shm <N> [<block number>]
frudata <addr> <fru id> <byte offset> <byte_1> [byte2 .. [byte_16]]
frudatar <addr> <fru id> <file name>
frudataw [-s|-d|-p|-l] <addr> <fru id> <file name>
frudataw <-s|-d|-p|-l> -c <addr> <fru id>
fruinfo <addr> <fru_id>
getbootdev <addr> [<fru-id> | <amc-addr>]
getconfigparam [<parameter name>]
getfanlevel <addr> <fru_id>
getfanpolicy [<addr> [<fru_id>]] [-s <addr>|site_type [<fru_id>|site_number]]
getfruledstate [-v] [<addr> [<fru_id> [<LedId>|ALL]]]
gethysteresis [ <addr> [ [ lun: ]<sensor id> | <sensor name> ] ]
gethysteresis [ <addr> -f <fru id> ]
gethysteresis [ <addr> -f amc <amc number> ]
getipmbstate <addr> [<link>]
getlanconf <address> <channel number> <parameter number> | <parameter name>
getlanconfig <channel number> <parameter number> | <parameter name>
getpefconfig <parameter name> | <parameter number> [<set selector>]
getsensoreventenable [ <addr> [ [ lun: ]<sensor_id> | <sensor name> ] ]
getsensoreventenable [ <addr> -f <fru id> ]
getsensoreventenable [ <addr> -f amc <amc number> ]
getsolconf <address> <channel number> <parameter number> | <parameter name>
getthreshold [ <addr> [ [ lun: ]<sensor id> | <sensor name> ] ]
getthreshold [ <addr> -f <fru id> ]
getthreshold [ <addr> -f amc <amc number> ]
help [<command>]
ipmc [-v] [-x] [<addr>]
localaddress
minfanlevel <addr> <fru_id> <min fan level>
minfanlevel [<min fan level>]
ping <addr> <count>
ping2 <addr> <count>
ping3 <addr> <fru-id> <count>
poll
quit
sel [clear] [ <addr> [ <number of items> [<number of first item>] ] ]
sel info [<addr>]
sendamc <addr> <amc> [<lun>:]<netfn> <command> [<parameters ...>]
sendcmd <addr> [<lun>:]<netfn> <command> [<parameters ...>]
sensor [ <addr> [ [ lun: ]<sensor id> | <sensor name> ] ]
sensor [ <addr> -f <fru id> ]
sensor [ <addr> -f amc <amc number> ]
sensordata [-t] [-d <state>] [ <addr> [ [ lun: ]<sensor id> | <sensor name> ] ]
sensordata [-t] [-d <state>] [ <addr> -f <fru id> ]
sensordata [-t] [-d <state>] [ <addr> -f amc <amc number> ]
sensorread <addr> [ lun: ]<sensor id>
session [<-v>]
setbootdev <addr> <fru-id | amc-addr> <boot-device>
setcommandpolicy <Enable|Disable> <NetFn> <CMD> [<channel>] [<LUN>]
setextracted <addr> <fru_id>
setfanlevel <addr> <fru_id> <state>
setfanpolicy <addr> <fru_id> <ENABLE | DISABLE [timeout]> [-s <addr> | site_type <fru_id> | site_number]
setfruledstate <addr> <fru_id> <LedId> | ALL <LedOp | tail> [LedColor]
setfunctionpolicy <EnableDisableMask> <NetFn> <CMD> [<channel>] [<LUN>]
sethysteresis <addr> [ lun: ]<sensor_id> | <sensor name> pos | neg <value>
setipmbstate <addr> A | B [<link>] 0|1
setlanconf <address> <channel number> <parameter number> | parameter name <parameters ...>
setlanconfig <channel number> <parameter number> | parameter name <parameters ...>
setlocked <addr> <fru_id> <value>
setpefconfig <parameter name> | <parameter number> [<set selector>] <parameters ...>
setpowerlevel <addr> <fru_id> [<pwr_lvl> | OFF] [Copy]
setsensordata <addr> [ lun: ]<sensor_id> | <sensor name> [ reading [-r] <value> ]
[ assertion <mask> ] [ deassertion <mask> ]
[ event_data <b1> <b2> <b3> | event_data_no_offset <b1> <b2> <b3>]
setsensoreventenable <addr> [ lun: ]<sensor_id> | <sensor name> global [assertion_events [deassertion_events]]
setsolconf <a>
```

#### Displaying more information about a command

Enter the following command to display more information about the threshold command:

# clia help threshold

IPM Sentry Shelf Manager Command Line Interpreter

Shows the threshold of the specified sensor

instead of <addr> user may use:

board <N>

shm <N>

to access the sensor on the specified board

getthreshold board 21 "IPMB LINK"

getthreshold 20 8

threshold [ <addr> [ [ lun: ]<sensor id> | <sensor name> ] ]

Enter the following command to display more information about the fruinfo command:

# clia help fruinfo

Pigeon Point Shelf Manager Command Line Interpreter

Display the FRU Info of the dedicated FRU in the readable format

instead of <addr> <fru_id> user may use:

power_supply <N> (valid in 2.x systems only)

fan_tray <N>

board <N>

shm <N>

to access the FRU on the specified board

fruinfo board 21 8

fruinfo power_supply 4

fruinfo <addr> <fru_id>

### minfanlevel

clia minfanlevel [<level>]

This command displays or temporarily sets the minimum fan level. The minimum fan level will return to the default setting when the chassis power is cycled or the shelf manager reboots. Under normal conditions, the cooling management algorithm gradually decreases the level for the fans in the chassis while thermal conditions stay normal. The cooling management algorithm will not try to decrease the fan level below the minimum level specified by the configuration parameter` MIN_FAN_LEVEL` or by this command. The minimum fan level affects only the automatic management of the fan level by the cooling management facility.

Enter the command with no parameters to display the current minimum fan level.

Enter the command with an integer to temporarily set the minimum fan level (until the next chassis power cycle or shelf manager reboot).

### sel

clia sel [-v] [<IPMB-address> [<record-count> [starting-entry]]]

clia sel clear [<IPMB-address>]

clia sel info [<IPMB-address>]

The System Event Log (SEL) is useful for troubleshooting as shown in the examples below.

| | You can also use the Linux command` cat /tmp/messages` to view shelf manager system log messages. This information can be useful for diagnosing system problems. This information can also help Fortinet Support diagnose shelf manager system problems.

The `sel `command shows the contents of the SEL on the specified IPM Controller (at IPMB address 20h by default). The optional` <record-count>` indicates how many records from the record number `<starting-entry>` in the SEL are displayed. The optional parameter` <starting-entry>` is the entry number of the first SEL record to print, relative to the beginning of the SEL. Both `<record-count>` and `<starting-entry>` must be within the range of 1 to the total number of records in the SEL. The default value of the optional parameter `<starting-entry>` is 1. The `<starting-entry>` is independent of the `RecordID `field of the SEL record.

The command displays the following information fields for each SEL record:

- Record ID
- Record type (currently only events are supported, for which the word “Event” is shown
- Timestamp (for timestamped records)
- Source address parameters: IPMB address, LUN and channel number
- Type and number of the sensor that generated the event
- Event/reading type code
- 3 bytes of event data, in raw and processed (if available) formats.

The command `sel clear` clears the SEL on the specified IPM Controller (at IPMB address 20h by default). The` -v` option makes the command output more user-readable.

The following example messages show that the hot swap state of FRU 0 at address 0x86 (a FortiGate-5000 series board in physical slot 6) has been M7 (communication lost) for 11 seconds. The first message indicates when the board went from the M4 state (active) to the M7 state (communication lost) and the second message shows when the board went from the M7 state back to the M4 state.

0x0332: Event: at Aug 5 11:07:18 2009; from:(0x86,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M4->M7, Cause=0x4

0x0333: Event: at Aug 5 11:07:29 2009; from:(0x86,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M7->M4, Cause=0x4

- `from:(0x86,0,0)` indicates the event comes from physical slot 6 of a FortiGate chassis.
- `sensor:(0xf0,0)` indicates a hot swap sensor.

The following example messages show that the upper non-critical threshold` (0x28 = 40)` of the temperature sensor number 12 on slot 6 has been reached for two seconds.

0x0386: Event: at Aug 5 16:16:12 2009; from:(0x86,0,0); sensor:(0x01,12); event:0x1(asserted): "Upper Non-Critical", Threshold: 0x28, Reading: 0x28

0x0387: Event: at Aug 5 16:16:14 2009; from:(0x86,0,0); sensor:(0x01,12); event:0x1(deasserted): "Upper Non-Critical", Threshold: 0x28, Reading: 0x27

You can use the `threshold `command to check the threshold values of these sensors.

# clia threshold 86 12

Pigeon Point Shelf Manager Command Line Interpreter

86: LUN: 0, Sensor # 12 ("TEMP1")

Type: Threshold (0x01), "Temperature" (0x01)

Upper Non-Critical Threshold, Raw Data: 0x28 Processed data: 40.000000 degrees C

Upper Critical Threshold, Raw Data: 0x32 Processed data: 50.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x3c Processed data: 60.000000 degrees C

The first two SEL lines below indicate a problem (last hex number is not 0x88) for the IPMB link (sensor F1) on slot 9 and 10. The problem has cleared quickly because the last two lines show last hex number is 0x88.

0x0219: Event: at Aug 6 10:39:54 2009; from:(0x88,0,0); sensor:(0xf1,1); event:0x6f(asserted): 0xA2 0x00 0x89

0x021A: Event: at Aug 6 10:39:55 2009; from:(0x8c,0,0); sensor:(0xf1,1); event:0x6f(asserted): 0xA2 0x00 0x8F

0x021C: Event: at Aug 6 10:39:55 2009; from:(0x88,0,0); sensor:(0xf1,1); event:0x6f(asserted): 0xA3 0x00 0x88

0x021E: Event: at Aug 6 10:39:56 2009; from:(0x88,0,0); sensor:(0xf1,1); event:0x6f(asserted): 0xA3 0x00 0x88

### sensor

clia sensor [-v] [<IPMB-address> [<sensor-name> | [<lun>:]<sensor-number>]]

This command displays information about specific sensor(s). The target sensor is selected by its IPM controller’s IPMB address and by sensor number or by sensor name. If neither sensor name nor sensor number is specified, information about all sensors on the specified IPM controller is displayed. If no parameters are specified, information about all known sensors is displayed.

The following information is shown for each sensor in standard mode (non verbose mode):

- IPMB address of the owning IPM controller
- Sensor number, sensor name (device ID string from the Sensor Data Records (SDRs)) and the LUN by which the sensor can be accessed
- The sensor type and event/reading type code
- The Entity ID, Entity Instance of the related entity (the FRU device ID if the sensor is associated with a FRU)

Example for slot 11 and sensor 13:

# clia sensor 90 13

Pigeon Point Shelf Manager Command Line Interpreter

90: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Belongs to entity: (0x3, 96) [FRU # 0]

# clia sensor 8890 "CPU Board Temp"

Pigeon Point Shelf Manager Command Line Interpreter

90: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Belongs to entity: (0x3, 96) [FRU # 0]

### sensordata

clia sensordata [-v] [-t] [<IPMB-address> [<sensor-name> | [<lun>:]<sensor-number>]]

This command displays the actual value of the specified sensor or sensors (for a threshold based sensor) or the currently asserted states (for a discrete sensor). The target sensor is selected by entering the IPM controller’s IPMB address and the sensor number or the sensor name. If you do not include the sensor name or number, the command displays the values of all sensors on the specified IPM controller. If you do not enter any parameters, the command displays values of all known sensors.

The following information is displayed for each sensor:

- IPMB address of the owning IPM controller.
- Sensor number, sensor name (device ID string from the SDR) and the LUN by which the sensor can be accessed.
- The sensor type and event/reading type code.
- The sensor value (for threshold-based sensors) or the mask of currently asserted states (for discrete sensors) in raw form.
- The threshold crossing status, in hexadecimal format and with decoding.

Use `-t` to displayed information only for threshold-based sensors, that have at least one of their thresholds crossed.

Example for physical slot 411(logical slot 48and IPMB address 90) and sensor 13, a temperature sensor:

# clia sensordata 90 13

Pigeon Point Shelf Manager Command Line Interpreter

8890: LUN: 0, Sensor # 13 ("CPU Board Temp")

Type: Threshold (0x01), "Temperature" (0x01)

Status: 0xc0

All event messages enabled from this sensor

Sensor scanning enabled

Initial update completed

Raw data: 44 (0x2c)

Processed data: 44.000000 degrees C

Status: 0x00

### setthreshold

setthreshold <IPMB-address> <sensor-name> <threshold-type> [-r] <value>

setthreshold <IPMB-address> [<lun>:]<sensor-number> <threshold-type> [-r] <value>

Where` <IPMB-address>` can be` board <board-number>` or` shm <shelf-manager-number>`.

`<threshold-type>` can be:

>

`upper_non_recoverable` (can be abbreviated to `unr`)

`upper_critical` (can be abbreviated to `uc`)

`upper_non_critical` (can be abbreviated to `unc`)

`lower_non_recoverable` (can be abbreviated to `lnr`)

`lower_critical` (can be abbreviated to `lc`)

`lower_non_critical` (can be abbreviated to `lnc`)

By default, the target value is specified in real units (for example, in Volts for voltage sensors or in Celsius degrees for temperature sensors). Option `–r` means that a raw value is used instead (usually a byte-size quantity, converted according to sensor-specific rules).

Using this command you can qualify the sensor number with the logical unit number (LUN) if the target controller supports sensors on multiple LUNs.` <lun>` can take the value 0, 1 or 3. (LUN 2 is reserved.) If the LUN is omitted, the command applies to the sensor with the specified sensor number on the lowest LUN. (For example, if the command specifies sensor 3 without explicit LUN qualification, and the target controller exposes sensor 3 on LUN 1 and another sensor 3 on LUN 3, the command is applied to the sensor 3 on LUN 1.)

This command can also be issued on the backup Shelf Manager; in that case, threshold values can only be set for sensors that are local to the backup Shelf Manager.

Use the following example to set the upper non-critical threshold value for the temperature sensor “emulated temp” on IPM controller 9Chto 99 degrees Celsius.

# clia threshold 9c 2

Pigeon Point Shelf Manager Command Line Interpreter

9c: LUN: 0, Sensor # 2 ("emulated temp")

Type: Threshold (0x01), "Temperature" (0x01)

Lower Non-Critical Threshold, Raw Data: 0x03, Processed Data:

3.000000 degrees C

Lower Critical Threshold, Raw Data: 0x14, Processed Data:

20.000000 degrees C

Lower Non-Recoverable Threshold, Raw Data: 0xfb, Processed

Data: -5.000000 degrees C

Upper Non-Critical Threshold, Raw Data: 0x46, Processed Data:

70.000000 degrees C

Upper Critical Threshold, Raw Data: 0x50, Processed Data:

80.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x5a, Processed

Data: 90.000000 degrees C

# clia setthreshold 9c 0:2 unc 99

Pigeon Point Shelf Manager Command Line Interpreter

Threshold set successfully

# clia threshold 9c 0:2

Pigeon Point Shelf Manager Command Line Interpreter

889c: LUN: 0, Sensor # 2 ("emulated temp")

Type: Threshold (0x01), "Temperature" (0x01)

Lower Non-Critical Threshold, Raw Data: 0x03, Processed Data:

3.000000 degrees C

Lower Critical Threshold, Raw Data: 0x14, Processed Data:

20.000000 degrees C

Lower Non-Recoverable Threshold, Raw Data: 0xfb, Processed

Data: -5.000000 degrees C

Upper Non-Critical Threshold, Raw Data: 0x63, Processed Data:

99.000000 degrees C

Upper Critical Threshold, Raw Data: 0x50, Processed Data:

80.000000 degrees C

Upper Non-Recoverable Threshold, Raw Data: 0x5a, Processed

Data: 90.000000 degrees C

### shmstatus

clia shmstatus [-v]

This command displays the Shelf Manager status in redundant configurations: Active or Backup. In verbose mode (using` -v`) the command displays more information including the status of the Shelf FRU Info, status of the Remote Management Control Protocol (RMCP) interface, and state of the backup Shelf Manager (if the Shelf Manager being queried is the active one).

The command output includes a Ready For Operation flag that shows Yes:

For the active Shelf Manager if the active shelf manger finds valid shelf FRU information and successfully initializes its RMCP interface.

For the backup Shelf Manager if the backup shelf manager successfully receives redundancy state information from the active Shelf Manager.

Example verbose mode output for an active shelf manager:

# clia shmstatus -v

Pigeon Point Shelf Manager Command Line Interpreter

Host: "Active"

Ready For Operation: Yes

Detailed State Flags: "Shelf FRU Found" "Backup Healthy" "Initial Update Sent" "RMCP Up"

### showunhealthy

clia showunhealthy

This command displays the list of FRUs that appear to have a problem. In the PICMG 3.0 context, problems are defined as FRUs for which the cause of the last hot swap state change is one of the following:

- Communication Lost
- Communication lost due to local failure
- Unexpected deactivation

If no FRUs have a problem, the command displays

There are no unhealthy components in the shelf.

The following information is shown for each FRU considered to have a problem:

- IPMB address and FRU device ID
- Current Hot Swap state
- Previous hot swap state
- Cause of the last state change.

### switchover

clia switchover [-force]

If a chassis has two shelf managers, you can enter this command to switch the active shelf manager to running as the backup shelf manager and the backup shelf manager to switch to running as the active shelf manager. You can enter this command from the active or backup shelf manger. When you enter the command the shelf managers negotiate a smooth switchover.

If you enter this command from the backup shelf manager you can include -force to force the switchover without any negotiation. The backup shelf manager immediately becomes the active shelf manager and the active shelf manager reboots and starts up as the backup shelf manager.

### terminate

clia terminate [-reboot]

This command terminates the Shelf Manager and reboots the ShMM. Including -reboot does not change the command.

clia terminate [-reboot]

This command terminates the Shelf Manager. If you include -reboot the ShMM unconditionally reboots. If you do not include -reboot, the command terminates the Shelf Manager without rebooting the ShMM.

### user

clia user [add | delete | enable | name | passwd | channel]

clia user [-v] [<user_id>]

Use this command to add, delete, modify and display RMCP user accounts for a shelf manager.

#### Display all user accounts

Enter the following command to display user account information:

clia user -v

Pigeon Point Shelf Manager Command Line Interpreter

1: ""

Channels 0-15 Privilege level: "Administrator"

Flags: "IPMI Messaging"

7: "TEST1" Disabled

Channels 0-15 Privilege level: "NO ACCESS"

Include` -v` to display disabled user accounts. For each user account the command displays:

- User ID
- User name
- Channel access information for each IPMI channel: the maximum privilege level of that user account on that channel, and channel access flags. If the channel access information is the same for several channels, the output displays the information for the channel number range.

#### Adding a user account

Use the following command syntax to add a user account:

user add <user_id> <user_name> <channel_access_flags> <privilege_level> <password>

This command adds a new RMCP user account to the shelf manager. The command also sets the same maximum privilege level and channel access flags for all channels. Where:

- `<user_id>` is a valid user ID
- `<user_name>` is a user name (truncated to the 16 characters without notice)
- `<channel_access_flags>` is the first byte of the `SetUserInfo `commands (only bits 4,5,6 are meaningful)

- bit 6 enables IPMI messaging
- bit 5 enables link authentication
- bit 4 restricts the user to callback

- `<privilege_level>` is the user account privilege level
- `<password>` is the user account password (truncated to the 16 characters without notice).

For example, add a user account with user ID 9, user name` user_1`, administrator privilege level, and password `my-password`.

clia user

Pigeon Point Shelf Manager Command Line Interpreter

1: ""

Channels 0-15 Privilege level: "Administrator"

Flags: "IPMI Messaging"

clia user add 9 "user_1" 0x40 4 "my-password"

Pigeon Point Shelf Manager Command Line Interpreter

User 9 added successfuly

clia user

Pigeon Point Shelf Manager Command Line Interpreter

1: ""

Channels 0-15 Privilege level: "Administrator"

Flags: "IPMI Messaging"

9: "user_1"

Channels 0-15 Privilege level: "Administrator"

Flags: "IPMI Messaging"

Deleting user accounts

Use the following command syntax to delete user accounts:

clia user delete <user_id>

For example, enter the following command to delete user account 23:

clia user delete 23

#### Disabling and enabling user accounts

Use the following command syntax to disable and enable user accounts.

clia user enable <user_id> {1 | 0}

Where 1 enables the user account and 2 disables the user account.

User accounts are enabled when you add them. You can use the command `clia user -v` to display enabled user accounts. When you use the `clia user-v` command, entries for disabled user accounts include `Disabled`. If you don’t include` -v` the command only displays enabled user accounts.

For example, enter the following command to disable user account 34:

clia user enable 34 0

#### Changing a user account user name

Use the following command syntax to change a user account user name:

clia user name <user_id> <new_user_name>

Where `<user_id>` is the user account user ID and `<new_user_name>` is the new user name.

For example, enter the following command to change the user name of user account 2 to new-name:

clia user name 2 new-name

#### Changing a user account password

Use the following command syntax to change a user account password:

clia user passwd <user_id> <new_password>

Where` <user_id>` is the user account ID and `<new_password>` is the new password.

For example, enter the following command to change the user name of user account 6 to `NEW-password`:

clia user password 6 NEW-password

### version

clia version

This command displays version information for the Shelf Manager software.

# clia version

```
Pigeon Point Shelf Manager ver. 3.4.2.4
Pigeon Point and the stylized lighthouse logo are trademarks of Pigeon Point Systems.
Copyright (c) 2002-2015 Pigeon Point Systems
All rights reserved
Build date/time: May 21 2015 08:58:21
Carrier: HPDL/COMTEL-G4
Carrier subtype: 0; subversion: 0
Cooling management: Default
Carrier Product ID: Comtel G4 ShMC Radial Rev0.3
Chassis Product ID: Comtel G4 CO14 Radial IPMB Rev 0.11
#
```

## Generating SNMP traps for shelf manager system events

This section describes how to configure the shelf manager to send SNMP traps when a component of a chassis or a board in a chassis fails or encounters a problem (for example, a temperature sensor exceeds its range). This section describes how to configure the shelf manager to send traps when a chassis FRU changes its FRU state. FRU state changes are listed in board.

### Example SNMP configuration

This section describes how to configure a FortiGate-5000 series chassis shelf manager to send SNMP traps to an SNMP manager. The shelf manger IP address is 172.20.120.150 and the SNMP manager IP address is 172.20.120.11. The SNMP manager does not require MIBs or any special configuration to receive traps from the shelf manager.

###### Example SNMP network configuration

For this example, the FortiGate-5000 series chassis is a FortiGate-5144C chassis with a FortiSwitch-5000 series board in logical slot 1, FortiGate-5000 series boards in logical slots 6, 8, 10, and 11. The same settings will work for a FortiGate-5140, FortiGate-5060 or FortiGate-5050 chassis after making adjustments for the slot numbers.

To configure the shelf manager to send SNMP traps you must configure shelf manager Platform Event Filtering (PEF) to provide a mechanism for sending SNMP traps. To configure PEF you add an event filter table that sets the events that trigger an action and the action to take. The events can be a FRU state change or a sensor alert. The action to take is to send an SNMP trap to the SNMP server.

When a PEF triggers an alert, the shelf manager uses an Alert Policy to determine the action to take. An alert policy is a collection of one or more alert destinations. You can create multiple alert policies and configure multiple destinations for each policy. This section describes how to create one alert policy, called alert policy number 5. The alert policy number is used in an Event Filter Entry to select the alert policy to use when an alert filter matches an event.

The combination of event filter entry and alert destination are used to select a given Alert String from a set of strings kept in the PEF configuration parameters. This enables different strings to be sent based on what event filter was matched and where the alert is being sent.

This example configuration of an Event filter table, Alert Policy table and Alert String table sends alerts following FRU state changes. The alerts which will be sent from the shelf manager will be SNMP traps whose format is defined in the Platform Event Trap Format specification. The example is for alert channel 1 which is the Eth0 interface of shelf manager number 1.

The basic requirements for configuring SNMP traps are the same for all shelf manager firmware versions. However, some more recent versions of the shelf manager firmware support more options (for example, you can set the Platform Event Trap (PET) Format to different levels only on some shelf manager firmware releases).

###### To configure the shelf manager LAN alert destination

1. Log into the shelf manager CLI.
2. Set alert type for channel 1 and destination number 2. This command sets the alert type to 0 0 0 which means an unacknowledged PET trap, with 0 timeout and 0 retry count:
`# clia setlanconfig 1 destination_type 2 0 0 0`
3.

Set the destination IP and MAC address, which is the IP and MAC address of the SNMP server.
`# clia setlanconfig 1 destination_address 2 0 172.20.120.11 00:1A:A0:2F:BC:C6`

| | The SNMP server can be on a different subnet. If it is on a different subnet, the MAC address in the command should be the MAC address of the gateway that the shelf manager connects through to reach the SNMP server.

###### To set the community name used in PET traps

1. Use the following command to set the community name used in PET traps. This can be any community name, the default is public.
`# clia setlanconfig 1 16 “<community_name>`”
2. For example, use the following command to set the community name to MyCommunity
`# clia setlanconfig 1 16 MyCommunity`
3. You can enter the following command to confirm that the community name has been changed:
`# clia getlanconfig 1`
`Authentication Type Support: 0x17 ( None MD2 MD5 Straight Password/Key )`
`Authentication Type Enables:`
`.`
`.`
`.`
`Backup Gateway MAC Address: N/`

`Community String: *"MyCommunity"*`
`Number of Destinations: 16`
.
.
.

###### To configure the PEF event filter table

1. Enable PEF and enter a PEF control flag:
`# clia setpefconfig control 1`
This command sets an 8-bit value, entered in hexadecimal and treated as a bit mask, that represents control flags for PEF. The control value 1 enables the PEF.
2. Enable alert actions:
`# clia setpefconfig action_control 1`
3. An 8-bit value entered in hexadecimal and treated as a bit mask. Setting action_control to 1 enables alert actions.
4. Delay PEF and delay alerts for 60 seconds after the system powers up:
`# clia setpefconfig startup_delay 60`
`# clia setpefconfig alert_startup_delay 60`
5. Add event filter entries. The syntax of the command is:
`# clia setpefconfig event_filter <entry_number> <flter_configuration> <filter_action> <alert_policy_number> <severity> <IPMB_address> <channel> <sensor_type> <sensor_number> <event_type> <event_offset> 0 0 0 0 0 0 0 0 0`
Each event filter command adds or edits and event filter table entry. Each entry consists of a <entry_number> and a <filter_action> followed by 19 numeric values, in hexadecimal, encoded according to the definition in table 15-2 of the IPMI specification version 1.5 ([http://download.intel.com/design/servers/ipmi/IPMIv1_5rev1_1.pdf](http://download.intel.com/design/servers/ipmi/IPMIv1_5rev1_1.pdf)).

- `<entry_number>` is the filter entry number. Each entry must have a different number. Adding a second entry with the same number overwrites the first entry with that number.
- `<filter_configuration>` In this example the filter configuration is ways set to 80 to enable the filter.
- `<filter_action>` In this example the filter action is ways set to 1 to set the action to alert.
- `<alert_policy_number>` In this example the alert policy number is 5.
- `<severity>` In this example the severity is 02 which means information level messages and higher can trigger traps. Normally you would set severity to 08 for non-critical conditions, 10 for critical conditions, or 20 for non-recoverable conditions to limit the number of traps sent.
- `<IPMB_address>` is the IPMB address of the FRU for which the alert is generated. See IPMB addresses, logical and physical slot numbers, and FRU ids.
- `<channel>` is the channel to match. FF means any channel.
- `<sensor_type>` is the type of sensor. FF means any sensor, F0 means hot swap. See Sensor types.
- `<sensor_number>` is the number of the sensor. FF means any sensor.
- `<event_type>` is the event or reading type. FF means any event type.
- `<event_offset>` is the event offset mask. FF FF means any event offset mask.
- `0 0 0 0 0 0 0 0 0` are additional settings to add granularity and boolean logic for selecting particluar events. In this example they are all set to 0 which means they have no effect.

Add filter entry 1 for the FortiSwitch board in logical slot 1. The filter entry uses filter configuration 80, sets the action to alert (1), references alert policy 5, sets the severity level to 02, is for IPMB address 82 (the first hub slot), any channel (FF), is for the hot swap sensor (F0), is for any sensor number (FF), any sensor offset (FF), any event type (FF), and any event offset (FF).

clia setpefconfig event_filter 1 80 1 5 02 82 FF F0 FF FF FF FF 0 0 0 0 0 0 0 0 0

Add filter entry 6 for the FortiGate-5005FA2 board in logical slot 6. The filter entry uses filter configuration 80, sets the action to alert (1), references alert policy 5, sets the severity level to 02, is for IPMB address 8C (physical slot 10 in a 5144C chassis), any channel (FF), is for any sensor (FF), is for any sensor number (FF), any sensor offset (FF), any event type (FF), and any event offset (FF).

clia setpefconfig event_filter 6 80 1 5 02 8C FF FF FF FF FF FF 0 0 0 0 0 0 0 0 0

Add filter entry 8 for the FortiGate board in logical slot 8. The filter entry uses filter configuration 80, sets the action to alert (1), references alert policy 5, sets the severity level to 02, is for IPMB address 90 (physical slot 10 in a FortiGate-5144C chassis), any channel (FF), is for the hot swap sensor (F0), is for any sensor number (FF), any sensor offset (FF), any event type (FF), and any event offset (FF)

clia setpefconfig event_filter 6 80 1 5 02 8C FF FF FF FF FF FF 0 0 0 0 0 0 0 0 0

Add filter entry 10 for the FortiGate board in logical slot 10 (IPMB address 94).

clia setpefconfig event_filter 10 80 1 5 02 94 FF FF FF FF FF FF 0 0 0 0 0 0 0 0 0

Add filter entry 11 for the FortiGate board in logical slot 11 (IPMB address 96).

clia setpefconfig event_filter 11 80 1 5 02 96 FF FF FF FF FF FF 0 0 0 0 0 0 0 0 0

Add filter entry 20 for the FRUs at IPMB address 20 (PEMs, Fans, etc)

clia setpefconfig event_filter 20 80 1 5 02 20 FF FF FF FF FF FF 0 0 0 0 0 0 0 0 0

###### To configure the alert policy and string tables

1. Set alert policy table entry 8 with alert policy number 5, policy enabled, alert always sent, destination channel 1, destination address 2 and alert string selector 7
`clia setpefconfig alert_policy 8 5 8 1 2 7`
2. Set the alert string selector 7 equal to test alert message.
`clia setpefconfig alert_string 7 “test alert message”`

### Testing the configuration

A simple test of the configuration to make sure the SNMP manager can receive traps. Since in most cases in this example the event filter is set for any channel and any sensor any simple state change should trigger a trap. The following steps show to enter a command to deactivate selected FRUs which will result in a trap being sent.

The format of SNMP traps produced by the shelf manager is specified in the IPMI Platform Event Trap Format Specification v1.0 document ([http://download.intel.com/design/servers/ipmi/PET100.pdf](http://download.intel.com/design/servers/ipmi/PET100.pdf)).

Enter the following command to view the state of PEM 1 in a FortiGate-5000 series chassis.

```
# clia fru 20 7
0: FRU # 7
Entity: (0x15, 0x60)
Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)
Device ID String: "PEMA1"
```

Enter the following command to deactivate this PEM:

# clia deactivate 20 7

Enter the following command to display the system event log.

# clia sel

0x0001: Event: at Jul 8 17:12:21 2008; from:(0x20,0,0); sensor:(0xf0,9);

event:0x6f(asserted): HotSwap: FRU 7 M4->M6, Cause=0x1

0x0002: Event: at Jul 8 17:12:21 2008; from:(0x20,0,0); sensor:(0x12,133);

event:0x6f(asserted): 0xC4 0x01 0x00

0x0003: Event: at Jul 8 17:12:21 2008; from:(0x20,0,0); sensor:(0xf0,9);

event:0x6f(asserted): HotSwap: FRU 7 M6->M1, Cause=0x0

0x0004: Event: at Jul 8 17:12:21 2008; from:(0x20,0,0); sensor:(0x12,133);

event:0x6f(asserted): 0xC4 0x01 0x00

The event log shows two state changes: M4 -> M6 -> M1 Two SNMP traps are generated.

Enter the following command to re-activate this PEM:

# clia activate 20 7

As PEM B is activating, there are three state changes (M1 -> M2 -> M3 -> M4) and three traps sent.

### SNMP trap details

The trap below could be sent when PEM B state changes from M4 to M6. The important trap fields are the specific trap field (in red below) and the variable bindings fields (in blue). Byte 2 of the specific trap field shows the sensor type (f0 = hot swap) and the 4th byte is the event offset (06 = assertion to state 6= M6).

The variable bindings fields which are in bold in the trace below are the following bytes:

- Byte 26 = Event Source Type = Class of device or type of software that originated the event
- Byte 27 = Event Severity
- Byte 28 = Sensor Device byte = Identifies the instance of the device that holds the sensor that generated the event
- Byte 29 = Sensor Number

Sensor number 9 is the hot swap sensor for PEM B:

# clia sensor 20 9

20: LUN: 0, Sensor # 9 ("FRU 7 HOT_SWAP")

Type: Discrete (0x6f), "Hot Swap" (0xf0)

Belongs to entity: (0xa, 97) [FRU # 7]

No. Time Source Destination Protocol Info

1 17:11:21.469567 192.168.181.66 192.168.182.86 SNMP trap

Frame 1 (177 bytes on wire, 177 bytes captured)

Ethernet II, Src: RapidCit_5f:cc:97 (00:e0:16:5f:cc:97), Dst: Vmware_3c:55:c0 (00:0c:29:3c:55:c0)

Destination: Vmware_3c:55:c0 (00:0c:29:3c:55:c0)

Source: RapidCit_5f:cc:97 (00:e0:16:5f:cc:97)

Type: IP (0x0800)

Internet Protocol, Src: 192.168.181.66 (192.168.181.66), Dst: 192.168.182.86 (192.168.182.86)

User Datagram Protocol, Src Port: 1024 (1024), Dst Port: snmptrap (162)

Simple Network Management Protocol

version: version-1 (0)

community: public

data: trap (4)

trap

enterprise: 1.3.6.1.4.1.3183.1.1 (SNMPv2-SMI::enterprises.3183.1.1)

agent-addr: internet (0)

internet: 192.168.181.66 (192.168.181.66)

generic-trap: enterpriseSpecific (6)

specific-trap: 15757062

time-stamp: 1975765011

variable-bindings: 1 item

Item

name: 1.3.6.1.4.1.3183.1.1.1 (SNMPv2-SMI::enterprises.3183.1.1.1)

valueType: value (0)

value: simple (4294967295)

simple: string-value (1)

Value: Hex-STRING: 54 FA FC B6 41 50 11 DD 00 80 00 50 C2 3F F0 9A 00 4F 13 C8 C3 75 00 00 20 20 02 20 09 00 00 A6 14 07 00 00 00 00 00 19 0A 40 00 00 00 00 80 53 01 74 65 73 74 20 61 6C 65 72 74 20 6D 65 73 73 61 67 65 00 C1

Packet bytes :

0000 00 0c 29 3c 55 c0 00 e0 16 5f cc 97 08 00 45 00 ..)<U...._....E.

0010 00 a3 00 00 40 00 3e 11 4f 60 c0 a8 b5 42 c0 a8 ....@.>.O`...B..

0020 b6 56 04 00 00 a2 00 8f 6a 28 30 81 84 02 01 00 .V......j(0.....

0030 04 06 70 75 62 6c 69 63 a4 77 06 09 2b 06 01 04 ..public.w..+...

0040 01 98 6f 01 01 40 04 c0 a8 b5 42 02 01 06 02 04 ..o..@....B.....

0050 00 f0 6f 06 43 04 75 c3 c8 13 30 55 30 53 06 0a ..o.C.u...0U0S..

0060 2b 06 01 04 01 98 6f 01 01 01 04 45 54 fa fc b6 +.....o....ET...

0070 41 50 11 dd 00 80 00 50 c2 3f f0 9a 00 4f 13 c8 AP.....P.?...O..

0080 c3 75 00 00 20 20 02 20 09 00 00 a6 14 07 00 00 .u.. . ........

0090 00 00 00 19 0a 40 00 00 00 00 80 53 01 74 65 73 .....@.....S.tes

00a0 74 20 61 6c 65 72 74 20 6d 65 73 73 61 67 65 00 t alert message.

00b0 c1

Some releases of the Shelf Manager allow selecting between three PET formats. The values are defined as follows:

>

0 = the default IPMI format defined by IPMI Platform Event Trap Format v1.0 specification.

1 = plain text format; all the event details are sent as plain ASCII text in a single variable.

2 = multi-variable format; each event field is encoded as a separate variable

### Removing and inserting a fan tray

You could also test traps by removing and then inserting fan tray 1.Removing a fan tray causes a state change (M4 -> M7) and a SNMP trapis sent with byte 4 of specific trap field = 07. Byte 29 of variable binding fields equal to 06 = FRU 4 hot swap sensor.

# clia fru 20 4

20: FRU # 4

Entity: (0x1e, 0x61)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change

Cause: Normal State Change (0x0)

Device ID String: "Fan Tray 1"

# clia sensor 20 6

20: LUN: 0, Sensor # 6 ("FRU 4 HOT_SWAP")

Type: Discrete (0x6f), "Hot Swap" (0xf0)

Belongs to entity: (0x1e, 97) [FRU # 4]

When inserted, there are 4 state changes and 4 SNMP traps sent.

### Setting up SNMP polling for the shelf manager

To allow an SNMP manager to poll (monitor) the shelf manager you need to change the community strings in the shelf manager SNMP configuration file (snmpd.conf). Change them to the community strings used by your organization or SNMP manager. Once you change the community strings in the configuration file you must also restart the shelf manager snmpd process.

###### To change the shelf manager SNMP community strings

1. Log into the shelf manager CLI.
2. Use the vi editor to edit the snmp.conf file. Enter the command:
`vi snmpd.conf`
3. Scroll down to the part of the file that is similar to the following:
`# First, map "public" community name (COMMUNITY) into a security name`
`# (local and mynetwork, depending on where the request is coming from):`
`#`
`# sec.name source community`
`com2sec local localhost yourwritecommunity`
`com2sec mynetwork default yourreadcommunity`
4. Change `yourwritecommunity `and `yourreadcommunity `to your write and read community strings.
5. enter `:wq` to save the file and quit the vi editor.

###### To restart the shelf manager snmpd process

1. Enter the following command to list all processes running on the shelf manager:
`ps`
2. Search the output for a line that contains snmpd -c /etc/snmpd.conf. For example:
`930 root 2264 S snmpd -c /etc/snmpd.conf`
3. Enter the following command to stop this process:
`kill -9 930`
In this example, the ID of the process to be stopped is 930. On your shelf manager the process ID will most likely be different.
4. Enter the following command to restart the snmpd process:
`# daemon -f snmpd -c /etc/snmpd.conf`
5. To confirm that the process has restarted enter the `ps` command again and confirm that the `snmpd `process is in the list.
6. Use an SNMP manager or any tool that can send SNMP queries (for example iReasoning or Wireshark) to verify that the shelf manager can respond to SNMP polling requests using the configured community strings.

## Using the shelf manager system event log (SEL)

The chassis system event log (SEL) records all system events and this section describes how to read and interpret the SEL.

### Before you begin

Before going further in this section, you should log into your active shelf manager and enter the following commands. This will be a good reference for what you physically have in your system and will help with understanding other areas of this section.

# clia ipmc

# clia fru

# clia sensor

# clia sel

### Chassis design background

All the devices in an ATCA chassis are controlled and monitored through an Intelligent Platform Management Controllers (IPMC). Each shelf manager and all ATCA boards have their own physical IPMC chip and are assigned an IPMC address. Their unique address is assigned based on what chassis slot they are physically inserted into. Additionally, there is a reserved logical chassis IPMC address of 20 hex which is created and controlled by the active shelf manager.

- Shelf Manager slot 1 = IPMC address 10
- Shelf Manager slot 2 = IPMC address 12
- ATCA slot 1 = IPMC address 82
- ATCA slot 14 = IPMC address 9C
- Logical IPMC from Active Shelf Manager = IPMC address 20
The IPMC connects to and monitors the readings on various sensors located on devices in the system. These devices are typically called FRUs. The term FRU generally refers to any removable or field replaceable component, but in a more technical view can be any unique device in the system even if it is not removable, such as a backplane.
- FortiGate-5001A in ATCA slot 1 = (IPMC 82) FRU 0
- Shelf Manager in SM slot 1 = (IPMC 10) FRU 0
- Shelf Manager in SM slot 2 = (IPMC 12) FRU 0

All the other FRU devices that make up a chassis are referenced through the logical IPMC address 20.

Fan Tray 1 = (IPMC 20) FRU 3

Fan Tray 2 = (IPMC 20) FRU 4

PEM1 (A1) = (IPMC 20) FRU 7

See IPMB addresses, logical and physical slot numbers, and FRU ids for a complete list.

The sensors on the various FRUs report back to their respective IPMC. Sensors connected to chassis FRU devices like the fan trays or power entry modules can report back their sensor readings through either IPMC 10h/12h or through the Logical 20h address, but not both. Sensors on ATCA boards always report back through their respective blade IPMC address.

- Backup battery voltage sensor on SM1 = (IPMC 10) Sensor #6
- RPM of fan 1 of 2 in Fan Tray 0 = (IPMC 10) Sensor #7
- RPM of fan 2 of 2 in Fan Tray 2 = (IPMC 10) Sensor #14
- Physical presence of Fan Tray 2 = (IPMC 20) Sensor #14
- Chassis center exhaust temperature = (IPMC 20) sensor #120
- Slot 1 FG-5005FA2 ambient incoming temp = (IPMC 82) Sensor #12

You can check the IPMB bus state (if the bus it in failure, nothing works). A backup bus exists so there are 2 IPMB buses handled by the active shelf manager (and not one bus per shelf manager). Use the following command to check the IPMB bus state:

# clia getipmbstate 10

Pigeon Point Shelf Manager Command Line Interpreter

10: Link: 0, LUN: 0, Sensor # 1 ("IPMB LINK")

Bus Status: 0x8 (IPMB-A Enabled, IPMB-B Enabled)

IPMB A State: 0x08 (LocalControl, No failure)

IPMB B State: 0x08 (LocalControl, No failure)

### Alarm LEDs

Alarms are also reported by LEDs on the chassis shelf alarm panel or shelf manager. FRUs such as fan trays and PEMs also have alarm LEDs. So for example, if a FAN goes into an alarm state, the alarm LED located on the FAN turns to RED.

### Reading the SEL

Every time an event occurs in a chassis, the respective IPMC controller sends notification to the shelf manager that the event has happened and an entry is added to the SEL. The log entry that is created depends on the sensor that triggered the event and the type of data that the sensor reads.

All events are logged, this includes normal system events as well as alarms and critical events. For example, insertion a board generate a number of event log messages because the board is now present, has notified the shelf manager that it’s ready to work, that it’s received the command to power up into operational mode, and that it’s now active in the chassis. This is seen as clustered entries in the SEL where the same IPMC moves from M0-M1 all the way up to M3-M4, where M4 is fully operating.

Alarm events such as fans starting to spin at slower rates due to age, or dips in the -48VDC power input or even blown fuses are also added to the SEL.

The following example event log entry records that the rear fan in Fan Tray 1 (middle fan tray) is spinning below the required RPM rate.

0x018D: Event: at Jan 1 00:02:15 1970; from:(0x10,0,0); sensor:(0x04,10); event:0x1(asserted): "Upper Critical", Threshold: 0xff, Reading: 0xff

Where:

- `0x018D `The event ID, every new event increments by 1h. So the next event in the log file will be tagged with 0x018E. You can use this to keep track of what line you are on in the file.
- `Event: at Jan 1 00:02:15 1970`; The date and time that the event occurred.
- `from:(0x10,0,0)`; In this string, 0x10 is the IPMC controller to which the sensor is attached. In this message its referencing an event monitored by the shelf manager in slot #1.
- `sensor:(0x04,10);` The first part 0x04 can be ignored, the 10 shows the ID of the Sensor that generated the alarm.
- `event:0x1(asserted)`: Sensors show when an event is triggered because of something going wrong, but also when they return to normal. In this case, asserted is the key point, meaning that the sensor has observed that the device has gone outside the bounds or thresholds that have been set for it. Had this contained deasserted it would mean the device has returned to its normal operating mode.
- `Upper Critical`", Threshold: ss a reference to the specific threshold level that the device exceeded. Some events like thermal events could have multiple threshold levels. The first event could simply notify the shelf manager that it’s getting too hot, to which the shelf manager would then notify the fans in the system to speed up to help cool the board better, at which point the sensor would deassert the event. Another, higher level thermal event could notify the shelf manager that the board has now exceeded its maximum thermal operating limit, to which the shelf manager would tell it to deactivate and shut down.
- `Reading: 0xff` represents a raw value sent with the event, typically for more technical troubleshooting review by the manufacturer. Data is rarely published for these values.

Reviewing the SEL messages from the IPMC, FRU and Sensor commands will show you exactly what devices are in your chassis, what the FRU IDs are for the devices that connect to them, and all the sensor numbers that each of these devices contain. You should be able to no identify the vast majority of both good and bad events that have happened to your chassis and blades.

For more advanced users you can try using `–v` after many of the Shelf Manager commands or running the `sensordata`, `Threshold`, and `Fruinfo` commands to get more detailed information on each sensor and FRU device.

### Clearing SEL logs

Use the following command to clear SEL logs:

# clia sel clear

### Example IPMC log output

clia ipmc

Pigeon Point Shelf Manager Command Line Interpreter

10: Entity: (0xf0, 0x60) Maximum FRU device ID: 0x00

PICMG Version 2.3

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID: 0x07, Revision: 0, Firmware: 3.40 (ver 3.4.0), IPMI ver 2.0

20: Entity: (0xf0, 0x1) Maximum FRU device ID: 0x0a

PICMG Version 2.3

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID: 0x07, Revision: 0, Firmware: 3.40 (ver 3.4.0), IPMI ver 2.0

82: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

84: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

86: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

88: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

8a: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M6 (Deactivation In Progress), Last State Change Cause: Unknown (0xf)

8c: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

8e: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

90: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

94: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M5 (Deactivation Request), Last State Change Cause: Unknown (0xf)

9a: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M5 (Deactivation Request), Last State Change Cause: Unknown (0xf)

9c: Entity: (0xa0, 0x60) Maximum FRU device ID: 0x00

Hot Swap State: M7 (Communication Lost), Previous: M4 (Active), Last State Change Cause: Unknown (0xf)

### Example FRU log output

# clia fru

Pigeon Point Shelf Manager Command Line Interpreter

10: FRU # 0

Entity: (0xf0, 0x60)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "Carrier_FRU"

20: FRU # 0

Entity: (0xf0, 0x1)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "PPS BMC"

20: FRU # 1

Entity: (0xf2, 0x60)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "ShelfFRU1"

20: FRU # 2

Entity: (0xf2, 0x61)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "ShelfFRU2"

20: FRU # 3

Entity: (0x1e, 0x60)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "FanTray1"

20: FRU # 4

Entity: (0x1e, 0x61)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "FanTray2"

20: FRU # 5

Entity: (0x1e, 0x62)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "FanTray3"

20: FRU # 6

Entity: (0x1e, 0x63)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "FanTray4"

20: FRU # 7

Entity: (0x15, 0x60)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "PEMA1"

20: FRU # 8

Entity: (0x15, 0x61)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "PEMA2"

20: FRU # 9

Entity: (0x15, 0x62)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "PEMB1"

20: FRU # 10

Entity: (0x15, 0x63)

Hot Swap State: M4 (Active), Previous: M3 (Activation In Process), Last State Change Cause: Normal State Change (0x0)

Device ID String: "PEMB2"

### Example sensor log output

# clia sensordata

```
Pigeon Point Shelf Manager Command Line Interpreter

10: LUN: 0, Sensor # 0 ("FRU 0 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 1 ("IPMB LINK")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 2 ("Local Temp")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 3 ("IPMB CROSS LINK")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 128 ("HWRI State")
Type: Discrete (0x6f), "OEM reserved" (0xde)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 129 ("Reboot Reason")
Type: Discrete (0x6f), "OEM reserved" (0xdd)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 230 ("Eth Switch Link2")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 231 ("Eth Switch Link3")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 232 ("Eth Switch Link4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 234 ("I2C Switch Ch1 i")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 235 ("I2C Switch Ch2 i")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 236 ("I2C Switch Ch3 i")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 237 ("I2C Switch Ch4 i")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 240 ("Shelf BP ID")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0xf0, 96): [FRU # 0]

10: LUN: 0, Sensor # 250 ("SDR Rev 0.21 HPD")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0xf0, 96): [FRU # 0]

# clia sensor 20

Pigeon Point Shelf Manager Command Line Interpreter

20: LUN: 0, Sensor # 0 ("FRU 0 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 3, Sensor # 0 ("HPI Sys Event")
Type: Discrete (0x6f), "OEM reserved" (0xdb)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 2 ("FRU 1 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0xf2, 96): [FRU # 1]

20: LUN: 0, Sensor # 3 ("FRU 2 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0xf2, 97): [FRU # 2]

20: LUN: 0, Sensor # 4 ("FRU 3 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 0, Sensor # 5 ("FRU 4 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 0, Sensor # 6 ("FRU 5 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 7 ("FRU 6 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 8 ("FRU 7 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 0, Sensor # 9 ("FRU 8 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 10 ("FRU 9 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 11 ("FRU 10 HOT_SWAP")
Type: Discrete (0x6f), "Hot Swap" (0xf0)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 0, Sensor # 12 ("IPMB LINK 1")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 13 ("IPMB LINK 8")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 14 ("IPMB LINK 9")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 15 ("IPMB LINK 7")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 16 ("IPMB LINK 10")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 17 ("IPMB LINK 6")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 18 ("IPMB LINK 11")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 19 ("IPMB LINK 5")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 20 ("IPMB LINK 12")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 21 ("IPMB LINK 4")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 22 ("IPMB LINK 13")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 23 ("IPMB LINK 3")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 24 ("IPMB LINK 14")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 25 ("IPMB LINK 2")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 26 ("IPMB LINK 15")
Type: Discrete (0x6f), "IPMB Link" (0xf1)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 119 ("TelcoAlarmInput")
Type: Discrete (0x6f), "TELCO Alarm Input" (0xf4)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 131 ("TELCO Alarms")
Type: Discrete (0x6f), "OEM reserved" (0xdf)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 132 ("BMC Watchdog")
Type: Discrete (0x6f), "Watchdog 2" (0x23)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 133 ("SYSTEM EVENT")
Type: Discrete (0x6f), "System Event" (0x12)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 135 ("FT Oper.Status")
Type: Discrete (0x0b), "Management Subsystem Health" (0x28)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 136 ("Cooling State")
Type: Discrete (0x07), "Management Subsystem Health" (0x28)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 137 ("Fans State")
Type: Discrete (0x07), "Management Subsystem Health" (0x28)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 138 ("SHM Redundancy")
Type: Discrete (0x0b), "Management Subsystem Health" (0x28)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 1, Sensor # 141 ("FT1 Power Good")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 142 ("FT1 Feed1 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 143 ("FT1 Feed2 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 144 ("FT1 Feed1 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 145 ("FT1 Feed2 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 146 ("FT1 FW Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 147 ("FT1 AUX Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 1, Sensor # 151 ("FT2 Power Good")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 152 ("FT2 Feed1 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 153 ("FT2 Feed2 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 154 ("FT2 Feed1 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 155 ("FT2 Feed2 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 156 ("FT2 FW Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 157 ("FT2 AUX Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 0, Sensor # 160 ("PEM A1 Temperatu")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 161 ("FT3 Power Good")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 161 ("PEM A1 FuseFeed1")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 0, Sensor # 162 ("PEM A1 FuseFeed2")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 163 ("FT3 Feed2 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 163 ("PEM A1 FuseFeed3")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 164 ("FT3 Feed1 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 164 ("PEM A1 FuseFeed4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 165 ("FT3 Feed2 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 165 ("PEM A1 In1_4 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 166 ("FT3 FW Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 166 ("PEM A1 Rev.In1_4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 167 ("FT3 AUX Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 171 ("FT4 Power Good")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 171 ("PEM A1 In5_8 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 172 ("FT4 Feed1 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 172 ("PEM A1 Rev.In5_8")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 1, Sensor # 173 ("FT4 Feed2 Power ")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 174 ("FT4 Feed1 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 175 ("FT4 Feed2 Fuse P")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 176 ("FT4 FW Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 177 ("FT4 AUX Rev")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 179 ("PEM A1 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 96): [FRU # 7]

20: LUN: 0, Sensor # 180 ("PEM A1 Temperatu")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 181 ("PEM A2 FuseFeed1")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 182 ("PEM A2 FuseFeed2")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 183 ("PEM A2 FuseFeed3")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 184 ("PEM A2 FuseFeed4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 185 ("PEM A2 In1_4 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 186 ("PEM A2 Rev.In1_4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 191 ("PEM A2 In5_8 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 192 ("PEM A2 Rev.In5_8")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 199 ("PEM A2 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 97): [FRU # 8]

20: LUN: 0, Sensor # 200 ("PEM B1 Temperatu")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 201 ("PEM B1 FuseFeed1")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 202 ("PEM B1 FuseFeed2")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 203 ("PEM B1 FuseFeed3")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 204 ("PEM B1 FuseFeed4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 205 ("PEM B1 In1_4 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 206 ("PEM B1 Rev.In1_4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 211 ("PEM B1 In5_8 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 212 ("PEM B1 Rev.In5_8")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 218 ("Intake Temperatu")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 219 ("PEM B1 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 98): [FRU # 9]

20: LUN: 0, Sensor # 220 ("PEM B2 Temperatu")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 0, Sensor # 221 ("PEM B2 FuseFeed1")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 221 ("PEM A1 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 222 ("PEM B2 FuseFeed2")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 222 ("PEM A2 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 223 ("PEM B2 FuseFeed3")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 223 ("PEM B1 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 224 ("PEM B2 FuseFeed4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 224 ("PEM B2 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 225 ("PEM B2 In1_4 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 225 ("FT1 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 226 ("PEM B2 Rev.In1_4")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 226 ("FT2 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 1, Sensor # 227 ("FT3 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 1, Sensor # 228 ("FT4 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 231 ("PEM B2 In5_8 48V")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 0, Sensor # 232 ("PEM B2 Rev.In5_8")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 1, Sensor # 232 ("AirFilter Presen")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 0, Sensor # 235 ("FAN1 Exhaust Tem")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 0, Sensor # 236 ("FAN2 Exhaust Tem")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 0, Sensor # 237 ("FAN3 Exhaust Tem")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 238 ("FT1 ESTD")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 3, Sensor # 238 ("FT3 ESTD")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 0, Sensor # 238 ("FAN4 Exhaust Tem")
Type: Threshold (0x01), "Temperature" (0x01)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 239 ("FT2 ESTD")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 3, Sensor # 239 ("FT4 ESTD")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 239 ("PEM B2 Presence")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x15, 99): [FRU # 10]

20: LUN: 0, Sensor # 240 ("FAN1 RPM")
Type: Threshold (0x01), "Fan" (0x04)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 0, Sensor # 241 ("FAN2 RPM")
Type: Threshold (0x01), "Fan" (0x04)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 1, Sensor # 242 ("FT1 INIT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 0, Sensor # 242 ("FAN3 RPM")
Type: Threshold (0x01), "Fan" (0x04)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 3, Sensor # 242 ("FT3 INIT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 243 ("FT2 INIT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 0, Sensor # 243 ("FAN4 RPM")
Type: Threshold (0x01), "Fan" (0x04)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 3, Sensor # 243 ("FT4 INIT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 244 ("FT1 WDT STAT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 3, Sensor # 244 ("FT3 WDT STAT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 245 ("FT2 WDT STAT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 3, Sensor # 245 ("FT4 WDT STAT")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 246 ("FT1 WDT RES")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 3, Sensor # 246 ("FT3 WDT RES")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 247 ("FT2 WDT RES")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 3, Sensor # 247 ("FT4 WDT RES")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 1, Sensor # 248 ("FT1 COMM LOST")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 3, Sensor # 248 ("FT3 COMM LOST")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 249 ("FT2 COMM LOST")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 3, Sensor # 249 ("FT4 COMM LOST")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]

20: LUN: 0, Sensor # 250 ("SDR Rev 07.G HPD")
Type: Discrete (0x6f), "OEM reserved" (0xd6)
Belongs to entity (0xf0, 1): [FRU # 0]

20: LUN: 1, Sensor # 252 ("FT1 PWM POL")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 96): [FRU # 3]

20: LUN: 3, Sensor # 252 ("FT3 PWM POL")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 98): [FRU # 5]

20: LUN: 1, Sensor # 253 ("FT2 PWM POL")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 97): [FRU # 4]

20: LUN: 3, Sensor # 253 ("FT4 PWM POL")
Type: Discrete (0x6f), "Entity Presence" (0x25)
Belongs to entity (0x1e, 99): [FRU # 6]
```

### Sample sections of SEL Output

The active shelf manager moving from M0 to M4 state (active and working):

0x0285: Event: at Jan 1 00:01:46 1970; from:(0x20,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M0->M1, Cause=0x0

0x0286: Event: at Jan 1 00:01:51 1970; from:(0x20,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M1->M2, Cause=0x2

0x0287: Event: at Jan 1 00:01:51 1970; from:(0x20,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M2->M3, Cause=0x1

0x0288: Event: at Jan 1 00:01:52 1970; from:(0x20,0,0); sensor:(0xf0,0); event:0x6f(asserted): HotSwap: FRU 0 M3->M4, Cause=0x0

Fan #2 in middle Fan Tray is spinning slower than required:

0x018D: Event: at Jan 1 00:02:15 1970; from:(0x10,0,0); sensor:(0x04,10); event:0x1(asserted): "Upper Critical", Threshold: 0xff, Reading: 0xff

A low voltage warning on the backup battery on shelf manager 1:

0x022C: Event: at Jan 1 23:09:06 2010; from:(0x10,0,0); sensor:(0x02,6); event:0x1(asserted): "Lower Critical", Threshold: 0xb3, Reading: 0x99

The board in ATCA slot 4 has exceeded the incoming air temperature limit:

0x0080: Event: at Jan 1 00:25:25 1970; from:(0x8e,0,0); sensor:(0x01,12); event:0x1(asserted): "Upper Critical", 0x09 0xFF 0xFF

The board in ATCA slot 4 has exceeded the CPU board temperature limit:

0x0081: Event: at Jan 1 00:30:40 1970; from:(0x8e,0,0); sensor:(0x01,13); event:0x1(asserted): "Upper Critical", 0x09 0xFF 0xFF

Previous Next © 2025 [Fortinet, Inc.](https://fortinet.com) [Privacy Policy](https://www.fortinet.com/corporate/about-us/privacy) [Legal](https://www.fortinet.com/corporate/about-us/legal)
