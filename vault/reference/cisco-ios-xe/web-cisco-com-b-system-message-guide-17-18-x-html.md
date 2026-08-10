---
title: "System Message Guide for Cisco IOS XE 17.18.x - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-b-system-message-guide-17-18-x-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-18-x/b-system-message-guide-17-18-x.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - System Message Guide for Cisco IOS XE 17.18.x Available Languages Download Options - PDF (3.4 MB) View with Adobe Reader on a variety of devices Updated:July 31, 2025 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purpos"
---

# System Message Guide for Cisco IOS XE 17.18.x - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-18-x/b-system-message-guide-17-18-x.html (capture: 2026-05-21, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-18-x/b-system-message-guide-17-18-x.html (Cisco IOS / IOS XE configuration guides, fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# System Message Guide for Cisco IOS XE 17.18.x

### Available Languages

### Download Options

- PDF (3.4 MB)
View with Adobe Reader on a variety of devices

Updated:July 31, 2025

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

# System Message Guide for Cisco IOS XE 17.18.x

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

## System and Error Messages in Cisco IOS XE 17.18.x

The following tables list system and error messages and recommended actions. Scroll right to see the **Recommendation Action**. Alternatively, you can download the system and error messages in the excel format here: [System Message Guide for Cisco IOS XE 17.18.x](https://www.cisco.com/c/dam/en/us/td/docs/switches/lan/sys_messages/17-18/smg_1718x.xlsx).

### A to E

|

Facility-Severity-Mnemonic

|

Severity-Meaning

|

Message

|

Message-Explanation

|

Component

|

Recommended-Action

|

AAAMGR-5-ACCT_ACTIVATED

|

5-Notice

|

SD-WAN AAA Manager accounting has been activated

|

This info syslog is generated when the SD-WAN AAA manager is actively accounting config-transaction CLIs

|

cedge-aaamgr

|

No action is required

|

AAAMGR-5-ACCT_DEACTIVATED

|

5-Notice

|

SD-WAN AAA Manager accounting has been deactivated

|

This info syslog is generated when the SD-WAN AAA manager is not actively accounting config-transaction CLIs

|

cedge-aaamgr

|

No action is required

|

AAAMGR-5-AUTHZ_ACTIVATED

|

5-Notice

|

SD-WAN AAA Manager authorization has been activated

|

This info syslog is generated when the SD-WAN AAA manager is actively authorizing config-transaction CLIs

|

cedge-aaamgr

|

No action is required

|

AAAMGR-5-AUTHZ_DEACTIVATED

|

5-Notice

|

SD-WAN AAA Manager authorization has been deactivated

|

This info syslog is generated when the SD-WAN AAA manager is not actively authorizing config-transaction CLIs

|

cedge-aaamgr

|

No action is required

|

AAA_AUDIT_MESSAGE-6-METHOD_LIST_STATE

|

6-Information

|

mlist [chars] of [chars] service is marked for notifying state and its current state is : [chars]

|

Method list state change

|

polaris-aaa

|

LOG_STD_NO_ACTION

|

AAA_AUDIT_MESSAGE-6-NOTIFY_MLIST_STATE_TO_AAA_CLIENT

|

6-Information

|

Notifying state of [chars] method list [chars] of [chars] service as [chars]

|

Method list state change notified to AAA CLIENT

|

polaris-aaa

|

LOG_STD_NO_ACTION

|

ACCESS_SESSION_TRACE-3-TRACE_INIT_FAIL

|

3-Error

|

Access session trace initialization failed with code: [dec].

|

Failed to initialize access-session trace.

|

polaris-smd

|

Review smd logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log.

|

ACCESS_SESSION_TRACE-3-TRACE_REG_FAIL

|

3-Error

|

Component [chars] registration failed. Error code: [dec]

|

Component failed to register with access-session trace

|

polaris-smd

|

Review smd logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log.

|

ACLMGR_MESSAGE-3-ACL_LEN_ERR

|

3-Error

|

Error in [chars]

|

ewlc ACL flex push error message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

ACL_ERRMSG-3-CHANGE_ERROR

|

3-Error

|

[chars] [chars] [chars] ACL [chars] change configuration could not be updated on all installed interfaces.\n

|

The given ACL change configuration could not be applied to all installed policies in hardware.

|

INVALID

|

Find out more about the error by using the show platform software trace messages fed command.

|

ACL_ERRMSG-3-ERROR

|

3-Error

|

[chars] [chars] [chars] ACL [chars] configuration could not be applied on [chars].\n

|

The given ACL configuration could not be applied to hardware.

|

INVALID

|

Find out more about the error by using the show platform software trace messages fed command.

|

ACL_ERRMSG-3-SGACL_ERROR

|

3-Error

|

SGACL configuration could not be changed on [chars].\n

|

An error occurred during SGACL configuration change, all SGACLs have been removed from cell.

|

INVALID

|

User needs to manually remove the cell configuration and attempt to re-apply when resources have been freed.

|

ACL_ERRMSG-4-ACLTCAM_FULL

|

4-Warning

|

[chars] [chars] [chars] ACL on [chars] could not be programmed in hardware, ACL TCAM is full.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of ACL TCAM, use a simpler configuration which uses less ACL entries.\n

|

ACL_ERRMSG-4-DGT_FULL

|

4-Warning

|

[chars] [chars] [chars] ACL on [chars] could not be programmed in hardware, DGT ID table is full.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of DGT, use a simpler configuration which uses less DGT entries.\n

|

ACL_ERRMSG-4-HASH_ERROR

|

4-Warning

|

[chars] [chars] [chars] ACL on cell [chars] could not be found.\n

|

The configuration is unknown.

|

INVALID

|

There is no SGACL Cell with this configuration found.\n

|

ACL_ERRMSG-4-HASH_FULL

|

4-Warning

|

[chars] [chars] [chars] ACL on cell [chars] could not be programmed in hardware, SGACL table is full.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of SGACL cells, use a simpler configuration which uses less SGACL cells.\n

|

ACL_ERRMSG-4-HASH_ZERO

|

4-Warning

|

[chars] [chars] [chars] ACL on cell [chars] could not be programmed in hardware, sgt or mpls-vpn hash size is zero.\n

|

Cannot configure in hardware due to zero sgt or mpls-vpn hash entries.

|

INVALID

|

Allocate hash entries to sgt or mpls-vpn using custom template.\n

|

ACL_ERRMSG-4-POLICYLABEL_FULL

|

4-Warning

|

[chars] [chars] [chars] ACL on [chars] could not be programmed in hardware, Policy Label table is full.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of the number of Policies, use a simpler configuration which uses less Policy entries.\n

|

ACL_ERRMSG-4-PROGRAM_FAILED

|

4-Warning

|

[chars] [chars] [chars] ACL on [chars] programming failed in hardware.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of entries, use a simpler configuration which uses less entries.\n

|

ACL_ERRMSG-4-SIS_STATS_FULL

|

4-Warning

|

Policy id [dec] could not be programmed in hardware, SIS stats table is FULL.\n

|

The configuration is too large.

|

INVALID

|

You have exceeded the system limit of hardware resources, use a simpler configuration which uses less resources.\n

|

ACL_ERRMSG-4-UNLOADED

|

4-Warning

|

[chars] [chars] [chars] ACL on interface [chars] could not be programmed in hardware and traffic will be dropped.\n

|

The configuration is too large; dropped will be dropped on this interface.

|

INVALID

|

Allocate more space to the relevant section of the TCAM and reboot, or else use a simpler configuration. If possible, use the same ACLs on multiple interfaces.\n

|

ACL_ERRMSG-6-GACL_INFO

|

6-Information

|

Logging is not supported for GACL.\n

|

The ACL logging is not supported for client/group ACL.

|

INVALID

|

No action is needed.

|

ACL_ERRMSG-6-PACL_INFO

|

6-Information

|

Logging is not supported for PACL.\n

|

The ACL logging is not supported on port interface.

|

INVALID

|

No action is needed.

|

ACL_ERRMSG-6-RELOADED

|

6-Information

|

[chars] [chars] [chars] ACL on interface [chars] has now been loaded into the hardware.\n

|

The configuration that previously was unable to fit into the hardware will now fit and has been programmed for this interface.

|

INVALID

|

No action required, informational only.\n

|

ACL_ERRMSG-6-REMOVED

|

6-Information

|

The [chars] [chars] [chars] ACL configuration that was previously unloaded has been removed from interface [chars].\n

|

The configuration that was previously unloaded, because of lack of space, has been removed.

|

INVALID

|

No action required, informational only.

|

ACL_ERRMSG-6-THRESHOLD_EVENT

|

6-Information

|

The [chars] threshold alarm state is [chars] for switch [dec] asic [dec]; with [dec] entries used and [dec] entries remaining.\n

|

The configuration exceeds the threshold, because of lack of space.

|

INVALID

|

No action required, informational only.

|

ADMINTECH-3-INCOMPLETE_BUNDLE

|

3-Error

|

Admin-tech bundle is incomplete, IOS tech-support timed out after [dec] seconds

|

This syslog is generated IOS tech-support times out resulting into incomplete admin-tech. Default timeout for admin-tech is 30 mins, however on loaded systems, this timeout might not be sufficient and admin-tech could potentially time out

|

cedge-admintech

|

Increase the timeout value for admin-tech with 'request platform software sdwan admin-tech timeout <>

|

ADMINTECH-3-PUBLISH_FAILURE

|

3-Error

|

Admin-tech bundle [chars] could not be uploaded to Cisco SD-WAN Manager, reason: [chars] ([dec])

|

This error syslog is generated when admin-tech can not be published to SD-WAN Manager over over HTTP channel. This can be due to degration in the network or control connectivity loss

|

cedge-admintech

|

Retry generating admin-tech

|

ADMINTECH-5-PUBLISH_SUCCESS

|

5-Notice

|

Admin-tech bundle [chars] successfully uploaded to Cisco SD-WAN Manager

|

This notice syslog is generated when admin-tech is successfully uploaded to SD-WAN Manager after the generation is complete

|

cedge-admintech

|

No action is required

|

AFC_SCHED-1-AFC_HTTPCON_HEALTHCHECK_FAILURE

|

1-Alert

|

AFC Healthcheck failed with HTTP connection error: [chars].

|

AFC Healthcheck failed due to HTTPCON error

|

afc

|

LOG_STD_NO_ACTION

|

AFC_SCHED-1-AFC_HTTP_HEALTHCHECK_FAILURE

|

1-Alert

|

AFC Healthcheck failed with HTTP status code [dec].

|

AFC Healthcheck failed due to HTTP error

|

afc

|

LOG_STD_NO_ACTION

|

AFC_SCHED-1-AFC_PROVIDER_HEALTHCHECK_FAILURE

|

1-Alert

|

AFC Healthcheck failed : [chars].

|

AFC Healthcheck failed due to provider error

|

afc

|

LOG_STD_NO_ACTION

|

AFC_SCHED-3-AFC_CLOUDM_HEALTHCHECK_FAILURE

|

3-Error

|

AFC Healthcheck failed, can't communicate with cloud services because [chars].

|

AFC Healthcheck failed due cloudm communication failure

|

afc

|

LOG_STD_NO_ACTION

|

AFC_WNCD-1-AFC_CONDITIONS_NOT_MET

|

1-Alert

|

Some geolocation information is missing for AP with Radio MAC [chars] to use AFC:[chars]

|

Some conditions are preventing the AP from using AFC

|

afc

|

LOG_STD_NO_ACTION

|

AFC_WNCD-4-AFC_GEOLOCATION_HIGH_UNCERTAINTY

|

4-Warning

|

Current location uncertainty for AP [chars] is high ([dec] meters).

|

Geoloocation uncertainty for the AP is above 400m

|

afc

|

LOG_STD_NO_ACTION

|

AFC_WNCD-6-AFC_WNCD_INFO

|

6-Information

|

Info Level - [chars]

|

General AFC WNCD Lib info message

|

ewlc-spwifi

|

LOG_STD_ACTION

|

APMGR_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_GTK_UNABLE_TO_UPDATE_BROADCAST_KEYS_TO_AP

|

3-Error

|

User ID: [chars] - Unable to update broadcast keys to AP

|

Unable to update broadcast keys to AP

|

ewlc-client

|

LOG_STD_ACTION

|

APMGR_AUDIT_MESSAGE-6-FIPS_AUDIT_FCS_COP_1_DataEncryption

|

6-Information

|

AP [chars] User ID: [chars] [chars] [chars] [chars] [chars]

|

TLV_AP_CC_AUDIT_PAYLOAD parameters

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_AWIPS_SYSLOG-6-APMGR_AWIPS_MESSAGE

|

6-Information

|

AWIPS alarm:[chars] ([dec])

|

AWIPS alarm detected

|

ewlc-awips

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-2-BSSID_CLEANUP_TIMEOUT

|

2-Critical

|

BSSID cleanup timeout, [chars]

|

BSSID cleanup could not be completed. This may result in failure to push configuration updates to Access Points. Make a note of any recent changes made to the network or the device configuration which may have triggered this and proceed to the suggested action.

|

ewlc-ap

|

Copy the error message exactly as it appears on the console or in the system log. Open a case with the Technical Assistance Center via the Internet http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information. It is suggested to collect archive traces and live process core to analyse the error.

|

APMGR_TRACE_MESSAGE-2-WLAN_CRIT_ERR

|

2-Critical

|

WLAN Error : [chars]

|

Critical issue seen with WLAN config. Make a note of any recent changes made to the network or the device configuration which may have triggered this and proceed to the suggested action.

|

ewlc-ap

|

Copy the error message exactly as it appears on the console or in the system log. Open a case with the Technical Assistance Center via the Internet http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information. It is suggested to collect archive traces and live process core to analyse the error.

|

APMGR_TRACE_MESSAGE-2-WLAN_CRIT_INFO

|

2-Critical

|

CRITICAL, [chars]

|

General Wireless LAN Controller critical message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-2-WLC_APMGR_CRIT_MSG

|

2-Critical

|

CRITICAL, [chars]

|

General Wireless LAN Controller warning message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-AP_NTP_SYNC

|

3-Error

|

AP [chars] MAC [chars], NTP sync has failed. Reason: [chars]

|

The Ap failed to sync with the NTP server

|

ewlc-ap

|

Verify the IP address of the NTP server and the authentication credentials.

|

APMGR_TRACE_MESSAGE-3-AP_RADIO_STUCK_ALARM

|

3-Error

|

Radio Stats Monitoring: [chars]

|

Radio stats monitoring and radio stuck alarm

|

ewlc-ap

|

No action required

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_ANTENNA_SET_ERROR

|

3-Error

|

Antenna set error: [chars]

|

Antenna id enable/disable operation has resulted in error. please follow error message for details

|

ewlc-rrm

|

Please follow error message string and take corrective action

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_AP_REG_DOMAIN_MISMATCH

|

3-Error

|

Error: Cannot set country code [chars] for AP MAC:[chars],Regulatory domain check failed

|

Regulatory domain of all radio slots of the AP does not match with the country code

|

ewlc-rrm

|

In most cases, the problem can be corrected by checking regulatory domain supported by Access Point (AP). Radios within APs are assigned to a specific regulatory domain as a part of factory setting. Configuring a country code ensures that each radio's broadcast frequency bands, channels and transmit power levels are compliant with country-specific regulations. Please ensure that user configured country code is compliant with country code setting in AP.

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_UNSUPPORTED_COUNTRY

|

3-Error

|

Regulatory domain error while setting country code for AP MAC:[chars], country code [chars] is not configured on WLC

|

Specified country code is not present in the configured country code list

|

ewlc-rrm

|

Validate the country code configuration on the Controller and add the country code to the configured country code list if it is not already present. Please refer to the configuration guide to configure country code. If you still require contact your Cisco technical support representative and provide the information you have gathered.

|

APMGR_TRACE_MESSAGE-3-EWLC_GEN_CHAN_ERR

|

3-Error

|

Error in [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EWLC_RRM_ERROR

|

3-Error

|

event change: [chars]

|

General Wireless LAN Controller RRM error message

|

ewlc-rrm

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EWLC_RRM_QUERY_ERR

|

3-Error

|

Error in [chars]

|

Trying to query information related to AP with invalid slot ID.

|

ewlc-rrm

|

Please report the error to technical support representative.

|

APMGR_TRACE_MESSAGE-3-EWLC_WLAN_ETA_MSG

|

3-Error

|

et-analytics config validation Error: [chars]

|

Global and Wireless et-analytics config dependency error

|

ewlc-ap

|

No action required

|

APMGR_TRACE_MESSAGE-3-EWLC_WLAN_MPSK_MSG

|

3-Error

|

MPSK config validation Error: [chars]

|

MPSK and Central auth dependency error

|

ewlc-ap

|

No action required

|

APMGR_TRACE_MESSAGE-3-EWLC_WLAN_MPSK_PSK_MSG

|

3-Error

|

MPSK config validation Error: [chars]

|

MPSK and PSK dependency error

|

ewlc-ap

|

No action required

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_INVALID_SLOT

|

3-Error

|

Executed exec-cli is not applicable for AP: [chars], number of slots: [dec], while cli executed for slot: [dec].

|

The executed EXEC CLI is not applicable for this AP, because the limitation number of slots

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_NOT_5G_DUAL_RADIO_AP

|

3-Error

|

Executed exec-cli is not applicable for AP: [chars] because AP does not support dual 5ghz radio.

|

The executed EXEC CLI is not applicable for this AP, because AP does not support dual 5ghz radio

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_NOT_MASTER_RADIO

|

3-Error

|

Executed exec-cli is applicable for only master radio for AP : [chars]

|

The executed EXEC CLI is applicable only for master radio

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_TX_POWER

|

3-Error

|

Tx Power Config Notification: Radio Role is AUTO. So, Tx power change is not allowed for AP [chars] on slot [dec].

|

Tx Power configuration is not allowed.

|

ewlc-rrm

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_AP_AUDIT_REPORT_ERR

|

3-Error

|

Error in [chars]

|

AP Audit Report Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_AP_CONFIG_CHECKER_ERR

|

3-Error

|

error received from AP [chars]

|

Error on AP while applying configuration updates from controller.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_24G_DCA_CHANNEL_LIST_EMPTY

|

3-Error

|

The DCA Channel list is empty for 24ghz rf profile [chars]

|

DCA Channel list for 24ghz radio is empty, it affects Channel Assignment to AP

|

ewlc-rrm

|

Please add channels to DCA List

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_5G_DCA_CHANNEL_LIST_EMPTY

|

3-Error

|

The DCA Channel list is empty for 5ghz rf profile [chars]

|

DCA Channel list for 5ghz radio is empty, it affects Channel Assignment to AP

|

ewlc-rrm

|

Please add channels to DCA List

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_6G_DCA_CHANNEL_LIST_EMPTY

|

3-Error

|

The DCA Channel list is empty for 6ghz rf profile [chars]

|

DCA Channel list for 6ghz radio is empty, it affects Channel Assignment to AP

|

ewlc-rrm

|

Please add channels to DCA List

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_CRIT_ERR

|

3-Error

|

AP Join/Disjoin Error: [chars]

|

AP Join/Disjoin Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_AP_LOG_MSG

|

3-Error

|

AP Remote Log: [chars]

|

AP Remote logging

|

ewlc-ap

|

No action required

|

APMGR_TRACE_MESSAGE-3-WLC_AP_PACKET_CAPTURE_ERR

|

3-Error

|

Error in [chars]

|

AP packet capture Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_EXEC_MSG

|

3-Error

|

%% Error: [chars]

|

Improper arguments or config

|

ewlc-ap

|

Arguments to be changed

|

APMGR_TRACE_MESSAGE-3-WLC_GEN_ERR

|

3-Error

|

Error in [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_MDNS_AP_ERROR_MSG

|

3-Error

|

Error mDNS AP : [chars]

|

Error Message related to mDNS AP

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_UNSUPPORTED_AP_MODE_ERR

|

3-Error

|

Unsupported AP mode. [chars]

|

vWLC ultra-low WLCs do not support Local Mode APs. This error will be logged whenever an AP tries to join in Local Mode on a vWLC ultra-low WLC.

|

ewlc-ap

|

Fix the configuration to allow AP to join in Flexconnect Mode.

|

APMGR_TRACE_MESSAGE-4-AP_CPU_ALARM

|

4-Warning

|

AP [chars], MAC [chars], CPU=[dec]%%, alarm state: [dec]

|

An alarm was triggered for AP CPU measurements

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-AP_GNSS_USB_DISCONNECTED

|

4-Warning

|

AP [chars], GNSS USB Module has been removed. This might impact location availabilty and derivation for nearby APs

|

GNSS USB module disconnected from AP

|

ewlc-afc-rrm

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-AP_MEM_ALARM

|

4-Warning

|

AP [chars], MAC [chars], Memory=[dec]%%, alarm state: [dec]

|

An alarm was triggered for AP Memory measurements

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-AP_MERAKI_CONVERSION_FAILURE

|

4-Warning

|

AP [chars], MAC [chars], Meraki serial number: [chars], Meraki persona change result: Failed. Reason: [chars]

|

Conversion to Meraki AP validation result

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-EASYPSK_UNSUPPORTED_AP_MODE

|

4-Warning

|

Unsupported AP mode for Easy-PSK WLAN [dec] on AP [chars], MAC [chars]. Easy-PSK only supported in local mode.

|

Easy-PSK WLAN configured on AP not in local mode. WLAN will not be pushed to the AP.

|

ewlc-spwifi

|

Fix the configuration to move AP in local mode.

|

APMGR_TRACE_MESSAGE-4-WLC_APMGR_WARNING_MSG

|

4-Warning

|

Warning, [chars]

|

General Wireless LAN Controller warning message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-WLC_CONFIG_CHECKER_WARNING

|

4-Warning

|

config check: [chars]

|

Warning message related to config checker

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-WLC_MDNS_AP_WARNING_MSG

|

4-Warning

|

Warning mDNS AP : [chars]

|

Warning message related to mDNS AP

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-5-AP_AFC_BELOW_TX_MIN

|

5-Notice

|

AP [chars], 6GHZ radio operating below tx min due to afc restriction

|

6GHZ radio operating below rf profile configured tx min due to afc restriction

|

ewlc-afc-rrm

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-5-AP_AFC_IMMINENT_FLAG_SET

|

5-Notice

|

AP [chars], 6GHZ radio AFC response is about to expire on AP

|

6GHZ AFC expiry imminent flag set

|

ewlc-afc-rrm

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-5-AP_COUNTRY_CODE

|

5-Notice

|

AP Name [chars] Mac: [chars] Model [chars] Type [chars] : [chars]

|

Resolved country code

|

ewlc-ap

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-5-AP_EXEC_CLI

|

5-Notice

|

Exec CLI : [chars]

|

Exec cli information or output

|

ewlc-ap

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-5-EWLC_APMGR_NOTICE

|

5-Notice

|

event change: [chars]

|

General Wireless LAN Controller Notice message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-5-WLC_AP_PUBLIC_CLOUD_ERR

|

5-Notice

|

Unsupported AP mode. [chars]

|

Public cloud WLCs do not support Local Mode in AP. This error will be logged whenever an AP tries to join in Local Mode in a Public Cloud WLC.

|

ewlc-ap

|

Fix the configuration to allow AP to join in Flexconnect Mode.

|

APMGR_TRACE_MESSAGE-6-AP_MERAKI_CONVERSION_SUCCESS

|

6-Information

|

AP [chars], MAC [chars], Meraki serial number: [chars], Meraki persona change result: [chars]

|

Conversion to Meraki AP validation result

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-6-CHAN_ZERO_DETECTED

|

6-Information

|

AP: [chars] reported channel 0 on slot [dec]

|

AP has reported Channel 0 on one of the radio slots. This generally happens when the configurations on the AP are set to factory default. WLC recovers this by rebooting the AP. Unless the message repeatedly appears, it does not require any action.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-6-CLIENT_DEBUG_BUNDLE_INFO

|

6-Information

|

Client debug bundle [chars]

|

General Wireless LAN Controller Client debug bundle info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-6-EWC_APMGR_OLD_VERSION

|

6-Information

|

AP Event: [chars] Please upgrade AP to 8.10 or 16.12 or higher before joining a EWC network

|

Please upgrade 11AX AP to 8.10 or 16.12 so it can join EWC network

|

ewcap-image

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-6-EWC_APMGR_POLL_CCO_SUCCESS

|

6-Information

|

CCO polling for software version completed successfully

|

The action of polling CCO for LATEST and SUGGESTED software version has completed successfully

|

ewcap-image

|

LOG_STD_NO_ACTION

|

APMGR_TRACE_MESSAGE-6-WLC_APMGR_INFO

|

6-Information

|

Info : - [chars]

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-6-WLC_AP_JOIN

|

6-Information

|

AP Join Info : [chars]

|

AP Join/Disjoin Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APP_AGENT-1-APP_AGENT_FAILURE

|

1-Alert

|

App Agent Error condition : [chars].

|

App Agent Error condition

|

ewlc-iot-gw

|

LOG_STD_NO_ACTION

|

APP_AGENT-6-APP_AGENT_CHANGE_STATE_SUCCESS

|

6-Information

|

App Agent : [chars].

|

App Agent Success case when changing the state during workflow

|

ewlc-iot-gw

|

LOG_STD_NO_ACTION

|

AP_POWER_PROFILE_TRACE_MESSAGE-3-WLC_GEN_ERR

|

3-Error

|

Error in [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

AUTHZ_CLI_MESSAGE-3-AUTHZ_ALLOW_LIST_FILE_PROCESS_ERR

|

3-Error

|

Error : [chars]

|

Error in Authz Allow list file processing

|

ewlc-wips

|

LOG_STD_ACTION

|

AUTHZ_CLI_MESSAGE-4-AUTHZ_ALLOW_LIST_FILE_PROCESS_WARN

|

4-Warning

|

Warning: [chars]

|

Authz allow-list file processing warning message

|

ewlc-wips

|

LOG_STD_ACTION

|

AUTHZ_CLI_MESSAGE-4-AUTHZ_ALLOW_LIST_MAX_ENTRIES_WARN

|

4-Warning

|

Warning: [chars]

|

Authz allow-list maximum entries warning message

|

ewlc-wips

|

LOG_STD_ACTION

|

AUTHZ_CLI_MESSAGE-5-AUTHZ_ALLOW_LIST_FILE_PROCESS_NOTICE

|

5-Notice

|

Notice : [chars]

|

Authz Allow list file processing notice message

|

ewlc-wips

|

LOG_STD_NO_ACTION

|

AUTHZ_SYSLOG-6-AUTHZ_AP_DETECTED

|

6-Information

|

Detected [chars] by AP: [chars], on Slot: [dec], Band: [dec], Channel: [dec] with RSSI: [dec] dBm, SNR: [dec] dB, Beacon interval: [dec] ms.

|

A new Authz specific action has been taken.

|

ewlc-wips

|

LOG_STD_NO_ACTION

|

AUTHZ_SYSLOG-6-AUTHZ_CLIENT_DETECTED

|

6-Information

|

Detected [chars] by AP: [chars], on Slot: [dec], Band: [dec], Channel: [dec] with RSSI: [dec] dbm & SNR: [dec] dB.

|

A new Authz specific action has been taken.

|

ewlc-wips

|

LOG_STD_NO_ACTION

|

AUTHZ_SYSLOG-6-AUTHZ_UNCONNECTED_CLIENT_DETECTED

|

6-Information

|

[chars], with RSSI: [dec] dBm & SNR: [dec] dB.

|

A new Authz specific action has been taken.

|

ewlc-wips

|

LOG_STD_NO_ACTION

|

AUTO_FPD-3-FRU_HWPRG_UPG_ERR

|

3-Error

|

Error reason:[chars]

|

Some error occurred during auto upgrade

|

iosxe-binos-utils

|

Retry upgrade

|

AUTO_FPD-3-FRU_HWPRG_UPG_FAILED

|

3-Error

|

[chars] in slot [chars] failed to program. error: [chars]

|

The hw-programmable was upgraded failed

|

iosxe-binos-utils

|

Retry upgrade

|

AUTO_FPD-5-FRU_HWPRG_UPG_START

|

5-Notice

|

[chars] in slot [chars] are upgrading, please don't reload or power-cycle this card.

|

The hw-programmable firmware is upgrading

|

iosxe-binos-utils

|

No action is required. This is informational message

|

AUTO_FPD-5-FRU_HWPRG_UPG_SUCCESS

|

5-Notice

|

[chars] in slot [chars] are successfully programmed.

|

The hw-programmable was upgraded succesfully

|

iosxe-binos-utils

|

No action is required. This is informational message

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_COM_BUNDLED

|

3-Error

|

Switch [dec] running incompatible bundled software has been added to the stack. Switch [dec] must be running compatible bundled software in order to join the stack.

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with compatible software.

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_FAILED_PLATFORM

|

3-Error

|

Failed to determine platform hardware type of switch [dec]

|

Somehow the platform type could not determined.

|

iosxe-binos-utils

|

Add an action

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_MODE_UNKNOWN

|

3-Error

|

Switch [dec] has been added to the stack. Failed to initiate auto advise for switch [dec] because switch [dec] is not running installed or bundled software

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with compatible software.

|

AUTO_UPGRADE-3-AUTO_CONF_EXEC

|

3-Error

|

Auto upgrade is enabled by config. Please disable auto upgrade configuration to execute auto upgrade manually using exec CLI.

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_COPY

|

3-Error

|

Failed to copy upgrade packages from [chars] [dec] to [chars] [dec]/R[dec].

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_DISK

|

3-Error

|

[chars] [dec]/[dec] doesn't have enough free disk space to perform auto upgrade. A minimum of [dec] KB of free disk space is required Initiating the auto-delete of the old images on joining member/FRU. (Default is oldest image in configuration mode)

|

There might be older files because of which there is not enough memory.

|

iosxe-binos-utils

|

Clean up disk space in the remote switch.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_EXPAND

|

3-Error

|

Failed to install the running software on switch [dec]

|

TODO: add an explanation.

|

iosxe-binos-utils

|

No action required.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_MEM

|

3-Error

|

[chars] [dec] doesn't have enough free memory to perform auto upgrade. A minimum of [dec] KB of free memory is required

|

There might be older files because of which there is not enough memory.

|

iosxe-binos-utils

|

Clean up disk space in the remote switch.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_PLATFORM

|

3-Error

|

Failed to determine platform hardware type of [chars] [dec]/R[dec]

|

Somehow the platform type could not determined.

|

iosxe-binos-utils

|

Add an action

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_STATE

|

3-Error

|

A previous provisioning action is pending reboot. Please reboot the [chars] [dec].

|

The user has run an operation that requires a reboot to take action.

|

iosxe-binos-utils

|

Reload the switch

|

AUTO_UPGRADE-3-AUTO_UPGRADE_INTERNAL_ERROR

|

3-Error

|

Local chassis/RP number did not publish yet

|

Somehow the chassis/FRU number is missing.

|

iosxe-binos-utils

|

Try to do it again.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_MODE_UNKNOWN

|

3-Error

|

Switch [dec] has been added to the stack. Failed to initiate auto upgrade for switch [dec] because switch [dec] is not running installed or bundled software

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with compatible software.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOTHING_TO_CLEAN

|

3-Error

|

Couldn't find enough old install images on incompatible standby/member for deletion. Please manually free up [dec] MB space on incompatible standby/member and try again using 'install autoupgrade'.

|

If there is no old images are found on joining standby/member's boot directory

|

iosxe-binos-utils

|

User will have to manually delete old files using IOS delete command

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOTHING_TO_UPGRADE

|

3-Error

|

No incompatible standby/member is found, nothing to auto-upgrade.

|

Exec autoupgrade scenario when there is no incompatible member in stack.

|

iosxe-binos-utils

|

No action is required from the user

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOT_SUPPORTED

|

3-Error

|

The system is not running installed software. Auto upgrade for [chars] [dec]/R[dec] cannot be initiated

|

A system with incompatible software has been detected in the stack. The auto upgrade functionality cannot be initiated because the stack/HA system is not running installed software. The user must manually upgrade the incompatible switch/FRU.

|

iosxe-binos-utils

|

Perform the one shot cli to convert system is install mode. Boot the system from the boot directory (bootflash/harddisk) using 'boot bootflash:packages.conf'

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NO_DOWNGRADE

|

3-Error

|

Skip auto-upgrade on chassis [dec]. The Active chassis's software version [chars] is lower than this chassis's minimum software version requirement [chars].

|

Skip auto-downgrade scenario when the active switch does not fulfill the minimum software release version requirment. The active switch is running an image lower than the remote chassis's minimum software version.

|

iosxe-binos-utils

|

Upgrade the stack to a higher release version or remove the switch from the stack.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_PLATMISMATCH

|

3-Error

|

No software was found to upgrade [chars] [dec]/R[dec]

|

Happens because of incompatible switches. For example, ngwc and non-ngwc ones are incompatible

|

iosxe-binos-utils

|

Plugin compatible switches for autoupgrade to run.

|

AUTO_UPGRADE-3-AUTO_UPGRADE_ROMMON_NOT_UPDATED

|

3-Error

|

Unable to confirm boot config on [chars] [dec]/R[dec], assuming it is set as [chars].

|

TODO: add an explanation.

|

iosxe-binos-utils

|

NO action is required.

|

AUTO_UPGRADE-3-SMU_SYNC_FAILED

|

3-Error

|

SMU upgrade failed on switch [dec]. Auto upgrade of image will pass with out syncing SMUs on this switch. SMUs will be synced at boot time of the switch [dec]

|

SMU sync failed because of some reason.

|

iosxe-p-smu

|

No action required, SMU sync will be tried in next reload.

|

AUTO_UPGRADE-3-SMU_UPGRADE_FAILED_DISK

|

3-Error

|

Switch [dec] doesn't have enough free disk space to sync SMU. A minimum of [dec] KB of free disk space is required. Auto upgrade will pass with out syncing SMUs on this switch

|

There might be older files because of which there is not enough memory.

|

iosxe-p-smu

|

Clean up disk space in the remote switch.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_BUNDLED

|

5-Notice

|

switch [dec] running installed software has been added to the stack. Switch [dec] must be running bundled software in order to join the stack.

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with compatible software.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_CONV

|

5-Notice

|

[chars] [dec] running bundled software has been added to the stack that is running installed software. The 'install autoupgrade' command can be used to convert [chars] [dec] to the installed running mode by installing its running software.

|

No explanation required.

|

iosxe-binos-utils

|

No specific action required.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_FOUND

|

5-Notice

|

Found donor switch [dec] to auto upgrade switch [dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_INITIATED

|

5-Notice

|

Auto advise initiated for [chars] [dec].

|

A system with incompatible software has been detected in the stack. The stack will now determine whether or not software is available to be copied to the incompatible system, and if so, advise the user how to copy it. Otherwise, the system will merely let the user know that the software on the stack needs to be updated.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_MSG

|

5-Notice

|

[chars] [dec]/R[dec] with incompatible software has been added to the system/stack. all system/stack members were scanned and it has been determined that the 'install autoupgrade' command can be used to install compatible software on [chars] [dec]/R[dec].

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_SEARCH

|

5-Notice

|

Searching stack for software to upgrade [chars] [dec]/R[dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_START

|

5-Notice

|

Upgrading [chars] [dec] with software from [chars] [dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_CONV

|

5-Notice

|

Converting [chars] [dec] to installed mode by installing its running software.

|

This needs to be converted as part of the auto upgrade.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_FINISH

|

5-Notice

|

Finished installing software on [chars] [dec]/R[dec].

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-5-AUTO_UPGRADE_FOUND

|

5-Notice

|

Found donor [chars] [dec] to auto upgrade [chars] [dec]/R[dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_INITIATED

|

5-Notice

|

Auto upgrade initiated for [chars] [dec]/R[dec].

|

A system with incompatible software has been detected in the stack. The stack will first attempt to download software from a previously-configured location, and install it to make the system compatible. If this is not successful, the stack will then determine whether running software on another stack member is available to be copied to the incompatible system, and whether or not it is appropriate to copy the software automatically

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_INSTALLED

|

5-Notice

|

Finished installing the running software on [chars] [dec].

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-5-AUTO_UPGRADE_RELOAD

|

5-Notice

|

Reloading [chars] [dec] to complete the auto upgrade.

|

Part of autoupgrade

|

iosxe-binos-utils

|

Just wait until the reload completes.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_RELOAD_INSTALLED

|

5-Notice

|

Reloading [chars] [dec] to boot in installed mode.

|

TODO: add an explanation.

|

iosxe-binos-utils

|

TODO: add an action

|

AUTO_UPGRADE-5-AUTO_UPGRADE_SEARCH

|

5-Notice

|

Searching stack for software to upgrade [chars] [dec]/R[dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_START

|

5-Notice

|

Upgrading [chars] [dec]/R[dec] with software from [chars] [dec].

|

Just an init message.

|

iosxe-binos-utils

|

No action is required.

|

AUTO_UPGRADE-5-AUTO_UPGRADE_START_CHECK

|

5-Notice

|

Auto upgrade start checking for incompatible switches.

|

Part of autoupgrade

|

iosxe-binos-utils

|

NO action is required.

|

AUTO_UPGRADE-5-SMU_RB_SYNC_FAILED

|

5-Notice

|

SMU rollback sync failed on [chars]. Rollback operations may be affeced

|

SMU rollback sync failed on some reason. Most probable causes are SMUs are not present on the media or the media is full.

|

iosxe-p-smu

|

Bring back the SMUs deleted and check whether there is enough space in remote member/SMUs

|

AUTO_UPGRADE_MODULAR-3-AUTO_ERR_SMU_SYNC_FAILED

|

3-Error

|

Failed to sync SMUs to standby. Make sure that SMU files are present on active and there is space enough to copy SMUs on standby.

|

SMU sync failed. Most probable cause are the smu files may have been removed from the active switch using IOS/linux commands. Another reason is there is no space enough to copy the files to the standby

|

iosxe-p-smu

|

If the files are removed from the active bring it back to same location. Make sure there is enough space to copy the files on the standby

|

AUTO_UPGRADE_MODULAR-3-AUTO_NOTICE_RUN_CORRECTION_FAILED

|

3-Error

|

Failed to correct the SMU mismatch between the running version on active and standby. Pls abort the smu installation using 'install abort'

|

The system tried to recover from the missmatch, but failed. Engineer intervention is required

|

iosxe-p-smu

|

Get the 'show install log' and the btrace logs from active and standby

|

AUTO_UPGRADE_MODULAR-5-AUTO_ADVISE_SW_MISSMATCH

|

5-Notice

|

Active and standby are running differnt versions, SMUs will not be synced.

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with same software.

|

AUTO_UPGRADE_MODULAR-5-AUTO_NOTICE_RUN_MISSMATCH_STBY_RELOAD

|

5-Notice

|

Missmatch between running version of SMUs. Trying to recover. Standby will reload

|

There is a missmatch on the running version. This will happen when the standby reloads after activate/deactivate and before commit. The machine will try to correct it. One reload is required for correcting the chanages.

|

iosxe-binos-utils

|

No action required.

|

AUTO_UPGRADE_MODULAR-5-AUTO_NOTICE_STBY_RELOAD

|

5-Notice

|

Installing SMUs on standby. Standby will reload

|

No explanation required.

|

iosxe-binos-utils

|

No action required.

|

AUTO_UPGRADE_MODULAR-5-SMU_AUTO_UPGRADE_INITIATING

|

5-Notice

|

Initiating SMU autoupgrade for [chars] [dec]/R[dec]

|

No explanation required.

|

iosxe-binos-utils

|

Boot the member with same software.

|

AVC_MESSAGE-3-EWLC_AVC_FNF_CLI_ERR

|

3-Error

|

CLI validation error: [chars]

|

General AVC FNF CLI validation error

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

BBU-0-CHASFS_OBJECT_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] not present.

|

A chassis filesystem object expected to be present is not. This could be due to a software defect or filesystem failure.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-CHASFS_PROPERTY_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly created.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-CHASFS_PROPERTY_GET

|

0-Emergency

|

Failed to read chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly read by the system.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-CHASFS_PROPERTY_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] property [chars] not present.

|

A chassis filesystem object property expected to be present is not. This could be due to a software defect or filesystem failure.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-CHASFS_PROPERTY_SET

|

0-Emergency

|

Failed to write chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property failed to write.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-SERVICES_INITIALIZATION

|

0-Emergency

|

Failed to initialize general application services because [chars]

|

The system failed to initialize application services.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-0-UIPEER_CREATE

|

0-Emergency

|

Failed to create user interface peer.

|

The system failed to create a user interface peer.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-3-BAD_CELL

|

3-Error

|

Bad battery cell detected in unit [dec]

|

Battery firmware detected a bad cell, which can't be recharged.

|

cabo-platform

|

Replace the bad battery unit.

|

BBU-3-CHASFS_PROPERTY_DESTROY

|

3-Error

|

Failed to destroy chassis filesystem property [chars]/[chars] because [chars]

|

A chassis filesystem property that should have been destroyed was not destroyed.

|

cabo-platform

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-3-CLI_ERROR

|

3-Error

|

[chars] command execution failed with err=[dec]

|

CLI execution failed

|

cabo-platform

|

No user action is required.

|

BBU-3-COMM_ERR

|

3-Error

|

Battery communication error: [chars]

|

Battery communication error.

|

cabo-platform

|

Collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-3-FW_UPGRADE_FAILED

|

3-Error

|

Firmware upgrade failed with error [dec]

|

Battery firmware upgrade failed.

|

cabo-platform

|

Check battery status.

|

BBU-3-HW_INIT_PH_ERR

|

3-Error

|

Hardware init phase error, [chars] init returned [dec]

|

Hardware failed to initialize.

|

cabo-platform

|

Collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-3-HW_RUNTIME_ERR

|

3-Error

|

Hardware runtime error, [chars] init returned [dec]

|

Hardware failed.

|

cabo-platform

|

Collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BBU-4-AC_TO_DC_TRANSITION

|

4-Warning

|

AC power is off, running on batteries.

|

Lost power from AC power line, system is powered by backup batteries.

|

cabo-platform

|

Check AC power line.

|

BBU-4-FW_UPGRADE_STARTED

|

4-Warning

|

Firmware upgrade to version [dec] started

|

Battery firmware upgrade started.

|

cabo-platform

|

No user action is required.

|

BBU-4-LOW_LEVEL

|

4-Warning

|

Battery charge running low ([dec]%%)

|

Battery charge is below low level threshold.

|

cabo-platform

|

Check AC power line.

|

BBU-4-STATUS_CHANGE

|

4-Warning

|

The [chars] parameter for BBU unit [dec] has changed

|

Status change of BBU parameters

|

cabo-platform

|

No user action is required.

|

BBU-5-BBU_EVT_LOG

|

5-Notice

|

Battery Event Log - [chars]:[chars] \n

|

BBU Event Log Data.

|

cabo-platform

|

No user action is required.

|

BBU-5-CELL_RECOVERED

|

5-Notice

|

Battery cell in unit [dec] recovered

|

A battery cell, which was previously detected to be bad, has now recovered.

|

cabo-platform

|

No user action is required.

|

BBU-5-CLI_OK

|

5-Notice

|

Command [chars]

|

CLI execution successful.

|

cabo-platform

|

No user action is required.

|

BBU-5-DC_TO_AC_TRANSITION

|

5-Notice

|

AC power is back on, running on power line

|

AC power is restored, system is powered by AC power line

|

cabo-platform

|

No user action is required.

|

BBU-5-FW_UPGRADE_FINISHED

|

5-Notice

|

Firmware upgrade finished successfully

|

Battery firmware upgrade finished.

|

cabo-platform

|

No user action is required.

|

BBU-5-HW_HOTPLUG

|

5-Notice

|

Battery detected, started initialization

|

Battery hotplugged in the system, Started probing and initialization.

|

cabo-platform

|

No user action is required.

|

BBU-5-NORMAL_LEVEL

|

5-Notice

|

Battery charge reached normal level ([dec]%%)

|

Battery charge is above low level threshold.

|

cabo-platform

|

No user action is required.

|

BBU-7-FSM_TRANSITION

|

7-Debug

|

FSM transition ([dec], [dec]) -> [dec]

|

FSM transition (old_state, event) -> new state

|

cabo-platform

|

No user action is required.

|

BCRDU-3-PATCH_ACTIVATE_FAIL_MESSAGE

|

3-Error

|

Failed to activate patch. The patch name is [chars] and the reason is: [chars]

|

During system reload, all committed patches will be automatically activated.For some reason, a patch activation fails.

|

iosxe-binos-utils

|

Check [bcrdu] ERR entries in the log files for message reporting problems.

|

BCRPGC-3-REFERENCE_STUBBED

|

3-Error

|

Stubbed [chars] is referenced

|

Stubbed function/variable is referenced.

|

iosxe-binos-utils

|

File a DDTS and attach the backtrace

|

BCRPGC-3-USWAP_ERROR

|

3-Error

|

uswap error - no space on [chars]

|

Path for USWAP files.

|

iosxe-binos-utils

|

If this error is seen, it is recommended to clean up the flash usage. If more assistance is required, file a DDTS, attach the backtrace and btrace

|

BFDMGR-5-BFD_STATE_CHANGE

|

5-Notice

|

BFD tunnel ([chars]:[dec] => [chars]:[dec], [chars]) state changed to [chars], Local-TLOC: [chars]/[chars], Remote-TLOC: [chars]/[chars], reason for state change: [chars]

|

This syslog is generated when a BFD tunnel state changes

|

cedge-forwarding

|

No action is required

|

BFDMGR-6-BFD_SLA_CHANGE

|

6-Information

|

BFD tunnel ([chars]:[dec] => [chars]:[dec], [chars]) SLA changed from [chars] to [chars], Local-TLOC: [chars]/[chars], Remote-TLOC: [chars]/[chars] PFR stats: [chars]

|

This syslog is generated whenever SLA of a BFD tunnel running on top of specific TLOC changes

|

cedge-forwarding

|

No action is required

|

BINOS_LOGIN-3-AUTHERR

|

3-Error

|

The authentication process failed, [chars]

|

This error occurs when there is an error in the system that prevents the user from being successfully authenticated

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-NOTROOT

|

3-Error

|

login attempted to run without proper credentials.

|

login can not be run without proper credentials.

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-NOTTY

|

3-Error

|

login attempted but stdin is not a tty

|

login can not be run without stdin set to tty

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-PAMERR

|

3-Error

|

PAM error [chars] encountered.

|

The system encountered a PAM error.

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-PWNOENT

|

3-Error

|

No entry for user [chars] in passwd file

|

The username/password authenticated correctly, but the user's environment could not be established because the user's environment data is missing.

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-6-PAMAUTHDENY

|

6-Information

|

User was not authenticated

|

User was not authenticated

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-6-PAMMAXTRIES

|

6-Information

|

Maximum number of retries exceeded.

|

The user tried and failed too many times to login.

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BIPC-3-BIPC_PERFORMANCE

|

3-Error

|

buffer size request [dec] failed

|

An internal buffer allocation has failed.

|

iosxe-binos-utils

|

No action is required. If the problem persists, or router performance is noticeably degraded, contact Cisco technical support. Copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

BIPCMGR-3-INVALID_TDL_ERROR_ON_MARSHAL

|

3-Error

|

TDL epoch error on marshal [dec] unexpected: [chars]

|

The bipc manager has attempt to marshal a message to be sent. The tdl library has generated an error on marshal that is unexpected. The message was not sent.

|

iosxe-binos-utils

|

This is unexpected. Report this to Cisco TAC

|

BLACKBIRD_LIB-5-BB_INT_DETECTED

|

5-Notice

|

[chars] non-maskable interrupt detected

|

NMI, SEU or PCIe link down interrupt is detected

|

cbr-platform-infra

|

LOG_STD_RECUR_ACTION

|

BOOT-0-APP_STARTFAILCRIT

|

0-Emergency

|

Failed to launch a critical process [chars]

|

A process important to the chassis has failed.

|

iosxe-binos-utils

|

Note the time of the message and investigate the error message logs to learn more about the problem. If the problem persists or cannot be resolved, copy the error message and the output of show platform software tech-support into a plaintext file and contact Cisco technical support.

|

BOOT-0-BOOT_BADDIMM

|

0-Emergency

|

WARNING: This memory configuration: [chars] is not supported on this platform!

|

This memory configuration isn't supported on this platform.

|

iosxe-binos-utils

|

Change memory configuration to a supported one.

|

BOOT-0-BOOT_COMPLETE_FAIL

|

0-Emergency

|

Critical boot tasks failed: [chars]

|

The system has encountered a critical failure preventing successful boot.

|

iosxe-binos-utils

|

Note the time of the error message and system logs for additional information on the problem. If you are unable to resolve this problem, copy the error message and the output of show platform software tech-support into a plaintext file and contact Cisco technical support.

|

BOOT-0-BOOT_NOSPACE

|

0-Emergency

|

WARNING: No space on bootflash [chars] for packages, using system memory! Delete files from bootflash to free memory and reload the system; otherwise, system behavior will be unpredictable due to high memory utilization.

|

Failed to boot system from bootflash. Image is booting from system memory! Delete files from bootflash to free memory and reload the system; otherwise, system behavior will be unpredictable due to high memory utilization.

|

iosxe-binos-utils

|

Delete files from bootflash to free memory and reload the system.

|

BOOT-0-BOOT_VERITY_CORRUPT

|

0-Emergency

|

Verity device [chars] is corrupted. Reloading FRU.

|

The integrity check of the verity mapped device has failed.

|

iosxe-binos-utils

|

Check image integrity.

|

BOOT-0-DRV_INITFAIL

|

0-Emergency

|

[chars] driver failed to initialize properly

|

A kernel driver that is critical to the functioning of the system failed to initialialize properly.

|

iosxe-binos-utils

|

Note the time of the error message and check the kernel error logs for additional information on the problem. If you are unable to resolve this problem, copy the error message and the output of show platform software tech-support into a plaintext file and contact Cisco technical support.

|

BOOT-0-DRV_LOADFAIL

|

0-Emergency

|

Failed to load driver [chars] ( [chars] )

|

A kernel driver that was critical to the functioning of the system failed to load.

|

iosxe-binos-utils

|

Note the time of the error message and check the kernel error logs for additional information on the problem. If you are unable to resolve this problem, copy the error message and the output of show platform software tech-support into a plaintext file and contact Cisco technical support.

|

BOOT-3-APP_STARTFAIL

|

3-Error

|

Failed to launch process [chars]

|

A process that does not affect the forwarding of network traffic failed to start.

|

iosxe-binos-utils

|

If the failed process is not something that needs to be corrected, do not address this message. If the failed process needs to be addressed, install new software and reload the router.

|

BOOT-3-BOOTTIME_GET_ISSU_INFO_OF_REMOTE_CHASSIS_FAILED

|

3-Error

|

Failed to get ISSU information from remote chassis. Details: [chars]

|

Failed to get remote switch information for compatibility check. This could be for multiple underlying failures such as reachability of peer member lost or remote member not responding

|

iosxe-binos-utils

|

If standby is stuck retry with reloading standby. If standby does not comes up even after reloading attempts, try reloading the whole stack to recover.

|

BOOT-3-BOOTTIME_INCOMPATIBLE_SW_DETECTED

|

3-Error

|

Incompatible software detected. Details: [chars]

|

Incompatible software is detected on target fru/chassis.

|

iosxe-binos-utils

|

Upgrade manually or check auto-upgrade configuration.

|

BOOT-3-BOOTTIME_MISMATCH_RESTRICTED_STACK_SETUP_DETECTED

|

3-Error

|

Mismatch detected. Details: [chars]

|

Incompatible stacked setup detected on target fru/chassis.

|

iosxe-binos-utils

|

Switch with mismatch require to be reloaded

|

BOOT-3-BOOTTIME_SMU_MISSING_DETECTED

|

3-Error

|

SMU file [chars] missing and system impact will be unknown

|

SMU file not found during bootup.

|

iosxe-p-smu

|

System will be running without the fix from the SMU

|

BOOT-3-BOOTTIME_SMU_RUN_CORRECTION_FAILED

|

3-Error

|

Failed to correct the SMU mismatch between the running version on active and [chars]. Pls abort the smu installation using 'install abort'

|

The system tried to recover from the missmatch, but failed. Engineer intervention is required

|

iosxe-p-smu

|

Get the 'show install log' and the btrace logs from active and standby

|

BOOT-3-BOOTTIME_SMU_SYNC_FAILED

|

3-Error

|

Failed to copy the SMUs to switch [chars]. Reload cancelled and switch will be declared incompatible

|

SMU sync failed on newly joined switch.

|

iosxe-p-smu

|

Switch with mismatch will be declared incompatible. Check the space on the remote switch. Check whether the file is present on active.

|

BOOT-3-COMP_SW_TREE_DIR_CREATION

|

3-Error

|

COMP_SW_TREE directory is being generated

|

If chasfs/issu directory is missing on active, this message is displayed and the directory and its contents are being regenerated

|

iosxe-binos-utils

|

No user action is necessary. This is an informative message.

|

BOOT-3-DUAL_BOOT_MEMORY

|

3-Error

|

Dual IOS boot indicated in ROMMON ([chars]), unavailable on [chars] RP

|

Running two IOS instances on the same RP is unavailable on route-processors with insufficient memory

|

iosxe-binos-utils

|

Unset the specified ROMMON variable or increase the memory on the route-processor.

|

BOOT-3-EXT_ISSU_CHK_FAILED

|

3-Error

|

Detected booting up of standby RP with image beyond the ISSU domain of active RP by the [chars] process. The standby RP is forced to reset.

|

If standby RP is booted up with an image which is beyond the ISSU software domain of the active RP's image, the functionality of active RP may be unpredictable. Hence the standbby is being reset.

|

iosxe-binos-utils

|

Remove the standby RP FRU from the chassis or boot it up with an image whose version is compatible with current running active RP.

|

BOOT-3-FLASH_READ_FAIL

|

3-Error

|

failed to get [chars] from flash

|

Property not populated.

|

iosxe-binos-utils

|

No user action is necessary. This is informative message.

|

BOOT-3-FSCK_FAILED

|

3-Error

|

filesystem on [chars] contains errors fsck couldn't resolve.

|

A device's file system consistency check failed & fsck utility was unable to repair it.

|

iosxe-binos-utils

|

If this occurs frequently, contact Cisco technical support representative.

|

BOOT-3-OPMODE_ERR

|

3-Error

|

Device-mode error : [chars]

|

The system has encountered a device-mode failure during boot.

|

iosxe-binos-utils

|

The device-mode booting err information captured with console logging For information, try show platform softwate device-mode CLI.

|

BOOT-3-PARTIAL_CORE_CLEANUP_FAILURE

|

3-Error

|

Partial core clean up failed for [chars]: [chars]

|

During RP boot, a failure occurred cleaning up incomplete core files.

|

iosxe-binos-utils

|

Please check the router file systems.

|

BOOT-3-SYSD_STARTFAIL

|

3-Error

|

Failed to launch boot task [chars] ( [chars] )

|

A boot task failed to start.

|

iosxe-binos-utils

|

If the failed boot task is not something that needs to be corrected, do not address this message. If the failed boot task needs to be addressed, install new software and reload the router.

|

BOOT-4-BOOT_CORRUPT

|

4-Warning

|

Boot Partition corrupted.

|

Boot Parition on the router is corrupted. Router booting from bootflash.

|

iosxe-binos-utils

|

Contact Cisco technical support.

|

BOOT-5-BOOTTIME_RB_SYNC_FAILED

|

5-Notice

|

Failed to sync the SMUs to switch [chars]. Install rollback operation may get affected.

|

Rollback point sync failed on newly joined switch.

|

iosxe-p-smu

|

Switch will not have the rollback points. Check the space on the remote switch.

|

BOOT-5-BOOTTIME_SMU_MISMATCH_DETECTED

|

5-Notice

|

SMU mismatch from active detected. SMUs will be copied and switch [chars] will be reloaded

|

SMU mismatch found on newly joined switch.

|

iosxe-p-smu

|

Switch with mismatch will be reloaded

|

BOOT-5-BOOTTIME_SMU_RUN_MISMATCH_DETECTED

|

5-Notice

|

Running SMU mismatch from active dectected. System will try to correct it, switch [chars] will be reloaded

|

Running version of SMU mismatch found on newly joined switch.

|

iosxe-p-smu

|

Stack will try to correct itself.

|

BOOT-5-BOOTTIME_SMU_TEMP_ACTIVE_DETECTED

|

5-Notice

|

SMU file [chars] active temporary... SMU commit is pending

|

SMU file is active temporary and 'install commit' needs to be run to make it permanent. Else reload without commit will deactive this SMU.

|

iosxe-p-smu

|

Execute 'install commit' before reload to make activate permanent.

|

BOOT-5-BOOTTIME_SMU_TEMP_DEACTIVE_DETECTED

|

5-Notice

|

SMU file [chars] deactive temporary... SMU commit is pending

|

SMU file is deactive temporary and 'install commit' needs to be run to make it permanent. Else reload without commit will active this SMU again.

|

iosxe-p-smu

|

Execute 'install commit' before reload to make deactivate permanent.

|

BOOT-5-OPMODE_LOG

|

5-Notice

|

Device-mode logging : [chars]

|

The device-mode booting information.:

|

iosxe-binos-utils

|

The device-mode booting information captured with console logging For information, try show platform softwate device-mode CLI.

|

BOOT-6-APP_START

|

6-Information

|

The process [chars] has started

|

The process has successful launched and begun executing.

|

iosxe-binos-utils

|

No user action is necessary. This message indicates the system is functioning normally and is provided for informational purposes only.

|

BOOT-6-DRV_LOAD

|

6-Information

|

Loaded driver [chars]

|

A kernel driver that was critical to the functioning of the system was successfully loaded.

|

iosxe-binos-utils

|

No user action is necessary. This message indicates the system is functioning normally and is provided for informational purposes only.

|

BOOT-6-PARTIAL_CORE_REMOVED

|

6-Information

|

Removed incomplete core file: [chars]

|

On boot of the RP, an incomplete core file was found and removed. Incomplete core files can happen for a variety or reasons, including the coincident failure of the active RP while a core file is being generated.

|

iosxe-binos-utils

|

No action required. This is not an error, it is an indication that the system is cleaning up a previous error.

|

BRELAY-3-LOCATE_FRU

|

3-Error

|

Command could not be executed. Target FRU could not be resolved

|

The brelay process is responsible for determining the target of a command, either local or a remote brelay instance. Control is returned to IOSd by exiting the brelay instance.

|

iosxe-binos-utils

|

Check the status of the command target. Check the brelay log files for further indications as to why the initialization failed and if necessary restart the machine.

|

BSHELL-3-EXEC_DIRECTIVE_FAIL

|

3-Error

|

[[chars]] Command directive execution failed: [chars]

|

The diagnostic shell was unable to execute the requested directive.

|

iosxe-binos-utils

|

Check the diagnostic shell trace file for more information on the underlying failure.

|

BSHELL-3-EXEC_FAIL

|

3-Error

|

[[chars]] Command execution failed

|

The diagnostic shell was unable to execute the requested interactive command.

|

iosxe-binos-utils

|

Check the diagnostic shell trace file for more information on the underlying failure.

|

BSHELL-3-EXEC_PREPARE_FAIL

|

3-Error

|

[[chars]] Command execution prepare failed

|

The diagnostic shell was unable to prepare the requested interactive command for execution. The command failed.

|

iosxe-binos-utils

|

Check the diagnostic shell trace file for more information on the underlying failure.

|

BSHELL-3-GET_HOSTNAME_FAIL

|

3-Error

|

[[chars]] Get hostname failed: [chars]

|

The diagnostic shell was unable to read the hostname from the kernel.

|

iosxe-binos-utils

|

No action is required. The diagnostic shell periodically checks for hostname changes to set the user prompt.

|

BSHELL-3-RECEIVE_MESSAGE_FAILED

|

3-Error

|

[[chars]] Receive message [chars] failed: [chars]

|

The diagnostic shell was unable to receive a message from the Shell Manager

|

iosxe-binos-utils

|

Retry the operation or start a new diagnostic shell session.

|

BSHELL-3-SEND_MESSAGE_FAILED

|

3-Error

|

[[chars]] Send message [chars] failed: [chars]

|

The diagnostic shell was unable to send a message to the Shell Manager.

|

iosxe-binos-utils

|

Retry the operation or start a new diagnostic shell session.

|

BSHELL-3-TERMINAL_OPERATION_FAIL

|

3-Error

|

[[chars]] Terminal [chars] [chars] failed: [chars]

|

The diagnostic shell was unable to get or set terminal properties. An attempt to change or act on terminal properties failed.

|

iosxe-binos-utils

|

Restart the diagnostic shell and reattempt the failed operation

|

BSHELL-6-BSHELL_UPGRADE_DETECTED

|

6-Information

|

[[chars]] New software detected. Bshell instance restarting.

|

The diagnostic shell detected a new installation of diagnostic shell software. The diagnostic shell instance exits and restarts with the new software version.

|

iosxe-binos-utils

|

This is an informational message only. No action is required.

|

BSHELL-6-SESSION_ENDED

|

6-Information

|

[[chars]] bshell session ended for user '[chars]'

|

A user has exited a diagnostic shell session.

|

iosxe-binos-utils

|

This is an informational message only. No action is required.

|

BSHELL-6-SESSION_STARTED

|

6-Information

|

[[chars]] bshell session started for user '[chars]'

|

A user has started a diagnostic shell session.

|

iosxe-binos-utils

|

This is an informational message only. No action is required.

|

BSHELL-6-SMAN_CONNECTION_FAILED

|

6-Information

|

[[chars]] Shell Manager connect failed: [chars]

|

The diagnostic shell is unable to connect to the Shell Manager, possibly because the Shell Manager process is no longer available. This type of error is experienced if a software upgrade is in progress.

|

iosxe-binos-utils

|

No action is required. Once the Shell Manager process has restarted, the diagnostic shell will reconnect.

|

BSHELL-6-SMAN_CONNECTION_LOST

|

6-Information

|

[[chars]] Shell Manager connection lost

|

The diagnostic shell was disconnected from the Shell Manager and the Shell Manager process is no longer available. This type of error is experienced if a software upgrade is in progress.

|

iosxe-binos-utils

|

This is an informational message only. No action is required. Once the Shell Manager process has restarted, the diagnostic shell will reconnect.

|

BSMRP-0-CHASFS_LOCATION_TRANSLATE

|

0-Emergency

|

Failed to translate a location to a chasfs object name because [chars]

|

The backplane switch manager failed to translate a location to a chasfs object name.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_OBJECT_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] because [chars]

|

The hardware failed to create a chassis filesystem object.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_OBJECT_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] not present.

|

A chassis filesystem object expected to be present is not. This could be due to a software defect or filesystem failure.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_OBJECT_WATCH

|

0-Emergency

|

Failed to watch chassis filesystem object [chars] because [chars]

|

A chassis filesystem object was not watched because of the reason stated in the error message.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_PROPERTY_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly created.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_PROPERTY_GET

|

0-Emergency

|

Failed to read chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly read by the system.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_PROPERTY_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] property [chars] not present.

|

A chassis filesystem object property expected to be present is not. This could be due to a software defect or filesystem failure.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASFS_PROPERTY_SET

|

0-Emergency

|

Failed to write chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property failed to write.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASSIS_STATUS

|

0-Emergency

|

Failed to get chassis hardware status because [chars]

|

The system failed to get the chassis hardware status.

|

esg-bsm

|

Note the time of the error message and examine the logs for CPLD driver or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-CHASSIS_TYPE

|

0-Emergency

|

The chassis type [chars] is invalid.

|

The chassis type is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

esg-bsm

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-INVALID_ARGUMENT

|

0-Emergency

|

A system function was given an invalid argument.

|

A system function was given an invalid argument. This is due to a software defect.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-IPC_CONNECTION_INVALID

|

0-Emergency

|

An IPC connection has invalid state.

|

An IPC connection has an invalid state. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-IPC_CONNECT_MASTER

|

0-Emergency

|

IPC connection to the active RP failed because [chars]

|

IPC connection to the active RP failed. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-IPC_INITIALIZATION

|

0-Emergency

|

IPC initialization failed because [chars]

|

IPC initialization failed. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-MESSAGE_REGISTER

|

0-Emergency

|

Failed to register with active RP because [chars]

|

The active RP failed to register.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-MESSAGE_RELAY

|

0-Emergency

|

Failed to relay a message because [chars]

|

Failed to relay a message. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-MESSAGE_RESPONSE

|

0-Emergency

|

An invalid message response was received because [chars]

|

An invalid message response was received. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-MQIPC_ADVANCE

|

0-Emergency

|

Failed to advance MQIPC queue because [chars]

|

The MQIPC initialization failed.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-MQIPC_INITIALIZATION

|

0-Emergency

|

MQIPC initialization failed because [chars]

|

MQIPC initialization failed. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-PEER_TABLE

|

0-Emergency

|

A peer table initialization or maintenance function failed because [chars]

|

A peer table initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-PLATFORM_FAMILY_TYPE

|

0-Emergency

|

The platform family type [chars] is invalid.

|

The platform family type is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

esg-bsm

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-RESOLVE_FRU

|

0-Emergency

|

Failed to determine [chars] card because [chars]

|

The router failed to determine a FRU state.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-SERVICES_INITIALIZATION

|

0-Emergency

|

Failed to initialize general application services because [chars]

|

The system failed to initialize application services.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-SIGNAL_INITIALIZATION

|

0-Emergency

|

Failed to initialize signals because [chars]

|

The system failed to initialize signals.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-SLOTS_INITIALIZATION

|

0-Emergency

|

Failed to initialize chassis slot information because [chars]

|

The system failed to initialize the chassis slot information.

|

esg-bsm

|

Note the time of the error message and examine the logs for IDPROM or software errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-SLOT_INVALID

|

0-Emergency

|

A card absolute slot number cannot be determined for this chassis type

|

An absolute slot number is invalid. This could be due to a software defect or incorrect IDPROM content.

|

esg-bsm

|

Note the time of the error message and examine the logs for IDPROM or software errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-0-UIPEER_CREATE

|

0-Emergency

|

Failed to create user interface peer.

|

The system failed to create a user interface peer.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-3-BSM_SERVICE_SETUP

|

3-Error

|

Failed to setup the backplane switch manager (bsm) service

|

Backplane Switch Manager failed to set itself up as a proxy to the backplane switch.

|

esg-bsm

|

Collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-3-CHASFS_OBJECT_DESTROY

|

3-Error

|

Failed to destroy chassis filesystem object [chars] because [chars]

|

A chassis filesystem object that should have been destroyed was not destroyed.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-3-CHASFS_PROPERTY_DESTROY

|

3-Error

|

Failed to destroy chassis filesystem proprty [chars]/[chars] because [chars]

|

A chassis filesystem property that should have been destroyed was not destroyed.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSMRP-3-PEER_INVALID

|

3-Error

|

A peer table entry has invalid state.

|

A peer table entry has an invalid state. This could be due to a software defect or system resource exhaustion.

|

esg-bsm

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

BSSID_MGR_TRACE_MSG-3-WLC_GEN_ERR_TB

|

3-Error

|

Error in [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

BTRACE_MANAGER-3-BTRT_ERR_MSG

|

3-Error

|

Btrace Rotate Error: [chars]

|

Btrace Rotate error message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

BTRACE_MANAGER-4-FILTER_CONFIG

|

4-Warning

|

Btrace Manager UTF Filter Applied from conf file: [chars]

|

Btrace Filter Manager

|

polaris-trace

|

No action required

|

BTRACE_MANAGER-7-BTRT_LOG_MSG

|

7-Debug

|

Btrace Export: [chars]

|

Btrace export info

|

iosxe-binos-utils

|

No action required

|

CABLE_IPCCL_LIB-4-EAGAIN

|

4-Warning

|

ipccl port [chars] throttling on, port curr_pending msg ([dec])[conf_high_watermark ([dec])-conf_low_watermark ([dec])]. current oustanding msg waiting for ack ([dec]). client_id [chars] svc_id [chars] msg_type [dec] d_slot [dec]

|

IPCCL port throttling on

|

cbr-platform-infra

|

Application should check whether they send too much msg, and better to slow down

|

CABLE_IPCCL_LIB-4-KEEPALIVE_TIMEOUT

|

4-Warning

|

Keepalive Timeout for [chars][dec]

|

IPCCL Keepalive timeout happened

|

cbr-platform-infra

|

Should monitor this errmsg, if prompted many times, need to reload the CLC to recover

|

CABLE_IPCCL_LIB-4-SVC_EAGAIN

|

4-Warning

|

ipccl svc_id [chars] throttling on, svc current q_size ([dec])[high_watermark ([dec])-low_watermark ([dec])]. port_id [chars] client_id [chars] msg_type [dec] d_slot [dec] session_id [dec]

|

IPCCL service throttling on

|

cbr-platform-infra

|

Application should check whether they send too much msg, and better to slow down

|

CABLE_IPCCL_LIB-5-LOW_WATERMARK

|

5-Notice

|

ipccl port [chars] hit low watermark, port current pending msg ([dec])[conf_high_watermark ([dec])-conf_low_watermark ([dec])]. current oustanding msg waiting for ack ([dec]). client_id [chars] svc_id [chars] msg_type [dec] d_slot [dec]

|

IPCCL port watermark hit

|

cbr-platform-infra

|

Application should check whether they send too much msg, and better to slow down

|

CABLE_IPCCL_LIB-5-SVC_LOW_WATERMARK

|

5-Notice

|

ipccl svc_id [chars] hit low watermark, svc current q_size ([dec])[high_watermark ([dec])-low_watermark ([dec])]. port_id [chars] client_id [chars] msg_type [dec] d_slot [dec] session_id [dec]

|

IPCCL service watermark hit

|

cbr-platform-infra

|

Application should check whether they send too much msg, and better to slow down

|

CAC_TRACE_MESSAGE-5-EWLC_GEN_ERR

|

5-Notice

|

Call admission control : [chars]

|

General ewlc Error Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CAPWAPAC_SMGR_TRACE_MESSAGE-3-DUPLICATE_IP_PORT

|

3-Error

|

IP-Port mapped to more than one AP. [chars]

|

If the APs are behind NAT/PAT, one of the port is possibly mapped to multiple APs. Client may not be able to join this AP

|

ewlc-ap

|

If the APs are behind NAT/PAT, kindly check if same port is mapped to multiple APs

|

CAPWAPAC_SMGR_TRACE_MESSAGE-3-WLC_GEN_ERR

|

3-Error

|

Error in [chars]

|

General ewlc Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_SMGR_TRACE_MESSAGE-4-AP_MSG_THRESHOLD

|

4-Warning

|

Warning : [chars]

|

Number of messages in capwap queue crossed the threshold(exceeded or recovered)

|

ewlc-ap

|

LOG_STD_NO_ACTION

|

CAPWAPAC_SMGR_TRACE_MESSAGE-5-AP_JOIN_DISJOIN

|

5-Notice

|

AP Event: [chars]

|

AP Join/Disjoin Event

|

ewlc-ap

|

LOG_STD_NO_ACTION

|

CAPWAPAC_SMGR_TRACE_MESSAGE-6-WLC_APMGR_INFO

|

6-Information

|

Info : - [chars]

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-2-MAX_SUPPORTED_AP_LIMIT_90PCT_EXCEEDED

|

2-Critical

|

90%% ([dec]) of Maximum Supported AP Join Limit: [dec] exceeded

|

Exceeded 90% of maximum supported AP join limit

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-2-MAX_SUPPORTED_AP_LIMIT_EXCEEDED

|

2-Critical

|

Maximum supported AP join limit: [dec] exceeded

|

Maximum supported AP join limit exceeded

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-3-MAX_AP_LIMIT_REACHED

|

3-Error

|

Ap [chars] will be disconnected. Maximum AP Join Limit: [dec] Reached

|

Maximum AP join limit reached error

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-3-MAX_LICENSE_AP_LIMIT_REACHED

|

3-Error

|

Ap [chars] is not allowed to join. Please start reporting licensing to Cisco to get the ACK for resumption of normal operation.

|

Device is not registered, maximum AP join limit reached error

|

ewlc-ap

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-4-EWC_AP_JOIN_DISABLED_DURING_PNP

|

4-Warning

|

Attempt by AP [chars] with MAC [chars] to join this controller was rejected due to PnP image download in progress

|

External AP is not allowed to join when internal AP image upgrade is going on as part of PnP image download

|

ewcap-image

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-4-EWC_AP_JOIN_DISABLED_DURING_PREDOWNLOAD

|

4-Warning

|

Attempt by AP [chars] with MAC [chars] to join this controller was rejected due to network upgrade

|

New AP is not allowed to join during network upgrade

|

ewcap-image

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-4-EWC_AP_JOIN_DISABLED_WNCDS_CONFIG_INIT_STILL_IN_PROGRESS

|

4-Warning

|

Attempt by AP with MAC [chars] to join this controller was rejected as WNCDs config init still in progress

|

External AP is not allowed to join as WNCD processes are still being initialized with wlan/policy/site configs

|

ewlc-app-infra

|

LOG_STD_ACTION

|

CAPWAPAC_TRACE_MSG-4-EWC_INTERNAL_AP_JOIN_DISABLED_DURING_PNP_NO_PROVISION

|

4-Warning

|

Attempt by Internal AP [chars] with MAC [chars] to join this controller was rejected due to PnP Image Dwonload is in progress and PnP Provision is not Done

|

Internal AP is not allowed to join in PnP image upgrade flow till the PnP Provision is done

|

ewcap-image

|

LOG_STD_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_ACTIVE_CHECK_FAILED

|

3-Error

|

Unable to determine name of AP running active controller. Please ensure internal AP has joined and try again

|

Installer needs to check that the configured preferred master matches the current active controller AP name before reloading. However it was unable to determine the active controller AP name, probably because the internal AP has not joined. Please ensure that the internal AP has joined and then try again

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_ACTIVE_NOT_PREFERRED_MASTER

|

3-Error

|

The configured preferred master AP name does not match the current active controller AP name. Please configure the preferred master AP name with 'wireless ewc-ap preferred-master' to match the active controller AP name as shown by 'show wireless ewc-ap redundancy summary' and try again

|

Installer requires that the configured preferred master matches the current active controller AP name before reloading. Please ensure that the preferred master is configured correctly and then try again

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_AP_JOIN_IMAGE_VERSION_DOWNLOAD_ERROR

|

3-Error

|

Configured image download profile failed to download version.info; check network and server configuration

|

Configured image download profile may not be able to download the correct AP images

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_AP_JOIN_IMAGE_VERSION_DOWNLOAD_START_FAILURE

|

3-Error

|

Failed to start downloading AP image version with error [chars]

|

Configured image download profile may not be able to download the correct AP images

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_DWNLD_IMG_MASTER_INTERNAL_AP

|

3-Error

|

External download for internal AP cannot start, a previous download has been already performed.

|

EWC image upgrade workflow requires mandatory download for new image master AP required by the internal AP. If a previous 'install add' has been performed without ativation, an 'install remove' action is needed to clear fully the previous downloads.

|

ewcap-image

|

Execute 'install remove profile default', 'clear ap predownload statistics', and retry Network Upgrade

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_EXTERNAL_DOWNLOAD_IN_PROGRESS

|

3-Error

|

Controller performs another external transfer, for example a new AP joins the network. Once transfer completed, please try Network Upgrade again

|

EWC allows only one active image transfer. For an AP join case, such a transfer has to be completed/aborted before a Network Upgrade is started.

|

ewcap-image

|

Check 'show ap summary'. If the number of APs is the expected one, update the image download profile to point to the new software version, and retry Network Upgrade

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_GEN_ERR

|

3-Error

|

%% Error: [chars]

|

Network not ready for this install command

|

iosxe-binos-utils

|

Try again later

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_NO_SPACE

|

3-Error

|

No sufficient space on bootflash for upgrade. Please do 'dir bootflash:' to list and delete unwanted files. Please do 'install remove profile default'.

|

No sufficient space on flash to hold the image, please do some cleanup on bootflash:

|

iosxe-binos-utils

|

Try 'install remove profile default'

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_PREDOWNLOAD_REQUIRES_POLL_CCO_FIRST

|

3-Error

|

Please do poll-cco once before starting EWC-AP software predownload via CCO

|

EWC-AP software prodownload via CCO requires polling CCO first to get suggested/latest software version

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_INTERNAL_AP_JOIN_IN_PROGRESS

|

3-Error

|

Internal AP has not joined the controller. Once internal AP is up, please try Network Upgrade again.

|

If internal AP is not present Network Upgrade can not start.

|

ewcap-image

|

Check 'show ap summary'. Wait for internal AP is present before Network Upgrade start

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_GEN_ERR

|

3-Error

|

%% Error: [chars]

|

Improper arguments or config

|

iosxe-binos-utils

|

Arguments to be changed

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-4-CAPWAPIMGDWNLD_EWC_AP_AP_JOIN_IMAGE_VERSION_MISMATCH

|

4-Warning

|

Configured image download profile downloads AP image version [chars]; requires AP image version [chars] to join this controller

|

Configured image download profile does not work for AP join

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-4-CAPWAPIMGDWNLD_EWC_PREMATURE_ACTIVATE

|

4-Warning

|

Image predownload is still in progress, 'install activate' might lead to a longer upgrade of the network

|

Not all APs might have the new image yet

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-5-CAPWAPIMGDWNLD_EWC_AP_AP_LIST_EVENTS

|

5-Notice

|

List Event: [chars]

|

EWC-AP Master/Invalid Master AP list insertion/deletion/reelection Events

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_AP_IMAGE_DELETED

|

6-Information

|

AP Event: Downloaded AP image [chars] was deleted

|

Downloaded AP image deleted

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_AP_IMAGE_WITHOUT_NODE_DELETED

|

6-Information

|

AP Event: Downloaded AP image [chars] without image node was deleted

|

Downloaded AP image deleted from RAM disk

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_AP_JOIN_IMAGE_VERSION_MATCH

|

6-Information

|

Configured image download profile downloads AP image version [chars], matching required AP image version to join this controller

|

Configured image download profile works for AP join

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_DWNLD_COMPLETE_WITHOUT_NODE_DELETED

|

6-Information

|

AP Event: External Download complete and deleted for AP image [chars] without image node

|

Downloaded AP image deleted from RAM disk

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_HARDDISK_CLEANUP

|

6-Information

|

corefiles and/or tracelogs have been deleted, [dec] Bytes disk space is freed

|

corefiles and tracelogs have been deleted

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_IMAGE_MMAPED

|

6-Information

|

EWC-AP Event: EWC-AP Controller image [chars] mmaped ... Timer started to unmap

|

EWC-AP Image MMaped in Memory

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_IMAGE_MMAPED_RESET

|

6-Information

|

EWC-AP Event: EWC-AP Controller image [chars] already mmaped in memory ... Timer to unmap reset

|

EWC-AP Image MMaped in Memory

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_IMAGE_MUNMAPPED

|

6-Information

|

EWC-AP Event: EWC-AP Controller image [chars] unmapped from memory ... Timer to unmap Stopped

|

Controller image unmapped from memory

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_PREDOWNLOAD_AP_COUNT_MISMATCH

|

6-Information

|

AP Event: Predownload Total AP count [dec], predownloaded AP count [dec]

|

Predownload Total and Completed AP count mismatched

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_SEND_MASTER_GOING_DOWN

|

6-Information

|

Sending master-going-down message to other APs so that they backoff for 5 minutes for existing active controller to be active after reload

|

To prevent EWC-AP-capable AP's from becoming EWC-AP controller when current controllr goes through reload, send master-going-down message to them so they wait 5 minutes for the current controller to reboot and become controller again

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_WRONG_STATE

|

6-Information

|

Network upgrade is not in correct state. Please do 'install remove profile default', and try again

|

Network Upgrade is not in correct state. Please cancel and try again

|

ewcap-image

|

Try 'install remove profile default'

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-TRACE_EXPORT_TEST

|

6-Information

|

Btrace log export test event: Testing Log Export Feature

|

GUI Triggered Flow to test Log Export Feature

|

ewcap-image

|

LOG_STD_NO_ACTION

|

CERT-1-CERT_EXPIRED

|

1-Alert

|

Certificate expired

|

This alert syslog is generated when the certificate used for DTLS/TLS connection towards SD-WAN controller has expired. Control connection to controllers will not come up as a result of this catastrophic failure

|

vip-certificate

|

Please contact Cisco TAC

|

CERT-1-CERT_EXPIRING

|

1-Alert

|

Certificate expiring soon. Time remaining: [dec] [chars]

|

This alert syslog is generated to warn impending certificate expiry

|

vip-certificate

|

New certificate should be installed prior to expiring. Please contact Cisco TAC for assistance

|

CERT-3-CERT_STORE_INIT_FAILED

|

3-Error

|

Certificate store init failed

|

This error syslog is generated when certificate store initialization fails. Control connection to controllers will not come up as a result of this failure

|

vip-certificate

|

Please contact Cisco TAC and open a support ticket for this issue

|

CERT-5-CERT_INSTALLED

|

5-Notice

|

A new certificate has been installed

|

This notice syslog is generated when a new certificate is installed

|

vip-certificate

|

No action is required

|

CERT-5-CERT_STAGED

|

5-Notice

|

A new certificate has been staged

|

This notice syslog is generated when a new certificate is staged

|

vip-certificate

|

No action is required

|

CERT-5-CERT_UNINSTALLED

|

5-Notice

|

Certificate has been uninstalled

|

This notice syslog is generated when an installed certificate is uinstalled by administrative action

|

vip-certificate

|

No action is required

|

CERT-5-CERT_UNSTAGED

|

5-Notice

|

A certificate has been unstaged

|

This notice syslog is generated when a certificate is unstaged

|

vip-certificate

|

No action is required

|

CERT-5-NEW_CSR_GENERATED

|

5-Notice

|

New certificate signing request generated

|

This notice syslog is generated whenever new certificate signing request is generated

|

vip-certificate

|

No action is required

|

CERT-5-ROOT_CA_CRL_INSTALLED

|

5-Notice

|

Root CA CRL has been installed

|

This notice syslog is generated when a root CA Certificate Revocation List is installed

|

vip-certificate

|

No action is required

|

CERT-5-ROOT_CA_CRL_UNINSTALLED

|

5-Notice

|

Certificate has been uninstalled

|

This notice syslog is generated when a root CA Certificate Revocation List is uninstalled by administrative action

|

vip-certificate

|

No action is required

|

CERT-5-ROOT_CERT_CHAIN_INSTALLED

|

5-Notice

|

Root certificate chain installed

|

This notice syslog is generated when a root certificate chain is installed

|

vip-certificate

|

No action is required

|

CERT-5-ROOT_CERT_CHAIN_UNINSTALLED

|

5-Notice

|

Root certificate chain uninstalled

|

This notice syslog is generated when an installed root certificate chain is uninstalled by administrative action

|

vip-certificate

|

No action is required

|

CERT_MGR_ERRMSG-3-CERT_MGR_GENERAL_ERR

|

3-Error

|

General error: [chars]

|

General cert mgr lib error message

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-3-CERT_VALIDATION_ERR

|

3-Error

|

Certificate Validation Error, [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-3-FIPS_AUDIT_FIA_X509_EXT_1_ITT_LSC_CA_CERT

|

3-Error

|

LSC CA certificate not generated with CA flag true

|

LSC CA certificate not generated with CA flag true

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-3-FIPS_SUITABILITY_ERR

|

3-Error

|

FIPS Compliance: [chars]

|

General cert mgr lib error message

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-3-PKI_SSL_IPC_RESP_ERR

|

3-Error

|

IPC Respone Error, [chars]

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-3-WLANCC_UPDATE_ERR

|

3-Error

|

Failed to send WLAN CC (Commit Criteria) update to PKI IOSd due to database error

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-4-CERT_MGR_WARNING

|

4-Warning

|

Warning, [chars]

|

General Wireless LAN Controller warning message

|

ewlc-ap

|

LOG_STD_ACTION

|

CERT_MGR_ERRMSG-6-FIPS_SUITABILITY_INFO

|

6-Information

|

FIPS Compliance: [chars]

|

General cert mgr lib error message

|

ewlc-ap

|

LOG_STD_ACTION

|

CFGMGR-3-ADMIN_PASSWD_UNCHANGED

|

3-Error

|

Failed to set new admin password

|

This syslog is generated when the default password of admin account is not updated due to an error. This could occur during bootup when the system is initializing

|

cedge-confd-startup

|

Please retry updating default password for admin account. If admin password cannot be updated after couple of attempts, please contact Cisco TAC for assistance

|

CFGMGR-4-ADMIN_PASSWD_CHANGE_DEFERRED

|

4-Warning

|

New admin password not set yet, waiting for daemons to read initial config

|

This syslog is generated when the system is initializing and user tries to update default password of admin account. Once bootup completes, config database is unlocked and admin password can be changed

|

cedge-confd-startup

|

This should be a temporary log, if the log continues to be seen on console, please contact Cisco TAC for assistance

|

CFGMGR-6-ADMIN_PASSWD_CHANGED

|

6-Information

|

Successfully set new admin password

|

This info syslog is generated when the default password of admin account is updated

|

cedge-confd-startup

|

No action is required

|

CFMGR_LOG-4-COUNTRY_CFG_DEPRECATED_CLI

|

4-Warning

|

[chars]: 'ap country <coutry-code>' is deprecated, instead use 'wireless country <country-code>'

|

'ap country <code>' cli has been has been deprecated, Please start using 'wireless country <code>' instead

|

ewlc-rrm

|

Please start using new form of cli mentioned in the explanation message

|

CFMGR_LOG-4-UNSUPPORTED_AP_DTLS_CIPHER

|

4-Warning

|

Unsupported AP DTLS ciphersuite: [chars]

|

Unsupported ciphersuite for AP DTLS in a given security mode

|

ewlc-ap

|

No action required

|

CFMGR_LOG-7-CFG_DOWNLOAD_LOG_MSG

|

7-Debug

|

Scheduled Config Download: [chars]

|

Config Download info

|

iosxe-binos-utils

|

No action required

|

CGM_NGWC-3-NOMEM

|

3-Error

|

No Enough Shared Memory in CGM\n

|

The configuration is too large.

|

INVALID

|

Check the existing ACL configuration.\n

|

CHASFS-3-NOCHASFSDIR

|

3-Error

|

The directory [chars] does not exist.

|

No explanation.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CHASFS-3-NOINOTIFY

|

3-Error

|

The inotify device could not be opened. Error [dec].

|

This error occurs when there is an error in the system that prevents the notification facility from being accessed.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CHASFS-3-NOOPEN_PROPERTY

|

3-Error

|

Error opening chassis file system object [chars]: [chars]

|

An application was not able to open a an object in its local chassis file system.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CHASFS-3-NORESOLVE_LOCAL_OBJECT

|

3-Error

|

Error resolving local FRU object: [chars]

|

An application was not able to create a reference to an object in its local chassis file system.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CIA-0-CPA_INITIALIZATION

|

0-Emergency

|

cpa_init failed, return code: [dec]

|

cpa_init has failed. This might be because CPA south bound libraries are missing or a mapping of CPA libraries to PD_TYPE missing in cpa_fru_db.conf

|

iosxe-chassismgr

|

Review cpa logs

|

CIA-0-CPA_INITIALIZATION_LITE

|

0-Emergency

|

cpa_init_lite failed, return code: [dec]

|

cpa_init_lite has failed. This might be because CPA south bound libraries are missing or a mapping of CPA libraries to PD_TYPE missing in cpa_fru_db.conf

|

iosxe-chassismgr

|

Review cpa logs

|

CLIENT_EXCLUSION_AUDIT_MESSAGE-3-FIPS_AUDIT_FTA_TSE_1_CLIENT_ASSOCIATION_REJECTED

|

3-Error

|

Client [chars] association rejected and excluded, reason: [chars]

|

Client association rejected because of excluding

|

ewlc-client

|

LOG_STD_ACTION

|

CLIENT_EXCLUSION_SERVER-5-ADD_TO_EXCLUSIONLIST_REASON

|

5-Notice

|

Client [chars] was added to exclusion list, reason: [chars]

|

Client was added to exclusion list

|

ewlc-client

|

Message notification informing about the client was added to exclusion list

|

CLIENT_EXCLUSION_SERVER-5-ADD_TO_EXCLUSIONLIST_REASON_DYNAMIC

|

5-Notice

|

Client [chars] was added to exclusion list associated with AP Name:[chars], BSSID:[chars], reason:[chars]

|

Client was added to exclusion list

|

ewlc-client

|

Message notification informing about the client was added to exclusion list

|

CLIENT_HA_SVC_MESSAGE-3-EWLC_RECREATE_ERR

|

3-Error

|

Heap recreate failure in module [chars]. [chars]

|

Failure seen during heap recreate

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CLIENT_IPV6_TRACE_MESSAGE-3-CLIENT_IPV6_CRIT_ERR

|

3-Error

|

client_ipv6 Error: [chars]

|

Client IPv6 Error Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CLIENT_IPV6_TRACE_MESSAGE-4-CLIENT_IPV6_WARN

|

4-Warning

|

client_ipv6 Warning: [chars]

|

Client IPv6 Warning Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_GTK_UNABLE_TO_UPDATE_BROADCAST_KEYS_TO_CLIENT

|

3-Error

|

User ID: [chars] - Unable to update broadcast keys to Client

|

Unable to update broadcast keys to Client

|

ewlc-client

|

LOG_STD_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_DEFLECTION_ATTACK

|

3-Error

|

User ID: [chars] - Deflection attack detected from this mobile

|

Deflection attack detected from this mobile

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_KEY_DATA_LEN

|

3-Error

|

User ID: [chars] - Invalid key data length

|

Invalid key data length

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_KEY_TYPE

|

3-Error

|

User ID: [chars] - Invalid key type

|

Invalid key type

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_MIC

|

3-Error

|

User ID: [chars] - Received Invalid MIC in EAPOL Key Message handshake

|

Received Invalid MIC in EAPOL Key Message handshake

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_MIC_IN_M2

|

3-Error

|

User ID: [chars] - Received Invalid MIC in EAPOL Key Message M2

|

Received Invalid MIC in EAPOL Key Message M2

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_REPLAY_WINDOW

|

3-Error

|

User ID: [chars] - Invalid Replay Window

|

Invalid Replay Window

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_INVALID_SECURE_BIT

|

3-Error

|

User ID: [chars] - Invalid secure bit

|

Invalid secure bit

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PMK_ZERO_MIC

|

3-Error

|

User ID: [chars] - Zero MIC received

|

Zero MIC received

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_PTK_UNABLE_TO_SEND_SESSION_KEY_TO_AP

|

3-Error

|

User ID: [chars] - Unable to send Session key to AP

|

Unable to send Session key to AP

|

ewlc-client

|

LOG_STD_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-3-FIPS_AUDIT_FTA_TSE1_DENY_CLIENT_ACCESS

|

3-Error

|

User ID: [chars] - - Client association denied as it is not in Active Hours slot [chars]

|

Received association request in non-active hours

|

ewlc-client

|

LOG_STD_RECUR_ACTION

|

CLIENT_ORCH_AUDIT_MESSAGE-6-FIPS_AUDIT_FIA_8021X_EXT_1_CLIENT_ASSOCIATION_RECEIVED_FROM_MOBILE

|

6-Information

|

[chars] [chars]: [chars] Association received from mobile on BSSID [chars] AP [chars]

|

Association received from mobile on BSSID

|

ewlc-client

|

LOG_STD_ACTION

|

CLIENT_ORCH_GUEST_LAN_LOG-3-CLIENT_JOIN_FAILED

|

3-Error

|

Wired Guest client [chars] failed joining on vlan [dec] physical interface [chars]. Reason: [chars]

|

Wired Guest client failed joining

|

ewlc-client

|

If this message occurs, client failed joining and was deleted.

|

CLIENT_ORCH_GUEST_LAN_LOG-3-CLIENT_JOIN_FAILED_NO_MAC

|

3-Error

|

Refusing creation of wired Guest client with no MAC on vlan [dec] physical interface [dec].

|

Wired Guest client failed joining

|

ewlc-client

|

If this message occurs, client failed joining and was deleted.

|

CLIENT_ORCH_GUEST_LAN_LOG-5-CLIENT_JOIN_IGNORED

|

5-Notice

|

Already existing client [chars] join request on vlan [dec] and physical interface [chars] was ignored

|

A request to join the client was ignored because the client is already connected

|

ewlc-client

|

No action is required

|

CLIENT_ORCH_GUEST_LAN_LOG-7-CLIENT_RECEIVED

|

7-Debug

|

Wired Guest Client [chars] join request received on vlan [dec] - interface [chars]

|

New Wired Guest client join received

|

ewlc-client

|

No action is required

|

CLIENT_ORCH_LOG-3-CLIENT_TRACEBACK

|

3-Error

|

Error in [chars]

|

General Client Error Message.

|

ewlc-client

|

LOG_STD_ACTION

|

CLIENT_ORCH_LOG-4-ANCHOR_INVALID_MBSSID

|

4-Warning

|

Export anchor required but config is incorrect (e.g.: wlan should be up, wlan profile name and policy profile name should match) for: Wlan-Profile: [chars], Policy Profile: [chars], client [chars]

|

Export anchor required but config is incorrect (e.g.: wlan should be up, wlan profile name and policy profile name should match)

|

ewlc-guest

|

If this message occurs, it implies that Wlan needs to be up or wlan profile name and policy profile name need to match

|

CLIENT_ORCH_LOG-4-ANCHOR_INVALID_WLAN_ID

|

4-Warning

|

Export anchor required but unable to get wlan id for: Wlan-Profile: [chars], Policy Profile: [chars], client [chars]

|

Export anchor required but unable to get wlan id

|

ewlc-guest

|

If this message occurs, it implies that Wlan name is not configured

|

CLIENT_ORCH_LOG-4-ANCHOR_NOT_EXPORT_WLAN

|

4-Warning

|

Export anchor required but wlan not configured as mobility export anchor for: Wlan-Profile: [chars], Policy Profile: [chars], client [chars]

|

Export anchor required but wlan not configured as mobility export anchor

|

ewlc-guest

|

If this message occurs, it implies that Wlan is not configured as mobility export anchor

|

CLIENT_ORCH_LOG-4-ANCHOR_VAP_SECURITY_MISMATCH

|

4-Warning

|

Export anchor required but local and remote security/profile configuration is not matching for: Wlan-Profile: [chars], Policy-Profile: [chars] client [chars]

|

Export anchor required but local and remote security/profile configuration (wlan and/or policy profile) is not matching

|

ewlc-guest

|

If this message occurs, it implies that local and remote wlan and policy profiles need to have the same security or configuration settings

|

CLIENT_ORCH_LOG-4-ANCHOR_WEBAUTH_ON_MAB_NOT_CONFIGURED

|

4-Warning

|

Export anchor: webauth on mac failure configuration mismatch between anchor and foreign for: Wlan-Profile: [chars], Policy Profile: [chars], client [chars]

|

Webauth on Mac Failure configuration mismatch between anchor and foreign

|

ewlc-guest

|

If this message occurs, it implies that Wlan on anchor or foreign is not configured for webauth on mac failure

|

CLIENT_ORCH_LOG-5-ADD_TO_EXCLUSIONLIST_MAC_THEFT_REASON

|

5-Notice

|

Client [chars] with IP: [chars] was added to exclusion list, legit ifid: 0x%08x, current ifid: 0x%08x, reason: [chars]

|

Blacklisting client on MAC address theft.

|

ewlc-client

|

If this message occurs, it implies that there was MAC address theft.

|

CLIENT_ORCH_LOG-5-ADD_TO_EXCLUSIONLIST_REASON

|

5-Notice

|

Client [chars] with IP: [chars] was added to exclusion list, legit Client [chars], IP: [chars], reason: [chars]

|

Blacklisting client on IP address theft or MAC address theft or IP and MAC address theft.

|

ewlc-client

|

If this message occurs, it implies that there was IP theft or MAC address theft or IP and MAC address theft.

|

CLIENT_ORCH_LOG-5-EASYPSK_CLIENT_DELETED

|

5-Notice

|

Easy-PSK client [chars] : client deleted due because AAA exchange failed reason [chars].

|

Easy-PSK client was deleted because of AAA Exchange failure.

|

ewlc-client

|

If this message occurs, it implies that client was deleted due to AAA exchange failure.

|

CLIENT_ORCH_LOG-5-WEBAUTH_ON_MAB_FAILURE_ROAMING_DENIED

|

5-Notice

|

Client [chars] : Roaming denied, reason: [chars]

|

Roaming denied for Webauth on MAB failure client.

|

ewlc-client

|

If this message occurs, it means that roaming occurred with controllers with different MAC authentication lists.

|

CLIENT_ORCH_LOG-6-AUTHZ_MAX_STA_ON_AP

|

6-Information

|

Detected client [chars] exceeding max capacity ([dec]) of AP [chars].

|

Client exceeds the maximum capacity of AP.

|

ewlc-wips

|

LOG_STD_NO_ACTION

|

CLIENT_ORCH_LOG-6-CLIENT_ADDED_TO_RUN_STATE

|

6-Information

|

Username entry ([chars]) joined with ssid ([chars]) for device with [chars] on channel ([dec])

|

Details for client when it goes to run state

|

ewlc-client

|

If this message occurs, it implies that client successfully went to RUN state

|

CLIENT_ORCH_LOG-7-CLIENT_IP_UPDATED

|

7-Debug

|

Username ([chars]), [chars], IP [chars]IP address updated, [chars] to AP ([chars]) with SSID ([chars])

|

Details for client when it goes to run state

|

ewlc-client

|

If this message occurs, it implies that client successfully went to RUN state

|

CLIENT_ORCH_LOG-7-CLIENT_MOVED_TO_DELETE_STATE

|

7-Debug

|

Username ([chars]), [chars], IP [chars]disconnected from AP ([chars]) with SSID ([chars])

|

Details for client when it goes to delete state

|

ewlc-client

|

If this message occurs, it implies that client successfully went to DELETE state

|

CLIENT_ORCH_LOG-7-CLIENT_MOVED_TO_RUN_STATE

|

7-Debug

|

Username ([chars]), [chars], IP [chars][chars] to AP ([chars]) with SSID ([chars]) on channel ([dec])

|

Details for client when it goes to run state

|

ewlc-client

|

If this message occurs, it implies that client successfully went to RUN state

|

CLIENT_ORCH_VLAN_OVERRIDE_LOG-7-CLIENT_VLAN_OVERRIDE

|

7-Debug

|

Client [chars] on wlan [chars] and policy profile [chars] received a vlan override after web-authentication and it is moved to the new VLAN to learn a new IP

|

The client received a vlan override after web-authentication

|

ewlc-client

|

No action is required

|

CLIENT_ORCH_VLAN_OVERRIDE_LOG-7-CLIENT_VLAN_OVERRIDE_TIMEOUT

|

7-Debug

|

Client [chars] on wlan [chars] and policy profile [chars] failed to re-associate and learn a new IP after the VLAN Override and is deleted

|

The client needs to re-associate within 30s after a vlan override otherwise it is deleted.

|

ewlc-client

|

No action is required

|

CLIENT_ORCH_VLAN_OVERRIDE_LOG-7-FOREIGN_CLIENT_VLAN_OVERRIDE

|

7-Debug

|

Export foreign client [chars] on wlan [chars] and policy profile [chars] received a vlan override from export anchor

|

The export foreign client received a vlan override from anchor

|

ewlc-client

|

No action is required

|

CLONE_MGR-5-NODE_LOCATION_CHANGED

|

5-Notice

|

Node location changed to node id: [dec]

|

Node Id changed by configuration

|

ewlc-ha

|

No action is required

|

CLONE_MGR-5-RIPC_LINK_DOWN

|

5-Notice

|

RIPC link status DOWN reason: [chars]

|

RIPC link status set to DOWN

|

ewlc-ha

|

No action is required

|

CLONE_MGR-5-RIPC_LINK_UP

|

5-Notice

|

The RIPC link is UP.

|

The RIPC link is connected between the nodes

|

ewlc-ha

|

No action is required

|

CLONE_MGR-5-RIPC_LINK_UP_FAIL

|

5-Notice

|

Failed to bringup RIPC as conditions not met: rp_link: [chars] sw_compatible: [chars] self_gw: [chars] peer_gw: [chars]

|

Failed to bringup RIPC between nodes

|

ewlc-ha

|

No action is required

|

CLONE_MGR-5-SHADOW_REC_PURGE_COMPLETE

|

5-Notice

|

Shadow records purge completed.

|

Purging of shadow records done.

|

ewlc-ha

|

No action is required

|

CLONE_MGR-5-SHADOW_REC_PURGE_START

|

5-Notice

|

Shadow records purge started, HA event reason: [chars]

|

Fault event detected, purge started

|

ewlc-ha

|

No action is required

|

CLOUDM_ONBOARDING_DRAGONFLY-3-CLOUDM_ONBOARDING_HTTPCON_ERROR

|

3-Error

|

[chars] with HTTP connection error: [chars].

|

received an httpcon error while onboarding controller

|

cloudm

|

LOG_STD_NO_ACTION

|

CLOUDM_ONBOARDING_DRAGONFLY-3-CLOUDM_ONBOARDING_HTTP_ERROR

|

3-Error

|

[chars] with HTTP status code [dec].

|

received an http error while onboarding controller

|

cloudm

|

LOG_STD_NO_ACTION

|

CLOUDM_ONBOARDING_DRAGONFLY-6-CLOUDM_ONBOARDING_SUCCESS

|

6-Information

|

Successfully [chars]

|

Successfully onboarded, otp updgraded, or received access token for device

|

cloudm

|

LOG_STD_NO_ACTION

|

CLOUDM_ONBOARDING_SPACES-3-CLOUDM_ONBOARDING_SPACES_AUTH_TOKEN_ERR

|

3-Error

|

Cisco Spaces persistent credentials could not be installed for [chars]

|

Spaces persistent credential installation went through errors

|

cloudm

|

If this message occurs, it means persistent credentials for Spaces could not be installed for errors

|

CLOUDM_ONBOARDING_SPACES-3-CLOUDM_ONBOARDING_SPACES_OTP_INSTALL_ERR

|

3-Error

|

Cisco Spaces OTP could not be installed for [chars]

|

Spaces OTP installation went through errors

|

cloudm

|

If this message occurs, it means OTP for Spaces could not be installed for errors

|

CLOUDM_ONBOARDING_SPACES-6-CLOUDM_ONBOARDING_SPACES_ACCESS_TOKEN

|

6-Information

|

Cisco Spaces access token has been updated.

|

Updated access token for Spaces

|

cloudm

|

If this message occurs, it means access-token for Spaces have been installed

|

CLOUDM_ONBOARDING_SPACES-6-CLOUDM_ONBOARDING_SPACES_ACCESS_TOKEN_ERR

|

6-Information

|

Cisco Spaces access token could not be installed for [chars]

|

Spaces access token installation went through errors

|

cloudm

|

If this message occurs, it means access token for Spaces could not be installed for errors

|

CLOUDM_ONBOARDING_SPACES-6-CLOUDM_ONBOARDING_SPACES_AUTH_TOKEN

|

6-Information

|

Cisco Spaces persistent credentials have been installed

|

Installed persistent client-credentials for Spaces

|

cloudm

|

If this message occurs, it means client-credentials for Spaces have been installed

|

CLOUDM_ONBOARDING_SPACES-6-CLOUDM_ONBOARDING_SPACES_OTP_INSTALL

|

6-Information

|

Cisco Spaces OTP has been installed

|

Installed OTP for Spaces

|

cloudm

|

If this message occurs, it means OTP for Spaces has been installed

|

CLOUDM_TEST-6-HTTP_RESPONSE

|

6-Information

|

Completed: [chars]

|

Result of the test request

|

iosxe-ui

|

LOG_STD_NO_ACTION

|

CLOUD_MGMT_MGRD-3-CLOUD_MGMT_INTFC_SETUP_ERR

|

3-Error

|

Cloud_Mgmt interface setup error: [dec]

|

Initial cloud_mgmt interface setup failed - cannot bringup config updater

|

polaris-aurora

|

Retry reconfiguring service cloud_mgmt connect

|

CLOUD_MGMT_MGRD-3-MIG_PKG_VERIFY_ERR

|

3-Error

|

Migration: installed package verification failed

|

Installed package validation failed in mode migration

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-3-MIG_PKG_VERIFY_TIMEOUT_ERR

|

3-Error

|

Migration: installed package validation exceeded timeout 90 seconds

|

Installed package validation exceeded timeout 90 seconds

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CLOUD_MGMT_FSM_START_FAILED

|

5-Notice

|

Cloud_Mgmt FSM failed to start

|

Cloud_Mgmt mgrd FSM failed to start

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CLOUD_MGMT_RESET_NOTIFICATION

|

5-Notice

|

: Reset Notification [chars]

|

Reset recovery message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CLOUD_MGMT_RESET_RECOVERY

|

5-Notice

|

: Reset recovery [chars]

|

Reset recovery message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CONFIG_MONITOR_ERR

|

5-Notice

|

Config Monitor ERR: [chars]

|

Config monitor err message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CONFIG_MONITOR_NOTIF

|

5-Notice

|

Config Monitor: [chars]

|

Config monitor message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CONFIG_UPDATER_ERR

|

5-Notice

|

Config Updater ERR: [chars]

|

Config Updater err message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CONFIG_UPDATER_NOTIF

|

5-Notice

|

Config Updater: [chars]

|

Config Updater message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-CURL_FETCH_ERR

|

5-Notice

|

Curl Fetch ERR: [chars]

|

Curl Fetch error message

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-PRI_TUNNEL_STATE

|

5-Notice

|

Primary Tunnel State: [chars]

|

Primary tunnel state change notification

|

polaris-aurora

|

No action is required

|

CLOUD_MGMT_MGRD-5-SEC_TUNNEL_STATE

|

5-Notice

|

Secondary Tunnel State: [chars]

|

Secondary tunnel state change notification

|

polaris-aurora

|

No action is required

|

CLUSTERMGR-1-FAST_RLD

|

1-Alert

|

Fast reloading due to reason [chars]

|

The specified switch has received a reload request and is being fast reloaded.

|

polaris-clustering

|

No action is required

|

CLUSTERMGR-1-PLATFORM_MISMATCH

|

1-Alert

|

\n Platform mismatch detected. A stack cannot be formed with peer switch: [chars]

|

The peer switch is incompatible and cannot join the stack.

|

polaris-clustering

|

Replace peer switch with platform compatible switch

|

CLUSTERMGR-1-RELOAD

|

1-Alert

|

\n Reloading due to reason [chars]

|

The specified switch has received a reload request and is being reloaded.

|

polaris-clustering

|

No action is required

|

CLUSTERMGR-4-SWITCH_REMOVED

|

4-Warning

|

[chars] [dec] has been removed from the stack.\n

|

The specified switch has been removed from the stack.

|

polaris-clustering

|

No action is required

|

CLUSTERMGR-6-DUAL_ACTIVE_LINK_DOWN_MSG

|

6-Information

|

\n Dual Active Detection links are not available anymore

|

Switch detected unavailability of Dual Active Detection ports.

|

polaris-clustering

|

No action is required

|

CLUSTERMGR-6-DUAL_ACTIVE_LINK_UP_MSG

|

6-Information

|

\n Dual Active Detection link is available now

|

Switch detected availability of Dual Active Detection ports.

|

polaris-clustering

|

No action is required

|

CMAN_IDPROM_ENVMON-3-CMAN_IDPROM_FIELD_INVALID

|

3-Error

|

The idprom contains an invalid environmental monitoring field.

|

If this error occurs then parsing of the environmental monitoring data is aborted. Environmental monitoring will be either incomplete or absent entirely.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMAN_INIT-1-CMAN_BOOT_FAIL

|

1-Alert

|

CMAN: [chars]\n

|

CMAN Initialization has failed.

|

iosxe-chassismgr

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

CMAN_INIT-1-CMAN_INIT_FAIL

|

1-Alert

|

CMAN: [chars]\n

|

CMAN Initialization has failed.

|

iosxe-chassismgr

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

CMAN_LED-6-BEACON_LED_TURNED

|

6-Information

|

Slot [dec] Beacon LED turned [chars]

|

Beacon LED turned ON/OFF. This is a notification message only.No action is required.

|

iosxe-chassismgr

|

This is a notification message only. No action is required.

|

CMAN_LED-6-CHASSIS_BEACON_LED_TURNED

|

6-Information

|

Chassis Beacon LED turned [chars]

|

Beacon LED turned ON/OFF. This is a notification message only.No action is required.

|

iosxe-chassismgr

|

This is a notification message only. No action is required.

|

CMAN_NYQ-1-CMAN_INIT_FAIL

|

1-Alert

|

CMAN: [chars]\n

|

CMAN Initialization has failed.

|

iosxe-chassismgr

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

CMAN_SEM-2-SEM_ERR

|

2-Critical

|

SEM event has occurred in device [chars]. Event code: [dec]

|

A Single Event Upset (SEU) event has occurred in one of the FPGA. These events may occur at any point of time, but are considered to be rare.

|

iosxe-chassismgr

|

If the error is seen only once, there is no need for anything to be done. If these errors are appearing continuously/persistently, please copy over the logs as they appear in the console, collect the output of show tech-support and any other relevant logs, and contact your Cisco technical support representative.

|

CMAN_THERMAL-1-THERMAL_GREEN_THRESHOLD

|

1-Alert

|

Hotspot temperature has exceeded GREEN threshold\n

|

The switch is too cold.

|

iosxe-chassismgr

|

Check the switch's environment is a safe operating temperature. If problem persists, replace the switch.

|

CMAN_THERMAL-1-THERMAL_RED_THRESHOLD

|

1-Alert

|

Hotspot temperature has exceeded RED threshold. Switch will shutdown soon.\n

|

The hotspot temperature is critically overheated. The switch will soon shutdown to prevent permanent damage.

|

iosxe-chassismgr

|

Check the switch's environment is a safe operating temperature. If problem persists, replace the switch.

|

CMAN_THERMAL-2-THERMAL_YELLOW_THRESHOLD

|

2-Critical

|

Hotspot temperature has exceeded YELLOW threshold\n

|

The hotspot temperature is too high. Improve cooling immediately.

|

iosxe-chassismgr

|

Check the switch's environment is a safe operating temperature. If problem persists, replace the switch.

|

CMCC-0-C2W_INITIALIZATION

|

0-Emergency

|

The SIP C2W has failed initialization because [chars]

|

The C2W bus on the SIP is used to read the shared port adapter (SPA) IDPROM. This error indicates that the SIP C2W bus failed to initialize.

|

iosxe-chassismgr

|

Examine the logs for C2W driver errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_LOCATION_TRANSLATE

|

0-Emergency

|

Failed to translate a location to a chasfs object name because [chars]

|

The system failed to translate a data sensor location to the chassis filesystem (CHASFS) module. This error could be caused by a software defect.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_OBJECT_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] because [chars]

|

The system failed to create a chassis filesystem object. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_OBJECT_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] not present.

|

The system was unable to find an expected chassis filesystem object. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_OBJECT_WATCH

|

0-Emergency

|

Failed to watch chassis filesystem object [chars] because [chars]

|

The system failed to watch a chassis filesystem object. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_PROPERTY_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] property [chars] because [chars]

|

The system failed to create a chassis filesystem object property. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_PROPERTY_GET

|

0-Emergency

|

Failed to read chassis filesystem object [chars] property [chars] because [chars]

|

The system failed to read a chassis filesystem object property. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_PROPERTY_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] property [chars] not present.

|

The system cannot locate a chassis filesystem object property. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASFS_PROPERTY_SET

|

0-Emergency

|

Failed to write chassis filesystem object [chars] property [chars] because [chars]

|

The system failed to write a chassis filesystem object property. This error could be caused by a software defect or a filesystem failure.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CHASSIS_TYPE

|

0-Emergency

|

The chassis type [chars] is invalid.

|

The system has detected an invalid chassis type. This error could be caused by a hardware defect, software defect, or incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the logs for IDPROM or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CPLD_INITIALIZATION

|

0-Emergency

|

The SIP CPLD has failed initialization :[chars]

|

A SIP complex programmable logic device (CPLD) failed to initialize. This error could be caused by a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the logs for CPLD driver or hardware errors. Verify that the software and CPLD versions are compatible.

|

CMCC-0-CPLD_INTR_ENABLE

|

0-Emergency

|

The CPLD initialization has failed because [chars]

|

The CPLD interrupt enable failed to initialize. This error could be caused by a hardware defect or CPLD driver defect.

|

iosxe-chassismgr

|

Examine the logs for CPLD driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-CPLD_IOCTL

|

0-Emergency

|

A CPLD driver I/O control has failed because [chars]

|

A complex programmable logic device (CPLD) I/O driver control has failed. This error could be caused by a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the logs for CPLD driver and hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information

|

CMCC-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMCC-0-FLOW_CONTROL_MBE

|

0-Emergency

|

Multi-bit ECC error seen, Cause [chars], MIP100 is going to be reloaded to recover

|

Non correctable multi bit errors were detected in the FPGA.

|

iosxe-chassismgr

|

MIP100 is reloaded to correct the error. If the problem persists, the MIP100 hardware may need to be replaced.

|

CMCC-0-FPGA_INITIALIZATION

|

0-Emergency

|

The CC has failed initialization because [chars]. Reloading the card

|

The FPGA on the carrier card has failed to initialize. This error could be caused by a hardware

|

iosxe-chassismgr

|

Examine the driver logs or hardware errors. Decode the core accompanied with this error.

|

CMCC-0-HTDP_ENABLE

|

0-Emergency

|

The HTDP initialization has failed because [chars]

|

The Hypertransort datapath failed to initialize. This error could be caused by a hardware defect or HTDP driver defect.

|

iosxe-chassismgr

|

Examine the logs for HTDP driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-HT_INITIALIZATION

|

0-Emergency

|

The SIP HyperTransport has failed initialization because [chars]

|

A SIP HyperTransport (HT) CPU bus failed to initialize. This error could be caused by a hardware defect or HT driver defect.

|

iosxe-chassismgr

|

Examine the logs for HT driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-HT_IOCTL

|

0-Emergency

|

A SIP HyperTransport driver I/O control has failed because [chars]

|

A physical layer interface module (PLIM) HyperTransport (HT) driver I/O has failed. This error could be caused by a hardware defect or HT driver defect.

|

iosxe-chassismgr

|

Examine the logs for HT driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-IPC_CONNECTION_INVALID

|

0-Emergency

|

An IPC connection has invalid state.

|

An inter-process communication (IPC) connection has an invalid state. This error could be caused by a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-0-IPC_CONNECT_MASTER

|

0-Emergency

|

IPC connection to the active RP failed because [chars]

|

The inter-process communication (IPC) connection to the active route processor (RP) failed. This error could be caused by a software defect or system resources limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-0-IPC_INITIALIZATION

|

0-Emergency

|

IPC initialization failed because [chars]

|

An inter-process communication (IPC) initialization failed. This error could be caused by a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-0-PCI_RESCAN

|

0-Emergency

|

The PCIE bus could not be rescanned because [chars]

|

The PCIE bus failed to rescan. This error could be caused by a hardware defect, software driver defect, or improper internal configuration.

|

iosxe-chassismgr

|

Examine the logs for PCIE bus driver and hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information

|

CMCC-0-PEER_INVALID

|

0-Emergency

|

A peer table entry has invalid state.

|

An invalid state occurred in a peer table entry. This error could be caused by a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-0-PLIM_HALT

|

0-Emergency

|

A PLIM driver has critical error [chars], [dec], param %x param %x

|

A physical layer interface module (PLIM) HyperTransport (HT) driver I/O has failed. This error could be caused by a hardware defect or an HT driver defect.

|

iosxe-chassismgr

|

Restart the SIP. If the problem persists, you may need to replace the PLIM.

|

CMCC-0-PLIM_INITIALIZATION

|

0-Emergency

|

The PLIM has failed initialization because [chars]

|

The physical layer interface module (PLIM) failed to initialize. This error could be caused by a hardware defect or a PLIM driver defect.

|

iosxe-chassismgr

|

Examine the logs for PLIM driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-PLIM_IOCTL

|

0-Emergency

|

A PLIM driver I/O control has failed because [chars]

|

A physical layer interface module (PLIM) driver I/O has failed. This error could be caused by a hardware defect or a PLIM driver defect.

|

iosxe-chassismgr

|

Examine the logs for PLIM driver or hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMCC-0-SERDES_INITIALIZATION

|

0-Emergency

|

The SIP Serial Bridge ASIC has failed initialization because [chars]

|

The SIP serial bridge ASIC failed to initialize. This error could be caused by a hardware defect, software driver defect, or improper internal configuration.

|

iosxe-chassismgr

|

Examine the logs for serial bridge ASIC driver and hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information

|

CMCC-0-SERVICES_INITIALIZATION

|

0-Emergency

|

Failed to initialize general application services because [chars]

|

The system failed to initialize certain application services. This error could be caused by a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-0-UIPEER_CREATE

|

0-Emergency

|

Failed to create user interface peer.

|

The system failed to create a user interface peer. This error could be caused by a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-2-BAD_ID_HW

|

2-Critical

|

Failed Identification Test in [chars]. The module [chars] on the slot [dec] may not be a genuine Cisco product. Cisco warranties and support programs only apply to genuine Cisco products. If Cisco determines that your insertion of non-Cisco memory, WIC cards, AIM cards, Network Modules, SPA cards, GBICs or other modules into a Cisco product is the cause of a support issue, Cisco may deny support under your warranty or under a Cisco support program.

|

Hardware in the specified location could not be identified as a genuine Cisco product

|

cbr-platform-infra

|

Replace the hardware with a genuine Cisco product. If this message recurs, contact your Cisco technical support representative and provide the representative with the gathered information

|

CMCC-2-BAD_ID_HW_SLOT_STR

|

2-Critical

|

Failed Identification Test in [chars]. The module [chars] on the [chars] may not be a genuine Cisco product. Cisco warranties and support programs only apply to genuine Cisco products. If Cisco determines that your insertion of non-Cisco memory, WIC cards, AIM cards, Network Modules, SPA cards, GBICs or other modules into a Cisco product is the cause of a support issue, Cisco may deny support under your warranty or under a Cisco support program.

|

Hardware in the specified location could not be identified as a genuine Cisco product

|

iosxe-chassismgr

|

Replace the hardware with a genuine Cisco product. If this message recurs, contact your Cisco technical support representative and provide the representative with the gathered information

|

CMCC-2-CC_SPA_MOVE_SM

|

2-Critical

|

***** CMCC SPA SM was strucked for a minute in state: s_kill_wait for slot [dec], moving the state machine

|

CMCC SPA SM was strucked for a minute in state: s_kill_wait for the line card.

|

iosxe-chassismgr

|

move the cmcc spa state machine.

|

CMCC-2-CC_SPA_PSM_READY_NOT_RCVD

|

2-Critical

|

***** CMCC did not received PSM READY event [dec] sec for slot [dec].

|

CMCC SPA SM was not received PSM READY for 100 sec.

|

iosxe-chassismgr

|

do remove hard.

|

CMCC-2-CC_SPA_STRUCK

|

2-Critical

|

***** CMCC SPA SM was strucked for [dec] seconds for slot [dec].

|

CMCC SPA SM was strucked for a minute in state: s_kill_wait for the line card.

|

iosxe-chassismgr

|

move the cmcc spa state machine.

|

CMCC-2-FRU_HWPRG_UPG_FAILED

|

2-Critical

|

Failed to [chars] [chars] hardware programmable on [chars] in [chars].

|

Upgrade hw-programmable failed to upgrade the CPLD/FPGA firmware on the given FRU

|

iosxe-chassismgr

|

Reload the card and retry to program the hw-programmable. If the card fails to come up please contact TAC

|

CMCC-2-FRU_HWPRG_UPG_SUCCESS

|

2-Critical

|

Success to [chars] [chars] hardware programmable on [chars]. Please execute the POST Upgrade CLI: upgrade hw-programmable cable <r0/r1> daybreak post-upgrade slot <slot> to finish the upgrade process

|

Upgrade hw-programmable success to upgrade the CPLD/FPGA firmware on the given FRU

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-2-FRU_IOFPGA_UPG_FAILED

|

2-Critical

|

Failed to upgrade field programmable device on [chars] in slot [dec].

|

Upgrade of field programmable device failed

|

iosxe-chassismgr

|

Reload the card and retry to program the field programmable device. If the card fails to come up please contact TAC

|

CMCC-2-FRU_IOFPGA_UPG_LC_PWR_CYCLE_DONE

|

2-Critical

|

Power cycled the [chars] in slot [dec], after FPGA upgrade.

|

Power cycled the card after FPGA upgrade.

|

iosxe-chassismgr

|

Line card has been power cycled after FPGA upgrade.

|

CMCC-2-FRU_IOFPGA_UPG_SUCCESS

|

2-Critical

|

Successfully upgraded the field programmable device on [chars] in slot [dec]. Power-cycling the line card.

|

Upgrade field programmable device was successful on the given FRU. Line card needs to be power-cycled or removed and re-inserted for upgrade to take effect.

|

iosxe-chassismgr

|

Line card needs to be power cycled or removed and re-inserted for the upgrade to take effect.

|

CMCC-2-FRU_LC_PWR_RESET

|

2-Critical

|

***** Detected power reset for the Line card in slot [dec]. To recover from the error, Line card will brought up shortly

|

Detected Auto power reset(may be HW issue) for the Linecard.

|

iosxe-chassismgr

|

Pseudo OIR of the Line card has been to recover/bring up the card.

|

CMCC-3-C2W_READ

|

3-Error

|

An C2W read has failed because [chars]

|

An attempt to read the C2W bus has failed. This error could be caused by a hardware or software defect.

|

iosxe-chassismgr

|

Examine the logs for C2W driver errors.

|

CMCC-3-C2W_WRITE

|

3-Error

|

An I2C write has failed because [chars]

|

An attempt to write to the inter-integrated circuit (I2C) has failed. This error could be caused by a hardware or software defect.

|

iosxe-chassismgr

|

Examine the logs for I2C driver errors.

|

CMCC-3-CARD_MISMATCH

|

3-Error

|

The CONFIG&PICTYPE in slot [dec] mismatch : CONFIG : [chars], PIC : [chars]

|

The CMD and PIC in the slot mismatch.

|

iosxe-chassismgr

|

Shut down the LC and change the card mode or remove the pic card.

|

CMCC-3-CC_HOTSWAP_CKT_FAIL

|

3-Error

|

Hot Swap Circuit has failed for bay [dec]

|

The Hot Swap Circuit for the SPA bay has been tripped. This error could be caused by bad SPA or CC hardware.

|

iosxe-chassismgr

|

Examine the CMCC and PSM OIR logs. Verify whether the recovery reload could bring up the SPA

|

CMCC-3-DDR_SINGLE_BIT_ERROR

|

3-Error

|

Single-bit DRAM ECC error: mme: [dec], sbe: [dec], address: 0x%08X, pid: [dec], name: [chars]

|

The SIP DRAM experienced a single-bit error checking code (ECC) error.

|

iosxe-chassismgr

|

No action is required. This error is usually self-correcting. If the problem persists, you may need to replace the SIP.

|

CMCC-3-FLOW_CONTROL_SBE

|

3-Error

|

Single-bit ECC error seen, Cause [chars]

|

Self correctable single bit errors were detected in the FPGA

|

iosxe-chassismgr

|

This error is usually self-correcting. If the problem persists, the MIP100 hardware may need to be replaced.

|

CMCC-3-FPGA_FAIL

|

3-Error

|

[chars] FPGA error detected: [chars]

|

A SIP field programmable logic device failure detected. This error could be caused by a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the logs for FPGA driver or hardware errors. Verify that the software and firmware versions are compatible.

|

CMCC-3-HB_TIMEOUT

|

3-Error

|

Periodic Heartbeat message from RP timed out.

|

RP sends periodic heartbeat message to the SIP. The SIP did not receive this heartbeat message for last timeout period.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-HT_DETACH

|

3-Error

|

The SIP HyperTransport has failed detachment because [chars]

|

A SIP HyperTransport (HT) CPU bus failed to detach from software during SIP MDR. This error could be caused by a hardware defect or HT driver defect.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-IDPROM_ACCESS

|

3-Error

|

Failed access or process an IDPROM because [chars]

|

The system failed to access an IDPROM or an IDPROM process failed. This error could be caused by a hardware defect, software defect, or incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the logs for IDPROM or hardware errors.

|

CMCC-3-IDPROM_SENSOR

|

3-Error

|

One or more sensor fields from the idprom failed to parse properly because [chars].

|

One or more IDPROM sensors failed to parse. This error most likely occurred because of a checksum failure in the IDPROM.

|

iosxe-chassismgr

|

Examine the logs for IDPROM or hardware errors.

|

CMCC-3-INCOMPATIBLE_STANDBY_SUPERVISOR

|

3-Error

|

Standby supervisor in slot [dec] is not compatible with the Active supervisor; Standby Supervisor will be reloaded.

|

Supervisor found in Standby slot may not be fully compatible with the active supervisor and may cause issues.

|

iosxe-chassismgr

|

Use supervisors with the same specifications to enable High Availablitly features.

|

CMCC-3-LC_FPGA_UPGRADE_FAIL

|

3-Error

|

The FPGA upgrade request for linecard in switch [dec] slot [dec] failed.

|

Upgrade of FPGA on the linecard failed

|

iosxe-chassismgr

|

Reload the card and retry to program the field programmable device. If the card fails to come up please contact TAC

|

CMCC-3-LC_FPGA_UPGRADE_PWR_CYCLE_FAIL

|

3-Error

|

Power cycle failed for the linecard in switch [dec] slot [dec], after FPGA upgrade.

|

Power cycle failed for the linecard after FPGA upgrade.

|

iosxe-chassismgr

|

OIR the card and retry to program the field programmable device. If the card fails to come up please contact TAC

|

CMCC-3-MASTERSHIP_WATCH

|

3-Error

|

Failed to initialize a watch on the active rp because [chars]

|

The cc process has failed to setup a watch on the rp chasfs active-rp property. This error is likely caused by a problem with chasfs as a whole.

|

iosxe-chassismgr

|

Examine the logs to determine the exact reason for the failure.

|

CMCC-3-MESSAGE_RESPONSE

|

3-Error

|

An invalid message response was received because [chars]

|

An invalid message response was received. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMCC-3-NETWORK_CLOCK_CAL_FAIL

|

3-Error

|

The SIP network clock jitter attenuator calibration fails

|

The SIP network clock jitter attenuator calibration can not complete within certain time. This would incur some SPA LOS alarms or other error events for some SPA port types.

|

iosxe-chassismgr

|

Restart the SIP

|

CMCC-3-NETWORK_CLOCK_CAL_START

|

3-Error

|

The SIP network clock jitter attenuator is calibrating

|

The SIP network clock jitter attenuator is calibrating after device initilization stage.

|

iosxe-chassismgr

|

Restart the SIP if SPA LOS alarms are seen after this.

|

CMCC-3-NETWORK_CLOCK_DH

|

3-Error

|

The SIP network clock jitter attenuator has entered digital holdover

|

A SIP network clock jitter attenuator has entered digital holdover mode and certain SPAs may report LOS alarms.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-3-NETWORK_CLOCK_LOS

|

3-Error

|

The SIP network clock jitter attenuator has lost signal

|

A SIP network clock jitter attenuator has lost signal from the WAN PLL and certain SPAs may report LOS alarms.

|

iosxe-chassismgr

|

Restart the SIP.

|

CMCC-3-PLIM_DETACH

|

3-Error

|

The PLIM has failed detachment from software because [chars]

|

The physical layer interface module (PLIM) failed to detach from software. This error could be caused by a hardware defect or a PLIM driver defect.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-PLIM_RESTART

|

3-Error

|

The PLIM has failed to restart because [chars]

|

The physical layer interface module (PLIM) failed to restart during SIP MDR. This error could be caused by a hardware defect or a PLIM driver defect.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-PLIM_STATUS

|

3-Error

|

A PLIM driver informational error [chars], block %x count %x

|

A physical layer interface module (PLIM) HyperTransport (HT) driver I/O has failed. This error could be caused by a hardware defect or an HT driver defect.

|

iosxe-chassismgr

|

Examine the logs for PLIM or hardware errors.

|

CMCC-3-SCOOBY_ILAK_FAIL

|

3-Error

|

Failed to bringup the Interlaken interface. Cause: [chars]

|

Interlaken Rx or Tx failed for this card. This error could be caused by a hardware or software driver defect.

|

iosxe-chassismgr

|

Reload the Linecard. If the problem still persists, replace the Linecard.

|

CMCC-3-SIP_MDR_FAIL

|

3-Error

|

The SIP failed Minimal Disruptive Restart because [chars]

|

The SIP failed Minimal Disruptive Restart. Minimal Disruptive Restart process is aborted and an attempt will be made to recover the SIP by resetting the SIP hardware.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-SPA_HOTSWAP_CKT_FAIL

|

3-Error

|

SPA on bay [dec] has tripped the Hot Swap Circuit during power-up.

|

The Hot Swap Circuit for te SPA bay has been tripped. This error could be caused by bad SPA hardware.

|

iosxe-chassismgr

|

Examine the CMCC and PSM OIR logs. Verify whether the recovery reload could bring up the SPA

|

CMCC-3-SPA_MDR_FAIL

|

3-Error

|

The SPA in bay [dec] failed Minimal Disruptive Restart because [chars]

|

The SPA in bay %u failed Minimal Disruptive Restart. Minimal Disruptive Restart process is aborted and an attempt will be made to recover the SPA by resetting the SPA hardware.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-SPA_ONLINE_REQ_TERMINATE

|

3-Error

|

The online request for SPA in subslot [dec]/[dec] was terminated because [chars]

|

The online request for SPA in subslot %d/%u was terminated.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-SPA_PSEUDO_HARD_OIR_VFT_NOT_IMPLEMENTED

|

3-Error

|

The PSEUDO OIR VFT is not implemented for bay [dec]

|

The pseudo OIR vft not implemented for this platform

|

iosxe-chassismgr

|

Do nothing

|

CMCC-3-SPA_SOFT_STOP_FAIL

|

3-Error

|

The SPA in bay [dec] could not be soft stopped because [chars]

|

The SPA in bay %u could not be soft stopped. An attempt will be made to recover the SPA by resetting the SPA hardware.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-SSD_PIDA_OIR

|

3-Error

|

Hot insertion/removal of SSD module in [dec]/[dec] not supported. Please reload the router with SSD module installed in bay 3

|

Hot swapping of SSD is not supported

|

iosxe-chassismgr

|

Reload the router with SSD module installed in bay 3.

|

CMCC-3-STANDBY_EOBC_LINK_ERROR

|

3-Error

|

Standby EOBC link error detected.

|

Standby EOBC link error: either link state is down, or duplexity is not full, or speed is not 1Gbps.

|

iosxe-chassismgr

|

Examine the system hardware. Re-seat and securely screw in all FRUs. If the problem persists, please contact TAC support.

|

CMCC-3-UNKNOWN_3RDPARTY_MODULE

|

3-Error

|

Unknown 3rd-party module was inserted in subslot [dec]/[dec]. please check whether the 3rdparty-mode is configured for this subslot

|

Unknown 3rd-party module was inserted in the given subslot.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMCC-3-UNKNOWN_SPA_LC

|

3-Error

|

Unknown SPA was inserted in slot [dec]

|

Unknown SPA was inserted in the given slot.

|

iosxe-chassismgr

|

Remove the unsupported SPA line card and upgrade the software as needed.

|

CMCC-3-UNSUPPORTED_LC_TYPE

|

3-Error

|

An unsupported card of type [chars] is inserted in slot [dec] of the chassis. Remove the card from the chassis or upgrade to an image which supports the card

|

Unsupported line card was inserted in the given slot.

|

iosxe-chassismgr

|

Remove the unsupported SPA line card and upgrade the software as needed.

|

CMCC-5-C9400X_LC

|

5-Notice

|

C9400X-SUP-2 supports 240G per slot with [chars] installed in Slot [dec]

|

Informational message that 480G Linecard is installed in the chassis with Supervisor card that supports only 240G per slot.

|

iosxe-chassismgr

|

Informational notification. No action is required.

|

CMCC-5-CMCC_EZMAN_HB_MISS_EXCEED

|

5-Notice

|

CMCC Missed [dec] Heartbeats from EZMAN, Reloading the Line Card

|

CMCC Monitors the Health of the EZMAN by keeping a track of the Heartbeat messages. In case the EZMAN gets stuck in a event under watchdog disable context (sw_wdog_disbale), then the CMCC will stop getting these updates. The CMCC after a certain period of time would reset the card, since EZMAN is unresponsive

|

asr1k-ether-lc

|

Reload the card, a software initated to restart the EZMAN

|

CMCC-5-SERDES_BLOCK_EVENT

|

5-Notice

|

A SerDes link informational error [chars], block %x count %x

|

A serial bridge I/O event has occurred. This event is not serious but is logged for diagnostic purposes.

|

iosxe-chassismgr

|

No user action is required.

|

CMCC-5-SERDES_RX_RESET_EVENT

|

5-Notice

|

Interlaken Rx Alignment Status [chars], Retry Count [dec]

|

Rx Sync Failed for Interlaken, Status Timer Expired. So, Resetting the Rx Interlaken Core

|

asr1k-chassismgr

|

No user action is required.

|

CMCC-5-SPA_MDR_DONE

|

5-Notice

|

SPA[dec] completed Minimal Disruptive Restart

|

Informational message that the Minimal Disriptive Restart of a particular SPA has completed.

|

iosxe-chassismgr

|

Informational notification. No action is required.

|

CMCC-5-SPA_MDR_INIT

|

5-Notice

|

SPA[dec] initiated Minimal Disruptive Restart

|

Informational message that the Minimal Disriptive Restart of a particular SPA has begun.

|

iosxe-chassismgr

|

Informational notification. No action is required.

|

CMCC-6-FLOW_CONTROL_OTHER

|

6-Information

|

Flow control error seen, Cause [chars]

|

Flow control error is detected in the FPGA

|

iosxe-chassismgr

|

Appropriate action is taken in software to correct this error. If the problem persists, the MIP100 hardware may need to be replaced.

|

CMCC-6-FRU_HWPRG_UPG_ADM1266_CFG_SUCCESS

|

6-Information

|

Hardware programmable ADM1266 Configurations on [chars] in slot [chars] were successfully programmed.

|

The hw-programmable ADM1266 configuration was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_LMK03328_CFG_RESET

|

6-Information

|

Hardware programmable LMK03328 Configurations on [chars] in slot [chars] were successfully partially programmed, please reload it to continue programming.

|

The hw-programmable LMK03328 configuration was partially upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_LMK03328_CFG_SUCCESS

|

6-Information

|

Hardware programmable LMK03328 Configurations on [chars] in slot [chars] were successfully programmed.

|

The hw-programmable LMK03328 configuration was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_PSOC_PREPARE

|

6-Information

|

Hardware programmable PSOCs on [chars] in slot [chars] were set in the golden mode. The card will reload to finish the upgrading

|

The hw-programmable PSOCs were set in the golden mode for FPD

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_PSOC_START

|

6-Information

|

Hardware programmable PSOCs on [chars] in slot [chars] are upgrading, please don't reload or power-cycle this card. It will take about 2 mins to finish.

|

The hw-programmable PSOC is upgrading

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_PSOC_SUCCESS

|

6-Information

|

Hardware programmable PSOCs on [chars] in slot [chars] were successfully programmed. The card will reload to make new firmware work.

|

The hw-programmable PSOC was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_TPS40422_CFG_RESET

|

6-Information

|

Hardware programmable TPS40422 Configurations on [chars] in slot [chars] were successfully partially programmed, please reload it to continue programming.

|

The hw-programmable TPS40422 configuration was partially upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_HWPRG_UPG_TPS40422_CFG_SUCCESS

|

6-Information

|

Hardware programmable TPS40422 Configurations on [chars] in slot [chars] were successfully programmed.

|

The hw-programmable TPS40422 configuration was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_IOFPGA_UPG_START

|

6-Information

|

Field programmable device on [chars] in slot [dec] is being upgraded. It will take about 2 mins to finish the upgrade. Please do not reload or power-cycle this card while upgrade is in progress.

|

The field programmable device on the FRU is upgrading

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMCC-6-FRU_LC_UPGRADE_REQD

|

6-Information

|

Found mismatch between the Line card FPGA versions bundled in Software and programmed in Hardware in slot [dec]. FPGA version bundled in SW: %x, present in HW: %x. To upgrade the FPGA to version bundled in SW, perform physical OIR of the line card or run the CLI: hw-module subslot <slot>/<SPA no.> oir power-cycle

|

New FPGA is bundled in SW. FPGA upgrade is needed.

|

iosxe-chassismgr

|

To upgrade to latest FPGA, do physical OIR Line card or do Pseudo OIR of the line card using CLI: hw-module subslot <slot>/<SPA no.> oir power-cycle; To view the present FPGA versions in chassis, use the CLI: show firmware version all

|

CMCC-6-FRU_UPGRADE_REQD

|

6-Information

|

Slot [dec] needs firmware upgrade. Firmware upgrade is traffic impacting. To perform firmware upgrade use any of the 3 options: Option 1: Perform physical removal and insertion of the line card. Option 2: Run the <CLI> 'hw-module subslot [dec]/0 oir power-cycle' </CLI>. Option 3: Perform manual upgrade using <CLI> 'upgrade hw-programmable all filename bootflash: all' </CLI>. Use <CLI>'show firmware version all'</CLI> to know the mismatch

|

New version bundled in Software & Current Hardware running version is not latest. upgrade is needed. please follow the options provided

|

iosxe-chassismgr

|

To perform firmware upgrade use any of the 3 options: Option 1: Perform physical removal and insertion of the line card Option 2: Run the <CLI> 'hw-module subslot <slot>/0 oir power-cycle' </CLI> Option 3: Perform manual upgrade using <CLI> 'upgrade hw-programmable all filename bootflash: all' </CLI> Use <CLI>'show firmware version all'</CLI> to know the mismatch

|

CMCC-6-FRU_VER_MISMATCH

|

6-Information

|

[chars]: Found mismatch between the versions bundled in Software and programmed in Hardware in slot [dec]. Version Present in HW: %x, Version present in SW Bundle: %x.

|

New FW is bundled in SW. FW upgrade is needed.

|

iosxe-chassismgr

|

To perform firmware upgrade use any of the 3 options: Option 1: Perform physical removal and insertion of the line card Option 2: Run the <CLI> 'hw-module subslot <slot>/0 oir power-cycle' </CLI> Option 3: Perform manual upgrade using <CLI> 'upgrade hw-programmable all filename bootflash: all' </CLI> Use <CLI>'show firmware version all'</CLI> to know the mismatch

|

CMCC-6-LC_FPGA_UPGRADE_NOT_REQUIRED

|

6-Information

|

FPGA version on linecard in switch [dec] slot [dec] is 0x%x

|

Upgrade of FPGA on the linecard is not required.

|

iosxe-chassismgr

|

No action required.

|

CMCC-6-LC_FPGA_UPGRADE_PWR_CYCLE_DONE

|

6-Information

|

Power cycled the linecard in switch [dec] slot [dec], after FPGA upgrade.

|

Power cycled the linecard after FPGA upgrade.

|

iosxe-chassismgr

|

No action required.

|

CMCC-6-LC_FPGA_UPGRADE_START

|

6-Information

|

Linecard fpga device in switch [dec] slot [dec] is being upgraded. It will take about 5 mins to complete the upgrade Linecard will power-cycled automatically during this process. Please do not reload or power-cycle the linecard when upgrade is in progress

|

The fpga device on the linecard is upgrading

|

iosxe-chassismgr

|

No action required.

|

CMCC-6-LC_FPGA_UPGRADE_SUCCESS

|

6-Information

|

Successfully upgraded the field programmable device on linecard in switch [dec] slot [dec]. The line card will be power cycled

|

Upgrade field programmable device was successful on the given FRU. Linecard needs to be power-cycled or removed and re-inserted for upgrade to take effect.

|

iosxe-chassismgr

|

Line card needs to be power cycled or removed and re-inserted for the upgrade to take effect.

|

CMCC-6-MGMT_SFP_INSERT

|

6-Information

|

transceiver module inserted in [chars]

|

The online insertion and removal (OIR) facility detected a newly inserted transceiver module for the interface specified in the error message.

|

iosxe-chassismgr

|

No action required.

|

CMCC-6-MGMT_SFP_REMOVED

|

6-Information

|

Transceiver module removed from [chars]

|

The online insertion and removal (OIR) facility detected the removal of a transceiver module from the interface specified in the error message.

|

iosxe-chassismgr

|

No action required.

|

CMCC_CBR-4-PROC_DOWN

|

4-Warning

|

Process [chars] is down

|

A process on the given FRU went down

|

iosxe-chassismgr

|

Check the logs on the FRU for exact cause. If cause is not known please contact TAC

|

CMCC_CBR-4-PROC_RESTART

|

4-Warning

|

Process [chars] restarted. Please undo and redo any config changes made during process restart

|

A process on the given FRU was restarted

|

iosxe-chassismgr

|

Check the logs on the FRU for exact cause. If cause is not known please contact TAC

|

CMCC_LED-6-BEACON_LED_TURNED

|

6-Information

|

Slot [dec] Beacon LED turned [chars]

|

Beacon LED turned ON/OFF. This is a notification message only.No action is required.

|

iosxe-chassismgr

|

This is a notification message only. No action is required.

|

CMDMA-2-FPGA_DOWNLOAD_FAILED

|

2-Critical

|

Critical Error is detected while downloading the FPGA. After this card will reboot.

|

Due to timing issue in DMA sometime FPGA download failure is seen

|

iosxe-chassismgr

|

Contact your Cisco technical support representative and provide the system report and crash file.

|

CMDMA-6-FPGA_DOWNLOAD_INFO

|

6-Information

|

[chars] fpga DMA download [chars]

|

This is informative message about the start/complete of the fpga DMA download

|

iosxe-chassismgr

|

No action required

|

CMEM-3-SENSOR_INIT_FAILED

|

3-Error

|

Sensor ([chars]) initialization failed due to [chars].

|

This error indicates that environmental monitor software cannot initialize the sensor. The software will not register and monitor this sensor. This could occur when the IDPROM has a bad I2C address for this sensor.

|

iosxe-binos-utils

|

LOG_STD_RECUR_ACTION

|

CMEM-4-OBFL_INIT_FAILED

|

4-Warning

|

OBFL initialization failed.

|

This error indicates the OBFL dedicated filesystem is not mounted. OBFL diagnostic information will not be retained for customer troubleshooting.

|

iosxe-binos-utils

|

LOG_STD_RECUR_ACTION

|

CMFC-0-CHASFS_PROPERTY_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly created.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMFC-0-CHASFS_PROPERTY_SET

|

0-Emergency

|

Failed to write chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property failed to write.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMFC-3-IDPROM_ACCESS

|

3-Error

|

Failed to access or process IDPROM '[chars]': [chars]

|

Failed access or process an IDPROM. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMFP-0-CPLD_INITIALIZATION

|

0-Emergency

|

CPLD initialization has failed because [chars]

|

The CPLD has failed to initialize. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the hardware and CPLD driver logs and see if the logs provide information about a correctable problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMFP-0-CPLD_IOCTL

|

0-Emergency

|

A CPLD driver I/O control has failed because [chars]

|

A complex programmable logic device (CPLD) I/O driver control has failed. This error could be caused by a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the logs for CPLD driver and hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information

|

CMFP-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMFP-0-SPI4_MUX_HALT

|

0-Emergency

|

SPI4 MUX driver has detected a critical error [chars]

|

A SPI4 MUX driver has failed or detected a critical hardware fault. This could be due to a hardware defect or driver defect.

|

iosxe-chassismgr

|

The only corrective action is to restart the FP

|

CMFP-2-BAD_ID_HW

|

2-Critical

|

Failed Identification Test in [chars]. The module [chars] may not be a genuine Cisco product. Cisco warranties and support programs only apply to genuine Cisco products. If Cisco determines that your insertion of non-Cisco memory, WIC cards, AIM cards, Network Modules, SPA cards, GBICs or other modules into a Cisco product is the cause of a support issue, Cisco may deny support under your warranty or under a Cisco support program.

|

Hardware in the specified location could not be identified as a genuine Cisco product

|

cbr-platform-infra

|

Replace the hardware with a genuine Cisco product. If this message recurs, contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMFP-2-FPGA_DOWNLOAD_FAILED

|

2-Critical

|

Critical Error is detected while downloading the FPGA. After this card will reboot.

|

Due to timing issue in DMA sometime FPGA download failure is seen

|

iosxe-chassismgr

|

Contact your Cisco technical support representative and provide the system report and crash file.

|

CMFP-2-UADP_EVENT

|

2-Critical

|

UADP EVENT (ASIC #[dec] [chars])

|

Unified Access Datapath ASIC Event

|

iosxe-chassismgr

|

Copy the message exactly as it appears on the console or in the system log.

|

CMFP-3-CPLD_ECSR_ERROR

|

3-Error

|

An error has been detected on the ECSR bus

|

An error has been detected on the ECSR bus. This may cause problems when accessing the fowarding processor

|

iosxe-chassismgr

|

Some of these errors are catastrophic and others are not. If the FRU did not restart assume corrective action was taken. Please check the chassis-manager logs for errors.

|

CMFP-3-CPLD_ERP_ERROR

|

3-Error

|

An error has been detected on the ERP bus (cause [dec], phase [dec])

|

An error has been detected on the ERP bus. This may cause problems when accessing the fowarding processor

|

iosxe-chassismgr

|

Some of these errors are catastrophic and others are not. If the FRU did not restart assume corrective action was taken. Please check the chassis-manager logs for errors.

|

CMFP-3-DDR_SINGLE_BIT_ERROR

|

3-Error

|

Single-bit DRAM ECC error: mme: [dec], sbe: [dec], address: 0x%08X, pid: [dec], name: [chars]

|

A single-bit data corruption error has occurred in the forwarding processor (FP).

|

iosxe-chassismgr

|

These errors are self-correcting. If the problem persists, the FP hardware may need to be replaced.

|

CMFP-3-DPP_MAC_LINK_ERROR

|

3-Error

|

DPP Mac Link failed [chars]

|

One or more Mac links of DPP blocks failed. It could be because of a configuration error or hardware failure.

|

iosxe-chassismgr

|

Note the time of the error message and examine show hardware platform cman fp for detailed Report.

|

CMFP-3-DPP_SERDES_SYNC_ERROR

|

3-Error

|

UADP fabric interface synchronisation [chars]

|

One of more UADP fabric interface Serdes failed to sync, This could be due to a hardware defect.

|

iosxe-chassismgr

|

No action is required.

|

CMFP-3-FPGA_IMG_ABSENT

|

3-Error

|

FPGA image is absent please contact Cisco technical support representative.

|

Due to corruption is file system FPGA images are deleted.

|

iosxe-chassismgr

|

Contact your Cisco technical support representative and provide the tracelogs.

|

CMFP-3-HB_TIMEOUT

|

3-Error

|

Periodic Heartbeat message from RP timed out.

|

RP sends periodic heartbeat message to the ESP. The ESP did not receive this heartbeat message for last timeout period.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMFP-3-HT_FATAL_ERROR

|

3-Error

|

Failed to initialize the HyperTransport interface to the QFP

|

The HyperTransport interface to the QFP failed to initialize completely. Software will restart the ESP to recover

|

iosxe-chassismgr

|

No action is required.

|

CMFP-3-IDPROM_ACCESS

|

3-Error

|

Failed access or process an IDPROM because [chars]

|

Access to an IDPROM failed due to a hardware or software defect, or incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the system logs for IDPROM and hardware errors. Copy the error message and related information exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered nformation.

|

CMFP-3-IDPROM_SENSOR

|

3-Error

|

One or more sensor fields from the idprom failed to parse properly because [chars].

|

Output from the IDPROM sensors failed to parse, commonly caused by a checksum failure in the IDPROM.

|

iosxe-chassismgr

|

Examine the system logs for IDPROM and hardware errors. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMFP-3-MASTERSHIP_UPDATE

|

3-Error

|

An error ([chars]) has occurred while communicating the mastership role of this FP to the CPP. The FP is currently [chars]

|

An error occurred while communicating a change in the state (Active, Active with a Standby, or Standby) of the forwarding processor (FP). The error can cause an inconsistency of expected states between FPs and could affect the replication of state between the FPs.

|

iosxe-chassismgr

|

Examine the system logs for errors. This error is usually temporary.

|

CMFP-3-MASTERSHIP_WATCH

|

3-Error

|

Failed to initialize a watch on the active rp because [chars]

|

The fp process has failed to setup a watch on the rp chasfs active-rp property. This error is likely caused by a problem with chasfs as a whole.

|

iosxe-chassismgr

|

Examine the logs to determine the exact reason for the failure.

|

CMFP-3-N2_DDR_MBE

|

3-Error

|

The encryption processor has detected an uncorrectable multi-bit error in memory at address [dec]

|

The encryption processor has detected an uncorrectable multi-bit in memory. This could be due to a hardware defect.

|

iosxe-chassismgr

|

Examine the logs for encryption processor hardware errors.

|

CMFP-3-N2_FATAL_ERROR

|

3-Error

|

An error has been detected on encryption processor: type [chars]

|

An error has been detected on encryption processor.

|

iosxe-chassismgr

|

Please check the chassis-manager logs for errors.

|

CMFP-3-N2_INPUT_EXCEPT

|

3-Error

|

Crypto device overloaded. : type [chars]: 0x%08X

|

An exception has been detected on encryption processor.

|

iosxe-chassismgr

|

Please lower crypto traffic rate. If the error still happens, encryption processor may stop processing. Need to reload ESP.

|

CMFP-3-OCT_DRV_ERROR

|

3-Error

|

An error has been detected on encryption processor: [chars]: [chars]

|

An error has been detected on encryption processor.

|

iosxe-chassismgr

|

Please check the chassis-manager logs for errors.

|

CMFP-3-SBUS_FATAL_ERROR

|

3-Error

|

SBUS Controller not responding, bringing down [chars]

|

Spico SBUS controller fails to repsond, This could be due to a hardware defect. Reset the CHIP

|

iosxe-chassismgr

|

No action is required.

|

CMFP-3-SIF_SERDES_SYNC_ERROR

|

3-Error

|

Sif Serdes Sync Failed for Supervisor Failure Bitmap 0x%x

|

One of more Supervisor ASIC Sif Serdes failed to sync, This could be due to a hardeware defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the show hardware platform cman fp for detailed Sif Serdes Report.

|

CMFP-3-SPI4_MUX_STATUS

|

3-Error

|

SPI4 MUX driver has detected a informational error [chars] (occurred [dec] time(s))

|

A SPI4 MUX driver has failed or detected a information hardware fault. This could be due to a hardware defect or driver defect.

|

iosxe-chassismgr

|

Examine the logs for SPI4 MUX and hardware errors.

|

CMFP-3-STANDBY_EOBC_LINK_ERROR

|

3-Error

|

Standby EOBC link error detected.

|

Standby EOBC link error: either link state is down, or duplexity is not full, or speed is not 1Gbps.

|

iosxe-chassismgr

|

Examine the system hardware. Re-seat and securely screw in all FRUs. If the problem persists, please contact TAC support.

|

CMFP-6-CRYPTO_MODULE

|

6-Information

|

Crypto Hardware Module is [chars]

|

The log is to indicate whether Crypto Hardware Module IPSECHW is physically inserted in the chassis.

|

iosxe-chassismgr

|

No action is required.

|

CMFP-6-DPP_SERDES_SYNC

|

6-Information

|

UADP fabric interface synchronisation [chars]

|

The log is to indicate UADP fabric interface Serdes Sync succeeded during intialization of setup.

|

iosxe-chassismgr

|

No action is required.

|

CMFP-6-N2_DRV_UPDATE

|

6-Information

|

Hardware crypto device disabled. [chars]: [chars]

|

A crypto device driver has failed or detected a hardware fault. This could be due to a hardware defect or driver defect.

|

iosxe-chassismgr

|

The only corrective action is to restart the ESP

|

CMLIB-2-IDPROM_INVALID

|

2-Critical

|

Invalid IDPROM assembly number 0x%04X. IDPROM update required

|

IDPROM assembly number is not supported.

|

iosxe-chassismgr

|

IDPROM update is required

|

CMLIB-3-THROUGHPUT_VALUE_APPLY_FAILED

|

3-Error

|

Throughput [chars] [chars] - failed to persist throughput of [chars] kbps. Error: [chars]

|

Status indicating that a failure was observed during the writing of the throughput to persistent store. The error reason may shed light on the cause. The throughput value may have be used to configure the CPP hardware.

|

iosxe-csl

|

Examine the ios, chassis-manager and license-manager logs for possible clues.

|

CMLIB-3-THROUGHPUT_VALUE_SETUP_FAILED

|

3-Error

|

Throughput [chars] [chars], throughput set to [chars] kbps. Error: [chars]

|

Status indicating that a failure was observed during the setup of the throughput. The error reason may shed light on the cause. The set value is used to configure the CPP hardware.

|

iosxe-csl

|

Examine the ios, chassis-manager and license-manager logs for possible clues.

|

CMLIB-4-FW_CHECK

|

4-Warning

|

slot [chars]: [chars] current firmware version is [chars], while the minimum required version is [chars]. Please upgrade it to minimum required version or higher.

|

Firmware version in the specified location is lower than minimum required version

|

iosxe-chassismgr

|

Upgrade firmware version to latest.

|

CMLIB-6-THROUGHPUT_VALUE

|

6-Information

|

Throughput [chars] [chars], throughput set to [chars] kbps

|

Status indicating whether appropriate throughput is found or enabled and ensuring the value is used to configure the CPP hardware.

|

iosxe-csl

|

No user action is necessary. This is an informational message indicating that the throughput is configured.

|

CMRP-0-CHASFS_LOCATION_TRANSLATE

|

0-Emergency

|

Failed to translate a location to a chasfs object name because [chars]

|

The chassis manager failed to translate a location to a chasfs object name.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_OBJECT_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] because [chars]

|

The hardware failed to create a chassis filesystem object.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_OBJECT_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] not present.

|

A chassis filesystem object expected to be present is not. This could be due to a software defect or filesystem failure.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_OBJECT_WATCH

|

0-Emergency

|

Failed to watch chassis filesystem object [chars] because [chars]

|

A chassis filesystem object was not watched because of the reason stated in the error message.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_PROPERTY_CREATE

|

0-Emergency

|

Failed to create chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly created.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_PROPERTY_GET

|

0-Emergency

|

Failed to read chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property was not properly read by the system.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_PROPERTY_NOT_PRESENT

|

0-Emergency

|

Expected chassis filesystem object [chars] property [chars] not present.

|

A chassis filesystem object property expected to be present is not. This could be due to a software defect or filesystem failure.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASFS_PROPERTY_SET

|

0-Emergency

|

Failed to write chassis filesystem object [chars] property [chars] because [chars]

|

A chassis filesystem property failed to write.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASSIS_ID

|

0-Emergency

|

Error while updating chassis id, Error: [chars]

|

The chassis Id is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASSIS_STATUS

|

0-Emergency

|

Failed to get chassis hardware status because [chars]

|

The system failed to get the chassis hardware status.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for CPLD driver or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CHASSIS_TYPE

|

0-Emergency

|

The chassis type [chars] is invalid.

|

The chassis type is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CLOCK_MASTERSHIP_SET

|

0-Emergency

|

Failed to set CLOCK mastership because [chars]

|

The router failed to establish CLOCK mastership.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CPLD_INITIALIZATION

|

0-Emergency

|

The RP CPLD has failed initialization because [chars]

|

The RP CPLD has failed to initialize. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the hardware and CPLD driver logs and see if the logs provide information about a correctable problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-CPLD_IOCTL

|

0-Emergency

|

A CPLD driver I/O control has failed because [chars]

|

A CPLD driver I/O control has failed. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Examine the hardware and CPLD driver logs and see if the logs provide information about a correctable problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-DDR_INITIALIZATION

|

0-Emergency

|

The RP DDR has failed initialization because [chars]

|

The RP DDR has failed to initialize. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for DDR or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-EHSA_INITIALIZATION

|

0-Emergency

|

EHSA initialization has failed because [chars]

|

EHSA has failed initialization. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for EHSA and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-EHSA_STATE_GET

|

0-Emergency

|

Failed to get EHSA state because [chars]

|

Failed to get EHSA state. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for EHSA and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-EHSA_STATE_SET

|

0-Emergency

|

Failed to set EHSA state because [chars]

|

Failed to set EHSA state. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for EHSA and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-FP_MASTERSHIP_SET

|

0-Emergency

|

Failed to set FP mastership because [chars]

|

The router failed to establish ESP mastership.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-HT_INITIALIZATION

|

0-Emergency

|

The RP HyperTransport has failed initialization because [chars]

|

The RP HyperTransport has failed initialization. This could be due to a hardware defect or HT driver defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for HT driver and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-HT_IOCTL

|

0-Emergency

|

A RP HyperTransport driver I/O control has failed because [chars]

|

A RP HyperTransport driver I/O has failed. This could be due to a hardware defect or HT driver defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for HT driver and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-I2C_INITIALIZATION

|

0-Emergency

|

The RP I2C has failed initialization because [chars]

|

The RP I2C has failed to initialize. These components provide low-level communications between the RP and the other cards in the system.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for I2C errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-INTERNALS_INITIALIZATION

|

0-Emergency

|

Failed to initialize internal state because [chars]

|

The system failed to initilize the internal state for the reason mentioned in the error message.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-INTERNAL_HW_SHUTDOWN

|

0-Emergency

|

Internal unrecoverable error condition was detected. System is being reset.

|

Internal unrecoverable error condition was detected, and so the system was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-0-INVALID_ARGUMENT

|

0-Emergency

|

A system function was given an invalid argument.

|

A system function was given an invalid argument. This is due to a software defect.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-IPC_CONNECTION_INVALID

|

0-Emergency

|

An IPC connection has invalid state.

|

An IPC connection has an invalid state. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-IPC_CONNECT_MASTER

|

0-Emergency

|

IPC connection to the active RP failed because [chars]

|

IPC connection to the active RP failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-IPC_CONNECT_REMOTE_IOS

|

0-Emergency

|

IPC connection to a remote IOSd failed because [chars]

|

IPC connection to a remote IOSd failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-IPC_INITIALIZATION

|

0-Emergency

|

IPC initialization failed because [chars]

|

IPC initialization failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-MESSAGE_REGISTER

|

0-Emergency

|

Failed to register with active RP because [chars]

|

The active RP failed to register.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-MESSAGE_RELAY

|

0-Emergency

|

Failed to relay a message because [chars]

|

Failed to relay a message. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-MESSAGE_RESPONSE

|

0-Emergency

|

An invalid message response was received because [chars]

|

An invalid message response was received. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-MQIPC_ADVANCE

|

0-Emergency

|

Failed to advance MQIPC queue because [chars]

|

The MQIPC initialization failed.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-MQIPC_INITIALIZATION

|

0-Emergency

|

MQIPC initialization failed because [chars]

|

MQIPC initialization failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-PEER_TABLE

|

0-Emergency

|

A peer table initialization or maintenance function failed because [chars]

|

A peer table initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-PLATFORM_FAMILY_TYPE

|

0-Emergency

|

The platform family type [chars] is invalid.

|

The platform family type is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-PWR_FAULT_INITIALIZATION

|

0-Emergency

|

Power fault monitor initialization has failed because [chars]

|

The power fault monitor has failed to initialize.

|

iosxe-chassismgr

|

Note the time of the error message and examine the Chassis Manager logs. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-RESOLVE_FRU

|

0-Emergency

|

Failed to determine [chars] card because [chars]

|

The router failed to determine a FRU state.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-RESOURSE

|

0-Emergency

|

Resource allocation failed in [chars] because [chars]

|

The system is unable to allocate the requested resource.

|

iosxe-chassismgr

|

In most cases, this message is seen as a result of a temporary resource issue. Retry the request for the resource when the system is experiencing lower traffic volumes. If the message persists, reload the router using the reload command.

|

CMRP-0-ROLE_ADDRESS_UPDATE

|

0-Emergency

|

Failed to update role-based EOBC IP addresses because [chars].

|

The system failed to update a role-based EOBC IP address for the reason stated in the message line.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SERDES_INITIALIZATION

|

0-Emergency

|

The RP Serial Bridge ASIC has failed initialization because [chars]

|

The RP Serial Bridge ASIC has failed to initialize. This could be due to a hardware defect, software driver defect or improper internal configuration.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge ASIC and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SERDES_INTERRUPT_DISPATCH

|

0-Emergency

|

Serial Bridge interrupt dispatch error: [chars]

|

Failed to dispatch an error interrupt from the Serial Bridge. This could be due to a software defect or inconsistent internal state.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SERDES_IOCTL

|

0-Emergency

|

A Serial Bridge driver I/O control has failed because [chars]

|

A Serial Bridge driver I/O control has failed. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge driver or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SERVICES_INITIALIZATION

|

0-Emergency

|

Failed to initialize general application services because [chars]

|

The system failed to initialize application services.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SIGNAL_INITIALIZATION

|

0-Emergency

|

Failed to initialize signals because [chars]

|

The system failed to initialize signals.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SLOTS_INITIALIZATION

|

0-Emergency

|

Failed to initialize chassis slot information because [chars]

|

The system failed to initialize the chassis slot information.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM or software errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SLOT_INVALID

|

0-Emergency

|

A card absolute slot number cannot be determined for this chassis type

|

An absolute slot number is invalid. This could be due to a software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM or software errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-SYSPAGE_WRITE_ERROR

|

0-Emergency

|

The syspage chassis-type write has failed because [chars]

|

The syapge chassis-type write failed. This could be due to a software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the Chassis Manager logs. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-UIPEER_CREATE

|

0-Emergency

|

Failed to create user interface peer.

|

The system failed to create a user interface peer.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-0-WANPLL_INITIALIZATION

|

0-Emergency

|

The RP WAN PLL has failed initialization because [chars]

|

The RP WAN PLL has failed to initialize. This could be due to a hardware or software driver defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for WAN PLL or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-2-ACT2_UDI_DATA_INVALID

|

2-Critical

|

The act2 udi secure area format mismatch with unsecure area

|

This Router may not have been manufactured by Cisco or with Cisco's authorization. This product may contain software that was copied in violation of Cisco's license terms. If your use of this product is the cause of a support issue, Cisco may deny operation of the product, support under your warranty or under a Cisco technical support program such as Smartnet. Please contact Cisco's Technical Assistance Center for more information.

|

cbr-platform-infra

|

Replace the current product with a Cisco authorised product. If this message recurs, contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMRP-2-BAD_ID_HW

|

2-Critical

|

Failed Identification Test in [chars]. The module [chars] may not be a genuine Cisco product. Cisco warranties and support programs only apply to genuine Cisco products. If Cisco determines that your insertion of non-Cisco memory, WIC cards, AIM cards, Network Modules, SPA cards, GBICs or other modules into a Cisco product is the cause of a support issue, Cisco may deny support under your warranty or under a Cisco support program.

|

Hardware in the specified location could not be identified as a genuine Cisco product

|

cbr-platform-infra

|

Replace the hardware with a genuine Cisco product. If this message recurs, contact your Cisco technical support representative and provide the representative with the gathered information.

|

CMRP-2-CRYPTOGRAPHIC_HW_MISMATCH

|

2-Critical

|

ESP[dec] does not support strong cryptography. Chassis will reload.

|

IOS software featuring strong cryptography is invalid for use with any non-strong-cryptography Embedded Service Processor. The router node will reload if this combination is encountered.

|

iosxe-chassismgr

|

Install a non-strong-cryptography image of the RP IOS package or replace the indicated Embedded Service Processor with one that supports strong-cryptography

|

CMRP-2-FRU_CPLD_INCOMPATIBLE

|

2-Critical

|

[chars] in slot [chars] has been held in reset as its CPLD firmware version is incompatible with [chars]

|

This FRU requires a newer CPLD firmware to function properly in this chassis

|

iosxe-chassismgr

|

Upgrade the CPLD firmware on this FRU using the <b> upgrade hw-programmable CPLD file <pkg_file> slot <fru_slot> </b> command. Please see http://www.cisco.com/en/US/docs/routers /asr1000/cpld/hw_fp_upgrade.html for more details.

|

CMRP-2-FRU_FPGA_INCOMPATIBLE

|

2-Critical

|

[chars] in slot [chars] has been held in reset as its FPGA firmware version is incompatible with [chars]

|

This FRU requires a newer FPGA firmware to function properly in this chassis

|

iosxe-chassismgr

|

Upgrade the FPGA firmware on this FRU using the <b> upgrade hw-programmable FPGA file <pkg_file> slot <fru_slot> </b> command.

|

CMRP-2-FRU_HWPRG_UPG_FAILED

|

2-Critical

|

Failed to [chars] [chars] hardware programmable on [chars] in [chars].

|

Upgrade hw-programmable failed to upgrade the CPLD/FPGA firmware on the given FRU

|

iosxe-chassismgr

|

Reload the card and retry to program the hw-programmable. If the card fails to come up please contact TAC

|

CMRP-2-FRU_HWPRG_UPG_PSOC_PREPARE

|

2-Critical

|

Hardware programmable PSOCs on [chars] in slot [chars] were set in the golden mode. Please power-cycle or OIR the card to finish the upgrading

|

The hw-programmable PSOCs were set in the golden mode for FPD

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-2-FRU_HWPRG_UPG_PSOC_START

|

2-Critical

|

Hardware programmable PSOCs on [chars] in slot [chars] are upgrading, please don't reload or power-cycle this card. It will take about 10 mins to finish.

|

The hw-programmable PSOC is upgrading

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-2-FRU_HWPRG_UPG_PSOC_SUCCESS

|

2-Critical

|

Hardware programmable PSOCs on [chars] in slot [chars] were successfully programmed. Please power-cycle or OIR the card to make them work

|

The hw-programmable PSOC was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-2-QUAD_SUP_DISABLE_SUPERVISOR

|

2-Critical

|

Exceeded the maximum failure attempts to enable Quad-Sup SVL. Forcing the supervisor in Switch [dec] slot [dec] into reset state. Keeping the supervisor in this state may cause system instability. Please pull out the supervisor and follow the quad sup migration procedure.

|

ICS is booted with quad sup incompatible image

|

iosxe-chassismgr

|

Boot the supervisor in quad sup compatible image

|

CMRP-2-QUAD_SUP_INCOMPATIBLE_SUPERVISOR_PWR_OFF

|

2-Critical

|

Exceeded the maximum failure attempts to enable Quad-Sup SVL. Forcing the supervisor in Switch [dec] slot [dec] into power off state. Keeping the supervisor in this state may cause system instability. Please pull out the supervisor, use 'hw-module switch <switch-num> subslot <slot> oir power-cycle' to power it on back and follow the quad sup migration procedure.

|

ICS is booted with quad sup incompatible image

|

iosxe-chassismgr

|

Boot the supervisor in quad sup compatible image

|

CMRP-2-QUAD_SUP_SW_MISMATCH

|

2-Critical

|

The Peer supervisor in Switch [dec] Slot [dec] is not reachable, one of the reason could be, Supervisor booting with quad-sup incompatible image. Continuing in this state could lead to undesirable behaviour. To recover from this state, boot the supervisor in Quad-SUP compatible image by following the migration procedure.(Attempt : [dec] of 5)

|

ICS is booted with quad sup incompatible image

|

iosxe-chassismgr

|

Boot the supervisor in quad sup compatible image or contact TAC

|

CMRP-2-QUAD_SUP_UPLINK_SVL_SUPERVISOR_PWR_OFF

|

2-Critical

|

Supervisor in Switch [dec] Slot [dec] is booted when stackwise-virtual configured over supervisor ports which is unsupported. Keeping the supervisor in this state may cause system instability. Forcing the supervisor into power off state. Please pull out the supervisor, use 'hw-module switch <switch-num> subslot <slot> oir power-cycle' to power it on back and follow the quad sup migration procedure.

|

ICS is booted with quad sup with stackwise-virtual over supervisor ports

|

iosxe-chassismgr

|

Boot the supervisor with stackwise-virtual configured over linecard ports

|

CMRP-2-RP_CPLD_INCOMPATIBLE

|

2-Critical

|

All other cards in the system have been held in reset as the Active RP [chars] in slot [chars] has CPLD firmware version that is incompatible with [chars]

|

Active RP requires a newer CPLD firmware to function properly in this chassis

|

iosxe-chassismgr

|

Upgrade the CPLD firmware on this FRU using the <b> upgrade hw-programmable CPLD file <pkg_file> slot <fru_slot> </b> command. Please see http://www.cisco.com/en/US/docs/routers /asr1000/cpld/hw_fp_upgrade.html for more details.

|

CMRP-2-RP_CPLD_INCOMPATIBLE_OTHER

|

2-Critical

|

[chars] in slot [chars] has been held in reset because [chars]

|

Active RP requires a newer CPLD firmware to function properly in this chassis.

|

iosxe-chassismgr

|

Upgrade the CPLD firmware on this FRU using the <b> upgrade hw-programmable CPLD file <pkg_file> slot <fru_slot> </b> command. Please see http://www.cisco.com/en/US/docs/routers /asr1000/cpld/hw_fp_upgrade.html for more details.

|

CMRP-3-BITS_INITIALIZATION

|

3-Error

|

The RP BITS E1/T1 interface has failed initialization because [chars]

|

The RP BITS E1/T1 interface has failed to initialize. This could be due to a hardware defect, a software driver defect or improper configuration.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for BITS driver or hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative

|

CMRP-3-CHASFS_OBJECT_DESTROY

|

3-Error

|

Failed to destroy chassis filesystem object [chars] because [chars]

|

A chassis filesystem object that should have been destroyed was not destroyed.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-CHASFS_PROPERTY_DESTROY

|

3-Error

|

Failed to destroy chassis filesystem proprty [chars]/[chars] because [chars]

|

A chassis filesystem property that should have been destroyed was not destroyed.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-CHASSIS_FRU_FAULT_IGNORED

|

3-Error

|

CMAN_IGNORE_FRU_FAULTS is set. [chars]: [chars]

|

Debug variable will prevent a FRU from being restarted due to some faults.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-3-CHASSIS_FRU_FAULT_IGNORED_ISSET

|

3-Error

|

CMAN_IGNORE_FRU_FAULTS is set. Some FRU faults will be ignored and FRU may not restart due to a fault

|

Debug variable will prevent a FRU from being restarted due to some faults.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-3-CHASSIS_MONITOR_FRU_BOOT_RETRIES_EXCEEDED

|

3-Error

|

[chars] has been held in reset because it has failed to successfully boot in [dec] tries

|

The FRU has failed to successfully boot in the maximum allowable attempts and is held in reset.

|

iosxe-chassismgr

|

Remove the FRU from the chassis if the FRU continously fails to boot.

|

CMRP-3-CHASSIS_MONITOR_FRU_BOOT_STATUS

|

3-Error

|

Reloading [chars] because the FRU boot status is unknown

|

The time at which the FRU started booing is not available. This time is used to check the boot status of the FRU.

|

iosxe-chassismgr

|

Remove the FRU from the chassis if the FRU is continously reloaded.

|

CMRP-3-CHASSIS_MONITOR_ONLINE_TIME_EXCEEDED

|

3-Error

|

Reloading [chars] because it has failed to come online

|

A FRU has failed to come online within the maximum boot time.

|

iosxe-chassismgr

|

Remove the FRU from the chassis if the FRU is continously reloaded.

|

CMRP-3-CHASSIS_MONITOR_ONLINE_TIME_IGNORED

|

3-Error

|

[chars] exceeded online time but will not be reset because fault ignore is configured

|

The FRU failed to come online within the maximum online time. This message applies to all FRUs. A reload will not be performed because fault ignore is configured.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-3-CHASSIS_MONITOR_READY_TIME_EXCEEDED

|

3-Error

|

Reloading [chars] because it has failed to become ready for packet processing

|

The FRU failed to become ready within the maximum ready time. This message applies to FP FRUs. A switchover will be performed if another FP is available.

|

iosxe-chassismgr

|

Remove the FRU from the chassis if the FRU is continously reloaded.

|

CMRP-3-CHASSIS_MONITOR_READY_TIME_IGNORED

|

3-Error

|

[chars] exceeded ready time but will not be reset because fault ignore is configured

|

The FRU failed to become ready within the maximum ready time. This message applies to FP FRUs. A switchover and/or reload will not be performed because fault ignore is configured.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-3-DDR_SINGLE_BIT_ERROR

|

3-Error

|

Single-bit DRAM ECC error: mme: [dec], sbe: [dec], address: 0x%08X, pid: [dec], name: [chars]

|

The RP DRAM has single-bit ECC errors.

|

iosxe-chassismgr

|

In most cases, the system self-corrects these single-bit ECC errors and no user action is necessary. If the problem persists, gather the console output with the error message along with the show tech-support command output and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-DUAL_IOS_STANDBY_BAY

|

3-Error

|

Standby bay cannot be launched due to failure in bringing down existing processes (Attempts: [dec])

|

During standby bay shutdown, some related processes still remain running for an unexpectedly prolonged period of time. Chassis-manager has timed-out waiting for all related processes to shutdown. As a result, it is unable to notify Process-manager to restart the bay

|

iosxe-chassismgr

|

Examine the logs for standby bay's Forwarding-manager (fman), Interface-manager (iman), Pluggable-Service-Daemon (psd) and IOS. Ascertain which of these processes is taking too long to shutdown and note the reason. Take corrective action based on the error noted in the log

|

CMRP-3-EXT_ALARM_INTERRUPT

|

3-Error

|

Alarm [chars]:external alarm contact [dec]

|

There is an external alarm on the line.

|

iosxe-chassismgr

|

If alarm is asserted, then clear at the source.

|

CMRP-3-FAN_FAILURE_SYS_SHUTDOWN

|

3-Error

|

WARNING: More than one Fan Failure detected and shutdown SYS state. System shutdown now TRUE:%x.

|

More than one fan failures are identified this causing overheating the system and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-3-FAN_INCOMPATIBLE

|

3-Error

|

The combination of Power Supply and Fan Tray is incompatible

|

The combination of Fan tray and one of the power supply slots is not supported. This could cause unpredictable system behavior.

|

iosxe-chassismgr

|

This error indicates that the combination of one of the power supplies in P0 or P1 is not supported with the Fan Tray. In order to fix this issue, please review the installation guide, replace the fan tray or the power supply based on the requirement. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-FAN_INITIALIZATION

|

3-Error

|

The RP has failed to initialize Fan [dec] module controller because [chars]

|

The RP failed to initialize the Fan. This could be due to a software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-FAN_REMOVE_IM_SHUT

|

3-Error

|

The Interface Modules (IM's) may shutdown in [dec] minutes [dec] seconds.

|

Fan tray has been removed and the router will shutdown to protect itself from overheating in the amount of time stated in the error message.

|

iosxe-chassismgr

|

Reinsert a fan tray into the fan tray slot as soon as possible.

|

CMRP-3-FAN_REMOVE_RSP2_SHUT

|

3-Error

|

The system will shut down when CYLON temp reaches 105C

|

Fan tray has been removed and the router will shutdown when cylon temperature reaches critical temperature i.e. 105C to protect itself from overheating in the amount of time stated in the error message.

|

iosxe-chassismgr

|

Reinsert a fan tray into the fan tray slot as soon as possible.

|

CMRP-3-FAN_REMOVE_RSP3_SHUT

|

3-Error

|

System received fan tray removal notification, Reinsert or service the faulty fan tray to avoid system shutdown due to high temperature. System will shutdown when the ARAD temp reaches Critical temperature i.e 105C. Based on current ARAD temperature [dec]C approximate time of shutdown is [dec] minutes [dec] seconds.

|

Fan tray has been removed and the router will shutdown when the ARAD temp reaches Critical temperature i.e 105C to protect itself from overheating.

|

asr903-system

|

Reinsert a fan tray into the fan tray slot as soon as possible.

|

CMRP-3-FAN_REMOVE_SHUT

|

3-Error

|

The system will shut down in [dec] minutes [dec] seconds

|

Fan tray has been removed and the router will shutdown to protect itself from overheating in the amount of time stated in the error message.

|

iosxe-chassismgr

|

Reinsert a fan tray into the fan tray slot as soon as possible.

|

CMRP-3-FAN_REMOVE_SYS_SHUTDOWN_PENDING

|

3-Error

|

System shutdown will occur in [dec] minutes.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-3-FP_DOWNREV

|

3-Error

|

[chars] has been held in reset because it is down-rev to the previous FP (0x%x -> 0x%x) in the chassis. Reboot the router to bring it up.

|

The FP inserted is a lower version than the previous Active FP in the router. Downrev of FP is not supported.

|

iosxe-chassismgr

|

Reboot the router.

|

CMRP-3-FP_LESSTHAN

|

3-Error

|

[chars] has been held in reset because it is down-rev to the active and cannot act as a standby.

|

The part number read from the FP IDPROM is not compatible with part number of the active FP; therefore, it may not act as a standby.

|

iosxe-chassismgr

|

Remove the FP from the chassis.

|

CMRP-3-FP_UNSUPP_UPREV

|

3-Error

|

[chars] has been held in reset because of an upsupported upgrade of FP (0x%x -> 0x%x) in the chassis. Reboot the router to bring it up.

|

The FP inserted is a higher version than the previous Active FP in the router but this upgrade of FP is not supported.

|

iosxe-chassismgr

|

Reboot the router.

|

CMRP-3-FRU_HWPRG_BAD_DEVICE

|

3-Error

|

Invalid HW programming device for [chars] in slot [chars].

|

The device is not supported in hardware programming.

|

iosxe-chassismgr

|

No action is required. This is an informational message

|

CMRP-3-FRU_HWPRG_LOAD_KMODULE_FAIL

|

3-Error

|

Cannot load a kernel module on [chars] in slot [chars].

|

Cannot load a Kernel module when upgrade CPLD or FPGA.

|

iosxe-chassismgr

|

Reload the card and retry to program the hw-programmable. If you get the same error, please contact TAC

|

CMRP-3-FRU_HWPRG_NO_FILE_ENTRY

|

3-Error

|

Cannot find file or directory on [chars] in slot [chars].

|

Cannot find a file or a directory when upgrade CPLD or FPGA.

|

iosxe-chassismgr

|

No action is required. This is an informational message

|

CMRP-3-FRU_HWPRG_RESTART_ERROR

|

3-Error

|

Error [chars] when Chassis Manager restarts [chars] in slot [chars].

|

Restart procedure has an error after upgrade.

|

iosxe-chassismgr

|

Try hw-module command to reload the FRU.

|

CMRP-3-FRU_HWPRG_UPG_PS_FAILED

|

3-Error

|

Power-Supply Module MCU [chars] in slot [chars] program failed

|

The hw-programmable power-supply upgrade failed

|

iosxe-chassismgr

|

Please check Power-Supply model and PKG file.

|

CMRP-3-FRU_HWPRG_UPG_SUCCESS

|

3-Error

|

Hardware programmable [chars] on [chars] in slot [chars] was successfully programmed. The card will now be power-cycled or reset.

|

The hw-programmable CPLD/FPGA was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-3-FRU_HWPRG_UPG_UNSUPP

|

3-Error

|

Upgrade of hardware programmable [chars] on [chars] in slot [chars] is not supported. Card will now be powered down.

|

upgrade of hw-programmable CPLD/FPGA not supported.

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-3-FRU_INCOMPATIBLE

|

3-Error

|

[chars] has been held in reset: [chars] is incompatible with [chars]

|

The part number read from the FRU IDPROM is invalid for this chassis type.

|

iosxe-chassismgr

|

Remove the FRU from the chassis.

|

CMRP-3-FRU_INVPARTNUM

|

3-Error

|

[chars] has been held in reset because the part number %08X is invalid.

|

The FRU IDPROM contains an invalid part number.

|

iosxe-chassismgr

|

The FRU IDPROM should be repaired or the board replaced.

|

CMRP-3-FRU_NOPARTNUM

|

3-Error

|

Cannot get part number from IDPROM for [chars]: [chars].

|

The FRU IDPROM cannot be read or does not contain a valid part number field.

|

iosxe-chassismgr

|

The FRU IDPROM should be repaired.

|

CMRP-3-HWLIB_INITIALIZATION

|

3-Error

|

The hardware library has failed to initialize because [chars]

|

This could be due to a hardware defect, software driver defect or improper internal configuration.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for CPLD hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-HWMOD_FAIL

|

3-Error

|

hw-module [chars] command for slot [chars] failed ([chars])

|

The last hw-module command that was entered failed to complete

|

iosxe-chassismgr

|

Retry the command. If the retry of the command fails, reload the router. If reloading the router fails to resolve the problem, note the time of the error message and examine the Chassis Manager logs. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-HWPRG_UPG_UNSUPP_SLOT

|

3-Error

|

upgrade of hardware programmables on [chars] is not supported while in slot [chars]. Card will now be powered down.

|

upgrade of hw-programmable CPLD/FPGA not supported in the given slot. Move the card to a different slot and perform the upgrade

|

iosxe-chassismgr

|

Move the card to a different slot and perform the upgrade

|

CMRP-3-I2C_READ

|

3-Error

|

An I2C read has failed because [chars]

|

An I2C read has failed. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for I2C errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-I2C_WRITE

|

3-Error

|

An I2C write has failed because [chars]

|

An I2C write has failed. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for I2C errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-IDPROM_ACCESS

|

3-Error

|

Failed to access or process IDPROM '[chars]': [chars]

|

Failed access or process an IDPROM. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-IDPROM_SENSOR

|

3-Error

|

One or more sensor fields from the idprom failed to parse properly because [chars].

|

One or more sensor fields from the IDPROM failed to parse properly. This problem is often the result of a checksum failure in the IDPROM.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-INCOMPATIBLE_FRU

|

3-Error

|

[chars] in slot [chars] is not compatible with [chars] and so it is disabled

|

The Product ID read from the FRU IDPROM is invalid for this hardware configuration.

|

iosxe-chassismgr

|

Remove the FRU from the chassis. Review the Hardware and Software Compatibility Matrix in IOS XE release notes to determine currently supported configurations.

|

CMRP-3-INCOMPATIBLE_FRU_SDWAN

|

3-Error

|

[chars] in slot [chars] is not supported in controller mode

|

Product ID read from FRU IDPROM is not supported in sdwan controller mode.

|

iosxe-chassismgr

|

Remove the FRU from the chassis

|

CMRP-3-INCOMPATIBLE_STANDBY_SUPERVISOR

|

3-Error

|

Standby supervisor is not compatible with the Active supervisor. Standby Supervisor will be disabled

|

Supervisor found in Standby slot may not be fully compatible with the active supervisor and may cause issues.

|

iosxe-chassismgr

|

Use supervisors with the same specifications to enable High Availablitly features.

|

CMRP-3-INTERNAL_HW_ERROR

|

3-Error

|

An nternal error condition was detected and resolved.

|

An internal error condition was detected, and affected part of hardware was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-3-INVENTORY_INITIALIZATION

|

3-Error

|

[chars] inventory file could not be read. FRU may need a reload to initialize properly, [chars]

|

The FRU inventory file could not be read. The file can possibly be corrupt. The FRU will possibly not initialize properly. The FRU should reset automatically. If it does not, it should be reloaded manually. If the error persists, the FRU will need to be replaced.

|

iosxe-chassismgr

|

Wait a few minutes. If FRU does not reset automatically, it should be manually reloaded. If error persists, the FRU needs to be replaced.

|

CMRP-3-LICENSE_TIMEOUT

|

3-Error

|

Throughput license request timed out. Throughput level set to default

|

Throughput license was never received from lman

|

iosxe-chassismgr

|

Examine logs for error messages

|

CMRP-3-OOD_OPR

|

3-Error

|

An OOD operation has failed because [chars]

|

An OOD opearion has failed. This could be due to a hardware or software defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for OOD errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-OPR_PENDING

|

3-Error

|

The slot [dec] is has pending operation, please try later.

|

The previous operation on this board has not completed

|

iosxe-chassismgr

|

Try with the same command later

|

CMRP-3-PEER_INVALID

|

3-Error

|

A peer table entry has invalid state.

|

A peer table entry has an invalid state. This could be due to a software defect or system resource exhaustion.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-PEM_REMOVE_SHUT

|

3-Error

|

The system will shut down in [dec] minutes

|

A power supply has been removed and the router will shutdown to protect itself from overheating in the amount of time stated in the error message.

|

iosxe-chassismgr

|

Reinsert a power supply into the power supply slot as soon as possible. The second power supply is required because the fans in the power supply are essential in monitoring router temperature.

|

CMRP-3-PFU_FAILURE

|

3-Error

|

Failed to handle power supply failure for [chars] in slot [dec], [chars]

|

A power supply has failed and the system is unable to properly handle the failure.

|

iosxe-chassismgr

|

Force an RP switchover if the system is configured with two RPs. If a switchover does not correct the problem or cannot be performed, reloading the router should resolve the issue.

|

CMRP-3-PFU_FAN

|

3-Error

|

Failed to handle fan failure for [chars] in slot [dec], [chars]

|

One or more fans have failed and the system is unable to properly handle the fan failure.

|

iosxe-chassismgr

|

Force an RP switchover if the system is configured with two RPs. If a switchover does not correct the problem or cannot be performed, reloading the router should resolve the issue.

|

CMRP-3-PFU_INCOMPATIBLE

|

3-Error

|

PFU Incompatible: [chars]

|

Error message for any PFU compatibility errors.

|

iosxe-chassismgr

|

Remove incompatible PSUs.

|

CMRP-3-PFU_INITIALIZATION

|

3-Error

|

The RP has failed to initialize a Power Supply/Fan module controller because [chars]

|

The RP failed to initialize a Power Supply or Fan module controller. This could be due to a hardware defect or C2W access failure.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for C2W and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-PFU_MISSING

|

3-Error

|

The platform does not detect a power supply in slot [dec]

|

There is no power supply in one of the power supply slots.

|

iosxe-chassismgr

|

Insert a power supply into the empty slot. The router requires two power supplies because the fans in the power supply are needed to cool the router.

|

CMRP-3-PFU_OIR

|

3-Error

|

Failed to handle a [chars] oir event for PEM in slot [dec], [chars]

|

A power supply was inserted or removed into or from a router and the software did not properly handle the event.

|

iosxe-chassismgr

|

Force an RP switchover if the system is configured with two RPs. If a switchover does not correct the problem or cannot be performed, reloading the router should resolve the issue.

|

CMRP-3-POWERBUDGET

|

3-Error

|

not enough power budget left for : [chars]:[dec]

|

The system do not have enough power budget for the new card.

|

cbr-platform-infra

|

the message will be displayed when not enough power budget left for the new card inserted.

|

CMRP-3-PSU_INCOMPATIBLE

|

3-Error

|

The combination of Power Supply in P0: [chars] and P1: [chars] is not supported in power [chars] mode

|

An incompatible power supplies combination has been identified in P0 and P1 power supply slots. This could cause unpredictable behavior in power management in the router.

|

iosxe-chassismgr

|

This error indicates that the combination of the two power supplies in P0 and P1 is an unsupported combination. In order to fix this issue, please review the installation guide, plug out one of the power supplies based on the requirement. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-PWR_FAULT

|

3-Error

|

Shutting down [chars] because power fault on primary is [chars] and secondary is [chars]

|

The FRU has been shutdown as a result of a power issue.

|

iosxe-chassismgr

|

Check to ensure the router is receiving power. Otherwise, note the time of the error message and examine the logs for power-related errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-RP_MASTERSHIP_SET

|

3-Error

|

Failed to set RP mastership [chars] because [chars]

|

The router failed to establish RP mastership.

|

iosxe-chassismgr

|

Reload the router.

|

CMRP-3-RP_MISMATCH

|

3-Error

|

[chars] has been held in reset because the part number differs from that of the active RP

|

The part number read from the FRU IDPROM is not compatible with part number of the active RP; therefore, it may not act as a standby.

|

iosxe-chassismgr

|

Remove the FRU from the chassis.

|

CMRP-3-RP_RESET

|

3-Error

|

RP is resetting : [chars]

|

This RP is resetting due to the reason specified.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-3-RP_SB_RELOAD

|

3-Error

|

Reload of Standby RP failed: [chars]

|

A request to reload the standby RP failed.

|

iosxe-chassismgr

|

Manually reload the standby RP. If that fails, configure SSO or RPR and then attempt the reload. If the problem persists, note the time of the error message and examine the Chassis Manager logs. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, show redundancy state, and the output of show tech-support and provide the gathered information to a Cisco technical support representative

|

CMRP-3-RP_SWITCH_SB_NOT_READY

|

3-Error

|

RP switchover: [chars]

|

An RP switchover occurred when the standby RP was not ready. The standby RP reset.

|

iosxe-chassismgr

|

No user action is necessary. Allow the standby RP to reset.

|

CMRP-3-SENSOR_INITIALIZATION

|

3-Error

|

Failed to initialize sensor monitoring because [chars].

|

Sensor monitoring failed to initialize.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-SENSOR_TYPE

|

3-Error

|

The sensor type is [dec] is invalid.

|

A sensor type is invalid. This could be due to a hardware defect, software defect or incorrect IDPROM content.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for IDPROM and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-SERDES_ESI_INIT_FAIL

|

3-Error

|

Serial Bridge ESI link [chars] between [chars] and [chars] failed to config

|

A Serial Bridge ESI link did not configure. This could be due to a software error.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-SERDES_ESI_LOCK_FAIL

|

3-Error

|

Serial Bridge ESI link [chars] between [chars] and [chars] failed to lock

|

A Serial Bridge ESI link did not lock. This could be due to a hardware defect or a software configuration error.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-SERDES_NSTEP_SYNC_ERROR

|

3-Error

|

Link down in Slot=[dec], Link-Type=[dec], Link-Status=0x%x, Link=[dec]

|

One or more Backplane Link didn't come up. This could be due to a hardware defect.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for repeated SYNC errors after repeated retries. If the logs, provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-3-SIP_MDR_FAIL

|

3-Error

|

The SIP[dec] failed Minimal Disruptive Restart because [chars]

|

The SIP failed Minimal Disruptive Restart. Minimal Disruptive Restart process is aborted and an attempt will be made to recover the SIP by resetting the SIP hardware.

|

iosxe-chassismgr

|

Examine the system logs for errors.

|

CMRP-3-SOFT_ERROR_RELOAD

|

3-Error

|

Uncorrected Soft error on [chars], reloading RP to recover

|

Uncorrected Soft error on critical module, reloading the RP to recover

|

asr903-system

|

If this reoccures frequently, contact asr903-system

|

CMRP-3-SOFT_ERROR_RELOAD_RECOMMENDED

|

3-Error

|

Uncorrected Soft error on [chars], reload is recommended to recover.

|

Uncorrected Soft error on critical module, reload is recommended to recover

|

asr903-system

|

If this reoccures frequently, contact asr903-system

|

CMRP-3-SOFT_ERROR_UPDATE

|

3-Error

|

Critical soft error on [chars]

|

Update for each soft error on different components

|

asr903-system

|

If this reoccures frequently, contact asr903-system

|

CMRP-3-SOFT_ERROR_WAIT

|

3-Error

|

Uncorrected Soft error on [chars], waiting for standby to switchover

|

Uncorrected Soft error on critical module, waiting for standby to reach SSO to switchover

|

asr903-system

|

If this reoccures frequently, contact asr903-system

|

CMRP-3-SYS_REBOOT

|

3-Error

|

System going down, reason: [chars]

|

System reboot is called from software. Please check the reason and earlier syslog, traces

|

iosxe-chassismgr

|

Check the reason string and take appropriate action

|

CMRP-3-THROUGHPUT_LICENSE_APPLY_FAILED

|

3-Error

|

Throughput license look-up failed due to '[chars]'

|

This message is to notify the user that a license look-up did not succeed because license manager process could not be contacted. This is a rare case but is due to either a crashed license daemon(licensed) or it encountered an internal error.

|

iosxe-chassismgr

|

No user action is necessary. However, it is possible that a re-boot of the box may correct this behavior.

|

CMRP-3-UDI_AUTH

|

3-Error

|

Quack Unique Device Identifier authentication failed

|

This chassis seems to be compromised or tampered with. UDI burned on to the Quack chip and the one read from chassis EEPROM do not match. It can also be a case of either EEPROM or Quack device failure. More details about which specific field failed to match are logged in license daemon log file (licensed_R0.log).

|

iosxe-chassismgr

|

User immediately needs to contact Cisco support. This device appears to be tampered with or is a counterfeit device or had a system failure.

|

CMRP-3-UNSUPPORTED_FRU

|

3-Error

|

[chars] in slot [chars] is not supported with [chars] and so it is disabled

|

The Product ID read from the FRU IDPROM is not supported in this router. This is due to either Hardware or Software compatibility limitation indicated in the console log

|

iosxe-chassismgr

|

Remove the FRU from the chassis. Review the Hardware and Software Compatibility Matrix in IOS XE release notes to determine currently supported configurations.

|

CMRP-3-UNSUPPORTED_PEM

|

3-Error

|

[chars] in slot [chars] is not supported with [chars] and it needs to be replaced immediately

|

The Product ID read from the PEM IDPROM is not supported in this hardware configuration. It will be allowed to continue but immediate replacement is required

|

iosxe-chassismgr

|

Remove the PEM from the chassis and replace it with a supported PEM. Review the Hardware and Software Compatibility Matrix in IOS XE release notes to determine currently supported configurations.

|

CMRP-3-WANPLL_SETUP

|

3-Error

|

Failed to setup the [chars] of the RP WAN PLL because [chars]

|

Failed to setup the RP WAN PLL appropriately. This could be due to a hardware defect of the device.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for WAN PLL related hardware errors. Check if the issue is transient or repeatable. If the problem is not recoverable collect the output of the error message and the chassis- manager and IOS logs. Provide the gathered information to a Cisco technical support representative.

|

CMRP-4-ACTIVE_SLOTBAY_BIAS

|

4-Warning

|

The configured active slot/bay bias [dec] is invalid.

|

The configured active slot/bay bias is not 0 or 1. The default value of 0 is used.

|

iosxe-chassismgr

|

In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-4-CPP_WARN

|

4-Warning

|

Active cable linecard in slot [dec] has been physically removed.

|

Plug out one LC with heavy traffic, it may cause cpp queue pending drain and modem offline.

|

cbr-platform-infra

|

No action is required.

|

CMRP-4-FAN_TRAY_OVER_CURRENT

|

4-Warning

|

A Fan Tray over-current has been detected. System will be reset.

|

Internal error (Fan Tray over-current) condition was detected, and so the system was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-4-INTRUSION_ALERT

|

4-Warning

|

The system cover has been [chars] !!

|

These tamper alert messages indicate the events of intrusion.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CMRP-4-MOTHERBOARD_OVER_CURRENT

|

4-Warning

|

Motherboard over-current has been detected. System will be reset.

|

Internal error (Motherboard over-current) condition was detected, and so the system was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-4-NGWICS_OVER_CURRENT

|

4-Warning

|

A NIM over-current condition has been detected. System will be reset.

|

Internal error (NIM over-current) condition was detected, and so the system was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-4-SERDES_ESI_CARD_RESEAT

|

4-Warning

|

Serial Bridge ESI link [chars] between [chars] and [chars] isn't locked; Card should be reseated

|

A Serial Bridge ESI link did not lock during first 10 reties due to improper seating.

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for Serial Bridge and hardware errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-4-SSD_BTN_PRESS_WARN

|

4-Warning

|

The SSD Storage PID:[chars] SN:[chars] on the Supervisor SN:[chars] in slot [dec] has been ejected and not available on this Supervisor anymore.

|

These tamper alert message indicate the event of ssd button press.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CMRP-4-SYSTEM_OVER_CURRENT

|

4-Warning

|

Overall system over-current has been detected. System will be reset.

|

Internal error (system over-current) condition was detected, and so the system was reset. If this error condition reoccurs, the hardware may need to be replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-4-TAMPER_DETECTION_AT_LEAST_EVENT_MSG

|

4-Warning

|

System cover was opened >= [dec] times and closed >= [dec] times during power [chars] since last known event index [dec] at 20%02x/%02x/%02x %02x:%02x:%02x

|

These tamper warnings indicate the events of intrusion. The least number of opened/closed events is counted.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CMRP-4-TAMPER_DETECTION_EVENT_MSG

|

4-Warning

|

System cover was opened [dec] times and closed [dec] times during power [chars] since last known event index [dec] at 20%02x/%02x/%02x %02x:%02x:%02x

|

These tamper warnings indicate the events of intrusion.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CMRP-4-TAMPER_DETECTION_NO_LAST_KNOWN_EVENT

|

4-Warning

|

System cover was opened [dec] times and closed [dec] times during power [chars]. There is no last known/marked event.

|

These tamper warnings indicate the events of intrusion. There is no last known/marked event.

|

iosxe-chassismgr

|

LOG_STD_NO_ACTION

|

CMRP-5-CHASSIS_MONITOR_BOOT_TIME_PRINT

|

5-Notice

|

Card [chars] took [dec] secs to boot

|

This is an informational message about boot time of all cards.

|

iosxe-chassismgr

|

Action is not necessary.

|

CMRP-5-FRU_CPLD_MISMATCH

|

5-Notice

|

CPLD ver [chars] in slot [chars] does not match Active CPLD ver [chars]

|

This FRU requires a matching CPLD firmware to function properly in this chassis

|

iosxe-chassismgr

|

Upgrade the CPLD firmware to have matching versions.

|

CMRP-5-HA_NOTICE

|

5-Notice

|

HA message: [chars]

|

HA Error Occured. This could be due to a software defect, please follow action

|

iosxe-chassismgr

|

Note the time of the error message and examine the logs for HA and hardware errors. Try re-inserting Standby SUP properly and see if problem gets corrected, If the problem is not correctable or the logs are not helpful, collect the the output of the error message,the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-5-NEBS_ACCESS_PID_FAIL

|

5-Notice

|

Failed to acess NGIO PID list for [chars] on slot/bay [dec]/[dec] in NEBS mode.

|

Unable to acess NGIO PID list for slot %d bay %d in NEBS mode

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-5-PEM_OUTPUT_DETECT

|

5-Notice

|

Output of PEM [dec] is [dec] V

|

Value of Output of PEM.

|

cbr-platform-infra

|

If PEM Output is 0, check Power Cable.

|

CMRP-5-PRERELEASE_HARDWARE

|

5-Notice

|

[chars] is pre-release hardware

|

The board does have an official production part number.

|

iosxe-chassismgr

|

Immediately contact Cisco for a replacement board.

|

CMRP-5-SUDI_KEY_READ_INIT_FAILED

|

5-Notice

|

SUDI(SHA2) key read failed during Initializtion.

|

SHA key read failed during Initializtion.

|

iosxe-chassismgr

|

Check SUDI Trustpoint creation. Please collect output of show tech-support and provide the gathered information to a Cisco technical support representative.

|

CMRP-5-UNSUPPORTED_MODULE

|

5-Notice

|

Unsupported Module inserted. The module [chars] on the slot [dec] may not be a genuine Cisco product. Cisco warranties and support programs only apply to genuine Cisco products. If Cisco determines that your insertion of non-Cisco memory, WIC cards, AIM cards, Network Modules, SPA cards, GBICs or other modules into a Cisco product is the cause of a support issue, Cisco may deny support under your warranty or under a Cisco support program.

|

Hardware in the specified location could not be identified as a genuine Cisco product

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-5-UNSUPPORTED_MODULE_IN_NEBS

|

5-Notice

|

The module [chars] on slot/subslot [dec]/[dec] is not supported in NEBS power mode.

|

Hardware in the specified location should be removed in NEBS mode

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP-6-DUAL_IOS_REBOOT_REQUIRED

|

6-Information

|

Configuration must be saved and the chassis must be rebooted for IOS redundancy changes to take effect

|

Chassis manager received notification that IOS software redundancy has been configured. For these changes to take effect, the system must be restarted.

|

iosxe-chassismgr

|

Reload the chassis.

|

CMRP-6-DUAL_IOS_STARTING

|

6-Information

|

Software redundant IOS configured; starting standby in [dec] seconds.

|

Chassis manager received notification that IOS software redundancy has been configured. The standby IOS will be started in the time specified.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-6-DUAL_IOS_STOPPING

|

6-Information

|

Bringing down standby IOS

|

Chassis manager received notification to stop the standby IOS instance. This may be for a redundancy mode change. Depending on the reason, the standby may be subsequently restarted.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-6-FORCE_RESET_OTHER_RP

|

6-Information

|

The other SUP RP [dec] is still holding the midplane lock to block the suppervisor failover, force reset it to release the midplane lock.

|

The Other Supvervisor is force reset due to hold the midplane lock for a long time during supervisor failover

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FP_HA_SB_NOTREADY

|

6-Information

|

FP switchover: F[dec] [chars]

|

The standby ESP is not ready for a switchover.

|

iosxe-chassismgr

|

No user action is necessary.

|

CMRP-6-FP_HA_STATUS

|

6-Information

|

F[dec] redundancy state is [chars]

|

The ESP has transitioned into a new High Availability state.

|

iosxe-chassismgr

|

No user action is necessary. This is an informational message.

|

CMRP-6-FP_SB_RELOAD_REQ

|

6-Information

|

Reloading Standby FP: [chars]

|

A reload of Standby FP has been requested.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-6-FRU_FPGA_UPG_REQUIRED

|

6-Information

|

[chars] in slot [chars] has INCOMPATIBLE FPGA firmware version with [chars]. Upgrade the FPGA firmware

|

This FRU requires a newer FPGA firmware to function properly in this chassis

|

iosxe-chassismgr

|

Upgrade the FPGA firmware on this FRU using the <b> upgrade hw-programmable FPGA file <pkg_file> slot <fru_slot> </b> command.

|

CMRP-6-FRU_HWPRG_CPLD_POSTUPG_SUCCESS

|

6-Information

|

Hardware CPLD postupgrade on CLC[dec] was successfully programmed.The LC is reloading to make it take effect.

|

The hw-programmable CPLD postupgrade was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FRU_HWPRG_UPG_ADM1266_FM_START

|

6-Information

|

Hardware programmable ADM1266s on [chars] in slot [chars] are upgrading, please don't reload or power-cycle this card. It will take about 10 mins to finish.

|

The hw-programmable ADM1266 Firmware is upgrading

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FRU_HWPRG_UPG_ADM1266_FM_SUCCESS

|

6-Information

|

Hardware programmable ADM1266s on [chars] in slot [chars] were successfully programmed. The card is reloading to make them work

|

The hw-programmable ADM1266 fimware was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FRU_HWPRG_UPG_PSOC_DONE

|

6-Information

|

Hardware programmable PSOCs on [chars] in slot [chars] were upgraded successfully

|

The hw-programmable PSOC was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FRU_HWPRG_UPG_PS_SUCCESS

|

6-Information

|

Power-Supply Module MCUs in slot [chars] were successfully programmed.

|

The hw-programmable power-supply was upgraded succesfully

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-FRU_HWPRG_UPG_START

|

6-Information

|

Hardware programmable [chars] on [chars] in slot [chars] is upgrading. please don't reload or power-cycle this card. It will take about 5 mins to finish.

|

The hw-programmable was upgrading

|

iosxe-chassismgr

|

No action is required. This is informational message

|

CMRP-6-HT_CLOSURE_MODE

|

6-Information

|

The HTPI driver failed to set it's closure mode properly

|

This is not a critical error, but it will result in possible traffic interruption during certain software failure cases or ISSU operations.

|

iosxe-chassismgr

|

Note the error message and contact a Cisco technical support representative.

|

CMRP-6-HT_STATUS

|

6-Information

|

R[dec] hypertransport configured for F[dec] active

|

The RP HyperTransport driver was properly configured for a newly active FP.

|

iosxe-chassismgr

|

No user action is necessary. This is as informational message indicating normal system operation.

|

CMRP-6-IGNORE_PFU_OIR

|

6-Information

|

Simulating FAN OIR due to FAN Speed profile change

|

FAN tray OIR is simulated throught software to select new FAN SPEED profile. this message is to let know the user that this is a simulated FAN oir and not physical FAN oir. User needs to ignore next occurrence messages/alarms associated with FAN tray removal/insertion actions. such as FAN tray missing, PEM/FAN removed/inserted and system shutdown will happen messages

|

asr903-system

|

ignore FAN tray or PEM/FM removal/insertion messages and system shutdown message

|

CMRP-6-MGMT_SFP_INSERT

|

6-Information

|

transceiver module inserted in [chars]

|

The online insertion and removal (OIR) facility detected a newly inserted transceiver module for the interface specified in the error message.

|

iosxe-chassismgr

|

No action required.

|

CMRP-6-MGMT_SFP_REMOVED

|

6-Information

|

Transceiver module removed from [chars]

|

The online insertion and removal (OIR) facility detected the removal of a transceiver module from the interface specified in the error message.

|

iosxe-chassismgr

|

No action required.

|

CMRP-6-MODULE_INSERTED_CFG_MISMATCH

|

6-Information

|

The module inserted in Switch:[dec] Slot:[dec] doesn't support the configured Stackwise Virtual link/Dual Active Detection Link Speed. Line card is Power denied. Please replace the Line card with the configured SVL/DAD link speed or remove the config and reload the system

|

The Line Card and SVL/DAD CONFIG in the slot mismatch.

|

iosxe-chassismgr

|

Change the config and reload the system or remove the Line card.

|

CMRP-6-REDT_FP_UNSUPPORTED_IN_INTER_CHASSIS_MODE

|

6-Information

|

[chars] redundant FP in slot [chars] is not supported in inter-chassis redundancy mode

|

Because the system is configured in box-to-box or inter-chassis redundancy mode, the intra chassis redundancy mode is not supported and redundant FP, if any, will be disabled.

|

iosxe-chassismgr

|

No user action is necessary.

|

CMRP-6-REDT_RP_UNSUPPORTED_IN_INTER_CHASSIS_MODE

|

6-Information

|

[chars] redundant RP in slot [chars] is not supported in inter-chassis redundancy mode. Please remove it for inter-chassis redundancy to work properly on system reload.

|

Because the system is configured in box-to-box or inter-chassis redundancy mode, the intra chassis redundancy mode is not supported and redundant RP, if any, will be disabled.

|

iosxe-chassismgr

|

No user action is necessary.

|

CMRP-6-RFROLE

|

6-Information

|

RP switchover, [chars]

|

On RP switchover chasfs rfrole property has been changed.

|

iosxe-chassismgr

|

No user action is necessary.

|

CMRP-6-RP_SB_RELOAD_REQ

|

6-Information

|

Reloading Standby RP: [chars]

|

A reload of Standby RP has been requested.

|

iosxe-chassismgr

|

No action is necessary.

|

CMRP-6-RP_SWITCH_SB_SYNC

|

6-Information

|

RP switchover: [chars]

|

The RP switch synchronization timer expired.

|

iosxe-chassismgr

|

No user action is necessary.

|

CMRP-6-SINGLE_IOS_REBOOT_RECOMMENDED

|

6-Information

|

Configuration must be saved and the chassis should be rebooted for optimal single-IOS execution

|

Chassis manager received notification that IOS software redundancy has been unconfigured. For optimal runtime resource allocation, the system must be restarted.

|

iosxe-chassismgr

|

Reload the chassis.

|

CMRP-6-STBY_HARDDISK_UNAVAIL

|

6-Information

|

stby-harddisk is offline

|

The stby-harddisk is not available.

|

iosxe-chassismgr

|

No user action is necessary. This is an informational message.

|

CMRP-6-TEST_SPA_OIR_ONLINE_INSERT_DENIED

|

6-Information

|

SPA [dec]/[dec] oir insert is denied

|

test command executed disallowing the spa to be inserted.

|

iosxe-chassismgr

|

Execute the test command allowing the insertion of the spa for normal operation

|

CMRP-6-TEST_SPA_OIR_ONLINE_OPS

|

6-Information

|

SPA [dec]/[dec] oir online status is set to [chars]

|

test command executed to either allow/deny the spa coming online.

|

iosxe-chassismgr

|

If the card does not come online, execute the test command to allow the spa to come online.

|

CMRP-6-THROUGHPUT_LICENSE

|

6-Information

|

Throughput license [chars], throughput set to [chars]

|

Status indicating whether throughput license is found and the corresponding througput the CPP hardware is configured to provide.

|

iosxe-chassismgr

|

No user action is necessary. This is an informational message indicating throughput configured.

|

CMRP_ENVMON-3-PWR_FRU_HW_AUTO_SHUTDOWN

|

3-Error

|

WARNING: The card on slot [dec] hit abnormal voltage or current. it has been auto-shutdown by hardware for protection

|

The FRU hit abnormal voltage or current and has been auto-shutdown in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_FRU_HW_AUTO_SHUTDOWN

|

3-Error

|

WARNING: The card on slot [dec] is overheating. it has been auto-shutdown by hardware for protection

|

The FRU is overheating and has been auto-shutdown in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_FRU_SHUTDOWN_NOW

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a shutdown FRU state. FRU shutdown now.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_FRU_SHUTDOWN_PENDING

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a shutdown FRU state. FRU shutdown will occur in [dec] minutes.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_PSU_SHUTDOWN_NOW

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a shutdown PSU state. PSU shutdown now.

|

The PSU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_SYS_SHUTDOWN_NOW

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a shutdown SYS state. System shutdown now.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_SYS_SHUTDOWN_PENDING

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a shutdown SYS state. System shutdown will occur in [dec] minutes.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TEMP_WARN_CRITICAL

|

3-Error

|

WARNING: [chars] temperature sensor on [chars] is in a critical state reading [dec]

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-3-TRANSCEIVER_TEMP_SYS_SHUTDOWN_NOW

|

3-Error

|

WARNING: transceiver temperature sensor is in a shutdown SYS state. System shutdown now %x.

|

The Transceiver is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_ENVMON-6-TEMP_SYS_SHUTDOWN_DISABLED

|

6-Information

|

WARNING: System is in a thermal shutdown disabled state. System won't shut down now.

|

Thermal shutdown disable is configured to bypass system shutdown.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-1-FAN_POLICY_ALERT

|

1-Alert

|

SYSTEM FAN POLICY Alert : [chars]

|

System FAN policy check detected issues, no redundant fan tray or fan detected. System will shutdown if a fan or fan tray is not inserted back

|

iosxe-chassismgr

|

Reinsert the fan or the fan tray back in order to prevent the system from shutdown.

|

CMRP_PFU-1-PFU_FAN_FAILED

|

1-Alert

|

System detected fan tray removal or fan failure, reinsert or service the faulty fan tray to avoid system shutdown due to high temperature.

|

Fan tray has been removed or one of the fan failed and the router will shutdown when the temp reaches Critical temperature to protect itself from overheating.

|

iosxe-chassismgr

|

Reinsert a fan tray into the fan tray slot as soon as possible.

|

CMRP_PFU-1-PFU_NO_FAN

|

1-Alert

|

System detected no fan or fan tray available, either not present or in failure state. Reinsert or service the faulty fan or fan tray to avoid system shutdown.

|

No working fan or fan tray detected in the system, could be removed or in failure state, switch will be shutdown when the temp reaches critical temperature to protect itself from overheating.

|

iosxe-chassismgr

|

Reinsert working fan or fan tray as soon as possible.

|

CMRP_PFU-2-FAN_POLICY_CRITICAL

|

2-Critical

|

SYSTEM FAN POLICY Critical : [chars]

|

System FAN policy check detected issues, either Fan tray has been removed or fan failure has been detected. The system may overheat.

|

iosxe-chassismgr

|

Re-insert the missing fan tray or technician should inspect the failed fans as soon as possible to prevent overheating.

|

CMRP_PFU-2-PSU_MIX_PWR_CAPACITY

|

2-Critical

|

Power supplies of mixed power capacity is not a supported configuration. This can lead to unstable behavior or system reload, please connect power supplies of the same power capacity to avoid any issues.

|

Power supplies connected in system have different power capacity. This is not supported from hardware as it can lead to unstable behavior or system may go for reload. Power capacity can be checked using CLI show power detail

|

iosxe-chassismgr

|

Connect all the power supplies having same power capacity as soon as possible.

|

CMRP_PFU-2-PSU_VOLATGE_MIX

|

2-Critical

|

Mix of 110V and 220V is not supported configuration, PSU in slot [chars] is in 110V and PSU in slot [chars] is in 220V. This can cause system reload, Connect the same voltage input to avoid system reload immediately.

|

Some PSUs are connected to 110V and some are connected to 220V. This is not supported from hardware as it may cause system failure and system may go for reload. Input voltage can be checked using CLI show platform hardware chassis power-supply detail

|

iosxe-chassismgr

|

Connect all the power supplies to same voltage input source as soon as possible.

|

CMRP_PFU-3-DCPOWERREDUNDANCY

|

3-Error

|

dc input [chars] failed for pem: [dec]

|

The DC input failed for pem module.

|

iosxe-chassismgr

|

the message will be displayed when DC input failed.

|

CMRP_PFU-3-FANASSY_REMOVED

|

3-Error

|

Fan Assembly is removed. Please insert to avoid system from heating.

|

Fan Assembly has been removed from the system. It needs to be inserted back to prevent system from heating. If the system over heats, parts of the system will not function normally and system may shut itself down.

|

iosxe-chassismgr

|

Insert the fan assembly in the system to prevent system from over heating.

|

CMRP_PFU-3-PEM_STATUS

|

3-Error

|

WARNING: The power supply module on slot [dec] hits [chars],

|

The power supply module are not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PEM_VOLTAGENOTSUPPORTED

|

3-Error

|

WARNING: Input voltage of power supply module on PS[dec] is not supported. Please use the supported range of either [dec]-[dec] volts for [dec]W or [dec]-[dec] volts for [dec]W

|

The input voltage of the power supply module is out of range

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_FANS_DEAD

|

3-Error

|

The fans in the [chars] in slot [dec] have all failed.

|

The system is in danger of overheating because none of the fans in one of the PEMs are working properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_FANS_DEAD_SHUTDOWN

|

3-Error

|

Shutting down system now because the fans in slot [dec] have all failed.

|

When the fans fail then system does not have sufficient cooling capacity. To prevent damage, the system will automatically shut down.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_FAN_DEAD

|

3-Error

|

WARNING: Fan [dec] in the [chars] in slot [dec] has failed.

|

A fan is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_FAN_ERR

|

3-Error

|

WARNING: Fan [dec] in slot [dec] has the error: [chars], Please replace it with a new fan.

|

A fan is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_IDPROM_CORRUPT

|

3-Error

|

The PEM/FM idprom could be read, but is corrupt in slot P[dec] The system will run without environmental monitoring for this component

|

The idprom contains information required in order to properly operate the environmental monitoring subsystems. The idprom could not be read, therefore no monitoring will take place.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_IDPROM_READ_ERR

|

3-Error

|

Could not read the PEM/FM idprom in slot P[dec]. The system will run without environmental monitoring for this component

|

The idprom contains information required in order to properly operate the environmental monitoring subsystems. The idprom could not be read, therefore no monitoring will take place.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_SHUTDOWN

|

3-Error

|

Shutting down system now because the PEM in slot [dec] was removed or not seated correctly.

|

When either a PEM or a FM are removed, the system lacks sufficient cooling capacity. To prevent damage, the system will automatically shut down unless it is replaced.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PFU_SLOT_VACANT

|

3-Error

|

The platform does not detect a power supply in slot [dec]

|

There is no power supply in one of the power supply slots.

|

iosxe-chassismgr

|

Insert a power supply into the empty slot.

|

CMRP_PFU-3-PWR_MGMT_ALARM

|

3-Error

|

WARNING: System does not have sufficient input power for minimum reliable operation requiring [dec] watts. The system needs [dec] watts of additional power.

|

System power does not meet minimum requirements. Insert additional power supplies or provide current power supplies with a greater input voltage source if applicable.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PWR_MGMT_LC_SHUTDOWN

|

3-Error

|

WARNING: Linecard in slot [dec] with priority [dec] and a power requirement of [dec] watts has shutdown.

|

A LC was shutdown due to a power loss.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PWR_MGMT_SINGLE_SUP_ERROR

|

3-Error

|

ERROR: Remote supervisor has been detected in slot [dec]. System is configured to SINGLE-SUP power mode. Remove remote supervisor IMMEDIATELY.

|

User inserted a second supervisor in a single-sup power mode.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PWR_PROTECTION_ACTION

|

3-Error

|

Shutdown the card [chars] due to insufficient power budget.

|

The total power is not enough, shutdown FRUs for power protection.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PWR_PROTECTION_MODE

|

3-Error

|

WARNING: Detected low input voltage ([dec]V) on the power supply in slot P[dec], the power budget may not be enough, some cards may be shutdown due to the power budget reduction. Please check the power input.

|

Input voltage of power supply is too low.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-PWR_REDUN_ALARM_STATE

|

3-Error

|

WARNING: An active power supply has failed and the system has entered alarm state. The system is operating without power redundancy and has [dec] watts of power remaining

|

An active power supplied failed while in redundant power mode.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-SHUTDOWN_FAILURE

|

3-Error

|

The system attempted to shut itself down, but failed because [chars]

|

The system reached a condition where it should be shut down, but the shutdown call failed. The system should be manually rebooted.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-TEMP_FRU_SHUTDOWN

|

3-Error

|

[chars] temperature sensor on [chars] is in a shutdown FRU state. FRU shutdown will occur in [dec] minutes.

|

The FRU is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-3-TEMP_SYSTEM_SHUTDOWN

|

3-Error

|

[chars] temperature sensor is in a shutdown system state. System shutdown will occur in [dec] minutes.

|

The system is overheating and will be shut down in order to protect the components.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PFU_FANTRAY_WARN

|

4-Warning

|

WARNING: Fantray in slot [chars] has the error: [chars].

|

A fantray is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PFU_FAN_ID_WARN

|

4-Warning

|

WARNING: [chars] of [chars] has an error: [chars]

|

A fan is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PFU_FAN_INSUFFICIENT

|

4-Warning

|

WARNING: Insufficient number of fan modules installed. There are only [dec] fan modules, expecting [dec]

|

Insufficient number of fan modules installed, should insert new fans as soon as possible to avoid system from over heating.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PFU_FAN_TRAY_WARN

|

4-Warning

|

WARNING: Fan tray in slot [dec] has the error: [chars].

|

A fan tray is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PFU_FAN_WARN

|

4-Warning

|

WARNING: Fan [dec] in slot [dec] has the error: [chars].

|

A fan is not functioning properly.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PWR_MGMT_CAPACITY_MIXED

|

4-Warning

|

System contains power supplies of mixed power capacity. Redundancy operating mode Full protected is not supported with this configuration. System will run in Normal protected state.

|

HW does not support Full protected mode with mixed capacity power supplies. This is due to current sharing; specifically dealing with the case in which all active power supplies fail simultaneously. Full protected state is demoted to Normal protected state.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PWR_MGMT_WARN

|

4-Warning

|

WARNING: Insufficient number of power supplies ([dec]) are installed for power redundancy mode [chars]. The system needs [dec] watts additional power.

|

Insufficient number of power supplies are installed. Should insert new power supplies as soon as possible

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-4-PWR_MGMT_WARNING

|

4-Warning

|

WARNING: Insufficient number of power supplies ([dec]) are installed for power redundancy mode [chars].

|

Insufficient number of power supplies are installed to operate in configured mode, more power supply should be installed

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-5-DCPOWERINPUT

|

5-Notice

|

dc input [chars] recovered for pem: [dec]

|

The DC input recovered for pem module.

|

iosxe-chassismgr

|

the message will be displayed when DC input recovered.

|

CMRP_PFU-6-FANASSY_INSERTED

|

6-Information

|

Fan Assembly is inserted.

|

Fan Assembly that was previously removed has been inserted in the system. Preventing the system from over heating is important. So fan assembly should not be removed for extended period of time during normal operation.

|

iosxe-chassismgr

|

No further action is necessary.

|

CMRP_PFU-6-PEM_INSERTED

|

6-Information

|

Power Supply in slot [dec] not operational.

|

A PEM seems to be inserted without the power cable connected. This message is a notice that the power supply is not operational, will not provide power to the system, and may not be completely detected by the software until the power cable is connected and the PEM is supplied with the power.

|

iosxe-chassismgr

|

Insert the power supply cable in the PEM and provide power.

|

CMRP_PFU-6-PFU_BEACON_LED_ON_OFF

|

6-Information

|

[chars] [dec] beacon LED is TURNED [chars].

|

Power Supply or Fan-tray, Beacon LED turned ON/OFF. This is a notification message only.No action is required.

|

iosxe-chassismgr

|

This is a notification message only. No action is required.

|

CMRP_PFU-6-PFU_FAN_DETECTED

|

6-Information

|

The required number of fan trays or fan modules are detected.

|

After previous no fan or insufficient fan modules alarm, the required minimum number of fan trays or fan modules have been detected.

|

iosxe-chassismgr

|

No further action is required.

|

CMRP_PFU-6-PFU_FAN_RECOVERED

|

6-Information

|

Fan in slot [dec] has been recovered from error conditions, Now it's working normally.

|

Fans are just recovered from an error condition,

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PFU_FAN_RECOVERED_I2C

|

6-Information

|

Successfully restored I2C communication to PSoC [dec] on fan module in slot [dec].

|

Fans are just recovered from an I2C communcation.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PFU_INSERTED

|

6-Information

|

[chars] inserted. System shutdown aborted.

|

When either a PEM or a FM are removed, the system lacks sufficient cooling capacity. To prevent damage, the system will automatically shut down unless it is replaced.This message serves as notice that the module has been replaced within the required time

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PSU_MIX_PWR_CAPACITY_RECOVERED

|

6-Information

|

All power supplies connected now are of same power capacity. System has recovered from mix power capacity.

|

Mix of power capacity power supplies were connected in system. This was not supported from hardware as it may have caused system failure. The system is now in a stable state with all power supplies having same power capacity

|

iosxe-chassismgr

|

All connected power supplies should be of same power capacity

|

CMRP_PFU-6-PSU_VOLATGE_MIX_RECOVERED

|

6-Information

|

All PSUs are now connected to the same input voltage. System has recovered from mix of input voltages. PSU in slot [chars] is connected to [chars]

|

Some PSUs were connected to 110V and some were connected to 220V. This was not supported from hardware as it may have caused system failure. The system is now in a stable state with all PSUs connected to the same input voltage

|

iosxe-chassismgr

|

All the power supplies should be connected to same input voltage source

|

CMRP_PFU-6-PWR_MGMT_LC_RECOVERED

|

6-Information

|

Linecard in slot [dec] with priority [dec] has been recovered from shutdown

|

A LC was recovered from a shutdown

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_NON_REDUNDANT

|

6-Information

|

Changing the power redundancy mode to non-redundant

|

Changing the power redundancy mode to non-redundant

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_OK

|

6-Information

|

Sufficient number of power supplies ([dec]) are installed for power redundancy mode [chars] (excess power [dec] watts).

|

Sufficient number of power supplies are installed.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_OPERMODE_FULL_PROTECTED

|

6-Information

|

Changing the power redundancy operational mode to fully protected.

|

Changing the power redundancy operational mode to fully protected.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_OPERMODE_NON_REDUNDANT

|

6-Information

|

Changing the power redundancy operational mode to non-redundant.

|

Changing the power redundancy operational mode to non-redundant.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_OPERMODE_NORMAL_PROTECTED

|

6-Information

|

Changing the power redundancy operational mode to normal protected.

|

Changing the power redundancy operational mode to normal protected.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_OPERMODE_REDUNDANT

|

6-Information

|

Changing the power redundancy operational mode to redundant.

|

Changing the power redundancy operational mode to redundant.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_REDUNDANT

|

6-Information

|

Changing the power redundancy mode to redundant.

|

Changing the power redundancy mode to redundant

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_MGMT_SINGLE_SUP_NOTICE

|

6-Information

|

NOTICE([dec] of [dec]): System is now running in SINGLE-SUP power budget mode. Insertion of the remote supervisor is not supported in this power mode. System may shutdown if second supervisor is inserted.

|

User needs to be notified that single-sup mode is enabled

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_PROTECTION_RECOVERED

|

6-Information

|

The power supply in slot P[dec] has been recovered from the power protection mode.

|

Power supply input are just recovered from an error condition,

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_REDUN_RECOVERED

|

6-Information

|

System has recovered from the alarm state and has [dec] watts of power remaining

|

User has recovered the system from the alarm state triggered by a power failure

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CMRP_PFU-6-PWR_UP_FRU

|

6-Information

|

Power up the card [chars] due to power budget change.

|

The total power become enough, power FRUs.

|

iosxe-chassismgr

|

LOG_STD_RECUR_ACTION

|

CONFIG_VALIDATOR_MESSAGE-5-EWLC_GEN_ERR

|

5-Notice

|

Error in [chars]

|

EWLC wireless config db Error Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CSVERIFY-3-CSVERIFY_FAIL

|

3-Error

|

Signature verification: [[chars]]

|

During digital signature verification, an error has occured

|

iosxe-binos-utils

|

Check the diagnostic csverify trace file for more information on the underlying failure.

|

CSVERIFY-6-CSVERIFY_SUCCESS

|

6-Information

|

Signature verification success for [chars]

|

Signature verification was successful for the file mentioned.

|

iosxe-binos-utils

|

This is an informational message. No action is required.

|

CW_LIC-5-AP_AIR_STATE

|

5-Notice

|

AP with mac address [chars] has moved to AIR state

|

AP has moved to AIR state

|

ewlc-ap

|

If this message occurs, it implies that the given AP has moved to AIR state

|

CW_LIC-5-AP_COMPLIANT_STATE

|

5-Notice

|

AP with mac address [chars] has moved to compliant state

|

AP has moved to compliant state either on AP join or on SA notification

|

ewlc-ap

|

If this message occurs, it implies that the given AP has moved to compliant state from non-compliant, day n or end of term state

|

CW_LIC-5-AP_LICENSE_EXPIRATION_STATE

|

5-Notice

|

AP with mac address [chars] has moved to license expiration state

|

AP has moved to license expiration state

|

ewlc-ap

|

If this message occurs, it implies that the given AP has moved to license expiration state

|

CW_LIC-5-AP_NON_COMPLIANT_STATE

|

5-Notice

|

AP with mac address [chars] has moved to non-compliant state

|

AP has moved to non-compliant state either on AP join or on SA notification

|

ewlc-ap

|

If this message occurs, it implies that the given AP has moved to non-compliant state

|

CW_LIC-5-AP_POLICY_ALLOWED_STATE

|

5-Notice

|

AP with mac address [chars] has moved to policy allowed state

|

AP has moved to policy allowed state

|

ewlc-ap

|

If this message occurs, it implies that the given AP has moved to policy allowed state

|

CW_LIC-5-ENFORCED_AP

|

5-Notice

|

AP with mac address [chars] radios are down because of license enforcement

|

AP does not have license to bring up the radios

|

ewlc-ap

|

If this message occurs, it implies that the given AP does not have license, please report license usage with adequate number of licenses in virtual account for full functionality

|

CXPD-3-MAX_LOCAL_EXIT_EXCEEDED

|

3-Error

|

Maximum local exit: [dec] exceeded, failed to initialize application: [chars] (interface: [chars])

|

This syslog is generated when the number of DIA exits exceed maximum supported value. SaaS app initialization will fail because of this reason

|

cedge-cxp

|

CXP has reached the maximum number of probes it can handle. Need to disable either some applications or the links in which CoR SaaS is enabled

|

CXPD-5-APP_CHANGE

|

5-Notice

|

Application: [chars] exit changed from ([chars] via [chars]) local-color [chars] remote-color [chars] to ([chars] via [chars]) local-color [chars] remote-color [chars] from [dec]/[dec] to [dec]/[dec] (latency/loss) with path-status [chars]

|

This log is generated whenever exit for a SaaS application changes from one TLOC to another TLOC

|

cedge-cxp

|

No action is required

|

CXPD-5-SCORE_CHANGE

|

5-Notice

|

Application: [chars] ([chars] exit via [chars]), local-color: [chars], remote-color: [chars], score changed from [dec]/[dec] to [dec]/[dec] (latency/loss)

|

This syslog is generated whenever the score (loss/latency combination) changes for SaaS application over given TLOC

|

cedge-cxp

|

No action is required

|

DBAL-3-BIPC_MSG_ALLOC_FAIL

|

3-Error

|

BIPC msg size too big to allocate

|

BIPC msg size beyond limit.

|

polaris-infra

|

Report this occurance to Cisco TAC

|

DBAL-3-MQIPC_ADVANCEERR

|

3-Error

|

MQIPC advance error [[chars]] reader [[chars]]

|

MQIPC fails to advance to the next msg in DBAL

|

polaris-infra

|

Report this occurance to Cisco TAC

|

DBAL-3-MQIPC_EVENTLOSS

|

3-Error

|

MQIPC event lost reader [[chars]]

|

MQIPC event notifying of non-empty queue not delivered to DBAL

|

polaris-infra

|

Report this occurance to Cisco TAC

|

DBAL-3-MQIPC_PEEKERR

|

3-Error

|

MQIPC peek error [[chars]] reader [[chars]] err_msg [[chars]]

|

MQIPC fails to peek and fetch a msg in DBAL

|

polaris-infra

|

Report this occurance to Cisco TAC

|

DBAL-3-MQIPC_READER_INIT_BY_TIMER

|

3-Error

|

MQIPC reader [chars] initialized by timer not chasfs watcher.

|

MQIPC reader initialized by timer not chasfs watcher.

|

polaris-infra

|

Report this occurance to Cisco TAC

|

DBAL-4-LONG_EXEC_BATCH

|

4-Warning

|

Long exec [[dec]:[dec]] create:exec:now [[dec]:[dec]:[dec]] e:p [[dec]:[dec]] resumes [[dec]] peer [[chars]]

|

DBAL batch execution took an extended period of time. This may or may not be a problem depending on the circumstances

|

polaris-infra

|

Collect log archive and show tech-support and report this occurance to Cisco TAC

|

DBAL-6-DELAYED_BATCH

|

6-Information

|

Delayed batch [[dec]:[dec]] create:exec:notif:now [[dec]:[dec]:[dec]:[dec]] eproc [[dec]] e:p [[dec]:[dec]] peer [[chars]]

|

DBAL batch with an extended lifetime. This can occur when large amounts of data and/or operations are being performed.

|

polaris-infra

|

If this is causing impact to any service, collect log archive and show tech-support and report this occurance to Cisco TAC. Otherwise, safe to ignore.

|

DBGD-3-SYNTHETIC_TEST_PROBE_DNS_ERR

|

3-Error

|

DNS server is [chars], [chars] interface not valid in VRF: [chars]

|

This error syslog is generated during synthetic test probes when FQDN cannot be resolved due to errors in DNS config

|

cedge-srvcability

|

No action is required

|

DBGD-5-INTERFACE_AUTO_BW

|

5-Notice

|

Interface [chars] (vpn: [dec]) bandwidth determined by auto speedtest, upstream b/w: [dec] bps, downstream b/w: [dec] bps

|

This notice syslog is generated whenever upstream or downstream bandwidth of an interface is auto adjusted

|

cedge-srvcability

|

No action is required

|

DBGD-5-SYNTHETIC_TEST_PROBE_RESULT

|

5-Notice

|

Synthetic test probe result for app: [chars], url: [chars], src_intf: [chars], latency: [dec], loss: [dec]%%, score: [dec], count [dec]

|

This notice syslog is generated once synthetic test probe finishes measuing loss and latency to given SaaS application

|

cedge-srvcability

|

No action is required

|

DBMS-2-INITIALIZATION_FAILED

|

2-Critical

|

DBLIB initialization failed for [chars]

|

Initialization of the database library failed.

|

cbr-platform-infra

|

Review Cable Device Manager logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

DBMS-3-IPC_ERROR

|

3-Error

|

DBLIB ipc failure : [chars]

|

An internal inter-process communication error has occurred.

|

cbr-platform-infra

|

The ipc failure is reported by the operating system. Check the system resources and state to determine the source of the ipc failure. If the problem persists, or router performance is noticeably degraded, contact Cisco technical support. Copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

DBMS-3-MALLOC_FAILED

|

3-Error

|

DBLIB malloc failed for [chars] size [dec]

|

An internal memory allocation has failed.

|

cbr-platform-infra

|

Determine the cause of low system memory. Start by examining the system for memory leaks using the command 'show memory debug leaks'. If the problem persists, or router performance is noticeably degraded, contact Cisco technical support. Copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

DBMS-3-TDL_ERROR

|

3-Error

|

DBLIB TDL error : [chars]

|

A TDL messaging error has been detected.

|

cbr-platform-infra

|

Verify the route processors and cable linecard software versions are compatible. If the problem persists, or router performance is noticeably degraded, contact Cisco technical support. Copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

DBMS-5-CONNECTION_DROP

|

5-Notice

|

DBLIB RIPC connection from [chars] to [chars] dropped

|

An internal socket connection has been dropped.

|

cbr-platform-infra

|

Determine the cause of the connection drop. Examine the system logs for peer cards or processes that may have failed. If the problem persists, or router performance is noticeably degraded, contact Cisco technical support. Copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

DC_DYNAMIC_XML_LOG-3-DC_DYNAMIC_XML_CANNOT_GET_XML_FILE_SIZE

|

3-Error

|

Unable to get file size of dynamic XML file dc_user_profiles.xml

|

Unable to get file size of dynamic XML file dc_user_profiles.xml

|

ewlc-client

|

LOG_STD_ACTION

|

DC_DYNAMIC_XML_LOG-3-DC_DYNAMIC_XML_CANNOT_LOAD_XML

|

3-Error

|

Unable to load dynamic XML file dc_user_profiles.xml

|

Unable to load dynamic XML file dc_user_profiles.xml

|

ewlc-client

|

LOG_STD_ACTION

|

DC_DYNAMIC_XML_LOG-3-DC_DYNAMIC_XML_CANNOT_OPEN_XML_FILE

|

3-Error

|

Unable to open dynamic XML file dc_user_profiles.xml

|

Unable to open dynamic XML file dc_user_profiles.xml

|

ewlc-client

|

LOG_STD_ACTION

|

DC_DYNAMIC_XML_LOG-3-DC_DYNAMIC_XML_CANNOT_PARSE_XML

|

3-Error

|

Unable to parse dynamic XML file dc_user_profiles.xml

|

Unable to parse dynamic XML file dc_user_profiles.xml

|

ewlc-client

|

LOG_STD_ACTION

|

DMI-2-CDB_MAN_SUB_FAIL

|

2-Critical

|

Failed to register as mandatory subscriber [chars] ([dec]): [chars]

|

A Confd error has occurred attempting to mark DMI as a mandatory subscriber

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-CHG_VRF_FAIL

|

2-Critical

|

The DMI application failed to set the correct virtual routing and forwarding network.

|

The DMI application failed to set the correct virtual routing and forwarding network; thus, it cannot communicate with Confd.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-CLI_CHANNEL_CLOSED

|

2-Critical

|

CLI engine event channel closed unexpectedly ([dec]): [chars].

|

The CLI engine event channel to the network element closed unexpectedly.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-2-CONFD_CB_REG_DONE_FAIL

|

2-Critical

|

Failed to complete callback registration [chars] ([dec]): [chars].

|

A DMI application cannot complete callback registration with Confd.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-CONFD_CB_REG_FAIL

|

2-Critical

|

Failed to register callback with Confd [chars] ([dec]): [chars].

|

A DMI application cannot register a particular callback with Confd.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-CONFD_CONNECT_FAIL

|

2-Critical

|

Failed to connect to Confd via [chars] socket [chars] ([dec]): [chars].

|

A DMI application cannot connect to Confd via a particular socket type.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-CONFD_INIT_FAIL

|

2-Critical

|

Failed to initialize Confd [chars] ([dec]): [chars].

|

Confd did not initialize properly.

|

ddmi-infra

|

Back out any recent yang model updates. Stop and restart netconf-yang.

|

DMI-2-CONFD_SUB_DONE_FAIL

|

2-Critical

|

Failed to complete subscription [chars] ([dec]): [chars].

|

A DMI application cannot complete subscriptions for changes to yang models.

|

ddmi-infra

|

Back out any recent model updates. Stop and restart netconf-yang.

|

DMI-2-CONFD_SUB_FAIL

|

2-Critical

|

Failed to subscribe [chars] model [chars] ([dec]): [chars].

|

A DMI application cannot subscribe for changes to a particular yang model.

|

ddmi-infra

|

Back out any recent model updates. Stop and restart netconf-yang.

|

DMI-2-CONTROL_SOCKET_ERROR

|

2-Critical

|

Confd control socket ready check returned an error [chars] ([dec]): [chars].

|

The control socket connection to Confd has returned an error.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-2-MAAPI_CONNECT_FAIL

|

2-Critical

|

Could not connect to Confd via DMI MAAPI socket [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to connect via MAAPI socket.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-MAAPI_WAIT_FAIL

|

2-Critical

|

Wait for Confd to initialize to phase two failed [chars] ([dec]): [chars].

|

Confd did not initialize properly.

|

ddmi-infra

|

Back out any recent yang model updates. Stop and restart netconf-yang.

|

DMI-2-NESD_CREATE_FAIL

|

2-Critical

|

Failed to create nes daemon.

|

Either an out-of-memory condition has been encountered, or the DMI CLI engine cannot connect to the network element.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-NESD_INIT_FAIL

|

2-Critical

|

Failed to initialize the network element synchronizer daemon

|

The nesd daemon failed to initialize.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-NESD_PREHOOK_INIT_FAIL

|

2-Critical

|

Failed to initialize component-specific add-ons to the network element synchronizer daemon

|

The nesd daemon failed to initialize its component-specific add-ons.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-NES_RESET_FAIL

|

2-Critical

|

Failed to reinitialize the DMI network element synchronizer daemon.

|

The network element synchronizer daemon cannot reset in order to recover from a critical error.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-NETCONF_SSH_CRITICAL

|

2-Critical

|

NETCONF/SSH: [chars]

|

A critical message from the NETCONF SSH daemon.

|

ddmi-infra

|

Not applicable

|

DMI-2-NOTIFICATION_READ_FAIL

|

2-Critical

|

Failed to read notification [chars] ([dec]): [chars].

|

An attempt to read an event from the Confd notification socket failed.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-2-RUNNING_DATASTORE_INVALID

|

2-Critical

|

Running datastore is invalid due to configuration failure during commit phase.

|

IOS configuration failed during commit phase of the transaction. As a result, running datastore is not in sync with IOS configuration. Configuration to IOS is not allowed until datastore becomes valid after full sync.

|

INVALID

|

Device will perform full-sync. CDB lock must be released by the controler to unblock full-sync.

|

DMI-2-SD_INIT_FAIL

|

2-Critical

|

Failed to initialize the syncfd daemon

|

The syncfd daemon failed to initialize.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-SD_RESET_FAIL

|

2-Critical

|

Failed to reinitialize the DMI syncfd daemon.

|

The syncfd daemon cannot reset in order to recover from a critical error.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-VTY_SERVER_RESET_FAIL

|

2-Critical

|

Failed to reinitializie VTY server utility instance.

|

Failed to reset VTY server utility in order to recover from critical error.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-2-WORKER_SOCKET_CLOSED

|

2-Critical

|

Confd worker closed unexpectedly [chars] ([dec]): [chars].

|

The worker socket connection to Confd has closed unexpectedly.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-2-WORKER_SOCKET_ERROR

|

2-Critical

|

Confd worker socket ready check returned an error [chars] ([dec]): [chars].

|

The worker socket connection to Confd has returned an error.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-3-AUTH_TIMED_OUT

|

3-Error

|

[chars] request from [chars]:[chars] for [chars] over [chars] timed out.

|

A AAA request timed out.

|

ddmi-infra

|

Check connectivity to the configured AAA server.

|

DMI-3-CDB_ABORT_FAIL

|

3-Error

|

Failed to abort transaction [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to abort a transaction.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-CDB_READ_FAIL

|

3-Error

|

Could not read the yang path '[chars]' from the DMI data store [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to read a specific model path from the DMI data store.

|

ddmi-infra

|

Download the model in question from the network element and verify the path exists. Update the model if needed.

|

DMI-3-CDB_SET_NAMESPACE_FAIL

|

3-Error

|

Could not set the model namespace '[chars]' for accessing the DMI data store [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to set a specific model namespace for accessing the DMI data store.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-CDB_START_FAIL

|

3-Error

|

Could not start session to read configuration from the DMI data store [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to open the DMI data store.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-CDB_SYNC_FAIL

|

3-Error

|

Confd subscription socket sync failed [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to sync the subscription socket.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-CLI_ENGINE_CONNECT_FAIL

|

3-Error

|

Failed to connect to network element.

|

DMI cannot connect to the network element in order to interact with its CLI parser.

|

ddmi-infra

|

Check the CLI engine protocol settings.

|

DMI-3-CLI_ENGINE_CONNECT_LOSS

|

3-Error

|

Detected connection to the network element has been lost. Attempting to reconnect

|

DMI has lost connection to the network element.

|

ddmi-infra

|

No action necessary.

|

DMI-3-CLI_ENGINE_EVENT_FAIL

|

3-Error

|

Failed to retrieve CLI engine event ([dec]): [chars].

|

DMI cannot retrieve its CLI engine event in order to interact with the network element CLI parser.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-CLI_ENGINE_LOG_LVL_FAIL

|

3-Error

|

Failed to set CLI engine logging level ([dec]): [chars].

|

DMI cannot set its CLI engine logging level.

|

ddmi-infra

|

Stop and restart DMI.

|

DMI-3-CLI_ENGINE_POLL_FAIL

|

3-Error

|

Failed to read CLI engine results - max polling attempts exceeded ([dec]).

|

DMI cannot read its CLI engine results in order to interact with the network element CLI parser.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. If problem continues, stop and restart netconf-yang

|

DMI-3-CLI_ENGINE_READ_EVENT_FAIL

|

3-Error

|

Failed to read CLI engine event ([dec]): [chars].

|

DMI cannot read its CLI engine event in order to interact with the network element CLI parser.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. If problem continues, stop and restart netconf-yang

|

DMI-3-CLI_ENGINE_READ_FAIL

|

3-Error

|

Failed to read CLI engine results ([dec]): [chars].

|

DMI cannot read its CLI engine results in order to interact with the network element CLI parser.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-CLI_ENGINE_RECONNECT_FAIL

|

3-Error

|

Error reconnecting to the network element ([dec]): [chars]

|

The CLI engine has lost its connection to the network element and attempted to reconnect with an error occurred.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-CLI_ENGINE_TOKEN_RETRY

|

3-Error

|

CLI engine authentication token is not available, retry for [dec] seconds

|

When IOSP-client connects to IOSP-server, it is authenticated by a session authentication token. The token is not available yet. Retry is made to retrieve the token.

|

ddmi-infra

|

None required

|

DMI-3-CLI_ENGINE_VTY_CREATE_FAIL

|

3-Error

|

The CLI engine failed to create a VTY instance ([dec]): [chars]

|

The DMI CLI engine cannot create a VTY instance.

|

ddmi-infra

|

Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

|

DMI-3-CLI_ENGINE_VTY_OPEN_FAIL

|

3-Error

|

The CLI engine failed to open a VTY ([dec]): [chars]

|

The DMI CLI engine cannot open a VTY.

|

ddmi-infra

|

Free up available VTY resources by closing unused VTYs. Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. If problem continues, stop and restart netconf-yang

|

DMI-3-CLI_ENGINE_VTY_TIMEOUT_FAIL

|

3-Error

|

The DMI CLI engine failed to disable the VTY timeout ([dec]): [chars]

|

DMI disables the VTY timeout for the network element synchronizer's VTY connection to ensure its number cannot be silently claimed by other VTY sessions.

|

ddmi-infra

|

None required

|

DMI-3-CLI_ENGINE_WRITE_FAIL

|

3-Error

|

Error writing the CLI: [chars] - [chars]

|

A CLI engine error occurred while send a command line to the network element's CLI parser

|

ddmi-infra

|

Enter the command line in question manually via the network element's console or vty. If successful, stop and restart netconf-yang and retry.

|

DMI-3-CLI_GEN_FAIL

|

3-Error

|

Failed to generate CLI change set [chars] ([dec]): [chars].

|

A Confd error has occurred when requesting the CLI change set for a transaction.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-DIFF_FAIL

|

3-Error

|

Error saving diff file: [chars]/[chars] - [chars]

|

An operating system error occurred while performing a diff of two files and redirecting to a third file.

|

ddmi-infra

|

Check free space on device. Clean up if necessary. Also, reducing the value of max-diag-messages-saved in the cisco-ia model may help.

|

DMI-3-DIR_EXISTS

|

3-Error

|

Message diagnostics directory '[chars]' exists, but is not a directory.

|

A existing file is conflicting with a directory name.

|

ddmi-infra

|

Remove or rename the offending file.

|

DMI-3-EDIT_REJECTED

|

3-Error

|

The NETCONF running datastore edit request from application [chars], user [chars], via [chars] was recieved while a synchronization from the device running-configuration to the NETCONF running datastore was in progress. The edit request was rejected. Resend the edit request when the running-configuration synchronization has completed.

|

A NETCONF running datastore edit request occurred simultaneously with a database synchronization operation. Thus, the request has been rejected.

|

ddmi-infra

|

Retry the NETCONF edit again later.

|

DMI-3-INIT_SYNC_FAIL

|

3-Error

|

Initial DMI sync failed.

|

DMI failed to synchronize the network element's running configuration with the DMI data store upon DMI startup.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-INTERNAL_ERROR

|

3-Error

|

Internal error - [chars] [dec]: [chars]

|

An unexpected internal error has occurred.

|

ddmi-infra

|

Consult man page for impacted area to interpret the error code and string.

|

DMI-3-INVALID_PRESERVE_PATH

|

3-Error

|

The NED preserve path specified |[chars]| does not exist. Please remove from the /native/cisco-ia/preserve-ned-path list.

|

A non-existent XPath has been specified to be preserved during complete syncs.

|

ddmi-infra

|

Remove the offending path from the /native/cisco-ia/preserve-ned-path list.

|

DMI-3-INVALID_REG_EXP

|

3-Error

|

The regular expression |[chars]| is invalid. Please remove from the '[chars]' model or via the CLI '[chars] [chars]'

|

An invalid regular expression has been specified which will not compile.

|

ddmi-infra

|

Remove the offending regular expression from the specified model or via "no CLI".

|

DMI-3-LOAD_SCHEMAS_FAIL

|

3-Error

|

Cannot load Confd schemas [chars] ([dec]): [chars].

|

DMI failed to load Confd schemas for yang model namespaces.

|

ddmi-infra

|

Back out any recent yang model updates. Stop and restart netconf-yang.

|

DMI-3-MAAPI_APPLY_TRANS_FAIL

|

3-Error

|

Failed to apply a transaction via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to apply a transaction via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_DELETE_FAIL

|

3-Error

|

Failed to delete model path '[chars]' via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to delete a model path via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_FINISH_TRANS_FAIL

|

3-Error

|

Failed to finish a transaction via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to finish a transaction via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_KILL_SESSION_FAIL

|

3-Error

|

Could not kill DMI MAAPI user session [dec] - [chars] ([dec]): [chars].

|

A parser lock timeout has occurred, and DMI attempted to kill the session holding the global lock, but failed.

|

ddmi-infra

|

Kill the NETCONF user session holding the global lock manually.

|

DMI-3-MAAPI_LOAD_FAIL

|

3-Error

|

Failed to load '[chars]' commands to model path '[chars]' via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to load commands to a model path via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_LOAD_FILE_FAIL

|

3-Error

|

Failed to load file '[chars]' via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to load commands from a file via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_LOCK_FAIL

|

3-Error

|

Failed to lock the DMI data store via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to lock the DMI data store via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_SAVE_FAIL

|

3-Error

|

Could not save model path '[chars]' to file via DMI MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to save a model path via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_START_TRANS_FAIL

|

3-Error

|

Could not start DMI MAAPI transaction [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to start a transaction via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_START_USER_FAIL

|

3-Error

|

Could not start DMI MAAPI user session [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to start a user session via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MAAPI_UNLOCK_FAIL

|

3-Error

|

Failed to unlock the NETCONF running data store via MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to unlock the DMI data store via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-MEM_UNAVAIL

|

3-Error

|

Memory was not available to perform the DMI action.

|

Insufficient system memory is available to perform the DMI action.

|

ddmi-infra

|

Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

|

DMI-3-MODEL_RESTORE_FAIL

|

3-Error

|

DMI failed to restore the model '[chars]' from the network element's running configuration to the DMI data store ([dec]): [chars].

|

DMI failed to restore the model '%s' from the network element's running configuration to the DMI data store.

|

ddmi-infra

|

Check the netconf-yang section of the network element's running configuration. If populated with non-default values, stop and restart netconf-yang. If problem continues, restore the model's configuration in question via Netconf

|

DMI-3-NETCONF_KILL_SESSION

|

3-Error

|

NETCONF session [dec] has held a parser configuration lock/NETCONF datastore global lock for the maximum time allowed and has been killed.

|

A parser lock timeout has occurred, and DMI has killed the corresponding NETCONF session.

|

ddmi-infra

|

Establish a new NETCONF session. Adjust your application to hold global locks for a shorter interval -- seconds, not minutes

|

DMI-3-NETCONF_SSH_ERROR

|

3-Error

|

NETCONF/SSH: [chars]

|

An error message from the NETCONF SSH daemon.

|

ddmi-infra

|

Not applicable

|

DMI-3-SAVE_FAIL

|

3-Error

|

Error saving file: [chars] - [chars]

|

An operating system error occurred while opening or writing to a diagnostic file.

|

ddmi-infra

|

Check free space on device. Clean up if necessary. Also, reducing the value of max-diag-messages-saved in the cisco-ia model may help.

|

DMI-3-SYNC_CLI_FILTER_ADD_FAIL

|

3-Error

|

Failed to add CLI configuration monitor filter ([dec]): [chars].

|

DMI cannot add a CLI filter to monitor for external CLI changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_CLI_FILTER_CREAT_FAIL

|

3-Error

|

Failed to create CLI configuration monitor filter for pattern '[chars]' ([dec]): [chars].

|

DMI cannot create a CLI filter to monitor for external CLI changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_CLI_FILTER_MODE_FAIL

|

3-Error

|

Failed to set mode for CLI configuration monitor filter ([dec]): [chars].

|

DMI cannot set the mode for its CLI filter to monitor for external CLI changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_ERR

|

3-Error

|

An attempt to synchronize the running configuration to the NETCONF running data store has failed: [chars]

|

An attempt to send the running-config to ConfD to repopulate its data store has failed.

|

ddmi-infra

|

Identify the offending CLI that makes the sync fail and delete it from the configuration.

|

DMI-3-SYNC_FAIL

|

3-Error

|

An attempt to synchronize the running configuration to the NETCONF running data store has failed.

|

An external change (outside of NETCONF or RESTCONF) has been detected. An attempt to send the running-config to Confd to repopulate its data store has failed.

|

ddmi-infra

|

Force a full sync via the 'sync-from' RPC.

|

DMI-3-SYNC_LOCK_FAIL

|

3-Error

|

Failed to lock the NETCONF running data store via MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to lock the DMI data store via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-SYNC_MODULE_CHECK_ADD_FAIL

|

3-Error

|

Failed to add module up check ([dec]): [chars].

|

DMI cannot add a module up check to monitor for module up status.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_OIR_FILTER_ADD_FAIL

|

3-Error

|

Failed to add OIR monitor filter ([dec]): [chars].

|

DMI cannot add an OIR filter to monitor for OIR induced configuration changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_OIR_FILTER_CREAT_FAIL

|

3-Error

|

Failed to create OIR monitor filter ([dec]): [chars].

|

DMI cannot create an OIR filter to monitor for OIR induced configuration changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_SYSLOG_FILTER_ADD_FAIL

|

3-Error

|

Failed to add syslog monitor filter ([dec]): [chars].

|

DMI cannot add a syslog filter to monitor for external CLI changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_SYSLOG_FILTER_CREAT_FAIL

|

3-Error

|

Failed to create syslog monitor filter for pattern '[chars]' ([dec]): [chars].

|

DMI cannot create a syslog filter to monitor for external CLI changes.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration.

|

DMI-3-SYNC_UNLOCK_FAIL

|

3-Error

|

Failed to unlock the NETCONF running data store via MAAPI [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to unlock the DMI data store via MAAPI.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-VTY_NUM_FAIL

|

3-Error

|

DMI failed to retrieve its tty number from the network element

|

DMI must keep track of its tty number it uses to send command lines to the network element's parser in order to avoid triggering its own sync events

|

ddmi-infra

|

Check that the 'show users line' command line is working

|

DMI-3-VTY_SERVER_CREAT_FAIL

|

3-Error

|

Failed to create VTY server utility instance.

|

Failed to create VTY server utility instance for DMI operational data use.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-3-VTY_SERVER_START_FAIL

|

3-Error

|

Failed to start VTY server utility instance.

|

Failed to start VTY server utility instance for DMI operational data use.

|

ddmi-infra

|

Stop and restart netconf-yang.

|

DMI-4-CANDIDATE_DATASTORE_DIRTY

|

4-Warning

|

Synchronization of the running configuration to the running datastore is deferred because the candidate datastore is dirty. Commit or discard the uncommitted configuration.

|

Configuration is performed from the IOS terminal while the candidate datastore has uncommitted configuration. The system cannot perform sync until the configuration in the datastore is either committed or discarded.

|

INVALID

|

Commit or discard the configuration in the candidate datastore in order for the sync to proceed.

|

DMI-4-CDB_MAINTENANCE_MODE

|

4-Warning

|

WARNING!!! - CDB MAINTENANCE MODE IS ACTIVE - [chars]. This mode is intended only for Cisco support - it must be disabled for normal NETCONF operation.

|

A Cisco-support only NETCONF mode has been enabled as a recovery mechanism for an out-of-sync condition.

|

ddmi-infra

|

Disable this mode in order to return the device to normal NETCONF operation.

|

DMI-4-CLI_ENGINE_ENABLE_FAIL

|

4-Warning

|

The DMI CLI engine failed to enable the network element's CLI parser (enter privileged mode) ([dec]): [chars]

|

DMI cannot enter privileged mode when communicating with the network element's CLI parser.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. Check AAA settings for the Netconf/Restconf user account.

|

DMI-4-CLI_ENGINE_RC_FAIL

|

4-Warning

|

The DMI CLI engine failed to get the overall return code from the command '[chars]' ([dec]): [chars]

|

DMI cannot read CLI engine return code for the particular command.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. If problem continues, stop and restart netconf-yang

|

DMI-4-CLI_ENGINE_STATE_FAIL

|

4-Warning

|

Failed to query the CLI engine state ([dec]): [chars]

|

DMI cannot read its CLI engine state.

|

ddmi-infra

|

Perform a manual sync operation to ensure the DMI data store is in sync with the network element's running configuration. If problem continues, stop and restart netconf-yang

|

DMI-4-CLI_LOCK_FAIL

|

4-Warning

|

Failed to obtain exclusive access to the IOS parser: [chars].

|

An IOS parser error has occurred attempting to obtain a configuration parser lock.

|

ddmi-infra

|

Retry NETCONF operation.

|

DMI-4-CLI_LOCK_OVERRIDE

|

4-Warning

|

Configuration lock cleared and obtained by NETCONF session.

|

An IOS parser lock has been cleared to avoid conflict with NETCONF session.

|

ddmi-infra

|

Retry CLI operation after NETCONF session completes.

|

DMI-4-CLI_ROLLBACK_WARN

|

4-Warning

|

CLI rollback warning: tid ([dec]): [chars].

|

A Confd induced CLI transaction was aborted and during the rollback CLIs, an error was returned

|

ddmi-infra

|

Confirm that the network element's running configuration is in the original state before the failed transaction

|

DMI-4-CLI_UNLOCK_FAIL

|

4-Warning

|

Failed to unlock the IOS parser store: [chars].

|

An IOS parser error has occurred attempting to unlock the parser lock.

|

ddmi-infra

|

Retry NETCONF operation.

|

DMI-4-CONFD_ROLLBACK_WARN

|

4-Warning

|

Error copying Confd rollback file ([dec]): [chars]

|

An error occurred saving the Confd rollback information.

|

ddmi-infra

|

Please enable rollback in Confd. Check for free file system space.

|

DMI-4-CONTROL_SOCKET_CLOSED

|

4-Warning

|

Confd control socket closed [chars] ([dec]): [chars].

|

The control socket connection to Confd has closed unexpectedly.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-4-DIAG_WARN

|

4-Warning

|

Unable to prepare file system for message diagnostics.

|

An error occurred saving DMI message diagnostics.

|

ddmi-infra

|

Check for free file system space.

|

DMI-4-NETCONF_TRACE_WARN

|

4-Warning

|

Error copying netconf.trace.

|

An error occurred saving the Netconf trace information.

|

ddmi-infra

|

Please enable netconfTraceLog in Confd. Check for free file system space.

|

DMI-4-RUNNING_DATASTORE_VALID

|

4-Warning

|

Running datastore is valid.

|

Running datastore is valid after successful full-sync operation.

|

INVALID

|

Rollback configurations using rollback-files RPC to bring device into well known state.

|

DMI-4-SUB_READ_FAIL

|

4-Warning

|

Confd subscription socket read failed [chars] ([dec]): [chars].

|

A Confd error has occurred attempting to read the subscription socket.

|

ddmi-infra

|

DMI will reset. No action necessary.

|

DMI-5-ACTIVE

|

5-Notice

|

process is in steady state.

|

process is in steady state.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-AUTHENTICATION_FAILED

|

5-Notice

|

Authentication failure from [chars]:[chars] for [chars] over [chars].

|

A user failed to authenticate.

|

ddmi-infra

|

No action is required.

|

DMI-5-AUTHORIZATION_FAILED

|

5-Notice

|

User '[chars]' from [chars]:[chars] was not authorized for [chars] over [chars].

|

A user was not authorized for the requested service.

|

ddmi-infra

|

No action is required.

|

DMI-5-AUTH_PASSED

|

5-Notice

|

User '[chars]' authenticated successfully from [chars]:[chars] for [chars] over [chars]. External groups: [chars]

|

A user authenticated successfully for a service.

|

ddmi-infra

|

No action is required.

|

DMI-5-CONFIG_I

|

5-Notice

|

Configured from [chars] by [chars], transaction-id [dec]

|

A change to the running configuration was performed using NETCONF or RESTCONF.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-INITIALIZED

|

5-Notice

|

process has initialized.

|

process has initialized.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-NACM_INIT

|

5-Notice

|

NACM configuration has been set to its initial configuration.

|

The running-config under the /nacm tree has been set to its initial configuration.

|

ddmi-infra

|

No action is required.

|

DMI-5-NACM_READRULES

|

5-Notice

|

NACM readrules for privilege level [dec] loaded successfully.

|

NACM rules to permit readonly access loaded successfully.

|

ddmi-infra

|

No action is required.

|

DMI-5-RESCUE_CFG_APPLIED

|

5-Notice

|

Rescue config applied successfully.

|

Rescue configuration applied successfully.

|

ddmi-infra

|

No action is required.

|

DMI-5-RESCUE_CFG_DELETED

|

5-Notice

|

Rescue config deleted successfully.

|

Rescue configuration deleted successfully.

|

ddmi-infra

|

No action is required.

|

DMI-5-RESCUE_CFG_SAVED

|

5-Notice

|

Rescue config saved successfully.

|

Rescue configuration saved successfully.

|

ddmi-infra

|

No action is required.

|

DMI-5-RESET

|

5-Notice

|

process internal state reset.

|

process internal state reset.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-SYNC_COMPLETE

|

5-Notice

|

The running configuration has been synchronized to the NETCONF running data store.

|

An external change (outside of NETCONF or RESTCONF) has been detected; thus, the running-config has been sent to Confd to repopulate its data store.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-SYNC_NEEDED

|

5-Notice

|

Configuration change requiring running configuration sync detected - '[chars]'. The running configuration will be synchronized to the NETCONF running data store.

|

A configuration change that may trigger additional changes has been detected; thus, the running-config will be sent to Confd to repopulate its data store.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-5-SYNC_START

|

5-Notice

|

Synchronization of the running configuration to the NETCONF running data store has started.

|

An external change (outside of NETCONF or RESTCONF) has been detected; thus, the running-config will be sent to Confd to repopulate its data store.

|

ddmi-infra

|

Informational only. No action required.

|

DMI-6-NETCONF_SSH_INFO

|

6-Information

|

NETCONF/SSH: [chars]

|

An informational message from the NETCONF SSH daemon.

|

ddmi-infra

|

Not applicable

|

DMI-7-GEN_DEBUG

|

7-Debug

|

DMI DEBUG [chars] [chars]

|

A debug message for syslog consumption. For troubleshooting wihtout btrace

|

ddmi-infra

|

Not applicable

|

DOT11_LOG-3-CLIENT_DOT11_ERROR

|

3-Error

|

Error in [chars]

|

General Client Dot11 Error Message.

|

ewlc-client

|

LOG_STD_ACTION

|

DOT1X-3-PROC_START_ERR

|

3-Error

|

Dot1x unable to start.

|

The system failed to create the Dot1x process.

|

polaris-smd

|

Restart Dot1x process by entering <cmd>dot1x system-auth-control<cmd> command. If this message recurs, Reload the device.

|

DOT1X-3-UNKN_ERR

|

3-Error

|

An unknown operational error occurred.

|

The Dot1x process cannot operate due to an internal system error.

|

polaris-smd

|

Reload the device/process

|

DOT1X-4-INFO_EAPOL_PING_RESPONSE

|

4-Warning

|

The interface [chars] has an 802.1x capable client with MAC [chars]

|

An EAPOL ping was sent out on this port to determine 802.1x readiness of the client attached. An EAPOL response has been received by the device such as a PC.

|

polaris-smd

|

No action required.

|

DOT1X-4-MEM_UNAVAIL

|

4-Warning

|

Memory was not available to perform the 802.1X action. AuditSessionID [chars]

|

Insufficient system memory is available to perform the Dot1x Authentication.

|

polaris-smd

|

Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

|

DOT1X-5-FAIL

|

5-Notice

|

Authentication failed for client ([chars]) with reason ([chars]) on Interface [chars] AuditSessionID [chars] [chars] [chars]

|

Dot1x authentication was unsuccessful.

|

polaris-smd

|

No action is required.

|

DOT1X-5-RESULT_OVERRIDE

|

5-Notice

|

Authentication result overridden for client ([chars]) on Interface [chars] AuditSessionID [chars]

|

Authentication result was overridden

|

polaris-smd

|

No action is required.

|

DOT1X-5-SUCCESS

|

5-Notice

|

Authentication successful for client ([chars]) on Interface [chars] AuditSessionID [chars] Username [chars]

|

Dot1x authentication was successful.

|

polaris-smd

|

No action is required.

|

DTLS_AUDIT_MESSAGE-6-FIPS_AUDIT_FCS_DTLSS_EXT_2_DTLS_REPLAY_ATTACK

|

6-Information

|

User ID: [chars] - DTLS Replay Attack for connection closed

|

DTLS Replay Attack for connection closed

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_AUDIT_MESSAGE-6-FIPS_AUDIT_FCS_DTLSS_EXT_2_DTLS_REPLAY_ATTACK_DETECTED

|

6-Information

|

User ID: [chars] - DTLS Replay Attack detected for Source IP [chars] and Dest IP [chars]

|

DTLS Replay Attack detected for Source IP and Dest IP

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_AUDIT_MESSAGE-6-FIPS_AUDIT_FPT_ITT_1_DTLS_SESSION_CLOSED

|

6-Information

|

User ID: [chars] - DTLS peer has closed the connection, cipher [chars]

|

DTLS connection established with peer

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_AUDIT_MESSAGE-6-FIPS_AUDIT_FPT_ITT_1_DTLS_SESSION_ESTABLISHED

|

6-Information

|

User ID: [chars] - DTLS connection established with peer, cipher [chars]

|

DTLS connection established with peer

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_AUDIT_MESSAGE-6-FIPS_AUDIT_FPT_ITT_1_DTLS_SESSION_HANDSHAKE_FAILURE

|

6-Information

|

User ID: [chars] - Failed to complete DTLS handshake with peer, reason: [chars]

|

Failed to complete DTLS handshake with peer

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_TRACE_MSG-3-WLC_DTLS_ERR

|

3-Error

|

DTLS Error, [chars]

|

General ewlc Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

DTLS_TRACE_MSG-3-X509_CERT_VERIFY_ERR

|

3-Error

|

Cert verify Error, [chars]

|

General ewlc Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

EAP-2-PROCESS_ERR

|

2-Critical

|

EAP critical error [chars]

|

This is critical condition where the router could not perform EAP process related operation.

|

polaris-smd

|

Review SM logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log. Reload the device/process.

|

EAP-3-BADPKT

|

3-Error

|

IP=[chars] HOST=[chars]

|

This messages informs that the router received an invalid or malformed EAP packet from the specified host.

|

polaris-smd

|

Check specified host for EAP operation.

|

EAP-6-FIPS_UNSUPPORTED_METHOD

|

6-Information

|

Method [chars] in eap profile [chars] is not allowed in FIPS mode

|

This message informs that a method is not supported in FIPS mode.

|

polaris-smd

|

Use FIPS supported methods - PEAP, TLS and FAST

|

EAP-6-MPPE_KEY

|

6-Information

|

IP=[chars] MPPE_RECV_KEY_LENGTH=[dec]

|

This messages informs that the router received MPPE KEY for the specified host.

|

polaris-smd

|

No action is required.

|

EMD-0-EVENT_LIBRARY

|

0-Emergency

|

An event facility initialization or maintenance function failed because [chars]

|

An event facility initialization or maintenance function failed. This error could be due to a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the card.

|

EMD-0-RESOLVE_FRU

|

0-Emergency

|

Failed to determine [chars] card because [chars]

|

The system was unable to to determine a card state. This error could be due to a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the card.

|

EMD-0-SERVICES_INITIALIZATION

|

0-Emergency

|

Failed to initialize general application services because [chars]

|

The system failed to initialize the application services. This error could be due to a software defect or system resource limitation.

|

iosxe-chassismgr

|

Restart the card.

|

EMD-3-IDPROM_ACCESS

|

3-Error

|

Failed access or process an IDPROM because [chars]

|

The system failed to access an IDPROM or an IDPROM process failed. This error can occur from a hardware defect, software defect, or incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the logs for IDPROM and hardware errors.

|

EMD-3-IDPROM_SENSOR

|

3-Error

|

One or more sensor fields from the idprom failed to parse properly because [chars].

|

One or more IDPROM sensor fields failed to parse properly. The most likely reason is a checksum failure in the IDPROM from incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the logs for IDPROM and hardware errors.

|

EMD-3-PFU_INITIALIZATION

|

3-Error

|

The RP has failed to initialize a Power Supply/Fan module controller because [chars]

|

The route processor (RP) failed to initialize a power supply or a fan module controller. This error could be caused by a hardware defect or a C2W access failure.

|

iosxe-chassismgr

|

Examine the logs for C2W and hardware errors.

|

EMD-3-SENSOR_INITIALIZATION

|

3-Error

|

Failed to initialize sensor monitoring because [chars].

|

The system failed to initialize an IDPROM sensor monitoring process. This error can occur from a hardware defect, software defect, or incorrect IDPROM content.

|

iosxe-chassismgr

|

Examine the logs for IDPROM and hardware errors.

|

EPM-4-ACL_CONFIG_ERROR

|

4-Warning

|

ACL NAME '[chars]' | ACE SEQUENCE [dec] | RESULT FAILURE | REASON [chars]

|

This message indicates that adding an ACE to the specified ACL was ignored because of wrong configuration

|

polaris-smd

|

Change ACE configuration for the specifed ACL

|

EPM-4-POLICY_APP_FAILURE

|

4-Warning

|

Policy Application Failed for Client [[chars]] MAC [[chars]] AuditSessionID [[chars]] for POLICY_TYPE [chars] POLICY_NAME [chars] REASON [chars]

|

This message indicates that the displayed policy for the client could not be applied by the EPM

|

polaris-smd

|

Policy application failure could happen due to multiple reasons.The reason for the failure is notified to the client and the client has to take appropriate action based on it

|

EPM-6-AAA

|

6-Information

|

POLICY [chars]| EVENT [chars]

|

This message indicates a download request has been sent/downloaded successfully for the specified dACL

|

polaris-smd

|

No action required

|

EPM-6-AUTH_ACL

|

6-Information

|

POLICY [chars]| EVENT [chars]

|

his message indicates a AUTH_DEF_ACL or AUTH_DEF_ACL_OPEN has been applied or removed

|

polaris-smd

|

No action required

|

EPM-6-IPEVENT

|

6-Information

|

IP [chars]| MAC [chars]| AuditSessionID [chars]| EVENT [chars]

|

This message indicates the IP event Wait/Release/Assignment that has occured with respect to the specified host

|

polaris-smd

|

No action required

|

EPM-6-POLICY_APP_SUCCESS

|

6-Information

|

Policy Application succeded for Client [[chars]] MAC [[chars]] AuditSession ID [[chars]] for POLICY_TYPE [[chars]] POLICY_NAME [[chars]]

|

This message indicates that the displayed policy for the client has been applied successfully by the EPM

|

polaris-smd

|

No action required

|

EPM-6-POLICY_REQ

|

6-Information

|

IP [chars]| MAC [chars]| AuditSessionID [chars]| EVENT [chars]

|

This message indicates that a policy application/remove request has been received by the EPM

|

polaris-smd

|

No action required

|

EPM_PLUGIN-5-ERR_HS20_URLFILTER_NOT_CONFIGURED

|

5-Notice

|

Attempt to enable url filtering for Hotspot 2.0 client [chars] without having an Hotspot 2.0 urlfilter configured

|

An attempt was made to activate post-auth Hotspot 2.0 url filtering on the client, as requested by the Radius server but no urlfilter list name configured under the wireless hotspot anqp-server linked with the wireless policy profile.

|

ewlc-spwifi

|

Make sure a valid urlfilter list name is configured under the wireless hotspot anqp-server profile linked with the wireless policy profile

|

EPM_PLUGIN-5-ERR_VLAN_NOT_FOUND

|

5-Notice

|

Attempt to assign non-existent or shutdown VLAN [chars] to 802.1x port [chars] AuditSessionID [chars]

|

An attempt was made to assign a VLAN to an 802.1x port, but the VLAN was not found in the VTP database.

|

polaris-smd

|

Make sure the VLAN exists and is not shutdown or use another VLAN.

|

EPM_PLUGIN-5-IGNORED_VLAN_VALIDATION

|

5-Notice

|

Vlan [chars] not defined on the controller, choosing Vlan [dec]

|

Either the client is export-foreign or fallback-vlan CLI is configured

|

polaris-smd

|

Check if fallback-vlan is configured or if the client is export foreign. In such a case, no action needs to be taken.

|

EPM_PLUGIN-5-PRINT_SEQUENCE

|

5-Notice

|

Creating ACE [dec] for ACL [chars]

|

Every 10000th ACE and its ACL name printed to indicate the ACEs being created.

|

polaris-smd

|

Please check that the ACE count matches the configured ACE count.

|

EPM_PLUGIN-5-VLAN_ASSIGN

|

5-Notice

|

Vlan assignment successful for client : [chars] with Vlan id : [dec] on Interface : [chars], AuditSessionID is [chars]

|

The syslog indicates that the Vlan was assigned to the client

|

polaris-smd

|

No action is required.

|

EPM_PLUGIN-6-STICKY_TIMER_START

|

6-Information

|

Sticky timer of [dec] seconds started for mac [chars] interface [chars] for template [chars]

|

Log is used to notify the start of the sticky timer

|

polaris-smd

|

Sticky timer has begun. No action needs to be taken.

|

EPOCH-6-EPOCH_REJECTED

|

6-Information

|

Peer [chars] has rejected epoch: [chars]

|

This error occurs if epoch from shell-manager has been rejected by the peer.

|

iosxe-shellmgr

|

Check the epoch and peer state.

|

EVUTIL-3-PERMISSION

|

3-Error

|

Operation not permitted for pid [dec] tid [dec]

|

Eventlib has detected that a process has attempted to invoke an API that is listed as having a level of permission.

|

iosxe-binos-utils

|

Review the process logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

EVUTIL-3-PREREQUISITE_INIT

|

3-Error

|

A preferred library has failed to initialize: [chars]

|

Eventlib has detected that a preferred library which provides infrastructure services has failed to fully initialize.

|

iosxe-binos-utils

|

Review the process logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at http://www.cisco.com/tac. With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl. If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

|

EVUTIL-6-PREREQUISITE

|

6-Information

|

Preferred library is absent

|

Eventlib has detected that a preferred library is missing from the process.

|

iosxe-binos-utils

|

This is an informational message.

|

EWLC_HA_LIB_MESSAGE-3-BULK_SYNC_STATE_ERR

|

3-Error

|

Error: Bulk sync status : [chars]

|

Bulk sync status Error message. TERMINATED - Bulk-sync terminated

|

ewlc-ha

|

LOG_STD_NO_ACTION

|

EWLC_HA_LIB_MESSAGE-3-WIRELESS_CONFIG_SYNC_FAIL

|

3-Error

|

Error: Wireless config sync not complete. Reloading the WLC!

|

Switchover happens before wireless config sync is complete!

|

ewlc-ha

|

LOG_STD_ACTION

|

EWLC_HA_LIB_MESSAGE-6-BULK_SYNC_STATE_INFO

|

6-Information

|

INFO: Bulk sync status : [chars]

|

Bulk sync status INFO message. COLD - Bulk-sync ongoing. CONFIG_DONE - critical DB sync complete. WARM - Most of the DB's synced. HOT - Bulk-sync completed

|

ewlc-ha

|

LOG_STD_NO_ACTION

|

EWLC_INFRA_MESSAGE-3-EWLC_EVENTHOG

|

3-Error

|

Event name: [chars]

|

System has detected an excessive number of sub-events. Normal WLC functionality may be impacted.

|

ewlc-app-infra

|

LOG_STD_ACTION

|

EWLC_INFRA_MESSAGE-3-EWLC_GEN_ERR

|

3-Error

|

Error in [chars]

|

General ewlc Error Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

EWLC_INFRA_MESSAGE-4-EWLC_CAC_WARNING_MSG

|

4-Warning

|

CPU Utilization [chars]

|

CPU utilisation for the process has breached the monitored level, some functionality may be impacted. If the condition persists, action may be needed.

|

ewlc-ap

|

If the condition is transient and does not occur frequently, these messages can be ignored otherwise an investigation is needed. LOG_STD_ACTION

|

EWLC_INFRA_MESSAGE-6-EWLC_CAC_INFO

|

6-Information

|

CPU Utilization [chars]

|

CPU Utilisation for the process has recovered below the monitored level

|

ewlc-ap

|

LOG_STD_NO_ACTION

|

EWLC_UTILITY_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_1_WPA2_INPUT_TOO_LARGE

|

3-Error

|

User ID: [chars] - Failed to compute PRF mode ([dec]), size ([dec]) - input is too large

|

Failed to compute PRF mode because of input is too large

|

iosxe-binos-utils

|

LOG_STD_RECUR_ACTION

|

EWLC_UTILITY_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_1_WPA2_INVALID_MODE

|

3-Error

|

User ID: [chars] - Failed to compute PRF mode ([dec]), size ([dec]) - invalid mode

|

Failed to compute PRF mode because of invalid mode

|

iosxe-binos-utils

|

LOG_STD_RECUR_ACTION

|

EWLC_UTILITY_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_1_WPA2_OUTPUT_BUFFER_SMALL

|

3-Error

|

User ID: [chars] - Failed to compute PRF mode ([dec]), size ([dec]) - output buffer is too small

|

Failed to compute PRF mode because of output buffer is too small

|

iosxe-binos-utils

|

LOG_STD_RECUR_ACTION

|

EZMAN_CLIENT-2-ECC_DOUBLE_BIT_ERROR

|

2-Critical

|

Double bit ECC errors observed. NP (CC card) is going to be reloaded to recover

|

ECC error observed on the NP device.Reset the NP Device.

|

asr1k-ether-lc

|

This error is usually self-correcting. If the problem persists, the CC card/hardware may need to be replaced.

|

EZMAN_CLIENT-3-ECC_SINGLE_BIT_ERROR

|

3-Error

|

Single bit ECC error

|

ECC error observed on the NP device.Reset the NP Device.

|

asr1k-ether-lc

|

This error is usually self-correcting. If the problem persists, the MIP100 hardware may need to be replaced.

|

EZMAN_CLIENT-3-OBJECT_FAIL

|

3-Error

|

Failed to bringup [chars]. Failure reason is [chars]

|

Bringup of object(NP/Bay/Interface) has failed in EZMAN. This can be due to any hardware/software failures and can be a serious error

|

asr1k-ether-lc

|

Restart the Linecard.

|

EZMAN_CLIENT-3-VLAN_STATS_ERR

|

3-Error

|

NP Counter Read Failed for Vlan [dec] [dec]

|

NP VLAN statistics error.

|

asr1k-ether-lc

|

Continous MSG of these Events, Trigger the reboot of the system

|

EZMAN_CLIENT-5-EZ_CLIENT_VLAN_FULL

|

5-Notice

|

TCAM Full VLAN is not Able to add

|

Rx Sync Failed for Interlaken, Status Timer Expired. So, Resetting the Rx Interlaken Core

|

asr1k-ether-lc

|

No user action is required.

|

EZMAN_INFRA-3-PLATFORM_ID_ERR

|

3-Error

|

Invalid HW Part number([dec]) and HW Revision([dec])

|

HW Part number and revision read from the IDPROM are not showing up expected values which means the IDPROM is either corrupted or incorrectly programmed.

|

asr1k-ether-lc

|

Possible Hardware issue. Change the hardware.

|

EZMAN_RM-2-FPGA_VERSION_CHECK_ERR

|

2-Critical

|

CASTOR FPGA[[dec]] version does not meet minimum required version. Read version : 0x%x, Min Req Version : 0x%x

|

Castor FPGA version requirement not met.

|

asr1k-ether-lc

|

Copy the message exactly as it appears on the console or in the system log, collect the output of show tech-support and any other relevant logs, and contact your Cisco technical support representative.

|

EZMAN_RM-2-SEM_ERR

|

2-Critical

|

CASTOR FPGA[[dec]] - SEU event has occurred. Event code: [dec], SLR: 0x%x, Frame: 0x%x, Word, 0x%x, Bit: 0x%x

|

A Single Event Upset (SEU) event has occurred. These events may occur at any point of time, but are considered to be rare.

|

asr1k-ether-lc

|

If the error is seen only once, there is no need for anything to be done. If these errors are appearing continuously/persistently, please copy over the logs as they appear in the console, collect the output of show tech-support and any other relevant logs, and contact your Cisco technical support representative.

|

EZMAN_RM-3-L2_BLOCK_EVENT

|

3-Error

|

L2 Block Event Node:[chars] (0x%08X - Tree [dec] Instance [dec])

|

NP of L2 is generating Events.

|

asr1k-ether-lc

|

Continous MSG of these Events, Trigger the reboot of the system

|

EZMAN_RM-3-SERDES_AUTOTUNE_FAIL

|

3-Error

|

Serdes Autotune [chars] on lane [dec]

|

NP5 Serdes RX is unable to autotune to the peer device's TX. This is a physical layer issue between NP5 and peer device.

|

asr1k-ether-lc

|

OIR the Host-card if possible.

### F to J

|

Facility-Severity-Mnemonic

|

Severity-Meaning

|

Message

|

Message-Explanation

|

Component

|

Recommended-Action

|

FED-0-HWSTALL

|

0-Emergency

|

ASIC [dec] CORE [dec] Packet Buffer Complex Stalled. Switch will be reloaded\n

|

The specified asic/core packet buffer complex stalled. This is a critical error. This switch will reload. If there is a redundant switch, switch over will happen

|

polaris-platform_mgr

|

No action is required

|

FED-2-INIT_FAILED

|

2-Critical

|

Module [chars] failed initialization\n[chars]

|

The specified module failed initialization. The switch will reload.

|

polaris-platform_mgr

|

No action is required

|

FED3_EPC_ERRMSG-4-UNSUPPORTED

|

4-Warning

|

EPC on interface [chars] is not supported.To recover, Stop the capture.\n

|

Unsupported configuration.

|

INVALID

|

Stop the capture on %s interface.\n

|

FED3_L2M-4-RSRC_group_limit

|

4-Warning

|

Layer2 Multicast current snooping group scale [[dec]] is exceeding the recommended scale [[dec]], Consider reducing the joins.

|

Hardware may still support the scale, but the system should not exceed the recommended scale to remain functional

|

INVALID

|

Find out the total snooping groups across ipv4 and ipv6, consider reducing the joins to the groups as switch is not capable or disable the snooping for few Vlans as needed

|

FED3_L2M-4-RSRC_group_ports_limit

|

4-Warning

|

Layer2 Multicast current group ports scale [[dec]] is exceeding the recommended scale [[dec]], Consider reducing the joins.

|

Hardware may still support the scale, but the system should not exceed the recommended scale to remain functional

|

INVALID

|

Find out the total group ports across ipv4 and ipv6, consider reducing the joins to the groups as switch is not capable or disable the snooping for few Vlans as needed

|

FED3_L3M_SYS_MSG-3-RSRC_IPv4_ERR

|

3-Error

|

Failed to allocate the hardware resource for ipv4 multicast entry. Use \'show platform software fed [switch] <module> ip multicast retry mroute\' for details.

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED3_L3M_SYS_MSG-3-RSRC_IPv6_ERR

|

3-Error

|

Failed to allocate the hardware resource for ipv6 multicast entry. Use \'show platform software fed [switch] <module> ipv6 multicast retry mroute\' for details.

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED3_L3M_SYS_MSG-4-RSRC_mioitem_limit

|

4-Warning

|

Layer3 Multicast current oif scale [[dec]] is exceeding the recommended scale [[dec]], Consider reducing the multicast routes or PIM Joins.

|

Hardware may still support the scale, but the system should not exceed the recommended scale to remain functional

|

INVALID

|

Find out the total mioitems across ipv4 and ipv6, consider reducing the joins to the groups as switch is not capable

|

FED3_L3M_SYS_MSG-4-RSRC_mroute_limit

|

4-Warning

|

Layer3 Multicast current mroute scale [[dec]] is exceeding the recommended scale [[dec]], Consider reducing the multicast routes or PIM Joins.

|

Hardware may still support the scale, but the system should not exceed the recommended scale to remain functional

|

INVALID

|

Find out the total mroutes across ipv4 and ipv6, consider reducing the joins to the groups as switch is not capable

|

FED3_L3M_SYS_MSG-6-RSRC_Recovered

|

6-Information

|

Failed Multicast hardware resources recovered. Multicast replication will be operational again.

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED3_L3_ERRMSG-3-L3_FIB_OUT_OF_RESOURCE

|

3-Error

|

Failed to program [chars] fib [chars]/[dec] in NPU due to out of resource\n

|

Running out of Hardware resource to support the scale of this L3 FIB feature.

|

INVALID

|

Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform software fed active ip/ipv6 route summary

|

FED3_L3_ERRMSG-3-L3_PORT_OUT_OF_RESOURCE

|

3-Error

|

Failed to program port [chars] in NPU due to out of resource\n

|

Running out of Hardware resource to support the scale of the L3 Port feature.

|

INVALID

|

Verify supported scale for the platform from sdm and reduce the L3 Port scale accordingly. Capture show platform hardware fed active fwd-asic resource utilization

|

FED3_L3_ERRMSG-3-UNSUPPORTED_ACTION

|

3-Error

|

ERROR:[chars] Additionally, please remove this command from the interface config mode.\n

|

The specified action is not supported on this platform.

|

INVALID

|

Find out more about this unsupported functionality from the release documents and remove the command from the interface config mode

|

FED3_L3_ERRMSG-6-ADVISORY_NOTICE

|

6-Information

|

Advisory Notice: [chars] \n

|

This message is to bring attention to the user about certain capabilities and limitations of a feature.

|

INVALID

|

No action is needed. Please be mindful of the limitations.

|

FED3_MPLS_ERRMSG-3-mpls_unsupported_feature

|

3-Error

|

Unsupported feature. Failed to program. [chars] in software or hardware\n

|

The feature is not yet supported.

|

INVALID

|

Find out more about this unsupported feature from the release documents and remove the command from the interface config mode

|

FED3_MPLS_ERRMSG-4-MPLS_L2VPN_ATOM_DISP_PAUSE

|

4-Warning

|

Critical limit reached for [chars] resource. MPLS L2VPN ATOM_DISP Create PAUSED.\n

|

MPLS L2VPN ATOM DISP creations are paused as needed resources(mentioned in error message) are not available so new entries can not be programmed in HW.

|

INVALID

|

Find out from error messages about the resources that are not available. Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls routes summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-4-MPLS_L2VPN_ATOM_IMP_PAUSE

|

4-Warning

|

Critical limit reached for [chars] resource. MPLS L2VPN ATOM_IMP Create PAUSED.\n

|

MPLS L2VPN ATOM IMP creations are paused as needed resources(mentioned in error message) are not available so new entries can not be programmed in HW.

|

INVALID

|

Find out from error messages about the resources that are not available. Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls routes summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-4-MPLS_L2VPN_XCON_AC_PAUSE

|

4-Warning

|

Critical limit reached for [chars] resource. MPLS L2VPN XCON_AC Create PAUSED.\n

|

MPLS L2VPN XCON_AC creations are paused as needed resources(mentioned in error message) are not available so new entries can not be programmed in HW.

|

INVALID

|

Find out from error messages about the resources that are not available. Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls routes summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-4-MPLS_LABEL_PAUSE

|

4-Warning

|

Critical limit reached for [chars] resource. MPLS Label Create PAUSED.\n

|

MPLS Label OCE creations are paused as needed resources(mentioned in error message) are not available so new entries can not be programmed in HW.

|

INVALID

|

Find out from error messages about the resources that are not available. Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls routes summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-4-MPLS_LENTRY_PAUSE

|

4-Warning

|

Critical limit reached for [chars] resource. Lentry Create PAUSED.\n

|

MPLS Lentry creations are paused as needed resources(mentioned in error message) are not available so new label entries can not be programmed in HW.

|

INVALID

|

Find out from error messages about the resources that are not available. Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-4-mpls_out_of_resource

|

4-Warning

|

Out of resource for MPLS [chars]. Failed to program [chars] in hardware\n

|

Running out of Hardware resource to support the scale of this MPLS feature.

|

INVALID

|

Verify supported scale for the platform from sdm and reduce the scale accordingly. Capture show platform command for mpls summary, tcam utiliztion and resource utilization

|

FED3_MPLS_ERRMSG-6-MPLS_L2VPN_ATOM_DISP_RESUME

|

6-Information

|

[chars] resources are now available. MPLS L2VPN ATOM_DISP Create RESUMED.\n

|

MPLS L2VPN ATOM DISP creations are resumed. Now new entries can be programmed in HW.

|

INVALID

|

No action needs to be taken.

|

FED3_MPLS_ERRMSG-6-MPLS_L2VPN_ATOM_IMP_RESUME

|

6-Information

|

[chars] resources are now available. MPLS L2VPN ATOM_IMP Create RESUMED.\n

|

MPLS L2VPN ATOM IMP creations are resumed. Now new entries can be programmed in HW.

|

INVALID

|

No action needs to be taken.

|

FED3_MPLS_ERRMSG-6-MPLS_L2VPN_XCON_AC_RESUME

|

6-Information

|

[chars] resources are now available. MPLS L2VPN XCON_AC Create RESUMED.\n

|

MPLS L2VPN XCON_AC creations are resumed. Now new entries can be programmed in HW.

|

INVALID

|

No action needs to be taken.

|

FED3_MPLS_ERRMSG-6-MPLS_LABEL_RESUME

|

6-Information

|

[chars] resources are now available. MPLS Label Create RESUMED.\n

|

MPLS Label creations are resumed. Now new entries can be programmed in HW.

|

INVALID

|

No action needs to be taken.

|

FED3_MPLS_ERRMSG-6-MPLS_LENTRY_RESUME

|

6-Information

|

[chars] resources are now available. Lentry Create RESUMED.\n

|

MPLS Label entries creations are resumed. Now new label entries can be programmed in HW.

|

INVALID

|

No action needs to be taken.

|

FED3_PUNJECT-6-PKT_CAPTURE_FULL

|

6-Information

|

Punject pkt capture buffer is full. Use show command to display the punted packets.\n

|

All the available punt capture buffers have been written with punted packets.

|

INVALID

|

No action is needed.

|

FED3_PUNJECT_CLI-6-EPDA_NPU_TRAPS_DEBUGGING_WARNING

|

6-Information

|

Warning: Please note traps enabled in Enhanced Packet Drop Analyzer (EPDA) will share the counters in Enhanced Drop Detection(EDD) CLI. This will result in showing the same counter values for the trap(s) in EDD\n

|

When EPDA is enabled the counters will be shared by EDD while displaying EDD counters

|

INVALID

|

No action is needed.

|

FED3_PUNJECT_CLI-6-EPDA_TM_TRAPS_DEBUGGING_WARNING

|

6-Information

|

Warning: Enabling TM traps will affect Per VOQ counters. Please clear TM traps once drop-capture is completed\n

|

Enabling TM traps will affect per voq counters

|

INVALID

|

No action is needed.

|

FED3_QOS_ERRMSG-3-FED3_SERVICE_POLICY_FAILED

|

3-Error

|

Failed to apply service-policy.\n

|

An error occurred during service-policy installation in FED.

|

pangea-qos

|

Need to find the info from logs. Use "sh platform software trace message fed active" to find the logs

|

FED3_QOS_ERRMSG-3-FED3_SERVICE_POLICY_FAILED_PREVIOUSLY

|

3-Error

|

The policy [chars] on interface [chars] on [chars] direction is already in ERROR state. No action will be taken.\n

|

There was an error occured early. No further action is taken until the policy removed and reattached.

|

pangea-qos

|

Remove the policy from the interface and reattach.

|

FED3_VLAN_MAPPING_ERRMSG-3-MAPPING_HW_ERROR

|

3-Error

|

Failed to update VLAN_MAPPING in hardware for interface [chars].\n

|

An error occurs when mapping VLAN.

|

polaris-l2

|

The resource limit would have been reached, remove the recent added vlan mapping configuration

|

FED3_VLAN_MAPPING_ERRMSG-3-VP_HW_ERROR

|

3-Error

|

Failed to add VP in hardware for interface [chars].\n

|

An error occurs when adding VP

|

polaris-l2

|

VP limit would have been reached, please remove the recent configuration

|

FED_CCK_ERRMSG-4-INCONSISTENCY_FOUND

|

4-Warning

|

Consistency Checker(CCK) detected inconsistency for [chars]. Check 'show consistency run-id [dec] detail'.

|

CCK has detected the inconsistency between the IOSD and fmanFP tables.

|

INVALID

|

Find out the entry using the show consistency <> command

|

FED_COND_DEBUG-6-COND_DEBUG_BOTH_V4_V6_ADDR_SET

|

6-Information

|

Failed to start, both v4 & v6 addr is set

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_INVALID_IN_FILE

|

6-Information

|

Failed to start, invalid file, not found

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_INVALID_PORT

|

6-Information

|

Failed to start, invalid Port, not found

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_INVALID_SWITCH

|

6-Information

|

Failed to start, invalid Switch, not found

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_MAC_NOT_SET

|

6-Information

|

Failed to start, for simulation packet generation src/dst mac is must

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_MEMORY_ALLOC_FAIL

|

6-Information

|

Failed to start, memory allocation failed

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_MULTIPLE_ACES

|

6-Information

|

Multiple entries found in provided ACL, common fields will get overlapped by later entries

|

Warning for acl having multiple aces

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_NETWROK_PREFIX_NOT_SUPPORTED

|

6-Information

|

Failed to start, simulation needs full address, netwrok prefix not supported

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_SRC_AND_DST_ADDR_NOT_SET

|

6-Information

|

Failed to start, both src and dst addr is required

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_COND_DEBUG-6-COND_DEBUG_START_FAIL

|

6-Information

|

Failed to start trace

|

Packet trace failed to start

|

polaris-platform_mgr

|

No action is required

|

FED_FNF_ERRMSG-3-ADVBASEATTACHERROR

|

3-Error

|

Unable to attach flow monitor or IP NBAR/Et-analytics to interface [chars]. Flow monitor and IP NBAR/Et-analytics are not allowed on the same interface.

|

The requested configuration is not allowed.

|

polaris-platform_mgr

|

Please try to modify your configuration.

|

FED_FNF_ERRMSG-3-ATTACHERROR

|

3-Error

|

Failed to attach flow monitor to interface [chars].\n

|

An error occurs when attaching the flow monitor to the interface.

|

polaris-platform_mgr

|

Find out more about the error by using show mgmt-infra trace messages fed-fnf-config-error switch number command

|

FED_FNF_ERRMSG-3-DETACHERROR

|

3-Error

|

Failed to detach flow monitor from interface [chars]\n

|

Error occurs when detaching the flow monitor from the interface.

|

polaris-platform_mgr

|

Find out more about the error by using show mgmt-infra trace messages fed-fnf-config-error switch number command

|

FED_FNF_ERRMSG-3-FLOWMONITOR_ENABLEERROR

|

3-Error

|

'[chars]' enablement failed due to '[chars]' configuration present on interface [chars]. These features cannot co-exist.

|

The requested configuration is not allowed.

|

polaris-platform_mgr

|

Please try to modify your configuration.

|

FED_FNF_ERRMSG-3-REFMONITOR_ENABLEERROR

|

3-Error

|

Failed to enable [chars] [chars] Reflexive ACL on [chars] and traffic will be dropped; '[chars]' configuration present on interface.

|

The requested configuration is not allowed.

|

polaris-platform_mgr

|

Please try to modify your configuration.

|

FED_FNF_ERRMSG-3-REFMONITOR_FAILED

|

3-Error

|

Failed to enable [chars] [chars] Reflexive ACL on [chars] and traffic will be dropped; Netflow programming failed.

|

The requested configuration failed; traffic will be dropped on this interface.

|

polaris-platform_mgr

|

Find out more about the error with the help of FED logs

|

FED_FNF_ERRMSG-3-REFMONITOR_RSCFULL

|

3-Error

|

Failed to enable [chars] [chars] Reflexive ACL on [chars] and traffic will be dropped; Netflow profiles exhausted.

|

The requested configuration failed; traffic will be dropped on this interface.

|

polaris-platform_mgr

|

Remove the existing FNF/FNF based feature attachment and retry

|

FED_FNF_ERRMSG-3-SGTCATTACHERROR

|

3-Error

|

Detach the existing [chars] before attaching [chars] to interface [chars]. These features cannot co-exist.

|

The requested configuration is not allowed.

|

polaris-platform_mgr

|

Please try to modify your configuration.

|

FED_FNF_ERRMSG-6-NOTALLOWED

|

6-Information

|

[chars] is not allowed.\n

|

The requested configuration is not allowed.

|

polaris-platform_mgr

|

Please try to modify your configuration.

|

FED_FNF_ERRMSG-6-UNSUPPORTED

|

6-Information

|

[chars] is unsupported\n

|

The requested configuration is not supported.

|

polaris-platform_mgr

|

Please do not use the current configuration.

|

FED_IPC_MSG-5-FAST_RELOAD_COMPLETE

|

5-Notice

|

Fast reload operation complete

|

This is used to indicate that the fast reload is complete.

|

accsw-p-fsu

|

No action needed. This is not an error.

|

FED_IPC_MSG-5-xFSU_COMPLETE

|

5-Notice

|

Fast reload operation complete

|

This is used to indicate that the fast reload is complete.

|

accsw-p-fsu

|

No action needed. This is not an error.

|

FED_IPC_MSG-5-xFSU_NIF_DISABLE_START_TIME

|

5-Notice

|

NIF was DISABLED at [chars]

|

XFSU NIF Disable Timestamp

|

accsw-p-fsu

|

No action needed. This is not an error.

|

FED_IPC_MSG-5-xFSU_NIF_ENABLE_START_TIME

|

5-Notice

|

NIF was ENABLED at [chars]

|

XFSU NIF ENABLE Timestamp

|

accsw-p-fsu

|

No action needed. This is not an error.

|

FED_IPC_MSG-5-xFSU_NIF_UPGRADE_TIME

|

5-Notice

|

NIF UPGRADE took [dec] milliseconds

|

XFSU NIF UPGRADE Time

|

accsw-p-fsu

|

No action needed. This is not an error.

|

FED_L2M_ERRMSG-3-COLLISION_LIST_RSRC_ERR

|

3-Error

|

Failed to allocate hardware resource for group [chars] - reason: [chars] - entry collided with groups: [chars] in hash

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L2M_ERRMSG-3-RSRC_ERR

|

3-Error

|

Failed to allocate hardware resource for group [chars] - resource type: [chars] - reason: [chars]

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L2M_ERRMSG-3-VLAN_RSRC_ERR

|

3-Error

|

Failed to allocate hardware resource for vlan [dec] - resource type: [chars] - reason: [chars]

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L3M_ERRMSG-3-RSRC_ERR

|

3-Error

|

Failed to allocate hardware resource for [chars] - rc:[chars]

|

Hardware resource allocation has failed and the entry will not be programmed.

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L3M_ERRMSG-4-lsm_LB_warning

|

4-Warning

|

IGP load balance not supported for Label Switch Multicast. Configure 'no mpls mldp forward recursive' to disable

|

MPLS IGP load balance/ECMP is not supported. Entries will be put into retry and once user disables the ECMP via CLI, LSM will recover

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L3M_ERRMSG-4-lsm_RSRC_ERR

|

4-Warning

|

Failed to allocate the hardware resource for LSM(Label Switch multicast) entry, LSM replication will be impacted

|

Hardware resource allocation has failed and the entry will not be programmed. Entry will be in retry queue waiting for resources, once available LSM will recover

|

INVALID

|

Find out more about the error by using the show tech-support privileged EXEC command and by copying the error message exactly as it appears on the console or system log and entering it in the Output Interpreter tool. Use the Bug Toolkit to look for similar reported problems.

|

FED_L3M_ERRMSG-4-lsm_label_warning

|

4-Warning

|

MPLS label range from [dec] to [dec] is not supported with Label Switch Multicast (LSM). Reconfigure 'mpls label range' accordingly.

|

MPLS
