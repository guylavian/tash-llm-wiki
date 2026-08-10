---
title: "Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15S - Define Interface Policy-Map AV Pairs AAA [Cisco IOS 15.5S] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-atm-def-ifpol-mapav-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-s/atm-15-s-book/atm-def-ifpol-mapav.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15S Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination"
---

# Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15S - Define Interface Policy-Map AV Pairs AAA [Cisco IOS 15.5S] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-s/atm-15-s-book/atm-def-ifpol-mapav.html (capture: 2026-06-14, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/atm/configuration/15-s/atm-15-s-book/atm-def-ifpol-mapav.html (Cisco IOS / IOS XE configuration guides, fetched 2026-06-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Asynchronous Transfer Mode Configuration Guide, Cisco IOS Release 15S

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

Book Contents

- Configuring ATM
- Multiprotocol over ATM Overview
- LAN Emulation Overview
- Configuring LAN Emulation
- Autosense of ATM PVCs and MUX SNAP Encapsulation
- MQC Policy Map on Configured VC Range ATM
- ATM OAM Ping
- OAM Segment Endpoint
- 802.1ah Support for Ethernet Infrastructure
- Define Interface Policy-Map AV Pairs AAA
- IMA Dynamic Bandwidth
- ATM Multilink PPP Support on Multiple VCs
- N:1 PVC Mapping to PWE with Nonunique VPIs
- Local Template-Based ATM PVC Provisioning
- Configuring ATM SNMP Trap and OAM Enhancements
- Configuring ATM PVC F5 OAM Recovery Traps
- Access Circuit Redundancy Support for IMA
- ATM AC VC Signaling and Provisioning
- Index

Find Matches in This Book Log in to Save Content Available Languages

Download Options

- PDF - Complete Book (5.19 MB) PDF - This Chapter (1.33 MB)

View with Adobe Reader on a variety of devices

- ePub - Complete Book (0.97 MB)

View in various apps on iPhone, iPad, Android, Sony Reader, or Windows Phone

- Mobi - Complete Book (2.0 MB)

View on Kindle device or Kindle app on multiple devices

## Results

Updated: November 29, 2012

## Chapter: Define Interface Policy-Map AV Pairs AAA

Contents

- **Define Interface Policy-Map AV Pairs AAA**
- Finding Feature Information
- Contents
- Prerequisites for Define Interface Policy-Map AV Pairs AAA
- Restrictions for Define Interface Policy-Map AV Pairs AAA
- Information About Define Interface Policy-Map AV Pairs AAA
- Dynamically Applying and Modifying a Policy Map
- New Cisco VSAs
- Policy Map Troubleshooting Scenarios
- Benefits of Define Interface Policy-Map AV Pairs AAA
- How to Define Interface Policy-Map AV Pairs AAA
- Configuring AV Pairs and Dynamic Authorization and the Policy Map
- Configuring the Cisco AV Pair on the RADIUS Server
- Configuring Dynamic Authorization on the AAA Server
- Configuring the Policy Map on the Router
- Verifying Define Interface Policy-Map AV Pairs AAA
- Configuration Examples for Define Interface Policy-Map AV Pairs AAA
- Service-Policy Map Already Configured Example
- Service-Policy Map Pulled Example
- Service-Policy Map Pushed Example
- Additional References
- Feature Information for Define Interface Policy-Map AV Pairs AAA

# Define Interface Policy-Map AV Pairs AAA

---

Last Updated: October 2, 2009

The Define Interface Policy-Map AV Pairs AAA feature introduces two Cisco Remote Authentication Dial-In User Service (RADIUS) vendor-specific attributes (VSAs) that allow a new policy map to be applied or an existing policy map to be modified, without affecting its session, during a Point-to-Point Protocol over ATM (PPPoA) or Point-to-Point Protocol over Ethernet over ATM (PPPoEoA) session establishment. The process occurs on the ATM virtual circuit (VC) level.

- Finding Feature Information
- Contents
- Prerequisites for Define Interface Policy-Map AV Pairs AAA
- Restrictions for Define Interface Policy-Map AV Pairs AAA
- Information About Define Interface Policy-Map AV Pairs AAA
- How to Define Interface Policy-Map AV Pairs AAA
- Configuration Examples for Define Interface Policy-Map AV Pairs AAA
- Additional References
- Feature Information for Define Interface Policy-Map AV Pairs AAA

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest feature information and caveats, see the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the Feature Information for Define Interface Policy-Map AV Pairs AAA.

Use Cisco Feature Navigator to find information about platform support and Cisco IOS and Catalyst OS software image support. To access Cisco Feature Navigator, go to http:/​/​www.cisco.com/​go/​cfn. An account on Cisco.com is not required.

## Contents

## Prerequisites for Define Interface Policy-Map AV Pairs AAA

-

Authentication, Authorization, and Accounting (AAA) must be enabled and already set up to use RADIUS.

-

Configuring a service policy on the ATM subinterface requires enabling Dynamic Bandwidth Selection (DBS) on the VC.

-

A PPPoEoA or PPPoA session is established.

-

The change of authorization (CoA) functionality is enabled--required for the push functionality.

-

The dbs enable CLI is configured on the VC.

-

The policy map is configured on the router.

## Restrictions for Define Interface Policy-Map AV Pairs AAA

### For the Cisco 7000 Series Routers

-

Only the PA-A3-OC3/T3/E3 and PA-A6-OC3/T3/E3 port adapters are supported for this feature.

### For the Cisco 10000 Series Routers

-

You cannot configure a service policy on a VC and on a session at the same time.

-

All ATM line cards, including the 4-Port OC-3/STM-1 ATM, 8-Port E3/DS3 ATM, and 1-Port OC-12 ATM line cards, are supported for this feature.

## Information About Define Interface Policy-Map AV Pairs AAA

This section lists the concepts that the user should understand in order to perform the tasks in the How to Configure Define Interface Policy-Map AV Pairs AAA. The following concept is described in this section:

-

Dynamically Applying and Modifying a Policy Map

- Dynamically Applying and Modifying a Policy Map

### Dynamically Applying and Modifying a Policy Map

The Define Interface Policy-Map AV Pairs AAA feature introduces two Cisco VSAs that allow you to dynamically apply a policy map and modify a policy map applied to a session, without session reauthentication, at the ATM VC level using RADIUS. The purpose of the Cisco VSA (attribute 26) is to communicate vendor-specific information between the network access server (NAS) and the RADIUS server. The Cisco VSA encapsulates vendor-specific attributes that allow vendors such as Cisco to support their own extended attributes.

The Define Interface Policy-Map AV Pairs AAA feature allows the two new Cisco VSAs to be installed on an ATM VC after a PPPoA or PPPoEoA session establishment. Using RADIUS, this feature allows a policy map to be applied ("pulled") and then modified by specific events ("pushed" by the policy server) while that session remains active.

Previously, a policy map could only be configured on a VC or ATM point-to-point subinterface by using the modular QoS CLI (MQC) or manually with the virtual template. Also previously, a service policy on a VC could be modified in the session but that session was dropped and reauthenticated. Currently for a PPPoA or PPPoEoA session, the pull part of the feature uses RADIUS to dynamically apply policy maps on an ATM VC and eliminates the need to statically configure a policy map on each VC. After a policy map is applied directly on the interface, certain events can signal the policy server to push a policy map onto a specific VC without the need for session reauthentication.

|
**Note** |

---

Configuring a service policy on the ATM subinterface still requires MQC configuration.

---

Two new Cisco AV pairs for service policy are set up in the user file on the RADIUS server. When the router requests the policy map name, the policy map name in the user file is pulled to the VC on the router when the PPPoA or PPPoEoA session is established. The Cisco AV pairs identify a "service policy-output" and "service policy-input" to identify QoS policies configured on the router from a RADIUS server. The Cisco AV pairs apply the appropriate policy map directly on the interface. Service policies are only applied at this time when the subscriber first authenticates the VC.

The "push" functionality of the feature allows you to modify an existing QoS profile (a policy map) applied to a session while that session remains active, thus allowing QoS policies to be applied as required without session reauthentication disruption. Specific events, including time-of-day, byte count, and user request, can signal the policy server to push a policy map onto a specific VC.

