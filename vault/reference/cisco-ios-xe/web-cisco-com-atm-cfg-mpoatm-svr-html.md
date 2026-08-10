---
title: "Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T - Configuring the Multiprotocol over ATM Server [Cisco IOS 15.5M&T] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-atm-cfg-mpoatm-svr-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-cfg-mpoatm-svr.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discriminati"
---

# Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T - Configuring the Multiprotocol over ATM Server [Cisco IOS 15.5M&T] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-cfg-mpoatm-svr.html (capture: 2026-06-13, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-cfg-mpoatm-svr.html (Cisco IOS / IOS XE configuration guides, fetched 2026-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

Book Contents

- Configuring ATM
- AAL1 CES on AIM-ATM
- DHCP Client on WAN Interfaces
- Lossless Compression and ATM Cell Switching and BITS Clocking
- ATM Multilink PPP Support on Multiple VCs
- ATM OAM Support for F5 Continuity Check
- ATM OAM Ping
- ATM Policing by Service Category for SVC SoftPVC
- Configuring ATM SNMP Trap and OAM Enhancements
- ATM SVC Troubleshooting Enhancements
- ATM Software Segmentation and Reassembly
- Unspecified Bit Rate Plus and ATM Enhancements
- Enhanced Voice and QoS for ADSL and G.SHDSL
- End of Life for Multiprotocol over ATM
- Multiprotocol over ATM Overview
- Configuring the Multiprotocol over ATM Client
- Configuring the Multiprotocol over ATM Server
- Configuring Token Ring LAN Emulation MPOA
- MPLS Diff-Serv-aware Traffic Engineering over ATM
- End of Life for LAN Emulation
- LAN Emulation Overview
- Configuring LAN Emulation
- Configuring Token Ring LAN Emulation
- SNMP Trap Support for the Virtual Switch Interface Master MIB
- VLAN 0 Priority Tagging Support
- Preserve 802.1Q Tagging with 802.1P Marking over ATM PVCs for xDSL Uplinks
- Reuse MAC for ATM Route-Bridge Encapsulation
- Index

Find Matches in This Book Log in to Save Content Available Languages

Download Options

- PDF - Complete Book (8.16 MB) PDF - This Chapter (137.0 KB)

View with Adobe Reader on a variety of devices

- ePub - Complete Book (2.23 MB)

View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone

- Mobi - Complete Book (4.82 MB)

View on Kindle device or Kindle app on multiple devices

## Results

Updated: December 2, 2012

## Chapter: Configuring the Multiprotocol over ATM Server

- Finding Feature Information
- How MPS Works

- MPS-NHRP-Routing Interaction
- Shortcut Domains

- MPS Configuration Task List

- Configuring the ELAN ID
- Configuring the MPS
- Configuring the MPS Variables
- Monitoring and Maintaining the MPS

- MPS Configuration Example
- Feature Information for the Multiprotocol over ATM Client
-

# Configuring the Multiprotocol over ATM Server

Last Updated: December 4, 2012

The Multiprotocol over ATM (MPOA) server (MPS) supplies the forwarding information used by the MPOA clients (MPCs). The MPS responds with the information after receiving a query from a client. To support the query and response functions, MPOA has adopted the Next Hop Resolution Protocol (NHRP). The MPS on the router can also terminate shortcuts.

For a complete description of the commands in this chapter, refer to the the *Cisco IOS Switching Services Command Reference*. To locate documentation of other commands that appear in this chapter, use the command reference master index or search online.

