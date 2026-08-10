---
title: "System Message Guide for Access and Edge Routers, Cisco IOS XE Bengaluru 17.5.x - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-b-system-message-guide-routers-17-5-x-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-5-x/b-system-message-guide-routers-17-5-x.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - System Message Guide for Access and Edge Routers, Cisco IOS XE Bengaluru 17.5.x Available Languages Download Options - PDF (17.3 MB) View with Adobe Reader on a variety of devices Updated:July 14, 2021 Bias-Free Language The documentation set for this product strives to use"
---

# System Message Guide for Access and Edge Routers, Cisco IOS XE Bengaluru 17.5.x - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-5-x/b-system-message-guide-routers-17-5-x.html (capture: 2026-05-17, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-5-x/b-system-message-guide-routers-17-5-x.html (Cisco IOS / IOS XE configuration guides, fetched 2026-05-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# System Message Guide for Access and Edge Routers, Cisco IOS XE Bengaluru 17.5.x

### Available Languages

### Download Options

- PDF (17.3 MB)
View with Adobe Reader on a variety of devices

Updated:July 14, 2021

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

# System Message Guide for Access and Edge Routers, Cisco IOS XE Bengaluru 17.5.x

## Cisco System Messages Overview

This document describes system messages for Cisco software releases. During operation, the system software sends these messages to the console (and, optionally, to a logging server on another system) during operation. Not all system messages indicate problems with your system. Some are purely informational, and others may help diagnose problems with communications lines, internal hardware, or the system software.

## How To Read System Error Messages

System error messages begin with a percent sign (%) and are structured as follows:%FACILITY-SUBFACILITY-SEVERITY-MNEMONIC: Message-text

-

FACILITY is a code consisting of two or more uppercase letters that indicate the facility to which the message refers. A facility can be a hardware device, a protocol, or a module of the system software.

-

SEVERITY is a single-digit code from 0 to 7 that reflects the severity of the condition. The lower the number, the more serious the situation. Table 1 lists the severity levels.

-

MNEMONIC is a code that uniquely identifies the error message.

-

Message-text is a text string describing the condition. This portion of the message sometimes contains detailed information about the event, including terminal port numbers, network addresses, or addresses that correspond to locations in the system memory address space. Because the information in these variable fields changes from message to message, it is represented here by short strings enclosed in square brackets (`[ ]`). A decimal number, for example, is represented as `[dec]`. Table 2 lists the representations of variable fields and the type of information in them.

The following is a sample system error message:

%LINK-2-BADVCALL: Interface [chars], undefined entry point

Some error messages also indicate the card and slot reporting the error. These error messages begin with a percent sign (%) and are structured as follows:

%CARD-SEVERITY-MSG:SLOT %FACILITY-SEVERITY-MNEMONIC: Message-text

-

CARD is a code that describes the type of card reporting the error. VIP and FEIP are possible card types.

-

MSG is a mnemonic that indicates that this is a message. It is always shown as MSG.

-

SLOT indicates the slot number of the card reporting the error. It is shown as SLOT followed by a number (for example, SLOT5).

The prepended portion of the error message (%CARD-SEVERITY-MSG:SLOT) is not shown in the error message listings in this document.

### Error Message Severity Levels

Error message severity levels correspond to the keywords assigned by the logging global configuration commands that define where and at what level these messages appear. The default is to log messages to the console at the debugging level (7). For more information, see the system configuration chapter and descriptions of the logging command in the configuration guide and command reference.

|

Level

|

Description

|

0 - emergency

|

System unusable

|

1 - alert

|

Immediate action needed

|

2 - critical

|

Critical condition

|

3 - error

|

Error condition

|

4 - warning

|

Warning condition

|

5 - notification

|

Normal, but significant, condition

|

6 - informational

|

Informational message only

|

7 - debugging

|

Appears during debugging only

### **Representation of Variable Fields in Error Messages**

|

Representation

|

Type of Information

|

[atalk_address]

|

AppleTalk address

|

[atalk_net]

|

AppleTalk network, either 600 or 600-601

|

[char]

|

Single character

|

[chars]

|

Character string

|

[dec]

|

Decimal number

|

[enet]

|

Ethernet address (for example, 0000.FEED.00C0)

|

[hex]

|

Hexadecimal number

|

[inet]

|

Internet address (for example, 10.0.2.16)

|

[int]

|

Integer number

|

[node]

|

Address or node name

|

[sci_notation]

|

Scientific notation

|

[t-line]

|

Terminal line number in octal (or decimal if the decimal-TTY service is enabled)

|

[v-name]

|

VINES name; or number (hex or decimal)

## Error Message Traceback Reports

Some messages describe internal errors and contain traceback information. This information is very important and should be included when you report a problem to your technical support representative.

The following sample message includes traceback information:

-Process= "Exec", level= 0, pid= 17 -Traceback= 1A82 1AB4 6378 A072 1054 1860

## System Messages for Cisco IOS XE Bengaluru 17.5.x

|

Facility-Severity-Mnemonic

|

Severity-Meaning

|

Message

|

Message Explanation

|

Component

|

Recommended Action

|

PERF_MEASURE-2-CRIT_ERR

|

2-Critical

|

The Perf Measure protocol has encountered the critical error: [chars].

|

The protocol has run into a critical error. The reason should be given in the brackets.

|

perf-measure

|

LOG_STD_ACTION

|

PERF_MEASURE-4-ISSU_INCOMPATIBLE

|

4-Warning

|

\nperf-measure-issu-compat: returned FALSE

|

The compatibility checking has failed

|

perf-measure

|

LOG_STD_SH_TECH_ACTION

|

PERF_MEASURE-3-TRANSFORM_FAIL

|

3-Error

|

PERF MEASURE ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The PERF MEASURE ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the PERF MEASURE state between the active device and the standby device is not identical.

|

perf-measure

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

PERF_MEASURE-2-GET_BUFFER

|

2-Critical

|

PERF MEASURE ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The PERF MEASURE ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

perf-measure

|

"show logging and show checkpoint client"

|

PERF_MEASURE-3-SESSION_UNREGISTRY

|

3-Error

|

PERF MEASURE ISSU client failed to unregister session information. Error: [dec] [chars]

|

The PERF MEASURE ISSU client failed to unregister session information.

|

perf-measure

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

PERF_MEASURE-2-INIT

|

2-Critical

|

PERF MEASURE ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The PERF MEASURE ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

perf-measure

|

LOG_STD_ACTION

|

PERF_MEASURE-2-SEND_NEGO_FAILED

|

2-Critical

|

PERF MEASURE ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The PERF MEASURE ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

perf-measure

|

"show logging and show checkpoint client"

|

PERF_MEASURE-2-SESSION_REGISTRY

|

2-Critical

|

PERF MEASURE ISSU client failed to register session information. Error: [dec] [chars]

|

The PERF MEASURE ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

perf-measure

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

PERF_MEASURE-3-INVALID_SESSION

|

3-Error

|

PERF MEASURE ISSU client does not have a valid registered session.

|

The PERF MEASURE ISSU client does not have a valid registered session.

|

perf-measure

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

PERF_MEASURE-3-MSG_SIZE

|

3-Error

|

PERF MEASURE ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The PERF MEASURE ISSU client failed to calculate the MTU for the specified message. The PERF MEASURE ISSU client is not able to send the message to the standby device.

|

perf-measure

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

PERF_MEASURE-2-SESSION_NEGO

|

2-Critical

|

PERF MEASURE ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The PERF MEASURE ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

perf-measure

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

IPX-2-RADIXINIT

|

2-Critical

|

Error Initializing novell path structure

|

A programming error has occured

|

novell

|

"Please ensure that sufficient memory required to load this " "image is available in this device. If memory requirements " "are met then follow the succeeding procedure. " LOG_STD_SH_TECH_ACTION

|

IPX-3-BADPATHS

|

3-Error

|

Invalid number of paths [dec] for %q

|

An internal inconsistency was detected in the IPX routing table\n\ structure.

|

novell

|

-

|

IPX-3-BADRDBDATA

|

3-Error

|

Inconsistency in the [chars] LSP Linkage data structure detected.

|

An internal inconsistency was detected in the RDB or SRDB\n\ internal routing table structure. Specifically a data area used by\n\ NLSP to link LSPs.

|

novell

|

"Copy and save this message. If NLSP is not running this could mean\n\ there is a software or hardware problem which is corrupting memory.\n\ If the message recurs copy and save the messages and call your\n\ technical support representative for assistance."

|

IPX-3-BADIGRPSAP

|

3-Error

|

Cannot send incremental SAP update to peer on [chars].\n \tIncreasing output-sap-delay may help

|

An incremental SAP update could not be sent because this might cause\n\ the SAP tables between peers to become out of synch.

|

novell

|

"Increase the output SAP delay on the listed interface to reduce\n\ buffer usage. If after changing the delay the message remains\n\ copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

IPX-3-BADIGRPSAPTYPE

|

3-Error

|

Unsupported SAP type for EIGRP being [chars] - type [hec]

|

-

|

novell

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative. If possible also provide the output\n\ of the <bold>debug ipx sap activity<nobold> and <bold>debug ipx sap event<nobold> commands for the\n\ period during which this message appeared."

|

IPX-3-BADCOUNT

|

3-Error

|

Bad IPX server count. [chars] [dec] [chars] [dec]

|

The internal SAP service count does not match the number of services\n\currently present and displayed by the <bold>show ipx servers <nobold>command.

|

novell

|

"If this message recurs report the problem to your\n\technical support representative along with the output of the <bold>show\n\ipx servers<nobold> command taken before the message appeared and again after\n\ the message appeared."

|

IPX-6-NOVACCESSLOG

|

6-Information

|

[chars] [chars] [chars] [chars] [hec].[enet] [chars] [hec].[enet] [dec] pkt[chars]

|

If IPX access violation logging is enabled these messages are\n\ displayed when an access list logging event has occurred.

|

novell

|

"Verify that the host system is permitted or denied as defined in the\n\ access list."

|

IPX-3-TOOMANYNETS

|

3-Error

|

Too many networks. The number of directly connected IPX networks cannot exceed [dec]

|

The limit of connected IPX networks has been reached.\n\ Additional IPX interfaces cannot be configured.

|

novell

|

"Do not configure IPX on additional interfaces. \n\ Remove IPX configuration commands from inactive interfaces."

|

IPX-3-BADINSERT

|

3-Error

|

Duplicate SAP entry insert attempted. [chars][chars] [chars]0x[hec] [chars]0x[hec] [chars][dec] [chars]0x[hec] [chars]0x[hec] [chars]0x[hec]

|

An IPX SAP service entry which is being added currently already exists in\n\the current internal table.

|

novell

|

"Report the error messages and the tracebacks following them to your technical\n\support representative."

|

IPX-3-BADHASHTABLE

|

3-Error

|

Consistency check failed for SAP table [dec].

|

An internal SAP table consistency check failed.

|

novell

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

IPX-3-NOVNOSTART

|

3-Error

|

IPX Failed to Start due to insufficient memory

|

The Novell IPX routing subsystem failed to initialize properly\n\ due to memory allocation errors usually due to insufficient\n\ amount of available memory.

|

novell

|

"Free up memory look for a possible memory leak or upgrade the\n\ system to have more memory."

|

IPX-7-DEBUGMSG

|

7-Debug

|

[chars]: %08x %08x %08x %08x %08x

|

Internal use only

|

novell

|

"Should not be seen in the field"

|

ETHER_CFM-3-CROSS_CONNECTED_CSI

|

3-Error

|

Service ID of received CC [chars] does not match local Service ID [chars].

|

For a given service within a domain the Service ID in the CC message should match the locally configured Service ID.

|

ethernet-cfm

|

"Verify that the service ID's are configured correctly using 'show ethernet cfm " "domain. "

|

ETHER_CFM-3-RCV_LOCAL_MPID

|

3-Error

|

MPID of CC matches local MPID.

|

The remote MPID matches a MPID configured locally for the service.

|

ethernet-cfm

|

"Either the local MPID or remote MPID should be changed as the MPID " " should be unique for a given service in a network"

|

ETHER_CFM-3-MEP_NOT_CONFIGURED

|

3-Error

|

received CC from unconfigured remote MEP.

|

While performing cross check a CC message was received from a remote MEP which is not configured under the domain submode.

|

ethernet-cfm

|

"Verify if the remote MEP should be added to the remote MEP list under the domain" " using 'show ethernet cfm domain."

|

ETHER_CFM-3-LR_FROM_WRONG_FP

|

3-Error

|

received Loopback Reply with correct Transaction IDentifier but from a Maintenance Point different than Loopback Message's destination

|

An unknown destination sent a reply to a Loopback messages that was intended to another device.

|

ethernet-cfm

|

"Verify if the correct destination mac address was specified in the Command Line Interface" " while sending Loopback Message."

|

ETHER_CFM-3-TM_EGRESS_BOUNDRY

|

3-Error

|

egress path found for TM is at a higher level than the traceroute message.

|

Traceroute found a domain boundry on egress since the egress port level is higher than the Traceroute Message level.

|

ethernet-cfm

|

"Check if the MIP level on the egress port is at appropriate level."

|

ETHER_CFM-6-ENTER_LCK_INT

|

6-Information

|

Interface [chars] enters LCK defect condition for [chars] direction

|

Interface is put in OOS state through exec cli for input direction

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-EXIT_LCK_INT

|

6-Information

|

Interface [chars] exited LCK defect condition for [chars] direction

|

Interface has exited LCK defect condition.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-ENTER_LCK

|

6-Information

|

local mep with mpid [dec] level [dec] id [dec] dir [chars] Interface [chars] enters LCK defect condition

|

Ethernet cfm mep has entered LCK Maintenance condition. Id refers to local mep vlan id or bridge-domain id.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-EXIT_LCK

|

6-Information

|

local mep with mpid [dec] level [dec] id [dec] dir [chars] Interface [chars] exited LCK defect condition

|

Ethernet cfm mep has exited LCK Maintenance condition. Id refers to local mep vlan id or bridge-domain id.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-ENTER_AIS_INT

|

6-Information

|

Interface [chars] enters AIS defect condition for [chars] direction

|

Interface has entered AIS defect condition. This is due to traffic effecting indication from lower layer OAM like 802.3ah

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-EXIT_AIS_INT

|

6-Information

|

Interface [chars] exited AIS defect condition for [chars] direction

|

LOG_STD_NO_ACTION

|

ethernet-cfm

|

"Interface has existed AIS defect condition. This is due to " "clearing of traffic effecting condition and 802.3ah entering " "in send_any operational state"

|

ETHER_CFM-6-ENTER_AIS

|

6-Information

|

local mep with mpid [dec] level [dec] id [dec] dir [chars] Interface [chars] enters AIS defect condition

|

Ethernet cfm mep has entered AIS defect condition. This is due to receive of ETH-AIS or ETH-LCK frames or CCM errors causing signal fail condition. Id refers to local mep vlan id or bridge-domain id.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-EXIT_AIS

|

6-Information

|

local mep with mpid [dec] level [dec] id [dec] dir [chars] Interface [chars] exited AIS defect condition

|

Ethernet cfm mep has exited AIS defect condition. This is due to not receiving ETH-AIS or ETH-LCK frames for expiry threshold or mep up state if LOC error happened before. Id refers to local mep vlan id or bridge-domain id.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-5-IGNORED_VLAN

|

5-Notice

|

Ignored VLAN [dec] in '[chars]'

|

Invalid VLAN was ignored in the configuration.

|

ethernet-cfm

|

"LOG_STD_NO_ACTION"

|

ETHER_CFM-6-REMOTE_MEP_UP

|

6-Information

|

Continuity Check message is received from a remote MEP with mpid [dec] [chars] [chars] domain [chars] event code [chars].

|

A CC message is received from remote MEP which is up. Event code: New: A remote MEP first comes up that is when we receive a CC message from the remote MEP for the first time. Event code: Returning: The device receives a CC message from a MEP for which it has an expired CCDB entry. Event code: PortState: The device receives a CC message from a remote MEP for which it has a valid CCDB entry and the message indicates a port status change This message may be for a particular vlan or evc with the corresponding MAID or CSIID

|

ethernet-cfm

|

"Information message only."

|

ETHER_CFM-3-REMOTE_MEP_DOWN

|

3-Error

|

Remote MEP mpid [dec] [chars] [chars] in domain [chars] changed state to down with event code [chars].

|

The entry in CCDB corresponding to this MEP times out or the device receives a CC message with zero hold-time Event code: LastGasp: A valid Continuity Check message with a zero hold-time is received from a remote MEP and the device either has a valid non-expired CCDB

|

ethernet-cfm

|

"Check the remote CFM configurations using CFM " " utilities like traceroute and ping."

|

ETHER_CFM-3-CROSS_CONNECTED_SERVICE

|

3-Error

|

Continuity Check message with unmatched [chars] is received from a remote MEP with mpid [dec] [chars] level [dec] domain [chars] MAC: [enet].

|

The Continuity Check message whose CSIID or MAID is different from what is locally configured on the device for the given EVC or VLAN thereby indicating that there is a potential for having a cross-connected service in the network.

|

ethernet-cfm

|

"Configure the CFM CSI ID properly across the " "network."

|

ETHER_CFM-3-FORWARDING_LOOP

|

3-Error

|

Continuity Check message is received with same source MAC [enet] and mpid [dec] [chars] of its own in the [chars].

|

The device is receiving its own CC messages for a particular vlan or evc within the same CSI or MA.

|

ethernet-cfm

|

"Configure the CFM maintenance points properly " "to avoid the forwarding loop."

|

ETHER_CFM-3-CONFIG_ERROR

|

3-Error

|

CFM miss-configuration in the network. Same mpid [dec] configured within the same maintenance name [chars] having [chars] for [chars].

|

The same MPID as a locally configured MEP but different source MAC Address than its own. The maintenance name can be either maintenance domain or maintenance association. This message may be for a particular vlan or evc with the corresponding MAID or CSIID.

|

ethernet-cfm

|

"Configure the CFM maintenance end points properly " "by giving unique mpid in a particular maintenance " "domain or association."

|

ETHER_CFM-3-CROSSCHECK_MEP_MISSING

|

3-Error

|

The device does not receive any CC messages from a remote MEP with mpid [dec] [chars] that it was expecting to be part of the [chars] in the domain [chars] from MAC: [enet].

|

The configured remote MEP does not come up during the cross-check start timeout interval. This message may be for a particular vlan or evc with the corresponding MAID or CSIID.

|

ethernet-cfm

|

"There could be a possible fault in the network. " "Check the CFM cross check configurations are " "proper. "

|

ETHER_CFM-3-CROSSCHECK_MEP_UNKNOWN

|

3-Error

|

The device received a CC message from a remote MEP having mpid [dec] [chars] with MAC: [enet] that it was not expecting to be part of the [chars] in the domain: [chars].

|

The received remote MEP is not there in the static list configured. This message may be for a particular vlan or evc with the corresponding MAID or CSIID.

|

ethernet-cfm

|

"Check whether the CFM crosscheck configurations " "are proper."

|

ETHER_CFM-6-CROSSCHECK_SERVICE_UP

|

6-Information

|

The device received CC messages from all remote MEPs within a given [chars] in the maintenance domain [chars].

|

The service configured either CSI or MA is up as it receives CC messages from all remote statically configured MEPs.

|

ethernet-cfm

|

"Information message only."

|

ETHER_CFM-3-FAULT_ALARM

|

3-Error

|

A fault has occurred in the network for the local MEP having mpid [dec] vlan [dec] [chars] indicating a fault with the event code [chars].

|

This indicates a fault in the network. Event code: RDICCM: Remote MEP has reported RDI in CCM Event code: MACstatus: The last CCM received by this MEP from some remote MEP indicated that the transmitting MEPP's associated MAC is reporting an error status via the Port Status TLV or Interface Status TLV. Event code: RemoteCCM: This MEP is not receiving CCMs from some other MEP in its configured list. Event code: ErrorCCM: This MEP is receiving invalid CCMs. Event code: XconCCM: This MEP is receiving CCMs that could be from some other CSI or MA.

|

ethernet-cfm

|

"There could be a possible fault in the network. " "Check whether the cfm configurations are proper."

|

ETHER_CFM_HA-2-INIT

|

2-Critical

|

Ether CFM ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The Ether CFM ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

ethernet-cfm

|

LOG_STD_ACTION

|

ETHER_CFM_HA-3-TRANSFORM

|

3-Error

|

Ether CFM ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The Ether CFM ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the Ether CFM state between the active device and the standby device is not identical.

|

ethernet-cfm

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ETHER_CFM_HA-3-MSG_NOT_OK

|

3-Error

|

Ether CFM ISSU client 'Message Type [dec]' is not compatible

|

The Ether CFM ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

ethernet-cfm

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ETHER_CFM_HA-3-MSG_SIZE

|

3-Error

|

Ether CFM ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The Ether CFM ISSU client failed to calculate the MTU for the specified message. The Ether CFM ISSU client will not able to send the message to the standby device.

|

ethernet-cfm

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ETHER_CFM_HA-3-INVALID_SESSION

|

3-Error

|

Ether CFM ISSU client does not have a valid registered session.

|

The Ether CFM ISSU client does not have a valid registered session.

|

ethernet-cfm

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ETHER_CFM_HA-2-SESSION_REGISTRY

|

2-Critical

|

Ether CFM ISSU client failed to register session information. Error: [dec] [chars]

|

The Ether CFM ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

ethernet-cfm

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ETHER_CFM_HA-3-SESSION_UNREGISTRY

|

3-Error

|

Ether CFM ISSU client failed to unregister session information. Error: [dec] [chars]

|

The Ether CFM ISSU client failed to unregister session information.

|

ethernet-cfm

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ETHER_CFM_HA-2-SESSION_NEGO

|

2-Critical

|

Ether CFM ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The Ether CFM ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

ethernet-cfm

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ETHER_CFM_HA-2-SEND_NEGO_FAILED

|

2-Critical

|

Ether CFM ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The Ether CFM ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

ethernet-cfm

|

"show logging and show checkpoint client"

|

ETHER_CFM_HA-2-GET_BUFFER

|

2-Critical

|

Ether CFM ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The Ether CFM HA client failed to get buffer space for building chkpt message. Message cannot be sent to standby device. If a problem occurs the standby device cannot be brought up properly.

|

ethernet-cfm

|

"show logging and show checkpoint client"

|

SCVIF-2-DB_ENTRY_ALLOC_FAIL

|

2-Critical

|

SCVIF pair db entry allocation for interface [chars] failed

|

SCVIF pair database error. Memory chunk allocation for SCVIF pair database entry has failed.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks and " "look for memory corruption causes. " "Execute 'show proc memory' command."

|

SCVIF-2-DB_INSERT_FAIL

|

2-Critical

|

SCVIF pair db entry add for interface [chars] failed

|

SCVIF pair database error. Insertion of a new entry into SCVIF pair database has failed.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks " "look for memory corruption causes " "verify correct database management. " "Execute 'show proc memory' command."

|

SCVIF-2-DB_DELETE_FAIL

|

2-Critical

|

SCVIF pair db entry delete for interface [chars] failed

|

SCVIF pair database error. Removal of entry from SCVIF database has failed.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks " "look for mamory corruption causes and " "check for correct database management. " "Execute 'show proc memory' command. "

|

SCVIF-2-DB_ENTRY_FREE_FAIL

|

2-Critical

|

SCVIF pair entry free failed

|

SCVIF pair database error. Memory chunk free of SCVIF pair database entry has failed.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks " "and look for memory corruption causes. " "Execute 'show proc memory' command."

|

SCVIF-2-DB_ALLOC_FAIL

|

2-Critical

|

SCVIF pair db allocation failed

|

SCVIF pair database error. Memory chunk creation for SCVIF pair database has failed.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks " "and look for memory corruption causes. " "Execute 'show proc memory' command."

|

SCVIF-2-DB_DESTROY_FAIL

|

2-Critical

|

SCVIF pair database destroy failed

|

SCVIF pair database error. Memory chunk destroy has failed for SCVIF pair database.

|

service-controller

|

"Check for accurate memory management. " "Perform memory leak checks " "and look for memory corruption causes. " "Execute show proc memory command."

|

APPNAV_CONTROLLER-2-SC_SN_UNREACHABLE

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #29007 Severity: Major. SN: [chars] is unreachable

|

Service context has entered Operational state and there is at least one configured node that is not part of the SN view.

|

service-controller

|

"Check status of configured SNs."

|

APPNAV_CONTROLLER-4-SC_SN_REACHABLE

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #29007 cleared. SN: [chars] is reachable

|

Service Node is available

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-5-SC_MIXED_FARM

|

5-Notice

|

APPNAV-CONTROLLER: Alarm #29003 Severity: Minor

|

When an appnav controller detects upon that there are other appnav-controllers/SNs in the cluster with different ICIMP/DMP minor version number.

|

service-controller

|

"Check versions of SNs in network."

|

APPNAV_CONTROLLER-5-SC_MIXED_FARM_CLEAR

|

5-Notice

|

APPNAV-CONTROLLER: Alarm #29003 cleared

|

There are no appnav-controllers/SNs with different ICIMP/DMP minor version number

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SNG_UNAVAILABLE

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #30001 Severity: Major. SNG: [chars] unavailable

|

No SN in appnav node group is available for optimization.

|

service-controller

|

"Check status of configured nodes."

|

APPNAV_CONTROLLER-4-SNG_AVAILABLE

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #30001 Cleared SNG: [chars] available

|

SN's in appnav node group is available for optimization.

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SNG_AO_UNAVAILABLE

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #30000Severity: Major. In SNG: [chars] AO: [dec] is unavailable

|

No node in service node group is available for optimization and traffic is getting optimized by a secondary SNG.

|

service-controller

|

"Check status of configured SNs."

|

APPNAV_CONTROLLER-4-SNG_AO_AVAILABLE

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #30000 cleared. In SNG: [chars] AO: [dec] is available

|

Service node group is available for optimization

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SC_CONVERGENCE_FAILED

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #29001 Severity: Major

|

CMM is not coming out of convergence state

|

service-controller

|

"Check connectivity between SN's and AC's"

|

APPNAV_CONTROLLER-4-SC_CONVERGENCE_SUCCESS

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #29001 cleared

|

CMM convergence completed

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SC_DEGRADED_CLUSTER

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #29002 Severity: Critical. AC: [chars] is Degraded

|

Mismatch of stable AC views between AC's

|

service-controller

|

"Check connectivity between AC's"

|

APPNAV_CONTROLLER-4-SC_CLUSTER_STABLE

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #29002 cleared. AC: [chars] is Stable

|

Mismatch of stable AC views between AC's

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SC_SC_UNREACHABLE

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #29006 Severity: Major. AC: [chars] unreachable

|

Connectivity with AC's under ACG is lost

|

service-controller

|

"Make sure AC's configured under ACG are up" " and reachable"

|

APPNAV_CONTROLLER-4-SC_SC_REACHABLE

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #29006 cleared. AC: [chars] reachable

|

Connectivity with AC's under ACG is regained

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-SC_SN_EXCLUDED

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #29008 Severity: Major. SN: [chars] excluded

|

Stable SN views across AC's are different. Those SN's that are not reachable by other AC's are exlcuded

|

service-controller

|

"Make sure excluded SN's are reachable from " "all AC's"

|

APPNAV_CONTROLLER-4-SC_SN_INCLUDED

|

4-Warning

|

APPNAV-CONTROLLER: Alarm #29008 cleared. SN: [chars] included

|

SN is reachable again

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-2-ACG_IP_CHANGED

|

2-Critical

|

APPNAV-CONTROLLER: Alarm #10000 Severity: Major \nAppnav controller group IP address changed! All relevant service contexts will be disabled

|

Appnav controller group IP address changed! All relevant service contexts will be disabled

|

service-controller

|

"Change AppNav Controller's IP "

|

APPNAV_CONTROLLER-6-CM_REGISTER_SUCCESS

|

6-Information

|

AppNav registered with Central Manager successfully

|

Received a registration success message from the Central Manager

|

service-controller

|

"None. All is well"

|

APPNAV_CONTROLLER-3-CM_REGISTER_FAILED

|

3-Error

|

AppNav registration with Central Manager failed for the following reason: [chars]

|

Received a registration failure message from the AppNav Central Manager. AppNav has not registered with the Central Manager

|

service-controller

|

"Issue the " "<CmdBold>debug waas management errors<NoCmdBold> " "command and the " "<CmdBold>debug waas management events<NoCmdBold> " "Contact your Cisco technical support representative" " and provide the representative with the gathered information."

|

APPNAV_CONTROLLER-4-SERVICE_CTX_DISABLE

|

4-Warning

|

SERVICE-CONTROLLER: Alarm 10001 Severity: Major \n Disabling service context [chars]

|

Disabling service context

|

-

|

-

|

MDR_SM_LC-3-INIT_FAIL

|

3-Error

|

Initialisation error '[chars]'

|

During MDR SM initialisation an error has occurred that has rendered the MDR SM inoperable. an MDR operation will likely result in the resetting of this line card

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-NOTIFY_TIMEOUT

|

3-Error

|

Notification timeout for client [chars][dec] in state [chars]

|

During MDR SM state transition the notification timer expired for the client. Any MDR operation will likely result in the resetting of this line card

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-ABORT

|

3-Error

|

MDR state machine is aborted due to '[chars]'

|

MDR state machine is aborted due to an unrecoverable error. Any MDR operation will likely result in the resetting of this line card

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-SEMWAIT

|

3-Error

|

MDR state machine waiting for semaphore[chars] acquired by pid[dec]

|

SEMWAIT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-INVALID_EVENT

|

3-Error

|

MDR SM LC received an unexpected event [chars] in state [chars]

|

INVALID_EVENT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-ID_MISMATCH

|

3-Error

|

Client ID mismatch during progression on client: [dec] expecting [dec]

|

ID_MISMATCH_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-STATUS_INVALID

|

3-Error

|

Client [chars] [dec] returned an unexpected status code [dec]

|

STATUS_INVALID_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-3-NO_FREE_EVENT_IN_QUEUE

|

3-Error

|

The event queue is full for MDR SM MDR SM will abort

|

NO_FREE_EVENT_IN_QUEUE_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_LC-4-CALLBACK_TOO_MUCH_TIME

|

4-Warning

|

MDR SM LC client [chars] [dec] spent too much time [dec] msecs in \

|

CALLBACK_TOO_MUCH_TIME_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_PROXY-3-NOTIFY_TIMEOUT

|

3-Error

|

Notification timeout on MDR [chars] state machine for the remote client '[chars]'

|

MDR SM Proxy master is unable to communicate with its slave. It did not get any answer to the notification on the slave. An error has occurred that has rendered the MDR SM inoperable. An MDR operation will likely result in the resetting of all Line Cards.

|

mdr-sm

|

LOG_STD_ACTION

|

MDR_SM_PROXY-4-SYS_CALLBACK_TOO_MUCH_TIME

|

4-Warning

|

MDR SM SYS client [dec] spent too much time [dec] msecs in \

|

CALLBACK_TOO_MUCH_TIME_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM_PROXY-4-SLOT_CALLBACK_TOO_MUCH_TIME

|

4-Warning

|

MDR SM Slot [dec] client [dec] spent too much time [dec] msecs in \

|

CALLBACK_TOO_MUCH_TIME_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-INIT_FAIL

|

3-Error

|

Initialisation error '[chars]'

|

During MDR SM initialisation an error has occurred that has rendered the MDR SM inoperable. an MDR operation will likely result in the resetting of all Line Cards.

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-4-QUIESCE_FAIL

|

4-Warning

|

Quiesce watchdog timer expired continuing with MDR

|

At switchover on the old Active RP the MDR SM enters the Quiesce state. While this is occuring the reload of the old Active is blocked which in effect blocks the switchover from taking place. Therefore to prevent a loss of service due to a bug in the MDR SM or one of its clients a watchdog timer ensures that we won't stay in this state for too long.

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-4-UNBLOCK_RF

|

4-Warning

|

MDR SM aborted continuing RF Progression [dec]

|

The MDR State Machine aborts due to a bug in the MDR State Machine or one of its clients. The RF progression was blocked it will be unblocked to allow the standby to boot

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_NO_FREE_EVENT_IN_QUEUE

|

3-Error

|

The event queue is full for MDR System SM MDR SM will abort

|

NO_FREE_EVENT_IN_QUEUE_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_NO_FREE_EVENT_IN_QUEUE

|

3-Error

|

The event queue is full for MDR Slot SM [dec] MDR Slot SM [dec] will abort

|

NO_FREE_EVENT_IN_QUEUE_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_NOTIFY_TIMEOUT

|

3-Error

|

Notification timeout on MDR system state machine for the local client [chars] [dec] in state [chars]

|

NOTIFY_TIMEOUT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_NOTIFY_TIMEOUT

|

3-Error

|

Notification timeout on MDR slot state machine [dec] for the local client [chars] [dec] in state [chars]

|

NOTIFY_TIMEOUT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_EVENT_TIMEOUT

|

3-Error

|

MDR slot state machine [dec] did not receive the SLOT_UP event from the linecard

|

Slot MDR SM did not get an expected event form the linecard. This error has rendered this slot MDR SM inoperable

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_CLIENT_ID_ERROR

|

3-Error

|

Can not find the data associated to client ID [dec]

|

CLIENT_ID_ERROR_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_CLIENT_ID_ERROR

|

3-Error

|

Can not find the data associated to client ID [dec] for slot [dec]

|

CLIENT_ID_ERROR_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_STATUS_INVALID

|

3-Error

|

Client [chars] [dec] returned an unexpected status code [dec]

|

STATUS_INVALID_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_STATUS_INVALID

|

3-Error

|

Client [chars] [dec] on slot [dec] returned an unexpected status code [dec]

|

STATUS_INVALID_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_CONTINUE_INVALID

|

3-Error

|

Client [dec] returned an invalid status code

|

CONTINUE_INVALID_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_CONTINUE_INVALID

|

3-Error

|

Client [dec] returned an invalid status code on slot [dec]

|

CONTINUE_INVALID_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_ID_MISMATCH

|

3-Error

|

Client ID mismatch during progression [chars] on client: [dec] expecting [dec]

|

ID_MISMATCH_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_ID_MISMATCH

|

3-Error

|

Client ID mismatch for slot [dec] during progression [chars] on client: [dec] expecting [dec]

|

ID_MISMATCH_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_NOTIFY_STANDBY_FAILED

|

3-Error

|

Failed to notify Standby for MDR system state machine Client [chars] [dec] in state [chars]

|

NOTIFY_STANDBY_FAILED_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_NOTIFY_STANDBY_FAILED

|

3-Error

|

Failed to notify Standby for MDR slot state machine [dec]

|

NOTIFY_STANDBY_FAILED_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SYS_INVALID_EVENT

|

3-Error

|

Received an unexpected event [chars] in state [chars]

|

INVALID_EVENT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_INVALID_EVENT

|

3-Error

|

Slot [dec] received an unexpected event [chars] in state [chars]

|

INVALID_EVENT_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-3-SLOT_INVALID_ARG

|

3-Error

|

Process is unable to get his slot number

|

MDR State Machine creates one process per slot \ supporting MDR. In that case the process is \ unable to get his slot.

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-4-SYS_CALLBACK_TOO_MUCH_TIME

|

4-Warning

|

MDR SM SYS client [chars] [dec] spent too much time [dec] msecs in \

|

CALLBACK_TOO_MUCH_TIME_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDR_SM-4-SLOT_CALLBACK_TOO_MUCH_TIME

|

4-Warning

|

MDR SM Slot [dec] client [chars] [dec] spent too much time [dec] msecs in \

|

CALLBACK_TOO_MUCH_TIME_EXPLANATION

|

mdr-sm

|

MDR_SM_LOG_STD_ACTION

|

MDNSPROXY-3-INIT_MDNS_FAIL

|

3-Error

|

[chars] Initialisation failure.

|

An internal error occurred during mDNS initialisation.

|

mDNS

|

LOG_STD_ACTION

|

MDNSPROXY-3-PORT_RESERVED_MDNS

|

3-Error

|

[chars] Initialisation failure.

|

UDP Port 5353 Already reserved. Please disable the feature which uses 5353 and And Try Again.

|

mDNS

|

LOG_STD_ACTION

|

MDNSPROXY-3-CHUNK_MEMORY_FAIL

|

3-Error

|

Chunk memory allocation failed

|

Chunk memory allocation failed for Cache element

|

mDNS

|

LOG_STD_ACTION

|

MDNSPROXY-3-API_FAIL_MDNS

|

3-Error

|

[chars] API failed

|

An error occurred while calling the APIs.

|

mDNS

|

LOG_STD_ACTION

|

MDNSPROXY-3-NULL_CONTEXT_ID_MDNS

|

3-Error

|

Encountered a NULL context for the ID [dec]

|

NULL context for the ID passed in id_to_ptr.

|

mDNS

|

LOG_STD_ACTION

|

MDNSPROXY-3-OS_API_FAIL_MDNS

|

3-Error

|

IOS API [chars] failed

|

Whitelist pattern length cannot exceed 100 for DSA snooping.

|

ios-scansafe

|

"This message is for informational purposed only"

|

CGC-0-CGC_EMERG

|

0-Emergency

|

[chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-1-CGC_ALERT

|

1-Alert

|

[chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-2-CGC_CRIT

|

2-Critical

|

[chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-3-CGC_ERR

|

3-Error

|

[chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-4-CGC_WARNING

|

4-Warning

|

[chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-5-CGC_NOTICE

|

5-Notice

|

[chars]

|

Normal but significant conditions

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

CGC-6-CGC_INFO

|

6-Information

|

[chars]

|

Informational messages

|

CGC_DDTS_COMPONENT

|

LOG_STD_NO_ACTION

|

CGC-7-CGC_ASSERT

|

7-Debug

|

Assertion Failure [chars] @[chars]:[dec] : [chars]

|

CGC_INTERNAL_ERROR

|

CGC_DDTS_COMPONENT

|

LOG_STD_ACTION

|

TRANSCEIVER-6-REMOVED

|

6-Information

|

Transceiver module removed from [chars]

|

The online insertion and removal OIR facility detected the

|

spa-infra

|

LOG_STD_NO_ACTION

|

TRANSCEIVER-6-INSERTED

|

6-Information

|

transceiver module inserted in [chars]

|

The online insertion and removal OIR facility detected a

|

spa-infra

|

LOG_STD_NO_ACTION

|

TRANSCEIVER-3-CHECKSUM_ERROR

|

3-Error

|

Detected in the transceiver module in [chars] module disabled

|

A checksum error was detected when reading the ID PROM of a transceiver module for the interface specified in the error message. As a result of the error the module is disabled.

|

spa-infra

|

"Try reseating the module. If the problem persists LOG_STD_ACTION."

|

TRANSCEIVER-3-IMPROPER_INSERTION

|

3-Error

|

Transceiver module in [chars] not fully inserted remove the transceiver and re-insert with proper seating lock.

|

An initialization failure occurred for the transceiver module for the interface specified in the error message. This condition is caused by improper insertion of transceiver As a result of the error the module is disabled.

|

spa-infra

|

"Try OIR'ing the module and reseat properly. "

|

TRANSCEIVER-3-INIT_FAILURE

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

An initialization failure occurred for the transceiver module for the interface specified in the error message. This condition could be caused by software firmware or hardware problem. As a result of the error the module is disabled.

|

spa-infra

|

"Try reseating the module. " "Hardware replacement should not occur first occurrence. " "Before requesting hardware replacement review troubleshooting logs " "with a Cisco technical support representative. "

|

TRANSCEIVER-3-NOT_COMPATIBLE

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

The transceiver module for the interface specified in the error message is not compatible with the interface. As a result of the error the module is disabled.

|

spa-infra

|

"Replace the module with a compatible transceiver. If the problem " "persists LOG_STD_ACTION."

|

TRANSCEIVER-3-NOT_IDENTIFIED

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

The transceiver module for the interface specified in the error message could not be identified and may not be compatible with the interface. As a result of the error the module is disabled.

|

spa-infra

|

"Replace the module with a compatible transceiver. If the problem " "persists LOG_STD_ACTION."

|

TRANSCEIVER-3-NOT_SUPPORTED

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

The transceiver module for the interface specified in the error message is not a cisco supported module. As a result of the error the module is disabled.

|

spa-infra

|

"Replace the module with a cisco supported transceiver. If the problem " "persists LOG_STD_ACTION."

|

TRANSCEIVER-3-ATTACH_FAILURE

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

A software device driver attach failed. This condition could be caused by software firmware or hardware problem but a software or firmware problem is more likely. As a result of the error the module is disabled.

|

spa-infra

|

"Try reseating the module. " "Hardware replacement should not occur first occurrence. " "Before requesting hardware replacement review troubleshooting logs " "with a Cisco technical support representative. "

|

TRANSCEIVER-3-SM_CREATION_FAILURE

|

3-Error

|

Transceiver OIR State Machine creation failed for [chars] module disabled.

|

A state machine could not be created for the transceiver OIR operation. If a %SYS-2-MALLOCFAIL message was also received with this message this condition indicates insufficient system memory. Other possible causes include invalid subblock pointer.

|

spa-infra

|

"If it is insufficient system memory " LOG_STD_REDUCE_ACTION "If this message recurs " LOG_STD_ACTION

|

TRANSCEIVER-3-OPER_ENABLE_FAILURE

|

3-Error

|

Detected for transceiver module in [chars] module disabled

|

Failed to enable the transceiver module for the interface specified in the error message. This condition could be caused by software firmware or hardware problem. As a result of the error the module is disabled.

|

spa-infra

|

"Try reseating the module. " "Hardware replacement should not occur first occurrence. " "Before requesting hardware replacement review troubleshooting logs " "with a Cisco technical support representative. "

|

TRANSCEIVER-3-RPC_PROCESSING_ERROR

|

3-Error

|

Transceiver RPC error: [chars]

|

Non Fatal error occured in processing an RPC messsage.

|

spa-infra

|

show version

|

TRANSCEIVER-3-RPC_INIT_FAIL

|

3-Error

|

Transceiver RPC init failure

|

The system failed to create the resources required to process user\n\ interface commands for transceivers. The error is not fatal but some \n\ \show\ commands could fail.

|

spa-infra

|

show version

|

TRANSCEIVER-3-RPC_FAILED

|

3-Error

|

Application error rc = [dec] in port [chars]

|

The system failed to retrieve the information required to execute\n\ the comand

|

spa-infra

|

show version

|

TRANSCEIVER-3-DEV_PLUGGABLE_OPTICS

|

3-Error

|

Transceiver [chars] table internally inconsistent @ 0x[hec]

|

One of the transceiver attribute table is not properly updated.

|

spa-infra

|

"This is a debug message."

|

LIC_AGENT-3-MEMORY

|

3-Error

|

[chars]

|

License Agent subsystem has experienced a problem gettting the required \ memory to complete this operation.

|

lic_agent

|

"Check system memory for other memory allocation errors and contact \ Technical support for problem resolution. In the absence of IOS errors \ upgrading the memory in the network device may be required."

|

LIC_AGENT-3-UNKNOWN_EVENT

|

3-Error

|

event [dec] [chars]

|

License Agent tried to execute an unknown event.

|

lic_agent

|

"Contact technical support for problem resolution."

|

PCE-5-PCE_STATE

|

5-Notice

|

Connection to PCE server:[chars] [chars]

|

The connection to PCE server changed state.

|

-

|

"If the state change was unexpected check connectivity and state of the PCE server"

|

PCE-5-PCE_ERR_RX

|

5-Notice

|

PCEP peer [chars] sent PCError message - type: [dec] value: [dec]

|

PCErr message was received from peer

|

-

|

"Verify PCEP protocol operation"

|

SPA_PLUGIN-3-FIRMWARE_BADPATH

|

3-Error

|

[chars]: Invalid firmware file path [chars].

|

Specified fireware file path is invalid. This is a software error.

|

spa-ser-infra

|

LOG_STD_ACTION

|

SPA_PLUGIN-3-FIRMWARE_NOMEMORY

|

3-Error

|

[chars]: Insufficient memory for firmware file [chars] size [dec].

|

Can not allocate memory for firmware image for downloading to SPA.

|

spa-ser-infra

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-3-FIRMWARE_BADIMAGE

|

3-Error

|

[chars]: Firmware file [chars] read failed.

|

Firmware image pointed by the path is not valid.

|

spa-ser-infra

|

LOG_STD_ACTION

|

SPA_PLUGIN-3-FIRMWARE_DOWNLOAD

|

3-Error

|

[chars]: Firmware download failed.

|

Failed to download firmware image to SPA. It is caused by either lack of memory on SPA IPC failures improperly seated SPA or other download errors.

|

spa-ser-infra

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-6-FIRMWARE_DOWNLOADING

|

6-Information

|

[chars]: Downloading SPA firmware [chars]...

|

Downloading SPA firmware.

|

-

|

"None. Information only."

|

SPA_PLUGIN-3-FIRMWARE_STARTUP

|

3-Error

|

[chars]: Firmware startup failed. SPA status0x%08x host status0x%08x

|

Can not start Firmware image downloaded to SPA. Possible causes are either bad image on SIP flash disk hardware failures or outdated FPGA and/or ROMMON image.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-FIRMWARE_APPS_DOWNLOAD

|

3-Error

|

[chars]: Firmware application download failed.

|

Failed to download application image to SPA. It may be caused by either lack of memory on SPA IPC failures improperly seated SPA or other download errors.

|

spa-ser-infra

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-6-FIRMWARE_APPS_DOWNLOADING

|

6-Information

|

[chars]: Downloading SPA firmware application [chars]...

|

Downloading SPA firmware application .

|

-

|

"None. Information only."

|

SPA_PLUGIN-3-FIRMWARE_APPS_STARTUP

|

3-Error

|

[chars]: Firmware application startup failed. SPA status0x%08x host status0x%08x

|

Can not start application image downloaded to SPA. Possible causes might be either bad image on SIP flash disk hardware failure or outdated FPGA and/or ROMMON image.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-FILE_ERROR

|

3-Error

|

[chars]: Error accessing file [chars].

|

Specified file is not found lack of permission out of space or other file system/device errors.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-FILE_TRANSFER

|

3-Error

|

[chars]: Failed to transfer file to or from SPA.

|

Failed to transfer a file to or from SPA. It might be caused by lack of memory on SPA or jacket card IPC failures improperly seated SPA or other errors.

|

spa-ser-infra

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-3-PLIM_CREATE

|

3-Error

|

[chars]: PLIM subblock creation failed.

|

Can not allocate memory for PLIM structure.

|

spa-ser-infra

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-3-NOPLIM

|

3-Error

|

[chars]: No PLIM subblock.

|

Invalid pointer was passed in. Can not dereference PLIM subblock pointer. Internal error.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-RETRY_EXHAUSTED

|

3-Error

|

[chars]: plugin initialization failedretries exhausted.

|

One or more critical conditions happened that prevented plugin initialization from moving forward after designated number of retries. Preceeding messages may indicated failure cause.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-FAILED

|

3-Error

|

[chars]: Plugin initialization failed.

|

Plugin initialization can fail for many reasons. Preceding messages may state the cause.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-NULL_SPA_PTR

|

3-Error

|

-

|

Pointer to a SPA object is NULL.

|

spa-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-SPI4_CREATE

|

3-Error

|

[chars]: Device SPI4 creation failed.

|

Can not allocate memory for SPI4 structure.

|

spa-ser-infra

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-3-UART_CREATE

|

3-Error

|

[chars]: Device UART creation failed.

|

Can not allocate memory for UART structure.

|

spa-ser-infra

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-3-SPI4_SETCB

|

3-Error

|

[chars]: IPC SPI4 set callback failedstatus [dec].

|

Can not setup a callback function for SPI4 bus. It might be caused by improperly seated SPA outdated or a hardware failure.

|

spa-ser-infra

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-3-SPI4_SETCB_PORT

|

3-Error

|

[chars]: IPC SPI4 set callback failederror: [dec] for port [dec].

|

Can not setup a callback function for SPI4 bus for the specified interface port. It might be caused by improperly seated SPA outdated ROMMON/FPGA or a hardware failure.

|

spa-ser-infra

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-3-SPI4_CONFIG

|

3-Error

|

[chars]: Can not configure host side SPI4 profile.

|

SPI4 configuration from modular services card failed. It indicates either lack of system memory a hardware failure or an outdated ROMMON/FPGA image.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-SPI4_NOTSYNC

|

3-Error

|

[chars]: Can not synchronize SPI4 bus.

|

SPI4 bus between modular services card and SPA is not synchronized. It indicates either a not properly seated SPA a hardware failure or an outdated ROMMON/FPGA image.

|

-

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-6-SPI4_SYNC

|

6-Information

|

[chars]: SPI4 bus synchronization achieved.

|

SPI4 bus between modular services card and SPA is synchronized.

|

-

|

"None. Information only."

|

SPA_PLUGIN-3-SPI4_INIT

|

3-Error

|

[chars]: SPI4 initializaion failed.

|

-

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-ENV_INIT

|

3-Error

|

[chars]: Environment monitoring initialization failed.

|

-

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-EFC_NOTSYNC

|

3-Error

|

[chars]: Can not synchronize EFC bus.

|

Extended flow control between modular services card and SPA is not synchronized. SPA is shut down. It indicates either a not properly seated SPA a hardware failure or an outdated ROMMON/FPGA image.

|

-

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-6-EFC_SYNC

|

6-Information

|

[chars]: EFC bus synchronization achieved.

|

Extended flow contorl between modular services card and SPA is synchronized.

|

-

|

"None. Information only."

|

SPA_PLUGIN-3-EXCEPTION

|

3-Error

|

[chars]: Exception with cause [dec].

|

One of SPA software components crashes.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-AUXC2W_CREATE

|

3-Error

|

[chars]: Device auxiliary C2W creation failed.

|

Can not allocate memory for auxiliary C2W structure.

|

-

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-4-LED_CREATE

|

4-Warning

|

[chars]: LED driver initialization failed.

|

Can not allocate memory for LED structure.

|

-

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-4-LED_READ

|

4-Warning

|

[chars]: LED read failed for port [dec] status [dec].

|

Can not read LED register values. It indicates either a not properly seated SPA or a hardware failure

|

-

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-4-LED_WRITE

|

4-Warning

|

[chars]: LED write failed for port [dec] status [dec].

|

Can not write to LED register. It indicates either a not properly seated SPA or a hardware failure

|

-

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-3-EEPROM_READ

|

3-Error

|

[chars]: Error reading EEPROM.

|

Can not read EEPROM content. It indicates either a not properly seated SPA or a hardware failure

|

-

|

SPA_STD_RESEAT_ACTION

|

SPA_PLUGIN-3-IOFPGA_CREATE

|

3-Error

|

[chars]: Device IOFPGA creation failed.

|

Can not allocate memory for IOFPGA structure.

|

-

|

LOG_STD_REDUCE_ACTION

|

SPA_PLUGIN-3-ROMMON

|

3-Error

|

[chars]: ROMMON reports error. SPA status0x%08x host status0x%08x.

|

ROMMON has reported a fatal condition during boot up. It may be caused by outdated ROMMON/FPGA images or defected hardware.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLUGIN-3-NOPORT

|

3-Error

|

[chars]: Failed to open IPC port.

|

PLIM client IPC port has not been initialized.

|

spa-ser-infra

|

show ipc status

|

SPA_PLUGIN-3-ALLOC_ERR

|

3-Error

|

[chars]: Failed to allocate memory

|

Failed to allocate the required memory for the data

|

spa-infra

|

show ipc status

|

SPA_CCB-3-CMDFAIL_0ARG

|

3-Error

|

[chars]: host command [dec] error: [chars].

|

A command from host failed to execute for the given reason.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-CMDFAIL_1ARG

|

3-Error

|

[chars]: host command [dec]arg0=[dec] error: [chars].

|

A CCB command failed to execute for the given reason.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-CMDFAIL_2ARG

|

3-Error

|

[chars]: host command [dec]arg0=[dec] arg1=[dec] error: [chars].

|

A command from host failed to execute for the given reason.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-CMDFAIL_3ARG

|

3-Error

|

[chars]: host command [dec]arg0=[dec] arg1=[dec] arg2=[dec] error: [chars].

|

A command from host failed to execute for the given reason.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-CMD_TOOEARLY

|

3-Error

|

[chars]: host command [dec] received before handler ready.

|

Host command comes before handler is initialized

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-ENQUEUE_FAIL

|

3-Error

|

[chars]: host command [dec] failed to enqueue.

|

An error occurred while the SPA console was attempting to enqueue a host command to command queue.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-3-IF_CONFIG

|

3-Error

|

[chars]: IF_CONFIG type [dec] failed.

|

Interface configuration type not valid for SPA card.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_CCB-4-BADENCAP

|

4-Warning

|

[chars]: Unknown encapsulation command [dec].

|

An invalid encapsulation command is received by SPA. This is a software error.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA_MIB-4-DATA_LEN

|

4-Warning

|

[chars]: MIB message lengths mismatch[chars] expecting [dec] bytes receiving [dec].

|

MIB updates expect more data than received.

|

spa-ser-infra

|

LOG_STD_SH_TECH_ACTION

|

SPA_PLIM-4-EXCEPTION

|

4-Warning

|

[chars] has experienced an exception: [chars]. Writing SPA crash dump information to [chars].

|

The local CPU in the specified slot indicated in the message has experienced the exception condition. The process that caused the exception might have been restarted. If an exception core dump was created core dump is stored in the SIP flash if available.

|

-

|

"If the system continues running normally no action is required. " "If this message recurs or system behaves abnormally please " "collect the crash dump file from SIP flash capture the output of " "the <CmdBold>show hw-module slot/subslot tech-support<NoCmdBold> " "command and open a case with the Technical Assistance Center via " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl."

|

SPA_PLIM-3-FW_RELOAD

|

3-Error

|

[chars] is being reloaded due to firmware/application exception.

|

Firmware application failed at SPA. The SPA is being reloaded to recover its operational state.

|

spa-ser-infra

|

"Collect the application core file from flash. Core file name is " "shown in the preceding message with timestamp."

|

SPA_PLIM-5-RECEIVINGFILE

|

5-Notice

|

Receiving [chars] from [chars] and storing to [chars].

|

SPA has sent a file syslog or core dump to RP and

|

-

|

LOG_STD_DBG_ACTION

|

SPA_PLIM-3-HEARTBEAT

|

3-Error

|

[chars] has experienced an heartbeat failure. Current Sequence [dec] Received Sequence [dec] Time since last keep [dec]ms.

|

The IPC communication between local CPU and host in the specified slot indicated in the message is not functional. The IPC module will be restarted. Following which communication might be re-established. If the problem persists the SPA will be reset.

|

-

|

"If the system continues running normally no action is required. " "If this message recurs or system behaves abnormally please " "collect the logs from the systemRP/SIP. Capture the output of "

|

SPA_PLIM-3-INITFAIL

|

3-Error

|

[chars] has failed initialization because SPA [chars].

|

A failure occurred during the SPA initialization. SPA is not functional and may be restarted by RP or SIP.

|

-

|

"If the SIP or RP successfully initialized the SPA " "no action is required. If the SPA was not successfully " "initialized " LOG_STD_ACTION

|

SPA_PLIM-3-INIT_PORT

|

3-Error

|

[chars] PLIM client IPC port has not been initialized.

|

-

|

spa-ser-infra

|

show ipc status

|

SPA_PLIM-3-FATALERROR

|

3-Error

|

SPA in slot [dec] bay [dec] experienced a fatal error [chars] and is being reset.

|

A fatal error was encountered during SPA operation. The SPA may be restarted.

|

-

|

"If the error is not observed more than once it might be " "a one off event and the SPA needs to be monitored. " "If the issue occurs repeatedly " LOG_STD_ACTION

|

SPA_PLIM-4-SBE_ECC

|

4-Warning

|

[chars] reports [dec] SBE occurance at [dec] addresses

|

SPA has reproted single bit correctable ECC errors.

|

spa-ser-infra

|

"The log shows more than 1 SBE has occurred. " "SBEs are correctable memory problems. It will not affect router operation." "Excessive occurances indicate potential memory defections. Standard " "action is to watch at first occurance and replace at the first chance " "when recurs."

|

SPA_PLIM-4-SBE_OVERFLOW

|

4-Warning

|

[chars] SBE table[dec] elements overflows.

|

SPA has reproted more unique single bit correctable ECC errors than the platform defined internal table can hold.

|

spa-ser-infra

|

"Replace the fault memory chip at the earliest " "chance. SBEs are correctable memory problems. It will not affect router " "operation. Excessive occurances indicate potential memory defections."

|

SPA_PLIM-3-FILEFORWARD_FAIL

|

3-Error

|

[chars] failed to transfer a file from SPA to router flash due to IPC [chars].

|

A file transfer failed due to IPC errors. The file has not been stored in the flash.

|

spa-ser-infra

|

"Check flash disk for empty storage space. If it " "is short of space remove some files from the flash. If the message " "occurs repeatedly " LOG_STD_ACTION

|

SPA_PLIM-3-FILECREATE_FAIL

|

3-Error

|

NULL

|

Check router and make sure it has installed removable flash card or disk e.g. <CmdArg>disk0:<NoCmdArg> <CmdArg>disk1:<NoCmdArg> <CmdArg>slot0:<NoCmdArg> etc.. If the flash is present make sure

|

spa-ser-infra

|

"Check router removable disk and make sure it has empty " "storage space. If the flash disk is short of space remove some files from " "the flash. If the message occurs repeatedly " LOG_STD_ACTION

|

SPA_PLIM-3-FILE_NOTSTORED

|

3-Error

|

NULL

|

This error is seen when storing a file for a SPA to router removable flash failed. The partial file is removed from router removable flash.

|

spa-ser-infra

|

"If the error message occurs repeatedly " LOG_STD_ACTION

|

SPA_PLIM-3-SW_ERROR

|

3-Error

|

NULL

|

-

|

spa-ser-infra

|

LOG_STD_ACTION

|

SPA_PLIM-3-ERRMSG

|

3-Error

|

[chars] [chars]

|

The error message in parentheses was logged by the SPA.

|

-

|

SPA_STD_SH_TECH_ACTION

|

SPA_DATABUS-3-SPI4_UNALIGNED_BURST

|

3-Error

|

[chars] [chars] - An error on the data bus has occurred.

|

In normal situation transitions from the Data Burst state to payload control or idle control are possible only on integer multiples of 8 cycles or upon end of packet. This error could happen if the MW bit flips on the bus with coincidental good dip4 or due to a misbehaving source.

|

spa-infra

|

"Power down and reseat the card. " SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_SINGLE_DIP4_PARITY

|

3-Error

|

[chars] [chars] - A single DIP4 parity error has occurred on the data bus.

|

A single parity error has occurred on the data bus between the SPA and the SIP. When this condition is occurring a short duration of packet loss and/or symptoms resulting from data corruption may occur. This condition may indicate a developing hardware failure. This error should occur very infrequently during normal operation and should not occur when no changes are made to the configuration.

|

spa-infra

|

"Power down and reseat the interface card. " SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_OUT_OF_FRAME

|

3-Error

|

[chars] [chars] - A data bus out of frame error condition has occurred

|

An error has occurred on the data bus between the SPA and the SIP. When this condition is occurring the interface will be down and/or not forward any traffic.

|

spa-infra

|

"Power down and reseat the card. " SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_SEQUENCE

|

3-Error

|

[chars] [chars] - A sequence error has occurred.

|

A sequence error has occurred on the data bus between the SPA and the SIP. When this condition is occurring a short duration of packet loss may be noticed. This condition may indicate a developing hardware failure. This error should occur very infrequently during normal operation and should not occur when no changes are made to the configuration.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-PACKET_GAP_ERROR

|

3-Error

|

[chars] [chars] - A packet gap error has occurred

|

The data bus interface on this line card is experiencing a hardware-related issue. No loss of data or data corruption should occur. Packets should continue to be forwarded.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_SINGLE_DIP2_PARITY

|

3-Error

|

[chars] [chars] - A single DIP 2 parity error on the FIFO status bus has occurred.

|

The data bus interface on this line card is experiencing a hardware-related issue. Some packets may be dropped.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_FIFO_STATUS_BUS

|

3-Error

|

[chars] [chars] - FIFO status bus out of frame condition has occurred.

|

The data bus interface on this line card is experiencing a hardware-related issue. When this condition is occurring the interface will be down and/or not forward any traffic.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_BAD_CHAN_NUM

|

3-Error

|

[chars] [chars] - An error condition on the SPA data bus has occurred.

|

An error condition on the SPA data bus has occurred. This condition can be caused by a software fault only.

|

spa-infra

|

SPI4_BUGTOOLKIT_ACTION

|

SPA_DATABUS-3-SPI4_CALENDAR_LEN

|

3-Error

|

[chars] [chars] - An error condition on the data bus between the SPA and the SIP has occurred.

|

An error condition on the data bus between the SPA and the SIP has occurred. This condition results from a software fault.

|

spa-infra

|

SPI4_BUGTOOLKIT_ACTION

|

SPA_DATABUS-3-SPI4_CRTL_WD_NO_DIP4

|

3-Error

|

[chars] [chars] - An error condition on the data bus between the SPA and the SIP has occurred.

|

This message points to an error condition on the SPA data bus. Symptoms of this error include data corruption and/or a short duration of data loss.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_BAD_CNTR_WORD

|

3-Error

|

[chars] [chars] - An error condition on the data bus between the SPA and the SIP has occurred.

|

An error condition on the data bus between the SPA and the SIP has occurred. Symptoms of this error include data corruption and/or a short duration of data loss. In addition the interface may lock up.

|

spa-infra

|

SPI4_STD_ACTION

|

SPA_DATABUS-3-SPI4_SINK_FIFO_OVERFLOW

|

3-Error

|

[chars] [chars] - An error condition on the data bus between the SPA and the SIP has occurred.

|

An error condition on the data bus between the SPA and the SIP has occurred. Possible causes include misconfiguration of Maxburst parameters incorrect FIFO sizing or FIFO threshold settings.

|

spa-infra

|

SPI4_BUGTOOLKIT_ACTION

|

SPA_DATABUS-3-SPI4_SINK_FIFO_UNDERRUN

|

3-Error

|

[chars] [chars] - An error condition on the data bus between the SPA and the SIP has occurred.

|

An error condition on the data bus between the SPA and the SIP has occurred. Possible causes include misconfiguration of Maxburst parameters incorrect FIFO sizing or FIFO threshold settings.

|

spa-infra

|

SPI4_BUGTOOLKIT_ACTION

|

SPA_CONSOLE-3-NOBUF

|

3-Error

|

No packet buffer available for sending SPA console messages

|

An error occurred while the SPA console was attempting to acquire a packet buffer from the IPC buffer pool.

|

-

|

show ipc status

|

SPA_CONSOLE-5-CANTSEND

|

5-Notice

|

Cannot send SPA console messages.

|

An error occurred while a SPA console message was being sent via the IPC. This condition might result in a malfunction in the operation of the IPC.

|

-

|

show ipc status

|

SPA_CONSOLE-5-CANTGET

|

5-Notice

|

Cannot get SPA client IPC port

|

SPA console sub-block is not initialized properly.

|

-

|

LOG_STD_ACTION

|

SPA_CONSOLE-5-CANTSET

|

5-Notice

|

Cannot set SPA client IPC port.

|

SPA console sub-block is not initialized properly.

|

-

|

LOG_STD_ACTION

|

SPA_CONSOLE-3-INITFAIL

|

3-Error

|

[chars]: SPA console initialization error: [chars].

|

A failure occurred during initialization of the SPA console subsystem. The SPA console may not be functioning.

|

-

|

LOG_STD_ACTION

|

SPA_CONSOLE-3-BADDETACH

|

3-Error

|

SPA console session detach failed with IPC error [chars].

|

A failure occurred when attempting to detach SPA console subsystem.

|

-

|

LOG_STD_ACTION

|

SPA_CONSOLE-5-QUEUEFULL

|

5-Notice

|

Queue holding SPA console messages is full current console packet will be dropped

|

An error occurred while the SPA console was Queueing a packet for transmission. Some console data may be lost

|

-

|

show ipc status

|

SPA_CONSOLE-3-TX_BUS_PARAM

|

3-Error

|

[chars]: VCON_SPACP: Invalid SPA bus parameters.

|

There was an error sending a message to SPA.

|

c7600-ssc-600

|

LOG_STD_RECUR_ACTION

|

SPA_CONSOLE-3-RX_BUS_PARAM

|

3-Error

|

[chars]: VCON_SPACP: Invalid SPA bus parameters.

|

There was an error receiving a message from SPA.

|

c7600-ssc-600

|

LOG_STD_RECUR_ACTION

|

SPA_CONSOLE-3-NO_DRIVER

|

3-Error

|

[chars]: VCON_SPACP: Driver not ready.

|

SPA sent a message before SIP was fully initialized.

|

c7600-ssc-600

|

LOG_STD_RECUR_ACTION

|

SPA_HA-3-BADSWITCHOVER

|

3-Error

|

[chars]: Invalid HA event detected: [chars]

|

HA switch over event comes before finishing inialization.

|

-

|

LOG_STD_SH_TECH_ACTION

|

BEEP-3-SLOG_LINE

|

3-Error

|

[chars] [chars]

|

This is an internal BEEP library error message.

|

beep

|

LOG_STD_ACTION

|

BEEP-3-SLOG_LINE_TB

|

3-Error

|

[chars] [chars]

|

This is an internal BEEP library error message.

|

beep

|

LOG_STD_ACTION

|

BEEP-3-SESSION_ERR

|

3-Error

|

[chars] at [chars]:[dec]

|

The BEEP subsystem had an error and may stop running.

|

beep

|

LOG_STD_ACTION

|

SPA-3-BAD_FCITYPE

|

3-Error

|

[chars]: Illegal FCI type [dec].

|

An invalid FCI type is passed to SPA. This is a software error.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA-3-INITFAIL

|

3-Error

|

Initialization error

|

A failure occurred during the initialization.

|

spa-infra

|

LOG_STD_REDUCE_ACTION

|

SPA-3-ENTITY_INITFAIL

|

3-Error

|

SPA entity initialization error

|

A failure occurred during the SPA entity management subsystem startup. Entity management is not enabled.

|

spa-infra

|

LOG_STD_REDUCE_ACTION

|

SPA-3-SW_ERROR

|

3-Error

|

NULL

|

-

|

spa-infra

|

LOG_STD_ACTION

|

SPA-3-ENVMON_INITFAIL

|

3-Error

|

SPA environmental monitoring initialization error

|

A failure occurred during the SPA environmental monitoring subsystem startup. Environmental monitoring is not enabled.

|

spa-infra

|

LOG_STD_REDUCE_ACTION

|

SPA-3-ENVMON_NOT_MONITORED

|

3-Error

|

Environmental monitoring is not enabled for [chars]

|

The indicated SPA has not registered any sensors with the environmental monitoring system.

|

-

|

LOG_STD_SH_TECH_ACTION

|

SPA-4-TEMP_WARNING

|

4-Warning

|

[chars] temperature too high on sensor [dec] [dec]C.

|

MSG_SPA_TEMP_HIGH_EXP

|

-

|

MSG_SPA_TEMP_HIGH_ACTION

|

SPA-2-TEMP_CRITICAL

|

2-Critical

|

[chars] temperature too high on sensor [dec] [dec]C.

|

MSG_SPA_TEMP_HIGH_EXP Please correct immediately.

|

-

|

MSG_SPA_TEMP_HIGH_ACTION

|

SPA-0-TEMP_SHUTDOWN_OVR

|

0-Emergency

|

[chars] temperature too high on sensor [dec] [dec]C but shutdown has been

|

MSG_SPA_TEMP_HIGH_EXP SPA shutdown has been overridden by configuration

|

-

|

MSG_SPA_TEMP_HIGH_ACTION

|

SPA-0-TEMP_SHUTDOWN

|

0-Emergency

|

[chars] temperature too high on sensor [dec] [dec]C. SPA has been shut down.

|

MSG_SPA_TEMP_HIGH_EXP The SPA has been shut down.

|

-

|

MSG_SPA_TEMP_HIGH_ACTION

|

SPA-4-TEMP_WARNLOW

|

4-Warning

|

[chars] temperature too low on sensor [dec] [dec]C.

|

SPA temperature too low. Component reliability and data integrity may be compromised.

|

-

|

"Raise the ambient temperature if it is too low. If there is no " "issue with the ambient temperature then the SPA temperature sensor has " "likely failed. If there are no data errors this warning can be " "ignored."

|

SPA-4-POWER_WARNING

|

4-Warning

|

[chars] power consumption [dec] Watts is higher than typical max value of [dec] Watts.

|

SPA power consumption is higher than the typical max value. Component reliability and data integrity may be compromised.

|

-

|

"Check for the total power available for the system. If " "there is sufficient power availabe this condition may not have " "any adverse affects."

|

SPA-2-VOLT_CRITICAL

|

2-Critical

|

[chars] voltage outside of nominal range. Nominal [dec]mV value[dec]mV

|

MSG_SPA_VOLT_EXP_COMMON

|

-

|

MSG_SPA_VOLT_ACTION_SCHED_REPLACE

|

SPA-2-VOLT_SHUTDOWN_OVR

|

2-Critical

|

[chars] voltage outside of operating range. Nominal [dec]mV value[dec]mV.

|

MSG_SPA_VOLT_EXP_COMMON

|

-

|

MSG_SPA_VOLT_SCHED_REPLACE

|

SPA-0-VOLT_SHUTDOWN

|

0-Emergency

|

[chars] voltage out of operating range. Nominal [dec]mV value [dec]mV.

|

MSG_SPA_VOLT_EXP_COMMON The SPA has been shut down to prevent component damage.

|

-

|

"Replace the SPA immediately. " "Record the associated messages and return the SPA for service."

|

SPA_OIR-3-MESSAGE_ERROR

|

3-Error

|

[chars]: SPA OIR event message error - [chars][dec]

|

An error was detected in a SPA OIR event message for the SPA in the slot or subslot specified in the error message. The SPA OIR state machines may not reflect the state of the hardware for this SPA. This condition could be caused by software or hardware problem but a software problem is more likely. For distributed platforms SPA OIR messages are transported over different media depending on the platform for example c12000 uses the MBUS. An unlikely cause of this error is that an event message

|

spa-infra

|

SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-UNEXPECTED_EVENT

|

3-Error

|

[chars]: SPA OIR unexpected event[dec]

|

An unexpected SPA OIR event was detected for the SPA in the slot or subslot specified in the error message. The SPA OIR state machines may not reflect the state of the hardware for this SPA. This condition could be caused by software or hardware problem but a software problem is more likely. For distributed platforms SPA OIR messages are transported over different media depending on the platform for example c12000 uses the MBUS. An unlikely cause of this error is that an event message

|

spa-infra

|

SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-INVALID_EVENT

|

3-Error

|

[chars]: Invalid [chars] event received when SPA is undergoing Minimal Disruptive Restart

|

An unexpected event was detected when the SPA was was undergoing Minimal Disruptive Restart. This condition is most likely a software problem. The SPA will be reset as normal and this will impact traffic.

|

spa-infra

|

SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-EVENT_DATA_ERROR

|

3-Error

|

SPA OIR event data error - [chars][dec]

|

Invalid data was detected within a SPA OIR event. The SPA OIR state machines may not reflect the state of the hardware. The problem only affects one SPA but the SPA cannot be determined from the context where the error was detected. This condition could be caused by software or hardware problem but a software problem is more likely. For distributed platforms SPA OIR messages are transported over different media depending on the platform for example c12000 uses the MBUS. An unlikely cause of this error is that an event message

|

spa-infra

|

"Check the system log for other messages that may help determine " "which SPA is affected. " SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-POST_EVENT_ERROR

|

3-Error

|

[chars]: event [dec]

|

A SPA OIR event message was not enqueued for the SPA in the slot or subslot specified in the error message. The SPA OIR state machines may not reflect the state of the hardware for this SPA. This condition is most likely due to a software problem.

|

spa-infra

|

SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-UNEXPECTED_RECOVERY_ACTION

|

3-Error

|

[chars]: SPA [chars] unexpected recovery action[dec] for fail code 0x[hec]

|

An error occured while processing a failure message for the SPA in the slot or subslot number specified in the error message. The recovery action to be taken after a SPA failure is determined by calling a SPA driver function. This message indicates that the SPA driver function returned an invalid recovery action. After this message was issued the SPA was reloaded in an attempt to recover. The SPA driver most likely returned an invalid recovery action because of a software problem.

|

-

|

SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-EVENT_HANDLING

|

3-Error

|

[chars]: [chars]0x[hec]

|

A data structure error was detected when handling a SPA OIR event for the SPA in the slot or subslot specified in the error message. The SPA OIR state machines may not reflect the state of the hardware. This condition is most likely due to a software problem.

|

spa-infra

|

SPA_OIR_STD_ACTION

|

SPA_OIR-3-CMD_ATTR

|

3-Error

|

[chars]: Unexpected command identifier [dec]

|

An unexpected command identifier was detected when processing command related to a SPA OIR. The command was not processed. This is most likely due to a software problem.

|

spa-infra

|

SPA_OIR_STD_ACTION

|

SPA_OIR-2-INITFAIL

|

2-Critical

|

SPA OIR initialization error

|

A failure occurred during the SPA OIR subsystem startup. SPA OIR is not functional for the RP or line card that generated the message.

|

-

|

LOG_STD_REDUCE_ACTION

|

SPA_OIR-2-SUBSLOTINITFAIL

|

2-Critical

|

SPA OIR initialization error for [chars]

|

A failure occurred during the SPA OIR subsystem startup. SPA OIR is not functional for the slot or subslot specified in the error message

|

-

|

LOG_STD_REDUCE_ACTION

|

SPA_OIR-3-EVENT_TIMEOUT

|

3-Error

|

[chars]: Timeout waiting for SPA OIR event

|

A timeout occurred for the subslot specified in the error message while waiting for a SPA OIR event. The SPA did not complete initialization. When this error occurs the system attempts automatic recovery by reloading the SPA. This condition could be caused by software or hardware problem but a software problem is more likely. For distributed platforms SPA OIR event are transported over different media depending on the platform for example c12000 uses the MBUS. An unlikely cause of this error is that an event message

|

-

|

SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-SW_INIT_TIMEOUT

|

3-Error

|

[chars]: SPA initialization not completed

|

A timeout occurred for the subslot specified in the error message while waiting for SPA software driver to initialize the SPA. The SPA did not complete initialization. When this error occurs the system attempts automatic recovery by reloading the SPA. This condition could be caused by software firmware or hardware problem but a software or firmware problem is more likely.

|

-

|

"Check for other messages reported for futher insight. " "Hardware replacement should not occur first occurrence. " "Before requesting hardware replacement review troubleshooting logs " "with a Cisco techinical support representative. " SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-HW_INIT_TIMEOUT

|

3-Error

|

[chars]

|

A timeout occurred for the subslot specified in the error message while waiting for SPA hardware to initialize. The SPA did not complete initialization. When this error occurs the system attempts automatic recovery by reloading the SPA. This condition could be caused by a software firmware or hardware problem but a firmware or hardware problem is more likely.

|

-

|

SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-OUT_OF_SYNC

|

3-Error

|

[chars]: failure code 0x[hec]

|

The software SPA OIR state did not match the hardware state for the subslot in the error message. When this error occurs the system attempts automatic recovery by reloading the SPA. This condition is expected if a SPA is reloading when an RP switchover occurs. Otherwise this condition could be caused by a software firmware or hardware problem but a firmware or software problem is more likely. This condition could also be caused by a rare interaction between SPA and its SIP.

|

-

|

SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-HW_SIGNAL_DEASSERTED

|

3-Error

|

[chars]

|

The SPA was not brought up because the SPA bay is in an admin down state. The SPA bay will appear as <CmdBold>hw-module<NoCmdBold> <target spa> <CmdBold>shutdown<NoCmdBold> in the running configuration.

|

-

|

"Use the <CmdBold>no hw-module<NoCmdBold> <target spa> " "<CmdBold>shutdown<NoCmdBold> command to administratively enable " "the SPA bay."

|

SPA_OIR-6-PRECONFIG_MISMATCH

|

6-Information

|

[chars]: Inserted SPA type does not match preconfigured SPA type. Configuration updated

|

This message reports a mismatch between the inserted SPA type and the preconfigured SPA type on platforms that support pre-configuration. The inserted SPA replaces the preconfigured SPA.

|

-

|

"Check the configuration with the <CmdBold>show run<NoCmdBold> command. " "If you would like to revert to the preconfigured type remove the SPA " "and then update the configuration from a backup"

|

SPA_OIR-3-SPA_POWERED_OFF

|

3-Error

|

[chars]: SPA [chars] powered off after [dec] failures within [dec] seconds

|

The SPA was powered off because it failed too often. This condition may be caused by a software firmware or hardware error.

|

-

|

"Look for other error messages related to this SPA subslot to " "determine root cause of the failure. " SPA_OIR_EVENT_RECOVERY_ACTION

|

SPA_OIR-3-CORRUPT_EVENT

|

3-Error

|

[chars]

|

Corruption was detected within a SPA OIR event for the subslot specified in the error message. When this error occurs the system attempts automatic recovery by reloading the SPA. This condition could be caused by a software firmware or hardware problem but a firmware or software problem is more likely. For distributed platforms SPA OIR events are transported over different media depending on the platform for example c12000 uses the MBUS. An unlikely cause of this error is that an event message

|

-

|

SPA_OIR_AUTO_RECOVERY_ACTION

|

SPA_OIR-3-UNRECOGNIZED

|

3-Error

|

The SPA of type 0x%X in [chars] is not recognized

|

The type of the SPA in the specified subslot is not recognized by the operating system. The operating system might not support this SPA type on this platform or the SPA type identification stored on the SPA is invalid.

|

-

|

"Ensure that the system is running a version of the operating " "system that supports the SPA type specified in the error " "message on this platform. If the correct operating system " "version is in use copy the error message exactly as it " "appears on the console or in the system log contact your " "Cisco technical support representative and provide the " "representative with the gathered information. Include the " "information about the SPA type found on the front of the " "SPA."

|

SPA_OIR-3-UNSUPPORTED

|

3-Error

|

The [chars] in [chars] is not supported by the [chars] module

|

The SPA in the subslot specified in the error message is not supported in the specified SIP by the version of the operating system currently running on the system. The SPA type may be supported by another SIP or by a later operating system release.

|

-

|

"Ensure that the SIP specified in the error " "message supports the specified SPA type. Ensure that the " "operating system release supports the SPA type in the SIP. " "It may be necessary to upgrade your system to " "the latest operating system release in your release train or " "it may be necessary to use a different SIP type. If " "the SPA type specified in the error message does not match the " "interface types or numbers shown on the front of the SPA copy " "the error message exactly as it appears on the console or in " "the system log contact your Cisco technical support " "representative and provide the representative with the " "gathered information. Include information regarding the SPA " "type found on the front of the SPA."

|

SPA_OIR-3-RECOVERY_RELOAD

|

3-Error

|

[chars]: Attempting recovery by reloading SPA

|

The OIR facility attempted automatic recovery by reloading the SPA in the subslot specified in the error message. Look for other error messages related to this SPA subslot to determine the failure that triggered the automatic recovery.

|

-

|

LOG_STD_NO_ACTION

|

SPA_OIR-6-REMCARD

|

6-Information

|

Card removed from [chars] interfaces disabled

|

The OIR facility detected the removal of a SPA from the slot or subslot number specified in the error message. The interfaces on that SPA will be administratively shut down and marked as removed. The routing table will be flushed of any routes through the removed interfaces.

|

-

|

LOG_STD_NO_ACTION

|

SPA_OIR-6-INSCARD

|

6-Information

|

Card inserted in [chars]

|

The OIR facility detected a newly inserted SPA. The interfaces associated with that SPA are operational but will be shut down until they are configured by the user. If any interfaces of that type were previously configured they will be restored to their previous state.

|

-

|

LOG_STD_NO_ACTION

|

SPA_OIR-6-ONLINECARD

|

6-Information

|

SPA [chars] online in [chars]

|

The OIR facility detected the state change to online for the SPA in the slot or subslot number specified in the message.

|

-

|

LOG_STD_NO_ACTION

|

SPA_OIR-6-OFFLINECARD

|

6-Information

|

SPA [chars] offline in [chars]

|

The OIR facility detected the state change to offline for the SPA in the slot or subslot number specified in the message.

|

-

|

LOG_STD_NO_ACTION

|

SPA_EEPROM-4-DATA_TRUNCATED

|

4-Warning

|

[chars]: Data will be truncated for field type 0x[hec] - size [dec] bytes too

|

The provided data to be written into the indicated field type of SPA EEPROM is too big and the data will be truncated in order to fit into the allowed space.

|

spa-infra

|

"Retry the operation again with a data size that will fit into the " "indicated size for the field type."

|

SPA_EEPROM-4-CANNOT_UPDATE

|

4-Warning

|

[chars]: EEPROM data cannot be updated at this moment because the SPA is not in service.

|

The EEPROM update operation cannot be performed because the indicated SPA could have been in \out of service\ state \admin down\ state or is trying to get initialized.

|

spa-infra

|

"Retry the operation when the SPA is in service. The operational status " "of the SPA can be checked with the <CmdBold>show hw-module subslot" "<NoCmdBold> <CmdArg>slot/subslot<NoCmdArg> <CmdBold>oir<NoCmdBold> " "command. If the SPA is shown in \"out of service\" state correct the " "indicated problem before the retry to update EEPROM. If the state shown " "is in \"admin down\" re-enable the SPA with <CmdBold>no hw-module " "subslot<NoCmdBold> <CmdArg>slot/subslot<NoCmdArg> <CmdBold>shutdown" "<NoCmdBold> command."

|

SPA_EEPROM-3-RPC_FAILED

|

3-Error

|

Failed to send RPC message to [chars] EEPROM of [chars] in [chars] - [chars]

|

System failed to send a RPC message to read/write the EEPROM of the indicated SPA. The cause of the error condition is shown in the error message.

|

-

|

SPA_EEPROM_STD_RESOURCE_ACTION

|

SPA_EEPROM-3-READ_FAILED

|

3-Error

|

Failed to read the EEPROM content of [chars] in [chars] offset=0x[hec] num_byte=[dec]

|

System failed to read the EEPROM content of the indicated SPA with the specified offset value and number of bytes to read.

|

-

|

SPA_EEPROM_STD_BUG_ACTION

|

SPA_EEPROM-3-WRITE_FAILED

|

3-Error

|

Failed to write the EEPROM content for [chars] in [chars] offset=0x[hec] num_byte=[dec]

|

System failed to write data into the EEPROM of the indicated SPA with the specified offset value and number of bytes to write.

|

-

|

SPA_EEPROM_STD_BUG_ACTION

|

SPA_EEPROM-3-SET_WR_PROTECT_FAILED

|

3-Error

|

[chars]: Failed to [chars] the EEPROM write protect mode on [chars].

|

System failed to enable/disable the write protect mode for SPA EEPROM on the indicated device. This might happen if the device were busy performing other tasks.

|

-

|

SPA_EEPROM_STD_BUG_ACTION

|

SPA_EEPROM-3-FIELD_NOT_FOUND

|

3-Error

|

[chars]: Failed to find content of field type 0x[hec] with data size = [dec] bytes. The EEPROM might require an update.

|

System failed to find the content of the indicated field type from the SPA EEPROM. The format of the EEPROM of the indicated SPA might not be up to date.

|

spa-infra

|

SPA_EEPROM_STD_BUG_ACTION

|

SPA_EEPROM-3-FORMAT_ERROR

|

3-Error

|

[chars]: [chars]. The EEPROM might require an update.

|

A format error has been detected in the EEPROM of the indicated SPA. The type of error is indicated in the error message.

|

spa-infra

|

SPA_EEPROM_STD_BUG_ACTION

|

SPA_EEPROM-3-SW_ERROR

|

3-Error

|

NULL

|

-

|

spa-infra

|

LOG_STD_ACTION

|

DUAL-3-SIA

|

3-Error

|

Route [chars] stuck-in-active state in [chars] [dec]. Cleaning up

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOMATCH

|

3-Error

|

Nexthop and infosource don't match. N = [chars] I = [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOHANDLE

|

3-Error

|

Handle [dec] is not allocated in pool.

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-LINKSTILLUP

|

3-Error

|

Link [dec] [chars] still exists on [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-LINKSEXIST

|

3-Error

|

Interface [chars] going down and [dec] links exist

|

-

|

-

|

LOG_STD_ACTION

|

DUAL-3-BADCOUNT

|

3-Error

|

Route [chars] [dec] successors [dec] rdbs

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-6-EVENT

|

6-Information

|

[chars] [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOSOCKET

|

3-Error

|

Unable to open socket for AS [dec]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOBUFFER

|

3-Error

|

No buffers available for [dec] byte packet

|

The DUAL software was unable to allocate a packet buffer. The system\n\ may be out of memory.

|

-

|

LOG_STD_SH_TECH_ACTION

|

DUAL-3-UNKTIMER

|

3-Error

|

Unknown timer type [dec] expiration

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-REFCOUNT

|

3-Error

|

Negative refcount in pakdesc [hec]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-MULTIFLOW

|

3-Error

|

Flow control error [chars] on [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-PEERSEXIST

|

3-Error

|

[dec] peers exist on IIDB [chars]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-ANCHORCOUNT

|

3-Error

|

Anchor count negative

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-5-NBRCHANGE

|

5-Notice

|

[chars] [dec]: Neighbor [chars] [chars] is [chars]: [chars]

|

A neighbor went up or down.

|

-

|

LOG_STD_NO_ACTION

|

DUAL-6-NBRINFO

|

6-Information

|

[chars] [dec]: Neighbor [chars] [chars] is [chars]: [chars]

|

Information regarding a neighbor.

|

-

|

LOG_STD_NO_ACTION

|

DUAL-3-RDBLEFT

|

3-Error

|

Lingering DRDB deleting IIDB dest [chars] nexthop [chars] [chars] origin [chars]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-INTERNAL

|

3-Error

|

[chars] [dec]: Internal Error

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-4-PFXLIMITTHR

|

4-Warning

|

[chars] [dec]: [chars] threshold prefix level[dec] reached.

|

-

|

-

|

-

|

DUAL-3-PFXLIMIT

|

3-Error

|

[chars] [dec]: [chars] prefix limit reached[dec].

|

Number of prefixes for eigrp has reached the configured or default limit.

|

-

|

"Use \"show ip eigrp accounting\" for details " "on the source of the prefixes and take corrective " "measures."

|

DUAL-3-BADIGRPSAP

|

3-Error

|

Cannot send incremental SAP update to peer on [chars].\n \tIncreasing output-sap-delay may help

|

An incremental SAP update could not be sent because this might cause\n\ the SAP tables between peers to become out of synch.

|

novell

|

"Increase the output SAP delay on the listed interface to reduce\n\ buffer usage. If after changing the delay the message remains\n\ copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

DUAL-3-BADIGRPSAPTYPE

|

3-Error

|

Unsupported SAP type for EIGRP being [chars] - type [hec]

|

-

|

novell

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative. If possible also provide the output\n\ of the <bold>debug ipx sap activity<nobold> and <bold>debug ipx sap event<nobold> commands for the\n\ period during which this message appeared."

|

DUAL-3-SIA

|

3-Error

|

Route [chars] stuck-in-active state in [chars] [dec]. Cleaning up

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOMATCH

|

3-Error

|

Nexthop and infosource don't match. N = [chars] I = [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOHANDLE

|

3-Error

|

Handle [dec] is not allocated in pool.

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-LINKSTILLUP

|

3-Error

|

Link [dec] [chars] still exists on [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-LINKSEXIST

|

3-Error

|

Interface [chars] going down and [dec] links exist

|

-

|

-

|

LOG_STD_ACTION

|

DUAL-3-BADCOUNT

|

3-Error

|

Route [chars] [dec] successors [dec] rdbs

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-6-EVENT

|

6-Information

|

[chars] [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOSOCKET

|

3-Error

|

Unable to open socket for AS [dec]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-NOBUFFER

|

3-Error

|

No buffers available for [dec] byte packet

|

The DUAL software was unable to allocate a packet buffer. The system\n\ may be out of memory.

|

-

|

LOG_STD_SH_TECH_ACTION

|

DUAL-3-UNKTIMER

|

3-Error

|

Unknown timer type [dec] expiration

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-REFCOUNT

|

3-Error

|

Negative refcount in pakdesc [hec]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-MULTIFLOW

|

3-Error

|

Flow control error [chars] on [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-PEERSEXIST

|

3-Error

|

[dec] peers exist on IIDB [chars]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-ANCHORCOUNT

|

3-Error

|

Anchor count negative

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-5-NBRCHANGE

|

5-Notice

|

[chars] [dec]: Neighbor [chars] [chars] is [chars]: [chars]

|

A neighbor went up or down.

|

-

|

LOG_STD_NO_ACTION

|

DUAL-6-NBRINFO

|

6-Information

|

[chars] [dec]: Neighbor [chars] [chars] is [chars]: [chars]

|

Information regarding a neighbor.

|

-

|

LOG_STD_NO_ACTION

|

DUAL-3-RDBLEFT

|

3-Error

|

Lingering DRDB deleting IIDB dest [chars] nexthop [chars] [chars] origin [chars]

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-3-INTERNAL

|

3-Error

|

[chars] [dec]: Internal Error

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

DUAL-4-PFXLIMITTHR

|

4-Warning

|

[chars] [dec]: [chars] threshold prefix level[dec] reached.

|

-

|

-

|

-

|

DUAL-3-PFXLIMIT

|

3-Error

|

[chars] [dec]: [chars] prefix limit reached[dec].

|

Number of prefixes for eigrp has reached the configured or default limit.

|

-

|

"Use \"show ip eigrp accounting\" for details " "on the source of the prefixes and take corrective " "measures."

|

DUAL-3-BADIGRPSAP

|

3-Error

|

Cannot send incremental SAP update to peer on [chars].\n \tIncreasing output-sap-delay may help

|

An incremental SAP update could not be sent because this might cause\n\ the SAP tables between peers to become out of synch.

|

novell

|

"Increase the output SAP delay on the listed interface to reduce\n\ buffer usage. If after changing the delay the message remains\n\ copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

DUAL-3-BADIGRPSAPTYPE

|

3-Error

|

Unsupported SAP type for EIGRP being [chars] - type [hec]

|

-

|

novell

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative. If possible also provide the output\n\ of the <bold>debug ipx sap activity<nobold> and <bold>debug ipx sap event<nobold> commands for the\n\ period during which this message appeared."

|

LLIST-3-ONLIST

|

3-Error

|

[chars] to 0x[hec] 0x[hec] on list

|

An internal inconsistency was detected when an attempt was made to\n\ add an item to a list already on the list.

|

tag-switch

|

"Copy the message exactly as it appears and report it to your technical\n\ service representative."

|

LLIST-3-OFFLIST

|

3-Error

|

[chars] from 0x[hec] 0x[hec] not on list

|

TXTHREAD API returned a perror.

|

tag-switch

|

"Copy the message exactly as it appears and report it to your technical\n\ service representative."

|

MPLS_TE_HA-3-PROCESS_CREATE_FAILED

|

3-Error

|

Failed to create RSVP HA process

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process"

|

MPLS_TE_HA-3-PROCESS_KILL

|

3-Error

|

Killing RSVP HA process

|

system may be low on memory. Failed to create RSVP HA \n services

|

mpls-te

|

LOG_STD_NO_ACTION

|

MPLS_TE_HA-3-CF_REGISTER_FAILED

|

3-Error

|

Failed to register with CF

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-RF_REGISTER_FAILED

|

3-Error

|

Failed to register with RF

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-RF_UNREGISTER_FAILED

|

3-Error

|

Failed to unregister with RF

|

RSVP HA client may not have registered with RF

|

mpls-te

|

LOG_STD_NO_ACTION

|

MPLS_TE_HA-3-CLI_ADD_FAILED

|

3-Error

|

Failed to add RSVP HA to CLI

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-DB_INIT_FAILED

|

3-Error

|

Database init failed

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-MSG_MGR_INIT_FAILED

|

3-Error

|

Message Manager init failed

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-ISSU_INIT_FAILED

|

3-Error

|

In Service Software Upgrade ISSU Init failed

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-MAIN_INIT_FAILED

|

3-Error

|

Main init failed

|

system may be low on memory

|

mpls-te

|

"Verify system memory availability. Then deconfigure \n" "graceful restart full-mode and configure it again. \n" "This will attempt to re-start the RSVP HA process and \n" "re-register with CF"

|

MPLS_TE_HA-3-ENTRY_MOVE_FAILED

|

3-Error

|

Failed to move a database entry to [chars] tree

|

An attempt to move a data entry from one wavl tree to another wavl tree failed

|

mpls-te

|

"This error should never happen under normal " "operation and indicates an internal error. " "Open a ddts"

|

MPLS_TE_HA-3-ITEM_SIZE_TOO_BIG

|

3-Error

|

Item size [dec] bigger than default CF buffer [dec] supported by

|

A database entry cannot be sent to the standby because the database entry doesn't fit in a CF maximum size buffer allowed by the platform.

|

mpls-te

|

"This error indicates a problem with design in " "handling platform dependent restrictions. " "Open a ddts"

|

MPLS_TE_HA-3-SSO_UNSUPPORTED

|

3-Error

|

Attempt to init RSVP HA subsystem when TE SSO not supported

|

RSVP TE SSO is included in image that doesn't support SSO

|

mpls-te

|

"This error indicates a problem with design in. " "Open a ddts"

|

MPLS_TE_NSR-3-RESEQUENCE_ERROR

|

3-Error

|

Error occurred during TE NSR resequence

|

An unrecoverable error occurred during TE NSR resequence of state

|

mpls-te

|

"Disable and then reenable TE NSR functionality and " "open a DDTS"

|

TENSRFSM-3-NULLMACH

|

3-Error

|

Invalid machine pointer 0x%X

|

state machine invalid pointer

|

mpls-te

|

LOG_STD_ACTION

|

TENSRFSM-3-INVSTATE

|

3-Error

|

Invalid current state 0x%X

|

state machine invalid state

|

mpls-te

|

LOG_STD_ACTION

|

TENSRFSM-3-INVEVENT

|

3-Error

|

Invalid event_id 0x%X

|

state machine invalid event

|

mpls-te

|

LOG_STD_ACTION

|

TENSRFSM-3-INVTRANS

|

3-Error

|

obj: [0x%08X] event_id: [0x%08X] er_p: [0x%08X] arg: [0x%08X] session state [chars] -> [chars]

|

state machine invalid transition

|

mpls-te

|

LOG_STD_ACTION

|

TENSRFSM-3-NOEVENT

|

3-Error

|

Unable to apply event 0x%08X

|

state machine transition failure

|

mpls-te

|

LOG_STD_ACTION

|

TENSRFSM-3-NOPROCID

|

3-Error

|

Unable to launch TE NSR FSM Process.

|

state machine transition process launch failure

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_PCALC-3-INIT

|

3-Error

|

[chars]

|

An internal inconsistency was detected during MPLS TE path calculation initialization such as an attempt was made to initialize the MPLS TE path calculation system id before the system_id size is known.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_PCALC-3-PATH

|

3-Error

|

[chars]

|

An internal inconsistency was detected when an attempt was made to establish an MPLS TE tunnel using the MPLS TE path calculation subsystem.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_PCALC-3-LSA

|

3-Error

|

[chars] [chars]

|

An internal inconsistency was detected when an attempt was made to establish handle received lsa for MPLS TE topology database.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_PCALC-2-MEM

|

2-Critical

|

[chars] [dec]

|

A failure at an attempt to alloc memory was detected

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_PCALC-2-DUP_RRR_ID

|

2-Critical

|

[chars] [chars] [chars]

|

Two nodes have the same stable router id

|

mpls-te

|

"Find the system that has the duplicate router id and configure a " "different one"

|

MPLS_TE_PCALC-2-INVLD_RTR_ID

|

2-Critical

|

Invalid router id [chars] received from [chars] in fragment %lu

|

Received an Invalid Router LSA. LSA should not contain a Router id of zero. The cause of this problem may be misconfiguration memory corruption or unexpected behaviour on a router

|

mpls-te

|

"Locate the problem router and check the configuration. " "To determine what is causing this problem call " "your Cisco technical support representative for assistance."

|

MPLS_TE_PCALC-2-INVLD_RTR_FRAGMENT

|

2-Critical

|

Router id [chars] received from [chars] in fragment %lu

|

Received Router ID in multiple fragments

|

mpls-te

|

"Locate the problem router and contact your Cisco " "technical support representative for assistance."

|

MPLS_TE_PCALC-2-DUP_IP_ADDRESS

|

2-Critical

|

[chars] [chars] [chars]

|

Two nodes have the same stable ip address

|

mpls-te

|

"Find the system that has the duplicate ip address and configure a " "different one"

|

MPLS_TE_LM-5-CLEAR_COUNTERS

|

5-Notice

|

Clear MPLS TE Link Management counters by [chars]

|

The MPLS TE Link Management counters have been cleared

|

mpls-te

|

LOG_STD_NO_ACTION

|

MPLS_TE_LM-3-CONSISTENCY

|

3-Error

|

[chars]: [chars] [chars] [chars]

|

An action attempted by the MPLS TE Link Management implementation encountered an unexpected condition

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE_LM-3-LSP_BAD_SWITCHING_TYPE_REQUESTED

|

3-Error

|

[chars]: LSP requests switching type [[chars]] unsupported on link [[chars]]

|

-

|

-

|

-

|

MPLS_TE_LM-3-LSP_BAD_GPID_REQUESTED

|

3-Error

|

[chars]: LSP requests G-PID unsupported or invalid

|

-

|

-

|

-

|

MPLS_TE_LM-3-LSP_BAD_ENCODING_TYPE_REQUESTED

|

3-Error

|

[chars]: LSP requests encoding type unsupported or invalid

|

The indicated TE LSP routed on the indicated interface requested a Switching Type that is unsupported on the interface. The requested value appears in the Generalized Label Request.

|

mpls-te

|

"Verify that the head end originating the TE LSP has a Generalized " "Label Request that is specifying a Switching Type acceptable to the " "interface in question. If not alter the head end configuration " "to request an LSP with an appropriate value or cause the LSP " "to be routed on a different interface. " "If this problem still persists copy the error message exactly as " "it appears on the console or in the system log. Please perform " "a search of the Bug Toolkit " BUG_TOOLKIT ". If you need additional " "assistance open a case with the Technical Assistance Center via " "the Internet " TAC_CASE_OPEN " or contact your Cisco technical " "support representative. Please provide the output of " "<cmdBold>show tech-support<nocmdBold> and a topology diagram " "showing the hops in the LSP marking each hop with the " "vendor/software and identify which hop is the IOS device issuing " "the error message."

|

MPLS_TE_LM-3-LSP_BAD_ENCODING_TYPE

|

3-Error

|

LSP [chars] requesting Encoding Type [[chars]] that is unsupported on interface [chars].

|

The indicated TE LSP routed on the indicated interface requested an Encoding Type that is unsupported on the interface. The requested value appears in the Generalized Label Request.

|

mpls-te

|

"Verify that the head end originating the TE LSP has a Generalized " "Label Request that is specifying an Encoding Type acceptable to the " "interface in question. If not alter the head end configuration " "to request an LSP with an appropriate value or cause the LSP " "to be routed on a different interface. " "If this problem still persists copy the error message exactly as " "it appears on the console or in the system log. Please perform " "a search of the Bug Toolkit " BUG_TOOLKIT ". If you need additional " "assistance open a case with the Technical Assistance Center via " "the Internet " TAC_CASE_OPEN " or contact your Cisco technical " "support representative. Please provide the output of " "<cmdBold>show tech-support<nocmdBold> and a topology diagram " "showing the hops in the LSP marking each hop with the " "vendor/software and identify which hop is the IOS device issuing " "the error message."

|

MPLS_TE_LM-3-LSP_BAD_SWITCHING_TYPE

|

3-Error

|

LSP [chars] requesting Switching Type [[chars]] that is unsupported on interface [chars].

|

The indicated TE LSP routed on the indicated interface requested a Switching Type that is unsupported on the interface. The requested value appears in the Generalized Label Request.

|

mpls-te

|

"Verify that the head end originating the TE LSP has a Generalized " "Label Request that is specifying a Switching Type acceptable to the " "interface in question. If not alter the head end configuration " "to request an LSP with an appropriate value or cause the LSP " "to be routed on a different interface. " "If this problem still persists copy the error message exactly as " "it appears on the console or in the system log. Please perform " "a search of the Bug Toolkit " BUG_TOOLKIT ". If you need additional " "assistance open a case with the Technical Assistance Center via " "the Internet " TAC_CASE_OPEN " or contact your Cisco technical " "support representative. Please provide the output of " "<cmdBold>show tech-support<nocmdBold> and a topology diagram " "showing the hops in the LSP marking each hop with the " "vendor/software and identify which hop is the IOS device issuing " "the error message."

|

MPLS_TE_LM-3-LSP_BAD_GPID

|

3-Error

|

LSP [chars] requesting G-PID [[chars]] that is unsupported on interface [chars][chars].

|

The indicated TE LSP routed on the indicated interface requested a Generalized Payload Identifier unsupported on the

|

mpls-te

|

"Verify that the head end originating the TE LSP has a " "Label Request that is specifying a PID acceptable to the " "interface in question. If not one possibility is to alter the " "head end configuration to request an LSP with an appropriate value. " "Alternatively if this error is generated at the penultimate hop of " "an LSP where the endpoint is advertising an implicit-null label " "penultimate hop popping is in use alter the endpoint to "

|

MPLS_TE_LM-3-GMPLS_UNSUPPORTED_RESOURCE

|

3-Error

|

Interface [chars]: GMPLS [chars] labels unsupported

|

The indicated interface is unable to provide labels of the indicated type.

|

mpls-te

|

LOG_STD_SH_TECH_ACTION

|

MPLS_TE_LM-3-INVALID_LSP

|

3-Error

|

A valid LSP must be present for [chars]

|

A valid LSP is required for this action. This is not a typical occurrence.

|

mpls-te

|

LOG_STD_NO_ACTION

|

MPLS_TE_AUTOMESH-5-AUTOTEMPLATE_HWIDB_DELETE

|

5-Notice

|

Failed to delete hwidb for Auto-Template [dec] index [dec]

|

Deletion of Auto-Template interface failed.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_AUTO_TUN-3-LOCK_DOUBLE

|

3-Error

|

Unexpected data structure access. Non-zero lock count [dec] when [chars] locks [dec] failure[chars].

|

MPLS_TE_AUTO_TUN_STD_LOCK_EXPLANATION

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_AUTO_TUN-3-LOCK_ZERO

|

3-Error

|

Unexpected data structure access. [chars] unlocks with count [dec] but not locked [dec] failure[chars].

|

MPLS_TE_AUTO_TUN_STD_LOCK_EXPLANATION

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_AUTO_TUN-3-LOCK_COUNT

|

3-Error

|

Unexpected data structure access. [chars] unlocks with count [dec] but expected [dec] [dec] failure[chars].

|

MPLS_TE_AUTO_TUN_STD_LOCK_EXPLANATION

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_AUTO_TUN-4-REMOVE_FAIL

|

4-Warning

|

Removing existing auto tunnels may have failed.[chars][chars] MPLS_TE_AUTO_TUN_STD_CONFIRM Use \show running-config\ to confirm expected configuration. Repeat CLI configuration as needed.

|

The MPLS Traffic Engineering Auto-Tunnel software detected a possible \ problem removing existing automatic tunnels. It may be necessary to \ repeat the CLI action that caused the removal and reconfiguration of \ automatic tunnels.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE_AUTO_TUN-4-CONFLICT_CFG

|

4-Warning

|

[chars]

|

Conflicting MPLS TE auto-tunnel configuration

|

mpls-te

|

"Re-check auto-tunnel configuration for P2P Primary Backup and Mesh" "make sure tunnel-id range are not overlapped."

|

MPLS_TE-3-SIGNALLERINIT

|

3-Error

|

Signaller unable to [chars]register RSVP [chars]

|

A message handler used by the signaller to receive events or requests from RSVP could not be installed or removed.

|

mpls-te

|

"Copy and save the message. If possible re-start " "the TSP tunnel signalling process by issuing the " "no tag-switching tsp-tunnels command followed by " "the tag-switching tsp-tunnels command. If the " "message continues to occur even after re-starting " "the signalling process several times then contact " "your technical support representative for " "assistance."

|

MPLS_TE-3-TUNNELKILL

|

3-Error

|

Tunnel removal attempt by [chars] failed for tunnel [chars]: [chars]

|

-

|

-

|

-

|

MPLS_TE-3-CONSISTENCY

|

3-Error

|

[chars]: [chars] [chars] [chars]

|

An action attempted by the traffic engineering tunnel implementation encountered an unexpected condition

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE-4-LSPREJECT

|

4-Warning

|

LSP [chars] rejected: matching passive TE tunnel [chars]

|

An RSVP Path message for an LSP for a tunnel was rejected with a PathErr message due to the absence of a properly configured MPLS passive tunnel interface which is administratively up.

|

mpls-te

|

"Create and/or properly configure an MPLS passive tunnel interface " "which will match the rejected LSP and ensure that it is " "administratively up or modify the tunnel interface configuration " "at the head end of the tunnel."

|

MPLS_TE-5-LSP

|

5-Notice

|

[chars]

|

An informational traffic engineering tunnel trap was generated for an LSP event.

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE-5-TUN

|

5-Notice

|

[chars]

|

An informational traffic engineering tunnel trap was generated for a Tunnel event.

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE-5-FRR

|

5-Notice

|

[chars]

|

An informational traffic engineering tunnel trap was generated for an MPLS Fast-Reroute event.

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE-3-PHYSINTFCDOWN

|

3-Error

|

[chars]'s LSP interface [chars] did not come up after [dec] msecs

|

The underlying interface for a tunnel LSP did not come up although the tunnel itself is up.

|

mpls-te

|

"See if the underlying interface is physically connected."

|

MPLS_TE-3-MFIERROR

|

3-Error

|

[chars]: [chars] [chars]

|

A traffic engineering request to the label switching database encountered an unexpected condition

|

mpls-te

|

"Copy the message exactly as it appears and report it to your " "technical service representative."

|

MPLS_TE-2-BUNDLE_INSERT

|

2-Critical

|

[chars] [chars]

|

Request for inserting a traffic engineering tunnel bundle failed.

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE-2-UNSUPPORTED_LINK_TYPE

|

2-Critical

|

[chars]

|

Unsupported link type

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE-2-ADJ_WALK_ERR

|

2-Critical

|

[chars]

|

Error during bundle adjacency walk

|

mpls-te

|

LOG_STD_ACTION

|

MPLS_TE-4-CONFLICT_BIDIR_CFG

|

4-Warning

|

[chars]

|

Conflicting bidirectional association configuration

|

mpls-te

|

"Re-check tunnel configuration and make sure destination of tunnel" "is properly set and the bidirectional association is unique against" "all tunnels."

|

MPLS_TE-4-PCEP_REPORT_FAILED

|

4-Warning

|

LSP TID:[dec] LID:[dec] wasn't reported to the PCE server

|

-

|

-

|

-

|

MPLS_TE-4-PCEP_REQUEST_FAILED

|

4-Warning

|

Unable to request path for LSP TID:[dec] LID:[dec] from PCE server

|

-

|

-

|

-

|

PROCESS_CREATE_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PROCESS_KILL-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CF_REGISTER_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RF_REGISTER_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RF_UNREGISTER_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CLI_ADD_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DB_INIT_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MSG_MGR_INIT_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ISSU_INIT_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MAIN_INIT_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ENTRY_MOVE_FAILED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ITEM_SIZE_TOO_BIG-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

STATE_FAILURE-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SSO_UNSUPPORTED-3-MPLS_TE_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NULLMACH-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVSTATE-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVEVENT-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVTRANS-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NOEVENT-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NOPROCID-3-TENSRFSM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT-3-MPLS_TE_PCALC

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

PATH-3-MPLS_TE_PCALC

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

LSA-3-MPLS_TE_PCALC

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

MEM-2-MPLS_TE_PCALC

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

DUP_RRR_ID-2-MPLS_TE_PCALC

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

INVLD_RTR_ID-2-MPLS_TE_PCALC

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVLD_RTR_FRAGMENT-2-MPLS_TE_PCALC

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DUP_IP_ADDRESS-2-MPLS_TE_PCALC

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

CLEAR_COUNTERS-5-MPLS_TE_LM

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CONSISTENCY-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

LSP_BAD_SWITCHING_TYPE_REQUESTED-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP_BAD_GPID_REQUESTED-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP_BAD_ENCODING_TYPE_REQUESTED-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP_BAD_ENCODING_TYPE-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP_BAD_SWITCHING_TYPE-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP_BAD_GPID-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

GMPLS_UNSUPPORTED_RESOURCE-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVALID_LSP-3-MPLS_TE_LM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

AUTOTEMPLATE_HWIDB_DELETE-5-MPLS_TE_AUTOMESH

|

5-Notice

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

LOCK_DOUBLE-3-MPLS_TE_AUTO_TUN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LOCK_ZERO-3-MPLS_TE_AUTO_TUN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LOCK_COUNT-3-MPLS_TE_AUTO_TUN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

REMOVE_FAIL-4-MPLS_TE_AUTO_TUN

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NOMEM-2-MPLS_TE_EXT_FWDG

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

REG_FAIL-2-MPLS_TE_EXT_FWDG

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DEREG_FAIL-3-MPLS_TE_EXT_FWDG

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CBERR-3-MPLS_TE_EXT_FWDG

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

GENERIC-3-MPLS_TE_EXT_FWDG

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNKNOWN_EVENT-3-MPLS_TE_EXT_FWDG

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

BATCH_ERR-3-MPLS_TE_EXT_FWDG

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IF_FAIL-2-MPLS_TE_EXT_FWDG

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

BIND_FAIL-2-MPLS_TE_EXT_FWDG

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNEXPECTEDEVENT-3-MPLS_TE_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDQUEUE-3-MPLS_TE_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDTIMER-3-MPLS_TE_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDMESSAGE-3-MPLS_TE_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

NOMEMORY-2-MPLS_TE_SYS

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SIGNALLERINIT-3-MPLS_TE

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

TUNNELKILL-3-MPLS_TE

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CONSISTENCY-3-MPLS_TE

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

LSPREJECT-4-MPLS_TE

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LSP-5-MPLS_TE

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

TUN-5-MPLS_TE

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

FRR-5-MPLS_TE

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PHYSINTFCDOWN-3-MPLS_TE

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MFIERROR-3-MPLS_TE

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

BUNDLE_INSERT-2-MPLS_TE

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNSUPPORTED_LINK_TYPE-2-MPLS_TE

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

ADJ_WALK_ERR-2-MPLS_TE

|

2-Critical

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

MPLS_TP_MEM-3- NO_MEM

|

3-Error

|

Could not allocate memory for MPLS-TP context

|

Could not allocate memory for MPLS-TP context. This is an internal issue to MPLS-TP

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP_PROC-3- PROC_CREATE_FAIL

|

3-Error

|

[chars] [chars] [dec]

|

Could not create MPLS-TP process. This is an internal issue to MPLS-TP

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP_PROC-3- UNKNOWN_MESSAGE

|

3-Error

|

Received unknwon message:[dec]

|

An unknown message was posted to the MPLS-TP process. This is an internal issue to MPLS-TP

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP_PROC-3- UNKNOWN_EVENT

|

3-Error

|

Received unknown event: Major:[dec] Minor:[dec]

|

An unknown event was posted to the MPLS-TP queue. This is an internal issue to MPLS-TP.

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP_TIMER-3- UNKNOWN_TIMER_TYPE_EXPIRY

|

3-Error

|

Unknown timer type expired:[dec]

|

An unknown MPLS-TP timer type expired. This is an issue internal to MPLS-TP

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP_LSP_FSM-3- LSP_FSM_ERROR

|

3-Error

|

LSP FSM Error occurred. Received event:[chars] in state:[chars]

|

An erroneous event was received by the TP LSP. This is an error internal to MPLS-TP

|

mpls-tp

|

LOG_STD_ACTION

|

MPLS_TP-3-UPDOWN

|

3-Error

|

Tunnel-tp[dec] changed state to [chars]

|

The MPLS-TP tunnel-tp interface changed state.

|

-

|

"If the state change was unexpected confirm the configuration settings " "and those of other LSRs along the tunnel LSPs."

|

MPLS_TP-5-REDUNDANCY

|

5-Notice

|

Tunnel-tp[dec] switched to [chars] LSP as active

|

The MPLS-TP tunnel-tp interface has changed the LSP over which it data traffic is carried possibly due to a fault or administrative action or to restore traffic to the working-LSP after LSP recovery.

|

-

|

"If this change is unexpected examine LSP messages to determine " "if a fault or other failure has occurred or is this is due to " "a lockout condition or configuration change."

|

MPLS_TP-5-CONFIG_CHANGED

|

5-Notice

|

Tunnel-tp[dec] is [chars]

|

The configuration of the tunnel-tp interface has changed. This message is to notify the NMS of changes.

|

-

|

LOG_STD_ACTION

|

MPLS_TP-5-PSCPREEMPTION

|

5-Notice

|

Tunnel-tp[dec] PSC Event: [chars] preempted PSC State: [chars] new PSC State: [chars]

|

The indicated PSC event on the tuunel interface has preempted the indicated psc event which is of lower priority. This message is to notify the NMS of changes.

|

-

|

LOG_STD_ACTION

|

MPLS_PSC-5-TYPE_MISMATCH

|

5-Notice

|

Tunnel-tp[dec] type mismatch local-type: [chars] remote-type: [chars]

|

The local protection type on the indicated MPLS-TP tunnel interface mismatches with the remote protection type. Local and remote protection types are provided.

|

-

|

"Examine the local and remote protection types and configure the remote " "protection type to the local protection type."

|

MPLS_PSC-5-REVERT_MISMATCH

|

5-Notice

|

Tunnel-tp[dec] revertive behaviour mismatch: local is [chars] but remote is [chars]

|

The local revertive mode for the indicated MPLS-TP tunnel interface mismatches with the remote revertive mode. Local and remote revertive modes are provided.

|

-

|

"Examine the local and remote revertive modes and configure the remote " "revertive mode to the local revertive mode."

|

MPLS_TP_LINK-5-CONFIG_CHANGED

|

5-Notice

|

Link [dec] interface [chars] next-hop [chars] [chars]

|

The configuration of the MPLS-TP link has changed. This message is to notify the NMS of changes.

|

-

|

LOG_STD_ACTION

|

MPLS_TP_LSP-3-UPDOWN

|

3-Error

|

[chars] LSP [chars] is [chars][chars][chars]

|

The indicated MPLS-TP LSP has gone up or down. If the LSP went down the failure condition and the fault source information is provided.

|

-

|

"Examine the failure condition and source information to determine why " "the LSP went down."

|

MPLS_TP_LSP-5-LOCKOUT

|

5-Notice

|

[chars] LSP [chars] [chars] lockout state

|

The indicated LSP has entered or exited lockout state due to administrative action at one endpoint

|

-

|

LOG_STD_ACTION

|

MPLS_TP_LSP-5-CONFIG_CHANGED

|

5-Notice

|

LSP [chars] is [chars]

|

The configuration of the MPLS-TP midpoint LSP has changed. This message is to notify the NMS of changes.

|

-

|

LOG_STD_ACTION

|

MPLS_LABEL-5-CHANGED

|

5-Notice

|

[chars] min/max label: [dec]/[dec]

|

The MPLS label range has changed. This message is to notify the NMS of changes.

|

-

|

LOG_STD_ACTION

|

MPLS_TP_BWPOOL-3- BW_POOL_CHANGED

|

3-Error

|

Bandiwdth pool available to MPLS-TP has changed

|

Bandwidth pool available to MPLS-TP has changed. This is either due to the removal of a link or changing to the pool through CLI configuration

|

mpls-tp

|

LOG_STD_ACTION

|

LDPLIB-3-GENERAL

|

3-Error

|

[chars]

|

Record associated with a withdrawn label has timed out before receiving acknowledgements from all peers.

|

mpls-ldp

|

"This is an informational message. This will not " "have any operational impact. The system will ignore any subsequently " "received release messages associated with the label."

|

LDPLIB-3-INIT

|

3-Error

|

Cannot allocate LIB

|

The LIB revision number used to manage advertisement of labels to LDP peers overflowed. This will result in faulty label distribution to LDP peers. The system recovers by toggling dynamic label switching off and on which forces the revision number to be re-initialized.

|

mpls-ldp

|

"None required."

|

LDP-3-GENERAL

|

3-Error

|

[chars]

|

-

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-3-CONSISTENCY

|

3-Error

|

[chars]

|

-

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-5-INFO

|

5-Notice

|

[chars]

|

This is an informational message generated by the Label\n\ Distribution Protocol LDP implementation.

|

mpls-ldp

|

ACTION_LOOPING_LSP

|

LDP-3-PTCLREAD

|

3-Error

|

peer [chars] read failure

|

An error occurred while attempting to read a LDP PDU received\n\ from a peer.

|

mpls-ldp

|

ACTION_NEW_SESSION_TDP

|

LDP-5-IDENT

|

5-Notice

|

cannot set [chars][chars] LDP ident

|

-

|

mpls-ldp

|

"This is an informational message. As long as it needs to set\n\ its chassis LDP identifier the system will periodically\n\ attempt to do so until it succeeds. If this message occurs\n\ repeatedly copy it exactly as it appears and report it to\n\ your technical service representative."

|

LDP-3-SM

|

3-Error

|

unexpected event: peer [chars][chars] state=[chars] event=[chars][chars]

|

An operation on the state machine for a LDP peer failed.

|

mpls-ldp

|

ACTION_IGNORE_REST_OF_PIE_TDP

|

LDP-3-KA_NOMEMORY

|

3-Error

|

Can't alloc KA message

|

An attempt to allocate a buffer for Label Distribution Protocol\n\ LDP Keep Alive protocol message has failed.

|

mpls-ldp

|

"The system will continue by omitting transmission of the LDP\n\ Keep Alive Message. This may result in termination of one or more\n\ LDP sessions as the peers time out the sessions. If this\n\ message persists reduce other system activity if possible\n\ and call your technical service representative for\n\ assistance."

|

LDP-3-TAGATM_BAD_RANGE

|

3-Error

|

Interface [chars] Bad VPI/VCI range. Can't start a LDP session

|

The session parameters proposed by an LDP peer differ from those\n\ preferred by the platform. The differences are not sufficient to\n\ prevent the LDP session from being established but may have an\n\ impact on label distribution operation

|

mpls-ldp

|

"If the parameters identified relate to the optional path vector-based\n\ loop detection mechanism note that the IETF LDP specification\n\ recommends that when Loop Detection is enabled in a portion of a\n\ network it is recommended that all LSRs in that portion of the\n\ network be configured with Loop Detection enabled and with the\n\ same path vector limit. If the parameters identified relate\n\ to some other aspect of the LDP session and the message occurs\n\ repeatedly copy it exactly as it appears and report it to\n\ your technical service representative."

|

LDP-3-TAGATM_NOMEM

|

3-Error

|

Interface [chars] Resource failure. Can't start a LDP session

|

An attempt to allocate a buffer for Label Distribution Protocol\n\ LDP TAGATM VPI/VCI ranges has failed.

|

mpls-ldp

|

"The system will not be able to create a LDP session between\n\ the affected LDP peers. If this message persists reduce \n\ other system activity if possible and call your technical \n\ service representative for assistance."

|

LDP-5-ACL

|

5-Notice

|

mpls ldp advertise-labels has no effect for lc-atm

|

EXPLANATION_ACL_TDP

|

mpls-ldp

|

"No action is required."

|

LDP-5-ACL1

|

5-Notice

|

mpls ldp advertise-labels has no effect for lc-atm

|

EXPLANATION_ACL_TDP

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-4-PTCL

|

4-Warning

|

peer [chars] [chars]

|

A violation of the LDP protocol by a LDP peer has been detected.

|

mpls-ldp

|

ACTION_NEW_SESSION_TDP

|

LDP-4-ADV

|

4-Warning

|

Label advertisement mode DU/DoD mismatch with peer [chars] resolved to [chars].

|

-

|

mpls-ldp

|

ACTION_NEW_SESSION_TDP

|

LDP-5-CLEAR_CHKPT

|

5-Notice

|

Clear [chars] checkpoint state [chars] by [chars]

|

Checkpoint state for one or more LDP objects has been reset

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-3-ISYNC_CHKPT

|

3-Error

|

[chars]:: [chars] request failed [chars]

|

An unexpected condition happened while uncheckpointing

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-3-ISSU_XFORM

|

3-Error

|

ISSU [chars] transformation failed for msg type [dec][chars].

|

-

|

-

|

-

|

LDP-3-AUTOCFG

|

3-Error

|

Interface [chars] is in an unexpected autoconfig state 0x[hec] [chars] request.

|

An interface is in an unexpected LDP auto config state. This could\n\ impact the LDP session running on this interface

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-3-ISYNC

|

3-Error

|

[chars]

|

An unexpected error happened in LDP-IGP Synchronization operation.

|

mpls-ldp

|

ACTION_COPY_REPORT_TDP

|

LDP-5-NBRCHG

|

5-Notice

|

[chars] Neighbor [chars] is [chars][chars]

|

An LDP neighbor has either come up or gone down. The message\n\ describes the change for it.

|

mpls-ldp

|

"This informational message normally appears as routers and\n\ LDP neighbors go up or down. However unexpected neighbor loss\n\ might indicate high error rates or high packet loss in the\n\ network and should be investigated."

|

LDP-5-CLEAR_NBRS

|

5-Notice

|

Clear LDP neighbors [chars] by [chars]

|

One or more LDP neighbor sessions has been reset

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-5-GR

|

5-Notice

|

[chars]

|

An informational LDP notice was generated for a Graceful Restart event.

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-3-RECONNECT

|

3-Error

|

[chars]

|

An error occurred while parsing the incoming LDP Initialization message.\n\ The FT Reconnect Timer value received was greater than\n\ the locally-configured Forwarding State Holding Timer value.

|

mpls-ldp

|

"Reconfigure the Forwarding State Holding Timer value."

|

LDP-4-PWD

|

4-Warning

|

MD5 protection is required for peer [chars] no password configured

|

-

|

mpls-ldp

|

"This message indicates a misconfiguration on the router. If the\n\ user requires MD5 password protection for the LDP session configure\n\ a password for the LDP peer. If the user requires MD5 password\n\ protection for a subset of LDP neighbors but not for this specific\n\ LDP peer modify the LDP password configuration to exclude this LDP\n\ peer from the password required list. Otherwise if an LDP session\n\ should not exist disable MPLS to this neighbor."

|

LDP-5-SP

|

5-Notice

|

[chars]

|

An informational LDP notice was generated for a Session Protection event.

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-5-PWDCFG

|

5-Notice

|

Password configuration changed for [chars]

|

An informational LDP notice was generated to report password\n\ configuration change for a neighbor.

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-5-PWDRO

|

5-Notice

|

Password rolled over for [chars]

|

An informational LDP notice was generated to report lossless password\n\ change for a neighbor.

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-5-PWDKEYTRUNC

|

5-Notice

|

MD5 digest uses [dec] chars of longer [chars] keys for peer [chars]

|

-

|

mpls-ldp

|

"This message indicates a possible misconfiguration on the router.\n\ Ensure that you have configured your key chains correctly on each\n\ router. Your LDP session can be established if the MD5 key used by\n\ the specified LDP peer has been truncated by the same amount or is\n\ defined to be equal to the truncated key value on this router."

|

LDP-5-UNKNOWNCAP

|

5-Notice

|

Advertised Capability [chars] not supported by peer [chars]

|

This information message is returned by peer to assist in\n\ troubleshooting interop issues that may arise when a peer is\n\ not capable of supporting an advertised LDP capability

|

mpls-ldp

|

LOG_STD_NO_ACTION

|

LDP-4-CAPCHANGE

|

4-Warning

|

Reset of established LDP sessions required to propagate [chars]

|

A capability was installed/updated/uninstalled by an LDP client.\n\ LDP peers will not learn of the change until the LDP session has\n\ been reset.

|

mpls-ldp

|

"Reset LDP neighbor using the 'clear mpls ldp neighbor ...' command."

|

LDP-4-CAPCHANGE_DYNAMIC

|

4-Warning

|

Reset of established LDP session required to propagate [chars]\n change to peers that don't support Dynamic Announcement

|

A capability was installed/updated/uninstalled by an LDP client.\n\ LDP peers that don't support Dynamic Announcement will not learn\n\ of the changeuntil the LDP session has been reset.

|

mpls-ldp

|

"Use the 'show mpls ldp neighbor capability' command to determine\n\ which neighbors need to be reset. Reset LDP neighbor using the\n\ 'clear mpls ldp neighbor ...' command."

|

LDP-4-MAXMSGSIZE

|

4-Warning

|

Maximum implementation message size exceeded actual [dec] maximum [dec]

|

This is an informational message that appears when LDP receives\n\ a request to allocate memory resources for an LDP message with\n\ a size exceeding the current implemented maximum.

|

mpls-ldp

|

"No action is required unless a larger message size is deemed to be\n\ required to support a new application. In this case the actual\n\ application should be identified and component owners contacted\n\ to increase the implemented maximum message size."

|

LCON-3-CONSISTENCY

|

3-Error

|

[chars]

|

An action attempted by the Label Control process encountered\n\ an unexpected condition.

|

mpls-ldp

|

"The request will be ignored. If it repeatedly occurs\n\ copy the message exactly as it appears and report it to your\n\ technical service representative."

|

LCON-3-ALLOC

|

3-Error

|

Cannot alloc [chars]

|

An attempt to allocate a LDP data structure failed\n\ because of a low memory condition.

|

mpls-ldp

|

ACTION_STD_LOW_MEMORY_TAGCON

|

LCON-3-PROCESS

|

3-Error

|

process not created

|

An attempt to create the label distribution and control process\n\ failed. The probable cause is insufficient memory.

|

mpls-ldp

|

ACTION_STD_LOW_MEMORY_TAGCON

|

LCON-3-INIT

|

3-Error

|

process cannot initialize

|

The label distribution and control process failed to initialize\n\ itself. The probable cause is insufficient memory.

|

mpls-ldp

|

ACTION_STD_LOW_MEMORY_TAGCON

|

LCON-4-INIT_TAG_ALLOC

|

4-Warning

|

Failure to initialize label allocation pool [dec]

|

The system was unable to initialize the data structure used to support\n\ allocation of labels for label switching for the specified label pool.

|

mpls-ldp

|

-

|

LCON-5-SEND

|

5-Notice

|

cannot queue LDP [chars] message for [chars][chars]

|

-

|

mpls-ldp

|

"This is an informational message. Failure to queue a message for\n\ a peer should occur only when the LDP session with the peer no\n\ longer exists. The software should recover from this\n\ situation by discarding the LDP session and trying to\n\ establish a new one. If this message occurs repeatedly copy\n\ it exactly as it appears and report it to your technical\n\ service representative."

|

LCON-3-PEERSM

|

3-Error

|

LDP peer [chars][chars]: [chars]

|

An operation on the state machine for the label distribution and\n\ control process failed.

|

mpls-ldp

|

ACTION_COPY_REPORT_TAGCON

|

LCON-3-DEADADJ

|

3-Error

|

[chars] [chars]

|

An unexpected failure occurred while building a LDP protocol\n\ message for transmission to a LDP peer. It occurred when\n\ attempting to add a label binding or an address to the message.

|

mpls-ldp

|

ACTION_COPY_REPORT_TAGCON

|

LCON-3-RADIXTREE

|

3-Error

|

[chars]LIB walk failed [chars]

|

-

|

mpls-ldp

|

ACTION_COPY_REPORT_TAGCON

|

LCON-3-LDPID

|

3-Error

|

peer [chars] LDP Id/Addr mapping problem [chars]

|

EXPLANATION_ADDR_TBL_TAGCON

|

mpls-ldp

|

ACTION_TOGGLE_TAG_IP_TAGCON

|

LCON-3-DUP_ADDR_RCVD

|

3-Error

|

Duplicate Address [chars] advertised by peer [chars] is already bound to [chars]

|

EXPLANATION_ADDR_TBL_TAGCON

|

mpls-ldp

|

ACTION_TOGGLE_TAG_IP_TAGCON

|

LCON-3-DEFCASE_BINDING_PIE

|

3-Error

|

Unexpected blist_type [dec] for [chars] message from peer [chars]

|

A LDP protocol message received from a LDP peer contained an\n\ unexpected binding list type. The message will be be ignored.

|

mpls-ldp

|

ACTION_IGNORE_PIE_TAGCON

|

LCON-3-REGISTRY

|

3-Error

|

Unexpected [chars] for reg_invoke_[chars]

|

-

|

mpls-ldp

|

-

|

LCON-4-ADDR_PROC

|

4-Warning

|

Can't create lcon addr proc

|

-

|

mpls-ldp

|

"This is an informational message. As long as it needs the\n\ process the system will regularly attempt to create it. If\n\ this message occurs repeatedly copy it exactly as it appears\n\ and report it to your technical service representative."

|

LCON-4-ADDRQ

|

4-Warning

|

Can't alloc work item for [chars]

|

-

|

mpls-ldp

|

"This is an informational message. The system remembers that\n\ it needs to do this work and will regularly attempt to queue\n\ the necessary work item. If this message occurs repeatedly\n\ copy it exactly as it appears and report it to your technical\n\ service representative."

|

LCON-3-EVENTQ

|

3-Error

|

Can't alloc work item for [chars]

|

An operation on the LDP Directed Adjacency data structure\n\ failed.

|

mpls-ldp

|

ACTION_COPY_REPORT_TAGCON

|

LCON-3-LATREVNUMWRAP

|

3-Error

|

Label Local Address Table revision number wrapped

|

The revision number used to manage advertisement of interface\n\ addresses to LDP peers overflowed. This will result in faulty\n\ advertisement of interface addresses to LDP peers and\n\ faulty label switching on those peers.

|

mpls-ldp

|

"To restore proper interface address advertisement reboot the\n\ platform. Report this condition to your technical service\n\ representative."

|

LCON-3-LCLTAG_ALLOC

|

3-Error

|

Cannot allocate local label

|

-

|

mpls-ldp

|

"The number of labels available for allocation can be changed\n\ by the <CmdBold>mpls label range ...<NoCmdBold> configuration command.\n\ Consult with your technical service representative to determine\n\ whether you should use this command to increase the number of\n\ available labels."

|

LCON-3-LABEL_REGION

|

3-Error

|

Platform specified information for label region [chars] is invalid.

|

A platform service routine provides label region information about\n\ all label regions it supports. This error message is printed when\n\ the service routine does not specify its label region information\n\ correctly.

|

mpls-ldp

|

"Report this condition to your technical service representative."

|

LCON-4-CFGD_LBL_REGION

|

4-Warning

|

Adjusting configured label range to default range

|

The saved configuration has been ignored and the default label range\n\ is being used.

|

mpls-ldp

|

"Please reconfigure the label range to a valid range using <CmdBold>\n\ mpls label range ... <NoCmdBold> configuration command."

|

ICPM-3-ALLOC

|

3-Error

|

Cannot alloc [chars]

|

An attempt to allocate an ICPM data structure failed because\n\ of a low memory condition.

|

mpls-ldp

|

ACTION_STD_LOW_MEMORY_ICPM

|

GENERAL-3-LDPLIB

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT-3-LDPLIB

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

GENERAL-3-LDP

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

CONSISTENCY-3-LDP

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

INFO-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PATH_VEC-4-LDP

|

4-Warning

|

ERRMSG_LIMIT_SLOW*15

|

-

|

-

|

-

|

PTCLREAD-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IDENT-4-LDP

|

4-Warning

|

ERRMSG_LIMIT_SLOW*15

|

-

|

-

|

-

|

SM-3-LDP

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

KA_NOMEMORY-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

TAGATM_BAD_RANGE-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

TAGATM_NOMEM-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ACL-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ACL1-5-LDP

|

5-Notice

|

5*ERRMSG_LIMIT_SLOW

|

-

|

-

|

-

|

PTCL-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ADV-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CLEAR_CHKPT-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ISYNC_CHKPT-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ISSU_XFORM-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

AUTOCFG-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ISYNC-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NBRCHG-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CLEAR_NBRS-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

GR-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RECONNECT-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PWD-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SP-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PWDCFG-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PWDRO-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PWDKEYTRUNC-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNKNOWNCAP-5-LDP

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CAPCHANGE-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CAPCHANGE_DYNAMIC-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MAXMSGSIZE-4-LDP

|

4-Warning

|

ERRMSG_LIMIT_SLOW*15

|

-

|

-

|

-

|

CONSISTENCY-3-LCON

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

ALLOC-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PROCESS-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT_TAG_ALLOC-4-LCON

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SEND-5-LCON

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PEERSM-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DEADADJ-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RADIXTREE-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LDPID-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DUP_ADDR_RCVD-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DEFCASE_BINDING_PIE-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

REGISTRY-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ADDR_PROC-4-LCON

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ADDRQ-4-LCON

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

EVENTQ-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LATREVNUMWRAP-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LCLTAG_ALLOC-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LABEL_REGION-3-LCON

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CFGD_LBL_REGION-4-LCON

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SM_CREATE-2-LDP

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MALLOC-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SLAB_CREATE-2-LDP

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SLAB_ALLOC-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

STARTTHREAD-1-LDP

|

1-Alert

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

THREADEXIT-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

REGISTRATION_FAIL-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CLIENT-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SHUTDOWN_REQUEST_FAIL-6-LDP

|

6-Information

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DECONFIG_SHUTDOWN-6-LDP

|

6-Information

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RESTART_SHUTDOWN-4-LDP

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNKNOWN_SHUTDOWN-6-LDP

|

6-Information

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

REG_COMP-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SIGNAL-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

XIPC-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

TIMER-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

THREAD-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

NOTIFY_BUFFER-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SNMP_FILL-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CLNT_REG-7-LDP

|

7-Debug

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

API_BAD_ARGUMENTS-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

API_MSG-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

API_BAD_RESPONSE-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

API_FAILED-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_UNKNOWN_MSG-6-LDP

|

6-Information

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_RECV-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_DROP-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SYSMGR_SRV_QUERY-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

HA_TLV-2-LDP

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SDB_UPDATE-2-LDP

|

2-Critical

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNAWAKABLE-3-LDP

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UNEXPECTEDEVENT-3-LDP_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDTIMER-3-LDP_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDMESSAGE-3-LDP_SCHED

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

UNEXPECTEDMESSAGE-3-LDP_SCHED

|

3-Error

|

-

|

MPLS_LDP Service nabled

|

SRVNAME_LDP

|

SYSLOGDOC_NO_ACTION

|

UNEXPECTEDMESSAGE-3-LDP_SCHED

|

3-Error

|

-

|

MPLS_LDP Service Disabled

|

SRVNAME_LDP

|

SYSLOGDOC_NO_ACTION

|

ALLOC-3-ICPM

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MPLSOAM-3-XDR_COMM

|

3-Error

|

[chars]:0x[hec] 0x[hec]

|

XDR Comm module - Unexpected RP/LC XDR condition encountered in MPLS OAM software. This may result in MPLS OAM FIB sub-blocks becoming out of synchronization between RP and LC. This should not affect overall system.

|

mpls-oam

|

LOG_STD_ACTION

|

MPLSOAM-3-WALK_CONSUMED

|

3-Error

|

[chars]

|

FWD RPLC Module - Walk packet unexpectedly consumed in MPLS OAM software. This should not affect overall system performance.

|

mpls-oam

|

LOG_STD_ACTION

|

LSPV-3-COMM_UNKNOWN_RC

|

3-Error

|

Unexpected oce return code

|

Comm module - unexpected oce return code encountered

|

mpls-oam

|

LOG_STD_ACTION

|

LSPV-3-TP_ECHO_REQUEST

|

3-Error

|

MPLS-TP Echo request unsupported

|

MPLS-TP echo request was received. Ignoring as MPLS-TP is not supported on this platform

|

mpls-oam

|

LOG_STD_ACTION

|

MPLSOAM-3-UNAUTH_PROXY_REQ

|

3-Error

|

Unauthorized proxy request - dropping packet

|

MPLS-OAM proxy echo request was received. It was unauthorized and hence dropped.

|

mpls-oam

|

LOG_STD_ACTION

|

MPLSOAM-3-XDR_COMM

|

3-Error

|

[chars]:0x[hec] 0x[hec]

|

XDR Comm module - Unexpected RP/LC XDR condition encountered in MPLS OAM software. This may result in MPLS OAM FIB sub-blocks becoming out of synchronization between RP and LC. This should not affect overall system.

|

mpls-oam

|

LOG_STD_ACTION

|

MPLSOAM-3-WALK_CONSUMED

|

3-Error

|

[chars]

|

FWD RPLC Module - Walk packet unexpectedly consumed in MPLS OAM software. This should not affect overall system performance.

|

mpls-oam

|

LOG_STD_ACTION

|

LSPV-3-COMM_UNKNOWN_RC

|

3-Error

|

Unexpected oce return code

|

Comm module - unexpected oce return code encountered

|

mpls-oam

|

LOG_STD_ACTION

|

LSPV-3-TP_ECHO_REQUEST

|

3-Error

|

MPLS-TP Echo request unsupported

|

MPLS-TP echo request was received. Ignoring as MPLS-TP is not supported on this platform

|

mpls-oam

|

LOG_STD_ACTION

|

MPLSOAM-3-UNAUTH_PROXY_REQ

|

3-Error

|

Unauthorized proxy request - dropping packet

|

MPLS-OAM proxy echo request was received. It was unauthorized and hence dropped.

|

mpls-oam

|

LOG_STD_ACTION

|

XDR_COMM-3-MPLSOAM

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

COMM_UNKNOWN_RC-3-LSPV

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

COMM_UNKNOWN_RC-3-LSPV

|

3-Error

|

-

|

MPLS_LSPV Service nabled

|

SRVNAME_MPLS_OAM

|

SYSLOGDOC_NO_ACTION

|

COMM_UNKNOWN_RC-3-LSPV

|

3-Error

|

-

|

MPLS_LSPV Service Disabled

|

SRVNAME_MPLS_OAM

|

SYSLOGDOC_NO_ACTION

|

COMM_UNKNOWN_RC-3-LSPV

|

3-Error

|

-

|

MPLS OAM Daemon Initialization failed. [chars] explains the reason for the failure.

|

SYSLOGDOC_NO_DDTS

|

SYSLOGDOC_NO_ACTION

|

COMM_UNKNOWN_RC-3-LSPV

|

3-Error

|

-

|

-

|

-

|

-

|

DEAD-4-SCARLET

|

4-Warning

|

* Interface [chars]: I knew without asking she was into the blues

|

-

|

-

|

-

|

DEAD-4-SCARLET

|

4-Warning

|

-

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt \static message_stats * fac ## _ ## name ## _stat_redir_ptr

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt

|

-

|

-

|

-

|

CFC_SRV6-3-DISPATCH_OCE

|

3-Error

|

Failed to [chars] SRv6 dispath oce [chars][chars]

|

-

|

-

|

-

|

CFC_SRV6-3-END_OCE

|

3-Error

|

Failed to [chars] SRv6 end oce [chars][chars]

|

An internal software error occurred.

|

CFC_SRV6_MSG_DDTS_COMP

|

LOG_STD_ACTION

|

SR-5-SR_POLICY_UPDOWN

|

5-Notice

|

POLICY [chars] [chars]

|

A policy has either come up or gone down.The message describes the change for it.

|

sr

|

" This informational message normally appears as a policy go up or down"

|

SR-5-SR_POLICY_UPDOWN

|

5-Notice

|

POLICY [chars] [chars]

|

A policy has either come up or gone down.The message describes the change for it.

|

sr-policy-mgr

|

" This informational message normally appears as a policy go up or down"

|

SR-3-SR_POLICY_UNLOCK

|

3-Error

|

Try to decrease zero refcount for policy %p

|

Attempt to decrease the refcount of policy when it is already zero.

|

sr-policy-mgr

|

LOG_STD_ACTION

|

OIRLIB-4-NOTRACE

|

4-Warning

|

OIR-LIB trace initialization failed[dec]

|

-

|

-

|

-

|

XMCP-4-CLIENT_ERR_RSP

|

4-Warning

|

Received error response [dec] [chars] from client [chars]/[chars]

|

-

|

-

|

-

|

XMCP-4-CLIENT_DENIED

|

4-Warning

|

Client [chars]/[chars] denied: [chars]

|

An external XMCP client connection was denied. This may be due to a valid configuration reason for example <CmdBold>max-clients<NoCmdBold> or an <CmdBold>allow-list<NoCmdBold> or it may indicate that a protection mechanism has been triggered - for example an authentication failure or DOS attack prevention

|

-

|

"Check that this is caused by configuration. If not " "and if the frequency of this message suggests that " "this may be malicious - contant your TAC security " "support immediately"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

Client [chars]/[chars] is [chars]: [chars]

|

An XMCP client connected or disconnected.

|

-

|

LOG_STD_NOACTION

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An error occurred during initialization

|

SISF_COMP_NAME

|

LOG_STD_ACTION

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An internal software error occurred.

|

SISF_COMP_NAME

|

LOG_STD_ACTION

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

A PSS operation was performed

|

SISF_COMP_NAME

|

"This is an informationnal message"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An entry was created in the binding table

|

SISF_COMP_NAME

|

"This is an informationnal message"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An entry was created in the binding table

|

SISF_COMP_NAME

|

"This is an informationnal message"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An entry was changed in the binding table

|

SISF_COMP_NAME

|

"This is an informationnal message"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

Reached 80% of maximum # addresses for the target

|

SISF_COMP_NAME

|

"A client is approaching red zone and might soon \n\ be blocked. The maximum value configured may be too low \n\ and you should consider increasing it. Or some of this client addresses are \n\ stale and you could clear them"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

An attempt to install an entry in the IPv6 binding table was blocked. This can be due to a conflicting entry or maximum number of entries reached

|

SISF_COMP_NAME

|

"If the maximum table size is reached consider increasing it.\n\ If a conflicting entry already exist this maybe an attempt \n\ to steal address ownership. You should investigate which host\n\ is connected on the interface and wether it should be disconnected"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

A duplicate IP address has been detected IP theft and blocked This can be due to a configuration error on end-device an intentional IP theft or an IP movind too quickly

|

sisf

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

A duplicate MAC address has been detected MAC theft and blocked This can be due to a configuration error on end-device an intentional MAC theft or MAC moving too quickly

|

SISF_COMP_NAME

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

A duplicate MAC and IP address has been detected MAC_AND_IP theft and blocked This can be due to a configuration error on end-device an intentional MAC_AND_IP theft or MAC moving too quickly

|

SISF_COMP_NAME

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

XMCP-5-CLIENT_CHANGE

|

5-Notice

|

-

|

-

|

-

|

-

|

-

|

5-Notice

|

0

|

-

|

-

|

-

|

-

|

5-Notice

|

-

|

A data packet notification has been received because a snooping policy with the data glean option is configured and the Source address of the packet is not currently in the Binding Table.

|

SISF_COMP_NAME

|

-

|

-

|

5-Notice

|

-

|

-

|

ipv6

|

"A low rate of vetoed resolutions is not serious. \n\ If there is a high rate of vetos this might suggest that \n\ the link is under attack. Investigate the source of the \n\ packets driving these resolution requests"

|

SISF-3-INTERNAL

|

3-Error

|

Internal error [chars]

|

An internal software error occurred.

|

sisf

|

LOG_STD_ACTION

|

SISF-6-ENTRY_CREATED

|

6-Information

|

Entry created [chars]

|

An entry was created in the binding table

|

sisf

|

"This is an informationnal message"

|

SISF-6-ENTRY_DELETED

|

6-Information

|

Entry deleted [chars]

|

An entry was created in the binding table

|

sisf

|

"This is an informationnal message"

|

SISF-6-ENTRY_CHANGED

|

6-Information

|

Entry changed [chars]

|

An entry was changed in the binding table

|

sisf

|

"This is an informationnal message"

|

SISF-6-ENTRY_MAX_ORANGE

|

6-Information

|

Reaching 80%% of max adr allowed per [chars]

|

Reached 80% of maximum # addresses for the target

|

sisf

|

"A client is approaching red zone and might soon \n\ be blocked. The maximum value configured may be too low \n\ and you should consider increasing it. Or some of this client addresses are \n\ stale and you could clear them"

|

SISF-4-ENTRY_BLOCKED

|

4-Warning

|

Entry blocked [chars]

|

An attempt to install an entry in the IPv6 binding table was blocked. This can be due to a conflicting entry or maximum number of entries reached

|

sisf

|

"If the maximum table size is reached consider increasing it.\n\ If a conflicting entry already exist this maybe an attempt \n\ to steal address ownership. You should investigate which host\n\ is connected on the interface and wether it should be disconnected"

|

SISF-4-IP_THEFT

|

4-Warning

|

IP Theft [chars]

|

A duplicate IP address has been detected IP theft and blocked This can be due to a configuration error on end-device an intentional IP theft or an IP movind too quickly

|

sisf

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

SISF-4-MAC_THEFT

|

4-Warning

|

MAC Theft [chars]

|

A duplicate MAC address has been detected MAC theft and blocked This can be due to a configuration error on end-device an intentional MAC theft or MAC moving too quickly

|

sisf

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

SISF-4-MAC_AND_IP_THEFT

|

4-Warning

|

MAC_AND_IP Theft [chars]

|

A duplicate MAC and IP address has been detected MAC_AND_IP theft and blocked This can be due to a configuration error on end-device an intentional MAC_AND_IP theft or MAC moving too quickly

|

sisf

|

"If the existing entry is REACHABLE in the binding table and it moved to a new port \n\ consider reducing the REACHABLE timer \n\ otherwise it is either an attack or a configuration issue that must be resolved"

|

SISF-4-PAK_DROP

|

4-Warning

|

Message dropped [chars]

|

-

|

-

|

-

|

SISF-4-PAK_DROP

|

4-Warning

|

Message dropped [chars]

|

A message was dropped because one of the IPv6 first-hop \n\ security features said so

|

sisf

|

"Look at the reason. It can either be a valid drop and the \n\ could go up to disconnect the host attached to the interface \n\ or the policy configured on this interface is too severed \n\ and should be amended"

|

SISF-4-DATA_GLEAN_NOTIF_RECEIVED

|

4-Warning

|

No binding for [chars]

|

A data packet notification has been received because a snooping policy with the data glean option is configured and the Source address of the packet is not currently in the Binding Table.

|

sisf

|

-

|

SISF-4-RESOLUTION_VETO

|

4-Warning

|

Resolution vetoed [chars]

|

-

|

ipv6

|

"A low rate of vetoed resolutions is not serious. \n\ If there is a high rate of vetos this might suggest that \n\ the link is under attack. Investigate the source of the \n\ packets driving these resolution requests"

|

SISF_TRACKING_HA-4-ENTRY_OUT_OF_SYNC

|

4-Warning

|

Host mac-address [enet] ip-address [inet] interface [chars]

|

An inconsistency has been detected in the IP device tracking table for this host between active and standby

|

ipv6

|

LOG_STD_NO_ACTION

|

SISF_ISSU-2-INIT

|

2-Critical

|

Sisf ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The Sisf ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

ipv6

|

LOG_STD_ACTION

|

SISF_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

Sisf ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The Sisf ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the Sisf state between the active device and the standby device is not identical.

|

ipv6

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

SISF_ISSU-3-MSG_NOT_OK

|

3-Error

|

Sisf ISSU client 'Message Type [dec]' is not compatible

|

The Sisf ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

ipv6

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

SISF_ISSU-3-MSG_SIZE

|

3-Error

|

Sisf ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The Sisf ISSU client failed to calculate the MTU for the specified message. The Sisf ISSU client is not able to send the message to the standby device.

|

ipv6

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

SISF_ISSU-3-INVALID_SESSION

|

3-Error

|

Sisf ISSU client does not have a valid registered session.

|

The Sisf ISSU client does not have a valid registered session.

|

ipv6

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

SISF_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

Sisf ISSU client failed to register session information. Error: [dec] [chars]

|

The Sisf ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

ipv6

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

SISF_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

Sisf ISSU client failed to unregister session information. Error: [dec] [chars]

|

The Sisf ISSU client failed to unregister session information.

|

ipv6

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

SISF_ISSU-2-SESSION_NEGO

|

2-Critical

|

Sisf ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The Sisf ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

ipv6

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

SISF_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

Sisf ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The Sisf ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

ipv6

|

"show logging and show checkpoint client"

|

SISF_ISSU-2-GET_BUFFER

|

2-Critical

|

Sisf ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The Sisf ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

ipv6

|

"show logging and show checkpoint client"

|

SISF_ISSU-3-CAP_NOT_COMPATIBLE

|

3-Error

|

Sisf ISSU client capability exchange result incompatible.

|

The Sisf ISSU client capability exchange have negotiated as incompatible with the peer.

|

ipv6

|

"show issu negotiated capability <Session_ID>"

|

SISF_ISSU-3-CAP_INVALID_SIZE

|

3-Error

|

SISF ISSU client capability list is empty.

|

The SISF ISSU client capability exchange list size is invalid.

|

ipv6

|

"show issu capability entires <Client_ID>"

|

CALL_HOME-3-HTTP_REQUEST_FAILED

|

3-Error

|

Failure to send HTTP request to: [chars] ERR [dec] : [chars]

|

-

|

-

|

-

|

CALL_HOME-5-SL_MESSAGE_FAILED

|

5-Notice

|

Fail to send out Smart Licensing message to: [chars] ERR [dec] : [chars]

|

-

|

-

|

-

|

CALL_HOME-5-HTTPS_NOT_SUPPORTED

|

5-Notice

|

This image version does not support HTTPS

|

This image does not support secure HTTP although user configures https url

|

call-home

|

"Please upgrade your system image to a crypto image which supports" "secure http."

|

CALL_HOME-4-HTTP_ADDRESS_NOT_SUPPORTED

|

4-Warning

|

Http will be or has been disabled on Smart Call Home Server please change the address [chars] to https address for profile [chars]. Otherwise call-home will fail to send messages

|

Http will be or has benn disabled on Smart Call Home Server call-home will fail to send message to the http destination

|

call-home

|

"Please change the http address to https address."

|

CALL_HOME-3-SMTP_SEND_FAILED

|

3-Error

|

Unable to send notification using all SMTP servers ERR [dec] [chars]

|

-

|

-

|

-

|

CALL_HOME-3-CLI_CMD_RUN_FAILED

|

3-Error

|

No VTY connection available to run CLI command for event notification message ERR [dec] [chars]

|

-

|

-

|

-

|

CALL_HOME-3-MESSAGE_SIZE_OVER_LIMIT

|

3-Error

|

XML message size over limit failed to send call-home message. configured message size limit [dec] is less than current message

|

Unable to create message because configured message size limit is smaller than current message minimum length required.

|

call-home

|

"Please re-config the destination message-size-limit."

|

CALL_HOME-4-MESSAGE_IS_TRUNCATED

|

4-Warning

|

message size over limit call-home message is truncated. configured message size limit [dec] is less than current message

|

call-home message is truncated because configured message size limit is smaller than current message total length required.

|

call-home

|

"Please re-config the destination message-size-limit."

|

CALL_HOME-3-REQUEST_MESSAGE_FAILED

|

3-Error

|

call-home request message failed to send ERR [dec] [chars]

|

-

|

-

|

-

|

CALL_HOME-6-REQUEST_MESSAGE_SUCCEEDED

|

6-Information

|

call-home request message succeeded

|

call-home request message was sent successfully.

|

call-home

|

"No action is needed. This is informational message."

|

CALL_HOME-3-ONDEMAND_MESSAGE_FAILED

|

3-Error

|

The call-home on-demand message failed to send for [chars][chars]s

|

The call-home on-demand message failed.

|

call-home

|

"Reconfigure call-home to send call-home on-demand messages."

|

CALL_HOME-6-DS_UPDATE_SUCCESS

|

6-Information

|

call-home diagnostic-signature successfully did [chars] download [dec] new diagnostic-signatures will be added

|

call-home diagnostic-signature downloaded successfully.

|

call-home

|

"No action is required."

|

CALL_HOME-3-DS_UPDATE_FAIL

|

3-Error

|

The call-home diagnostic-signature failed to update.

|

The call-home diagnostic-signature failed to update.

|

call-home

|

"Please check the \"show call-home diagnostic-signature failure\" " "command for details."

|

CALL_HOME-6-DS_UNDECLARED_VARS

|

6-Information

|

There're undeclared variables referenced in DS [chars] please use \show call-home diagnostic-signature <ds-id> variables\ to check it. If they're environment variables please configure them to make DS work as expected.

|

call-home DS file has undeclared variables.It will not work until users configure it.

|

call-home

|

"Please check undeclared variables in the DS."

|

CALL_HOME-6-DS_PROFILE_HTTP_NOT_SET

|

6-Information

|

The Email transport method is currently selected for the Smart Call Home service. To download the Diagnostic Signature from the Smart Call Home Server the HTTP transport method must be enabled and a destination HTTP URL must be configured in the [chars] profile.

|

The call-home diagnostic-signature update will not start because the HTTP transport method is disabled or the URL destination is not configured in the diagnostic-signature profile.

|

call-home

|

"This message is informational only."

|

CALL_HOME-6-DS_REMEDIATION_ACTION

|

6-Information

|

The call-home diagnostic-signature [chars] action was performed. Device status such as configuration or line card status may be affected.

|

The call-home diagnostic-signature remediation actions were performed

|

call-home

|

"No action is required."

|

CALL_HOME-3-CREATE_EVENT_FAILED

|

3-Error

|

Failed to create [chars] event for profile [chars]

|

The call-home event creation failed.

|

call-home

|

"Unsubscribe and then subscribe again to that alert group for " "the specified profile."

|

CALL_HOME-3-DS_DIR_CREATE_FAIL

|

3-Error

|

Failed to create diagnostic-signature directory [chars] fail reason: [chars].

|

The diagnostic-signature directory creation failed.

|

call-home

|

"Please check the disk/flash status first and then create the " "diagnostic-signature directory by yourself."

|

CALL_HOME-5-DS_ACTION_MSG

|

5-Notice

|

Notification message from diagnostic-signature file [chars]: [chars]

|

Notification message from call-home diagnostic-signature because the message action defined in it was performed.

|

call-home

|

"No action is required."

|

CALL_HOME-6-SCH_REGISTRATION_IN_PROGRESS

|

6-Information

|

Device registration with Smart Call HomeSCH is in progress.

|

SCH device registration is in progress after a Smart licensing registration message was received. Call-home will poll SCH server for the registration result.

|

call-home

|

"No action is required."

|

CALL_HOME-6-UPDATE_SCH_REGISTRATION_STATUS

|

6-Information

|

Device SCH registration result: [chars]. The result has no impact on Smart Licensing registration. You can check Smart Licensing registration status by executing command \show license summary\.

|

Call-home retrieved and printed out the registration result from SCH server.

|

call-home

|

"No action is required."

|

CALL_HOME-3-FAIL_TO_RETRIEVE_SCH_STATUS

|

3-Error

|

Fail to retrieve device registration result. Please check SCH registration status with \call-home request registration-info\ under EXEC mode.

|

Fail to retrieve device registration result. Call-home will abort polling progress.

|

call-home

|

"Please check SCH registration status with \"call-home request " "registration-info\" under EXEC mode."

|

CALL_HOME-6-CALL_HOME_ENABLED

|

6-Information

|

Call-home is enabled by Smart Agent for Licensing.

|

Call-home is enabled by Smart Agent for Licensing.

|

call-home

|

"No action is required."

|

CALL_HOME-3-CALL_HOME_FAILED_TO_ENABLE

|

3-Error

|

Failed to enable call-home from Smart Agent for Licensing: [chars]

|

Failed to enable call-home from Smart Agent for Licensing. Call-home and Smart Licensing could not work properly.

|

call-home

|

"Please enable call-home manually according to the error string."

|

BFDFSM-3-NULLMACH

|

3-Error

|

Invalid machine pointer 0x%X

|

state machine invalid pointer

|

bfd

|

LOG_STD_ACTION

|

BFDFSM-3-INVSTATE

|

3-Error

|

Invalid current state 0x%X

|

state machine invalid state

|

bfd

|

LOG_STD_ACTION

|

BFDFSM-3-INVEVENT

|

3-Error

|

Invalid event_id 0x%X

|

state machine invalid event

|

bfd

|

LOG_STD_ACTION

|

BFDFSM-3-INVTRANS

|

3-Error

|

obj: [0x%08X] event_id: [0x%08X] er_p: [0x%08X] arg: [0x%08X] session state [chars] -> [chars]

|

state machine invalid transition

|

bfd

|

LOG_STD_ACTION

|

BFDFSM-3-NOEVENT

|

3-Error

|

Unable to apply event 0x%08X

|

state machine transition failure

|

bfd

|

LOG_STD_ACTION

|

BFDFSM-6-BFD_SESS_DOWN

|

6-Information

|

BFD-SYSLOG: BFD session [chars] is going Down Reason: [chars]

|

bfd session down

|

bfd

|

LOG_STD_NO_ACTION

|

BFDFSM-6-BFD_SESS_UP

|

6-Information

|

BFD-SYSLOG: BFD session [chars] is going UP

|

bfd session Up

|

bfd

|

LOG_STD_NO_ACTION

|

BFD_CFG-3-MALLOC_CFG

|

3-Error

|

Malloc failure [chars] [chars]

|

malloc failure

|

bfd

|

LOG_STD_ACTION

|

BFD_CFG-3-MALLOC

|

3-Error

|

Malloc failure [chars]

|

malloc failure

|

bfd

|

LOG_STD_ACTION

|

BFD_CFG-3-WAVL_INSERT_FAIL

|

3-Error

|

Wavl insert failed [chars] [chars]

|

wavl insert failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_CFG-3-WAVL_DELETE

|

3-Error

|

Wavl delete failed for %p

|

wavl delete failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_CFG-3-WAVL_INIT_FAIL

|

3-Error

|

Failed initializing wavl tree

|

wavl_init failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_MPLS-3-CFC_REG_FAIL

|

3-Error

|

CFC registration failed rc [dec]

|

CFC registration failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_MPLS-3-CFC_UNREG_FAIL

|

3-Error

|

CFC unregistration failed rc [dec]

|

CFC unregistration failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_MPLS-3-TP_LSP

|

3-Error

|

Session not created for intf [chars]/lsp [dec]. In-label [dec] in use for intf [chars]/lsp [dec]

|

BFD session mismatch.

|

bfd

|

LOG_STD_ACTION

|

BFD_MAP-3-MALLOC_MAP

|

3-Error

|

Malloc failure [chars] [chars]

|

malloc failure

|

bfd

|

LOG_STD_ACTION

|

BFD_MAP-3-MALLOC

|

3-Error

|

Malloc failure [chars]

|

malloc failure

|

bfd

|

LOG_STD_ACTION

|

BFD_MAP-3-WAVL_INSERT_FAIL

|

3-Error

|

Wavl insert failed [chars] [chars]

|

wavl insert failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_MAP-3-WAVL_DELETE

|

3-Error

|

Wavl delete failed for %p

|

wavl delete failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_MAP-3-WAVL_INIT_FAIL

|

3-Error

|

Failed initializing wavl tree

|

wavl_init failed.

|

bfd

|

LOG_STD_ACTION

|

BFD-3-INVVER

|

3-Error

|

Invalid version type

|

invalid version type

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOKADIS_TICK

|

3-Error

|

Failed to get kadis timer tick to start kadis timer.

|

kadis failed to get timer tick

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOKADIS

|

3-Error

|

Failed to start Kadis. Status [dec]

|

kadis failed to start

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOPPPROC

|

3-Error

|

Failed to create BFD PP Process

|

pseudo-preemptive process failed to start

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOBOOLEAN

|

3-Error

|

Failed to create watched boolean

|

could not create watched boolean

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOIOUPROC

|

3-Error

|

Failed to create BFD IOU Process

|

IOU process failed to start

|

bfd

|

LOG_STD_ACTION

|

BFD-3-CHUNK

|

3-Error

|

Chunk malloc failure - [chars] - 0x%X

|

chunk malloc failure

|

bfd

|

LOG_STD_ACTION

|

BFD-3-CHUNK_DESTROY

|

3-Error

|

Unable to destroy [chars] [chars]

|

chunk destroy failure

|

bfd

|

LOG_STD_ACTION

|

BFD-3-INVQELEM

|

3-Error

|

Invalid queue element - [chars]

|

invalid queue element

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NOCLIENT

|

3-Error

|

Client not found

|

client does not exist in client list

|

bfd

|

LOG_STD_ACTION

|

BFD-3-PACKET

|

3-Error

|

bfd_pak_coalesce - [chars] failed

|

could not obtain or coalesce packet buffer

|

bfd

|

LOG_STD_ACTION

|

BFD-3-BUFPOOL

|

3-Error

|

Creation of BFD Private Buffer Pool failed

|

could not create private buffer pool

|

bfd

|

LOG_STD_ACTION

|

BFD-3-ILL_IF

|

3-Error

|

Illegal interface [dec][chars]

|

interface number is out of range for platform

|

bfd

|

LOG_STD_ACTION

|

BFD-3-IF_IN_USE

|

3-Error

|

Interface [chars][dec] already in use

|

interface number is already in use

|

bfd

|

LOG_STD_ACTION

|

BFD-3-NO_TYPE

|

3-Error

|

Neighbor address type not specified as ADDR_IP[dec] [dec]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_IPV4

|

3-Error

|

Failed inserting node for neighbor [inet] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_IPV6

|

3-Error

|

Failed inserting node for neighbor %39P to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_MPLS_PW

|

3-Error

|

Failed inserting node for neighbor [inet] : vcid [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_MPLS_TP_LSP

|

3-Error

|

Failed inserting node for LSP [chars] [chars] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_MPLS_TE_GAL_LSP

|

3-Error

|

Failed inserting node for LSP [chars] [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_MPLS_TE_SR_LSP

|

3-Error

|

Failed inserting node for LSP [chars] [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INSERT_FAIL_POCH_IPV4

|

3-Error

|

Failed inserting node for neighbor [inet] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_IPV4

|

3-Error

|

Failed deleting node for neighbor [inet] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_IPV6

|

3-Error

|

Failed deleting node for neighbor %39P to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_MPLS_PW

|

3-Error

|

Failed deleting node for neighbor [inet] : vcid [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_MPLS_TP_LSP

|

3-Error

|

Failed deleting node for LSP [chars] [chars] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_MPLS_TE_GAL_LSP

|

3-Error

|

Failed deleting node for LSP [chars] [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_MPLS_TE_SR_LSP

|

3-Error

|

Failed deleting node for LSP [chars] [dec] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_DELETE_FAIL_POCH_IPV4

|

3-Error

|

Failed deleting node for neighbor [inet] to wavl tree thread [dec] [chars]

|

-

|

-

|

-

|

BFD-3-WAVL_INIT_FAIL

|

3-Error

|

Failed initializing wavl tree.

|

wavl_init failed.

|

bfd

|

LOG_STD_ACTION

|

BFD-3-WAVL_TREE

|

3-Error

|

Failed to malloc space for wavl tree.

|

wavl tree malloc failed.

|

bfd

|

LOG_STD_ACTION

|

BFD-6-MAX_SESSION

|

6-Information

|

Maximum session creation limit [dec] for [chars] sessions reached.

|

Max. sessions created

|

bfd

|

LOG_STD_ACTION

|

BFD-6-MAX_DESCR

|

6-Information

|

BFD discrminators exhausted. No more sessions can be created.

|

Max. discriminators assigned

|

bfd

|

LOG_STD_ACTION

|

BFD-6-TX_ON_STANDBY

|

6-Information

|

BFD transmit detected on standby

|

BFD packet transmission on standby

|

bfd

|

LOG_STD_ACTION

|

BFD-6-TIMER_NOT_SUPP

|

6-Information

|

BFD timer value on interface [chars] is below the supported value of [dec] ms

|

Fast timers not supported on slow interface

|

bfd

|

LOG_STD_ACTION

|

-

|

6-Information

|

authentication packet received on sessions with invalid config

|

authentication only supported for multihop BFD sessions

|

bfd

|

LOG_STD_ACTION

|

-

|

6-Information

|

packet received failed authentication

|

packet authentication failed

|

bfd

|

LOG_STD_ACTION

|

-

|

6-Information

|

Could not allocate valid session handle

|

session handle not allocated

|

bfd

|

LOG_STD_ACTION

|

BFD-6-TIMERS_NOT_SUPPORTED

|

6-Information

|

BFD timer value Tx: [dec] and Rx: [dec] are not supported for software sessions

|

Timers not supported for software sessions

|

bfd

|

LOG_STD_ACTION

|

BFD-6-BFD_SESS_CREATED

|

6-Information

|

BFD-SYSLOG: bfd_session_created neigh [chars] proc:[chars] idb:[chars] handle:[dec] [chars]

|

bfd session created

|

bfd

|

LOG_STD_NO_ACTION

|

BFD-6-BFD_SESS_DESTROYED

|

6-Information

|

BFD-SYSLOG: bfd_session_destroyed [chars] neigh proc:[chars] handle:[dec] [chars]

|

bfd session destroyed

|

bfd

|

LOG_STD_NO_ACTION

|

BFD-6-BFD_IF_CONFIGURE

|

6-Information

|

BFD-SYSLOG: bfd config apply idb:[chars]

|

bfd config change

|

bfd

|

LOG_STD_NO_ACTION

|

BFD-6-BFD_SESS_GET_LD

|

6-Information

|

BFD-SYSLOG: bfd session get local discriminator [chars] neigh proc:[chars] handle:[dec] node: [chars]

|

Get bfd session local discriminator

|

bfd

|

LOG_STD_NO_ACTION

|

BFD-6-BFD_VRRPV3_SW_SESS_INVALID

|

6-Information

|

BFD-SYSLOG: ABORT: BFD session for VRRPv3 client on interface: [chars] NOT supported in software handle:[dec] adjacency: [chars] node: [chars]

|

bfd vrrpv3 sofware session offloading NOT supported

|

bfd

|

LOG_STD_NO_ACTION

|

BFD_DAMP-5-ZERODELAY

|

5-Notice

|

Dampening reuse timer is updated with 0 delay time

|

Inconsistency of dampening reuse timer wheel

|

bfd

|

LOG_STD_NO_ACTION

|

BFD_TEST-3-BAD_TYPE

|

3-Error

|

Invalid session type [dec]

|

invalid session type

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-BAD_ADDR_TYPE

|

3-Error

|

Invalid address type [dec]

|

invalid address type

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_INSERT_FAIL_IPV6

|

3-Error

|

Failed inserting neighbor address %30P to wavl tree thread [dec]

|

wavl insert failed for ipv6.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_INSERT_FAIL_IPV4

|

3-Error

|

Failed inserting neighbor address %30i to wavl tree thread [dec]

|

wavl insert failed for ipv4.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_INSERT_FAIL_PW

|

3-Error

|

Failed inserting neighbor address %30i and vcid %lu to wavl tree thread [dec]

|

wavl insert failed for pw.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_WALK_FAIL

|

3-Error

|

wavl_walk failed while walking wavl tree thread [dec] interface [dec]

|

wavl walk of a thread failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_INIT_FAIL

|

3-Error

|

Failed initializing wavl tree.

|

wavl_init failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-WAVL_TREE

|

3-Error

|

Failed to malloc space for wavl tree.

|

wavl tree malloc failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-RESOURCE

|

3-Error

|

Cannot add BFD TEST as RF client. Return code [dec]

|

RF client id failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_TEST-3-RF_INIT_FAIL

|

3-Error

|

Failed initializing Redundnacy Facility for BFD stub client.

|

stub RF init failed.

|

bfd

|

LOG_STD_ACTION

|

BFD_ISSU-2-INIT

|

2-Critical

|

BFD ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The BFD ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

bfd

|

LOG_STD_ACTION

|

BFD_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

bfd ISSU client [chars] transform failed for message [dec]'. Error: [dec] [chars]

|

The BFD ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the BFD state between the active device and the standby device is not identical.

|

bfd

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

BFD_ISSU-2-GET_BUFFER

|

2-Critical

|

BFD ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The BFD ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

bfd

|

"show logging and show checkpoint client"

|

BFD_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

BFD ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The BFD ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

bfd

|

"show logging and show checkpoint client"

|

BFD_ISSU-2-SESSION_NEGO

|

2-Critical

|

BFD ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The BFD ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

bfd

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

BFD_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

BFD ISSU client failed to register session information. Error: [dec] [chars]

|

The BFD ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

bfd

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

BFD_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

BFD ISSU client failed to unregister session information. Error: [dec] [chars]

|

The BFD ISSU client failed to unregister session information.

|

bfd

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

BFD_ISSU-3-MSG_SIZE

|

3-Error

|

BFD ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The BFD ISSU client failed to calculate the MTU for the specified message. The BFD ISSU client is not able to send the message to the standby device.

|

bfd

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

BFD_ISSU-3-INVALID_SESSION

|

3-Error

|

BFD ISSU client does not have a valid registered session.

|

The BFD ISSU client does not have a valid registered session.

|

bfd

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

BFD_HA-2-RESOURCE

|

2-Critical

|

[chars]

|

System resource error occured

|

bfd

|

LOG_STD_ACTION

|

BFD_HA-2-CF

|

2-Critical

|

[chars][dec]

|

CF related error

|

bfd

|

LOG_STD_ACTION

|

BFD_HA-2-ET

|

2-Critical

|

[chars][dec]

|

Enhanced-timer error

|

bfd

|

LOG_STD_ACTION

|

VCMS-4-VCMS_CONNECTION

|

4-Warning

|

Client connection received for a Linecard [dec]-[dec] already connected

|

This linecard is already connected to another VCMS simulator

|

cmts-tools

|

" Disconnect the first Simulator before attempting" " a new connection"

|

VCMS-4-VCMS_CONNECTION_LOSS

|

4-Warning

|

Connection to simulator lost clearing interfaces for Slot [dec]-[dec]

|

The VCMS simulator has disconnected from the CMTS

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-4-VCMS_INTERFACE_NOT_READY

|

4-Warning

|

Interface not ready

|

The VCMS simulator is trying to bring modems on an interface that is not up or ready.

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-4-VCMS_LC_INBAND_CONNECTION

|

4-Warning

|

Linecard already connected via Inband Channel

|

The VCMS simulator is already connected to a linecard via Toaster Inband channel.

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-4-VCMS_LC_FWD_AGT_CONNECTION

|

4-Warning

|

Linecard already connected to fwd agent

|

The VCMS simulator is already connected to a linecard via forwarding agent.

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-5-VCMS_CONNECTION_INIT

|

5-Notice

|

Simulator version [dec].[dec] from [inet] port [dec] interacting with interface [dec]

|

The VCMS simulator has started interacting with this interface

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-4-VCMS_INVALID_SIZE

|

4-Warning

|

Invalid message size received from the simulator

|

The simulator sent a message with longer than expected packet size

|

cmts-tools

|

"Check the simulator code for possible issues"

|

VCMS-4-VCMS_INVALID_INTERFACE

|

4-Warning

|

Invalid interface Id received from the simulator

|

The simulator sent a message with interface ID

|

cmts-tools

|

"Check the simulator code for possible issues"

|

VCMS-4-CPE_RECORD_FAIL

|

4-Warning

|

Creation of CPE record failed

|

The proxy was unable to create CPE record due to possible memory failure

|

-

|

-

|

VCMS-5-VCMS_MAJOR_VER_MISMATCH

|

5-Notice

|

Error:VCMS connection attempt from client with major version [dec] but expected [dec]

|

The VCMS simulator major version mismatch

|

cmts-tools

|

"LOG_STD_NO_ACTION"

|

VCMS-5-VCMS_MINOR_VER_MISMATCH

|

5-Notice

|

Warning:VCMS connection attempt from client with minor version [dec] but expected [dec]

|

The VCMS simulator mminor version mismatch

|

cmts-tools

|

"Check CMTS memory failures"

|

VCMS-4-MODEM_RECORD_FAIL

|

4-Warning

|

Creation of Modem record failed

|

The proxy was unable to create Modem record due to possible memory failure

|

cmts-tools

|

"Check CMTS memory failures"

|

VCMS-4-PAKPOOL_FAIL

|

4-Warning

|

Packet pool full

|

The VCMS pakpool was unable to allocate a packet

|

cmts-tools

|

"Check Proxy memory leaks"

|

BUFCAP-6-ENABLE

|

6-Information

|

Capture Point [chars] enabled.

|

Specified capture point has been enabled.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-6-DISABLE

|

6-Information

|

Capture Point [chars] disabled.

|

Specified capture point has been disabled.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-6-DISABLE_ASYNC

|

6-Information

|

Capture Point [chars] disabled. Reason : [chars]

|

Specified capture point has been disabled due to asynchronous event.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-6-CREATE

|

6-Information

|

Capture Point [chars] created.

|

Specified capture point has been created.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-6-DELETE

|

6-Information

|

Capture Point [chars] deleted.

|

Specified capture point has been deleted.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-6-CAPPOINT_EXISTS

|

6-Information

|

Capture Point [chars] already exists.

|

A Capture point by the specified name already exists.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-5-TIME_EXCEEDED

|

5-Notice

|

Capture Point [chars] disabled. The associated capture buffer's [chars]

|

The linear buffer does not have enough space left. Hence the packet was trimmed. This is the final element in the buffer.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-5-BUFFER_FULL

|

5-Notice

|

Linear Buffer associated with capture buffer [chars] is full.

|

The linear buffer is full. Further capture would be halted.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-5-MAX_ELEMS

|

5-Notice

|

Capture point [chars] disabled. The number of elements in associated capture buffer's [chars]

|

The buffer contains the maximum configured number of packets. The associated capture point will be disabled.

|

os

|

LOG_STD_NO_ACTION

|

BUFCAP-3-NO_MEM

|

3-Error

|

Not enough memory available for Buffer Capture Infrastructure

|

The buffer capture infrastructure could not get the memory it requested.

|

os

|

LOG_STD_REDUCE_ACTION

|

BUFCAP-3-INVALID_CAPPOINT

|

3-Error

|

Invalid capture point.

|

Some operation was attempted on a invalid capture point.

|

os

|

LOG_STD_ACTION

|

BUFCAP-3-ACTIVE_CAPPOINT

|

3-Error

|

Invalid operation was attempted on an active capture point [chars].

|

Invalid operation was attempted on an active \n\ capture point.

|

os

|

"Search for resolved software issues using the Bug Toolkit " "at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. " "If you still require assistance copy the error message exactly as " "it appears on the console or in the system log enter the " "<CmdBold>show monitor capture point all<NoCmdBold> and " "<CmdBold>show tech<NoCmdBold> commands and contact your " "Cisco technical support representative providing the " "representative with the gathered information."

|

BUFCAP-3-INVALID_PARAM

|

3-Error

|

Invalid parameters

|

Invalid parameters were passed in to a buffer capture infrastructure function.

|

os

|

LOG_STD_ACTION

|

BUFCAP-3-EXPORT_BUFFER

|

3-Error

|

Error exporting buffer [chars] to location [chars]

|

The Buffer Capture Infrastructure is not able to export the buffer to the specified location

|

os

|

"Please check if a valid destination was specified. " "Or if a file by the same name already exists rename the dump file or " "remove the existing file from the destination location. " "If those actions do not resolve the problem " LOG_STD_ACTION

|

BUFCAP-6-RATE_LIMIT

|

6-Information

|

[dec] packets from capture point [chars] dropped due to rate limiting.

|

Rate limiting has been enabled and the number of packets exceed the allowed configured value.

|

os

|

-

|

BUFCAP-6-TOO_BIG

|

6-Information

|

The packet to be dumped is bigger than the buffer size of capture buffer [chars]. Packet of size [dec] dropped.

|

The packet is bigger than the configured/default buffer size.

|

os

|

"Change the parameters of the capture buffer. " "You can try to increase the size of the buffer " "or limit the number of bytes copied."

|

BUFCAP-3-NOSUCHCAPTURE

|

3-Error

|

Error finding capture point.

|

No such capture point exists

|

os

|

LOG_STD_ACTION

|

RADIX-3-NOMEMORY

|

3-Error

|

No memory available [chars]

|

The system is out of memory.

|

mem

|

"Try one of these actions to correct the problem:\n\\n\ Reduce the number of routes accepted by this router.\n\\n\ Upgrade hardware.\n\\n\ Use a smaller subset image on run-from-RAM platforms."

|

RADIX-3-DELETE

|

3-Error

|

Error deleting trie entry [chars]

|

A software programming error occurred.

|

Obtain from traceback decode

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

RADIX-3-ADDMASK

|

3-Error

|

Error adding mask entry [chars]

|

A software or hardware error occurred.

|

Obtain from traceback decode

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

RADIX-3-BADTREE

|

3-Error

|

Invalid pointer to head of tree 0x[hec]

|

A software programming error occurred.

|

Obtain from traceback decode

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

RADIX-4-ORPHAN

|

4-Warning

|

Orphaned mask [hex] refcount=[dec] at [hex] next=[hex]

|

A software error occurred.

|

Obtain from traceback decode

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

RADIX-2-INIT

|

2-Critical

|

No memory for radix initialization: [chars]

|

The system ran out of memory during initialization. This should only\n\ occur if an image is too large for the existing dynamic memory.

|

mem

|

"Use a smaller subset image or upgrade hardware."

|

INDXOBJ-3-INTERRUPT

|

3-Error

|

index object routine [chars] called from interrupt context

|

inappropriate index object routine called from interrupt routine.

|

-

|

LOG_STD_ACTION

|

INDXOBJ-3-ADD_ERROR

|

3-Error

|

index add for [chars] failed: [chars]

|

index object routine error

|

-

|

LOG_STD_ACTION

|

PRST_VBL-3-GENERAL

|

3-Error

|

Persistent general error: [chars]

|

Persistent variable general error

|

-

|

LOG_STD_ACTION

|

PRST_VBL-3-MEDIA

|

3-Error

|

Persistent media error: [chars]

|

Persistent variable error

|

-

|

LOG_STD_ACTION

|

SHMWIN-6-INVALID_ARGS

|

6-Information

|

One or more invalid arguments have been passed to the function [chars]

|

One or more invalid arguments have been passed to the shared memory api's

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-ALLOC_FAILURE

|

6-Information

|

Insufficient memory

|

There was a failure while returning physical memory to the system

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-3-FREE_FAILURE

|

3-Error

|

Failure while freeing memory in function [chars]

|

An attempt was made to free memory that has already been freed or is not within the address space of the current process

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-PTHREAD_MUTEX_LOCK_FAILED

|

6-Information

|

An internal mutex error has been encountered in function [chars]

|

A process which has obtained the access mutex has not released it as yet

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-PTHREAD_MUTEX_UNLOCK_FAILED

|

6-Information

|

An internal mutex error has been encountered in function [chars]

|

An internal mutex error has been enountered

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-SYS_LOCK_FAILED

|

6-Information

|

In function [chars] The process was unable to lock the shared memory against other processes

|

The process was unable to lock the shared memory against other users

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-SYS_UNLOCK_FAILED

|

6-Information

|

In function [chars] The process was unable to unlock the shared memory

|

The shared memory could not be unlocked due to an internal error

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-SYS_LOCK_CREATE_FAILED

|

6-Information

|

The lock creation for the shared memory failed in function [chars]

|

Lock creation for the shared memory failed

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-7-UNLINK_ERROR

|

7-Debug

|

An internal error occurred while unlinking in function [chars]

|

An internal error occurred while unlinking

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-SHMEM_FAILURE

|

6-Information

|

The function [chars] Could not access shared memory

|

Could not access shared memory

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-7-PHYS_MAP_FAILURE

|

7-Debug

|

In function [chars] Failed to map physical memory

|

Failed to map physical memory

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-INCONSISTENCY

|

6-Information

|

Inconsistent state in window

|

Inconsistent state in window

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-EXCEEDED_MAX_USERS

|

6-Information

|

In function [chars] The maximum number of users for a shared window has been exceeded

|

The maximum number of users for a shared window has been exceeded

|

OS

|

"LOG_STD_ACTION "

|

SHMWIN-6-VIRT_MAP_FAILURE

|

6-Information

|

In function [chars] Could not reserve virtual memory

|

Could not reserve virtual memory

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-MAX_WINDOWS_EXCEEDED

|

6-Information

|

In function [chars] process has exceeded the maximum number of windows that can be opened by it

|

Exceeded maximum number of windows that can be opened by a process

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-INVALID_PARAM

|

6-Information

|

An invalid parameter has been passed to the function [chars]

|

One or more invalid parameters have been passed to the shared memory api's

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-WINDOW_EXCEEDED_MAX_POOLS

|

6-Information

|

The maximum number of pools has been exceeded in function [chars]

|

The maximum number of pools has been exceeded

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-MEM_COLLISION

|

6-Information

|

In function [chars] the requested memory space collides with the memory space of other windows

|

Memory space collision

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-EXCEEDED_MAX_SIZE

|

6-Information

|

In function [chars] The requested memory size exceeded the window size

|

The memory requested in this window exceeded the window size

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-MUTEX_ERROR

|

6-Information

|

An internal mutex error has occured in the function [chars]

|

An error has been encountered in the locking or unlocking of the shared memory mutex

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-CORE_NOT_ENABLED

|

6-Information

|

In function [chars] The core has not been enabled to get more physical memory

|

The core has not been enabled

|

OS

|

"LOG_STD_ACTION"

|

SHMWIN-6-NOT_SUPPORTED

|

6-Information

|

The option passed to function [chars] is not supported

|

This option is not supported

|

OS

|

"LOG_STD_ACTION"

|

UTIL-3-RANGEINCON

|

3-Error

|

internal inconsistency [dec] [hec]

|

A fatal software error occurred.

|

os

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

UTIL-3-RANGENULLINPUT

|

3-Error

|

null pointer input to range function

|

An attempt was made to access a range function with a NULL pointer.\n\ The range list creation failed.

|

-

|

"Review the error log for a corresponding malloc failed message. Copy\n\ the error message exactly as it appears and report it to your\n\ technical support representative."

|

UTIL-0-ITEMLIST_RESIZE

|

0-Emergency

|

An attempt was made to resize an itemlist but not enough memory is available

|

An attempt was made to resize itemlist memory to be larger than the memory available. Itemlists are often used when showing interface statistics. This event is unexpected and may be an indication of memory corruption.

|

-

|

"Note any recent commands that may have triggered this error. " "Copy the error message and traceback exactly as it appears " "and report it to your technical support representative."

|

UTIL-3-RADIXTREE

|

3-Error

|

Data structure error--[chars]

|

A software error occurred resulting in a data structure\n\ inconsistency.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative. Ask for their assistance in obtaining\n\ a version of code with the error fixed."

|

UTIL-3-TREE

|

3-Error

|

Data structure error--[chars]

|

A software error occurred resulting in a data structure\n\ inconsistency.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative. Ask for their assistance in obtaining\n\ a version of code with the error fixed."

|

UTIL-6-RANDOM

|

6-Information

|

A pseudo-random number was generated twice in succession

|

A pseudo-random number generator produced the same number twice\n\ in succession.

|

-

|

"Under normal circumstances a pseudo-random number generator will\n\ occasionally produce the same number twice in succession and this\n\ is not a problem. However if this message occurs frequently the \n\ system should be manually reloaded. If the message is persistent \n\ across reloads copy the error message exactly as it appears and \n\ report it to your technical support representative."

|

UTIL-3-IDTREE_TRACE

|

3-Error

|

[chars]

|

A software error occurred resulting in a data structure\n\ inconsistency.

|

xconnect

|

LOG_STD_ACTION

|

UTIL-3-IDTREE_NOTRACE

|

3-Error

|

[chars]

|

A software error occurred resulting in a data structure\n\ inconsistency.

|

xconnect

|

LOG_STD_ACTION

|

UTIL-3-DLL

|

3-Error

|

Data structure error -- [chars]

|

A software error occurred resulting in data structure inconsistency.

|

os

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

SM-4-STOPPED

|

4-Warning

|

Event '[chars]' ignored because the state machine is stopped: [chars] [chars]

|

An attempted was made to post an event to a state machine that has\n\ already been stopped.

|

sm

|

LOG_STD_SH_TECH_ACTION

|

SM-4-BADEVENT

|

4-Warning

|

Event '[chars]' is invalid for the current state '[chars]': [chars] [chars]

|

An attempt was made to post an event to a state machine that is invalid \n\ for the current state.

|

sm

|

LOG_STD_SH_TECH_ACTION

|

SM-4-PERSIST

|

4-Warning

|

Persistent event '[chars]' did not leave the current state '[chars]': [chars] [chars]

|

An attempt was made to post a persistent event to a state machine that\n\ would cause an infinite loop in the current state.

|

sm

|

LOG_STD_SH_TECH_ACTION

|

SM-4-INIT

|

4-Warning

|

Internal error while initializing state machine '[chars]' state '[chars]': [chars]

|

An attempt was made to initialize an invalid state machine.

|

sm

|

LOG_STD_SH_TECH_ACTION

|

BIT-4-OUTOFRANGE

|

4-Warning

|

bit [dec] is not in the expected range of [dec] to [dec]

|

An invalid request was detected by the bitlist subsystem.

|

cosmos

|

LOG_STD_SH_TECH_ACTION

|

IDMGR-3-MALLOC_FAILURE

|

3-Error

|

[chars]

|

A malloc failure occured in ID Manager.

|

-

|

LOG_STD_ACTION

|

IDMGR-3-INTERRUPT

|

3-Error

|

[chars]

|

An id_get attempted at interrupt level.

|

-

|

LOG_STD_ACTION

|

IDMGR-3-INVALID_ID

|

3-Error

|

bad id in [chars] id: 0x%lX

|

An ID Manager error occurred.

|

-

|

LOG_STD_ACTION

|

IDMGR-3-INVALID_ID_TABLE_SIZE

|

3-Error

|

bad new ID table size

|

A bad new table request to ID Manager occurred.

|

-

|

LOG_STD_ACTION

|

IDMGR-3-ID_MANAGER_INTERNAL_ERROR

|

3-Error

|

[chars]

|

Internal Error occured with ID Manager.

|

os

|

LOG_STD_ACTION

|

IOS_LICENSE-2-NO_MEM

|

2-Critical

|

No memory available for [chars]

|

The Ios licensing subsystem could not obtain the memory it needed.

|

ios-licensing

|

"If this error message recurs attempt to reduce memory usage by " "reducing the number of router features or interfaces enabled. " "Alternatively add more memory. " "\n\nTo display total memory usage for a router enter " "<CmdBold>show memory summary<noCmdBold> at the privileged " "command line prompt. To display buffer usage enter " "<CmdBold>show buffers<noCmdBold> at the prompt."

|

IOS_LICENSE-2-NO_LICENSE

|

2-Critical

|

No valid license avaiable to run any feature

|

The Ios licensing subsystem could not get a valid license to run any feature on the box please purchase a license.

|

ios-licensing

|

"Purchase a valid license to run the features you requier on the " "box. You should contact the cisco portal or a TAC engineer to get " "a license. You can do a <CmdBold>show license<noCmdBold> at the " "privileged command line prompt to get the list of availabe feature " "in the box "

|

IOS_LICENSE-3-IPC_FAILED

|

3-Error

|

[chars] failed with an error = [chars]

|

The ipc calls in the Ios licensing subsystem failed for some reason please capture the error msg and forward it to the appropriate licensing component

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE-3-UNKNOWN_MSG_TYPE

|

3-Error

|

an unknown message type was received dropping it msg_type = [dec]

|

Ios licensing subsystem received a msg type which it does not recognizes or support

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE-3-RTTYS_FAILED

|

3-Error

|

[chars] failed

|

The rttys calls in the Ios licensing subsystem failed for some reason please capture the error msg and forward it to the appropriate licensing component

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE-3-FAILED

|

3-Error

|

[chars]

|

The ios licensing subsystem failed to create a process/watched boolean etc to watch request from the remote show subsys license commands

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE_IMAGE_APPLICATION-3-FAILED

|

3-Error

|

[chars]

|

The ios licensing subsystem failed to create a process/watched boolean etc to watch request from the remote show subsys license commands

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE_IMAGE_APPLICATION-3-UNKNOWN_EVENT

|

3-Error

|

[chars]

|

The ios image licensing subsystem received an event which it does not understand or recognizes

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE_IMAGE_APPLICATION-3-UNKNOWN_VERSION

|

3-Error

|

[chars]

|

The ios image licensing subsystem received an event for an unknown version of a feature

|

ios-licensing

|

"please capture the error msg and forward it to the appropriate licensing component"

|

IOS_LICENSE_IMAGE_APPLICATION-6-NO_LICENSE

|

6-Information

|

[chars] [chars].

|

There is no valid license available on the box and we are running on a default feature

|

ios-licensing

|

"please purchase a license to activate required features"

|

IOS_LICENSE_IMAGE_APPLICATION-6-LICENSE_LEVEL

|

6-Information

|

Module name = [chars] Next reboot level = [chars] and License = [chars]

|

This is an informational message to display the change in the next reboot license level

|

ios-licensing

|

"This is an informational message no action is required"

|

IOS_LICENSE_IMAGE_APPLICATION-6-LICENSE_LEVEL_CONFIG

|

6-Information

|

Please issue 'license boot' config command to make extension license [chars] available for use.

|

This is an informational message to info user that to make extension license available to support image level licensing image level needs to be configured

|

ios-licensing

|

"This is an informational message no action is required"

|

IOS_LICENSE_IMAGE_APPLICATION-6-LICENSE_CONFIG

|

6-Information

|

EULA must be accepted for license level = [chars]

|

This is an informational message to inform user that the user needs to reissue the command from an interactive terminal

|

ios-licensing

|

"This is an informational message no action is required"

|

LICENSE-1-ENFORCEMENT

|

1-Alert

|

Feature [chars] [chars] running without a License. UDI=[chars]

|

End User License Agreement was accepted on this device

|

none

|

"none"

|

LICENSE-2-NO_MEM

|

2-Critical

|

No memory available for [chars]

|

The IOS licensing subsystem could not obtain the memory it needed.

|

ios-licensing

|

"If this error message recurs attempt to reduce memory usage by " "reducing the number of router features or interfaces enabled. " "Alternatively add more memory. " "\n\nTo display total memory usage for a router enter " "<CmdBold>show memory summary<noCmdBold> at the privileged " "command line prompt. To display buffer usage enter " "<CmdBold>show buffers<noCmdBold> at the prompt."

|

LICENSE-2-VLS_ERROR

|

2-Critical

|

'[chars]' failed with an error - rc = [dec] - '[chars]'

|

The IOS licensing subsystem encountered an error with the VLS api

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service"

|

LICENSE-3-IMPLICIT_LIC

|

3-Error

|

[chars]

|

The IOS licensing subsystem encountered an error while initializing/handling the implicit licenses

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service"

|

LICENSE-2-LIC_STORAGE

|

2-Critical

|

[chars]

|

The IOS licensing subsystem does not have a primary storage

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service"

|

LICENSE-2-LIC_STORAGE_CORRUPT

|

2-Critical

|

[chars] UDI=[chars]

|

The IOS licensing subsystem detected corrupted storage

|

ios-licensing

|

"If this error message occurs please reinstall all the licenses." "If you do not have the licenses please contact Cisco with the correct" "UDI to get all the licenses issued for this particular device"

|

LICENSE-6-RECOVERED

|

6-Information

|

The IOS license storage on this device was recovered. UDI=[chars]

|

The IOS license storage on this device was recovered

|

ios-licensing

|

"none"

|

LICENSE-6-UNRECOVERABLE

|

6-Information

|

The IOS license storage on this device is being corrected. UDI=[chars]

|

The IOS license storage on this device is being corrected

|

ios-licensing

|

"If this message occurs please ignore."

|

LICENSE-3-LIC_PROCESS_CREATION_FAILED

|

3-Error

|

[chars]

|

The IOS licensing subsystem was unable to create a process

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service See whether the system resources" "are available"

|

LICENSE-2-IPC_INIT

|

2-Critical

|

License IPC subsystem could not be initialized: [chars]

|

License IPC subsystem could not be initialized. The reason for failure is displayed after :

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service See whether the system resources" "are available"

|

LICENSE-3-IPC_PORT

|

3-Error

|

License [chars] IPC port [chars] failed: [chars]

|

License IPC port could not be created. The reason for failure is displayed after :

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service See whether the system resources" "are available"

|

LICENSE-3-SLAVE_REGISTER

|

3-Error

|

License Slave device registration failed : [chars]

|

License Slave registration failed. The reason for failure is displayed after :

|

ios-licensing

|

"If this error message recurs please copy the message and " "and contact the customer service See whether the system resources" "are available"

|

LICENSE-1-EXPIRING

|

1-Alert

|

License for feature [chars] [chars] will expire in [chars]. UDI=[chars]

|

License for the feature specified will expire in the specified time.

|

ios-licensing

|

"If this message recurs customer should buy license for the feature" " from Cisco since feature will not run after license expiry"

|

LICENSE-1-EXPIRED

|

1-Alert

|

License for feature [chars] [chars] has expired [chars]. UDI=[chars]

|

License for the feature specified has expired

|

ios-licensing

|

"If this message recurs customer should buy the license from Cisco " "since feature will not run"

|

LICENSE-6-EULA_ACCEPT_ALL

|

6-Information

|

The Right to Use End User License Agreement is accepted

|

This message indicates that the customer has configured 'license agree end user agreement' in the system to indicate that EULA for all licenses are accepted. And that they accept the Right to use End Use License Agreement found at: http://www.cisco.com/en/US/docs/general/warranty/English/EU1KEN_.html

|

ios-licensing

|

-

|

LICENSE-1-REQUEST_FAILED

|

1-Alert

|

License request for feature [chars] [chars] failed. UDI=[chars]

|

Your system is trying to run a feature without a license.

|

none

|

"Please buy and install the license for the feature immediately"

|

LICENSE-4-PRECEDENCE

|

4-Warning

|

Setting precedence for feature [chars] failed with error : [dec]

|

A license is revoked from the system

|

none

|

"This is just an informational message to" " log a message when a license has been revoked"

|

LICENSE-6-COUNT

|

6-Information

|

Feature [chars] [chars] license count changed from [dec] to [dec].

|

The feature's maximum licensable count has changed

|

none

|

"This is just an informational message to" "denote count change for particular feature"

|

LICENSE-6-VIOLATION

|

6-Information

|

Feature [chars] [chars] count violation - count = [dec] usage count = [dec].

|

The feature's count is less than the current usage count

|

none

|

"This is just an informational message to" "denote count change for particular feature"

|

LICENSE-4-UDI_MISMATCH

|

4-Warning

|

The source license udi[chars]:[chars] differs from the platform udi[chars]:[chars] please save the running config.

|

The source license udi mismatches with the platform udi

|

none

|

"Please save running-config."

|

LICENSE-4-LIC_AGENT_OFF

|

4-Warning

|

License Agent is turned off. UDI=[chars]

|

The License Agent on this device is not running

|

none

|

"Please check the device configuration " "if you need to enable it."

|

LICENSE-1-VALIDITY_ENDING

|

1-Alert

|

Feature [chars] [chars] will expire on [chars]. UDI=[chars]

|

-

|

-

|

-

|

LICENSE-1-VALIDITY_EXT_ENDING

|

1-Alert

|

Feature [chars] [chars] in grace period. UDI=[chars]

|

-

|

-

|

-

|

LICENSE-1-VALIDITY_ENDED

|

1-Alert

|

Feature [chars] [chars] [chars]. UDI=[chars]

|

-

|

-

|

-

|

LICENSE-3-IPC_ERROR

|

3-Error

|

[chars][chars] [hec] rc:[chars]

|

Licensing is experiencing errors when communicating to Line Cards using IPC

|

ios-licensing

|

"show ipc ports"

|

LICENSE-3-ISSU_XMIT

|

3-Error

|

Client id:[dec] type = [dec] xmit failed error:[dec]

|

Licensing is experiencing errors when performing ISSU Transformation during a transmit operation

|

ios-licensing

|

"show ipc ports"

|

LICENSE-3-ISSU_RCV

|

3-Error

|

Client id:[dec] type = [dec] receive failed error:[dec]

|

Licensing is experiencing Errors when performing ISSU Transformation during a receive operation

|

ios-licensing

|

"show ipc ports"

|

LICENSE-3-ISSU_ERR

|

3-Error

|

[chars] error:[dec]

|

Licensing is experiencing ISSU Errors

|

ios-licensing

|

"show ipc ports"

|

LICENSE-3-ISSU_MTU

|

3-Error

|

Client id:[dec] MTU failed error:[dec]

|

Licensing is experiencing Errors when performing ISSU GET MTU during a transmit operation

|

ios-licensing

|

"show issu nego"

|

LICENSE-3-SYNC_FAILED

|

3-Error

|

License command [chars] for feature [chars] [chars] failed on standby rc=[chars]

|

Licensing is experiencing Errors when performing incremental sync

|

ios-licensing

|

"show license"

|

LICENSE-3-BULK_SYNC_FAILED

|

3-Error

|

License bulk sync operation [chars] for feature [chars] [chars] failed on standby rc=[chars]

|

-

|

-

|

-

|

LICENSE-3-BULK_SYNC_INFO

|

3-Error

|

License bulk sync operation [chars] for feature [chars] [chars] Info on standby rc=[chars]

|

Licensing is experiencing Errors when performing bulk sync

|

ios-licensing

|

"show license"

|

LICENSE-3-FEATURE_INCONSISTENT

|

3-Error

|

License mismatch for feature [chars] [chars]: Active has [chars] and standby has [chars]

|

Licensing is experiencing Errors when performing consistency checker

|

ios-licensing

|

"show license"

|

LICENSE-2-UDI_CHANGED

|

2-Critical

|

UDI of this instance changed from OLD: [chars]:[chars] to New: [chars]:[chars]

|

License UDI has changed - caused mainly because of too many configuration changes.

|

ios-licensing

|

"show license udi history"

|

LICENSE-1-TRANSITION

|

1-Alert

|

EvalRightToUse License for feature [chars] [chars] will transition to RightToUse in [chars]. UDI=[chars]

|

License for the feature specified will transition in the numer of days displayed in the syslog message.

|

ios-licensing

|

"Customer is expected to purchase this license if" " usage is planned beyond the trial period which" " expires in the number of days displayed in the syslog message." " This license will automatically convert to a Right to Use at" " the end of the trial period"

|

LICENSE-1-TRANSITION_COMPLETE

|

1-Alert

|

RightToUse License for feature [chars] [chars] has become active. UDI=[chars]

|

The transition of the license from EvalRightToUse to Right to Use RTU is completed

|

ios-licensing

|

"The trial period for this license has ended. This" " trial license has been automatically converted to" " a Right to Use License. Customer is required to" " purchase this license to continue usage"

|

LIC_AGENT-3-MEMORY

|

3-Error

|

[chars]

|

License Agent subsystem has experienced a problem gettting the required\n\ memory to complete this operation.

|

lic_agent

|

"Check system memory for other memory allocation errors and contact\n\ Technical support for problem resolution. In the absence of IOS errors\ n\ upgrading the memory in the network device may be required."

|

LIC_AGENT-3-UNKNOWN_EVENT

|

3-Error

|

event [dec] [chars]

|

License Agent tried to execute an unknown event.

|

lic_agent

|

"Contact technical support for problem resolution."

|

REMOTE_TTY-2-NOMEM

|

2-Critical

|

Malloc failure for remote-tty [chars] data-structure

|

Unable to allocate memory for remote-tty data-structure.\n\ Remote-tty component will not be able to function properly.

|

remote-tty

|

"show memory summary"

|

SYS-2-RUNTIME_CAPABILITY_NOT_SET

|

2-Critical

|

Capability value [chars] needed by Feature [chars] is not defined.\n

|

An inconsistency was detected while looking up for capability on which feature functionality depends upon. It is software error because platform/branch using the feature should provide a override value for feature capability .

|

none

|

"Copy the error message exactly as it appears on the console " "or in the system log contact your Cisco technical support representative " "and provide the representative with the gathered information. " "Save any crashinfo or crashdump files. If the router has crashed and " "was not configured to automatically reload the router will " "need to be reloaded manually."

|

SYS-2-INVALID_FEATURE_INDEX

|

2-Critical

|

Feature index [dec] is not within the defined feature array boundary.

|

An inconsistency was detected while looking up for feature index. It is software error because of wrong enumeration of feature index.

|

none

|

"Copy the error message exactly as it appears on the console " "or in the system log contact your Cisco technical support representative " "and provide the representative with the gathered information. " "Save any crashinfo or crashdump files. If the router has crashed and " "was not configured to automatically reload the router will " "need to be reloaded manually."

|

SYS-2-INVALID_FEATURE_INDEX

|

2-Critical

|

-

|

-

|

-

|

-

|

SYS-2-INVALID_FEATURE_INDEX

|

2-Critical

|

-

|

-

|

-

|

-

|

SYS-2-INVALID_FEATURE_INDEX

|

2-Critical

|

-

|

-

|

-

|

-

|

DEAD-4-SCARLET

|

4-Warning

|

* Interface [chars]: I knew without asking she was into the blues

|

-

|

-

|

-

|

DEAD-4-SCARLET

|

4-Warning

|

-

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt \static message_stats * fac ## _ ## name ## _stat_redir_ptr

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt

|

-

|

-

|

-

|

-

|

4-Warning

|

fmt

|

-

|

-

|

-

|

SYS-5-LOGGING_STOP

|

5-Notice

|

Logging disabled - [chars] \n

|

Syslog logging has been disabled by the user from now on syslog message will not be received by the syslog servers or hosts will not be receiving the syslog messages

|

os-logging

|

LOG_STD_NO_ACTION

|

SYS-4-VRF_TABLE_INIT_WARNING

|

4-Warning

|

[chars]

|

The number of VRF's obtained from the platform is zero

|

os-logging

|

"If the registry is not populated for the subsystem " "is not in the image then the return value will be " "FALSE"

|

SYS-5-LOGGING_START

|

5-Notice

|

Logging enabled - [chars] \n

|

Syslog logging has been enabled by the user. From now on syslog messages will be delivered to all configured destinations.

|

os-logging

|

LOG_STD_NO_ACTION

|

SYS-5-LOG_CONFIG_CHANGE

|

5-Notice

|

[chars]

|

The user has changed the syslog logging configuration.

|

os-logging

|

LOG_STD_NO_ACTION

|

SYSLOGD-3-DROPPED_MESSAGES

|

3-Error

|

A total of %lu messages have been dropped by the syslog daemon due to [chars]\n

|

Either a large number of messages have been sent to syslogd before it has had the opportunity to process them in which case this most likely indicates a bug in the sending process. Or there was insufficient memory available in order to handle the message

|

syslog

|

LOG_STD_ACTION

|

SYS-3-LOGGINGHOST_FAIL

|

3-Error

|

Logging to host [chars] port [dec] failed \n

|

Logging syslog messages to specified server or host failed please check if the host is configured properly and reachable

|

os-logging

|

LOG_STD_NO_ACTION

|

SYS-3-LOGGINGHOST_CONNECTFAIL

|

3-Error

|

Unable to setup connection with host [chars] port [dec]

|

Unable to setup a connection with specified server or hostvrf check weather the syslog host is reachable

|

os-logging

|

LOG_STD_NO_ACTION

|

AUTOUPGRADE-6-RELOADED

|

6-Information

|

Successfully reloaded the new image: \[chars]\.

|

The device has succesfully been reloaded with the image downloaded previously by IOS Auto Upgrade Manager.

|

os

|

"This is an informational message only." " These messages may be disabled by changing the" " logging level."

|

AUTOUPGRADE-6-COMPLETE

|

6-Information

|

Auto Upgrade of the device completed. From: [chars] To: [chars].

|

The device has been upgraded with a new IOS image by IOS Auto Upgrade Manager

|

os

|

"This is an informational message only." " These messages may be disabled by changing the" " logging level."

|

AUTOUPGRADE-3-INVALIDCONFIG

|

3-Error

|

Upgraded image does not recognize [dec] lines of startup configuration

|

Either the saved startup configuration has invalid lines or the upgraded image is incompatible with the previous image

|

os

|

"Change/Delete the invalid lines from startup" " configuration or revert back to the previous" " image"

|

AUTOUPGRADE-3-NODISKSPACE

|

3-Error

|

Not enough free space in any filesystem. need [dec] bytes.

|

Auto Upgrade Manager won't be able to download the specified image because there is not enough free space in any filesystem.

|

os

|

"Use Auto Upgrade Manager disk cleanup utility" " to cleanup a filesystem. Use \"disk-management" " confirm\" or \"disk-management auto\" options with" " \"upgrade automatic getversion\" to use the" " disk cleanup utility. Otherwise you may cleanup" " a filesystem manually."

|

AUTOUPGRADE-3-DOWNLOADHASHFAIL

|

3-Error

|

Download hash verification fail

|

The image downloaded from cisco.com is corrupted. This usually points to a communication error.

|

os

|

"Retry \"upgrade automatic\". If the problem" " persists please check Bug Toolkit on the" " Cisco web-site for previously filed bugs and" " upgrade code if necessary. If you do not find" " a previously-filed bug collect the outputs of" " \"show logging\" \"show version\" and" " \"show running-config\" and open a TAC case with" " the gathered information."

|

AUTOUPGRADE-3-BADSIGNATURE

|

3-Error

|

Embedded signature verification failed.

|

The downloaded image is corrupted. This could be because of an invalid image name or a communication error.

|

os

|

"Make sure that the image name spcified refers to" " a valid IOS image and retry \"upgrade automatic\"." " If the problem" " persists please check Bug Toolkit on the" " Cisco web-site for previously filed bugs and" " upgrade code if necessary. If you do not find" " a previously-filed bug collect the outputs of" " \"show logging\" \"show version\" and" " \"show running-config\" and open a TAC case with" " the gathered information."

|

AUTOUPGRADE-3-NVSAVEFAIL

|

3-Error

|

Failed to save in nvram

|

Auto upgrade manager encountered a problem while attempting to save information to NVRAM.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the outputs of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-RELOADFAILED

|

3-Error

|

Failed to reload the device with the new image.

|

Auto upgrade manager could not reload the device with the new image. A common reason is insufficient RAM space.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-IDAEXCEPTION

|

3-Error

|

Exception occurred: [chars]. Error retrieving image info from cisco.com.

|

Auto upgrade manager could not obtain information about the new image from cisco.com.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-STARTUPPROCFAIL

|

3-Error

|

Failed to create the auto upgrade startup process.

|

A software error has occurred.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-HTTPSENDFAIL

|

3-Error

|

HTTP send failed: [chars]

|

A software error has occurred.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-NODOWNLOADFS

|

3-Error

|

Auto Upgrade Manager cannot download new image in the filesystem where current image is running

|

Not enough free space in any filesystem for the new image

|

os

|

"Use Auto Upgrade Manager disk cleanup utility" " to cleanup a filesystem. Use \"disk-management" " confirm\" or \"disk-management auto\" options with" " \"upgrade automatic getversion\" to use the" " disk cleanup utility. Otherwise you may cleanup" " a filesystem manually."

|

AUTOUPGRADE-6-DELETEDPREVIOUS

|

6-Information

|

Auto Upgrade Manager deleted the previous image [chars]

|

The previous image has been deleted so that there is enough free space to download the new image.

|

os

|

"This is an informational message only." " These messages may be disabled by changing the" " logging level."

|

AUTOUPGRADE-3-DELETEFAIL

|

3-Error

|

Auto Upgrade Manager failed to delete the previous image [chars]

|

Auto Upgrade Manager attempted to delete the previous image to make enough free space for the new image in the filesystem. However an error occurred while deleting the previous image

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-SQUEEZEFAIL

|

3-Error

|

Auto Upgrade Manager failed to squeeze the filesystem [chars]

|

A software error has occurred

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-DOWNLOADFAIL

|

3-Error

|

Auto Upgrade Manager is unable to download new image from [chars]

|

Possible reasons of this failure include: 1. temporary communication problem 2. server unavailable 3. incorrect username/password 4. the image may not exist in the location 5. there is not enough space in filesystem

|

os

|

"Please ensure that there is enough free space in " " a filesystem and image path username password" " information are correct. Then retry the download" " using \"upgrade automatic getversion\"." " If the new image still fails to download" " please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

AUTOUPGRADE-3-NULLQ

|

3-Error

|

NULL queue pointer

|

A software error has occurred.

|

os

|

"Please check Bug Toolkit on the Cisco web-site" " for previously filed bugs and upgrade code if" " necessary. If you do not find a previously-filed" " bug collect the console output as well as outputs" " of \"show version\"" " \"show logging\" and \"show running-config\" and" " open a TAC case for informaion on the supported" " images"

|

EVENT_TRACE-6-ENABLE

|

6-Information

|

Trace already enabled.

|

Specified event trace has already been enabled

|

Trace

|

LOG_STD_DBG_ACTION

|

EVENT_TRACE-3-SIZE_ELEM

|

3-Error

|

Size of trace element = [dec] is greater than size = [dec] allowed

|

The size of the specified individual trace entry is greater than the allowed size.

|

Trace

|

"Reduce the individual trace entry size so as not " "to exceed the max while initializing the event trace"

|

EVENT_TRACE-3-NUM_ELEM

|

3-Error

|

Number of trace element = [dec] is greater than number = [dec] allowed

|

The number of trace entries exceed the allowed amount

|

Trace

|

"Reduce the number of trace entries"

|

EVENT_TRACE-3-NO_MEM

|

3-Error

|

Not enough memory for [dec] trace elements.

|

The system memory is insufficient for the number of trace elements specified.

|

Trace

|

"Reduce the size of the event trace"

|

EVENT_TRACE-3-NO_FILENAME

|

3-Error

|

Dump file not specified.

|

No filename has been specified as output for the event trace.

|

Trace

|

"You must specify the trace dump filename. To specify the trace dump " "filename enter the monitor event-trace comp dump-file filename command " "in global configuration mode"

|

EVENT_TRACE-3-SIZE_FILENAME

|

3-Error

|

Trace filename size = [dec] greater than size = [dec] allowed

|

The length of the specified Event Trace filename exceeds the allowed.

|

Trace

|

"Shorten the filename."

|

EVENT_TRACE-3-OPEN_FILE

|

3-Error

|

Couldn't open [chars]...

|

The Event Trace subsystem could not open a file for the specified event trace dump.

|

Trace

|

"If a file by the same name already exists rename the dump file or " "remove the existing file from the file system."

|

EVENT_TRACE-3-WRITE_FILE

|

3-Error

|

Error writing to file [chars]

|

Event trace is not able to write to the specified filesystem

|

Trace

|

"The filesystem might not be available. Try " "changing the destination filesystem and dumping there. " "If none work copy the error message exactly as it and " "call your Cisco technical support representative"

|

EVENT_TRACE-3-CLOSE_FILE

|

3-Error

|

Error closing file [chars]

|

The Event Trace subsystem can not close the specified file

|

Trace

|

"No action required. This will not affect " "system functionality"

|

EVENT_TRACE-6-NO_FORMATTER

|

6-Information

|

[chars]: no formatter provided binary dumping.

|

No formatter function was provided during the initialization of the specified event trace.

|

Trace

|

LOG_STD_NO_ACTION

|

EVENT_TRACE-3-RESIZE

|

3-Error

|

Enable trace before resizing

|

The specified event trace must be enabled before resizing occurs.

|

Trace

|

"Enable the specified event trace."

|

EVENT_TRACE-3-OPEN

|

3-Error

|

[chars]: Trace failed to open

|

Initialization of the specified event trace has failed.

|

Trace

|

LOG_STD_ACTION

|

EVENT_TRACE-3-CONTINUOUS

|

3-Error

|

Enable trace before setting continuous display

|

The specified event trace must be enabled before continuous display could occurs.

|

Trace

|

"Enable the specified event trace."

|

EVENT_TRACE-3-NO_TRACE_NAME

|

3-Error

|

Invalid trace name [chars]

|

There is no trace buffer configured by the name entered.

|

Trace

|

"Check whether there is an event trace buffer " "configured by the name entered and then enter the correct trace " "buffer name."

|

EVENT_TRACE-3-GROUP_ID

|

3-Error

|

Duplicate registration of group-id [dec]

|

Software subsystem is trying to register a group id for event trace which has already been used by another subsystem.

|

Trace

|

LOG_STD_ACTION

|

DBMS-3- API

|

3-Error

|

[chars]

|

The specified operation in the api component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- DATABASE

|

3-Error

|

[chars]

|

The specified operation in the database component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- TABLE

|

3-Error

|

[chars]

|

The specified operation in the table component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- KEY

|

3-Error

|

[chars]

|

The specified operation in the key component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- ENGINE

|

3-Error

|

[chars]

|

The specified operation in the engine component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- SNAPSHOT

|

3-Error

|

[chars]

|

The specified operation in the snapshot component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- REPLICATION

|

3-Error

|

[chars]

|

The specified operation in the replication component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- SHADOW

|

3-Error

|

[chars]

|

The specified operation in the shadow component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- CONNECTION

|

3-Error

|

[chars]

|

The specified operation in the connection component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- MESSAGE

|

3-Error

|

[chars]

|

The specified operation in the message component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- BUNDLE

|

3-Error

|

[chars]

|

The specified operation in the bundle component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

DBMS-3- PORT

|

3-Error

|

[chars]

|

The specified operation in the port component failed.

|

cmts-platform-infr

|

LOG_STD_NO_ACTION

|

VFI-4-CONFIG

|

4-Warning

|

[chars]

|

Invalid VFI configuration data passed.

|

vpls

|

LOG_STD_NO_ACTION

|

VFI-3-ILLEGAL

|

3-Error

|

[chars]

|

An illegal event has been processed by the xconnect subsystem.

|

vpls

|

LOG_STD_NO_ACTION

|

VFI-6-VFI_STATUS_CHANGED

|

6-Information

|

Status of VFI [chars] changed from [chars] to [chars]

|

VFI status has changed

|

vpls

|

LOG_STD_NO_ACTION

|

ATOM_TRANS-3-CONSISTENCY

|

3-Error

|

[chars]

|

An action attempted by the layer 2 transport over MPLS implementation encountered an unexpected condition

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-4-CONFIG

|

4-Warning

|

[chars]

|

AToM pseudowire uses undesirable configuration.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-5-IMPOSITION_DISABLED

|

5-Notice

|

[chars]

|

Imposition disabled specified AToM VC.

|

xconnect

|

LOG_STD_NO_ACTION

|

ATOM_TRANS-5-IMPOSITION_ENABLED

|

5-Notice

|

[chars]

|

Imposition enabled for specified AToM VC.

|

xconnect

|

LOG_STD_NO_ACTION

|

ATOM_TRANS-5-DISPOSITION_ENABLED

|

5-Notice

|

[chars]

|

Disposition enabled for specified AToM VC.

|

xconnect

|

LOG_STD_NO_ACTION

|

ATOM_TRANS-5-DISPOSITION_DISABLED

|

5-Notice

|

[chars]

|

Disposition disabled for specified AToM VC.

|

xconnect

|

LOG_STD_NO_ACTION

|

ATOM_TRANS-3-LABEL_ALLOC_FAIL

|

3-Error

|

Failed to allocate local label for peer:[inet] vcid:[dec]

|

Failed to allocate local label for specified AToM VC.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-3-INIT_FAIL

|

3-Error

|

Failed to start AToM Manager

|

Failed to start and initialize AToM Manager.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-4-PW_MAX_REACHED

|

4-Warning

|

[chars]

|

Pseudowire maximum limit reached for the L2 subscriber author group

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-5-PW_WATERMARK_LIMIT

|

5-Notice

|

[chars]

|

Pseudowire max watermark limit reached for the L2 subscriber author group

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-3-XDM_CREATE

|

3-Error

|

Failed to create XDM - rc [dec]

|

ATOM Manager was unable to create a Dispatch Manager instance for event handling.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_TRANS-6-ATOM_NO_ROUTER_ID

|

6-Information

|

[chars]

|

No router ID is available for AToM to use and this will impact pseudowire VCCV. Please enable \l2 router-id <address>\ or enable an LDP router ID if you wish VCCV to be operational.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_HA-3-UPDATE

|

3-Error

|

[chars]

|

AToM Manager High Availability update failed.

|

xconnect

|

LOG_STD_ACTION

|

ATOM_HA-3-RECOVERY

|

3-Error

|

[chars]

|

AToM Manager High Availability recovery failed.

|

xconnect

|

LOG_STD_ACTION

|

XCONNECT-3-ILLEGAL

|

3-Error

|

[chars]

|

An illegal event has been processed by the xconnect subsystem.

|

xconnect

|

LOG_STD_NO_ACTION

|

XCONNECT-3-CONFIG

|

3-Error

|

[chars]

|

An invalid xconnect configuration or an error in processing xconnect configuration has occurred.

|

xconnect

|

LOG_STD_NO_ACTION

|

XCONNECT-5-REDUNDANCY

|

5-Notice

|

[chars]

|

An event has occurred that has caused the xconnect redundancy facility to generate a switchover event to the specified backup member

|

xconnect

|

LOG_STD_NO_ACTION

|

XCONNECT-5-PW_STATUS

|

5-Notice

|

[chars]

|

An event has occurred that has caused the pseudowire to change status

|

xconnect

|

LOG_STD_NO_ACTION

|

XCONNECT-5-PW_STATUS_LOST

|

5-Notice

|

[chars]

|

The system is dropping PW_STATUS messages because the status queue is full

|

xconnect

|

LOG_STD_NO_ACTION

|

XCONNECT-4-VC_TYPE_INCOMPATIBLE

|

4-Warning

|

The 'vc type' command on pseudowire [chars]:[dec] is incompatible with xconnect [chars] ignored

|

The 'vc type' command is only intended to be used with VPLS. Use the 'interworking' command on xconnects in order to specify the type of VC for VPWS.

|

xconnect

|

"Unconfigure the 'vc type' command from the " "pseudowire interface or template and configure" "'interworking' on the xconnect."

|

AC-3-AC_WS_REGISTER

|

3-Error

|

L2VPN WS registration failed for [chars]

|

An error was encountered when attempting to register the specified Attachment Circuit type with the Layer 2 Virtual Private Network Wire Service facility.

|

ac

|

LOG_STD_ACTION

|

AC-3-AC_SANITY

|

3-Error

|

[chars]

|

A unexpected sanity check failed during Attachment Circuit processing.

|

ac

|

LOG_STD_ACTION

|

AC-3-L2SS_NULL_CONTEXT

|

3-Error

|

Encountered a NULL context in [chars]

|

Encountered a NULL context in L2SS Manager.

|

ac

|

LOG_STD_ACTION

|

AC-3-L2SS_WRONG_KEYS

|

3-Error

|

Wrong set of keys in [chars] message

|

SIP sends a wrong set of keys to L2SS Manager.

|

ac

|

LOG_STD_ACTION

|

AC-3-L2SS_UNEXPECTED

|

3-Error

|

Received unexpected [chars] message

|

L2SS received unexpected message.

|

ac

|

LOG_STD_ACTION

|

AC-3-L2SS_BAD_HANDLE

|

3-Error

|

Corrupted L2SS handle [[hec]].

|

An internal L2SS Manager occurred.

|

ac

|

LOG_STD_ACTION

|

AC-3-ACMGR_XDM_CREATE

|

3-Error

|

Failed to create XDM - rc [dec]

|

Attachment Circuit Manager was unable to create a Dispatch Manager instance for event handling.

|

ac

|

LOG_STD_ACTION

|

AC-3-ACMGR_INVALID_MSG

|

3-Error

|

Received [chars]

|

Attachment Circuit Manager receives invalid message.

|

ac

|

LOG_STD_ACTION

|

AC-3-ACMGR_MISSED_CIRCUIT

|

3-Error

|

Circuit info missing in [chars] message.

|

AC Manager received message with missing circuit info

|

ac

|

LOG_STD_ACTION

|

AC-3-ACMGR_INVALID_HDL

|

3-Error

|

Received invalid [chars] handle

|

Attachment Circuit Manager receives invalid handle.

|

ac

|

LOG_STD_ACTION

|

EVPN-5-VC_STATUS

|

5-Notice

|

EVPN[[dec] [dec]/[dec]]: VC state [chars]

|

An event has occurred that has caused the vc to change status

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

EVPN-5-PEER_STATUS

|

5-Notice

|

Peer [chars] [chars] is [chars]

|

An event has occurred that has caused the peer to change status

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

EVPN-3-DUP_MAC

|

3-Error

|

Duplicate [chars]MAC address [enet] EVI [dec] [chars] [dec] detected on [chars] and [chars]

|

EVPN has detected a duplicate MAC address in the network. This occurs when the same MAC address is learned from both a local port and a remote device more than N times within M seconds where N is the configured MAC duplication limit which defaults to 5 and M is the configured MAC

|

evpn-mgr

|

"Locate and remove the duplicate MAC address then use the command " "'clear l2vpn evpn mac duplicate <bridge domain ID> <MAC address>' to " "resume MAC learning for that address."

|

EVPN-3-DUP_IP

|

3-Error

|

Duplicate IP address [chars] EVI [dec] [chars] [dec] detected on [chars] and [chars]

|

EVPN has detected a duplicate IP address in the network. This occurs when the same IP address is learned from multiple different MAC addresses more than N times within M seconds where N is the configured IP duplication limit which defaults to 5 and M is the configured IP

|

evpn-mgr

|

"Locate and remove the duplicate IP address then use the command " "'clear l2vpn evpn ip duplicate <bridge domain ID> <IP address>' to " "resume IP learning for that address."

|

EVPN-5-DUP_CLEAR_MAC

|

5-Notice

|

Cleared duplicate MAC address [enet] EVI [dec] [chars] [dec]

|

EVPN has cleared the duplicate condition on a MAC address that was previously detected as a duplicate.

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

EVPN-5-DUP_CLEAR_IP

|

5-Notice

|

Cleared duplicate IP address [chars] EVI [dec] [chars] [dec]

|

EVPN has cleared the duplicate condition on a IP address that was previously detected as a duplicate.

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

EVPN-3-CORE_ISOLATION

|

3-Error

|

Bringing down multi-homing access interface [chars]

|

EVPN is bringing down the multi-homing access interface due to core isolation failure detected.

|

evpn-mgr

|

"Diagnose and recover from core isolation failure then EVPN will bring " "the multi-homing access interface up automatically."

|

EVPN-5-CORE_CONNECTED

|

5-Notice

|

Bringing up multi-homing access interface [chars]

|

EVPN has recovered from a core isolation failure and is bringing up the multi-homing access interface.

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

EVPN-3-INTERNAL

|

3-Error

|

Internal error: [chars]

|

An internal software error has occurred.

|

evpn-mgr

|

LOG_STD_ACTION

|

EVPN-3-MISSING_MCAST_GROUP

|

3-Error

|

Missing multicast group configuration for L2 VNI [dec]

|

A Layer 2 VNI used for EVPN must have an associated multicast group for Broadcast Unknown Unicast and Multicast traffic when static replication is configured.

|

evpn-mgr

|

"Correct the configuration by adding the " "mcast-group keyword to the 'member vni' command " "in the NVE interface sub-mode."

|

EVPN-3-INCOMPATIBLE_MCAST_GROUP

|

3-Error

|

Incompatible multicast group configuration for L2 VNI [dec]

|

A Layer 2 VNI used for EVPN must have not an associated multicast group for Broadcast Unknown Unicast and Multicast traffic when ingress replication is configured.

|

evpn-mgr

|

"Correct the configuration by removing the " "mcast-group keyword from the 'member vni' command " "in the NVE interface sub-mode."

|

EVPN-3-INCOMPATIBLE_REPLICATION

|

3-Error

|

Incompatible replication configuration for EVI [dec] [chars] [dec]

|

An EVPN instance with MPLS encapsulation must not be configured if the replication type is static.

|

evpn-mgr

|

"Correct the configuration by changing the " "replication type configuration to ingress."

|

EVPN-3-UNSUPPORTED_MIX_ENCAP

|

3-Error

|

EVIs with different encapsulation types are not supported in the same Ethernet Segment[[chars]]

|

All EVPN instances associated with an Ethernet Segment must have the same encapsulation type.

|

evpn-mgr

|

"Correct the configuration by changing the encapsulation type of the " "EVPN instances associated with the Ethernet Segment to be the same."

|

EVPN-3-ES_ENCAP_MISMATCH

|

3-Error

|

ES route with encapsulation mismatch received from [chars]/[chars]

|

Local and remote EVPN instances must have the same encapsulation type.

|

evpn-mgr

|

"Correct the configuration by changing the encapsulation type of local " "or remote EVPN instance"

|

EVPN-3-MAX_PEERS_EXCEEDED

|

3-Error

|

Maximum number of peers [dec] exceeded for Ethernet Segment [chars] in

|

EVPN has received a peer nexthop update from BGP which would push the number of peers in the Ethernet Segment past the supported limit for single-active redundancy mode. The newly discovered peer will not be added to the peer list so as not to impact current peering and designated forwarder election results.

|

evpn-mgr

|

"Take one of the PE's out of the Ethernet Segment by modifying or " "removing its ESI configuration. If it's a PE already peering need to " "toggle the access interface or reconfigure ESI on the newly discovered " "peer to ensure it is re-advertised."

|

EVPN-3-MAX_PEERS_EXCEEDED_ES_DISABLED

|

3-Error

|

Maximum number of peers [dec] exceeded for Ethernet Segment [chars] in

|

EVPN has received a peer nexthop update from BGP which would push the number of peers in the Ethernet Segment past the supported limit for single-active redundancy mode. The Ethernet Segment will be disabled.

|

evpn-mgr

|

"Take one of the PE's out of the Ethernet Segment by modifying or " "removing its ESI configuration. If it's a PE already peering need to " "toggle the access interface or reconfigure ESI on the newly discovered " "peer to ensure it is re-advertised."

|

EVPN-5-ES_LOCAL_RED_MOD_CHANGE_NOT_ALLOWED

|

5-Notice

|

Local redundancy mode change is not allowed for Ethernet Segment [chars] because it has two or more forwarders.

|

Local redundancy mode change is not allowed for Ethernet Segments with two or more forwarders. Configuration is updated while local redundancy mode is kept unchanged. Local redundancy mode will be updated when the number of forwarders drops to less than two.

|

evpn-mgr

|

"Reduce the number of forwarders to less than two to allow local " "redundancy mode change."

|

EVPN-5-ES_LOCAL_RED_MOD_CHANGED

|

5-Notice

|

Local redundancy mode has been changed to [chars] for Ethernet Segment [chars].

|

An event has occurred that has caused local redundancy mode to change.

|

evpn-mgr

|

LOG_STD_NO_ACTION

|

CONFIG-3-VFI

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ILLEGAL-3-VFI

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

VFI_STATUS_CHANGED-5-VFI

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

VFI_REDUNDANCY_STATUS_CHANGED-5-VFI

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

XDM_CREATE-3-VFI

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CONSISTENCY-3-ATOM_TRANS

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

CONFIG-4-ATOM_TRANS

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IMPOSITION_DISABLED-5-ATOM_TRANS

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IMPOSITION_ENABLED-5-ATOM_TRANS

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DISPOSITION_ENABLED-5-ATOM_TRANS

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

DISPOSITION_DISABLED-5-ATOM_TRANS

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

LABEL_ALLOC_FAIL-3-ATOM_TRANS

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INIT_FAIL-3-ATOM_TRANS

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

XDM_CREATE-3-ATOM_TRANS

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

UPDATE-3-ATOM_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

RECOVERY-3-ATOM_HA

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

ILLEGAL-3-XCONNECT

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

CONFIG-3-XCONNECT

|

3-Error

|

ERRMSG_FLAG_TRACEBACK

|

-

|

-

|

-

|

REDUNDANCY-5-XCONNECT

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PW_STATUS-5-XCONNECT

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PW_STATUS_LOST-5-XCONNECT

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

L2VPN_GLOBAL_OP-5-XCONNECT

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

XDM_CREATE-3-XCONNECT

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

API_FAILED-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SHUTDOWN-6-L2VPN

|

6-Information

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SHUTDOWN_REQUEST_FAILED-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_BIND-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_DROP-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_REG-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_RECV-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_SEND-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

MTS_Q-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PTHREAD_CREATE-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

INVALID_MSG-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

PPM_REQ_FAILED-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IF_SET_CFG_RESP_FAILED-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IF_PW_LIMIT_EXCEEDED-5-L2VPN

|

5-Notice

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IF_MULTIPLE_SVC_ASSOC-4-L2VPN

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

IF_L3_SVC_ASSOC-4-L2VPN

|

4-Warning

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

SEQNO_SYNC_FAILED-3-L2VPN

|

3-Error

|

ERRMSG_NOFLAGS

|

-

|

-

|

-

|

EAP-2-PROCESS_ERR

|

2-Critical

|

[chars]

|

This is critical condition where the router could not perform EAP\n\ process related operation.

|

eap

|

"Reload the device."

|

EAP-6-MPPE_KEY

|

6-Information

|

IP=[chars]| MPPE_RECV_KEY_LENGTH=[dec]

|

This messages informs that the router received MPPE KEY for the specified\n\ host.

|

eap

|

"No action is required."

|

EAP-4-BADPKT

|

4-Warning

|

IP=[inet]| HOST=[chars]

|

This messages informs that the router received an invalid or malformed\n\ EAP packet from the specified host.

|

eap

|

"Check specified host for EAP operation."

|

msg_ACCESS_SESSION-3-TRACE_INIT_FAIL

|

3-Error

|

Initialization failed with code: [dec]

|

Failed to initialize access-session trace.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

msg_ACCESS_SESSION-3-TRACE_REG_FAIL

|

3-Error

|

Component [chars] registration failed. Error code: [dec]

|

Component failed to register with access-session trace

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-START

|

5-Notice

|

Starting '[chars]' for client [enet] on Interface [chars] AuditSessionID [chars]

|

Starting an authentication method

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-SUCCESS

|

5-Notice

|

Authorization succeeded for client [enet] on Interface [chars]

|

Authorization was successful.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-FAIL

|

5-Notice

|

Authorization failed or unapplied for client [enet] on Interface [chars]

|

Authorization was unsuccessful.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-VLANASSIGN

|

5-Notice

|

VLAN [dec] assigned to Interface [chars] AuditSessionID [chars]

|

VLAN assignment

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-SECURITY_VIOLATION

|

5-Notice

|

Security violation on the interface [chars] new MAC address [enet] is seen.

|

A host on the specified interface is attempting to gain access into the network or is trying to authenticate in a host mode that does not support the number of hosts attached. This is treated as a security violation and the port has been error-disabled.

|

dot1x-ios

|

"Ensure that the port is configured to support the " "number of hosts attached. Enter the " "<cmdbold>shutdown<nocmdbold> command followed by " "<cmdbold>no shutdown<nocmdbold> command to restart " "the port."

|

AUTHMGR-7-FAILOVER

|

7-Debug

|

Failing over from '[chars]' for client [chars] on Interface [chars]

|

Failing over from the current authentication method

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-7-STOPPING

|

7-Debug

|

Stopping '[chars]' for client [enet] on Interface [chars] AuditSessionID [chars]

|

Stopping the current authentication method

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-7-NOMOREMETHODS

|

7-Debug

|

Exhausted all authentication methods for client [chars] on Interface [chars]

|

All available authentication methods have been tried

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-MACMOVE

|

5-Notice

|

MAC address [enet] moved from Interface [chars] to Interface [chars]

|

Client has moved to a new interface without logging off on the previous one.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-5-MACREPLACE

|

5-Notice

|

MAC address [enet] on Interface [chars] is replaced by MAC [enet]

|

A new client has triggered a violation causing an existing client to be replaced

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-4-UNAUTH_MOVE

|

4-Warning

|

[chars] MAC address [enet] from [chars] to [chars]

|

Move while not authenticated on old IDB

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-4-ILLEGAL_TRACE_REQ

|

4-Warning

|

Component ID [dec] not registered.

|

Attempt to log a message with unregistered ID.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

AUTHMGR-0-CONFIG_CORRUPT

|

0-Emergency

|

Checksummed interface configuration corruption detected.

|

Interface configuration field was modified unexpectedly.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

ACCESS_SESSION-3-TRACE_INIT_FAIL

|

3-Error

|

Initialization failed with code: [dec]

|

Failed to initialize access-session trace.

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

ACCESS_SESSION-3-TRACE_REG_FAIL

|

3-Error

|

Component [chars] registration failed. Error code: [dec]

|

Component failed to register with access-session trace

|

dot1x-ios

|

LOG_STD_NO_ACTION

|

MAB-5-SUCCESS

|

5-Notice

|

Authentication successful for client [chars] on Interface [chars]

|

Authentication was successful.

|

-

|

LOG_STD_NO_ACTION

|

MAB-5-FAIL

|

5-Notice

|

Authentication failed for client [chars] on Interface [chars]

|

Authentication was unsuccessful.

|

-

|

LOG_STD_NO_ACTION

|

DOT1X-5-SUCCESS

|

5-Notice

|

Authentication successful for client [chars] on Interface [chars]

|

Authentication was successful.

|

-

|

LOG_STD_NO_ACTION

|

DOT1X-5-FAIL

|

5-Notice

|

Authentication failed for client [chars] on Interface [chars]

|

Authentication was unsuccessful.

|

-

|

LOG_STD_NO_ACTION

|

DOT1X-5-RESULT_OVERRIDE

|

5-Notice

|

Authentication result overridden for client [chars] on Interface [chars]

|

Authentication result was overridden

|

-

|

LOG_STD_NO_ACTION

|

DOT1X-4-PROC_START_ERR

|

4-Warning

|

Dot1x unable to start.

|

The system failed to create the Dot1x process.

|

-

|

"Restart Dot1x process by entering <cmd>dot1x " "system-auth-control<cmd> command. If this message " "recurs Reload the device."

|

DOT1X-4-UNKN_ERR

|

4-Warning

|

An unknown operational error occurred.

|

The Dot1x process cannot operate due to an internal system error.

|

-

|

"Reload the device"

|

DOT1X-4-MEM_UNAVAIL

|

4-Warning

|

Memory was not available to perform the 802.1X action. AuditSessionID [chars]

|

Insufficient system memory is available to perform the Dot1x Authentication.

|

-

|

"Reduce other system activity to ease memory " "demands. If conditions warrant upgrade to " "a larger memory configuration."

|

DOT1X-6-INFO_EAPOL_PING_RESPONSE

|

6-Information

|

The interface [chars] has an 802.1x capable client with MAC [enet]

|

An EAPOL ping was sent out on this port to determine 802.1x readiness of the client attached. An EAPOL response has been received by the device such as a PC.

|

802.1x

|

"No action required."

|

DOT1X-5-IGNORE_LARGER_EAPOL

|

5-Notice

|

EAPOL packet size[dec] to be sent is larger than MTU

|

Targetted EAPOL packet size is larger than mtu size of the port on which client is connected and hence ignoring the packet to be sent out

|

802.1x

|

"Configure AAA server to fragement eap-method" " data so that EAPOL size is smaller than interface MTU size"

|

EPM-6-ACL_CONFIG_ERROR

|

6-Information

|

ACL NAME '[chars]' | ACE SEQUENCE %ld | RESULT FAILURE | REASON '[chars]'

|

This message indicates that adding an ACE to the specified ACL\n\ was ignored because of wrong configuration

|

pem

|

"Change ACE configuration for the specifed ACL"

|

EPM-6-AUTH_ACL

|

6-Information

|

POLICY [chars]| EVENT [chars]

|

This message indicates a AUTH_DEF_ACL or AUTH_DEF_ACL_OPEN has been \n\ applied or removed

|

pem

|

"No action required"

|

EPM-3-SEND_MSG_FAILURE

|

3-Error

|

Process send msg failure for session hdl [hec] [chars]

|

This message indicates a process send msg failure

|

eedge-epm

|

"No action required"

|

MSP_ISSU-2-INIT

|

2-Critical

|

MSP ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The MSP ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

msi-proxy

|

LOG_STD_ACTION

|

MSP_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

MSP ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The MSP ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the MSP state between the active device and the standby device is not identical.

|

msi-proxy

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

MSP_ISSU-3-MSG_NOT_OK

|

3-Error

|

MSP ISSU client 'Message Type [dec]' is not compatible

|

The MSP ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

msi-proxy

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

MSP_ISSU-3-MSG_SIZE

|

3-Error

|

MSP ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The MSP ISSU client failed to calculate the MTU for the specified message. The MSP ISSU client is not able to send the message to the standby device.

|

msi-proxy

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

MSP_ISSU-3-INVALID_SESSION

|

3-Error

|

MSP ISSU client does not have a valid registered session.

|

The MSP ISSU client does not have a valid registered session.

|

msi-proxy

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

MSP_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

MSP ISSU client failed to register session information. Error: [dec] [chars]

|

The MSP ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

msi-proxy

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

MSP_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

MSP ISSU client failed to unregister session information. Error: [dec] [chars]

|

The MSP ISSU client failed to unregister session information.

|

msi-proxy

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

MSP_ISSU-2-SESSION_NEGO

|

2-Critical

|

MSP ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The MSP ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

msi-proxy

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

MSP_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

MSP ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The MSP ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

msi-proxy

|

"show logging and show checkpoint client"

|

MSP_ISSU-2-GET_BUFFER

|

2-Critical

|

MSP ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The MSP ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

msi-proxy

|

"show logging and show checkpoint client"

|

MSP_ISSU-3-MSG_NOT_COMPATIBLE_WITH_PEER

|

3-Error

|

'Message Type [dec]' is not supported by MSP ISSU client at peer

|

The MSP ISSU client at the peer supervisor is not compatible for this message type. The MSP client will be marked as incompatible with the peer.

|

msi-proxy

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

MSP_ISSU-3-CAP_NOT_COMPATIBLE

|

3-Error

|

MSP ISSU client capability exchange result incompatible.

|

The MSP ISSU client capability exchange have negotiated as incompatible with the peer.

|

msi-proxy

|

"show issu negotiated capability <Session_ID>"

|

MSP_ISSU-3-CAP_INVALID_SIZE

|

3-Error

|

MSP ISSU client capability list is empty.

|

The MSP ISSU client capability exchange list size is invalid.

|

msi-proxy

|

"show issu capability entires <Client_ID>"

|

RG_MEDIA-3-NOPROCESS

|

3-Error

|

Unable to create process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

RG_MEDIA-3-NOSOCKET

|

3-Error

|

Unable to open socket

|

The system was unable to initialize an IP connection for RG Protocol

|

rg-infra

|

"Make sure that there is at least one interface configured to run " "IP."

|

RG_MEDIA-4-BADSEQ

|

4-Warning

|

Group [dec]: Sequence number larger than expected - indicates packet loss

|

Sequence number expected from peer is too big this usually indicates packet loss

|

rg-infra

|

"Check for connectivity problems between the 2 peers."

|

RG_MEDIA-3-INVALIDPLATFORM

|

3-Error

|

Unsupported Platform

|

The peer platform is unsupported as a RG-pair

|

rg-infra

|

"Only like platforms can be configured as a RG pair."

|

RG_MEDIA-3-TIMEREXPIRED

|

3-Error

|

RG id [dec] Hello Timer Expired.

|

This router did not receive hello message from the peer within the configured hold time. This may result in a role change.

|

rg-infra

|

"Enter <CmdBold>show tech-support<NoCmdBold> " "<CmdBold>show history<NoCmdBold> commands collect " "all the information and error message and report it " "to your technical support representative."

|

RG_PROTOCOL-3-NOPROCESS

|

3-Error

|

Unable to create process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

RG_PROTOCOL-5-ROLECHANGE

|

5-Notice

|

RG id [dec] role change from [chars] to [chars]

|

RG role Init/Standby/Active has been changed

|

rg-infra

|

LOG_STD_NO_ACTION

|

RG_PROTOCOL-3-UNEXPECTEDACTIVE

|

3-Error

|

RG id [dec] unexpected Active peer [inet]

|

-

|

rg-infra

|

"If this is not a transient state check for connectivity problems " "or inconsistency of rg protocol timer configuration between " "the peers"

|

RG_PROTOCOL-4-UNEXPECTEDSTANDBY

|

4-Warning

|

RG id [dec] unexpected Standby peer [inet]

|

-

|

rg-infra

|

"If this is not a transient state check for connectivity problems " "or inconsistency of rg protocol timer configuration between " "the peers"

|

RG_TRANSPORT-3-NOPROCESS

|

3-Error

|

Unable to create process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

RG_TRANSPORT-3-TRANSFAIL

|

3-Error

|

Negotiation failure with error code: [dec]

|

The query_status in msg is not RG_TRANS_SUCCESS

|

rg-infra

|

"Make sure that there are no configuration errors."

|

RG_VP-3-NOPROCESS

|

3-Error

|

Unable to create process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

RG_VP-6-STANDBY_READY

|

6-Information

|

RG group [dec] Standby router is in SSO state

|

Indicates standby readiness

|

rg-infra

|

LOG_STD_NO_ACTION

|

RG_VP-6-BULK_SYNC_DONE

|

6-Information

|

RG group [dec] BULK SYNC to standby complete.

|

Indicagtes Standby bulk sync complete

|

rg-infra

|

LOG_STD_NO_ACTION

|

RG_AR-3-NOPROCESS

|

3-Error

|

Unable to create process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

RG_AR-3-NOPEER

|

3-Error

|

Peer does not exist for RG ID = [dec] with error code = [dec]

|

-

|

-

|

-

|

RG_FAULTS-6- PRICHANGE

|

6-Information

|

RG Infra RG[[dec]] Priority update. new priority [[dec]] old priority [[dec]] [chars]

|

The runtime priority of the group was updated

|

rg-infra

|

"Look at rg_infra trace for the cause for priority change"

|

RG_FAULTS-6- PRICONFCHANGE

|

6-Information

|

RG Infra RG[[dec]] Priority configuration changed. New runtime priority:[[dec]]

|

The configured priority changed runtime priority was affected

|

rg-infra

|

"No action need to be taken"

|

RG_FAULTS-3-NOPROCESS

|

3-Error

|

Unable to create a new process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

rg-infra

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

SADB-4-TREE_CORRUPTED

|

4-Warning

|

SADB : AVL Tree got corrupted

|

SADB's one of the AVL Trees got corrupted

|

eedge-policy

|

LOG_STD_NO_ACTION

|

LSLIB-3-INIT

|

3-Error

|

Unable to initialize LS LIB. [chars]

|

A software error occurred during initialization.

|

ls-lib

|

LOG_STD_ACTION

|

LSLIB-3-INTERNAL

|

3-Error

|

[chars]

|

An internal software error occurred.

|

ls-lib

|

LOG_STD_ACTION

|

LSLIB-4-EOD

|

4-Warning

|

[chars]

|

An LS LIB producer did not send EOD or an LS LIB consumer did not read EOD

|

ls-lib

|

LOG_STD_NO_ACTION

|

LSLIB-4-ATTR_MERGE

|

4-Warning

|

[chars]

|

An attribute of a node or a link or a prefix does not contain values from all groups LSA in case of OSPF and LSP in case of ISIS of an LS LIB producer

|

ls-lib

|

LOG_STD_ACTION

|

SR-3-SR_INTERNAL_ERR

|

3-Error

|

[chars]

|

SR_INT_ERR_EXPLANATION

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

SR-3-SR_GB_CREATE_ERR

|

3-Error

|

Error Creating SR GB start [dec] end [dec]

|

Error creating sr gb

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

SR-3-SR_LB_CREATE_ERR

|

3-Error

|

Error Creating SR LB start [dec] end [dec]

|

Error creating sr lb

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

SR-6-SR_STATE_LOG

|

6-Information

|

Segment Routing MPLS [chars]

|

Segment Routing MPLS State

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

SR-6-SR_LABEL_RANGE_LOG

|

6-Information

|

Segment Routing MPLS [chars]

|

Segment Routing MPLS Label Range Insufficient

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

OMP_AGENT-3-TREE_INSERT_FAIL

|

3-Error

|

Topo-id 0x[hec] - Tree insertion failure for [chars].

|

Internal error - AVL tree insertion for specified object failed.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-3-TREE_DELETE_FAIL

|

3-Error

|

Topo-id 0x[hec] - Tree deletion failure for [chars].

|

Internal error - AVL tree deletion for specified object failed.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-3-VPN_CONVERT_FAIL

|

3-Error

|

Topo-id 0x[hec] - VPN Conversion failure for [chars].

|

Internal error - Topology to VPN conversion failure for specified object.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-3-VPN_NOT_FOUND

|

3-Error

|

Topo-id 0x[hec] - VPN for [chars] topo-id not found.

|

Internal error - VPN for the specified object's topology should exist but doesn't.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-3-MCAST_NO_REPL

|

3-Error

|

No replicator selected for VPN-%lld

|

SDWAN Multicast is configured but a reachable multicast replicator is not available.

|

-

|

"Assure an SDWAN multicast replicator is " "configured and reachable."

|

OMP_AGENT-3-MCAST_REPL_ADD_FAIL

|

3-Error

|

Topo-id: 0x[hec] - SDWAN multicast replicator [inet] addition failed.

|

Intenal error - SDWAN multicast replicator could not be added.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-3-MCAST_REPL_DELETE_FAIL

|

3-Error

|

Topo-id: 0x[hec] - SDWAN multicast replicator [inet] deletion failed.

|

Internal error -SDWAN multicast replicator could not be deleted.

|

cedge-routing

|

LOG_STD_SH_TECH_ACTION

|

OMP_AGENT-4-MCAST_JOIN_COUNT_OFF

|

4-Warning

|

Topo-id 0x[hec] - [chars] C-Multicast route count off for SDWAN router [inet] joins: [dec] prunes: [dec]

|

SDWAN multicast count of active joins is off as it should never be negative.

|

cedge-routing

|

"This can occur during transient conditions and " "should are not indicative of a failure unless " "there is also an SDWAN multicast outage."

|

OMP_AGENT-3-MCAST_SPT_ONLY_MISMATCH

|

3-Error

|

Multicast spt-only [chars]abled locally and [chars]abled on SDWAN router [inet] in VPN-%lld

|

SDWAN Multicast spt-only mode must be configured consistently for all SDWAN multicast routers in the VPN. Failure to do will prevent Any Source Multicast ASM from functioning properly.

|

-

|

"Assure an SDWAN multicast spt-only mode is " "configured consistently."

|

ISISL2-3-MCAST_RT_UPD_REQ_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: Multicast RT [dec] [chars] [chars]: Failed to send the

|

ISISL2 client failed to send the Multicast route update request to MLMRIB

|

ISISL2_DDTS_COMPONENT

|

LOG_STD_ACTION

|

ISISL2-3-UNICAST_RT_UPD_REQ_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: Unicast RT [dec] [chars]: Failed to send the

|

ISISL2 client failed to send Unicast route update request to MLURIB

|

ISISL2_DDTS_COMPONENT

|

LOG_STD_ACTION

|

ISISL2-3-UNICAST_RT_UPD_REP_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: [chars] client receives the response of Unicast RT [chars] message with code:[dec] topoid:[dec]

|

ISISL2 client receives the response of Unicast RT update failure

|

ISISL2_DDTS_COMPONENT

|

LOG_STD_ACTION

|

ISISL2-3-MCAST_RT_UPD_REP_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: [chars] client receives the response of Multicast RT [chars] message with code:[dec] topoid:[dec]

|

ISISL2 client receives the response of Multicast RT update failure

|

ISISL2_DDTS_COMPONENT

|

LOG_STD_ACTION

|

ISISL2-3-UNICAST_EVENT_UPD_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: [chars] client failed to send Unicast event [dec] [dec] update request with error [chars]

|

-

|

-

|

-

|

ISISL2-3-MCAST_EVENT_UPD_FAILURE

|

3-Error

|

[chars]-RIBInfo[chars]: [chars] client failed to send Multicast event [dec] [dec] update request with error [chars]

|

-

|

-

|

-

|

RIP-3-NOSOCKET

|

3-Error

|

Unable to open socket

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

BGP-2-INSUFMEM

|

2-Critical

|

Insufficient memory for [chars] entry

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

BGP-3-EXTCOMMLIST_REFCOUNT_WRAPPING

|

3-Error

|

Extcommlist refcount [chars] wrapping

|

-

|

bgp

|

-

|

BGP-3-RADIXINIT

|

3-Error

|

Radix trie initialization failed

|

Initialization of the radix tree could not be accomplished because of\n\ a low memory condition.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

BGP-3-BADMASK

|

3-Error

|

Attempt to install route for [inet] without valid mask in [chars]

|

A route can not be installed without a valid mask.

|

-

|

LOG_STD_ACTION

|

BGP-6-NEXTHOP

|

6-Information

|

Invalid next hop [inet] received from [chars]: [chars]

|

The remote BGP peer sent in a route with an illegal next hop.The given\n\ route was ignored.

|

-

|

LOG_STD_NO_ACTION

|

BGP-6-MSGDUMP_LIMIT

|

6-Information

|

unsupported or mal-formatted message received from [chars]: \n[chars]

|

-

|

-

|

-

|

BGP-6-MALFORMEDATTR

|

6-Information

|

Malformed attribute in [chars]

|

-

|

-

|

-

|

BGP-6-MALFORMED_ATTR_SET

|

6-Information

|

Malformed attribute attr-set received from [chars]

|

-

|

-

|

-

|

BGP-6-NOT_SUPPORTED_NEXTHOP

|

6-Information

|

V6 nexthop not supported for afi/safi [dec]/[dec]

|

The remote BGP peer sent in a route with an invalid optional transitive attribute.

|

-

|

"This information message appears as router detects malformed\n\ optional attributes in BGP updates. However frequent occurrences\n\ of such event should be investigated."

|

BGP-6-ASPATH

|

6-Information

|

[chars] AS path [chars] received from [chars]: [chars]

|

-

|

-

|

-

|

BGP-6-ATTR_FLAG

|

6-Information

|

BGP update error: [chars] Wrong flag 0x[hec] received for [chars] attribute fixed by error handling

|

-

|

-

|

-

|

BGP-6-ATTR_DUP

|

6-Information

|

BGP update error: [chars] Duplicate [chars] attribute dropped by error handling

|

-

|

-

|

-

|

BGP-6-ATTR_WRONG_LEN

|

6-Information

|

BGP update error: [chars] Wrong length [dec] for [chars] dropped by error handling

|

-

|

-

|

-

|

BGP-6-ATTR_MISSING

|

6-Information

|

BGP update error: [chars] Missing mandatory attribute treat-as-withdraw by error handling

|

-

|

-

|

-

|

BGP-3-ADDROUTE

|

3-Error

|

Unable to add route for [chars] to radix trie

|

An addition to the radix trie could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-DELROUTE

|

3-Error

|

Unable to remove route for [chars] from radix trie

|

A deletion from the radix trie could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-ADDNETWORK

|

3-Error

|

Unable to add network for [chars] to radix trie

|

An addition to the radix trie could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-DELNETWORK

|

3-Error

|

Unable to remove network for [chars] from radix trie

|

A deletion from the radix trie could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-ADDBLOCK

|

3-Error

|

Unable to add blocked dynamic peer [chars]

|

Not able to save the specified data due to an error

|

-

|

LOG_STD_ACTION

|

BGP-3-DELBLOCK

|

3-Error

|

Unable to remove blocked dynamic peer [chars]

|

Not able to remove the specified data due to an error

|

-

|

LOG_STD_ACTION

|

BGP-3-ADDCID

|

3-Error

|

Unable to add Cluster ID [chars].

|

A addition to a cluster ID structure could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-DELCID

|

3-Error

|

Unable to remove Cluster ID [chars].

|

A deletion of a cluster-id could not be completed because\n\ of an error.

|

-

|

LOG_STD_ACTION

|

BGP-3-MUTEX

|

3-Error

|

Waiting for turn to execute after [dec] seconds.

|

-

|

-

|

LOG_STD_ACTION

|

BGP-3-ENHANCED_REFRESH_STALEPATH

|

3-Error

|

Net [chars] from bgp neighbor [chars][chars][chars] [chars] is stale after [chars] rate-limited

|

-

|

-

|

-

|

BGP-3-REFRESH_STALEPATH_COUNT

|

3-Error

|

[dec] stale-path[chars] deleted from bgp neighbor [chars][chars][chars] [chars] after [chars]

|

BGP peers are not consistent with each other.

|

-

|

"BGP peers are not consistent with each other report it to your\n\ technical support representative.."

|

BGP-3-DELPATH

|

3-Error

|

Attempted to delete path from an empty net for [chars]

|

A BGP path could not be deleted because of an error.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

BGP-3-RIBOUT_INCONSISTENCY

|

3-Error

|

Net [chars] in [chars][chars][chars] has rib-out inconsistency for update-group [dec] [chars]- outbound policy [chars] rib-out [chars] [chars][chars]

|

Bgp peers are not consistent with each other.

|

-

|

"Track the net copy the error message exactly as it appears and \n\ report it to your technical support representative."

|

BGP-3-NH_LABEL_INCONSISTENCY

|

3-Error

|

Net [chars] has Nexthop-Label inconsistency

|

Bgp peers are not consistent with each other.

|

-

|

"Track the net copy the error message exactly as it appears and \n\ report it to your technical support representative."

|

BGP-5-ADJCHANGE

|

5-Notice

|

neighbor [chars][chars][chars][chars] [chars]

|

A BGP neighbor has either come up or gone down. The message\n\ describes the change for it. This message appears only if the \n\ <Bold>log-neighbor-changes<nobold> command is configured for\n\ the BGP process.

|

-

|

"This informational message normally appears as routers and\n\ BGP neighbors go up or down. However unexpected neighbor loss\n\ might indicate high error rates or high packet loss in the\n\ network and should be investigated."

|

BGP-3-NOTIFICATION

|

3-Error

|

[chars]

|

An error condition has been detected in the BGP session. A\n\ NOTIFICATION is being sent/received and the session will be reset.\n\ This message appears only if the <Bold>log-neighbor-changes<nobold> \n\ command is configured for the BGP process.

|

bgp

|

"This message represents an error in the session and its origin \n\ should be investigated. If the error is reported periodically copy\n\ it exactly as it appears and report it to your technical support \n\ representative."

|

BGP-3-NOTIFICATION_MANY

|

3-Error

|

[chars]

|

Notification sent to all the neighbors of the speaker.\n\ This message appears typically after doing 'clear ip bgp *'.

|

bgp

|

"If the error is unexpected report it to your technical support \n\ representative."

|

BGP-5-NBR_RESET

|

5-Notice

|

Neighbor [chars] reset [chars]

|

A BGP neighbor has been marked for reset. After all of resources assigned \n\ for the neighbor are freed the adjacency will be cleared down.\n\ This message appears only if the <Bold>log-neighbor-changes<nobold> \n\ command is configured for the BGP process.

|

bgp

|

"This message represents an error in the session was not reset \n\ because of administrative action of other valid event like an interface \n\ flap. If no valid event is detected report it to your technical support\n\ representative."

|

BGP-4-RIDSYNC

|

4-Warning

|

BGP routes are redistributed to OSPF. For synchronization to work you must manually configure the BGP router-id to be the same as the OSPF router-id.

|

For synchronization to work BGP router-id must be the same as the\n OSPF router-id at all times that the router is up.

|

bgp

|

"If synchronization is turned on between one instance of OSPF\n" "and BGP make sure to manually configure a BGP router-id which\n" "is identical to the one of that particular OSPF instance."

|

BGP-5-VERSION_WRAP

|

5-Notice

|

bgp version wrapped of [chars]

|

The BGP table version has reached its maximum value and\n\ wrapped around. The message describes this event.

|

-

|

"This message is informational. However frequent occurrences\n\ of such event might indicate high error rates or high packet\n\ loss in the network and should be investigated."

|

BGP-5-SLOWPEER_DETECT

|

5-Notice

|

Neighbor [chars][chars][chars] [chars] has been detected as a slow peer.

|

The BGP neighbor has been detected as a slow peer.

|

-

|

"The reason that the neighbor can not consume BGP update messages at the " "required rate should be investigated. Possible causes could be network " "congestion or high load on the peer."

|

BGP-5-SLOWPEER_RECOVER

|

5-Notice

|

Slow peer [chars][chars][chars] [chars] has recovered.

|

The slow BGP peer has recovered.

|

-

|

"This message is informational. The slow-peer has recovered."

|

BGP-5-AGGRESSIVE_SCAN_TIME

|

5-Notice

|

bgp scan-time configuration less than [dec] seconds can cause high cpu usage by BGP Scanner.

|

bgp scan-time configuration less than 15 seconds can cause high cpu usage by BGP Scanner.

|

-

|

"bgp scan-time configuration less than 15 seconds can cause high cpu " "usage by BGP Scanner. It is recommended to monitor the cpu usage of " "BGP Scanner."

|

BGP-3-ORF_PFXLIST

|

3-Error

|

Received misformatted prefixlist ORF from [chars]

|

-

|

-

|

-

|

BGP-3-ORF_EXTCOMMLIST

|

3-Error

|

Received misformatted extcommunity list ORF from [chars]

|

The received prefixlist ORF is misformatted.

|

bgp

|

"Check the prefixlist ORF implementation on the neighboring router."

|

BGP-4-MAXPFX

|

4-Warning

|

Number of prefixes received from [chars][chars][chars] afi [dec] reaches [dec] max [dec]

|

-

|

-

|

-

|

BGP-3-MAXPFXEXCEED

|

3-Error

|

Number of prefixes received from [chars][chars][chars] afi [dec]: [dec] exceeds limit [dec]

|

-

|

-

|

-

|

BGP-4-AFIMPORT

|

4-Warning

|

[chars] prefixes imported to [chars] vrf reached the limit [dec]

|

Number of prefixes imported from other address-family to a vrf reached configured limit

|

bgp

|

"Check the number of imported prefixes from the address-family and " "verify if the limit should be increased or the ip vrf import " "route-map is configured correctly."

|

BGP-3-BADROUTEMAP

|

3-Error

|

Bad parameters in the route-map [chars] applied for [chars]

|

This means the route-map should be changed

|

bgp

|

"Correct the route-map"

|

BGP-3-NEGCOUNTER

|

3-Error

|

Prefix-accepted counter negative for peer [chars] prefix [chars]

|

The counter value for accepted prefixes is wrong and less than zero

|

bgp

|

"This is a rare situation and is a result of internal problem.\n\ Reset the session to correct it."

|

BGP-3-INSUFCHUNKS

|

3-Error

|

Insufficient chunk pools for [chars] requested size [dec]

|

The static chunk pools size are not correct.

|

bgp

|

"Collect chunk and bgp summary. This is an internal software issue"

|

BGP-6-BIGCHUNK

|

6-Information

|

Big chunk pool request [dec] for [chars]. Replenishing with malloc

|

-

|

-

|

-

|

BGP-3-BGP_INCONSISTENT

|

3-Error

|

[chars] Inconsistent [chars]

|

Inconsistency in the data structures

|

bgp

|

"This is a rare situation and is a result of internal problem."

|

BGP-3-MARTIAN_IP

|

3-Error

|

[chars] Martian prefix [chars] in [chars]

|

Invalid MPLS label found in the BGP message

|

bgp

|

"This indicates that there is some problem on the remote router"

|

BGP-4-VPNV4NH_MASK

|

4-Warning

|

Nexthop [inet] may not be reachable from neigbor [chars] - not /32 mask

|

We are sending a vpnv4 route to this IBGP neighbor the nexthop\n\ address is our loopback which does not have /32 mask we are\n\ using OSPF on this loopback and the OSPF network type of this\n\ interface is LOOPBACK. OSPF advertizes this address\n\ as a host route with mask /32 regardless what mask is configured.\n\msgdef_recommended_action Configure the loopback used as the next hop with ip host mask

|

-

|

-

|

BGP-4-VPN_NH_IF

|

4-Warning

|

Nexthop [chars] may not be reachable from neigbor [chars] - not a loopback

|

We are sending a vpn route to this IBGP neighbor and the nexthop is one\n\ of our directly connected physical interfaces.\n\ The label for the next hop address may be removed in the MPLS cloud\n\ one hop soon. Since the P routers don't have VPN information\n\ they don't know where to forward packets with the BGP label.\n\ This could break connectivity between VPN sites.

|

bgp

|

"Use loopback interfaces as the nexthops for vpn IBGP neighbors."

|

BGP-5-DAMPENING_HIGH_MAX_PENALTY

|

5-Notice

|

Maximum penalty [dec] is more than allowed maximum [dec].

|

Configured dampening parameters may not be feasible. Maximum penalty is more than allowed maximum. Dampening will be OFF.

|

bgp

|

"Depending on the value of maximum penalty adjust maximum suppress " "time. Since maximum penalty is more than allowed maximum reduce " "maximum suppress time. Maximum penalty should be greater than " "suppress penalty but less than maximum allowable penalty."

|

BGP-5-DAMPENING_LOW_MAX_PENALTY

|

5-Notice

|

Maximum penalty [dec] is less than suppress penalty [dec]

|

Configured dampening parameters may not be feasible. Maximum penalty is less than configured suppress penalty. Dampening will be OFF

|

bgp

|

"Depending on the value of maximum penalty adjust maximum suppress " "time. Since maximum penalty is less than suppress penalty increase " "maximum suppress time. Maximum penalty should be greater than " "suppress penalty but less than maximum allowable penalty."

|

BGP-5-DAMPENING_DECAY_TIME

|

5-Notice

|

Decay time from maximum penalty to suppress penalty is [dec] secs. Maximum penalty: [dec] suppress penalty: [dec]

|

Configured dampening parameters may not be feasible. Time window between maximum penalty and suppress penalty may be low.

|

bgp

|

"If you think decay time from maximum penalty to suppress penalty " "is too low increase half-life time or maximum penalty values."

|

BGP-4-MAX_EXTCOMM_EXCEED

|

4-Warning

|

Exceeded limit of [dec] extended communities per advertised prefix

|

An attempt was made to advertise a prefix with an extended\n\ community attribute containing more extended communities\n\ than the allowed limit.

|

bgp

|

"Reduce the configured number of Route Targets or other extended\n\ communities that will be added to prefix advertisements so that\n\ the limit is not exceeded"

|

BGP-4-NBRTRACK

|

4-Warning

|

Route Tracking failed on memory. Neighbor tracking for route-fall-over will stop

|

Route tracking system failed to allocate memory. Neighbor route fall-over will stop tracking neighbor routes.

|

bgp

|

"Route tracking system failed to allocate memory. Neighbor " "route fall-over will stop tracking neighbor routes so that " "it can give away some memory. If you think system is stable " "then reconfigure neighbor route fall-over. If you get this " "message neighbor route-fallover has been deconfigured."

|

BGP-4-BFD_NOT_ONEHOP

|

4-Warning

|

BFD is supported for single hop neighbors. [chars] is not single hop neighbor

|

BFD is supported for single hop neighbors. The configured neighbor is not a single hop hence BFD is not enabled

|

bgp

|

"Deconfigure BFD from BGP as multihop " "neighbors are not supported in BFD"

|

BGP-4-NORTRID

|

4-Warning

|

BGP could not pick a router-id. Please configure manually.

|

BGP router-id has not been manually configured and BGP is unable to allocate a router ID from the IPv4 address of one of its interfaces.

|

bgp

|

"Make sure that there is at least one interface that is up and has a " "valid IPv4 address or configure the router-id manually."

|

BGP-4-ATTRNULL

|

4-Warning

|

A NULL attribute has been assigned to a path

|

The path should have been assigned a valid attribute but was incorrectly assigned a value of NULL

|

bgp

|

LOG_STD_ACTION

|

BGP-4-MSGDUMP

|

4-Warning

|

unsupported or mal-formatted message received from [chars]: \n[chars]

|

The remote BGP peer sent in a unsupported or mal-formatted message \n\ which caused the notification sent

|

-

|

LOG_STD_NO_ACTION

|

BGP_SESSION-5-ADJCHANGE

|

5-Notice

|

neighbor [chars] [chars][chars][chars] topology [chars] removed from session [chars]

|

A BGP neighbor topology was removed from a session. The message\n\ describes the change for it. This message appears only if the \n\ <Bold>log-neighbor-changes<nobold> command is configured for\n\ the BGP process.

|

-

|

"This informational message normally appears as routers and\n\ BGP neighbors go up or down. However unexpected neighbor loss\n\ might indicate high error rates or high packet loss in the\n\ network and should be investigated."

|

BGP-4-BGP_RF_REG_FAILED

|

4-Warning

|

BGP failed to register with the redundancy facility.

|

BGP failed to register with the redundancy facility. If this happens stateful switchover for BGP will not work because BGP will not be able to sync any data from the active RP to the standby RP.

|

bgp

|

LOG_STD_ACTION

|

BGP-4-INVALIDSIZE

|

4-Warning

|

invalid size for as_array has been entered

|

-

|

-

|

LOG_STD_NO_ACTION

|

BGP-4-MAXDYNNBR

|

4-Warning

|

BGP:DN: Cannot create new neighbor [chars] for\nrange [chars]: maximum number of [dec] dynamic neighbors limit reached

|

Number of dynamically created subnet range neighhors reaches warning limit

|

bgp

|

"Check the number of listen range limit configured " "for dynamic subnet neighbors\n and verify if the " "limit should be increased."

|

BGP-3-BGP_NO_REMOTE_READ

|

3-Error

|

[chars] connection timed out - has not accepted a message from us for [dec]ms hold time [dec] messages pending transmition.

|

BGP failed to send UPDATE message to the neighbor for \n\ more than the hold timer. A Hold timer expiry NOTIFICATION \n\ is being sent and the session will be reset \n\ This message appears only if the <Bold>log-neighbor-changes<nobold> \n\ command is configured for the BGP process.

|

bgp

|

"BGP failed to send UPDATE message to the neighbor for \n\ more than the hold timer. A Hold timer expiry NOTIFICATION \n\ is being sent and the session will be reset."

|

BGP-5-BGP_UPDATE_ZERO_LENGTH

|

5-Notice

|

BGP failed to send update message because the message buffer size is calculated to be zero

|

BGP failed to send update message because the message buffer size is calculated to be zero. If this happens check the bgp buffer size being calculated while sending the update for both 4byte/2byte speakers.

|

bgp

|

LOG_STD_ACTION

|

BGP-5-BGP_MAX_MSG_LIMIT

|

5-Notice

|

BGP failed to send update message because the message size reached bgp maximum message size 4096.

|

BGP failed to send update message because the message size reached bgp maximum message size 4096. If this happens check the bgp paths that are learned if any of the paths have got many as-paths or ext-communities

|

-

|

LOG_STD_ACTION

|

BGP-4-BGP_OUT_OF_MEMORY

|

4-Warning

|

BGP resetting because of memory exhaustion.

|

BGP tried to perform an operation that required additional memory and was not able to allocate it.

|

bgp

|

"Reduce other system activity to ease memory " "demands or troubleshoot the system for memory " "fragmentation. If conditions warrant upgrade " "to a larger memory configuration."

|

BGP-4-BGP_LABELS_NOT_SUPPORTED

|

4-Warning

|

BGP neighbor [chars] does not support sending labels

|

You are attempting to configure send-label either directly or via a template for a neighbor which is connected over IPv6. Doing so is not supported

|

bgp

|

"Do not configure send-label for IPv6 peers"

|

BGP-4-BGP_BAD_RPKI_MESSAGE

|

4-Warning

|

BGP received an invalid RPKI message from rpki server [chars] [chars] [chars] hex dump: [chars]

|

BGP is configured to connect to an RPKI server. That server is sending malformed or incorrectly formatted messages to the router

|

bgp

|

"Check the configuration of our RPKI server " "and make sure that the server is updated to the " "latest version "

|

BGP-4-BGP_RPKI_ERROR_MESSAGE

|

4-Warning

|

BGP received an RPKI Error Report PDU from rpki server [chars] [chars] [chars] hex dump [chars]

|

The RPKI server that BGP is connected to is reporting. that the router sent it a malformed or incorrect PDU

|

bgp

|

"Check the configuration of the router and RPKI " "server and make sure that the server is updated " "to the latest version "

|

BGP-4-MULTIPATH_LOOP

|

4-Warning

|

This may cause traffic loop if not used properly command accepted.

|

Should be configured only at one of the edge routers that have ibgp \n\ peering among themselves.

|

bgp

|

LOG_STD_ACTION

|

BGP-5-BGP_MAX_NSR_MSG_LIMIT

|

5-Notice

|

BGP failed to send update message because the IPC to support NSR is having size less than the requested size.

|

BGP failed to send update message because the message size is bigger than the IPC of NSR. And the neighbor may not support route refresh capability. If this happens manually hard clear the neighbor session.

|

bgp

|

LOG_STD_ACTION

|

BGP-3-BGP_SUBSYSTEM_INIT_FAILED

|

3-Error

|

BGP subsystem initialization failed: [chars]

|

The BGP subsystem could not be initialized properly

|

bgp

|

LOG_STD_ACTION

|

BGP-4-BGP_INH_POLICY

|

4-Warning

|

Failed to inherit [chars] policy config '[chars]': [chars]->[chars] [chars] [chars]

|

BGP neighbor failed to inherit some policy configuration from a policy-template or peer-group because of some configuration imcompatibilities. The set of policy configurations that were compatible were still inherited.

|

bgp

|

LOG_STD_ACTION

|

BGP-4-BGP_INH_SESSION

|

4-Warning

|

Failed to inherit [chars] session config '[chars]': [chars]->[chars] [chars]

|

BGP neighbor failed to inherit some session configuration from a session-template or peer-group because of some configuration imcompatibilities. The set of session configurations that were compatible were still inherited.

|

bgp

|

LOG_STD_ACTION

|

BGP-4-BGP_SESSION_PARSE

|

4-Warning

|

Failed to parse [chars] neighbor config for neighbor [chars] [chars] [chars]

|

BGP neighbor failed to parse neighbor configuration.

|

bgp

|

LOG_STD_ACTION

|

BGP-3-BGP_SRTE_FAILURE

|

3-Error

|

BGP SRTE failed [chars] - Restarting BGP may be required

|

This is a rare situation and the system likely is running out of memory.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration. If this messsage is\n\ after a configuration change the configuration should be reverted.\n\ BGP may need to be unconfigured and reconfigured to fully recover."

|

BGP-3-BGP_SR_POLICY_FAILURE

|

3-Error

|

BGP SR policy failed [chars] - Restarting BGP may be required

|

This is a rare situation and the system likely is running out of memory.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration. If this messsage is\n\ after a configuration change the configuration should be reverted.\n\ BGP may need to be unconfigured and reconfigured to fully recover."

|

BGP-3-BGP_INTERNAL_ERR

|

3-Error

|

[chars]

|

BGP Internal Error

|

bgp

|

LOG_STD_ACTION

|

BGP-4-BGP_GR_RELOAD_UNSAFE_HOLDTIME

|

4-Warning

|

GR reload unsafe configured holdtime[dec] the default safe

|

You have configured an unsafe holdtime the default safe holdtime value is used instead.

|

bgp

|

"Configure the bgp holdtime value which is" " greater than the default safe holdtime" " value"

|

BGP-4-BGP_GR_RELOAD_UNSAFE_SESSION_RESTART_TIME

|

4-Warning

|

GR reload unsafe configured session restart time[dec]

|

You have configured an unsafe session restart time the default safe session restart time is used instead.

|

bgp

|

"Configure the bgp session restart time value " "which is greater than the default safe session" " restart time value"

|

BGP-4-BGP_GR_RELOAD_UNSAFE_STALEPATH_TIME

|

4-Warning

|

GR reload unsafe configured nsf stalepath time[dec]

|

You have configured an unsafe nsf stalepath time the default safe stalepath time is used instead.

|

bgp

|

"Configure the bgp nsf stalepath time value " "which is greater than the default safe stalepath" "time value."

|

BGP-4-AO_KEYCHAIN

|

4-Warning

|

[chars]

|

You have configured BGP AO to use a keychain which BGP can not use.

|

bgp

|

"Correct the key chain configuration."

|

BGP-6-ROUTER_HOLDBACK_TIMER

|

6-Information

|

BGP Router timed out waiting on dependant events

|

BGP Router timed out waiting on dependant events and will continue with its initializations.

|

bgp

|

LOG_STD_NO_ACTION

|

BGP_MPLS-3-LSDCONNECT

|

3-Error

|

[chars]

|

BGP VPNv4 failed to register to MPLS Forwarding component.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-IPRMCONNECT

|

3-Error

|

[chars]

|

BGP VPNv4 failed to register to IPRM component.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-7-IASLABELALLOC

|

7-Debug

|

Failed to create rewrite prefix [chars] result [chars]

|

BGP MPLS VPN rewrite creation failed.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-7-IPv4LABELALLOC

|

7-Debug

|

Failed to allocate label for IPv4 prefix [inet]/[dec]

|

BGP MPLS IPv4 label allocation failed.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-SIZEMISMATCH

|

3-Error

|

Label table size [dec] mismatch checkpt key creation failed

|

BGP MPLS Label Table size mismatch.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-NBR_ROUTE

|

3-Error

|

[chars]

|

Problems with manipulating the bgp neighbor route needed for MPLS operations

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-VPN_REWRITE

|

3-Error

|

[chars]

|

Problems with installing updating or removing a VPN rewrite entry in the MPLS forwarding table

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-PER_VRF_AGGR

|

3-Error

|

pervrfaggr label: [chars]

|

This is related to PER VRF AGGREGATE LABEL feature

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-IPV4_AGGR_LABEL

|

3-Error

|

global aggr label: [chars]

|

This is related to a common AGGREGATE LABEL for all aggregate prefixes in global routing table.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-GEN_ERROR

|

3-Error

|

[chars]

|

BGP MPLS related general runtime errors message contents will show the error

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_MPLS-3-LABELALLOC

|

3-Error

|

[chars]

|

An MPLS label could not be allocated for a prefix due to an internal error

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP-3-BMP_MEMORY

|

3-Error

|

BMP Memory Utilization currently at %lu exceeds threshold %lu

|

BMP memory utilization tracked by BMP message alloc\n\ exceeds maximum memory allocation configured for BMP client

|

-

|

"Perform BMP deactivation on excessively churning\n\ BGP neighbors receiving large number of routes and reactivate\n\ after convergence"

|

BGP-5-BMP_ADJCHANGE

|

5-Notice

|

BMP Server [dec] - [chars]/[dec] connection [chars]

|

A BMP server TCP connection has either come up or gone down

|

-

|

"This informational message normally appears as\n\ BMP servers come up or go down. If the BMP server keeps flapping\n\ its connection continuously for whatever reason flapping delay\n\ timer kicks in to regulate reconnection attempts"

|

BGP-5-BMP_REFRESH_CAP_RCVD

|

5-Notice

|

Refresh cap not received from BGP nbr session [chars] BMP monitoring not possible

|

BMP monitoring of neighbor session is not possible in\n\ route-refresh scheme for session if refresh cap is not negotiated

|

-

|

"This informational message indicates BMP" " monitoring of BGP session is not possible without upgrading BGP peer" " to a software version that supports route-refresh cap"

|

MLTMGR-3-MLTMGR_INTERNAL_ERR

|

3-Error

|

[chars]

|

MLTMGR_INT_ERR_EXPLANATION

|

-

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-GENERAL

|

3-Error

|

[chars]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-UNLOCK_ERR

|

3-Error

|

Attempt to unlock active topology '[chars]' in VRF [chars] [chars]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-VRF_ERR

|

3-Error

|

Topology VRF [chars] creation error

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_VRF_ERR

|

3-Error

|

Topology [chars] address-family [chars] has no VRF entry

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_IPMCAST_BASE_ERR

|

3-Error

|

Failed to create the base mcast topology in vrf [chars] with error [chars]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_INTF_CTX

|

3-Error

|

Interface [chars] address-family [chars] topology context is NULL or the function [chars] is not set

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_SYNC_ERR

|

3-Error

|

Failed to duplicate active topology on standby rc=[dec] id [hec] [chars]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_UNSUPPORTED_AFI

|

3-Error

|

Attempt to enable unsupported AFI 0x%X

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_AF_ENABLE_ERR

|

3-Error

|

Failed to enable AF base topology [chars] error [chars]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_AFI_CTX

|

3-Error

|

Topology address-family [chars] context block is NULL.

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_INTF_INV_VRFID

|

3-Error

|

Interface [chars] with invalid vrfid 0x[hec]

|

An internal software error occurred.

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_RECUR_ACTION

|

RTMGR-3-TOPO_CACHE_INIT_ERROR

|

3-Error

|

[chars]

|

cached topo initialization failure

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_CACHE_ADD_ERROR

|

3-Error

|

[chars]

|

cached topo entry creation failure

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_CACHE_ERROR

|

3-Error

|

[chars]

|

cached topo failure

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_LCKMGR_INIT_ERROR

|

3-Error

|

[chars] manager init failure

|

Topology lock manager initialization failure

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_LCKMGR_GET_LOCK_COUNT_ERROR

|

3-Error

|

Failed to get lock count for topology[chars]

|

Topology lock manager get lock count failure

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_HA_LOCK_IVRF_TOPO

|

3-Error

|

Acquired a HA lock on an iVRF topology[chars]

|

Topology HA lock shouldn't be applied in an iVRF topology

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_UNSUPPORTED_API

|

3-Error

|

Topology API [chars] is unsupported due to [chars]

|

Topology API is unavailable

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_PROCESS_INIT_ERROR

|

3-Error

|

Topology process init failed due to [chars]

|

Topology process initialization failed

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

RTMGR-3-TOPO_SUBMODE_ERROR

|

3-Error

|

Unexpected transition from parser submode '[chars]'

|

An error occured while parsing the topology command

|

RTMGR_DDTS_COMPONENT

|

LOG_STD_ACTION

|

ODB-3-ODB_INTERNAL_ERR

|

3-Error

|

[chars]

|

ODB_INT_ERR_EXPLANATION

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

CLNS-4-LSPCKSUM

|

4-Warning

|

[chars][chars]: Bad L[dec] [chars] LSP [chars] checksum %04x received on [chars] length [dec] should be %04x bad count [dec]

|

-

|

-

|

"If the error is in a neighboring router's memory the problem\n\ will correct itself within 15 minutes. That router will detect\n\ its internal error and regenerate the corrupted data. This\n\ case is usually indicated by a single LSP ID appearing\n\ repeatedly in these messages. The same LSP ID might appear in\n\ this message on other routers as well.\n\\n\ If data-link corruption has caused the error check the link\n\ for errors and deal with them appropriately. This case is\n\ usually indicated by a number of different LSP IDs appearing\n\ in these messages."

|

CLNS-4-REDIRECT

|

4-Warning

|

Redirect found for non-route entry dst= [chars] next-hop= [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

CLNS-4-NSAPIS

|

4-Warning

|

Invalid NSAP type in IS table: [hec] [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

CLNS-4-BADINTFCLNSMTU

|

4-Warning

|

[chars] Invalid interface clns MTU [dec]

|

This message occurs if the interface MTU becomes unusable\n\ while ISIS is running on the interface. This condition\n\ maybe temporary and recoverable.

|

-

|

LOG_STD_ACTION

|

CLNS-4-EDATFAIL

|

4-Warning

|

Encapsulation failed dst= [chars]

|

This message can occur when an interface is down and a static\n\ neighbor entry exists in the system's CLNS routing table. If this is\n\ not the case the message indicates an internal software error.

|

-

|

"Check the interface. If the interface is not down and no static\n\ neighbor entry exists for that interface call your technical support\n\ representative for assistance."

|

CLNS-3-NSAPES

|

3-Error

|

Invalid NSAP type in ES table: [hec] for [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

CLNS-4-AREALOST

|

4-Warning

|

[chars][chars]: Too many IS-IS areas--can\'t route to area [chars]

|

-

|

-

|

"Reconfigure the network so that the area has fewer area addresses or\n\ split the area into multiple areas."

|

CLNS-3-BADPACKET

|

3-Error

|

[chars][chars]: [chars] [chars][chars] from [chars] [chars]

|

An invalid packet was received from a neighboring router.

|

-

|

LOG_STD_ACTION

|

CLNS-3-CKSUMERR

|

3-Error

|

[chars][chars]: L[dec] LSP [chars] database checksum error restarting

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPFULL

|

3-Error

|

[chars][chars]: L[dec] LSP filled to capacity [chars]

|

A hardware or software error occurred.

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPFULL_OVERLOAD

|

3-Error

|

[chars][chars]: Schedule L[dec] LSP to set overload bit

|

The LSP was filled to capacity and after applying any lsp-full suppress options we still can't recover out of it. So we are going to set overload bit on the LSP

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPTOOBIG

|

3-Error

|

[chars][chars]: L[dec] LSP [chars] size [dec] bigger than interface [chars] MTU [dec] LSP dropped

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

CLNS-5-ADJCHANGE

|

5-Notice

|

[chars][chars]: Adjacency to [chars] [chars] [chars] [chars]

|

-

|

-

|

"This informational message normally appears as\n\ routers and links go up or down. However unexpected adjacency loss might\n\ indicate high error rates or high packet loss in the network and should\n\ be investigated."

|

CLNS-5-FADJCHANGE

|

5-Notice

|

[chars][chars]: MPLS TE Forwarding Adjacency to [chars] [chars] [chars] [chars]

|

-

|

-

|

"This informational message normally appears as\n\ routers and links go up or down. However unexpected adjacency loss might\n\ indicate high error rates or high packet loss in the network and should\n\ be investigated."

|

CLNS-5-ADJCLEAR

|

5-Notice

|

[chars][chars]: All [chars]adjacencies cleared

|

-

|

-

|

"This informational message appears as a normal side effect\n\ of appropriate console or configuration commands."

|

CLNS-1-BKUPERR

|

1-Alert

|

ISIS: [chars] in [hex] ndb_next [hex] ndb_prev [hex] lsp_next [hex] lsp_prev [hex] metric [hex] route type [chars] index [dec] [chars] [hex]

|

An internal error occurred in the maintenance of the Intermediate\n\ System-to-Intermediate System ISIS backup route table.

|

-

|

LOG_STD_ACTION

|

CLNS-1-LINKERR

|

1-Alert

|

ISIS: [chars] in [hex] lsp_next [hex] lsp_prev [hex] index [dec] ver [dec] [chars] [hex]

|

An internal error occurred in the maintenance of Intermediate\n\ System-to-Intermediate System ISIS link-state packet LSP linkages.

|

-

|

LOG_STD_SH_TECH_ACTION

|

CLNS-3-TENT

|

3-Error

|

[chars][chars]: [chars]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS

|

-

|

LOG_STD_ACTION

|

CLNS-3-BADIFNUM

|

3-Error

|

ISIS[chars]: Bad if number pdb [hex] idb [hex] if [hex]

|

-

|

-

|

LOG_STD_SH_TECH_ACTION

|

CLNS-3-LSPDB

|

3-Error

|

[chars][chars]: Inconsistent LSPIX entry lsp [hex] index [dec] ixentry [hex] ixentry->lsp [hex]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_SH_TECH_ACTION

|

CLNS-3-LSPCHAIN

|

3-Error

|

[chars][chars]: non-null [chars] pointer [hex] on freed LSP index [dec]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPIXARRNULL

|

3-Error

|

[chars][chars]: LSPix entry [dec] should be null is [hex]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPIXARRMATCH

|

3-Error

|

[chars][chars]: LSPix entry [dec] mismatch with LSP [hex] LSP [chars] is [dec] entry [dec]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-LSPIXHEAD

|

3-Error

|

[chars][chars]: LSPix [chars] [dec] head [hex] doesn't match first prev [hex]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-ONLIST

|

3-Error

|

ISIS: entry already threaded prev [hex] next [hex] index [dec] ver [dec]

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-5-NSF_RESTART

|

5-Notice

|

ISIS[chars] NSF completion

|

ISIS performed an NSF restart

|

-

|

"This informational message appears as a normal side effect\n\ of a restart performed while NSF is enabled"

|

CLNS-5-NSF_STATUS

|

5-Notice

|

[chars][chars] NSF [chars]

|

This message used to print NSF status logs

|

-

|

"This informational message appears while NSF is enabled"

|

CLNS-5-NSF_NO_RP_SIGNAL

|

5-Notice

|

ISIS[chars] NSF cancelled - 'nsf interval' expiration pending

|

ISIS cancelled the NSF restart since either the active\n\ or standby RP had not been up long enough. In Cisco mode\n\ the active RP must signal that it has been up for a minimum\n\ of 'nsf interval' seconds. For IETF mode the standby RP must\n\ be up for a minimum of 'nsf interval' seconds.

|

-

|

"Review the setting of the 'nsf interval' command"

|

CLNS-5-NSF_ISSU_NEGO_FAIL

|

5-Notice

|

ISIS NSF cancelled - ISSU negotiation failed for NSF CISCO

|

ISIS cancelled the NSF restart since ISSU negotiation failed\n\ in Cisco mode.

|

-

|

"Review the output of 'show issu negotiated version' command"

|

CLNS-3-NSF_CP_ADJ_CID_MISMATCH

|

3-Error

|

ISIS[chars]: Checkpointed ADJ circuit id mismatch for [chars] [dec]/[dec]

|

-

|

-

|

-

|

CLNS-3-NSF_CID_FORCE_FAILURE

|

3-Error

|

ISIS[chars]: [chars] circuit id force to [hec] [dec] failed

|

A circuit ID forced assignment failed. The requested\n\ circuit ID is in use on another interface.

|

-

|

"At the current time there is no work around. The problem should\n\ disappear following the next switchover."

|

CLNS-3-LSPLIST

|

3-Error

|

ISIS: [chars] [dec] index [dec]

|

An internal error occurred in the Intermediate System-to-Intermediate System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-IPLIST

|

3-Error

|

ISIS: [chars] [hex] [inet] [inet]

|

An internal error occurred in the Intermediate System-to-Intermediate System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-IFLIST

|

3-Error

|

ISIS: [chars]: [chars]

|

An internal error occurred in the Intermediate System-to-Intermediate System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-NSF_CP_BULK_SYNC_FAIL

|

3-Error

|

ISIS[chars] bulk sync failed to complete

|

The bulk sync of ISIS adjacency and LSP data from the active to\n\ the standby RP failed to complete successfully. Any attempt by\n\ ISIS to perform a non-stop forwarding restart may be incomplete.\n\ Note that ISIS should still converge correctly.

|

-

|

"At the current time there is no work around. The adjacency and\n\ LSP databases should still sync up between the active and standby RPs\n\ following completion of the bulk sync. If they do not report\n\ the output from 'show isis nsf' 'show clns neighbor' and\n\ 'show isis database' on both RPs and contact the TAC."

|

CLNS-3-NSF_CP_ERR

|

3-Error

|

ISIS[chars]: Checkpoint send error [chars]

|

An unrecoverable error occurred following a request to checkpoint\n\ a new or changed adjacency or LSP.

|

-

|

"At the current time there is no work around. If the error message\n\ continues to occur report the problem to the TAC."

|

CLNS-3-NSF_CP_INIT_ERR

|

3-Error

|

Checkpoint initialization error [chars]

|

An unrecoverable error occurred during initialization of the checkpoint\n\ client.

|

-

|

"At the current time there is no work around. If the error message\n\ continues to occur report the problem to the TAC."

|

CLNS-3-NSF_CP_IDB_ENCODE_FAIL

|

3-Error

|

ISIS[chars]: Interface [chars] cannot be encoded for nsf cisco

|

Adjacency and LSP information learned from this interface cannot be checkpointed due to an interface encoding error.

|

-

|

"Please verify that this interface type is supported for NSF in\n\ this release. If so report the problem to the TAC."

|

CLNS-3-PDBMODE_ADJDB_INCORRECT

|

3-Error

|

[chars][chars]: Adjacency DB should[chars] be [hex] is [hex]

|

Adjacency database must match process and does not.

|

isis

|

LOG_STD_ACTION

|

CLNS-3-PDBMODE_ADJDB_NOTEMPTY

|

3-Error

|

[chars][chars]: Adjacency DB should be empty before deleting and is not

|

Adjacency database must be empty before deleting and is not.

|

isis

|

show clns neighbors

|

CLNS-3-PDBMODE_TRANS_INVALID

|

3-Error

|

[chars][chars]: Transition target for pdb mode is invalid: \n\ current [dec] target [dec]

|

ISIS process received request to transition to invalid state

|

isis

|

LOG_STD_ACTION

|

CLNS-4-AUTH_FAIL

|

4-Warning

|

[chars]: [chars][chars] authentication failed

|

An ISIS packetIIH CSNP PSNP or LSP was received and did not

|

-

|

"If the error persists check the originating router for matching " "authentication mode and password."

|

CLNS-4-GR_FAIL

|

4-Warning

|

[chars] failed: Invalid PDB GR Sub-block for ISIS-[chars]

|

IS-IS Graceful Reload was not completed due to invalid PDB GR Sub-Block.

|

-

|

"If the error persists check the IS-IS configuration for that instance"

|

CLNS-4-GR_REG_FAIL

|

4-Warning

|

Failed to register with GR_INFRA rc=[dec]

|

IS-IS failed to register with GR_INFRA

|

-

|

"If the error persists restart the IS-IS process"

|

CLNS-4-GR_INVALID_CLIENT

|

4-Warning

|

GR_INFRA failed to assign a valie client ID to IS-IS

|

IS-IS received invalid client ID from GR_INFRA

|

-

|

"If the error persists restart the IS-IS process"

|

CLNS-4-OTV_SITE_FAIL

|

4-Warning

|

[chars]: [chars] site info update failed

|

An ISIS packetIIH CSNP PSNP was received and failed to

|

-

|

"If the error persists check the originating router "

|

CLNS-4-OTV_SITE_ID_MISMATCH

|

4-Warning

|

Site id [chars] from neighbor [chars] does not match local site id

|

OTV Site ID received from a neighbor in the same site has a different site id indicating a misconfiguration error.

|

-

|

"Verify site id configuration and/or site connecetivity "

|

CLNS-4-OTV_OVERLAY_SITE_ID_MISMATCH

|

4-Warning

|

[chars] Site id [chars] from neighbor [chars] does not match site id [chars] received in site hellos.

|

A neighbor in the same site is sending a different site ID in its overlay hellos than in its site hellos

|

-

|

"Verify site id configuration and/or site connecetivity "

|

CLNS-4-LSP_MAXSEQ

|

4-Warning

|

[chars][chars]: attempt to exceed LSP maximum sequence number for LSP [chars]

|

Attempt was made to exceed maximum sequence number for an LSP.

|

-

|

"Protocol will shutdown for max-lsp-lifetime + 1 minute.\n\ This is a very unlikely natural occurrence.\n\ Investigate to find the source of any out of order reception\n\ generation or incrementing of this LSP's sequence number."

|

CLNS-6-DFT_OPT

|

6-Information

|

Protocol timers for fast convergence are [chars].

|

Routing-default-optimize state

|

isis

|

LOG_STD_ACTION

|

CLNS-7-DEBUG_TRACEBACK

|

7-Debug

|

Debug: [chars]

|

Debug information.

|

-

|

"No action required"

|

CLNS-4-DUPSYSTEM

|

4-Warning

|

[chars][chars]: possible duplicate system ID [chars] detected

|

This is a configuration error.

|

-

|

"One of the duplicate IDs needs to be corrected."

|

CLNS-4-DUPSNPA

|

4-Warning

|

[chars][chars]: Duplicate SNPA [chars] detected

|

This may be a configuration error.

|

-

|

"One of the duplicate SNPA addresses needs to be corrected."

|

CLNS-3-CRYPTOERR

|

3-Error

|

[chars][chars]: Error in filling MD5 digest for [chars] PDU

|

An internal error occurred in the Intermediate System-to-Intermediate\n\ System ISIS while filling in the crypto digest for the PDU.

|

-

|

LOG_STD_ACTION

|

CLNS-7-DEBUGMSG

|

7-Debug

|

[chars]: %08x %08x %08x %08x %08x %08x

|

Internal use only

|

clns

|

"Should not be seen in the field"

|

CLNS-4-BADIPMSK

|

4-Warning

|

ISIS[chars]: Inconsistent ip prefix and mask[inet]%#m in ISIS LSP:

|

The system received a link-state packet LSP which contained a

|

-

|

LOG_STD_SH_TECH_ACTION

|

CLNS-3-LSPLISTERR

|

3-Error

|

ISIS[chars]: LSP list traversal incomplete [chars]

|

An internal error occurred in the Intermediate System-to-Intermediate System ISIS.

|

-

|

LOG_STD_ACTION

|

CLNS-3-BFDCLTERR

|

3-Error

|

[chars]: ISIS BFD client register fails with error[dec]

|

-

|

-

|

-

|

CLNS-3-TERRRERR

|

3-Error

|

[chars] called on standby

|

An ISIS RRR support routine has been incorrectly called on standby

|

isis

|

LOG_STD_ACTION

|

CLNS-3-MFIERR

|

3-Error

|

ISIS MFI API error: [chars] [chars]

|

ISIS calling MFI API failed.

|

isis

|

LOG_STD_ACTION

|

CLNS-4-SIDRANGE

|

4-Warning

|

[chars] [dec] for [inet]%m is out of SRGB range [dec] via [inet]

|

ISIS tried to bind a label to a prefix that is out of SRGB range

|

isis

|

LOG_STD_ACTION

|

CLNS-3-SIDERR

|

3-Error

|

ISIS SID conflict detected for [inet]%m

|

There is more than one node advertising the same prefix.\n\ But the prefix SID is different.

|

isis

|

LOG_STD_ACTION

|

CLNS-3-LSPGENSPACE

|

3-Error

|

LSPGEN reserved space [dec] is too small. Needed [dec]. \n\ Cannot add [inet]%m

|

ISIS encountered an inconsistency between LSPGEN cache usage and the LSP space.

|

isis

|

LOG_STD_ACTION

|

CLNS-3-LSPGENERROR

|

3-Error

|

LSPGEN cache usage is inconsistent with actual LSP space usage. \n\ Cannot add [chars]

|

ISIS encountered an inconsistency between LSPGEN cache usage and the LSP space.

|

isis

|

LOG_STD_ACTION

|

CLNS-3-LSPGENRCTLV

|

3-Error

|

LSPGEN cache space is not reserved for router capability TLV.

|

ISIS encountered the LSPGEN cache space is not reserved for the router capability TLV.

|

isis

|

LOG_STD_ACTION

|

CLNS-3-CASEERROR

|

3-Error

|

Case statement error [dec] is out of bound

|

ISIS encountered an internal programming error

|

isis

|

LOG_STD_ACTION

|

CLNS-3-VLANRANGEERR

|

3-Error

|

[chars]: invalid vlan range received begin [dec] end [dec] step [dec]

|

An invalid vlan range has been received in lsp

|

-

|

LOG_STD_ACTION

|

CLNS-3-MFIBINDERR

|

3-Error

|

MFI label bind error reported for [inet]%m - [chars]

|

MFI reported an error when ISIS tried to bind a prefix with the label

|

isis

|

LOG_STD_ACTION

|

CLNS-4-CORRUPTLIFETIME

|

4-Warning

|

[chars][chars]: possible corrupted lifetime [dec] secs for L[dec] lsp [chars] from SNPA [chars] detected

|

ISIS received the remaining lifetime value which is less than ZeroAgeLifetime 60 secs

|

-

|

LOG_STD_ACTION

|

CLNS-3-NONZEROHT

|

3-Error

|

[chars][chars]: Received L[dec] LSP [chars] with [dec] secs Remaining Lifetime that contain POI TLV

|

ISIS received LSP with non-zero Remaining Lifetime that contain POI TLV

|

isis

|

LOG_STD_ACTION

|

CLNS-3-INTERNALERR

|

3-Error

|

Internal error - [chars]

|

An internal software error has occured

|

isis

|

LOG_STD_ACTION

|

CLNS-4-NOVALIDKEY

|

4-Warning

|

No valid authentication key is available

|

-

|

isis

|

"Configure a new key"

|

CLNS-5-EXPIREDKEY

|

5-Notice

|

Packet [chars] with expired Key ID [dec].

|

The Key ID in use has a lifetime and the system time is not within that lifetime

|

isis

|

"Configure a new key"

|

CLNS-4-INVALIDKEY

|

4-Warning

|

Key ID [dec] [chars]on interface [chars]

|

The ID is not found in the configured key chain

|

isis

|

"Configure a new security association with the Key ID"

|

CLNS-4-INVALIDKCNAME

|

4-Warning

|

Key chain name [chars] is invalid

|

The key-chain name configured under ISIS does not match global key chain configuration.

|

isis

|

"Fix configuration"

|

CLNS-4-INVALIDKCKEYID

|

4-Warning

|

Key ID [dec] in key chain [chars] is invalid

|

They Key ID configured in the key chain is out of range for ISIS. This may happen because the key chain allows Key ID values outside of the range which is acceptable for ISIS.

|

isis

|

"Configure a new security association with a Key ID that is in " "the range 1-65535"

|

CLNS-5-NOKEY

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a key

|

ISIS has been configured to use cryptographic authentication however an key password has not been configured

|

isis

|

"Configure a key for the security association"

|

CLNS-5-NOCRYPTOALG

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a cryptographic algorithm

|

ISIS has been configured to use cryptographic authentication however an algorithm has not been configured

|

isis

|

"Configure a cryptographic-algorithm for the security association"

|

CLNS-4-REDIST_MAX_PFX

|

4-Warning

|

Redistribution prefix limit has been reached \[chars]\ - [dec] prefixes

|

We have reached the maximum number of redistributed prefixes

|

-

|

"Check if redistribution of large number of prefixes is " "desired and has not been configured by mistake"

|

CLNS-4-REDIST_THR_PFX

|

4-Warning

|

Redistribution prefix threshold has been reached \[chars]\ - [dec] prefixes

|

We have reached the threshold level of number of redistributed prefixes

|

-

|

"Check if redistribution of large number of prefixes is " "desired and has not been configured by mistake"

|

CLNS-4-DISALLOWED_TLV_IN_PURGE

|

4-Warning

|

Received disallowed TLV [dec] in Purge LSP

|

ISIS received a Purge LSP containing a disallowed TLV

|

isis

|

"Check ISIS routing protocol for RFC6233 compliant"

|

CLNS-4-FLEX_CFG_OVER_LIMIT

|

4-Warning

|

Number of flex algos reach the limit

|

Number of configured flex-algos reach the limit and configuration of addtional flex-algos is not accepted in order to avoid known issues with highly scaled configuration. Limit will be removed in one of the future release.

|

isis

|

"Accept configuration limit."

|

CLNS-5-FLEX_DEFN_CHANGE

|

5-Notice

|

[chars]: Flex-Algo [dec] Level-[dec] definition changed priority [dec] source System-ID [chars]

|

Flex algorithm definition changed

|

isis

|

"This is an informational message that appears when" "flex-algo definition changes"

|

CLNS-5-FLEX_DEFN_ENABLE_DISABLE

|

5-Notice

|

[chars]: Flex-Algo [dec] is [chars] for Level-[dec]

|

Flex algorithm enabled or disabled

|

isis

|

"This is an informational message that appears when" "flex-algo is enabled or disabled"

|

CLNS-5-FLEX_ALGO_DISABLED_NO_DEFN

|

5-Notice

|

[chars]: Flex-Algo [dec] is disabled for Level-[dec] no best definition available

|

Flex algorithm is disabled because best definition is not available

|

isis

|

"This is an informational message that appears when" "flex-algo is disabled because of no best definition"

|

TID_HA-3-TXFAIL

|

3-Error

|

[chars] name '[chars]' tableid [dec] action [dec]

|

Failed to send internal tableid information

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-TXFAILCF

|

3-Error

|

[chars] name '[chars]' tableid [dec] action [dec] checkpoint code [dec]

|

Failed to send internal tableid information due to an error in the checkpoint facility

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-RXFAIL1

|

3-Error

|

[chars]

|

Error while receiving a tableid synchronization message

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-RXFAIL2

|

3-Error

|

[chars] type [dec] version [dec] flags [hec]

|

Error while receiving a tableid synchronization message

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-RXFAIL3

|

3-Error

|

[chars] type [dec] version [dec] flags [hec] application [dec] action [dec] tableid [dec] name '[chars]'

|

Error while receiving a tableid synchronization message

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-RXFAIL_TOPO

|

3-Error

|

[chars] type [dec] version [dec] flags [hec] action [dec] topoid 0x[hec] vrfid 0x[hec] afi [dec] name '[chars]'

|

Error while receiving a topo add message

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-RXFAIL_TYPE

|

3-Error

|

[chars] @[hec] type [dec] len [dec]

|

Unrecognized message type

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-SYNCFAIL

|

3-Error

|

[chars]

|

Internal tableid information may have not been synced to the standby unit correctly

|

mpls-vpn

|

"Reload the standby unit. If the error condition perists copy the " "error message exactly as it appears and contact your technical " "support representative"

|

TID_HA-3-SYNCFAILCF

|

3-Error

|

[chars] checkpoint code [dec]

|

Internal tableid information may have not been synced to the standby unit correctly due to an error in the checkpoint facility

|

mpls-vpn

|

"Reload the standby unit. If the error condition perists copy the " "error message exactly as it appears and contact your technical support " "representative"

|

TID_HA-3-ISSUERR

|

3-Error

|

[chars] [chars]

|

There was an error during an ISSU versioning operation

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-ISSUERRCF

|

3-Error

|

[chars] checkpoint code [dec]

|

There was an error during an ISSU versioning operation due to an error in the checkpoint facility

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-ISSUERRSESS

|

3-Error

|

Invalid session type [dec]

|

Invalid session type

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-3-ISSU_ERR

|

3-Error

|

[chars]: [chars] [chars]

|

There was an error during an ISSU versioning operation

|

mpls-vpn

|

LOG_STD_ACTION

|

TID_HA-7-ISSU_INFO

|

7-Debug

|

[chars]: [chars] [chars]

|

ISSU versioning operation

|

mpls-vpn

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_SUBSYSTEM_INIT_FAILED

|

3-Error

|

VRF subsystem initialization failed: [chars]

|

The VRF subsystem could not be initialized

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_CREATE_FAIL

|

3-Error

|

[chars]

|

IP VRF creation failed.

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-MAX_VRF

|

3-Error

|

[chars]

|

Related to MAX number of VRFs

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_TABLEID_INCONSISTENT

|

3-Error

|

[chars]

|

VRF tableid inconsistent between two RPs.

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_CMN_INVALID_PARAM

|

3-Error

|

[chars]

|

Invalid parameter.

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_IVRF_ERROR

|

3-Error

|

[chars]

|

VRF infrastructure failure for Platform VRFs.

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_AF_ENABLE_ERROR

|

3-Error

|

Failed to enable address-family [chars] in VRF [chars]: [chars]

|

Failed to enable AF in a VRF

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_MT_UPDATE_ERROR

|

3-Error

|

Failed to update multicast multi-topology mode for address-family [chars] in VRF [chars]: [chars]

|

Failed to update multicast multi-topology mode in a VRF

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_UNLOCK_ERROR

|

3-Error

|

Failed to unlock VRF [chars]: [chars]

|

Failed to unlock a VRF

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_LOCK_ERROR

|

3-Error

|

Failed to lock VRF [chars]: [chars]

|

Failed to lock a VRF

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_GET_LOCK_COUNT_ERROR

|

3-Error

|

Failed to get lock count for VRF [chars]: [chars]

|

Failed to lock count from a VRF

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_LCKMGR_INIT_ERROR

|

3-Error

|

[chars]

|

VRF lock manager initialization failure

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_LCKMGR_CONTEXT_INIT_ERROR

|

3-Error

|

Failed to initialize lock manager context for vrf [chars][dec] with error [chars]

|

VRF lock manager initialization failure

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_ID_INVALID_ERROR

|

3-Error

|

Invalid VRF id 0x[hec] in [chars]

|

VRF ID Invalid

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_IFLIST_NOT_EMPTY

|

3-Error

|

VRF [chars] iflist is not empty in [chars]

|

VRF iflist is not empty

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_IFLIST_ADD

|

3-Error

|

Error adding [chars] to interface list of VRF [chars]

|

VRF interface association failed

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_IFLIST_DEL

|

3-Error

|

Error removing [chars] from interface list of VRF [chars]

|

VRF interface disassociation failed

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_HDVRF_ERROR

|

3-Error

|

HDVRF: [chars]

|

HDVRF related error messages

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_CCA_ERROR

|

3-Error

|

VRF-CCA: [chars]

|

VRF manager encountered a command inheritance error

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_AF_ACTIVATE

|

3-Error

|

Unable to activate VRF support for address family [chars]

|

The VRF subsystem was unable to initialize support for the indicated address family

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-3-VRF_CONFIG_IF_LOCK_ERROR

|

3-Error

|

Failed to acquire interface configuration lock

|

VRF interface association failed

|

vrfinfra

|

LOG_STD_ACTION

|

IP_VRF-4-VRF_CONFIG_IF_LOCK_DELAY

|

4-Warning

|

Unexpected delay while acquiring interface configuration lock

|

Unexpected delay in VRF interface association

|

vrfinfra

|

LOG_STD_NO_ACTION

|

IP_VRF-4-VRF_CONFIG_IF_LOCK_TAKEN

|

4-Warning

|

Acquired interface configuration lock

|

Unexpected delay in VRF interface association

|

vrfinfra

|

LOG_STD_NO_ACTION

|

IP_VRF-4-VRF_CONFIG_IF_LOCK_IGNORED

|

4-Warning

|

Ignored interface configuration lock [dec] times

|

Processing is continuing without obtaining the VRF interface configuration lock

|

vrfinfra

|

LOG_STD_NO_ACTION

|

OSPFv3-3-CF_NOMEM

|

3-Error

|

Unable to allocate checkpoint buffer: [chars]

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CF_NOMSG

|

3-Error

|

No space in checkpoint buffer

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-4-CF_UNKNOWN_STATUS

|

4-Warning

|

Unknown checkpoint status: [dec]

|

An internal error occured.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-4-CHKPT_UNKNOWN_TYPE

|

4-Warning

|

Invalid checkpoint message type: [dec]

|

An internal error occurred.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_NOMEM

|

3-Error

|

Unable to allocate checkpoint queue entry

|

NSR will not operate due to a failure communicating with the standby.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_SEND_FAIL

|

3-Error

|

Checkpoint message send failed: [chars]

|

NSR will not operate due to a failure communicating with the standby.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_IDB_ENCODE_FAIL

|

3-Error

|

Interface [chars] cannot be encoded for NSR

|

Adjacency and interface information learned from this interface cannot be checkpointed due to an interface encoding error.

|

ospf

|

"Please verify that this interface type is supported for NSR in " "this release. If so report the problem to the TAC."

|

OSPFv3-3-CHKPT_IDB_DECODE_FAIL

|

3-Error

|

Interface cannot be decoded for NSR: [chars]

|

Adjacency and interface information for an interface cannot be checkpointed due to an interface decoding error.

|

ospf

|

"Please verify that this interface type is supported for NSR in " "this release. If so report the problem to the TAC."

|

OSPFv3-3-CHKPT_MSG

|

3-Error

|

Invalid checkpoint message: [chars] [chars]

|

NSR will not operate due to an error in a checkpoint message.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-4-CHKPT_MSG_SEQ

|

4-Warning

|

Invalid checkpoint message sequence number: received [dec] expected [dec]

|

NSR has detected a duplicate checkpoint message.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_MSG_LOST

|

3-Error

|

Checkpoint message lost

|

NSR will not operate due to a dropped checkpoint message.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STATUS_LOST

|

3-Error

|

Checkpoint status lost

|

NSR will not operate due to a missing checkpoint status message.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STBY_NO_LSA_BUFFER

|

3-Error

|

Standby synchronization error: no LSA buffer

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STBY_LSDB_INVALID

|

3-Error

|

Standby link-state database validation failed expected/found count: [dec]/[dec] chksum: 0x%llx/0x%llx

|

NSR will not operate due to an error on the standby.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STBY_NO_NBR

|

3-Error

|

Standby synchronization error: could not find neighbor [chars] [inet] %P

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STBY_NO_LSDB

|

3-Error

|

Standby synchronization error: could not add lsa type [dec]

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-CHKPT_STBY_SYNC_LOST

|

3-Error

|

Standby synchronization lost for OSPFv3-[dec] AFI [chars] VRF [chars] was: [chars]

|

Synchronization between the active and standby OSPFv3 has been lost.

|

ospf

|

show tech-support ospfv3

|

OSPFv3-3-ISSU_NEGOTIATION

|

3-Error

|

ISSU negotiation[chars] error: [dec] [chars]

|

The OSPFv3 ISSU session could not complete negotiation. This failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

ospf

|

LOG_STD_ACTION

|

OSPFv3-3-NSR_FAILED

|

3-Error

|

NSR can not recover checkpointed data for process [dec]

|

An NSR failover could not be performed because OSPFv3 on the standby was not synchronized

|

ospf

|

show tech-support ospfv3

|

OSPFv3-5-LASTKEYEXP

|

5-Notice

|

The last key has expired in key-chain [chars].

|

None of the security associations have a lifetime that include the current system time.

|

ospf

|

"Configure a new security association or alter the lifetime of a " "current security association"

|

OSPFv3-4-NOVALIDKEY

|

4-Warning

|

No valid authentication key under key-chain [chars]

|

-

|

ospf

|

"Configure a new key"

|

OSPFv3-5-EXPIREDKEY

|

5-Notice

|

Packet [chars] on interface [chars] with expired Key ID [dec].

|

The Key ID in use has a lifetime and the system time is not within that lifetime

|

ospf

|

"Configure a new key"

|

OSPFv3-4-INVALIDSAID

|

4-Warning

|

SA ID '0' [chars]on interface [chars]

|

The SA ID '0' is considered invalid

|

ospf

|

"Configure a new security association with the valid Key ID"

|

OSPFv3-4-INVALIDKCNAME

|

4-Warning

|

Key chain name [chars] is invalid

|

The key-chain name configured under OSPF interface does not match global key chain configuration.

|

ospf

|

"Fix configuration. Either remove ospf authentication command " "or configure key chain in global configuration mode."

|

OSPFv3-4-INVALIDKCKEYID

|

4-Warning

|

Key ID [dec] in key chain [chars] is invalid

|

They Key ID configured in the key chain is out of range for OSPF. This may happen because the key chain allows Key ID values outside of the range which is acceptable for OSPFv3.

|

ospf

|

"Configure a new security association with a Key ID that is in " "the range 1-65535"

|

OSPFv3-5-NOKEY

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a key

|

OSPF has been configured to use cryptographic authentication however an key password has not been configured

|

ospf

|

"Configure a key for the security association"

|

OSPFv3-5-NOCRYPTOALG

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a valid cryptographic algorithm

|

OSPF has been configured to use cryptographic authentication however an algorithm has not been configured

|

ospf

|

"Configure a cryptographic-algorithm for the security association"

|

OSPFv3-5-INVALIDSADATA

|

5-Notice

|

Key chain [chars] key [dec]. Data not valid to [chars] packet on [chars]

|

OSPFv3 has been configured to use cryptographic authentication using key-chain configuration option. SA data are not however completelly valid and can not be used to authenticate sent packet or verify received received packet

|

ospf

|

"Verify global key chain configuration. Is it configured with " "key ID and algoritm supported by OSPFv3 and is key string specified?"

|

OSPFv3-3-INTERNALERR

|

3-Error

|

[chars] Internal error: [chars] [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

OSPFv3-3-NOSTART

|

3-Error

|

Unable to start process: [chars]

|

An internal software error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPFv3-3-NOBACKBONE

|

3-Error

|

[chars] Flagged as being an ABR without a backbone area

|

-

|

-

|

"Restart the OSPF process."

|

OSPFv3-6-BADCHKSUM

|

6-Information

|

[chars] Checksum Failure in database in area [chars]: LSA Type [hec] Link State Id [inet] Old Checksum [hex] New Checksum [hex]\n

|

OSPF has detected a checksum error in the database due to memory\n\ corruption.

|

-

|

"Restart OSPF process."

|

OSPFv3-4-ERRRCV

|

4-Warning

|

[chars] Received invalid packet: [chars] from %P [chars]

|

An invalid OSPF packet was received. Details are included in the error\n\ message. The cause might be a misconfigured OSPF or an internal error\n\ in the sender.

|

-

|

"Check the OSPF configuration of the receiver and the sender for\n\ inconsistency."

|

OSPFv3-4-MANET_VER_MISMATCH

|

4-Warning

|

Non-standard MANet implementation detected on neighbor [inet]

|

An OSPF packet was received with LLS data but without a Type 1 Extended Options and Flags TLV indicating an older MANet implementation.

|

-

|

"Check the version of software running on the neighbor."

|

OSPFv3-4-AREA_MISMATCH

|

4-Warning

|

[chars] Received packet with incorrect area from %P [chars] area [inet] packet area [inet]

|

An OSPF packet was received with an area ID in its header which does not match the area of this interface.

|

-

|

"Check the OSPF configuration of the receiver and the sender " "for inconsistency."

|

OSPFv3-4-NONEIGHBOR

|

4-Warning

|

[chars] Received [chars] from unknown neighbor [inet]

|

OSPF hello database description or database request packet was\n\ received but the router could not identify the sender.

|

-

|

"This situation should correct itself. " LOG_STD_RECUR_ACTION

|

OSPFv3-4-BADLENGTH

|

4-Warning

|

[chars] Invalid length [dec] in [chars] OSPF packet type [dec] from %P ID [inet] [chars]

|

-

|

-

|

-

|

OSPFv3-4-BADLSATYPE

|

4-Warning

|

[chars] Invalid lsa: [chars]: Type 0x[hec] Length 0x[hec] LSID [dec] from [inet] %P [chars]

|

The router received an LSA with invalid data. LSA contains invalid LSA type wrong checksum or wrong length. The cause is either memory corruption or unexpected behavior on a router.

|

-

|

"From a neighboring address locate the problem router.\n" "1 Collect a running configuration of the router by entering the"

|

OSPFv3-4-NORTRID

|

4-Warning

|

Process [chars] could not pick a router-id please configure manually

|

OSPFv3 failed while attempting to allocate a router ID from the IP\n\ address of one of its interfaces.

|

-

|

"Ensure that at least one interface is active up and has a valid IP "

|

OSPFv3-4-VIRTUAL_IN_NON_BACKBONE

|

4-Warning

|

[chars] Virtual link information found in non-backbone area: [chars]

|

An internal error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-DBEXIST

|

3-Error

|

[chars] DB already exist : area [chars] lsid [inet] adv [inet] type 0x[hec]

|

OSPF has a problem locating the LSA which could lead to a memory leak.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-6-ZERO_BANDWIDTH

|

6-Information

|

[chars] interface [chars] has zero bandwidth

|

The interface reports its bandwidth as zero.

|

-

|

LOG_STD_NO_ACTION

|

OSPFv3-5-ADJCHG

|

5-Notice

|

Process [dec][chars][chars] Nbr [inet] on [chars] from [chars] to [chars] [chars]

|

An OSPF neighbor has changed state. The message describes \n\ the change and the reason for it. This message appears only \n\ if the <Bold>log-adjacency-changes<NoBold> command is\n\ configured for the OSPF process.

|

-

|

LOG_STD_NO_ACTION

|

OSPFv3-3-INIT_IDB

|

3-Error

|

OSPF is enabled on [chars] during idb initialization

|

An internal error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-4-DUP_RTRID_NBR

|

4-Warning

|

[chars] detected duplicate router-id [inet] from %P on interface [chars]

|

-

|

-

|

-

|

OSPFv3-4-DUP_RTRID_AREA

|

4-Warning

|

[chars] Detected router with duplicate router ID [inet] in area [chars]

|

OSPF received hello packet from a neighbor which has the same\n\ router-id as this routing process. A full adjacency cannot be \n\ established.

|

-

|

"OSPF router-id should be unique. Change the neighbors router-id"

|

OSPFv3-4-NET_TYPE_MISMATCH

|

4-Warning

|

Received Hello from [inet] on [chars] indicating a potential \n\ network type mismatch

|

OSPF received hello packet from a neighbor which has a non-zero \n\ value in the DR or BDR field but this router is configured as \n\ point-to-point on this interface. This indicates a network type \n\ mismatch.

|

-

|

"The network type must be configured the same for all devices \n\ attached to the same link."

|

OSPFv3-3-RECONF_VL

|

3-Error

|

Process [chars] is changing router-id. Reconfigure virtual link neighbors with our new router-id

|

OSPF process is being reset and it is going to select a new router-id. This will bring down all virtual links. To make them work again virtual link configuration needs to be changed on all virtual link neighbors.

|

-

|

"Change virtual link configuration on all the virtual link " "neighbors to reflect our new router-id."

|

OSPFv3-6-UNEXPECTED_MESSAGE

|

6-Information

|

OSPFv3 has received an unexpected message: %0x / %0x

|

OSPFv3 has received an unexpected interprocess message.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-INVALID_ENCR_KEY

|

3-Error

|

Invalid encrypted key [chars].

|

The specified encrypted key is not valid.

|

-

|

"Either specify a cleartext key and enter the <CmdBold>service " "password-encryption<NoCmdBold> command for encryption or ensure " "that the specified encrypted key is valid. If the specified " "encrypted key is not valid an error message will be displayed " "during system configuration."

|

OSPFv3-3-IPSEC_POLICY_ALREADY_EXIST

|

3-Error

|

[chars] SPI [dec] is already in use with ospf

|

An attempt was made to use a SPI that has already been used.

|

-

|

"Choose a different SPI"

|

OSPFv3-3-IPSEC_POLICY_SPI_IN_USE

|

3-Error

|

[chars] SPI [dec] is already in use by a process other than ospf

|

An attempt was made to use a SPI that has already been used.

|

-

|

"Choose a different SPI. Enter the <CmdBold>show crypto ipv6 " "ipsec sa<NoCmdBold> command to view a list of SPIs that are " "already being used."

|

OSPFv3-3-IPSEC_POLICY_SPI_REUSE

|

3-Error

|

[chars] [chars] is already configured with SPI [dec].

|

An attempt was made to use a SPI that has already been used

|

-

|

"Unconfigure the SPI first or choose a different one."

|

OSPFv3-3-IPSEC_POLICY_INVALID_KEY_LEN

|

3-Error

|

[chars] The key length used with SPI [dec] is not valid

|

The key length was incorrect.

|

-

|

"Choose a valid IPsec key. An IPsec authentication key must be " "32MD5 or 40SHA-1 hexidecimal digits long."

|

OSPFv3-3-IPSEC_CREATE_POLICY_ERROR

|

3-Error

|

[chars] [chars] error occured when attempting to create an IPsec policy for SPI [dec]

|

An IPsec API error occurred. This message indicates an internal error

|

-

|

LOG_STD_RECUR_ACTION

|

OSPFv3-3-IPSEC_POLICY_NOT_EXIST

|

3-Error

|

SPI [dec] is not being used by ospf process [chars].

|

An attempt was made to unconfigure a SPI that is not being used with OSPFv3.

|

-

|

"Enter a show command to see which SPIs are used by OSPFv3"

|

OSPFv3-3-IPSEC_POLICY_STILL_IN_USE

|

3-Error

|

[chars] The policy for SPI [dec] could not be removed because it is in use.

|

An attempt was made to remove the policy for the indicated SPI but the policy was still being used by a secure socket.

|

-

|

LOG_STD_NO_ACTION

|

OSPFv3-3-IPSEC_REMOVE_POLICY_ERROR

|

3-Error

|

[chars] [chars] error occured when attemtping to remove the IPsec policy with SPI [dec]

|

An IPsec API error occurred. This message indicates an internal error

|

-

|

LOG_STD_RECUR_ACTION

|

OSPFv3-3-IPSEC_CLOSE_SS_ERROR

|

3-Error

|

[chars] Unable to close secure socket with SPI [dec] on interface [chars]

|

An IPsec API error occurred. This message indicates an internal error

|

-

|

LOG_STD_RECUR_ACTION

|

OSPFv3-3-IPSEC_REGISTER_CLIENT

|

3-Error

|

OSPFv3 was unable to register with IPsec

|

An internal error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-IPSEC_GENERAL_ERROR

|

3-Error

|

IPsec reported a GENERAL ERROR: message [chars] count [dec]

|

An internal error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-IPSEC_ERROR_MSG_RETRY

|

3-Error

|

[chars] IPsec sent a [chars] message [chars] to OSPFv3 for interface [chars]. Recovery attempt [dec]

|

An internal error occurred. The system is attempting to re-open the secure socket.

|

-

|

"The system is attempting to recover. No action needs to be taken."

|

OSPFv3-3-IPSEC_ERROR_MSG_ABORT

|

3-Error

|

[chars] IPsec sent a [chars] message [chars] to OSPFv3 for interface [chars]. Recovery aborted

|

An internal software error has occurred. The maximum number of recovery attempts have been exceeded.

|

-

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-NO_SNMP_IFINDEX

|

3-Error

|

Interface [chars] does not have an SNMP MIB ifIndex and has been disabled

|

The OSPF process has been configured to use the SNMP MIB ifIndex\n\ valuefor the interface IDs. However the ifIndex is not set on this\n\ interface so the interface can not be enabled.

|

-

|

"Unconfigure interface-id snmp-if-index for this OSPF process"

|

OSPFv3-4-NO_OUTPUTQ

|

4-Warning

|

[chars] Packet not written to the output queue

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-4-UNREC_TIMER

|

4-Warning

|

[chars] Unrecognized timer [dec] in OSPF [chars]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-4-DB_NOT_FOUND

|

4-Warning

|

[chars] Can't find LSA database type [hec] area [chars] interface [chars]

|

An internal error occured.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-4-DBD_ALLOC_FAIL

|

4-Warning

|

[chars] Could not allocate DBD packet

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-4-INV_LSA_BLD_FLG

|

4-Warning

|

[chars] Invalid build flag [hec] for LSA [inet] type 0x[hec]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-6-UNREC_VIRT_INT_TYPE

|

6-Information

|

Unrecognized virtual interface [chars]. Treat it as loopback stub route

|

The virtual interface type was not recognized by OSPFv3 so it will be treated as a loopback interface stub route.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPFv3-4-ASBR_WITHOUT_VALID_AREA

|

4-Warning

|

Router [chars] is currently an ASBR while having only one area which is a stub area

|

An ASBR must be attached to an area which can carry AS External or NSSA LSAs

|

ospf

|

"Make the area to which the router is attached into an NSSA " "or regular area."

|

OSPFv3-4-NO_GLOBAL_ADDR

|

4-Warning

|

[chars] Could not select a global IPv6 address. Virtual links require at least one global IPv6 address.

|

A virtual link was configured. For the virtual link to function a global IPv6 address must be available. However no global IPv6 address could be found on the router.

|

ospf

|

"Configure a global IPv6 address on an interface on this router."

|

OSPFv3-3-INT_INIT_FAILED

|

3-Error

|

[chars] Init failed for interface [chars] [chars].

|

The interface initialization failed. Possible reasons: 1 The area to which the interface is being attached is being

|

ospf

|

"Remove the configuration command that covers the interface " "and then try it again. " LOG_STD_RECUR_ACTION

|

OSPFv3-3-INT_ATTACHED_MULTI_AREAS

|

3-Error

|

[chars] Interface [chars] is attached to more than one area

|

The interface is on the interface list for an area other than the one which the interface links to.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPFv3-3-CFG_NBR_ALLOC_FAILED

|

3-Error

|

[chars] Could not allocate or find the neighbor

|

An internal error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPFv3-4-INVALID_METRIC

|

4-Warning

|

[chars] Area [chars]: Router [inet] originating invalid type 0x[hec] LSA ID [dec] Metric [dec] on Link ID [dec] Link Type [dec]

|

The router indicated in this message has originated an LSA with invalid metric. If this is an router LSA and link metric is zero there's a risk of routing loops and traffic loss in the network

|

ospf

|

"Configure valid metric for given LSA type and link type on " "the router originating reported LSA"

|

OSPFv3-6-INPUT_TO_BE_DEPRECATED

|

6-Information

|

[chars] will be deprecated

|

The value will be deprecated in a future version

|

ospf

|

"Refer to current command reference"

|

OSPFv3-6-UNPROCESSED_IPV4_CALLBACK

|

6-Information

|

IPv4 process call ignored.

|

An internal error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPFv3-3-CFG_OSPF_FAILED

|

3-Error

|

Only [dec] OSPFv3 process is allowed

|

The maximum number of OSPFv3 instances permitted for this IOS image has been reached

|

-

|

"Upgrade to an unrestricted IOS image"

|

OSPFv3-4-MAX_LSA_LIM

|

4-Warning

|

[chars] Maximum number of non self-generated LSA has been exceeded - [dec] LSAs

|

Maximum number of non self-generated LSA has been exceeded

|

ospf

|

"Check if some router in the network is generating large number of " "LSAs as a result of misconfiguration"

|

OSPFv3-4-MAX_LSA_THR

|

4-Warning

|

[chars] Threshold for maximum number of non self-generated LSA has been reached - [dec] LSAs

|

Threshold for maximum number of non self-generated LSA has been reached

|

ospf

|

"Check if some router in the network is generating large number of " "LSAs as a result of misconfiguration"

|

OSPFv3-4-NSSA_NO_FA

|

4-Warning

|

[chars] Process lacks forwarding address for type 7 LSA [inet] in NSSA [chars] - P-bit cleared

|

There is no viable forwarding address in the NSSA area. Hence the P-bit must be cleared and the type 7 LSA will not be translated to a type 5 LSA by the NSSA translator. Refer to RFC 3101.

|

ospf

|

"Configure at least one interface in the NSSA with " "an advertised IPv4 for IPv4 address family or IPv6 global "

|

OSPFv3-6-SHUTDOWN_START

|

6-Information

|

[chars] Shutdown started

|

OSPFv3 process has started the shutdown procedure. Another message will be logged when it completes.

|

-

|

"Wait for shutdown to complete."

|

OSPFv3-6-SHUTDOWN_COMPLETE

|

6-Information

|

[chars] Shutdown completed

|

OSPFv3 process has finished the shutdown procedure.

|

-

|

LOG_STD_NO_ACTION

|

OSPFv3-6-DFT_OPT

|

6-Information

|

Protocol timers for fast convergence are [chars].

|

Routing-default-optimize state

|

ospf

|

LOG_STD_ACTION

|

OSPFv3-6-NSF_START

|

6-Information

|

OSPFv3-[dec] NSF started

|

NSF start notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPFv3-6-NSF_COMPLETE

|

6-Information

|

OSPFv3-[dec] NSF completed

|

NSF completed notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPFv3-6-NSF_TERMINATE

|

6-Information

|

OSPFv3-[dec] NSF terminated

|

NSF terminated notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-3-CF_NOMEM

|

3-Error

|

Unable to allocate checkpoint buffer: [chars]

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospf

|

OSPF-3-CF_NOMSG

|

3-Error

|

No space in checkpoint buffer

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospf

|

OSPF-4-CF_UNKNOWN_STATUS

|

4-Warning

|

Unknown checkpoint status: [dec]

|

An internal error occured.

|

ospf

|

show tech-support ospf

|

OSPF-4-CHKPT_UNKNOWN_TYPE

|

4-Warning

|

Invalid checkpoint message type: [dec]

|

An internal error occurred.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_NOMEM

|

3-Error

|

Unable to allocate checkpoint queue entry

|

NSR will not operate due to a failure communicating with the standby.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_SEND_FAIL

|

3-Error

|

Checkpoint message send failed: [chars]

|

NSR will not operate due to a failure communicating with the standby.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_IDB_ENCODE_FAIL

|

3-Error

|

Interface [chars] cannot be encoded for NSR

|

Adjacency and interface information learned from this interface cannot be checkpointed due to an interface encoding error.

|

ospf

|

"Please verify that this interface type is supported for NSR in " "this release. If so report the problem to the TAC."

|

OSPF-3-CHKPT_IDB_DECODE_FAIL

|

3-Error

|

Interface cannot be decoded for NSR: [chars]

|

Adjacency and interface information for an interface cannot be checkpointed due to an interface decoding error.

|

ospf

|

"Please verify that this interface type is supported for NSR in " "this release. If so report the problem to the TAC."

|

OSPF-3-CHKPT_MSG

|

3-Error

|

Invalid checkpoint message: [chars] [chars]

|

NSR will not operate due to an error in a checkpoint message.

|

ospf

|

show tech-support ospf

|

OSPF-4-CHKPT_MSG_SEQ

|

4-Warning

|

Invalid checkpoint message sequence number: received [dec] expected [dec]

|

NSR has detected a duplicate checkpoint message.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_MSG_LOST

|

3-Error

|

Checkpoint message lost

|

NSR will not operate due to a dropped checkpoint message.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STATUS_LOST

|

3-Error

|

Checkpoint status lost

|

NSR will not operate due to a missing checkpoint status message.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_NO_LSA_BUFFER

|

3-Error

|

Standby synchronization error: no LSA buffer

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_LSDB_INVALID

|

3-Error

|

Standby link-state database validation failed expected/found count: [dec]/[dec] chksum: 0x%llx/0x%llx

|

NSR will not operate due to an error on the standby.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_NO_NBR

|

3-Error

|

Standby synchronization error: could not find neighbor [chars] [inet] [inet]

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_NO_NBR_IF

|

3-Error

|

Standby synchronization error: interface not attached to add neighbor [chars] [inet] [inet]

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_NO_LSDB

|

3-Error

|

Standby synchronization error: could not add lsa type [dec]

|

NSR will not operate due to an internal error.

|

ospf

|

show tech-support ospf

|

OSPF-3-CHKPT_STBY_SYNC_LOST

|

3-Error

|

Standby synchronization lost for OSPF-[dec] was: [chars]

|

Synchronization between the active and standby OSPF has been lost.

|

ospf

|

show tech-support ospf

|

OSPF-3-ISSU_NEGOTIATION

|

3-Error

|

ISSU negotiation[chars] error: [dec] [chars]

|

The OSPF ISSU session could not complete negotiation. This failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

ospf

|

LOG_STD_ACTION

|

OSPF-3-NSR_FAILED

|

3-Error

|

NSR can not recover checkpointed data for process [dec]

|

An NSR failover could not be performed because OSPF on the standby was not synchronized

|

ospf

|

show tech-support ospf

|

OSPF-3-NOSTART

|

3-Error

|

Unable to start OSPF: [chars]

|

An internal software error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPF-3-INTERNALERR

|

3-Error

|

Internal error: [chars]

|

An internal software error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPF-3-NOBACKBONE

|

3-Error

|

Flagged as being an ABR without a backbone area

|

The router was flagged as an Area Border Router ABR without backbone

|

ospf

|

"Restart the OSPF process."

|

OSPF-6-BADCHKSUM

|

6-Information

|

Checksum Failure in database in area [chars]\n Link State Id [inet] Old Checksum [hex] New Checksum [hex]\n

|

OSPF has detected a checksum error in the database due to memory corruption.

|

ospf

|

"Restart OSPF process."

|

OSPF-4-ERRRCV

|

4-Warning

|

Received invalid packet: [chars] from [inet] [chars]

|

An invalid OSPF packet was received. Details are included in the error message. The cause might be a misconfigured OSPF or an internal error in the sender.

|

ospf

|

"Check the OSPF configuration of the receiver and the sender for " "inconsistency."

|

OSPF-5-LASTKEYEXP

|

5-Notice

|

The last key has expired for interface [chars] packets sent using last valid key.

|

None of the security associations have a lifetime that include the current system time.

|

ospf

|

"Configure a new security association or alter the lifetime of a " "current security association"

|

OSPF-4-NOVALIDKEY

|

4-Warning

|

No valid authentication [chars]key is available on interface [chars]

|

-

|

ospf

|

"Configure a new key"

|

OSPF-5-EXPIREDKEY

|

5-Notice

|

Packet [chars] on interface [chars] with expired Key ID [dec].

|

The Key ID in use has a lifetime and the system time is not within that lifetime

|

ospf

|

"Configure a new key"

|

OSPF-4-INVALIDKEY

|

4-Warning

|

Key ID [dec] [chars]on interface [chars]

|

The ID is not found in the configured key chain

|

ospf

|

"Configure a new security association with the Key ID"

|

OSPF-4-INVALIDKCNAME

|

4-Warning

|

Key chain name [chars] on [chars] is invalid

|

The key-chain name configured under OSPF interface does not match global key chain configuration.

|

ospf

|

"Fix configuration. Either remove ospf authentication command " "or configure key chain in global configuration mode."

|

OSPF-4-INVALIDKCKEYID

|

4-Warning

|

Key ID [dec] in key chain [chars] is invalid

|

They Key ID configured in the key chain is out of range for OSPF. This may happen because the key chain allows Key ID values outside of the range which is acceptable for OSPF.

|

ospf

|

"Configure a new security association with a Key ID that is in " "the range 1-255"

|

OSPF-5-NOKEY

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a key

|

OSPF has been configured to use cryptographic authentication however an key password has not been configured

|

ospf

|

"Configure a key for the security association"

|

OSPF-5-NOCRYPTOALG

|

5-Notice

|

Key ID [dec] in key chain [chars] does not have a cryptographic algorithm

|

OSPF has been configured to use cryptographic authentication however an algorithm has not been configured

|

ospf

|

"Configure a cryptographic-algorithm for the security association"

|

OSPF-4-NONEIGHBOR

|

4-Warning

|

Received [chars] from unknown neighbor [inet]

|

OSPF hello database description or database request packet was received but the router could not identify the sender.

|

ospf

|

"This situation should correct itself. " LOG_STD_RECUR_ACTION

|

OSPF-4-BADLENGTH

|

4-Warning

|

Invalid length [dec] in OSPF packet type [dec] from [inet] ID [inet] [chars]

|

The system received an OSPF packet with a length field of less than normal header size or inconsistent with the size of the IP packet in which it arrived. This indicates an error in the sender of the packet.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-4-BADLSATYPE

|

4-Warning

|

Invalid lsa: [chars] Type [dec] Length [dec] LSID [inet] from [inet] [inet] [chars]

|

The router received an LSA with invalid data. LSA contains invalid LSA type wrong checksum or wrong length. The cause is either memory corruption or unexpected behavior on a router.

|

ospf

|

"From a neighboring address locate the problem router. " "1 Collect a running configuration of the router by entering the"

|

OSPF-4-CONFLICTING_LSAID

|

4-Warning

|

Process [dec] area [chars]: LSA origination prevented by LSA with same LSID but a different mask\n Existing Type [dec] LSA: LSID [inet]%m\n New Destination: [inet]%m

|

An LSA origination was prevented by a conflicit with an existing\n LSA with the same LSID but a different mask. The algorithm in\n RFC 2328 Appendix E is used to resolve conflicts when multiple\n LSAs with the same prefix and differing masks are advertised.\n When using this algorithm and host routes are advertised there\n are situations where conflict resolution is impossible and either\n the host route or the conflicting prefix is not advertised.

|

ospf

|

"Locate the prefix that is not advertised and the conflicting prefix\n" "using <CmdBold>show ip route<NoCmdBold> and " "<CmdBold>show ip ospf database<NoCmdBold>.\n" "Decide which route or prefix is more important to advertise and take\n" "steps to prevent advertising the conflicting route or prefix.\n" "If you cannot determine the nature of the error from the collected\n\ information contact your Cisco technical support representative\n\ and provide the representative with the gathered information."

|

OSPF-4-NORTRID

|

4-Warning

|

OSPF process [dec] failed to allocate unique router-id and cannot start

|

OSPF failed while attempting to allocate a unique router-id from the IP addresses of its interfaces.

|

ospf

|

"Ensure that at least one interface is active up and has a valid IP "

|

OSPF-4-VIRTUAL_IN_NON_BACKBONE

|

4-Warning

|

Virtual link information found in non-backbone area: [chars]

|

An internal software error has caused this router to generate a Router LSA that has a virtual link in a non-backbone area.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-3-DBEXIST

|

3-Error

|

area [chars] lsid [inet] mask [inet] type [dec]

|

OSPF is trying to add existing LSA to the database.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-6-ZERO_BANDWIDTH

|

6-Information

|

interface [chars] has zero bandwidth

|

The interface has reported its bandwidth as zero.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-5-ADJCHG

|

5-Notice

|

Process [dec] Nbr [inet] on [chars] from [chars] to [chars] [chars]

|

An OSPF neighbor has changed state. The message describes the change and the reason for it. This message appears only if the <Bold>log-adjacency-changes<NoBold> command is configured for the OSPF process.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-AREACHG

|

6-Information

|

[inet]%m changed from area [chars] to area [chars]

|

An OSPF configuration change has caused a network range to change areas.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-MODECHG

|

6-Information

|

Base topology enabled on interface [chars] attached to MTR compatible mode area [chars]

|

OSPF Interfaces attached to MTR compatible OSPF areas require the base topology to be enabled

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-4-DUP_RTRID_NBR

|

4-Warning

|

OSPF detected duplicate router-id [inet] from [inet] on interface [chars]

|

OSPF has received hello packet from a neighbor that has the same router ID as this routing process. A full adjacency cannot be established.

|

ospf

|

"The OSPF router ID should be unique. Change the router ID of the " "neighbor."

|

OSPF-4-DUP_RTRID_AREA

|

4-Warning

|

Detected router with duplicate router ID [inet] in area [chars]

|

OSPF has detected a router in the area that has the same router ID as this routing process. Duplicate router IDs may result in network instability causing some destinations to be unreachable.

|

ospf

|

"The OSPF router ID should be unique. Make sure all routers in the " "area have unique router ID."

|

OSPF-4-NET_TYPE_MISMATCH

|

4-Warning

|

Received Hello from [inet] on [chars] indicating a potential \n\ network type mismatch

|

OSPF received hello packet from a neighbor which has a non-zero \n\ value in the DR or BDR field but this router is configured as \n\ point-to-point on this interface. This indicates a network type \n\ mismatch.

|

-

|

"The network type must be configured the same for all devices \n\ attached to the same link."

|

OSPF-4-FLOOD_WAR

|

4-Warning

|

Process [dec] [chars] LSA ID [inet] type-[dec] adv-rtr [inet] in area [chars]

|

Router is extensively re-originating or flushing the LSA reported by this error message

|

ospf

|

"If this router is flushing the network LSA it means the " "router received a network LSA whose LSA ID conflicts with " "the IP address of one of the router's interfaces and flushed " "the LSA out of the network. For OSPF to function correctly " "the IP addresses of transit networks must be unique. " "Conflicting routers are the router reporting this error " "message and the router with the OSPF router ID reported as " "adv-rtr in this message. " "If this router is re-originating an LSA highly probably some " "other router is flushing this LSA out of the network. Find " "that router and avoid the conflict. Conflict for type-2 LSA " "may be due to duplicate LSA ID for type-5 LSA it may be " "duplicate router-id on the router reporting this error message" " and on the routers connected to the different area." "In an unstable network this message may also warn of " "extensive re-origination of LSA for some other reason. " "Contact your Cisco technical support representative " "to investigate such a case."

|

OSPF-3-RECONF_VL

|

3-Error

|

OSPF process [dec] is changing router-id. Reconfigure virtual link neighbors with our new router-id

|

OSPF process is being reset and it is going to select a new router-id. This will bring down all virtual links. To make them work again virtual link configuration needs to be changed on all virtual link neighbors.

|

ospf

|

"Change virtual link configuration on all the virtual link " "neighbors to reflect our new router-id."

|

OSPF-3-LSA_LEN

|

3-Error

|

Area [chars] router-LSA of length [dec] bytes plus update overhead bytes is too large to flood.

|

The router tried to build a router-LSA which is larger than the huge system buffer size or the OSPF protocol imposed maximum.

|

ospf

|

"If the reported total length LSA size plus " "overhead is larger than the huge system "

|

OSPF-4-BADLSAMASK

|

4-Warning

|

Bad LSA mask: Type [dec] LSID [inet] Mask [inet] from [inet] \n NOTE: This route will not be installed in the routing table.

|

The router received an LSA with an invalid LSA mask. The cause is likely due to wrong configuration from the LSA originator.

|

ospf

|

"Find the originating router of this LSA with bad mask correct " "any misconfiguration of this LSA's network. For further debugging " "call your Cisco technical support representative for assistance."

|

OSPF-4-OSPF_MAX_LSA

|

4-Warning

|

Maximum number of non self-generated LSA has been exceeded \ospf [dec]\ - [dec] LSAs

|

Maximum number of non self-generated LSA has been exceeded

|

ospf

|

"Check if some router in the network is " "generating large number of LSAs as a result " "of misconfiguration"

|

OSPF-4-OSPF_MAX_LSA_THR

|

4-Warning

|

Threshold for maximum number of non self-generated LSA has been reached \ospf [dec]\ - [dec] LSAs

|

Threshold for maximum number of non self-generated LSA has been reached

|

ospf

|

"Check if some router in the network is " "generating large number of LSAs as a result " "of misconfiguration"

|

OSPF-3-NO_SNMP_IFINDEX

|

3-Error

|

Interface [chars] does not have an SNMP MIB ifIndex and has been disabled

|

The OSPF process has been configured to use the SNMP MIB ifIndex value for the interface IDs. However the ifIndex is not set on this interface so the interface can not be enabled.

|

ospf

|

"Unconfigure interface-id snmp-if-index for this OSPF process"

|

OSPF-4-NO_OUTPUTQ

|

4-Warning

|

Packet not written to the output queue

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-4-UNREC_TIMER

|

4-Warning

|

Unrecognized timer [dec] in OSPF [chars]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-4-INV_LSA_BLD_FLG

|

4-Warning

|

Invalid build flag [hec] for LSA [inet] type [dec]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-4-AREA_ALLOC_FAIL

|

4-Warning

|

Can not allocate memory for area structure

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-6-PROC_REM_FROM_INT

|

6-Information

|

OSPF process [dec] removed from interface [chars]

|

The OSPF process was removed from the interface due to IP VRF removal.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-UNREC_VIRT_INT_TYPE

|

6-Information

|

Unrecognized virtual interface [chars]. Treat it as loopback stub route

|

The virtual interface type was not recognized by OSPF so it will be treated as a loopback interface stub route.

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-4-RTRID_IN_USE

|

4-Warning

|

Router-ID [inet] is in use by ospf process [dec]

|

Attempted to assign a Router ID which is in use by another process

|

ospf

|

"Configure another Router ID for one of the " "processes."

|

OSPF-4-ASBR_WITHOUT_VALID_AREA

|

4-Warning

|

Router is currently an ASBR while having only one area which is a stub area

|

An ASBR must be attached to an area which can carry AS External or NSSA LSAs

|

ospf

|

"Make the area to which the router is attached into an NSSA or " "regular area."

|

OSPF-4-NO_IPADDRESS_ON_INT

|

4-Warning

|

No IP address for interface [chars]

|

Interface is not point-to-point and is unnumbered

|

ospf

|

"Change interface type or give the interface an IP address"

|

OSPF-3-INT_INIT_FAILED

|

3-Error

|

Init failed for interface [chars] [chars].

|

The interface initialization failed. Possible reasons: 1 The area to which the interface is being attached is being

|

ospf

|

"Remove the configuration command that covers the interface " "and then try it again. " LOG_STD_RECUR_ACTION

|

OSPF-3-INT_ATTACHED_MULTI_AREAS

|

3-Error

|

Interface [chars] is attached to more than one area

|

The interface is on the interface list for an area other than the one which the interface links to.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-3-CFG_NBR_ALLOC_FAILED

|

3-Error

|

Could not find or allocate neighbor [inet]

|

An internal error occurred.

|

ospf

|

LOG_STD_ACTION

|

OSPF-4-CFG_NBR_INVALID_NET_TYPE

|

4-Warning

|

Can not use configured neighbor [inet] on [chars]. Neighbor command only allowed on NBMA and P2MP networks

|

The configured neighbor was found on a network for which the network type was neither NBMA nor point-to-multipoint

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-4-CFG_NBR_INVALID_OPT_ON_P2MP

|

4-Warning

|

Can not use configured neighbor [inet] on [chars]. Cost or database-filter is required

|

The configured neighbor was found on a point-to-multipoint broadcast network. Either the cost or database-filter option needs to be configured.

|

ospf

|

"Check the configuration options for the neighbor command and correct " "the options or the network type for the neighbor's interface."

|

OSPF-4-CFG_NBR_INVALID_OPT_ON_P2MP_NB

|

4-Warning

|

Can not use configured neighbor [inet] on [chars] for topology [chars]. Neighbor needs to be configured under base topology

|

The configured neighbor was found on a point-to-multipoint non-broadcast network for a non-base topology. Neighbor needs to be configured under base topology.

|

ospf

|

"Check the configuration options for the neighbor command and correct " "the options or the network type for the neighbor's interface."

|

OSPF-4-CFG_NBR_INVALID_OPT_ON_NBMA

|

4-Warning

|

Can not use configured neighbor [inet] on [chars] for topology [chars]. Neighbor command only allowed on P2MP network for non-base topology

|

The configured neighbor was found on a NBMA network for a non-base topology. Neighbor can not be configured under this topology.

|

ospf

|

"Check the configuration for the neighbor command and correct it" "or change the network type for the neighbor's interface."

|

OSPF-4-CFG_NBR_DEFAULT_OPT_ON_P2MP

|

4-Warning

|

[chars] Configured neighbor [inet] - Ignore incompatible configured options use default. Allowed options on P2MP interfaces are cost and database-filter

|

The configured neighbor was found on a point-to-multipoint network and either the poll-interval or priority option was configured. These options are only allowed on NBMA type networks.

|

ospf

|

"Check the configuration options for the neighbor command and correct " "the options or the network type for the neighbor's interface."

|

OSPF-4-CFG_NBR_DEFAULT_OPT_ON_NBMA

|

4-Warning

|

[chars] Configured neighbor [inet] - Ignore incompatible configured options use default. Allowed options on NBMA interfaces are poll-interval and priority

|

The configured neighbor was found on a NBMA network and either the cost or database-filter option was configured. These options are only allowed on point-to-multipoint type networks.

|

ospf

|

"Check the configuration options for the neighbor command and correct " "the options or the network type for the neighbor's interface."

|

OSPF-4-INVALID_METRIC

|

4-Warning

|

OSPF-[dec] Area [chars]: Router [inet] originating invalid type [dec] LSA ID [inet] Metric [dec] on Link ID [inet] Link Type [dec]

|

The router indicated in this message has originated an LSA with invalid metric. If this is an router LSA and link metric is zero there's a risk of routing loops and traffic loss in the network

|

ospf

|

"Configure valid metric for given LSA type and link type on " "the router originating reported LSA"

|

OSPF-6-BAD_LSA_COUNT

|

6-Information

|

OSPF-[dec] Area [chars]: LSA ID [inet] Type [dec] Adv-rtr [inet] LSA counter [chars]

|

An internal error has been self corrected. There's no operational impact related to this error message.

|

ospf

|

show tech-support ospf

|

OSPF-4-NSSA_NO_FA

|

4-Warning

|

OSPF process [dec] lacks forwarding address for type 7 LSA [inet] in NSSA [chars] - P-bit cleared

|

There is no viable forwarding address in the NSSA area. Hence the P-bit must be cleared and the type 7 LSA will not be translated to a type 5 LSA by the NSSA translator. Refer to RFC 3101.

|

ospf

|

"Configure at least one interface in the NSSA with " "an advertised IP address. A loopback is preferable " "since advertisement will not be dependent on the " "underlying layer 2 state."

|

OSPF-6-RTR_WRONG_REFCNT

|

6-Information

|

OSPF-[dec] Invalid reference count for [inet]

|

Negative database reference count

|

ospf

|

show tech-support ospf

|

OSPF-3-BAD_LSA_BUILD

|

3-Error

|

OSPF-[dec]: Bad build request for LSA type [dec] LSID [inet] mask [inet]

|

LSA was not originated due to internal software error

|

ospf

|

show tech-support ospf

|

OSPF-3-CFG_OSPF_FAILED

|

3-Error

|

Only [dec] OSPF process is allowed

|

The limit of number of allowed OSPF instances has reached

|

ospf

|

"Don't configure more than allowed instances"

|

OSPF-4-SR_APP_REG_FAIL

|

4-Warning

|

[chars] failed to register with SR_APP with error [dec]

|

OSPF process registration with SR APP failed.

|

ospf

|

"Reconfigure segment routing and Restart OSPF process."

|

OSPF-4-SR_MFI_REG_FAIL

|

4-Warning

|

[chars] failed to register with MFI with error [dec]

|

Disable/Re-Enable segment-routnig in this OSPF Process.

|

ospf

|

"Disable/Re-Enable segment-routing in this OSPF process."

|

OSPF-4-SR_APP_GET_ATTR_FAIL

|

4-Warning

|

[chars] failed to get SR attributes from SR_APP with error [dec]

|

OSPF process failed to get SR attributes.

|

ospf

|

"Reconfigure segment routing attributes."

|

OSPF-6-SRMS_DB_FREE

|

6-Information

|

[chars] LSA [dec]/[inet]/[inet] freed while linked to srms entry [inet]/[dec] range [dec]

|

OSPF process free LSA which is still linked to SRMS. \n Necessary actions has been taken and message has no functional impact

|

ospf

|

"Contact your Cisco technical support representative."

|

OSPF-6-DFT_OPT

|

6-Information

|

Protocol timers for fast convergence are [chars].

|

Routing-default-optimize state

|

ospf

|

LOG_STD_ACTION

|

OSPF-6-NSF_START

|

6-Information

|

OSPF-[dec] NSF started

|

NSF start notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-NSF_COMPLETE

|

6-Information

|

OSPF-[dec] NSF completed

|

NSF completed notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-NSF_TERMINATE

|

6-Information

|

OSPF-[dec] NSF terminated

|

NSF terminated notification

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF-6-DISTLS_DUPID

|

6-Information

|

OSPF-[dec] is already using Link state distribution instance [dec]. Please configure a unique value

|

Link state distribution instance-id should be unique across all OSPF instances

|

ospf

|

LOG_STD_NO_ACTION

|

OSPF_NSR-3-CF_ADD_CLIENT

|

3-Error

|

Error adding OSPF checkpoint client: [chars]

|

OSPF was not able to register as a client of the checkpoint facility

|

ospf

|

show tech-support ospf

|

OSPF_NSR-3-CF_NOMEM

|

3-Error

|

Unable to allocate checkpoint buffer: [chars]

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospf

|

OSPF_NSR-3-CF_NOMSG

|

3-Error

|

No space in checkpoint buffer

|

NSR operation may be degraded to a lack of memory.

|

ospf

|

show tech-support ospf

|

OSPF_NSR-3-CHKPT_MSG

|

3-Error

|

Invalid checkpoint message: [chars] [chars]

|

NSR will not operate due to an error in a checkpoint message.

|

ospf

|

show tech-support ospf

|

OSPF_NSR-2-ISSU_INIT

|

2-Critical

|

ISSU client initialization failed to [chars] error: [dec] [chars]

|

The OSPF ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

ospf

|

LOG_STD_ACTION

|

OSPF_NSR-3-ISSU_SESSION_UNREGISTR

|

3-Error

|

OSPF[chars] ISSU client failed to unregister session information error: [dec] [chars]

|

The OSPF ISSU client failed to unregister session information.

|

ospf

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

OSPF_NSR-3-ISSU_TRANSFORM_FAIL

|

3-Error

|

OSPF[chars] ISSU client [chars] transform failed for message type [dec] [chars]: [dec] [chars]

|

The OSPF ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the Archive state between the active device and the standby device is not identical.

|

ospf

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

OSPF_NSR-3-ISSU_MSG_SIZE

|

3-Error

|

OSPF[chars] ISSU client failed to get the MTU for message type [chars] [dec]:

|

The OSPF ISSU client failed to calculate the MTU for the specified message. The OSPF ISSU client is not able to send the message to the standby device.

|

ospf

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

OSPF-4-NULL_LINKAGE

|

4-Warning

|

Doubly linked list linkage is NULL

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-4-NULL_PREV_LINKAGE

|

4-Warning

|

Doubly linked list prev linkage is NULL [hec]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-3-NOSELF

|

3-Error

|

[chars] iterface [chars] interface state [dec]

|

An internal error occurred.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-3-UNKNOWNSTATE

|

3-Error

|

Reached unknown state in neighbor state machine

|

An internal software error in this router has resulted in an invalid neighbor state during database exchange.

|

ospf

|

LOG_STD_SH_TECH_ACTION

|

OSPF-6-LRIB_WRONG_REFCNT

|

6-Information

|

[chars] Invalid reference count for [chars]

|

Negative database reference count

|

ospf

|

show tech-support ospf

|

IPRT-3-NOMEMORY

|

3-Error

|

No memory available for [chars]

|

The requested operation failed because of a low memory condition.

|

-

|

"Reduce other system activity to ease memory demands. If conditions " "warrant upgrade to a larger memory configuration."

|

IPRT-2-COMPRESS

|

2-Critical

|

Bad route_compress call sdb= [hec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-3-PATHIDX

|

3-Error

|

Bad path pointer of [hec] for [inet] [dec] max

|

A software error occurred.

|

-

|

LOG_STD_ACTION

|

IPRT-3-BADCOMLIST

|

3-Error

|

Community list check with bad list [dec]

|

A user specified an invalid BGP community list number.

|

-

|

"Check the system configuration to make sure that the community list " "specified falls within the valid range."

|

IPRT-3-IPTABLEINIT

|

3-Error

|

IP routing table creation failure - [chars]

|

An internal software error occurred preventing the creation of new IP routing table.

|

-

|

"Copy the message exactly as it appears and report it to your " "technical support representative."

|

IPRT-3-RIB_ACC_HDLR_INIT

|

3-Error

|

Error Registering [chars] RIB handlers with RIB Access Infra

|

An internal software error occurred preventing Access to RIB Data.

|

ribinfra

|

"Copy the message exactly as it appears and report it to your " "technical support representative."

|

IPRT-4-REDIST_MAX_PFX

|

4-Warning

|

Redistribution prefix limit has been reached \[chars]\ - [dec] prefixes

|

We have reached the maximum number of redistributed prefixes

|

-

|

"Check if redistribution of large number of prefixes is " "desired and has not been configured by mistake"

|

IPRT-4-REDIST_THR_PFX

|

4-Warning

|

Redistribution prefix threshold has been reached \[chars]\ - [dec] prefixes

|

We have reached the threshold level of number of redistributed prefixes

|

-

|

"Check if redistribution of large number of prefixes is " "desired and has not been configured by mistake"

|

IPRT-3-ROUTELIMITWARNING

|

3-Error

|

IP routing table limit warning - [chars]

|

The number of routes in the named IP routing table has reached the configured warning limit.

|

-

|

"Reduce the number of routes in the table or reconfigure the limit"

|

IPRT-3-ROUTELIMITEXCEEDED

|

3-Error

|

IP routing table limit exceeded - [chars]

|

The number of routes in the named IP routing table has reached the configured limit. No further routes will be added to the table

|

-

|

"Reduce the number of routes in the table or reconfigure the limit"

|

IPRT-4-ROUTECOUNTNEGATIVE

|

4-Warning

|

IP route counter negative - [chars] [inet] Attempt: [dec]

|

Attempt to decrement IP route counter into negative value

|

ribinfra

|

"Use "clear ip route *" command to reset the route counter. If " "the message still comes out consistently copy the messages exactly " "as they appear and report it to your technical support " "representative."

|

IPRT-4-BADRIBDB

|

4-Warning

|

Attempt to remove a next hop from the wrong table. Attempted: [chars] should be: [chars] prefix: [inet]

|

Attempt to remove a next hop from the wrong routing table

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-4-BADTRACKOBJECTTYPE

|

4-Warning

|

can't track this type of object

|

Route maps only support STATE type track objects. This object is not a STATE object

|

-

|

"Reconfigure the track object to make it a STATE object."

|

IPRT-6-STATICROUTESACROSSVRF

|

6-Information

|

Un-installing static route [inet]%m from [chars] routing table with outgoing interface [chars]

|

Restricting the access of static routes that point across vrfs

|

-

|

"Remove the static routes that are pointing accross VRF interfaces"

|

IPRT-6-STATICROUTESACROSSTOPO

|

6-Information

|

Cannot install inter- topology static route [inet]%m topology [chars] on outgoing interface [chars]

|

Restricting the access of static routes that point across topologies

|

-

|

"Remove the static routes that are pointing accross topology interfaces"

|

IPRT-3-BADRFREG

|

3-Error

|

Unable to register IP Routing as a client of RF.

|

This is a severe error as far as IP routing NSF is concerned

|

-

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

IPRT-2-IPTABLEERROR

|

2-Critical

|

IP routing table [chars] initialization failure - [chars]

|

An internal software error occurred preventing the creation of new IP routing table.

|

-

|

"Copy the message exactly as it appears and report it to your " "technical support representative."

|

IPRT-3-RIBTABLEERROR

|

3-Error

|

RIB error [dec] on [chars] - [chars]

|

An internal software error occurred processing an event associated with a routing table.

|

-

|

"Copy the message exactly as it appears and report it to your " "technical support representative."

|

IPRT-4-RWATCH_BFDNEIGHBOR_CREATE_ERROR

|

4-Warning

|

RIB Rwatch failed to create bfd neighbor session proctype [dec] src_topoid [hec] dst_topoid [hec] [chars][chars][chars] neighbor [chars]

|

RIB_INT_ERR_EXPLANATION

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-4-RWATCH_UPCALL_INIT_ERROR

|

4-Warning

|

RIB Rwatch failed to initialize the upcall table afi [dec]

|

RIB_INT_ERR_EXPLANATION

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-4-RWATCH_BFDNEIGHBOR_SESS_WAVL_INSERT_ERROR

|

4-Warning

|

RIB Rwatch failed to insert bfd neighbor session into WAVL tree proctype [dec] topoid [hec] [chars] neighbor [chars]

|

RIB_INT_ERR_EXPLANATION

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

IPRT-4-RWATCH_NEIGHBOR_WAVL_DELETE_ERROR

|

4-Warning

|

RIB Rwatch neighbor not found in WAVL tree for deletion client : [chars] topoid : [hec] interface : [chars] binding label: [chars] address : [chars]

|

RIB_INT_ERR_EXPLANATION

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

IPRT-4-RWATCH_TRKSN_DELETE_ERROR

|

4-Warning

|

RIB Rwatch tracked sequence number [dec] not found for client : [chars] topoid : [hec] prefix : [chars] prefix_len : [dec]

|

RIB_INT_ERR_EXPLANATION

|

ribinfra

|

LOG_STD_RECUR_ACTION

|

IPRT-3-VIAUPD_ERROR

|

3-Error

|

Error [dec] inserting additional path for [inet]%m via [inet]%m

|

RIB_INT_ERR_EXPLANATION

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-3-VIAUPD_ALLOC_ERROR

|

3-Error

|

Error allocating [dec] next hops for [inet]%m via [inet]%m

|

RIB_INT_ERR_EXPLANATION

|

-

|

LOG_STD_RECUR_ACTION

|

IPRT-3-NOTSAMEOWNER

|

3-Error

|

SAME_PROTO dist_status [dec] from [cha