The policy server has the ability to send a Change of Authorization (CoA), which is the ability to change authorization of active sessions on the fly. The push functionality requires that CoA is enabled on the AAA server. One of the session attributes CoA pushes is the policy map, in an input and output direction.

The figure below shows that a CoA request is sent from the policy server to a broadband rate access server (BRAS), which causes a policy map change on PPPoA sessions set up between the BRAS and the routing gateway (RG).

Figure 1. Change of Authorization--Policy Map Change on PPPoA Sessions

For clarification, a policy map defines QoS actions and rules and associates these to a class map. In a policy map, you can define QoS actions for such things as policing and class-based weighted fair queuing (CBWFQ). After a policy map is configured on the router with the policy-map command, using the service-policy command attaches the configured policy map to a VC interface and specifies the direction (inbound or outbound) that the policy should be applied.

When a service policy is configured on the VC (or ATM point-to-point subinterface), the service policy is applied to all sessions that use that VC. This allows class-based weighted fair queuing (CBWFQ) to be applied to sessions.

|
**Note** |

---

For the Cisco 7200 series routers, you can configure a service policy on a VC and on a session at the same time. On the Cisco 10000 series routers, you must either configure a service policy on a VC or on a session, but not both at the same time.

---

|
**Note** |

---

The Cisco 7200 series routers and Cisco 7301 router only support the PA-A3-OC3/T3/E3 and PA-A6-OC3/T3/E3 port adapters for this feature. The Cisco 10000 series routers support all ATM line cards, including the 4-Port OC-3/STM-1 ATM, 8-Port E3/DS3 ATM, and 1-Port OC-12 ATM line cards, for this feature.

---

- New Cisco VSAs
- Policy Map Troubleshooting Scenarios
- Benefits of Define Interface Policy-Map AV Pairs AAA

#### New Cisco VSAs

To support the Define Interface Policy-Map AV Pairs AAA feature, the following two new Cisco AV pairs for policy map are defined at the ATM VC level:

-

Cisco VSA attribute is vc-qos-policy-in

-

Cisco VSA attribute is vc-qos-policy-out

They are formatted as:

-

cisco-avpair = "atm:vc-qos-policy-in=<in policy name>"

-

cisco-avpair = "atm:vc-qos-policy-out=<out policy name>"

To further support the Define Interface Policy-Map AV Pairs AAA feature, two existing Cisco Generic RADIUS VSAs will replace and deprecate two others that do not correctly follow the Cisco VSA naming guidelines.

The two replacement VSAs are:

-

cisco-avpair = "ip:sub-qos-policy-in=<in policy name>"

-

cisco-avpair = "ip:sub-qos-policy-out=<out policy name>"

The replacement VSAs replace the following existing VSAs:

-

cisco-avpair = "ip:sub-policy-In=<in policy name>"

-

cisco-avpair = "ip:sub-policy-Out=<out policy name>"

We recommend using the new VSAs. However, the replaced attributes are currently still supported.

#### Policy Map Troubleshooting Scenarios

-

If a policy map is already configured on the ATM VC, the policy map pulled from the RADIUS server has higher precedence. This means that a show policy-map command shows the policy map pulled from the RADIUS server.

-

After a policy map is successfully pulled on the VC, any configuration or unconfiguration after that using the [no] service-policy input/outputname command does not affect the policy map used by the VC. Issuing a show policy-mapcommand displays the pulled policy map. Issuing a show run command displays the current user configuration on the router.

-

To remove the dynamic policy that is pulled from the RADIUS server, use the no dbs enable command or clear the PPPoA or PPPoEoA session associated with the VC.

-

You should push both the input and output policy map together on the VC. If you push only one policy in one direction (for example, the input direction), then the output direction by default is a null policy push. The result is that on the VC, the input policy map is the policy pushed by the change of authorization (CoA). The output policy map is whatever policy was configured locally on the VC. If no output policy map was configured on the VC, there is no output policy map.

#### Benefits of Define Interface Policy-Map AV Pairs AAA

-

The ability to apply QoS policies transparently as required without the disruption of session reauthentication provides a high degree of flexibility, smaller configuration files, and more efficient usage of queuing resources. This ability eliminated the need to pre-provision subscribers.

-

The ability to modify the applied policy map as needed without session disruption (session dropped and reauthenticated) is an advantage to service providers.

-

Nondisruptive support for special event triggers is essential to support new dynamic bandwidth services such as pre-paid and turbo button services.

-

The QoS policy map is used to define the subscriber user experience for broadband service and can facilitate delivery of higher value services such as VoIP and video.

## How to Define Interface Policy-Map AV Pairs AAA

This section contains the following tasks:

- Configuring AV Pairs and Dynamic Authorization and the Policy Map
- Configuring the Cisco AV Pair on the RADIUS Server
- Configuring Dynamic Authorization on the AAA Server
- Configuring the Policy Map on the Router
- Verifying Define Interface Policy-Map AV Pairs AAA

### Configuring AV Pairs and Dynamic Authorization and the Policy Map

To configure the Define Interface Policy-Map AV Pairs AAA feature, complete the tasks on the RADIUS server, the AAA server and on the router.

### Configuring the Cisco AV Pair on the RADIUS Server

On the RADIUS server, configure the new Cisco AV pair attributes in the user file

**SUMMARY STEPS**

**1.**    atm:vc-qos-policy-in=<in policy name>

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | atm:vc-qos-policy-in=<in policy name>

**Example:**

```

atm:vc-qos-policy-out=<out policy name>

```

**Example:**

```

userid Password ="cisco"
```

**Example:**

```

Service-Type = Framed,
```

**Example:**

```

Framed-Protocol = PPP,
```

**Example:**

```

cisco-avpair = "atm:vc-qos-policy-out=dyn_out",
```

**Example:**

```

cisco-avpair = "atm:vc-qos-policy-in=test_vc"
```

**Example:**

```

```

  |

Enters the two new Cisco AV pairs for service policy on the RADIUS server in the user file. When the router requests the policy name, this information in the user file is "pulled."

A RADIUS user file contains an entry for each user that the RADIUS server will authenticate. Each entry, which is also referred to as a user profile, establishes an attribute the user can access.

When looking at a user file, the data to the left of the equal sign (=) is an attribute defined in the dictionary file, and the data to the right of the equal sign is the configuration data.

In this example, you have configured a service policy that attaches a policy map to the ATM VC interface and specifies the direction (inbound for data packets traveling into the interface or outbound for data packets leaving the interface).

The policy map applied in the outbound direction is dyn_out and the inbound policy map is test_vc.

### Configuring Dynamic Authorization on the AAA Server

On the local AAA server, configure dynamic authorization that supports Change of Authorization.

**SUMMARY STEPS**

**1.**    aaa server radius dynamic-author client {ip_addr | name} [vrf {vrfname}] [server-key {string}] server-key [0 | 7] {string} port {port-num} auth-type {any | all | session-key} ignore session-key ignore server-key

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | aaa server radius dynamic-author client {ip_addr | name} [vrf {vrfname}] [server-key {string}] server-key [0 | 7] {string} port {port-num} auth-type {any | all | session-key} ignore session-key ignore server-key

**Example:**

```

aaa server radius dynamic-author
```

**Example:**

```

client 192.168.0.5 vrf coa server-key cisco1
```

**Example:**

```

client 192.168.1.5 vrf coa server-key cisco2
```

**Example:**

```

```

  |

Sets up the local AAA server for dynamic authorization service, which must be enabled to support the CoA functionality that can push the policy map in an input and output direction.

-

To enable CoA to work, you must configure the aaa server radius dynamic-authorcommand, and client and server-key keywords.

-

You can configure the server-key by using the client [server-key {string}] keywords to configure at the "client" level, or use the server-key {string} keyword to configure at the "global" level.

-

Using the server-key {string} keyword in submode is global because it allows all the clients already configured using client [server-key {string}] to use the server-key as specified in the server-key {string} keyword.

However, note that configuring at the client level overrides the global level.

For security purposes, we recommend configuring each client and using different server-keys for each client.

The example configuration enables change of authorization with the dynamic-author command that also configures two client routers with different server-keys (cisco1 and cisco2).