- **Finding Feature Information**
- **How MPS Works**
- **MPS Configuration Task List**
- **MPS Configuration Example**
- **Feature Information for the Multiprotocol over ATM Client**
- ****

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest caveats and feature information, see [Bug Search Tool](http://www.cisco.com/cisco/psn/bssprt/bss) and the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the feature information table at the end of this module.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/go/cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required.

## How MPS Works

The MPS software module implements the functionality of the MPS in compliance with the ATM Forum MPOA specification. The following sections describe the functions of MPS:

- **MPS-NHRP-Routing Interaction**
- **Shortcut Domains**

### MPS-NHRP-Routing Interaction

MPS must interact with the NHRP module in the router to smoothly propagate MPOA/NHRP packets end to end. MPOA frames are identical to NHRP frames except for some specific op-codes and extensions for MPOA.

The following process explains the interaction of MPS and NHRP:

1. MPS converts MPOA resolution requests to NHRP requests and sends it either to the next hop MPS or to the Next Hop Server (NHS), depending on the configuration. MPS searches for the next hop routing information to determine the interface and sends the packet with correct encapsulation to an MPS or an NHS.
2. NHS sends resolution requests to MPS when the next hop is on a LAN Emulation (LANE) cloud or when NHS is unsure of the packet destination. MPS may do further processing, such as prompt NHS to terminate the request or throw away the packet.
3. NHS sends resolution replies to MPS when the next hop interface is LANE or when the replies terminate in the router. Then MPS sends an MPOA resolution reply to the MPC.

### Shortcut Domains

Within a router, it is possible to permit shortcuts between one group of LAN Emulation Clients (LECs) and deny it between some other groups of LECs. Cisco introduces a notion of network ID associated with an MPS. By default, all the MPSs in a router get a network ID of 1.

If the administrator wants to segregate traffic, then MPSs can be given different network IDs, in effect preventing shortcuts between LECs served by different MPSs. This can be configured in the definition of an MPS database.

If a router has both MPS and NHRP configured, then the same network ID is required to facilitate requests, replies, and shortcuts across the MPS and NHRP. The interface-specific NHRP command (ip nhrp network-id) must be the same for an MPS; otherwise, there will be a disjointed network.

## MPS Configuration Task List

- **Configuring the ELAN ID**
- **Configuring the MPS**
- **Configuring the MPS Variables**
- **Monitoring and Maintaining the MPS**

### Configuring the ELAN ID

For MPOA to work properly, a LANE client must have an ELAN ID for all ELANs represented by the LANE clients.

|
**Caution** |

---

If an ELAN ID is supplied by both commands, make sure that the ELAN ID matches in both.

---

To configure an ELAN ID, use either of the following commands in lane database configuration mode or in interface configuration mode when starting up the LAN Emulation Client Server (LECS) for that ELAN:

|

Command

|

Purpose

|

```

Router(lane-config-dat)# name *elan-name*
elan-id *id*

```

|

Configures the ELAN ID in the LECS database to participate in MPOA.

|

```

Router(lane-config-dat)# lane server-bus {ethernet | tokenring} *elan-name*
[elan-id *id*
]
```

|

Configures the LAN Emulation Server (LES) with the ELAN ID to participate in MPOA.

### Configuring the MPS

To configure an MPS, use the following commands beginning in global configuration mode. The MPS starts functioning only after it is attached to a specific hardware interface:

**SUMMARY STEPS**

**1.**    Router(config)# mpoa server config name*mps-name *

**2.**    Router(config)# interface atm {*slot/port* | *number* }

**3.**    Router(config-if)# mpoa server name*mps-name *

**4.**    Router(config-if)# interface atm {*slot/port.subinterface-number* | *number*.*subinterface-number* }

**5.**    Router(config-subif)# lane client mpoa server name*mps-name *

**DETAILED STEPS**
|   | Command or Action | Purpose
| **Step 1** | Router(config)# mpoa server config name*mps-name *  |

In global configuration mode, defines an MPS with the specified name.

| **Step 2** | Router(config)# interface atm {*slot/port* | *number* }  |

Specifies the ATM interface to attach the MPS.

| **Step 3** | Router(config-if)# mpoa server name*mps-name *  |

In interface configuration mode, attaches the MPS to the ATM interface.

| **Step 4** | Router(config-if)# interface atm {*slot/port.subinterface-number* | *number*.*subinterface-number* }   |

Specifies the ATM interface to bind the MPS to a LEC.

| **Step 5** | Router(config-subif)# lane client mpoa server name*mps-name *  |

In subinterface configuration mode, binds a LANE client to the specified MPS.

### Configuring the MPS Variables

An MPS must be defined with a specified name before you can change the MPS variables specific to that MPS.

To change MPS variables specific only to a particular MPS, use the following commands beginning in MPS configuration mode:

**SUMMARY STEPS**

**1.**    Router(mpoa-server-config)# mpoa server config name*mps-name *

**2.**    Router(mpoa-server-config)# atm-address*atm-address *

**3.**    Router(mpoa-server-config)# holding-time*time *

**4.**    Router(mpoa-server-config)# keepalive-lifetime*time *

**5.**    Router(mpoa-server-config)# keepalive-time*time *

**6.**    Router(mpoa-server-config)# network-id*id *

**DETAILED STEPS**
|   | Command or Action | Purpose
| **Step 1** | Router(mpoa-server-config)# mpoa server config name*mps-name *  |

Defines an MPS with the specified name.

| **Step 2** | Router(mpoa-server-config)# atm-address*atm-address *  |

(Optional) Specifies the control ATM address that the MPS should use (when it is associated with a hardware interface).

| **Step 3** | Router(mpoa-server-config)# holding-time*time *  |

(Optional) Specifies the holding time value for the MPS-p7 variable of the MPS.

| **Step 4** | Router(mpoa-server-config)# keepalive-lifetime*time *  |

(Optional) Specifies the keepalive lifetime value for the MPS-p2 variable of the MPS.

| **Step 5** | Router(mpoa-server-config)# keepalive-time*time *  |

(Optional) Specifies the keepalive time value for the MPS-p1 variable of the MPS.

| **Step 6** | Router(mpoa-server-config)# network-id*id *  |

(Optional) Specifies the network ID of the MPS.

### Monitoring and Maintaining the MPS

To monitor and maintain the configuration of an MPS, use the following commands in EXEC mode, as needed:

|

Command

|

Purpose

|

```

Router# show mpoa default-atm-addresses
```

|

Displays default ATM addresses for an MPS.

|

```

Router# show mpoa server [name *mps-name*
]
```

|

Displays information about a specified server or all servers depending on the specified name of the required server.

|

```

Router# show mpoa server [name *mps-name*
] cache [ingress | egress] [ip-address *ip-address*
]
```

|

Displays ingress and egress cache entries associated with a server.

|

```

Router# show mpoa server [name *mps-name*
] statistics
```

|

Displays all the statistics collected by a server including the ingress and egress cache entry creations, deletions, and failures.

|

```

Router# clear mpoa server [name *mps-name*
] cache [ingress | egress] [ip-addr *ip-addr*
]
```

|

Clears cache entries.

|

```

Router# mpoa server name *mps-name*
trigger ip-address *ip-address*
[mpc-address *mpc-address*
]
```

|

Originates an MPOA trigger for the specified IP address to the specified client. If a client is not specified, the MPOA is triggered to all the clients.

## MPS Configuration Example

This section contains an example of the commands needed to configure an MPS. The lines beginning with exclamation points (!) are comments explaining the command shown on the following line. The figure below shows an example of how you can configure your system to utilize MPOA.

| Figure 1 | Example of an MPOA Configuration

The following example configures the MPS and attaches the MPS to a hardware interface:

```

! Define the MPS "MYMPS"
mpoa server config name MYMPS
! Leave everything as default
exit
! Enter into interface config mode
interface ATM 1/0
! Attach MPS MYMPS to the HW interface
mpoa server name MYMPS
! Go back up to global config mode
exit

```

The following example shows a typical MPS configuration file:

```

version 11.3
hostname MPS
! Define the MPS "mps"
mpoa server config name mps
! Specify the ATM interface to which the MPS is attached
interface ATM4/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
lane config auto-config-atm-address
mpoa server name mps
! Specify the ATM interface that contains the LEC to which you will bind the MPS
interface ATM4/0.1 multipoint
ip address 1.1.1.2 255.255.255.0
lane client mpoa server name mps
lane client ethernet elan1
interface ATM4/0.2 multipoint
ip address 1.1.2.1 255.255.255.0
lane client mpoa server name mps
lane client ethernet elan2
end

```

## Feature Information for the Multiprotocol over ATM Client

The following table provides release information about the feature or features described in this module. This table lists only the software release that introduced support for a given feature in a given software release train. Unless noted otherwise, subsequent releases of that software release train also support that feature.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/go/cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required.

| Table 1 | Feature Information for the Multiprotocol over ATM Client
|

Feature Name

|

Releases

|

Feature Information

|

Multiprotocol over ATM Server

|

12.0(1) 12.1(1)E

|

The Multiprotocol over ATM (MPOA) server (MPS) supplies the forwarding information used by the MPOA clients (MPCs). The MPS responds with the information after receiving a query from a client. To support the query and response functions, MPOA has adopted the Next Hop Resolution Protocol (NHRP). The MPS on the router can also terminate shortcuts.

The following commands were introduced or modified: clear mpoa server cache, debug mpoa server, lane client mpoa server name, mpoa server config name, mpoa server name, show mpoa server, show mpoa server cache, show mpoa server statistics.

##

Cisco and the Cisco logo are trademarks or registered trademarks of Cisco and/or its affiliates in the U.S. and other countries. To view a list of Cisco trademarks, go to this URL: [www.cisco.com/go/trademarks](http://www.cisco.com/go/trademarks). Third-party trademarks mentioned are the property of their respective owners. The use of the word partner does not imply a partnership relationship between Cisco and any other company. (1110R)

Any Internet Protocol (IP) addresses and phone numbers used in this document are not intended to be actual addresses and phone numbers. Any examples, command display output, network topology diagrams, and other figures included in the document are shown for illustrative purposes only. Any use of actual IP addresses or phone numbers in illustrative content is unintentional and coincidental.

© 2012 Cisco Systems, Inc. All rights reserved.

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
