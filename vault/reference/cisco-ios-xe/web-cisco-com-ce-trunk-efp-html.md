---
title: "Carrier Ethernet Configuration Guide, Cisco IOS XE Release 3S - Trunk EFP Support [Cisco IOS XE 3S] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-ce-trunk-efp-html
tier: reference
source: http://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cether/configuration/xe-3s/ce-xe-3s-book/ce-trunk-efp.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Carrier Ethernet Configuration Guide, Cisco IOS XE Release 3S Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based o"
---

# Carrier Ethernet Configuration Guide, Cisco IOS XE Release 3S - Trunk EFP Support [Cisco IOS XE 3S] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cether/configuration/xe-3s/ce-xe-3s-book/ce-trunk-efp.html (capture: 2023-02-02, via wayback).
> Cite as `web:http://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cether/configuration/xe-3s/ce-xe-3s-book/ce-trunk-efp.html (Cisco IOS / IOS XE configuration guides, fetched 2023-02-02)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Carrier Ethernet Configuration Guide, Cisco IOS XE Release 3S

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

Book Contents

- Using Ethernet Operations Administration and Maintenance
- Configuring Ethernet Connectivity Fault Management in a Service Provider Network
- CFM CCM Extensions to Support the NSN Microwave 1+1 Hot Standby Protocol
- Configuring Ethernet CFM for the Cisco ASR 1000 Router
- Configuring Ethernet Virtual Connections on the Cisco ASR 1000 Series Router
- Ethernet Performance Monitoring on Untagged EFPs
- Using the IEEE 802.3ad Link Aggregation MIB
- Configuring IEEE 802.3ad Link Bundling
- ITU-T Y.1731 Performance Monitoring in a Service Provider Network
- ITU-T G.8032 Ethernet Ring Protection Switching
- Enabling Ethernet Local Management Interface
- Layer 2 Access Control Lists on EVCs
- Configuring MAC Address Limiting on Service Instances Bridge Domains and EVC Port Channels
- Configuring Ethernet Local Management Interface at a Provider Edge
- Using Link Layer Discovery Protocol in Multivendor Networks
- Multichassis LACP
- ICCP Multichassis VLAN Redundancy
- MC-LAG TCN Interworking
- Configuring ITU-T Y.1731 Fault Management Functions in IEEE CFM
- G.8032 and CFM Support for Microwave Adaptive Bandwidth
- Configuring IP SLAs Metro-Ethernet 3.0 (ITU-T Y.1731) Operations
- IPSLA Y1731 On-Demand and Concurrent Operations
- VXLAN-MCLAG Active-Active High Availability Support
- VxLAN Support

Find Matches in This Book Log in to Save Content Available Languages

Download Options

- PDF - Complete Book (6.9 MB) PDF - This Chapter (1.34 MB)

View with Adobe Reader on a variety of devices

## Results

Updated: August 9, 2017

## Chapter: Trunk EFP Support

- Finding Feature Information
- Restrictions for Trunk EFP Support
- Information About Trunk EFP Support

- Benefits of Trunk EFP Support
- Ethernet Flow Points
- Trunk Ports

- How to Enable Trunk EFP Support

- Enabling Trunk EFP Support
- Verifying the Trunk EFP Support Configuration

- Configuration Examples for Trunk EFP Support

- Example: Configuring Trunk EFP Support
- Example: Verifying the Trunk EFP Support Configuration

- Additional References
- Feature Information for Trunk EFP Support

# Trunk EFP Support

---

The Trunk EFP Support feature provides support for Ethernet flow points (EFPs) on trunk ports. A trunk port allows a range of VLANs to be forwarded on a given interface while still maintaining data-plane segmentation between the VLANs.

- Finding Feature Information
- Restrictions for Trunk EFP Support
- Information About Trunk EFP Support
- How to Enable Trunk EFP Support
- Configuration Examples for Trunk EFP Support
- Additional References
- Feature Information for Trunk EFP Support

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest caveats and feature information, see [Bug Search Tool](https://tools.cisco.com/bugsearch/search) and the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the feature information table.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/​go/​cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required.

## Restrictions for Trunk EFP Support

-

The rewrite ingress tag pop 1 symmetric command is the only rewrite command that is supported for trunk EFP configurations. The rewrite ingress tag pop 1 symmetric command must be included in the configuration when the Trunk EFP Support feature is enabled.

-

A bridge-domain number that is part of a trunk EFP configuration cannot be shared by other EFPs under the same port or interface.

-

Only one trunk EFP can be configured under one port or interface.

-

All features configured on a trunk EFP (other than encapsulations and bridge-domain assignments) are applied uniformly to all VLANs and bridge domains. If a feature requires VLAN-specific or bridge-domain-specific configuration values, the feature cannot be applied on the trunk EFP. Those special VLANs or bridge domains must be removed from the EFP trunk to form individual EFPs.

-

Trunk EFP MET supports a maximum of 4078 VLANs and the maximum threshold supported is 20480.

## Information About Trunk EFP Support

- Benefits of Trunk EFP Support
- Ethernet Flow Points
- Trunk Ports

### Benefits of Trunk EFP Support

The Carrier Ethernet infrastructure supports the following types of Ethernet flow points (EFPs):

-

Static EFPs that are user-configurable.

-

Dynamic EFPs that are created and maintained during a Cisco Intelligent Services Gateway ( ISG) session.

With this feature, a new EFP type has been added that is intended for use on a trunk port.

A trunk port allows a range of VLANs to be forwarded on a given interface while maintaining data-plane segmentation between the VLANs.

|
**Note** |

---

Trunk EFP (with or without port channel) supports encapsulation of up to 1000 VLANs.

---

Like a static EFP, this new type of EFP is user-configurable via the service instance trunk command, the encapsulation command, and the bridge-domain from-encapsulation command when the Trunk EFP Support feature is enabled.

### Ethernet Flow Points

An Ethernet flow point (EFP) is a forwarding decision point in the provider edge (PE) router, which gives network designers flexibility to make many Layer 2 flow decisions within the interface. Many EFPs can be configured on a single physical port. (The number varies from one device to another.) EFPs are the logical demarcation points of an Ethernet virtual connection (EVC) on an interface. An EVC that uses two or more user network interfaces (UNIs) requires an EFP on the associated ingress and egress interfaces of every device that the EVC passes through.

EFPs can be configured on any Layer 2 traffic port; however, they are usually configured on UNI ports. The following parameters (matching criteria) can be configured on the EFP:

-

Frames of a specific VLAN, a VLAN range, or a list of VLANs (100-150 or 100,103,110)

-

Frames with no tags (untagged)

-

Frames with identical double-tags (VLAN tags) as specified

-

Frames with identical Class of Service (CoS) values

A frame passes each configured match criterion until the correct matching point is found. If a frame does not fit any of the matching criteria, it is dropped. Default criteria can be configured to avoid dropping frames.

The following types of commands can be used in an EFP:

- Rewrite commands—In each EFP, VLAN tag management can be specified with the following actions:

- Pop—1) pops out a tag; 2) pops out two tags
- Push—1) pushes in a tag; 2) pushes in two tags
- Translate—1 to 1) changes a tag value; 1 to 2) pops one tag and pushes two tags; 2 to 1) pops two tags and pushes one tag; 2 to 2) changes the value for two tags

- Forwarding commands—Each EFP specifies the forwarding command for the frames that enter the EFP. Only one forwarding command can be configured per EFP. The forwarding options are as follows:

- Layer 2 point-to-point forwarding to a pseudowire tunnel
- Multipoint bridge forwarding to a bridge domain entity
- Local switch-to-switch forwarding between two different interfaces

-

Feature commands—In each EFP, the QoS features or parameters can be changed and the ACL can be updated.

### Trunk Ports

An Ethernet interface can be configured as a trunk port (interface). A trunk port, also known as a trunk, is a point-to-point link between a networking device and another networking device. Trunks carry the traffic of multiple VLANs over a single link and allow you to extend VLANs across an entire network. A trunk port configured on the interface with two or more VLANs can carry traffic for several VLANs simultaneously.

To correctly deliver the traffic on a trunk port with several VLANs, the device uses the IEEE 802.1Q encapsulation or tagging method.

## How to Enable Trunk EFP Support

- Enabling Trunk EFP Support
- Verifying the Trunk EFP Support Configuration

### Enabling Trunk EFP Support

To enable Ethernet flow point (EFP) support on a trunk port or trunk interface, complete the following steps.
|
**Note** |

---

When configuring TEFP on a port-channel interface, ensure that the port interface is always up.

---

|
**Note** |

---

TEFP is supported on a PC interface and on a Gigabit interface. The procedure listed below is for TEFP configuration on a PC interface. Similar procedure is used for TEFP configuration on a gigabit interface.

---

**SUMMARY STEPS**

**1.**    enable

**2.**    configure terminal

**3.**    interface port-channel number

**4.**    service instance trunk id ethernet

**5.**    encapsulation dot1q vlan-id [, vlan-id [- vlan-d]]

**6.**    rewrite ingress tag pop 1 symmetric

**7.**    bridge-domain from-encapsulation

**8.**    no shutdown

**9.**    end

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | enable

**Example:**

```