The port, auth-type, ignore session-key, and ignore server-key keywords are optional.

### Configuring the Policy Map on the Router

**SUMMARY STEPS**

**1.**    enable

**2.**    configure terminal

**3.**    interface atm [module/slot/port.subinterface] point-to-point

**4.**    pvc vpi/vci

**5.**    dbs enable

**6.**    exit

**7.**    policy-map policy-map-name

**8.**    end

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | enable

**Example:**

```

Router> enable
```

  |

Enables privileged EXEC mode.

-

Enter your password if prompted.

| **Step 2** | configure terminal

**Example:**

```

Router# configure terminal
```

  |

Enters global configuration mode.

| **Step 3** | interface atm [module/slot/port.subinterface] point-to-point

**Example:**

```

Router(config)# interface ATM4/0 point-to-point
```

  |

Specifies the interface, for example ATM4/0, and the encapsulation type on an ATM PVC and enters subinterface mode.

| **Step 4** | pvc vpi/vci

**Example:**

```

Router(config-if)# pvc 1/101
```

  |

Creates or assigns a name to an ATM permanent virtual circuit (PVC) in subinterface configuration mode.

-

The pvc command creates a PVC and attaches it to the virtual path identifier (VPI) and virtual channel identifier (VCI) specified.

-

Enters ATM virtual circuit configuration mode.

-

The example specifies VPI 1 and VCI 101 for this PVC.

For more information on the command, refer to the *Cisco IOS Wide-Area Networking Command Reference, Commands M through R* .

| **Step 5** | dbs enable

**Example:**

```

Router(config-if-atm-vc)# dbs enable
```

  |

Enables Dynamic Bandwidth Selection (DBS) in ATM VC configuration mode. Enabling this command allows the ATM shaping parameters to be retrieved from the RADIUS user profile.

-

For more information on the command, refer to the *Cisco IOS Wide-Area Networking Command Reference, Commands D through E* .

| **Note    ** |

The no dbs enable command re-creates the VC and removes the dynamic policy that is pulled from the RADIUS server. Consequently, any configured modular QoS CLI (MQC) policy map on the PVC will be installed on the VC. Do not issue the no dbs enable command when the VC is active.

| **Step 6** | exit

**Example:**

```

Router(config-if-atm-vc)# exit
```

  |

Exits ATM VC configuration mode and returns to subinterface configuration mode.

-

Repeat this step one more time to exit subinterface configuration mode and return to global configuration mode.

| **Step 7** | policy-map policy-map-name

**Example:**

```

Router(config)# policy-map voice
```

**Example:**

```

```

  |

Creates a policy map on the router.

-

In the example, a policy map named voice is created.

| **Step 8** | end

**Example:**

```

Router(config)# end
```

  |

Exits global configuration mode and returns to privileged EXEC mode.

### Verifying Define Interface Policy-Map AV Pairs AAA

Perform this optional task to verify the configuration of the Define Interface Policy-Map AV Pairs AAA feature.

**SUMMARY STEPS**

**1.**    show policy-map interface

**2.**    show running-config

**3.**    show running-config

**DETAILED STEPS**

---

| **Step 1**   | show policy-map interface

The show policy-map interfacecommand shows the policy map voice attached to the ATM VC:

**Example:**

```

Router# **show policy-map interface atm 4/0**
ATM4/0: VC 1/101 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any

```

| **Step 2**   | show running-config

The following example displays the running configuration on the router showing the AAA setup; policy map configuration; ATM VC, PPPoA, and DBS-enabled CLI configuration; Virtual-Template configuration; and RADIUS server configuration:

**Example:**

```

Router# **show running-config**
.
.
.
aaa new-model
!
aaa user profile TEST
!
aaa authentication ppp default group radius
aaa authorization network default group radius
!
aaa session-id common
ip subnet-zero
.
.
.
policy-map voice
class Class-Default
fair-queue
.
.
.
!
interface ATM4/0.1 point-to-point
pvc 1/101
dbs enable
encapsulation aal5mux ppp Virtual-Template1
!
.
.
.
interface Virtual-Template1
ip address negotiated
peer default ip address pool POOL1
ppp authentication chap
!
.
.
.
!
radius-server host 172.19.197.225 auth-port 1890 acct-port 1891
radius-server timeout 15
radius-server key 7 060506324F41
radius-server vsa send accounting
radius-server vsa send authentication
!
.
.
.
!
!
end

```

| **Step 3**   | show running-config

The following example displays the PPPoA client configuration:

**Example:**

```

.
.
.
!
interface ATM4/0.1 point-to-point
pvc 1/101
encapsulation aal5mux ppp Virtual-Template1
!
!
interface Virtual-Template1
ip address negotiated
peer default ip address pool POOL1
ppp chap hostname userid
ppp chap password 7 030752180500
!
.
.
.

```

---

## Configuration Examples for Define Interface Policy-Map AV Pairs AAA

This section contains the following examples:

- Service-Policy Map Already Configured Example
- Service-Policy Map Pulled Example
- Service-Policy Map Pushed Example

### Service-Policy Map Already Configured Example

The following example shows the existing MQC used to attach policy maps voice and outname under PVC 4/103. Using the show policy-map interfacecommand shows that MQC-configured policy maps voice and outname are installed on the VC:

```

!
interface ATM4/0.3 multipoint
no atm enable-ilmi-trap
pvc 4/103
service-policy input voice
service-policy output outname
!
Router# **show policy-map interface atm 4/0.3**
ATM4/0.3: VC 4/103 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Service-policy output: outname
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Router#

```

The following example shows MQC used to establish a PPPoEoA session, which causes the policy maps (test_vc and dyn_out) set up on the RADIUS server to be downloaded or "pulled" to the VC. The policy maps downloaded from the RADIUS server have higher precedence than the MQC service-policy maps (voice and outname) configured on the PVC. Using the show policy-map interfacecommand shows that the pulled policy maps are installed on the VC:

```

!
interface ATM4/0.3 multipoint
no atm enable-ilmi-trap
pvc 4/103
dbs enable
encapsulation aal5autoppp Virtual-Template1
service-policy input voice
service-policy output outname
!
end
Router# **show policy-map interface atm 4/0.3**
ATM4/0.3: VC 4/103 -
Service-policy input: test_vc
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Service-policy output: dyn_out
Class-map: class-default (match-any)
5 packets, 370 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
5 packets, 370 bytes
5 minute rate 0 bps
Router#
PPPoE Session Information
Uniq ID PPPoE RemMAC Port VT VA State
SID LocMAC VA-st
2 2 0010.1436.bc70 ATM4/0.3 1 Vi3.1 PTA
0010.1436.b070 VC: 4/103 UP
Router#
```

### Service-Policy Map Pulled Example

The following example shows a policy named voice configured for input service policy on the RADIUS server. The router is already configured for PPPoA and AAA. The PPPoA session pulls the service policy name from the RADIUS server.

The show policy-map interfacecommand displays the input service policy named voice attached to the ATM interface:

```

Router# **show policy-map interface atm 4/0.1**
ATM4/0: VC 1/101 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any

```

Using the show run interfacecommand displays the currently running configuration, but not the pulled service policy:

```

Router# **show run interface atm 4/0.1**
Building configuration...
Current configuration : 107 bytes
!
interface ATM 4/0.1
pvc 1/101
dbs enable
encapsulation aal5mux ppp Virtual-Template 1
!
!
end
```

### Service-Policy Map Pushed Example

This configuration example has five parts that show that PPPoA sessions are established between a broadband remote access server (BRAS) and a routing gateway (RG), the change of authorization (CoA push request) that passes between a policy server and the BRAS, and how the pulled policy maps are replaced by pushed policy maps after the CoA request.

The five parts are: BRAS PPPoA configuration, RG PPPoA configuration, session information on BRAS prior to a push, debug on BRAS after receiving the CoA request, and session information on BRAS after a CoA push request has taken place.

The following example shows the current PPPoA configuration on BRAS:

