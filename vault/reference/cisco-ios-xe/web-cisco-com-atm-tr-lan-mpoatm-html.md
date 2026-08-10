---
title: "Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T - Configuring Token Ring LAN Emulation MPOA [Cisco IOS 15.5M&T] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-atm-tr-lan-mpoatm-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-tr-lan-mpoatm.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discriminati"
---

# Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15M&T - Configuring Token Ring LAN Emulation MPOA [Cisco IOS 15.5M&T] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-tr-lan-mpoatm.html (capture: 2026-06-11, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-mt/atm-15-mt-book/atm-tr-lan-mpoatm.html (Cisco IOS / IOS XE configuration guides, fetched 2026-06-11)`. Prefer a vendor/RH ground-truth source for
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

- PDF - Complete Book (8.16 MB) PDF - This Chapter (164.0 KB)

View with Adobe Reader on a variety of devices

- ePub - Complete Book (2.23 MB)

View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone

- Mobi - Complete Book (4.82 MB)

View on Kindle device or Kindle app on multiple devices

## Results

Updated: December 2, 2012

## Chapter: Configuring Token Ring LAN Emulation MPOA

- Finding Feature Information
- How Token Ring MPOA Works
- Token Ring LANE for MPOA Configuration Task List

- Configuring a Token Ring LEC
- Configuring the LECS Database
- Configuring the LES BUS

- Token Ring LANE Configuration Examples

- MPOA Token Ring LANE Configuration in an IP-Routed Domain Example
- MPOA Token Ring LANE Configuration in an IP SRB-Routed Domain Example

-

# Configuring Token Ring LAN Emulation MPOA

Last Updated: December 4, 2012

This chapter describes the required and optional tasks for configuring the Multiprotocol over ATM (MPOA) for Token Ring Networks feature.

For a complete description of the commands in this chapter, refer to the the *Cisco IOS Switching Services Command Reference*. To locate documentation of other commands that appear in this chapter, use the command reference master index or search online.

The MPOA for Token Ring Networks feature allows Token Ring hosts on an ATM network to communicate over direct paths (called shortcuts) through the ATM network. These shortcuts bypass the intermediate router hops that otherwise would be encountered in the default path.