Device> enable
```

  |

Enables privileged EXEC mode.

-

Enter your password if prompted.

| **Step 2** | configure terminal

**Example:**

```

Device# configure terminal
```

  |

Enters global configuration mode.

| **Step 3** | interface port-channel number

**Example:**

```

Device(config)# interface port-channel 1
```

  |

Configures the interface and enters interface configuration mode.

| **Step 4** | service instance trunk id ethernet

**Example:**

```

Device(config-if)# service instance trunk 1 ethernet
```

  |

Configures an Ethernet service instance on an interface and enters Ethernet service configuration mode.

| **Step 5** | encapsulation dot1q vlan-id [, vlan-id [- vlan-d]]

**Example:**

```

Device(config-if-srv)# encapsulation dot1q 1-5, 7, 9-12
```

  |

Defines the matching criteria to map 802.1Q frames ingress on an interface to the appropriate service instance.

| **Step 6** | rewrite ingress tag pop 1 symmetric

**Example:**

```

Device(config-if-srv)# rewrite ingress tag pop 1 symmetric
```

  |

Specifies the encapsulation adjustment to be performed on a frame that is entering a service instance.

| **Step 7** | bridge-domain from-encapsulation

**Example:**

```

Device(config-if-srv)# bridge-domain from-encapsulation
```

  |

Creates a list of bridge domains for an EFP trunk port using the bridge-domain IDs derived from the encapsulation VLAN numbers.

| **Step 8** | no shutdown

**Example:**

```