```

aaa new-model
!
aaa authentication ppp default group radius
aaa authorization network default group radius
!
aaa server radius dynamic-author
client <address> server-key <key>
!
aaa session-id common
!
ip routing
!
policy-map DefaultIn
class class-default
set ip precedence 0
policy-map DefaultOut
class class-default
set ip precedence 0
!
policy-map PullMapIn
class class-default
set ip precedence 0
policy-map PullMapOut
class class-default
set ip precedence 0
!
policy-map 7up
class class-default
fair-queue
policy-map Sprite
class class-default
bandwidth 1000
!
policy-map PushMapIn
class class-default
set ip precedence 0
policy-map PushMapOut
class class-default
set ip precedence 0
!
!
vc-class atm xyz
protocol ppp Virtual-Template1
encapsulation aal5snap
!
interface Loopback0
ip address 12.1.1.2 255.255.255.0
!
interface ATM4/0
no ip address
no atm ilmi-keepalive
no atm enable-ilmi-trap
no clns route-cache
no shutdown
!
interface ATM4/0.1 point-to-point
no atm enable-ilmi-trap
pvc 0/101
class-vc xyz
vbr-nrt 400 300 50
dbs enable
service-policy in DefaultIn
service-policy out DefaultOut
!
!
interface Virtual-Template1
ip unnumbered Loopback0
ppp authentication chap
!
radius-server host <address> auth-port <port> acct-port <port>
radius-server key <key>
radius-server vsa send authentication
```

The following example shows the PPPoA configuration set up on the RG:

```

aaa new-model
!
aaa session-id common
!
ip routing
!
interface Loopback0
ip address 12.1.1.1 255.255.255.0
!
interface ATM2/0/0
no ip address
no atm ilmi-keepalive
no atm enable-ilmi-trap
no clns route-cache
no shutdown
!
interface ATM2/0/0.1 point-to-point
pvc 0/101
protocol ppp Virtual-Template1
!
!
interface Virtual-Template1
ip unnumbered Loopback0
no peer default ip address
ppp chap hostname InOut
ppp chap password 0 <password>
```

The following example uses the show subscriber session all command to display session information on BRAS prior to policy maps being pushed. PullMapIn and PullMapOut are the profiles pulled from the AAA server. The CoA request pushes the BRAS to change its input policy map (PullMapIn) and output policy map (PullMapOut) to PushMapIn and PushMapOut respectively.

```

Router# **show subscriber session all**
Current Subscriber Information:Total sessions 1
--------------------------------------------------
Unique Session ID:54
Identifier:InOut
SIP subscriber access type(s):PPPoA/PPP
Current SIP options:Req Fwding/Req Fwded
Session Up-time:00:00:32, Last Changed:00:00:12
AAA unique ID:55
Interface:Virtual-Access1.1
Policy information:
Context 6531F6AC:Handle C700008A
Authentication status:authen
User profile, excluding services:
Framed-Protocol 1 [PPP]
service-type 2 [Framed]
ssg-account-info "S12.1.1.1"
vc-qos-policy-in "PullMapIn"
vc-qos-policy-out "PullMapOut"
Prepaid context:not present
Configuration sources associated with this session:
Interface:Virtual-Template1, Active Time = 00:00:32
```

The following example displays the output of the debug aaa coa and debug pppatm eventcommands to show that the input policy map, PushMapIn, and output policy map, PushMapOut, have been applied or pushed on the BRAS after the BRAS received the CoA push request from the policy server:

```

2d20h:RADIUS:COA received from id 41 10.0.56.145:1700, CoA Request, len 122
2d20h:COA:10.0.56.145 request queued
2d20h: ++++++ CoA Attribute List ++++++
2d20h:6523AE20 0 00000001 service-type(276) 4 Framed
2d20h:6523AF4C 0 00000009 ssg-account-info(392) 9 S12.1.1.1
2d20h:6523AF5C 0 00000009 ssg-command-code(394) 1 17
2d20h:6523AF6C 0 00000009 vc-qos-policy-in(342) 7 PushMapIn
2d20h:6523AF7C 0 00000009 vc-qos-policy-out(343) 4 PushMapOut
2d20h:
2d20h: PPPATM:Received VALID vc policy PushMapIn
2d20h: PPPATM:Received VALID vc policy PushMapOut
2d20h:PPPATM:ATM4/0.1 0/101 [54], Event = SSS Msg Received = 5
2d20h:Service policy input PushMapIn policy output PushMapOut applied on 0/101
2d20h: PPPATM:Applied VALID vc policy PushMapIn and PushMapOut
2d20h:RADIUS(00000000):sending
2d20h:RADIUS(00000000):Send CoA Ack Response to 10.0.56.145:1700 id 41, len 20
2d20h:RADIUS: authenticator 04 D5 05 E2 FE A3 A6 E5 - B2 07 C0 A1 53 89 E0 FF
```

The following example uses the show subscriber session all command to display session information on the BRAS after the BRAS received the CoA push request from the policy server. The policy information shows that PushMapIn and PushMapOut are the current policy maps on the BRAS that were pushed by the CoA request:

```

Router# **show subscriber session all**
Current Subscriber Information:Total sessions 1
--------------------------------------------------
Unique Session ID:54
Identifier:InOut
SIP subscriber access type(s):PPPoA/PPP
Current SIP options:Req Fwding/Req Fwded
Session Up-time:00:00:44, Last Changed:00:00:22
AAA unique ID:55
Interface:Virtual-Access1.1
Policy information:
Context 6531F6AC:Handle C700008A
Authentication status:authen
User profile, excluding services:
Framed-Protocol 1 [PPP]
service-type 2 [Framed]
ssg-account-info "S12.1.1.1"
vc-qos-policy-in "PushMapIn"
vc-qos-policy-out "PushMapOut"
Prepaid context:not present
Configuration sources associated with this session:
Interface:Virtual-Template1, Active Time = 00:00:44
```

## Additional References

The following sections provide references related to the feature Define Interface Policy-Map AV Pairs AAA.

### Related Documents

|

Related Topic

|

Document Title

|

Information on Change of Authorization (CoA).

|