- **Finding Feature Information**
- **How Token Ring MPOA Works**
- **Token Ring LANE for MPOA Configuration Task List**
- **Token Ring LANE Configuration Examples**
- ****

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest caveats and feature information, see [Bug Search Tool](http://www.cisco.com/cisco/psn/bssprt/bss) and the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the feature information table at the end of this module.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/go/cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required.

## How Token Ring MPOA Works

Token Ring Multiprotocol over ATM (MPOA) is an extension to LAN Emulation (LANE). It allows Token Ring LANE clients to forward IP packets between subnets to other Token Ring LANE clients through a shortcut in the ATM network. The Token Ring LANE clients have an MPOA client (MPC) communicating with an MPOA server (MPS) to establish this shortcut.

## Token Ring LANE for MPOA Configuration Task List

- **Configuring a Token Ring LEC**
- **Configuring the LECS Database**
- **Configuring the LES BUS**

### Configuring a Token Ring LEC

For MPOA operation, a LEC must be associated with an MPS, an MPC, or both. Once a LEC is bound to a particular MPS/MPC, it cannot be bound to another MPS/MPC at the same time.

The LEC must also be associated with a physical interface or subinterface, which may be different from the physical interface associated with the MPS or MPC. For proper operation, all interfaces must belong to the same ATM network.

To configure a Token Ring LEC, use the following commands beginning in global configuration mode:

**SUMMARY STEPS**

**1.**    Router(config)# interface atm {*slot*/*port*.*subinterface-number* | *number*.*subinterface-number* }

**2.**    Router(config-if)# lane client tokenring [*elan-name* ]

**3.**    Router(config-if)# lane client mpoa server*mps-name *

**4.**    Router(config-if)# lane client mpoa client*mpc-name *

**DETAILED STEPS**
|   | Command or Action | Purpose
| **Step 1** | Router(config)# interface atm {*slot*/*port*.*subinterface-number* | *number*.*subinterface-number* }  |

Specifies the ATM interface to be associated with the LEC.

| **Step 2** | Router(config-if)# lane client tokenring [*elan-name* ]  |

Defines a Token Ring LEC on a specified ELAN name.

| **Step 3** | Router(config-if)# lane client mpoa server*mps-name *  |

(Optional) Binds a Token Ring LEC to an MPS.

| **Step 4** | Router(config-if)# lane client mpoa client*mpc-name *  |

(Optional) Binds a Token Ring LEC to an MPC.

### Configuring the LECS Database

To configure the LECS database, use the following commands in beginning global configuration mode:

**SUMMARY STEPS**

**1.**    Router(config)# lane database*database-name *

**2.**    Router(lane-config-dat)# name*elan-name*server-atm-address*atm-address *

**3.**    Router(lane-config-dat)# name*elan-name*elan-id*id *

**4.**    Router(lane-config-dat)# name*elan-name *local-seg-id*id *

**DETAILED STEPS**
|   | Command or Action | Purpose
| **Step 1** | Router(config)# lane database*database-name *  |

Creates a named database for the LECS.

| **Step 2** | Router(lane-config-dat)# name*elan-name*server-atm-address*atm-address *  |

Binds the name of the ELAN to the ATM address of the LES.

| **Step 3** | Router(lane-config-dat)# name*elan-name*elan-id*id *  |

Defines the ELAN ID in the LECS database to participate in MPOA.

| **Step 4** | Router(lane-config-dat)# name*elan-name *local-seg-id*id *  |

Configures the local segment ID number.

### Configuring the LES BUS

To configure the LES/BUS, use the following commands in beginning global configuration mode:

**SUMMARY STEPS**

**1.**    Router(config)# interface atm {*slot*/*port*.*subinterface-number* | *number*.*subinterface-number* }

**2.**    Router(config-if)# lane server-bus tokenring*elan-name* [elan-id*elan-id* ]

**DETAILED STEPS**
|   | Command or Action | Purpose
| **Step 1** | Router(config)# interface atm {*slot*/*port*.*subinterface-number* | *number*.*subinterface-number* }  |

Specifies the ATM subinterface to be associated with the LES/BUS.

| **Step 2** | Router(config-if)# lane server-bus tokenring*elan-name* [elan-id*elan-id* ]  |

Defines a Token Ring LES/BUS on the named ELAN. The ELAN ID is optional.

## Token Ring LANE Configuration Examples

- **MPOA Token Ring LANE Configuration in an IP-Routed Domain Example**
- **MPOA Token Ring LANE Configuration in an IP SRB-Routed Domain Example**

### MPOA Token Ring LANE Configuration in an IP-Routed Domain Example

The figure below illustrates MPOA in a Token Ring LANE environment where MPC-to-MPC shortcuts are established between Token Ring LANE edge routers that reside in different IP-routed domains.

| Figure 1 | Token Ring MPOA--MPC to MPC Shortcut in an IP Routed Environment

The following commands show a sample configuration for Router-1 in the figure:

```

hostname Router-1
!
ip routing
!
! Define the MPOA Client (mpc-1) configuration.
!
mpoa client config name mpc-1
!
! Configure an IP address on the Token Ring interface.
!
interface TokenRing1/0
ip address 5.5.5.2 255.255.255.0
ring-speed 16
!
! Configure a config-server and bind it to its database (mpoa-db).
! Attach the MPOA client mpc-1 to its ATM interface.
!
interface ATM2/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
lane config auto-config-atm-address
lane config database mpoa-db
mpoa client name mpc-1
!
! Configure a LANE server-bus and LANE client on ELAN 1. Bind the
! LANE client to its MPOA Client (mpc-1).
!
interface ATM2/0.1 multipoint
ip address 1.1.1.1 255.255.255.0
lane server-bus tokenring 1
lane client mpoa client name mpc-1
lane client tokenring 1
!
router eigrp 1
network 1.0.0.0
network 5.0.0.0
!
end
```

The following commands show a sample configuration for Router-2 in the figure:

```

hostname Router-2
!
ip routing
!
! Configure the config-server database mpoa-db with configuration
! for ELANs 1 to 3
!
lane database mpoa-db
name 1 server-atm-address 47.0091810000000060705BFA01.00000CA05F41.01
name 1 local-seg-id 1000
name 1 elan-id 100
name 2 server-atm-address 47.0091810000000060705BFA01.00000CA05B41.01
name 2 local-seg-id 2000
name 2 elan-id 200
name 3 server-atm-address 47.0091810000000060705BFA01.00000CA05B41.03
name 3 local-seg-id 3000
name 3 elan-id 300
!
! Define the MPOA Server (mps-1) configuration.
mpoa server config name mps-1
!
! Configure the signalling and ILMI PVCs. Also configure a config-server
! and attach the MPOA server (mps-1) to its ATM interface.
!
interface ATM4/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
lane config auto-config-atm-address
lane config database mpoa-db
mpoa server name mps-1
!
! Configure a Token Ring LANE client on ELAN 1 and bind the LANE
! client to its MPOA server (mps-1).
!
interface ATM4/0.1 multipoint
ip address 1.1.1.2 255.255.255.0
lane client mpoa server name mps-1
lane client tokenring 1
!
! Configure a Token Ring LANE client on ELAN 2 and bind the LANE
! client to its MPOA server (mps-1)
!
interface ATM4/0.2 multipoint
ip address 2.2.2.1 255.255.255.0
lane client mpoa server name mps-1
lane client tokenring 2
!
router eigrp 1
network 1.0.0.0
network 2.0.0.0
!
end
```

The following commands show a sample configuration for Router-3 in the figure:

```

hostname Router-3
!
ip routing
!
! Defines the MPOA Server (mps-2) configuration.
mpoa server config name mps-2
!
! Configure the signalling and ILMI PVCs and attach the MPOA
! server (mps-2) to its ATM interface.
!
interface ATM2/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
mpoa server name mps-2
!
! Configure a Token Ring LANE client and LANE server-bus on ELAN 2
! and bind the LANE client to its MPOA server (mps-2)
!
interface ATM2/0.1 multipoint
ip address 2.2.2.2 255.255.255.0
lane server-bus tokenring 2
lane client mpoa server name mps-2
lane client tokenring 2
!
! Configure a Token Ring LANE client on ELAN 3 and bind the LANE
! client to its MPOA server (mps-2)
!
interface ATM2/0.3 multipoint
ip address 3.3.3.1 255.255.255.0
lane server-bus tokenring 3
lane client mpoa server name mps-2
lane client tokenring 3
!
router eigrp 1
network 2.0.0.0
network 3.0.0.0
!
end

```

The following commands show a sample configuration for Router-4 in the figure:

```

hostname Router-4
!
ip routing
!
! Define the MPOA client (mpc-2) configuration.
!
mpoa client config name mpc-2
!
! Configure the Token Ring interface
!
interface TokenRing1/0
ip address 4.4.4.1 255.255.255.0
ring-speed 16
!
! Configure the signalling and ILMI PVCs and attach the MPOA
! client to its ATM interface.
!
interface ATM2/0
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
mpoa client name mpc-2
!
! Configure a Token Ring LANE client on ELAN 3 and bind the LANE
! client to its MPOA client (mpc-2).
!
interface ATM2/0.1 multipoint
ip address 3.3.3.2 255.255.255.0
lane client mpoa client name mpc-2
lane client tokenring 3
!
router eigrp 1
network 3.0.0.0
network 4.0.0.0
!
end
```

### MPOA Token Ring LANE Configuration in an IP SRB-Routed Domain Example

The figure below illustrates MPOA in a Token Ring LANE environment where MPC-to-MPC shortcuts are established between a Token Ring LANE edge device and a Token Ring LANE router that reside in an IP SRB domain and IP-routed domains.

| Figure 2 | Token Ring MPOA--MPC to MPC Shortcut in an IP SRB-Routed Environment

The following commands show a sample configuration for Router-1 in the figure:

```

hostname Router-1
!
ip routing
!
! Configure the config-server database mpoa-db with configuration
! for ELANs 1 to 3
lane database mpoa-db
name 1 server-atm-address 47.0091810000000060705BFA01.00000CA05F41.01
name 1 local-seg-id 1000
name 1 elan-id 100
name 2 server-atm-address 47.0091810000000060705BFA01.00000CA05B41.01
name 2 local-seg-id 2000
name 2 elan-id 200
name 3 server-atm-address 47.0091810000000060705BFA01.00000CA05B41.03
name 3 local-seg-id 3000
name 3 elan-id 300
!
! Define the MPOA Server (mps-1) configuration.
mpoa server config name mps-1
!
! Configure the signalling and ILMI PVCs. Also configure a config-server
! and attach the MPOA server (mps-1) to its ATM interface.
interface ATM4/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
lane config auto-config-atm-address
lane config database mpoa-db
mpoa server name mps-1
!
! Configure a Token Ring LANE client on ELAN 1 and bind the LANE
! client to its MPOA server (mps-1). The multiring ip configuration
! is required to terminate the RIF for IP packets on the ELAN.
interface ATM4/0.1 multipoint
ip address 1.1.1.2 255.255.255.0
lane client mpoa server name mps-1
lane client tokenring 1
multiring ip
!
! Configure a Token Ring LANE client on ELAN 2 and bind the LANE
! client to its MPOA server (mps-1)
!
interface ATM4/0.2 multipoint
ip address 2.2.2.1 255.255.255.0
lane client mpoa server name mps-1
lane client tokenring 2
!
!
router eigrp 1
network 1.0.0.0
network 2.0.0.0
!
end
```

The following commands show a sample configuration for Router-2 in the figure:

```

hostname Router-2
!
ip routing
!
! Defines the MPOA Server (mps-2) configuration.
mpoa server config name mps-2
!
!
! Configure the signalling and ILMI PVCs and attach the MPOA
! server (mps-2) to its ATM interface.
interface ATM2/0
no ip address
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
mpoa server name mps-2
!
! Configure a Token Ring LANE client and LANE server-bus on ELAN 2
! and bind the LANE client to its MPOA server (mps-2)
!
interface ATM2/0.1 multipoint
ip address 2.2.2.2 255.255.255.0
lane server-bus tokenring 2
lane client mpoa server name mps-2
lane client tokenring 2
!
! Configure a Token Ring LANE client on ELAN 3 and bind the LANE
! client to its MPOA server (mps-2)
!
interface ATM2/0.3 multipoint
ip address 3.3.3.1 255.255.255.0
lane server-bus tokenring 3
lane client mpoa server name mps-2
lane client tokenring 3
!
router eigrp 1
network 2.0.0.0
network 3.0.0.0
!
end
```

The following commands show a sample configuration for Router-3 in the figure:

```

hostname Router-3
!
ip routing
!
! Define the MPOA client (mpc-2) configuration.
mpoa client config name mpc-2
!
!
! Configure the Token Ring interface
interface TokenRing1/0
ip address 4.4.4.1 255.255.255.0
ring-speed 16
!
! Configure the signalling and ILMI PVCs and attach the MPOA
! client to its ATM interface.
!
interface ATM2/0
atm pvc 1 0 5 qsaal
atm pvc 2 0 16 ilmi
mpoa client name mpc-2
!
! Configure a Token Ring LANE client on ELAN 3 and bind the LANE
! client to its MPOA client (mpc-2).
!
interface ATM2/0.1 multipoint
ip address 3.3.3.2 255.255.255.0
lane client mpoa client name mpc-2
lane client tokenring 3
!
router eigrp 1
network 3.0.0.0
network 4.0.0.0
!
end

```

##

Cisco and the Cisco logo are trademarks or registered trademarks of Cisco and/or its affiliates in the U.S. and other countries. To view a list of Cisco trademarks, go to this URL: [www.cisco.com/go/trademarks](http://www.cisco.com/go/trademarks). Third-party trademarks mentioned are the property of their respective owners. The use of the word partner does not imply a partnership relationship between Cisco and any other company. (1110R)

Any Internet Protocol (IP) addresses and phone numbers used in this document are not intended to be actual addresses and phone numbers. Any examples, command display output, network topology diagrams, and other figures included in the document are shown for illustrative purposes only. Any use of actual IP addresses or phone numbers in illustrative content is unintentional and coincidental.

© 2012 Cisco Systems, Inc. All rights reserved.

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