Device(config-if-srv)# no shutdown
```

  |

Disables shutdown and keeps the interface or port active.

| **Step 9** | end

**Example:**

```

Device(config-if-srv)# end
```

  |

Returns to privileged EXEC mode.

### Verifying the Trunk EFP Support Configuration

Use one or more of the commands listed below to verify the Trunk EFP Support feature configuration.

**SUMMARY STEPS**

**1.**    enable

**2.**    show ethernet service instance

**3.**    show ethernet service instance interface port-channel [number]

**4.**    show bridge-domain

**5.**    exit

**DETAILED STEPS**

---

| **Step 1**   | enable

**Example:**

```

Device> enable
```

Enables privileged EXEC mode.

-

Enter your password if prompted.

| **Step 2**   | show ethernet service instance

**Example:**

```

Device# show ethernet service instance
```

Displays information about Ethernet service instances.

| **Step 3**   | show ethernet service instance interface port-channel [number]

**Example:**

```

Device# show ethernet service instance interface port-channel 1
```

Displays interface-only information about Ethernet service instances for all port-channel interfaces or for a specified port-channel interface.

| **Step 4**   | show bridge-domain

**Example:**

```

Device# show bridge-domain
```

Displays bridge-domain information.

| **Step 5**   | exit

**Example:**

```

Device# exit
```

Exits privileged EXEC mode.

---

## Configuration Examples for Trunk EFP Support

- Example: Configuring Trunk EFP Support
- Example: Verifying the Trunk EFP Support Configuration

### Example: Configuring Trunk EFP Support

In the following example, EFP support has been configured on a trunk interface.

```

Device> **enable**
Device# **configure terminal**
Device(config)# **interface port-channel 1**
Device(config-if)# **service instance trunk 1 ethernet**
Device(config-if-srv)# **encapsulation dot1q 1 - 5, 7, 9 - 12**
Device(config-if-srv)# **rewrite ingress tag pop 1 symmetric**
Device(config-if-srv)# **bridge-domain from-encapsulation**
Device(config-if-srv)# **no shutdown**
Device(config-if-srv)# **end**