[http:/​/​www.faqs.org/​rfcs/​rfc3576.html](http://www.faqs.org/rfcs/rfc3576.html) RFC 3576

|

WAN commands: complete command syntax, command mode, defaults, usage guidelines, and examples.

|

Cisco IOS Wide-Area Networking Command Reference

|

Quality of Service commands, such as show policy-map.

|

Cisco IOS Quality of Service Solutions Command Reference

### MIBs

|

MIB

|

MIBs Link

|

No new or modified MIBs are supported by this feature, and support for existing MIBs has not been modified by this feature.

|

To locate and download MIBs for selected platforms, Cisco IOS releases, and feature sets, use Cisco MIB Locator found at the following URL:

http:/​/​www.cisco.com/​go/​mibs

### RFCs

|

RFC

|

Title

|

[http:/​/​www.faqs.org/​rfcs/​rfc3576.html](http://www.faqs.org/rfcs/rfc3576.html) RFC 3576

|

Dynamic Authorization Extensions to Remote Authentication Dial In User Service (RADIUS)

### Technical Assistance

|

Description

|

Link

|

The Cisco Support website provides extensive online resources, including documentation and tools for troubleshooting and resolving technical issues with Cisco products and technologies.

To receive security and technical information about your products, you can subscribe to various services, such as the Product Alert Tool (accessed from Field Notices), the Cisco Technical Services Newsletter, and Really Simple Syndication (RSS) Feeds.

Access to most tools on the Cisco Support website requires a Cisco.com user ID and password.

|

http:/​/​www.cisco.com/​techsupport

## Feature Information for Define Interface Policy-Map AV Pairs AAA

Lists the release history for this feature.

Not all commands may be available in your Cisco IOS software release. For release information about a specific command, see the command reference documentation.

Use Cisco Feature Navigator to find information about platform support and software image support. Cisco Feature Navigator enables you to determine which Cisco IOS and Catalyst OS software images support a specific software release, feature set, or platform. To access Cisco Feature Navigator, go to http:/​/​www.cisco.com/​cfn. An account on Cisco.com is not required.

|
**Note** |

---

Lists only the Cisco IOS software release that introduced support for a given feature in a given Cisco IOS software release train. Unless noted otherwise, subsequent releases of that Cisco IOS software release train also support that feature.

---

Table 1 Feature Information for Define Interface Policy-Map AV Pairs AAA
|

Feature Name

|

Releases

|

Feature Information

|

Define Interface Policy-Map AV Paris AAA:Pulled

|

12.3(7)XI2

|

This feature was integrated into Cisco IOS Release 12.3(7)XI2 and introduced for the Cisco 10000 series routers, Cisco 7200 series routers, and Cisco 7301 router. The “pulled” functionality was implemented.

The following sections provide information about this feature:

No new or modified commands.

|

Define Interface Policy-Map AV Paris AAA:Pushed

|

12.2(28)SB

|

This feature was integrated into Cisco IOS Release 12.2(28)SB. Support for the "pushed" functionality was added on the Cisco 10000 series routers, Cisco 7200 series routers, and Cisco 7301 router.

The following sections provide information about this feature:

Service-Policy Map Pushed Example

No new or modified commands.

---

Define Interface Policy-Map AV Pairs AAA

>

Contents

- **Define Interface Policy-Map AV Pairs AAA**
- Finding Feature Information
- Contents
- Prerequisites for Define Interface Policy-Map AV Pairs AAA
- Restrictions for Define Interface Policy-Map AV Pairs AAA
- Information About Define Interface Policy-Map AV Pairs AAA
- Dynamically Applying and Modifying a Policy Map
- New Cisco VSAs
- Policy Map Troubleshooting Scenarios
- Benefits of Define Interface Policy-Map AV Pairs AAA
- How to Define Interface Policy-Map AV Pairs AAA
- Configuring AV Pairs and Dynamic Authorization and the Policy Map
- Configuring the Cisco AV Pair on the RADIUS Server
- Configuring Dynamic Authorization on the AAA Server
- Configuring the Policy Map on the Router
- Verifying Define Interface Policy-Map AV Pairs AAA
- Configuration Examples for Define Interface Policy-Map AV Pairs AAA
- Service-Policy Map Already Configured Example
- Service-Policy Map Pulled Example
- Service-Policy Map Pushed Example
- Additional References
- Feature Information for Define Interface Policy-Map AV Pairs AAA

# Define Interface Policy-Map AV Pairs AAA

---

Last Updated: October 2, 2009

The Define Interface Policy-Map AV Pairs AAA feature introduces two Cisco Remote Authentication Dial-In User Service (RADIUS) vendor-specific attributes (VSAs) that allow a new policy map to be applied or an existing policy map to be modified, without affecting its session, during a Point-to-Point Protocol over ATM (PPPoA) or Point-to-Point Protocol over Ethernet over ATM (PPPoEoA) session establishment. The process occurs on the ATM virtual circuit (VC) level.

- Finding Feature Information
- Contents
- Prerequisites for Define Interface Policy-Map AV Pairs AAA
- Restrictions for Define Interface Policy-Map AV Pairs AAA
- Information About Define Interface Policy-Map AV Pairs AAA
- How to Define Interface Policy-Map AV Pairs AAA
- Configuration Examples for Define Interface Policy-Map AV Pairs AAA
- Additional References
- Feature Information for Define Interface Policy-Map AV Pairs AAA

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest feature information and caveats, see the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the Feature Information for Define Interface Policy-Map AV Pairs AAA.

Use Cisco Feature Navigator to find information about platform support and Cisco IOS and Catalyst OS software image support. To access Cisco Feature Navigator, go to http:/​/​www.cisco.com/​go/​cfn. An account on Cisco.com is not required.

## Contents

## Prerequisites for Define Interface Policy-Map AV Pairs AAA

-

Authentication, Authorization, and Accounting (AAA) must be enabled and already set up to use RADIUS.

-

Configuring a service policy on the ATM subinterface requires enabling Dynamic Bandwidth Selection (DBS) on the VC.

-

A PPPoEoA or PPPoA session is established.

-

The change of authorization (CoA) functionality is enabled--required for the push functionality.

-

The dbs enable CLI is configured on the VC.

-

The policy map is configured on the router.

## Restrictions for Define Interface Policy-Map AV Pairs AAA

### For the Cisco 7000 Series Routers

-

Only the PA-A3-OC3/T3/E3 and PA-A6-OC3/T3/E3 port adapters are supported for this feature.

### For the Cisco 10000 Series Routers

-

You cannot configure a service policy on a VC and on a session at the same time.

-

All ATM line cards, including the 4-Port OC-3/STM-1 ATM, 8-Port E3/DS3 ATM, and 1-Port OC-12 ATM line cards, are supported for this feature.

## Information About Define Interface Policy-Map AV Pairs AAA

This section lists the concepts that the user should understand in order to perform the tasks in the How to Configure Define Interface Policy-Map AV Pairs AAA. The following concept is described in this section:

-

Dynamically Applying and Modifying a Policy Map

- Dynamically Applying and Modifying a Policy Map

### Dynamically Applying and Modifying a Policy Map

The Define Interface Policy-Map AV Pairs AAA feature introduces two Cisco VSAs that allow you to dynamically apply a policy map and modify a policy map applied to a session, without session reauthentication, at the ATM VC level using RADIUS. The purpose of the Cisco VSA (attribute 26) is to communicate vendor-specific information between the network access server (NAS) and the RADIUS server. The Cisco VSA encapsulates vendor-specific attributes that allow vendors such as Cisco to support their own extended attributes.

The Define Interface Policy-Map AV Pairs AAA feature allows the two new Cisco VSAs to be installed on an ATM VC after a PPPoA or PPPoEoA session establishment. Using RADIUS, this feature allows a policy map to be applied ("pulled") and then modified by specific events ("pushed" by the policy server) while that session remains active.

Previously, a policy map could only be configured on a VC or ATM point-to-point subinterface by using the modular QoS CLI (MQC) or manually with the virtual template. Also previously, a service policy on a VC could be modified in the session but that session was dropped and reauthenticated. Currently for a PPPoA or PPPoEoA session, the pull part of the feature uses RADIUS to dynamically apply policy maps on an ATM VC and eliminates the need to statically configure a policy map on each VC. After a policy map is applied directly on the interface, certain events can signal the policy server to push a policy map onto a specific VC without the need for session reauthentication.

|
**Note** |

---

Configuring a service policy on the ATM subinterface still requires MQC configuration.

---

Two new Cisco AV pairs for service policy are set up in the user file on the RADIUS server. When the router requests the policy map name, the policy map name in the user file is pulled to the VC on the router when the PPPoA or PPPoEoA session is established. The Cisco AV pairs identify a "service policy-output" and "service policy-input" to identify QoS policies configured on the router from a RADIUS server. The Cisco AV pairs apply the appropriate policy map directly on the interface. Service policies are only applied at this time when the subscriber first authenticates the VC.

The "push" functionality of the feature allows you to modify an existing QoS profile (a policy map) applied to a session while that session remains active, thus allowing QoS policies to be applied as required without session reauthentication disruption. Specific events, including time-of-day, byte count, and user request, can signal the policy server to push a policy map onto a specific VC.

The policy server has the ability to send a Change of Authorization (CoA), which is the ability to change authorization of active sessions on the fly. The push functionality requires that CoA is enabled on the AAA server. One of the session attributes CoA pushes is the policy map, in an input and output direction.

The figure below shows that a CoA request is sent from the policy server to a broadband rate access server (BRAS), which causes a policy map change on PPPoA sessions set up between the BRAS and the routing gateway (RG).

Figure 1. Change of Authorization--Policy Map Change on PPPoA Sessions

For clarification, a policy map defines QoS actions and rules and associates these to a class map. In a policy map, you can define QoS actions for such things as policing and class-based weighted fair queuing (CBWFQ). After a policy map is configured on the router with the policy-map command, using the service-policy command attaches the configured policy map to a VC interface and specifies the direction (inbound or outbound) that the policy should be applied.

When a service policy is configured on the VC (or ATM point-to-point subinterface), the service policy is applied to all sessions that use that VC. This allows class-based weighted fair queuing (CBWFQ) to be applied to sessions.

|
**Note** |

---

For the Cisco 7200 series routers, you can configure a service policy on a VC and on a session at the same time. On the Cisco 10000 series routers, you must either configure a service policy on a VC or on a session, but not both at the same time.

---

|
**Note** |

---

The Cisco 7200 series routers and Cisco 7301 router only support the PA-A3-OC3/T3/E3 and PA-A6-OC3/T3/E3 port adapters for this feature. The Cisco 10000 series routers support all ATM line cards, including the 4-Port OC-3/STM-1 ATM, 8-Port E3/DS3 ATM, and 1-Port OC-12 ATM line cards, for this feature.

---

- New Cisco VSAs
- Policy Map Troubleshooting Scenarios
- Benefits of Define Interface Policy-Map AV Pairs AAA

#### New Cisco VSAs

To support the Define Interface Policy-Map AV Pairs AAA feature, the following two new Cisco AV pairs for policy map are defined at the ATM VC level:

-

Cisco VSA attribute is vc-qos-policy-in

-

Cisco VSA attribute is vc-qos-policy-out

They are formatted as:

-

cisco-avpair = "atm:vc-qos-policy-in=<in policy name>"

-

cisco-avpair = "atm:vc-qos-policy-out=<out policy name>"

To further support the Define Interface Policy-Map AV Pairs AAA feature, two existing Cisco Generic RADIUS VSAs will replace and deprecate two others that do not correctly follow the Cisco VSA naming guidelines.

The two replacement VSAs are:

-

cisco-avpair = "ip:sub-qos-policy-in=<in policy name>"

-

cisco-avpair = "ip:sub-qos-policy-out=<out policy name>"

The replacement VSAs replace the following existing VSAs:

-

cisco-avpair = "ip:sub-policy-In=<in policy name>"

-

cisco-avpair = "ip:sub-policy-Out=<out policy name>"

We recommend using the new VSAs. However, the replaced attributes are currently still supported.

#### Policy Map Troubleshooting Scenarios

-

If a policy map is already configured on the ATM VC, the policy map pulled from the RADIUS server has higher precedence. This means that a show policy-map command shows the policy map pulled from the RADIUS server.

-

After a policy map is successfully pulled on the VC, any configuration or unconfiguration after that using the [no] service-policy input/outputname command does not affect the policy map used by the VC. Issuing a show policy-mapcommand displays the pulled policy map. Issuing a show run command displays the current user configuration on the router.

-

To remove the dynamic policy that is pulled from the RADIUS server, use the no dbs enable command or clear the PPPoA or PPPoEoA session associated with the VC.

-

You should push both the input and output policy map together on the VC. If you push only one policy in one direction (for example, the input direction), then the output direction by default is a null policy push. The result is that on the VC, the input policy map is the policy pushed by the change of authorization (CoA). The output policy map is whatever policy was configured locally on the VC. If no output policy map was configured on the VC, there is no output policy map.

#### Benefits of Define Interface Policy-Map AV Pairs AAA

-

The ability to apply QoS policies transparently as required without the disruption of session reauthentication provides a high degree of flexibility, smaller configuration files, and more efficient usage of queuing resources. This ability eliminated the need to pre-provision subscribers.

-

The ability to modify the applied policy map as needed without session disruption (session dropped and reauthenticated) is an advantage to service providers.

-

Nondisruptive support for special event triggers is essential to support new dynamic bandwidth services such as pre-paid and turbo button services.

-

The QoS policy map is used to define the subscriber user experience for broadband service and can facilitate delivery of higher value services such as VoIP and video.

## How to Define Interface Policy-Map AV Pairs AAA

This section contains the following tasks:

- Configuring AV Pairs and Dynamic Authorization and the Policy Map
- Configuring the Cisco AV Pair on the RADIUS Server
- Configuring Dynamic Authorization on the AAA Server
- Configuring the Policy Map on the Router
- Verifying Define Interface Policy-Map AV Pairs AAA

### Configuring AV Pairs and Dynamic Authorization and the Policy Map

To configure the Define Interface Policy-Map AV Pairs AAA feature, complete the tasks on the RADIUS server, the AAA server and on the router.

### Configuring the Cisco AV Pair on the RADIUS Server

On the RADIUS server, configure the new Cisco AV pair attributes in the user file

**SUMMARY STEPS**

**1.**    atm:vc-qos-policy-in=<in policy name>

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | atm:vc-qos-policy-in=<in policy name>

**Example:**

```

atm:vc-qos-policy-out=<out policy name>

```

**Example:**

```

userid Password ="cisco"
```

**Example:**

```

Service-Type = Framed,
```

**Example:**

```

Framed-Protocol = PPP,
```

**Example:**

```

cisco-avpair = "atm:vc-qos-policy-out=dyn_out",
```

**Example:**

```

cisco-avpair = "atm:vc-qos-policy-in=test_vc"
```

**Example:**

```

```

  |

Enters the two new Cisco AV pairs for service policy on the RADIUS server in the user file. When the router requests the policy name, this information in the user file is "pulled."

A RADIUS user file contains an entry for each user that the RADIUS server will authenticate. Each entry, which is also referred to as a user profile, establishes an attribute the user can access.

When looking at a user file, the data to the left of the equal sign (=) is an attribute defined in the dictionary file, and the data to the right of the equal sign is the configuration data.

In this example, you have configured a service policy that attaches a policy map to the ATM VC interface and specifies the direction (inbound for data packets traveling into the interface or outbound for data packets leaving the interface).

The policy map applied in the outbound direction is dyn_out and the inbound policy map is test_vc.

### Configuring Dynamic Authorization on the AAA Server

On the local AAA server, configure dynamic authorization that supports Change of Authorization.

**SUMMARY STEPS**

**1.**    aaa server radius dynamic-author client {ip_addr | name} [vrf {vrfname}] [server-key {string}] server-key [0 | 7] {string} port {port-num} auth-type {any | all | session-key} ignore session-key ignore server-key

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | aaa server radius dynamic-author client {ip_addr | name} [vrf {vrfname}] [server-key {string}] server-key [0 | 7] {string} port {port-num} auth-type {any | all | session-key} ignore session-key ignore server-key

**Example:**

```

aaa server radius dynamic-author
```

**Example:**

```

client 192.168.0.5 vrf coa server-key cisco1
```

**Example:**

```

client 192.168.1.5 vrf coa server-key cisco2
```

**Example:**

```

```

  |

Sets up the local AAA server for dynamic authorization service, which must be enabled to support the CoA functionality that can push the policy map in an input and output direction.

-

To enable CoA to work, you must configure the aaa server radius dynamic-authorcommand, and client and server-key keywords.

-

You can configure the server-key by using the client [server-key {string}] keywords to configure at the "client" level, or use the server-key {string} keyword to configure at the "global" level.

-

Using the server-key {string} keyword in submode is global because it allows all the clients already configured using client [server-key {string}] to use the server-key as specified in the server-key {string} keyword.

However, note that configuring at the client level overrides the global level.

For security purposes, we recommend configuring each client and using different server-keys for each client.

The example configuration enables change of authorization with the dynamic-author command that also configures two client routers with different server-keys (cisco1 and cisco2).

The port, auth-type, ignore session-key, and ignore server-key keywords are optional.

### Configuring the Policy Map on the Router

**SUMMARY STEPS**

**1.**    enable

**2.**    configure terminal

**3.**    interface atm [module/slot/port.subinterface] point-to-point

**4.**    pvc vpi/vci

**5.**    dbs enable

**6.**    exit

**7.**    policy-map policy-map-name

**8.**    end

**DETAILED STEPS**
|   | Command or Action | Purpose

| **Step 1** | enable

**Example:**

```

Router> enable
```

  |

Enables privileged EXEC mode.

-

Enter your password if prompted.

| **Step 2** | configure terminal

**Example:**

```

Router# configure terminal
```

  |

Enters global configuration mode.

| **Step 3** | interface atm [module/slot/port.subinterface] point-to-point

**Example:**

```

Router(config)# interface ATM4/0 point-to-point
```

  |

Specifies the interface, for example ATM4/0, and the encapsulation type on an ATM PVC and enters subinterface mode.

| **Step 4** | pvc vpi/vci

**Example:**

```

Router(config-if)# pvc 1/101
```

  |

Creates or assigns a name to an ATM permanent virtual circuit (PVC) in subinterface configuration mode.

-

The pvc command creates a PVC and attaches it to the virtual path identifier (VPI) and virtual channel identifier (VCI) specified.

-

Enters ATM virtual circuit configuration mode.

-

The example specifies VPI 1 and VCI 101 for this PVC.

For more information on the command, refer to the *Cisco IOS Wide-Area Networking Command Reference, Commands M through R* .

| **Step 5** | dbs enable

**Example:**

```

Router(config-if-atm-vc)# dbs enable
```

  |

Enables Dynamic Bandwidth Selection (DBS) in ATM VC configuration mode. Enabling this command allows the ATM shaping parameters to be retrieved from the RADIUS user profile.

-

For more information on the command, refer to the *Cisco IOS Wide-Area Networking Command Reference, Commands D through E* .

| **Note    ** |

The no dbs enable command re-creates the VC and removes the dynamic policy that is pulled from the RADIUS server. Consequently, any configured modular QoS CLI (MQC) policy map on the PVC will be installed on the VC. Do not issue the no dbs enable command when the VC is active.

| **Step 6** | exit

**Example:**

```

Router(config-if-atm-vc)# exit
```

  |

Exits ATM VC configuration mode and returns to subinterface configuration mode.

-

Repeat this step one more time to exit subinterface configuration mode and return to global configuration mode.

| **Step 7** | policy-map policy-map-name

**Example:**

```

Router(config)# policy-map voice
```

**Example:**

```

```

  |

Creates a policy map on the router.

-

In the example, a policy map named voice is created.

| **Step 8** | end

**Example:**

```

Router(config)# end
```

  |

Exits global configuration mode and returns to privileged EXEC mode.

### Verifying Define Interface Policy-Map AV Pairs AAA

Perform this optional task to verify the configuration of the Define Interface Policy-Map AV Pairs AAA feature.

**SUMMARY STEPS**

**1.**    show policy-map interface

**2.**    show running-config

**3.**    show running-config

**DETAILED STEPS**

---

| **Step 1**   | show policy-map interface

The show policy-map interfacecommand shows the policy map voice attached to the ATM VC:

**Example:**

```

Router# **show policy-map interface atm 4/0**
ATM4/0: VC 1/101 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any

```

| **Step 2**   | show running-config

The following example displays the running configuration on the router showing the AAA setup; policy map configuration; ATM VC, PPPoA, and DBS-enabled CLI configuration; Virtual-Template configuration; and RADIUS server configuration:

**Example:**

```

Router# **show running-config**
.
.
.
aaa new-model
!
aaa user profile TEST
!
aaa authentication ppp default group radius
aaa authorization network default group radius
!
aaa session-id common
ip subnet-zero
.
.
.
policy-map voice
class Class-Default
fair-queue
.
.
.
!
interface ATM4/0.1 point-to-point
pvc 1/101
dbs enable
encapsulation aal5mux ppp Virtual-Template1
!
.
.
.
interface Virtual-Template1
ip address negotiated
peer default ip address pool POOL1
ppp authentication chap
!
.
.
.
!
radius-server host 172.19.197.225 auth-port 1890 acct-port 1891
radius-server timeout 15
radius-server key 7 060506324F41
radius-server vsa send accounting
radius-server vsa send authentication
!
.
.
.
!
!
end

```

| **Step 3**   | show running-config

The following example displays the PPPoA client configuration:

**Example:**

```

.
.
.
!
interface ATM4/0.1 point-to-point
pvc 1/101
encapsulation aal5mux ppp Virtual-Template1
!
!
interface Virtual-Template1
ip address negotiated
peer default ip address pool POOL1
ppp chap hostname userid
ppp chap password 7 030752180500
!
.
.
.

```

---

## Configuration Examples for Define Interface Policy-Map AV Pairs AAA

This section contains the following examples:

- Service-Policy Map Already Configured Example
- Service-Policy Map Pulled Example
- Service-Policy Map Pushed Example

### Service-Policy Map Already Configured Example

The following example shows the existing MQC used to attach policy maps voice and outname under PVC 4/103. Using the show policy-map interfacecommand shows that MQC-configured policy maps voice and outname are installed on the VC:

```

!
interface ATM4/0.3 multipoint
no atm enable-ilmi-trap
pvc 4/103
service-policy input voice
service-policy output outname
!
Router# **show policy-map interface atm 4/0.3**
ATM4/0.3: VC 4/103 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Service-policy output: outname
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Router#

```

The following example shows MQC used to establish a PPPoEoA session, which causes the policy maps (test_vc and dyn_out) set up on the RADIUS server to be downloaded or "pulled" to the VC. The policy maps downloaded from the RADIUS server have higher precedence than the MQC service-policy maps (voice and outname) configured on the PVC. Using the show policy-map interfacecommand shows that the pulled policy maps are installed on the VC:

```

!
interface ATM4/0.3 multipoint
no atm enable-ilmi-trap
pvc 4/103
dbs enable
encapsulation aal5autoppp Virtual-Template1
service-policy input voice
service-policy output outname
!
end
Router# **show policy-map interface atm 4/0.3**
ATM4/0.3: VC 4/103 -
Service-policy input: test_vc
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
0 packets, 0 bytes
5 minute rate 0 bps
Service-policy output: dyn_out
Class-map: class-default (match-any)
5 packets, 370 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any
5 packets, 370 bytes
5 minute rate 0 bps
Router#
PPPoE Session Information
Uniq ID PPPoE RemMAC Port VT VA State
SID LocMAC VA-st
2 2 0010.1436.bc70 ATM4/0.3 1 Vi3.1 PTA
0010.1436.b070 VC: 4/103 UP
Router#
```

### Service-Policy Map Pulled Example

The following example shows a policy named voice configured for input service policy on the RADIUS server. The router is already configured for PPPoA and AAA. The PPPoA session pulls the service policy name from the RADIUS server.

The show policy-map interfacecommand displays the input service policy named voice attached to the ATM interface:

```

Router# **show policy-map interface atm 4/0.1**
ATM4/0: VC 1/101 -
Service-policy input: voice
Class-map: class-default (match-any)
0 packets, 0 bytes
5 minute offered rate 0 bps, drop rate 0 bps
Match: any

```

Using the show run interfacecommand displays the currently running configuration, but not the pulled service policy:

```

Router# **show run interface atm 4/0.1**
Building configuration...
Current configuration : 107 bytes
!
interface ATM 4/0.1
pvc 1/101
dbs enable
encapsulation aal5mux ppp Virtual-Template 1
!
!
end
```

### Service-Policy Map Pushed Example

This configuration example has five parts that show that PPPoA sessions are established between a broadband remote access server (BRAS) and a routing gateway (RG), the change of authorization (CoA push request) that passes between a policy server and the BRAS, and how the pulled policy maps are replaced by pushed policy maps after the CoA request.

The five parts are: BRAS PPPoA configuration, RG PPPoA configuration, session information on BRAS prior to a push, debug on BRAS after receiving the CoA request, and session information on BRAS after a CoA push request has taken place.

The following example shows the current PPPoA configuration on BRAS:

```

aaa new-model
!
aaa authentication ppp default group radius
aaa authorization network default group radius
!
aaa server radius dynamic-author
client <address> server-key <key>
!
aaa session-id common
!
ip routing
!
policy-map DefaultIn
class class-default
set ip precedence 0
policy-map DefaultOut
class class-default
set ip precedence 0
!
policy-map PullMapIn
class class-default
set ip precedence 0
policy-map PullMapOut
class class-default
set ip precedence 0
!
policy-map 7up
class class-default
fair-queue
policy-map Sprite
class class-default
bandwidth 1000
!
policy-map PushMapIn
class class-default
set ip precedence 0
policy-map PushMapOut
class class-default
set ip precedence 0
!
!
vc-class atm xyz
protocol ppp Virtual-Template1
encapsulation aal5snap
!
interface Loopback0
ip address 12.1.1.2 255.255.255.0
!
interface ATM4/0
no ip address
no atm ilmi-keepalive
no atm enable-ilmi-trap
no clns route-cache
no shutdown
!
interface ATM4/0.1 point-to-point
no atm enable-ilmi-trap
pvc 0/101
class-vc xyz
vbr-nrt 400 300 50
dbs enable
service-policy in DefaultIn
service-policy out DefaultOut
!
!
interface Virtual-Template1
ip unnumbered Loopback0
ppp authentication chap
!
radius-server host <address> auth-port <port> acct-port <port>
radius-server key <key>
radius-server vsa send authentication
```

The following example shows the PPPoA configuration set up on the RG:

```

aaa new-model
!
aaa session-id common
!
ip routing
!
interface Loopback0
ip address 12.1.1.1 255.255.255.0
!
interface ATM2/0/0
no ip address
no atm ilmi-keepalive
no atm enable-ilmi-trap
no clns route-cache
no shutdown
!
interface ATM2/0/0.1 point-to-point
pvc 0/101
protocol ppp Virtual-Template1
!
!
interface Virtual-Template1
ip unnumbered Loopback0
no peer default ip address
ppp chap hostname InOut
ppp chap password 0 <password>
```

The following example uses the show subscriber session all command to display session information on BRAS prior to policy maps being pushed. PullMapIn and PullMapOut are the profiles pulled from the AAA server. The CoA request pushes the BRAS to change its input policy map (PullMapIn) and output policy map (PullMapOut) to PushMapIn and PushMapOut respectively.

```

Router# **show subscriber session all**
Current Subscriber Information:Total sessions 1
--------------------------------------------------
Unique Session ID:54
Identifier:InOut
SIP subscriber access type(s):PPPoA/PPP
Current SIP options:Req Fwding/Req Fwded
Session Up-time:00:00:32, Last Changed:00:00:12
AAA unique ID:55
Interface:Virtual-Access1.1
Policy information:
Context 6531F6AC:Handle C700008A
Authentication status:authen
User profile, excluding services:
Framed-Protocol 1 [PPP]
service-type 2 [Framed]
ssg-account-info "S12.1.1.1"
vc-qos-policy-in "PullMapIn"
vc-qos-policy-out "PullMapOut"
Prepaid context:not present
Configuration sources associated with this session:
Interface:Virtual-Template1, Active Time = 00:00:32
```

The following example displays the output of the debug aaa coa and debug pppatm eventcommands to show that the input policy map, PushMapIn, and output policy map, PushMapOut, have been applied or pushed on the BRAS after the BRAS received the CoA push request from the policy server:

```

2d20h:RADIUS:COA received from id 41 10.0.56.145:1700, CoA Request, len 122
2d20h:COA:10.0.56.145 request queued
2d20h: ++++++ CoA Attribute List ++++++
2d20h:6523AE20 0 00000001 service-type(276) 4 Framed
2d20h:6523AF4C 0 00000009 ssg-account-info(392) 9 S12.1.1.1
2d20h:6523AF5C 0 00000009 ssg-command-code(394) 1 17
2d20h:6523AF6C 0 00000009 vc-qos-policy-in(342) 7 PushMapIn
2d20h:6523AF7C 0 00000009 vc-qos-policy-out(343) 4 PushMapOut
2d20h:
2d20h: PPPATM:Received VALID vc policy PushMapIn
2d20h: PPPATM:Received VALID vc policy PushMapOut
2d20h:PPPATM:ATM4/0.1 0/101 [54], Event = SSS Msg Received = 5
2d20h:Service policy input PushMapIn policy output PushMapOut applied on 0/101
2d20h: PPPATM:Applied VALID vc policy PushMapIn and PushMapOut
2d20h:RADIUS(00000000):sending
2d20h:RADIUS(00000000):Send CoA Ack Response to 10.0.56.145:1700 id 41, len 20
2d20h:RADIUS: authenticator 04 D5 05 E2 FE A3 A6 E5 - B2 07 C0 A1 53 89 E0 FF
```

The following example uses the show subscriber session all command to display session information on the BRAS after the BRAS received the CoA push request from the policy server. The policy information shows that PushMapIn and PushMapOut are the current policy maps on the BRAS that were pushed by the CoA request:

```

Router# **show subscriber session all**
Current Subscriber Information:Total sessions 1
--------------------------------------------------
Unique Session ID:54
Identifier:InOut
SIP subscriber access type(s):PPPoA/PPP
Current SIP options:Req Fwding/Req Fwded
Session Up-time:00:00:44, Last Changed:00:00:22
AAA unique ID:55
Interface:Virtual-Access1.1
Policy information:
Context 6531F6AC:Handle C700008A
Authentication status:authen
User profile, excluding services:
Framed-Protocol 1 [PPP]
service-type 2 [Framed]
ssg-account-info "S12.1.1.1"
vc-qos-policy-in "PushMapIn"
vc-qos-policy-out "PushMapOut"
Prepaid context:not present
Configuration sources associated with this session:
Interface:Virtual-Template1, Active Time = 00:00:44
```

## Additional References

The following sections provide references related to the feature Define Interface Policy-Map AV Pairs AAA.

### Related Documents

|

Related Topic

|

Document Title

|

Information on Change of Authorization (CoA).

|

[http:/​/​www.faqs.org/​rfcs/​rfc3576.html](http://www.faqs.org/rfcs/rfc3576.html) RFC 3576

|

WAN commands: complete command syntax, command mode, defaults, usage guidelines, and examples.

|

Cisco IOS Wide-Area Networking Command Reference

|

Quality of Service commands, such as show policy-map.

|

Cisco IOS Quality of Service Solutions Command Reference

### MIBs

|

MIB

|

MIBs Link

|

No new or modified MIBs are supported by this feature, and support for existing MIBs has not been modified by this feature.

|

To locate and download MIBs for selected platforms, Cisco IOS releases, and feature sets, use Cisco MIB Locator found at the following URL:

http:/​/​www.cisco.com/​go/​mibs

### RFCs

|

RFC

|

Title

|

[http:/​/​www.faqs.org/​rfcs/​rfc3576.html](http://www.faqs.org/rfcs/rfc3576.html) RFC 3576

|

Dynamic Authorization Extensions to Remote Authentication Dial In User Service (RADIUS)

### Technical Assistance

|

Description

|

Link

|

The Cisco Support website provides extensive online resources, including documentation and tools for troubleshooting and resolving technical issues with Cisco products and technologies.

To receive security and technical information about your products, you can subscribe to various services, such as the Product Alert Tool (accessed from Field Notices), the Cisco Technical Services Newsletter, and Really Simple Syndication (RSS) Feeds.

Access to most tools on the Cisco Support website requires a Cisco.com user ID and password.

|

http:/​/​www.cisco.com/​techsupport

## Feature Information for Define Interface Policy-Map AV Pairs AAA

Lists the release history for this feature.

Not all commands may be available in your Cisco IOS software release. For release information about a specific command, see the command reference documentation.

Use Cisco Feature Navigator to find information about platform support and software image support. Cisco Feature Navigator enables you to determine which Cisco IOS and Catalyst OS software images support a specific software release, feature set, or platform. To access Cisco Feature Navigator, go to http:/​/​www.cisco.com/​cfn. An account on Cisco.com is not required.

|
**Note** |

---

Lists only the Cisco IOS software release that introduced support for a given feature in a given Cisco IOS software release train. Unless noted otherwise, subsequent releases of that Cisco IOS software release train also support that feature.

---

Table 1 Feature Information for Define Interface Policy-Map AV Pairs AAA
|

Feature Name

|

Releases

|

Feature Information

|

Define Interface Policy-Map AV Paris AAA:Pulled

|

12.3(7)XI2

|

This feature was integrated into Cisco IOS Release 12.3(7)XI2 and introduced for the Cisco 10000 series routers, Cisco 7200 series routers, and Cisco 7301 router. The “pulled” functionality was implemented.

The following sections provide information about this feature:

No new or modified commands.

|

Define Interface Policy-Map AV Paris AAA:Pushed

|

12.2(28)SB

|

This feature was integrated into Cisco IOS Release 12.2(28)SB. Support for the "pushed" functionality was added on the Cisco 10000 series routers, Cisco 7200 series routers, and Cisco 7301 router.

The following sections provide information about this feature:

Service-Policy Map Pushed Example

No new or modified commands.

---

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