```

### Example: Verifying the Trunk EFP Support Configuration

The following is sample output from the show ethernet service instance command. The output displays trunk as the service instance type and indicates that a bridge domain for VLANs in the range of 12 to 1900 (as specified by the encapsulation parameters) has been created for service instance 4000 on a trunk port (interface).

```

Device# **show ethernet service instance id 4000 interface port-channel 1**

Service Instance ID: 4000
Service Instance Type: Trunk
Associated Interface Port-channel: 1
Associated EVC:
L2protocol drop
CE-Vlans:
Encapsulation: dot1q 12-1900 vlan protocol type 0x8100
Rewrite: ingress tag pop 1 symmetric
Interface Port-channel Dot1q Tunnel Ethertype: 0x8100
State: Up
EFP Statistics:
Pkts In Bytes In Pkts Out Bytes Out
168729725 10798985220 160246675 10255787200
EFP Microblocks:
****************
Microblock type: Bridge-domain
Bridge-domain: 12-1900

```

## Additional References

### Related Documents

|

Related Topic

|

Document Title

|

Ethernet CFM

|

Configuring Ethernet Connectivity Fault Management in a Service Provider Network

|

IEEE 802.3ah

|

*IEEE 802.3ah Ethernet in the First Mile*

|

ITU-T Y.1731 fault management functions

|

*Configuring ITU-T Y.1731 Fault Management Functions*

|

Delivering and filtering syslog messages

|

*Reliable Delivery and Filtering for Syslog *

|

Cisco IOS commands: master list of commands with complete command syntax, command mode, command history, defaults, usage guidelines, and examples

|

[Cisco IOS Master Command List, All Releases](http://www.cisco.com/en/US/docs/ios/mcl/allreleasemcl/all_book.html)

|

Cisco IOS Carrier Ethernet commands: complete command syntax, command mode, command history, defaults, usage guidelines, and examples

|

*Cisco IOS Carrier Ethernet Command Reference*

### Standards

|

Standard

|

Title

|

IEEE P802.1ag/D1.0

|

*Standard for Local and Metropolitan Area Networks - Virtual Bridged Local Area Networks - Amendment 5: Connectivity Fault Management*

|

IETF VPLS OAM

|

*L2VPN OAM Requirements and Framework*

|

ITU-T

|

ITU-T Y.1731 OAM Mechanisms for Ethernet-Based Networks

### MIBs

|

MIB

|

MIBs Link

|

-

CISCO-ETHER-CFM-MIB

-

CISCO-IEEE-CFM-MIB

|

To locate and download MIBs for selected platforms, Cisco software releases, and feature sets, use Cisco MIB Locator found at the following URL:

[http:/​/​www.cisco.com/​go/​mibs](http://www.cisco.com/go/mibs)

### RFCs

|

RFC

|

Title

|

RFC 3164

|

*The BSD syslog Protocol*

### Technical Assistance

|

Description

|

Link

|

The Cisco Support and Documentation website provides online resources to download documentation, software, and tools. Use these resources to install and configure the software and to troubleshoot and resolve technical issues with Cisco products and technologies. Access to most tools on the Cisco Support and Documentation website requires a Cisco.com user ID and password.

|

[http:/​/​www.cisco.com/​cisco/​web/​support/​index.html](http://www.cisco.com/cisco/web/support/index.html)

## Feature Information for Trunk EFP Support

The following table provides release information about the feature or features described in this module. This table lists only the software release that introduced support for a given feature in a given software release train. Unless noted otherwise, subsequent releases of that software release train also support that feature.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/​go/​cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required. Table 1 Feature Information for Trunk EFP Support
|

Feature Name

|

Releases

|

Feature Information

|

Trunk EFP Support

|

Cisco IOS XE Release 3.5S

|

This feature provides support for Ethernet Flow Points (EFPs) on trunk ports (interfaces).

In Cisco IOS XE Release 3.5S, support was added for the Cisco ASR 903 Router.

The following commands were introduced or modified: bridge-domain from-encapsulation, encapsulation dot1q (service instance), rewrite ingress tag,service instance ethernet, show bridge-domain, show ethernet service instance, and show ethernet service interface.

---

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

© 2023 Cisco and/or its affiliates. All rights reserved.
