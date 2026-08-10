---
title: "System Error Messages Guide For Access and Edge Routers, Cisco IOS XE Gibraltar 16.10.1 - HMAN through IRECAGENTSERVER [Cisco IOS XE 16] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-b-sem-16-10-1-chapter-011-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/16_xe/smg/xe-16-10/b-sem-16-10-1/b-sem-16-10-1_chapter_011.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - System Error Messages Guide For Access and Edge Routers, Cisco IOS XE Gibraltar 16.10.1 Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not im"
---

# System Error Messages Guide For Access and Edge Routers, Cisco IOS XE Gibraltar 16.10.1 - HMAN through IRECAGENTSERVER [Cisco IOS XE 16] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/16_xe/smg/xe-16-10/b-sem-16-10-1/b-sem-16-10-1_chapter_011.html (capture: 2025-08-18, via wayback).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/16_xe/smg/xe-16-10/b-sem-16-10-1/b-sem-16-10-1_chapter_011.html (Cisco IOS / IOS XE configuration guides, fetched 2025-08-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# System Error Messages Guide For Access and Edge Routers, Cisco IOS XE Gibraltar 16.10.1

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

Book Contents

- AAA through COMMON_MFIB
- COMP through ESS_FEATURE
- ESS_IPSUB through HL_MGR
- HMAN through IRECAGENTSERVER
- ISDN through MTRIE
- MX through SBC_HA
- SBC_MPS through TMQ
- TN through ZONE

Find Matches in This Book Log in to Save Content Available Languages

Download Options

- PDF - Complete Book (12.05 MB) PDF - This Chapter (2.61 MB)

View with Adobe Reader on a variety of devices

## Results

Updated: March 6, 2019

## Chapter: HMAN through IRECAGENTSERVER

- HMAN through IRECAGENTSERVER
- HMAN through HW_FLOWDB
- HW_IDPROM_ENVMON through IFDAMP
- IFMAP through INSTALL
- INTERCHASSIS_REDUNDANCY through IOSXE_FMANRP
- IOSXE_FMANRP_ADJ through IOSXE_INFRA
- IOSXE_MEMPOOL_MIB through IOSXE_RP_IF_FLOW_IDS
- IOSXE_RP_MGMTE through IOSXE_UTD
- IOSXE_VMAN through IPC_LOG
- IPC_TEST through IPV6_ACL
- IPV6_ADDRESS through IRECAGENTSERVER

# HMAN through IRECAGENTSERVER

## HMAN through HW_FLOWDB

-

HMAN

-

HMAN_CPU

-

HPI

-

HSRP

-

HTSP

-

HTTP

-

HTTPC

-

HUNTGRP

-

HW_API

-

HW_FLOWDB

### HMAN

| %HMAN-3-CONSOLE_SETUP_FAILED : Failed to setup console service. It should be enabled on [chars]
| **Explanation** | Setup of a console service failed.
| **Recommended Action** | Check the host manager launch parameters and correct as required.

| %HMAN-3-HOSTNAME_SET_FAILED : Failed to set hostname: [chars]
| **Explanation** | The host manager received notification that the system hostname has been set. The host manager failed to pass this value to the ASR kernel.
| **Recommended Action** | Repeat the process to configure the hostname. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HMAN-2-INITIALIZATION_FAILED : Host Manager initialization failed.
| **Explanation** | Initialization of the host manager failed.
| **Recommended Action** | Review Host Manager logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

### HMAN_CPU

| %HMAN_CPU-3-PAGE_FAULT_HIGH : CPU Usage due to Memory Pressure exceeds threshold on [chars]. Below are the top 5 memory consuming processes: [chars] (PID=[dec] RSS=[dec] MB),
| **Explanation** | When CPU usage due to Major Page Fault exceeds a pre-defined threshold for a CPU core, this error message is emitted.
| **Recommended Action** | No action is needed if system continues to perform as expected. If sytem performance deteriorate (and eventually, system reloads due to unspecified reason) around the time when this message is observed, open a case with the Technical Assistance Center via the following Internet link, or contact your Cisco technical support representative: http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl

### HPI

| %HPI-3-FAILED_START : channel:[chars] DSP ID:[hex], failed mode [dec] for service [dec]
| **Explanation** | Failed to start DSP services
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-3-INVALID_PAYLOAD : wrong payload size, channel:[chars] DSP ID:[hex], failed mode [dec] for service [dec]
| **Explanation** | Failed to start DSP services
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-3-CODEC_NOT_LOADED : channel:[chars] DSP ID:[hex], command failed as codec not loaded [dec]
| **Explanation** | Sending messages to DSP without a loaded codec can result with the DSP failing
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-4-INVALID_CODEC_LOAD : channel:[chars] DSP ID:[hex], invalid hpi mode [dec] for loading codec [dec]
| **Explanation** | Attempt to load codec when the DSP is in an invalid mode which can result with DSP failure
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-4-NO_CLOSE : channel:[chars] DSP ID:[hex]
| **Explanation** | Attempt to release DSP without sending close message
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-4-INVALID_ECAN_TYPE : [chars] ECAN is not available in voice-card [dec], [chars] ECAN will be used
| **Explanation** | All voice cards participated in DSPFarm must have the same echo canceller type
| **Recommended Action** | Make sure all voice cards participated in DSPFarm have the same echo canceller type configured

| %HPI-3-GSMAMRNB_LICENSE_NOT_ACTIVATED : ********************************************************* GSM AMR-NB License is not yet activated. Please configure 'license feature gsmamrnb-codec-pack' and accept the EULA to activate the license. *********************************************************
| **Explanation** | Failed to start DSP services for GSM AMR-NB codec
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HPI-6-SRTP_EVAL_LIMIT : The SRTP bandwidth and tunnels usage exceed the license limits
| **Explanation** | The SRTP bandwidth and tunnels exceed the license limits
| **Recommended Action** | No action is required.

| %HPI-3-SRTP_EVAL_FREE_ERROR : Error encountered on release SRTP bandwidth and tunnels reservation
| **Explanation** | Error encountered on release SRTP bandwidth and tunnels
| **Recommended Action** | No action is required.

| %HPI-3-NACK_HIGH : DSP to IOS Nack message with severity [chars] [chars] [chars]
| **Explanation** | DSP to IOS Nack message with high severity
| **Recommended Action** | Check the NACKed message's parameters for configuration errors. These messages tend to affect call flow, thus they are labeled with high severity.

| %HPI-4-NACK_MED : DSP to IOS Nack message with severity [chars] [chars] [chars]
| **Explanation** | DSP to IOS Nack message with medium severity
| **Recommended Action** | Check the NACKed message's parameters for minor configuration errors.

| %HPI-6-NACK_LOW : DSP to IOS Nack message with severity [chars] [chars] [chars]
| **Explanation** | DSP to IOS Nack message with low severity
| **Recommended Action** | Information only, displaying NACKed messages that are for debugging purposes.

| %HPI-6-NACK : DSP to IOS Nack message [chars] [chars]
| **Explanation** | DSP to IOS Nack message with no severity in order to work with dspware without Nack severity implementation
| **Recommended Action** | Information only, displaying NACKed messages.

### HSRP

| %HSRP-3-NOSOCKET : Unable to open socket
| **Explanation** | The system was unable to initialize an IP connection for the Hot Standby protocol.
| **Recommended Action** | Make sure that there is at least one interface configured to run IP.

| %HSRP-4-BADAUTH : Bad authentication from [chars], group [dec], remote state [chars]
| **Explanation** | Two routers participating in HSRP disagree on the valid authentication string.
| **Recommended Action** | Use the standby authentication command to repair the HSRP authentication discrepancy between the local system and the one whose IP address is reported.

| %HSRP-4-BADAUTH2 : Bad authentication from [chars]
| **Explanation** | Two routers participating in HSRP disagree on the valid authentication string.
| **Recommended Action** | Use the standby authentication command to repair the HSRP authentication discrepancy between the local system and the one whose IP address is reported.

| %HSRP-3-MISCONFIG : Attempt to change [chars] MAC address to [enet] when DECNET already running
| **Explanation** | An HSRP group attempted to become active on an interface that can only support a single MAC address and which is running DECnet. If standby use-bia is not configured then HSRP would normally set the interface MAC address to the HSRP virtual MAC address, but this is not allowed if DECnet is running.
| **Recommended Action** | Enable standby use-bia on the interface.

| %HSRP-5-STATECHANGE : [chars] Grp [dec] state [chars] -> [chars]
| **Explanation** | The router has changed state
| **Recommended Action** | No action is required.

| %HSRP-4-DUPADDR : Duplicate address [chars] on [chars], sourced by [enet]
| **Explanation** | The IP address in an HSRP message received on the specified interface is the same as the IP address of the router. Another router might be configured with the same IP address. The most likely cause is a network loop or a misconfigured switch that is causing the router to see its own HSRP Hello messages.
| **Recommended Action** | Check the configurations on all the HSRP routers to ensure that the interface IP addresses are unique. Check that no network loops exist. If port channels are configured check that the switch is correctly configured for port-channels. Enable standby use-bia so that the error message displays the interface MAC address of the sending router. This can be used to determine if the error message is caused by a misconfigured router or a network loop.

| %HSRP-4-DUPVIP1 : [chars] Grp [dec] address [chars] is already assigned to [chars] group [dec]
| **Explanation** | The HSRP virtual IP address contained in the Hello message cannot be learnt as it is already assigned to a different HSRP group.
| **Recommended Action** | Check the configuration on all HSRP routers and ensure that the virtual IP address of each HSRP group is unique.

| %HSRP-4-DUPVIP2 : [chars] Grp [dec] address [chars] is already assigned on this interface
| **Explanation** | The HSRP virtual IP address contained in the Hello message cannot be learnt as it is already assigned to this interface.
| **Recommended Action** | Check the configuration on all HSRP routers and ensure that the virtual IP address of each HSRP group is unique.

| %HSRP-4-DUPVIP3 : [chars] Grp [dec] address [chars] is already assigned to, or overlaps with, an address on another interface or application
| **Explanation** | The HSRP virtual IP address contained in the Hello message cannot be learnt as it is already assigned to, or overlaps with, an address on another interface or application.
| **Recommended Action** | Check the configuration on all HSRP routers and ensure that the virtual IP address of each HSRP group is unique.

| %HSRP-4-BADVIP : [chars] Grp [dec] address [chars] is in the wrong subnet for this interface
| **Explanation** | The HSRP virtual IP address contained in the Hello message cannot be learnt as it is not within a subnet configured on the interface.
| **Recommended Action** | Check the configuration on all HSRP routers and ensure that the virtual IP address is within a configured subnet.

| %HSRP-4-DIFFVIP1 : [chars] Grp [dec] active routers virtual IP address [chars] is different to the locally configured address [chars]
| **Explanation** | The HSRP virtual IP address contained in the Hello message from the Active router is different from the virtual IP address configured locally.
| **Recommended Action** | Check the configuration on all HSRP routers in the group and ensure they are all configured with the same virtual IP address.

### HTSP

| %HTSP-3-NOEVENT : no free event structure available from [chars] for DSP message
| **Explanation** | There were no event structures remaining in the system pools to alert the router of a voice or signaling event.
| **Recommended Action** | Check that the voice port for which the event was reported is still operational. If not, clear the voice port.

| %HTSP-3-CAPABILITYMISMATCH : voice port [chars]: call connection id [[hex] [hex] [hex] [hex]]
| **Explanation** | There was a capabilities mismatch between the two call legs. capabilities are negotiated between call legs for CODEC, VAD and FAX rate.
| **Recommended Action** | Check that the dial peer configuration is appropriate for the interface in question. Also check that and configuration on the interface is correct.

| %HTSP-3-DSPALARM : voice port [chars]: status=[hex] message=[hex] text=[chars]
| **Explanation** | The DSP reported a fatal error. All calls on the DSP were dropped and a DSP reload was attempted.
| **Recommended Action** | Verify that the DSP reloaded properly by attempting to place a call on the affected voice port. Contact your technical support representative, include the full text of the error message.

| %HTSP-3-TRUNKNOTSUPPORTED : voice port [chars]: Ground Start trunking not supported
| **Explanation** | This voice port does not support the 'connection trunk' command when ground start signaling is configured. Trunking mode on this voice is supported when using loop start signaling.
| **Recommended Action** | Shut down the voice port, remove the 'connection trunk' and/or 'signal groundStart' command from the voice port configuration, and unshut the voice port.

| %HTSP-5-UPDOWN : Trunk port(channel) [[chars]] is [chars]
| **Explanation** | Trunk port:channel changed state.
| **Recommended Action** | No action is required.

| %HTSP-3-CADENCENOTSUPPORTED : voice port [chars]: ring cadence not suitable for caller id. on_time_first=[dec] off_time_first=[dec] on_time_second=[dec] off_time_second=[dec]
| **Explanation** | Ring off period is not sufficient for caller id transmission. If caller id transmission during ring is configured make sure that the ring off duration is long enough.
| **Recommended Action** | If caller id transmission during ring is configured make sure that the ring off duration is long enough. Make sure that the cptone setting and caller-id alerting settings are correct.

| %HTSP-5-VPM_BUSYOUT : voice port [chars]: [chars] busyout
| **Explanation** | voice port busyout status changed
| **Recommended Action** | use SHOW VOICE BUSYOUT to find out the reason why voice port busyout monitoring is triggered

| %HTSP-5-VPM_PCM_CAPTURE : User trigger PCM capture is [chars] on voice port [chars]
| **Explanation** | User trigger PCM capture is enabled or disable on this voice port
| **Recommended Action** | This is just for information only

| %HTSP-5-VPM_CABLE_STAT : voice port [chars]: cable [chars]
| **Explanation** | Cable for analog voice port is reconnected or removed
| **Recommended Action** | Check the cable connection for this analog voice port

### HTTP

| %HTTP-3-PROC_NOCREAT : Unable to create HTTP process.
| **Explanation** | An error occurred during initialization of the HTTP process. The HTTP process that processes all HTTP requests and responses could not be created.
| **Recommended Action** | Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

| %HTTP-4-SERVER_CONN_RATE_EXCEED : Number of connections per minute has exceeded the maximum limit([dec]) as specified by the platform.
| **Explanation** | The message indicates that the current number of connections requested per minute has exceeded the limit specified by the platform. HTTP server will resume accepting the connections 15 seconds from the time the message is issued. This restriction is done as per the HTTP throttling functionality.
| **Recommended Action** | Reduce connection rate to the server.

| %HTTP-3-OUTOF_MEM : HTTP out of memory.
| **Explanation** | An error occurred during initialization of the HTTP process. The HTTP process could not create crucial internal data structures that are required for operation of the HTTP subsystem. The most likely reason for this condition is an exhaustion of system memory.
| **Recommended Action** | Reduce other system activity to ease memory demands. if conditions warrant, upgrade to a larger memory configuration.

| %HTTP-3-INIT_FAIL : HTTP Process Init failed.
| **Explanation** | Initialization of the HTTP Subsystem has failed
| **Recommended Action** | Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

| %HTTP-6-SERVER_SETUP_FAILED : Server setup failed
| **Explanation** | Setup of the HTTP(S) server to listen on the specified port number has failed.
| **Recommended Action** | Disable the server, verify that port number is correct and enable the server. Reduce other system activity to ease memory demands. If conditions warrant, upgrade to a larger memory configuration.

### HTTPC

| %HTTPC-3-PROC_NOCREAT : Unable to create HTTP Client process.
| **Explanation** |
| **Recommended Action** |

| %HTTPC-3-OUTOF_MEM : HTTP Client out of memory.
| **Explanation** |
| **Recommended Action** |

| %HTTPC-3-CACHE_MEM : HTTP Client Cache Init out of memory.
| **Explanation** |
| **Recommended Action** |

| %HTTPC-3-INIT_FAIL : HTTP Client Process Init failed.
| **Explanation** |
| **Recommended Action** |

| %HTTPC-3-OUTOF_SYNC : HTTP Client header tables out of sync.
| **Explanation** |
| **Recommended Action** |

| %HTTPC-6-CONNECT_FAILED : The connection to server [IP_address] failed
| **Explanation** |
| **Recommended Action** |

| %HTTPC-3-RECEIVE_SOCK_READ_EVENT_WHILE_DISABLED : Received socket read event while read interest is disabled callID([dec]) fd([dec]) - closing socket.
| **Explanation** | The HTTP Client is receiving the socket READ event while the READ interest is being disabled. Something has gone wrong between the http client and the socket interfaced.
| **Recommended Action** | Record the error and report it to the system administrator.

| %HTTPC-3-CONNECT_NULL : NULL connection structure for fd([dec]) - closing socket.
| **Explanation** | The HTTP Client is receiving the socket READ event but it fails to locate the connection structure for this file descriptor(fd). If this is seen continuously in a loop, it is an indication that something has gone wrong in the socket code. Since the socket is immediately closed after this event, the HTTP client should stop seeing READ event.
| **Recommended Action** | Record the error and traceback and report it to the system administrator.

| %HTTPC-6-REQUEST_FAILED : request URI [chars] failed
| **Explanation** |
| **Recommended Action** |

| %HTTPC-6-CLOSE_SRV_CONNECT : The connection to server [IP_address] appears to be hung and will be closed.
| **Explanation** | Messages are being backed up in the HTTP Client's write queue in the connection with the specified server. The connection is assumed to have gone bad and the HTTP Client is closing the connection.
| **Recommended Action** | Check with the specified server for possible connection error.

| %HTTPC-3-COOKIE_MEM : HTTP Client runs out of allowable memory to store cookies.
| **Explanation** | The total memory allocated for storing cookies has run out. All cookies received from the HTTP server will be dropped. Users may no longer be able to interact with a session-based origin server until memory is freed up.
| **Recommended Action** | Users may want to try their requests at a later time or contact the system administrator to increase the maximum RAM allowed for saving HTTP cookies.

### HUNTGRP

| %HUNTGRP-3-INVALID_URL : Could not open the file provided in URL: <[chars]>
| **Explanation** | URL path provided can't be accessed. This usually indicates that path provided is invalid but may also be because the the path doesn't allow anonymous access to create files or open it in write mode
| **Recommended Action** | Check that the url path provided is valid

| %HUNTGRP-3-WRITE_FAIL : Could not write data to the URL: <[chars]>t %%bytes written=[dec] out of [dec]
| **Explanation** | Write attempt to the url path provided was unsuccessful. This usually indicates that the file was successfully opened with write and append permissions but writing all the content from buffer or may be some of it to the file failed.
| **Recommended Action** |

### HW_API

| %HW_API-3-RESILIENCE_NO_HANDLER : No handlers in place for [chars] sw object creation failure.
| **Explanation** | COMMON_HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-INVALID_OBJ : Invalid object [hex]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-INVALID_TYPE : Invalid type [dec]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-INVALID_WALK_SPEC : Invalid walk spec [hex]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-WALK_MODE_UNSUPPORTED : Walk mode '[chars]' unsupported
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-INVALID_CONTEXT : Invalid context [hex]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-BACKWALK_REQUEST : Backwalk request failed, [chars]
| **Explanation** | A request to walk internal data structures has failed. Depending on criticality of the data, accuracy of forwarding may impacted.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-BACKWALK_REQUEST_VALUE : Backwalk request failed, [chars] ([hex])
| **Explanation** | A request to walk internal data structures has failed. Depending on criticality of the data, accuracy of forwarding may impacted.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-VECTOR : Failed to set [chars] vector for [chars], [chars]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-NO_OBJ_TYPE_LIST_ENTRY : Invalid sw_obj_type ([dec]) used with obj_type_list
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-NO_OBJ_TYPE_LIST_ENTRY2 : Invalid sw_obj_link_type ([dec]) used with obj_type_list
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_API-3-INIT_FAIL : HW-API init [chars] failed[chars]
| **Explanation** | HW_API_INTERNAL_ERROR
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### HW_FLOWDB

| %HW_FLOWDB-3-HW_FLOWDB_OOM : FlowDB memory usage exceeded 95[int]sage. OOM condition can occur.
| **Explanation** | FlowDB running low on memory. Out-of-memory condition can occur
| **Recommended Action** | Check sw-distrib for actual utilization of FlowDB memory

## HW_IDPROM_ENVMON through IFDAMP

-

HW_IDPROM_ENVMON

-

HW_PFU

-

ICC

-

IDBMAN

-

IDB_IDENTITY

-

IDB_SGI

-

IDMGR

-

IEDGE

-

IF

-

IFDAMP

### HW_IDPROM_ENVMON

| %HW_IDPROM_ENVMON-3-HW_IDPROM_FIELD_INVALID : The idprom contains an invalid environmental monitoring field.
| **Explanation** | If this error occurs then parsing of the environmental monitoring data is aborted. Environmental monitoring will be either incomplete or absent entirely.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_IDPROM_ENVMON-3-HW_IDPROM_CHECKSUM_INVALID : The idprom contains an invalid checksum in a sensor entry. Expected: [hex], calculated: [hex]
| **Explanation** | If this error occurs then parsing of the environmental monitoring data is aborted. Environmental monitoring will be either incomplete or absent entirely.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_IDPROM_ENVMON-2-ACT2_UDI_DATA_INVALID : The act2 udi secure area format mismatch with unsecure area
| **Explanation** | This Router may not have been manufactured by Cisco or with Cisco's authorization. This product may contain software that was copied in violation of Cisco's license terms. If your use of this product is the cause of a support issue, Cisco may deny operation of the product, support under your warranty or under a Cisco technical support program such as Smartnet. Please contact Cisco's Technical Assistance Center for more information.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_IDPROM_ENVMON-3-PS_IDPROM_INVALID_PID : [chars] in slot PFU[dec] has INVALID PID [chars] and it needs to be replaced immediately
| **Explanation** | The PID read from the PEM IDPROM is not supported in this hardware configuration. It will be allowed to continue but immediate replacement is required
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### HW_PFU

| %HW_PFU-3-PFU_IDPROM_READ_ERR : Could not read the PEM/FM idprom in slot P[dec].The system will run without environmental monitoring for this component
| **Explanation** | The idprom contains information required in order to properly operate the environmental monitoring subsystems. The idprom could not be read, therefore no monitoring will take place.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_PFU-3-PFU_IDPROM_CORRUPT : The PEM/FM idprom could be read, but is corrupt in slot P[dec] The system will run without environmental monitoring for this component
| **Explanation** | The idprom contains information required in order to properly operate the environmental monitoring subsystems. The idprom could not be read, therefore no monitoring will take place.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %HW_PFU-3-PFU_IDPROM_INVALID_PID : The PEM/FM idprom has invalid PID in slot PFU[dec] The system will run without environmental monitoring for this component
| **Explanation** | The idprom contains PID information required in order to properly operate the environmental monitoring subsystems. The idprom PID is invalid , therefore no monitoring will take place.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### ICC

| %ICC-2-NOMEM : No memory available for [chars]
| **Explanation** | The ICC subsystem could not obtain the memory it needed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ICC-4-CONSISTENCY : Internal consistency check: [chars]
| **Explanation** | An internal inconsistency was found in some ICC data structures.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ICC-4-COMM : Communication failure occurred while [chars]
| **Explanation** |
| **Recommended Action** |

| %ICC-4-BAD_ACCOUNTING : ICC received a bad class [dec]
| **Explanation** | A communication failure has occurred between this card and another card in the system.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ICC-4-HEARTBEAT : Card [dec] failed to respond to heartbeat
| **Explanation** | A communication failure has occurred between the primary and the specified line card.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ICC-5-WATERMARK : [dec] [chars] [chars] pkts for class [chars] are waiting to be processed
| **Explanation** | Processor got packets for the class and are waiting to be procssed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ICC-2-OPEN : ICC Create Session Failed for card <[hex]> Queue <[chars]>
| **Explanation** | ICC was not able to create a session for the destination seat
| **Recommended Action** | collect output from 'show oir debug swover_global_mask' from SP

| %ICC-2-JOIN : ICC mcast joining failed member <[hex]> to group <[hex]> with ipc error <[chars]>
| **Explanation** | ICC was not able to join a member for the mcast group
| **Recommended Action** | collect output 'show icc mcast status' from RP

| %ICC-5-HUGE_BUFFER : Class [[chars]] with Request id [dec] requested a huge buffer of Size [dec].
| **Explanation** | Huge packet requests would deplete the memory at the linecards
| **Recommended Action** | ICC client is trying to request huge packet buffer Please use the command Show icc internal to get get the traceback and file a DDTS against the component

| %ICC-3-MAST_BAD_FREE : ICC multicast memory already freed
| **Explanation** | One of the ICC multicast request's memory was found to be free when response arrived
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### IDBMAN

| %IDBMAN-3-VLANINUSE : [chars]: Vlan [dec] is in use by [chars]
| **Explanation** | Each L3 interface has a Vlan associated with it. This message indicates that the Vlan associated with the interface is being used by some other L3 Interface, which is not anticipated to happen
| **Recommended Action** | No action is required.

| %IDBMAN-3-INVALIDVLAN : [chars]: trying to use invalid Vlan [dec]
| **Explanation** | There is an internal error that caused an invalid Vlan to be used by the software.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-VLANNOTSET : [chars]: Vlan [dec] not set since it already has Vlan [dec]
| **Explanation** | There is an internal error that caused an interface to not have its Vlan set to the requested value
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-6-VLANMAPPED : Vlan [dec] is mapped to [chars]
| **Explanation** | Informational message indicating that the given Vlan is mapped to the given interface
| **Recommended Action** | No action is required.

| %IDBMAN-3-AGGPORTMISMATCH : [chars]([dec] / [dec]) does match internal slot/port state [chars]([dec] / [dec])
| **Explanation** | There is an internal error that caused an invalid aggregate port to be used by the software.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-INVALIDAGGPORTBANDWIDTH : [chars]([dec] / [dec]) has an invalid bandwidth value of [dec]
| **Explanation** | There is an internal error that caused an invalid bandwidth to be used for an aggregate port.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-DELETEDAGGPORT : [chars]([dec] / [dec]) Group [dec] has been deleted, but is being reused.
| **Explanation** | There is an internal error that caused an interface that has been deleted to be reused for a new aggregate port.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-NOTANAGGPORT : [chars]( [dec] / [dec] ) is not an aggregate port
| **Explanation** | There is an internal error that caused an interface that is not an aggregate port to be used for aggregate port operations
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-INVALIDPORT : [chars]: trying to use invalid port number [dec] ( Max [dec] )
| **Explanation** | There is an internal error that caused an invalid port numer to be used by the software.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-4-ACTIVEPORTSINAGGPORT : [chars]( [dec] / [dec] ) has [dec] active ports, but is being removed
| **Explanation** | There is an internal error that caused an aggregate port with active ports to be removed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-3-PORTNOTINAGGPORT : [chars]([dec] / [dec]) is not present in Aggport [chars]([dec] / [dec])
| **Explanation** | There is an internal error that caused an invalid port to be referred to be part of an aggregate port.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDBMAN-4-REMOVED_NONDEFAULT_CONFIG : Removed non default configuration for interfaces in slot [dec]
| **Explanation** | In SSO mode, the non-default configuration for any removed linecard is not synced to the standby during the bulk sync, and it is removed from the configuration to avoid a config mismatch between active and standby supervisors.
| **Recommended Action** | No action is required.

| %IDBMAN-3-IIF_ID_REGISTRATION_FAILED : IIF_ID registration failed for Port [chars] due to memory allocation failure. Port has been shutdown
| **Explanation** | The system is low on memory due to which IIF-ID registration failed. This results in failure to apply polices such as QoS and Security acls on this port.
| **Recommended Action** | LOG_STD_REDUCE_ACTION Once memory is available, run 'no shutdown' on the port.

### IDB_IDENTITY

| %IDB_IDENTITY-3-MALLOC : Memory allocation failure for HWIDB type [dec]
| **Explanation** | A memory allocation failure occured when trying to allocate the identity for this HWIDB. This HWIDB will not be allocated an IF Index which will prevent it from being used for forwarding data.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IDB_SGI

| %IDB_SGI-2-XDRREG : [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-2-MEMREQ : [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-3-BADPTR : [chars] of interface with ifindex [int] is invalid
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-3-MEMFAIL : [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-4-MEMBERREQ : member request failure for interface with ifindex [int] returned err - [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-3-XDRREQ : [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-4-INTERR : [chars] for interface with ifindex [int]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDB_SGI-4-UNEXPINP : [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IDMGR

| %IDMGR-3-MALLOC_FAILURE : [chars]
| **Explanation** | A malloc failure occured in ID Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDMGR-3-INTERRUPT : [chars]
| **Explanation** | An id_get attempted at interrupt level.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDMGR-3-INVALID_ID : bad id in [chars] (id: [hex])
| **Explanation** | An ID Manager error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDMGR-3-INVALID_ID_TABLE_SIZE : bad new ID table size
| **Explanation** | A bad new table request to ID Manager occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IDMGR-3-ID_MANAGER_INTERNAL_ERROR : [chars]
| **Explanation** | Internal Error occured with ID Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IEDGE

| %IEDGE-4-PBHK_DEPLETED_INDICES : No more portbundles can be allocated
| **Explanation** | The source interfaces configured for Portbundle Hostkey feature are not sufficient and the number of portbundles available are all used up. Add more source interfaces in the configuration.
| **Recommended Action** | Check configuration on the ISG

| %IEDGE-4-TC_UNDEFINED_ACL : Traffic class ACL [chars] is not defined, creating permit all ACL
| **Explanation** | The ACL specified for classification of traffic is not configured on the ISG. Creating a permit all ACL. ACL should be configured on the ISG.
| **Recommended Action** | Configure the ACL on the ISG

| %IEDGE-4-CLOCK_CHANGE_TIMER_INV : A Local clock change has caused a running timer to be invalid
| **Explanation** | A change in local clock has made a currently running timer to be invalid
| **Recommended Action** | Check the clock configuration

| %IEDGE-3-CH_INTERNAL_ERROR : Internal error in command processing - session handle=[hex]
| **Explanation** | There has been an internal error relating to CoA command processing.
| **Recommended Action** | Copy the error message exactly as it appears, and report it to your technical support representative.

| %IEDGE-3-CH_REGISTER_ERROR : CoA registration error in command processing - type '[chars]'
| **Explanation** | There has been an internal error relating to CoA command processing.
| **Recommended Action** | Copy the error message exactly as it appears, and report it to your technical support representative.

### IF

| %IF-3-IDB_LIST_BAD_REF_COUNT : A bad reference count was encountered in an idb list element.
| **Explanation** | A software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears, and report it to your technical support representative.

| %IF-2-IDB_TABLE_INIT : Malloc failed while initializing idb table
| **Explanation** |
| **Recommended Action** |

| %IF-3-BAD_MTU : Internal error. MTU on [chars] too large or negative. Truncating from %ld to [int].
| **Explanation** | An internal software error occurred. The system attempted to set the MTU on an interface to an invalid value.
| **Recommended Action** | Copy the error message exactly as it appears, and report it to your technical support representative.

| %IF-3-BADLOCK : Invalid lock use for [chars]: [chars][chars]
| **Explanation** | Application layer code attempted to access an unlocked interface.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IF-3-BADHWUNLOCK : ([chars]) attempted to unlock [chars] ([dec]). Locked by [chars] ([dec]).
| **Explanation** | Attempt to release semaphore held by another process.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IF-3-SEMAHOG : ([chars]) could not get [chars] semaphore. Held by ([chars]).
| **Explanation** | Unable to obtain interface semaphore.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IF-4-BACKWARD_COUNTERS : Corrected for backward [chars] counters ([int] -> [int]) on [chars]
| **Explanation** | The interface specified in the message has a packet counter that has decreased in number. This condition can occur if a packet is counted and then dropped. This event was detected and corrected.
| **Recommended Action** | If this condition persists, copy the error message exactly as it appears on the console or in the system log. Issue the show tech-support command to gather data that may help identify the nature of the error. If you cannot determine the nature of the error from the error message text or from the show tech-support command output, contact your Cisco technical support representative and provide the representative with the gathered information.

| %IF-3-BADMACADDRTYPE : illegal mac address type, [dec]
| **Explanation** | This is an interal error that was recovered gracefully.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IF-4-NOBGPROCESS : Network background process not running. [chars]
| **Explanation** | A process which manages network interface background processing is not yet running, but another system process has tried to send the process a message.
| **Recommended Action** | An interface on the router may have missed a request to bring itself up. If that happens, it may be necessary to reset the interface using a shutdown operation and then a no shutdown.

### IFDAMP

| %IFDAMP-5-UPDOWN : interface [chars] update [chars] state to [chars], interface is [chars]suppressed
| **Explanation** | dampening interface changed state.
| **Recommended Action** | No action is required.

| %IFDAMP-5-ZERODELAY : dampening reuse timer is updated with 0 delay time
| **Explanation** | Inconsistency of dampening reuse timer wheel
| **Recommended Action** | No action is required.

## IFMAP through INSTALL

-

IFMAP

-

IFMGR

-

IFS

-

IKEV2

-

ILPOWER

-

IM

-

IMGR

-

INDXOBJ

-

INFRA

-

INSTALL

### IFMAP

| %IFMAP-3-CAUSE_CFG : hash table not initialized
| **Explanation** | PAL interface handle to uidb hash table not initialized
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IFMGR

| %IFMGR-3-IFINDEX_PERSIST_ENTRY_CORRUPT : [chars] seems to be corrupted. Trying to read [dec] size
| **Explanation** | The ifIndex-table seems to be corrupted.
| **Recommended Action** | Delete the ifindex-table.

| %IFMGR-3-INVALID_PERSISTENT_DATA : Invalid persistent data
| **Explanation** | Trying to write invalid persistent data
| **Recommended Action** | Copy the error message exactly as it appears, and report it to your technical support representative.

| %IFMGR-3-NOVECTOR : Interface manager failed to allocate IF vector. size [dec]
| **Explanation** | The interface vector was not able to be allocated with the number of elements required--initially or resize (see size in the error message).
| **Recommended Action** | TBD

| %IFMGR-3-VECTOREXD : IF manager attempted to use interface [dec] outside vector range.
| **Explanation** | This message indicates that an interface with too large of an ifIndex value was attempted to be added to the IF-MGR DB.
| **Recommended Action** | Additional IF-MGR warning and/or error messages should accompany indication of this error. These additional messages should provide more details on the effected interface.

| %IFMGR-3-VECTORPOSUSED : IF manager attempted to add interface [dec] which was already added.
| **Explanation** | This message comes from the IF-MGR DB when it is trying to add an ifIndex value for this interface which already exists in the ifIndex DB.
| **Recommended Action** | TBD

| %IFMGR-4-VECTORIFSUSPECT : IF manager added interface [dec] which is unexpectedly large.
| **Explanation** | The ifIndex allocation scheme gives out sequential ifIndex values. This message comes from the IF-MGR DB when it is trying to add an ifIndex value much larger than the former greatest ifIndex value in the DB.
| **Recommended Action** | TBD

| %IFMGR-3-IFDB : IF manager interface database [chars] failure- [dec]
| **Explanation** |
| **Recommended Action** | TBD

| %IFMGR-3-IFTDB : IF manager interface table database [chars] failure- [dec]
| **Explanation** |
| **Recommended Action** | TBD

| %IFMGR-3-NOTYPEVECTOR : Interface manager failed to allocate IF type vector. size [dec]
| **Explanation** | The interface type vector was not able to be allocated with the number of elements required--initially or resize.
| **Recommended Action** | TBD

| %IFMGR-3-NOIMACP : IF manager control process failed to start
| **Explanation** |
| **Recommended Action** | TBD

| %IFMGR-4-NOIFINDEX : All SNMP if indices are exhausted
| **Explanation** | All SNMP MIB indices have been exhausted. Interfaces will not be able to obtain an interface index that they can use to register with the interface MIB.
| **Recommended Action** | Attempt a system reload. If the problem persists after the system reload, copy the message exactly as it appears on the console or in the system log, contact your Cisco technical support representative, and provide the representative with the gathered information.

| %IFMGR-3-BADIFINDEXTABLE : The file nvram:ifIndex-table is corrupt.
| **Explanation** | The file is not in the expected format.
| **Recommended Action** | If possible, please delete the file.

| %IFMGR-4-NOSYNC : ifIndex not being synced between active and standby
| **Explanation** | When the standby comes up, then the tuple of ifIndex and ifDescr is synced so that when interfaces comes up they get the same ifIndex. This error happens when the interface doesn't get the ifIndex for the given ifDescr
| **Recommended Action** | Inform the technical support to raise the ddts

| %IFMGR-5-RESTART : [chars]
| **Explanation** | The IF MGR process has restarted
| **Recommended Action** | This is an informational message. The system should recover on its own.

| %IFMGR-4-STACK_RELATIONSHIP_ADD_ERROR : [chars]: Request for creating invalid stack relationship [dec], [dec]
| **Explanation** | The IF MGR received the call to add invalid stack relationship. The higher and lower ifIndex are shown in the message. The module of the IF MGR from where this message is generated is also shown in the message
| **Recommended Action** | Inform the technical support to raise the ddts

| %IFMGR-3-DUP_IFINDEX : Duplicate ifIndex ([dec]) found for ifDescr [chars]; exists in ifTable for ifDescr [chars].
| **Explanation** | Interfaces have same ifIndex in IF-MGR assigned list. The 2nd interface registered with IF-MGR will be assigned with new index
| **Recommended Action** | 1. No Action, if ifIndex persist is not required. 2. Reload the standby RP, if ERR msg only seen in standby RP 3. Reload the router with the proper ifindex-table and image

| %IFMGR-7-NO_IFINDEX_FILE : Unable to open [chars] [chars]
| **Explanation** | This is a informational message. This means system found no saved ifIndex information, and ifIndex is not persisted across reboots. The ifIndices will be reassigned.
| **Recommended Action** | 1. No Action, if 'snmp-server ifIndex persist' is not configured. 2. If 'snmp-server ifindex persist' is configured then copy the error message exactly as it appears, and report it to your technical support representative.

### IFS

| %IFS-4-FILEMAX : Failed to open [chars], maximum open files [dec])
| **Explanation** | The router has reached the maximum number of files that may be open at one time.
| **Recommended Action** | Close some files and try again. If this messages recurs, contact your technical support representative.

| %IFS-3-FSMAX : Failed to add [chars], maximum filesystems [dec]
| **Explanation** | The router has reached the maximum number of file systems that can be supported at one time.
| **Recommended Action** | Contact your technical support representative.

| %IFS-3-FSDUP : Failed to add [chars], filesystem prefix exists
| **Explanation** | A file system cound not be added because another file system exists with the same name.
| **Recommended Action** | Contact your technical support representative.

| %IFS-3-FS_CREATE_FAIL : Failed to create [chars] file system, [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Call your technical support representative for assistance.

| %IFS-3-FS_CREATE_FAIL2 : Failed to create [chars] simple file system, [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Call your technical support representative for assistance.

| %IFS-3-FS_MISSING_FUNCTIONS : '[chars]' file system missing required functions, not created
| **Explanation** | Some file systems require a certain set of function to be present in order to be usable. This file sustem does not support all the mandatory functionality.
| **Recommended Action** | Call your technical support representative for assistance.

| %IFS-3-FS_STRUCT_ERROR : Data does not match expected internal representation
| **Explanation** | A mismatch exists between the representation of data extracted from the filesystem and the expectation of its formatting. This may occur when running in a dual-RP environment, with different IOS versions running on the two RPs.
| **Recommended Action** | Ensure both RPs are running the IOS same version, if running in a dual-RP environment. If not, call your technical support representative for assistance.

### IKEV2

| %IKEV2-5-OSAL_INITIATE_TUNNEL : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-RECV_CONNECTION_REQUEST : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-3-NEG_ABORT : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-1-SEND_COOKIE_CHALLENGE : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-IPSEC_COLLISION : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-SA_UP : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-SA_DOWN : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-SA_REJECTED_RESOURCE_LOW : NULL
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-SA_REJECTED_LIMIT_REACHED : [chars]
| **Explanation** |
| **Recommended Action** |

| %IKEV2-5-INCREASE_PEER_WINDOW_SIZE : NULL
| **Explanation** |
| **Recommended Action** |

### ILPOWER

| %ILPOWER-3-ILPOWER_INTERNAL_IF_ERROR : Inline Power internal error, interface [chars]: [chars]
| **Explanation** | A software check failed during Power over Ethernet (PoE) processing.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-5-ILPOWER_POWER_DENY : Interface [chars]: inline power denied. Reason: [chars]
| **Explanation** | There is not enough power remaining in the switch to supply to the Power over Ethernet (PoE) port.
| **Recommended Action** | No action is required.

| %ILPOWER-5-ILPOWER_POWER_CDP_SHUT : Interface [chars]: inline power shut
| **Explanation** | Inline power is shut because cdp consumption power on this Power over Ethernet (PoE) port is greater than 1. allocation power or 2. hardware interface limit or 3. user configured max power or 4. available power on this switch.
| **Recommended Action** | No action is required.

| %ILPOWER-3-CONTROLLER_ERR : Controller error, Controller number [dec]: [chars]
| **Explanation** | An error reported or caused by the Power over Ethernet (PoE) controller is detected.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-3-CONTROLLER_POST_ERR : Inline Power Feature is disabled on this switch because Power On Self Test (POST) failed on this switch. Please consult TECH support for further assistance
| **Explanation** | An error reported or caused by the Power over Ethernet (PoE) controller is detected during POST.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-3-CONTROLLER_IF_ERR : Controller interface error, [chars]: [chars]
| **Explanation** | An interface error is detected between the Power over Ethernet (PoE) controller and system.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-3-CONTROLLER_PORT_ERR : Controller port error, Interface [chars]: [chars]
| **Explanation** | A port error reported by the Power over Ethernet (PoE) controller is detected.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-5-POWER_GRANTED : Interface [chars]: Power granted
| **Explanation** | There is enough power available in the switch, and the switch is providing power on the interface.
| **Recommended Action** | No action is required.

| %ILPOWER-5-LINKDOWN_DISCONNECT : Interface [chars]: Link down disconnect
| **Explanation** | The powered device is no longer connected to the switch, or the connected powered device is being powered by an external AC power source. The switch is no longer providing power on the interface.
| **Recommended Action** | No action is required.

| %ILPOWER-5-IEEE_DISCONNECT : Interface [chars]: PD removed
| **Explanation** | The powered device is no longer connected to the switch, or the connected powered device is being powered by an external AC power source. The switch is no longer providing power on the interface.
| **Recommended Action** | No action is required.

| %ILPOWER-7-DETECT : Interface [chars]: Power Device detected: [chars]
| **Explanation** | The switch has detected the attached power device.
| **Recommended Action** | No action is required.

| %ILPOWER-5-INVALID_IEEE_CLASS : Interface [chars]: has detected invalid IEEE class: [dec] device. Power denied
| **Explanation** | The power device has invalid IEEE class. switch won't powerup the device
| **Recommended Action** | No action is required.

| %ILPOWER-3-SHUT_OVERDRAWN : Interface [chars] is shutdown as it is consuming more than the maximum configured power ([dec]) milliwatts.
| **Explanation** | Interface is shutdown because it is consuming more than the maximum configured power
| **Recommended Action** | Make sure correct power is budgeted for this interface based on the power device electrical specifications or ratings. It is recommended to change the police cutoff power to a higher value to keep the device powered on

| %ILPOWER-4-LOG_OVERDRAWN : Interface [chars] is overdrawing power. it is consuming [dec] milliwatts where as maximum configured power is ([dec]) milliwatts.
| **Explanation** |
| **Recommended Action** | Make sure correct power is budgeted for this interface based on the power device electrical specifications or ratings. Otherwise you might risk overloading the switch. It is recommended to change the police cutoffpower appropriately if needed

| %ILPOWER-5-CLR_OVERDRAWN : Interface [chars] is NOT overdrawing power. it is consuming [dec] milliwatts where as maximum configured value is ([dec]) milliwatts.
| **Explanation** |
| **Recommended Action** | No action is required.

| %ILPOWER-5-POLICE_POWER_INVALID : Interface [chars]: invalid power police [dec] milliwatts current [dec] mA voltage [dec] mV
| **Explanation** | power policing current or voltage value is invalid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-5-SENSE_POWER_INVALID : Interface [chars]: invalid power sense [dec] milliwatts current [dec] mA voltage [dec] mV
| **Explanation** | power sensing current or voltage value is invalid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %ILPOWER-4-ILPOWER_POWER_SUPPLY : PoE Power Supply [chars]: [chars]
| **Explanation** | The power supply for PoE is OIR
| **Recommended Action** | Make sure power supply to PoE input is inserted after removal

| %ILPOWER-4-ILPOWER_PS_ABSENCE : PoE module Power Supply not present Inline Power Feature is disabled on [chars] because Power On Self Test (POST) failed : [chars]
| **Explanation** | The power supply for PoE expansion module is not present or not inserted properly or faulty
| **Recommended Action** | Make sure power supply to expansion module is inserted properly and reload the switch with PoE power supply present

| %ILPOWER-5-PWRGOOD_SPARE_PAIR : Interface [chars]: spare pair power good
| **Explanation** | Spare pair power request was successful and power is available on spare pair
| **Recommended Action** | No action is required.

| %ILPOWER-5-TSTART_SPARE_PAIR : Interface [chars]: spare pair power error: TSTART
| **Explanation** | spare pair tstart error has occurred, power on spare pair will not be supplied
| **Recommended Action** | No action is required.

| %ILPOWER-5-PGOOD_TIMEOUT_SPARE_PAIR : Interface [chars]: spare pair power good timeout error
| **Explanation** | spare pair power good timeout error has occurred, power on spare pair will not be supplied
| **Recommended Action** | No action is required.

| %ILPOWER-5-DET_SHORT_SPARE_PAIR : Interface [chars]: spare pair short detected
| **Explanation** | spare pair short detect error has occurred, power on spare pair will not be supplied
| **Recommended Action** | No action is required.

| %ILPOWER-5-DET_TIMEOUT_SPARE_PAIR : Interface [chars]: spare pair detect timeout
| **Explanation** | spare pair timeout detect error has occurred, power on spare pair will not be supplied
| **Recommended Action** | No action is required.

| %ILPOWER-6-SET_ILPOWER : Set power allocated to POE to [dec] for slot [dec]
| **Explanation** | The power allocated to POE has changed
| **Recommended Action** | No action is required.

### IM

| %IM-0-UIPEER_CREATE : Failed to create user interface peer.
| **Explanation** | The system failed to create a user interface peer.
| **Recommended Action** | In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

| %IM-2-INITIALIZATION_FAILED :
| **Explanation** | Initialization of IOx Manager process failed.
| **Recommended Action** | Review ioxman logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log.

| %IM-0-EVENT_LIBRARY :
| **Explanation** | An event facility initialization or maintenance function failed. This could be due to a software defect or system resource exhaustion.
| **Recommended Action** | In most cases, the problem can be corrected by reloading the impacted hardware using the hw-module [slot | subslot] slot-number reload command. If the reload fails to correct the problem, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

| %IM-2-INVALID_ACT_MSG : Virtualization Service[chars]
| **Explanation** | The virtualization service activate message was received, however, the data it contained could not be interpreted
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-INVALID_DEACT_MSG : Failed to process virtualization service deactivate message
| **Explanation** | The virtualization service deactivate message was received, however, the data it contained could not be interpreted
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-ALLOC_VIRT_INST_RCS : Virtualization Service[chars]
| **Explanation** | A memory allocation request failed to allocate a data structure required to activate the virtualization service.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-START_FAILED : Virtualization Service[chars]
| **Explanation** | The named virtualization service failed to start.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-VIRT_INST_MEMORY : Virtualization Service[chars]
| **Explanation** | The virtualization service requires physical memory in excess of the free memory available to virtualization services.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-VIRT_INST_DISK : Virtualization Service[chars]
| **Explanation** | The virtualization service requires Disk Storage in excess of the Free Disk Storage available to virtualization services.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-MEMORY_LIMIT : Virtualization Service[chars]
| **Explanation** | The virtualization service machine definition file is requesting more memory than the system has available for virtualization services.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-VCPU_LIMIT : Virtualization Service[chars]
| **Explanation** | The virtualization service machine definition file is requesting more VCPUs than the system has reserved for virtualization services.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-DISK_IMAGE_PATH : Virtualization Service[chars]
| **Explanation** | The virtualization service machine definition file contains an invalid disk image path for one of the disk devices. This may be a Harddisk, CDROM or USB storage device.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-VIRT_INST_LOG_UNTHROTTLE : Failed to unthrottle the log for virtualization service [chars]
| **Explanation** | The named virtualization service had sent overwhelming sys log messages and its log had been throttled as a result, but system has failed to unthrottle it for some reason.
| **Recommended Action** | For debugging collect the iox-manager logs and scan them for the cause.

| %IM-2-VIRT_INST_STATE : Virtualization Service[chars]
| **Explanation** | The named virtualization service has failed. It is no longer running either because the guest OS has failed, the guest OS has shut down the machine or the emulator has failed.
| **Recommended Action** | An attempt at restarting the virtualization service can be made from the IOS configuration by doing a no activate/activate. For debugging collect the IOx-manager logs and scan them for the cause.

| %IM-2-FIND_VIRT_INST_ENTRY : Failed to find virtualization service with id [int] in the IOx-manager list
| **Explanation** | The virtualization service with the ID named could not be located in the IOx-manager list.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-5-AUX : Virtualization Service[chars]
| **Explanation** | The AUX login to a virtualization service may allow the user access to system functions that may not have been tested or may interact with the system in unintended ways. Use with caution.
| **Recommended Action** | No action is required

| %IM-2-INVALID_UNPROV_MSG : Failed to process virtualization service unprovision message
| **Explanation** | The virtualization service unprovision message was received, however, the data it contained could not be interpreted
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation followed by deactivation and then unprovision of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-VCPU_INVALID : Virtualization Service[chars]
| **Explanation** | The virtualization service machine definition file is requesting invalid VCPU value.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-CPUSHARES_LIMIT : Virtualization Service[chars]
| **Explanation** | The virtualization service machine definition file is requesting more CPU shares than the system has available for virtualization services.
| **Recommended Action** | Deactivate any other virtualization services to free up CPU share resources and activate this virtualization service. If that does not address the problem, then enable the IOx-manager trace logs and repeat the activation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-INSTALL_FAILURE : Virtualization Service[chars]
| **Explanation** | The installation of the virtualization service failed.
| **Recommended Action** | Enable the IOx-manager trace logs and repeat the installation of the virtualization service. Collect the IOx-manager logs and scan them for the cause.

| %IM-2-INSTALL_MEDIA_RETRY : VM install media still unavailable.[chars]
| **Explanation** | The install media was not detected. Waiting for udev to complete install media(harddisk) detection.
| **Recommended Action** | After IOx-manager exceeds the maximum retry limit, verify if install media (harddisk) is accessible and retry the installation again.

| %IM-2-VIRT_INST_MGMT_INTERFACE : Virtualization service [chars] has no management interface defined but it is configured in CLI.
| **Explanation** | A management interface is configured but none is defined.
| **Recommended Action** | Deactivate the virtualization service, remove the management interface configuration CLI, and reactivate the virtual-service.

| %IM-2-GENERAL_FAILURE : Virtualization Service[chars]
| **Explanation** | The named virtualization service has triggered the log. Please interpret the log in the context of the virtualization services.
| **Recommended Action** | No action is required

| %IM-3-SDWRAP_ERR : Description: [chars], errcode: [dec]
| **Explanation** | Debug infrastructure error
| **Recommended Action** | Collect the IOx-manager logs and scan them for the cause.

| %IM-3-PSS_ERR : Purpose: [chars], URI: [chars], errcode: [dec]
| **Explanation** | Persistent Storage Service handling error
| **Recommended Action** | Collect the IOx-manager logs and scan them for the cause.

| %IM-3-PSS_SNAPSHOT_ERR : Source URI: [chars], Destination URI: [chars], errcode: [dec]
| **Explanation** | Persistent Storage Service snapshot error
| **Recommended Action** | Collect the IOx-manager logs and scan them for the cause.

| %IM-2-NETWORK_CONFIG_ERROR : Virtualization Service[chars]
| **Explanation** | A network configuration error has been detected for the named virtualization service.
| **Recommended Action** | No action is required

| %IM-2-INSTALL_LOG : [chars] [chars] [chars] [chars]
| **Explanation** | The installation log of the named virtualization service, is to provide more information about long running operation, that could affect the control of CLI
| **Recommended Action** | No action is required

| %IM-2-UPGRADE_LOG : [chars] [chars] [chars] [chars]
| **Explanation** | The upgrade log of the named virtualization service, is to provide more information about long running operation, that could affect the control of CLI
| **Recommended Action** | No action is required

| %IM-2-INSTALL_STATE : [chars] '[chars]'[chars] [chars]
| **Explanation** | The installation state of the named virtualization service has changed as notified by IOx-manager.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. In the successful case, this notification can be ignored.

| %IM-2-UNINSTALL_ALL_VMS : All Virtualization Services are being uninstalled [chars][chars] [chars]
| **Explanation** | All virtualization services are being uninstalled by IOx-manager.
| **Recommended Action** | Examine the reason given as to why all virtualization services are being uninstalled for more information. If the reason indicated is due to some error condition, check IOx-manager's logs for the cause of the failure.

| %IM-2-ACTIVATION_STATE : [chars] '[chars]' [chars] [chars]
| **Explanation** | The activation state of the named virtualization service has changed as notified by IOx-manager.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. In the successful case, this notification can be ignored.

| %IM-4-WATCHDOG_TIMER : [chars] '[chars]' [chars] [chars]
| **Explanation** | The watchdog timer configured for the named virtual service has expired.
| **Recommended Action** | Check any logs produced by the virtualization service to determine the cause.

| %IM-2-HA_SYNC_ERR : [chars] '[chars]' [chars]
| **Explanation** | The ha-sync persistent storage disk for the virtualization service cannot be watched for sync to standby RP.
| **Recommended Action** | Collect the IOx-manager logs and scan them for the cause.

| %IM-2-DEACT_FOR_ISSU : [chars] Max ([int]s)
| **Explanation** | An ISSU event is pending. Any active VMs will be automatically deactivated to allow ISSU preprocessing to validate the environment. Any ISSU-deactivated VMs will be automatically restarted if the ISSU is cancelled.
| **Recommended Action** | None. Allow the ISSU to continue and the VMs will restart when the ISSU completes or cancel the ISSU and IOx-manager will automatically

| %IM-2-RESET_FORCE : Virtualization Services non-recoverable reset command processed
| **Explanation** | A 'virtualization service reset force' command has been entered and processed. This action initiates a cleanup of last resort. Occasionally a VM will get into an unrecoverable state that prevents it from activating but also from uninstalling. This is a rare event but when it happens the only resort may be to remove the .conf control file and reboot, which forces a cleanup of all previously installed VM files and artifacts. Note that once this command is used, current VMs are considered to be in an unstable or unpredictable state, and all future install, uninstall, upgrade, and activation commands will be blocked.
| **Recommended Action** | Once the command is entered and accepted, there is no recourse but to restart the system.

| %IM-2-MOVE_STATE : [chars] '[chars]' [chars] [chars]
| **Explanation** | The move of the core or log file of the named virtualization service has as been successful or failed as notified by IOx-manager.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. In the successful case, this notification can be ignored.

| %IM-2-RSYNC_STATE : [chars] [chars] [chars] [chars]
| **Explanation** | IOx-manager tries to remote sync the virtual-instance configuration file and the OVA repository to all online nodes. If rsync fails even after consecutive retries, this notification would be raised.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. Check for the rsync error code and root cause the same.

| %IM-2-HA_SYNC_THREAD_STATE : HA remote sychronize thread has failed and exited.
| **Explanation** | IOx-manager tries to remote sync the OVA repository to all online nodes using a separate thread. If that thread fails, this notification would be raised.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. Check for the pthread error msg and root cause the same.

| %IM-2-HA_STATE : [chars] [chars] [chars] [chars]
| **Explanation** | IOx-manager tries to detect the role/slot of various nodes on HA events from the platform. If any of those event callbacks fail, this notification would be raised.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. Check for the HA event error msg and root cause the same.

| %IM-2-HA_SWITCHOVER_STATE : [chars] [chars] [chars] [chars]
| **Explanation** | IOx-manager HA switchover state related messages for a virtual-service whilst it is being recovered on newly active RP after a HA switchover.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. Check for the HA event error msg and root cause the same.

| %IM-4-HA_SYNC_NEEDED : If using the guest shell, please use 'guestshell sync' if you want to preserve state on standby in case of supervisor switchover
| **Explanation** | Message notifying user that he needs to manually synchronize the Virtualization service contents to standby supervisor in order to preserve these contents in case of a supervisor switchover. Currently only applicable to the guest shell
| **Recommended Action** | User can type the 'guestshell sync' command on active supervisor to synchronize it's contents to the standby supervisor if desired.

| %IM-2-RESIZE_OPER_STATE : Virtualization service '[chars]' [chars][chars] to '[int]' [chars]
| **Explanation** | IOx-manager attempts to resize various VM parameters like rootfs size, CPU share, memory if requested by user. Success/failure status messages for these resize operations are communicated by this syslog.
| **Recommended Action** | In the failed case, check IOx-manager's logs for the cause of the failure. Check for the HA event error msg and root cause the same.

| %IM-2-GUESTSHELL_ENABLED : The guest shell has been enabled. The command '[chars]' may be used to access it, '[chars] destroy' to remove it.
| **Explanation** | Informs the user that the guest shell virtualization service has been enabled (which is done by default).
| **Recommended Action** | The user may use or remove the guest shell with the commands specified.

| %IM-5-PERMISSION_DENIED : Virtualization Service '[chars]' is not owned by client IOSd
| **Explanation** | An attempt was made to modify a virtual-service that is not owned by by the client. The request was rejected.
| **Recommended Action** | No action is required.

| %IM-2-IOX_INST_CRIT : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named virtual service has triggered the log. Please interpret the log in the context of the virtual services.
| **Recommended Action** | No action is required

| %IM-3-IOX_INST_ERR : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named IOX service has triggered the log. Please interpret the log in the context of the IOX services.
| **Recommended Action** | No action is required

| %IM-4-IOX_INST_WARN : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named IOX service has triggered the log. Please interpret the log in the context of the IOX services.
| **Recommended Action** | No action is required

| %IM-5-IOX_INST_NOTICE : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named IOX service has triggered the log. Please interpret the log in the context of the IOX services.
| **Recommended Action** | No action is required

| %IM-6-IOX_INST_INFO : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named IOX service has triggered the log. Please interpret the log in the context of the IOX services.
| **Recommended Action** | No action is required

| %IM-7-IOX_INST_DEBUG : IOX SERVICE [chars] LOG: [chars]
| **Explanation** | The named IOX service has triggered the log. Please interpret the log in the context of the IOX services.
| **Recommended Action** | No action is required

| %IM-2-IOX_INST_LOG_UNTHROTTLE : Failed to unthrottle the log for IOX service [chars]
| **Explanation** | The named IOX service had sent overwhelming sys log messages and its log had been throttled as a result, but system has failed to unthrottle it for some reason.
| **Recommended Action** | For debugging collect the ioxman logs and scan them for the cause.

| %IM-6-IOX_RECONCILE_INFO : App-hosting application reconcile process [chars]
| **Explanation** | Indicates stage of reconcile (application recovery) process.
| **Recommended Action** | No action is required

### IMGR

| %IMGR-0-FIPS_FMFP_BYPASS_TEST : NIST bypass test failed for [chars].
| **Explanation** | Forwarding Manager IPsec component detected a discrepancy when adding or deleting a security sensitive object. This could be due to a hardware or software resouce limitation or a software defect.
| **Recommended Action** | Check the logs for information on the relevant object download states. Remove the object or a parent object in question. If the problem persists reboot the forwarding processor (ESP).

| %IMGR-6-FIPS_FMFP_CRNG_TEST : continuous [chars]approved RNG test failed.
| **Explanation** | Forwarding Manager IPsec component detected two identical random number sequences. This could be due to a hardware mulfunction or a software defect.
| **Recommended Action** | If the problem persists reboot the forwarding processor (ESP).

| %IMGR-6-FIPS_FMFP_OLAP_TEST : FIPS-approved RNG key seed and state overlap.
| **Explanation** | Forwarding Manager IPsec component detected an overlap in FIPS-approved RNG key seed and state. This could be due to a hardware mulfunction or a software defect.
| **Recommended Action** | If the problem persists reboot the forwarding processor (ESP).

| %IMGR-6-FIPS_FMFP_KAT_TEST : power up cryptographic self-test didnot run to completion: [chars].
| **Explanation** | Forwarding Manager power up known answer self-test (KAT) failed. This could be due to a hardware malfunction or a software defect.
| **Recommended Action** | If using ipsec, reboot the forwarding processor (ESP).

| %IMGR-0-FIPS_CPP_CLIENT_BYPASS_TEST : CPP Client FIPS bypass test failed for [chars].
| **Explanation** | Forwarding Manager CPP client IPSEC bypass test failed. This could be due to a hardware malfunction or a software defect.
| **Recommended Action** | If the problem persists reboot the forwarding processor (ESP).

| %IMGR-6-FIPS_FMFP_N2_ERR_FAIL : Cryptographic coprocessor non-critical failure: [chars].
| **Explanation** | Cryptographic coprocessor non-critical operation failed. If the problem persists reboot the forwarding processor(ESP)
| **Recommended Action** | If the problem persists reboot the forwarding processor (ESP).

| %IMGR-0-FIPS_FMFP_N2_SEVERE_ERR_FAIL : Cryptographic coprocessor severe failure: [chars].
| **Explanation** | Cryptographic coprocessor critical operation failed. Further data processing on ESP is halted
| **Recommended Action** | forwarding processor (ESP) is rebooted automatically. no action needed

| %IMGR-6-FMFP_KAT_TEST_RESULT : crypto self-test for algorithm: ([chars] ... passed).
| **Explanation** | Forwarding Manager power up known answer self-test (KAT) success. This is not an error message
| **Recommended Action** | No action needed.

| %IMGR-6-FMFP_IPSEC_MIN_MTU_INFO : MTU smaller than minimum IPSec MTU, [chars].
| **Explanation** | Minimum MTU supported by crypto processor is 256B, MTU lower than 256B is set to 256B
| **Recommended Action** | No action needed

| %IMGR-6-FMFP_IPSEC_UNSUPPORTED_CIPHER : Cipher [chars] is not supported on this ESP.
| **Explanation** | This ESP does not support this IPSec cipher
| **Recommended Action** | No action needed

| %IMGR-6-FMFP_IPSEC_CRYPTO_CTRL_THROTTLED : IPsec Control Plane Overload Crypto Device: [chars].
| **Explanation** | This ESP crypto device is overloaded.
| **Recommended Action** | May need to config platform ipsec control-plane medium|heavy

### INDXOBJ

| %INDXOBJ-3-INTERRUPT : index object routine [chars] called from interrupt context
| **Explanation** | inappropriate index object routine called from interrupt routine.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INDXOBJ-3-ADD_ERROR : index add for [chars] failed: [chars]
| **Explanation** | index object routine error
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### INFRA

| %INFRA-3-INVALID_GPM_ACCESS : Invalid GPM [chars] at [hex] HAL start [hex] HAL end [hex] INFRA start [hex] INFRA [hex] NET [hex], MSGDEF_LIMIT_MEDIUM
| **Explanation** | Processing packet went beyond valid packet data, packet was possibly invalid, ppe info and encrypted pkt dump follow
| **Recommended Action** | LOG_STD_ACTION

| %INFRA-3-INVALID_GPM_ACCESS_INFO : [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex] [hex]
| **Explanation** | Registers associated with previous exception error
| **Recommended Action** | LOG_STD_ACTION

| %INFRA-3-INVALID_GPM_ACCESS_DATA :
| **Explanation** | Packet associated with previous exception error The packet data has been encrypted
| **Recommended Action** | LOG_STD_ACTION

### INSTALL

| %INSTALL-5-OPERATION_START_INFO : Started [chars] package [chars]
| **Explanation** | This message is used to indicate the beginning of operations.
| **Recommended Action** | No action required. This is not an error, it is an indication that the system is starting the operation.

| %INSTALL-5-OPERATION_COMPLETED_INFO : Completed [chars] package [chars]
| **Explanation** | This message is used to indicate the completion of operations.
| **Recommended Action** | No action required. This is not an error, it is an indication that the system completed the operation.

| %INSTALL-3-OPERATION_ERROR_MESSAGE : Failed to [chars] package [chars], Error: [chars]
| **Explanation** | This message is used to inform the failure reason.
| **Recommended Action** | Please refer to the error message to analyze the cause of failure.

| %INSTALL-5-INSTALL_START_INFO : Started [chars] [chars] [chars]
| **Explanation** | This message is used to indicate the beginning of install operations.
| **Recommended Action** | No action required. This is not an error, it is an indication that the system is starting this operation.

| %INSTALL-5-INSTALL_COMPLETED_INFO : Completed [chars] [chars] [chars]
| **Explanation** | This message is used to indicate the completion of install operations.
| **Recommended Action** | No action required. This is not an error, it is an indication that the system completed this operation.

| %INSTALL-3-INSTANT_ERROR_MESSAGE : Error Message: [chars]
| **Explanation** | This message is used to send a instant erorr message.
| **Recommended Action** | No action required.

| %INSTALL-5-INSTALL_AUTO_ABORT : Install auto abort timer expired: initiating abort
| **Explanation** | An install operation has been aborted because the auto abort timer has expired.
| **Recommended Action** | No user action is needed. If you want to commit the ISSU upgrade, redo the upgrade. Otherwise, this is an informational message only.

| %INSTALL-5-INSTALL_AUTO_ABORT_TIMER_PROGRESS : Install auto abort timer will expire in [dec] seconds
| **Explanation** | An install operation will be aborted after specified seconds of time.
| **Recommended Action** | No user action is needed. If you want to commit the ISSU upgrade, redo the upgrade. Otherwise, this is an informational message only.

## INTERCHASSIS_REDUNDANCY through IOSXE_FMANRP

-

INTERCHASSIS_REDUNDANCY

-

INTERFACE_API

-

IOMD_INFRA

-

IOSD

-

IOSD_INFRA

-

IOSXE_APS

-

IOSXE_CXSC

-

IOSXE_ETHERCHAN

-

IOSXE_EZMENU

-

IOSXE_FMANRP

### INTERCHASSIS_REDUNDANCY

| %INTERCHASSIS_REDUNDANCY-4-STDBY_PRESENT : Removal of standby RP in location [chars] is recommended for inter-chassis redundancy configuration
| **Explanation** | Removal of standby RP from the chassis is recommended for inter-chassis redundancy
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### INTERFACE_API

| %INTERFACE_API-4-BADSWIDB : [chars] may not be referencing the correct swidb
| **Explanation** | An internal software error occurred.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-4-BADPAKINPUT : pak->if_input is not initialized
| **Explanation** | An internal software error occurred.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-1-NAMESTRTOOLONG : Interface name [chars].[int] exceeded maximum allowed length [dec]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-NOADDSUBBLOCK : The [chars] subblock named [chars] was not added to [chars]
| **Explanation** | A software error has occured, this message is displayed when IDB subblocks cannot be added.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-INVALIDSUBBLOCKPARAMETERS : Invalid subblock parameters for [chars] were supplied.
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Issue the show idb and show tech-support commands to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit BUG_TOOLKIT . If you still require assistance, open a case with the Technical Assistance Center via the Internet TAC_CASE_OPEN , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-SUBNUMDBERR : subnum [hex] error in [chars]
| **Explanation** | A software error has occured, this message is displayed when a problem has occured with a sub_number db.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-1-NOMORESWIDB : No more SWIDB can be allocated, maximum allowed [dec]
| **Explanation** | No more Interfaces can be created because the maximum number of SWIDB allowed for this platform has been reached
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-1-NOMORE_HASWIDBS : No more IDBS can be created. The maximum allowed numbers, [int], has been reached on Standby Please force redundancy mode to RPR if full Active Capacity, [int], is needed
| **Explanation** | No more Software IDB numbers can be Created. The maximum allowed numbers has been reached for this High Available System.
| **Recommended Action** |

| %INTERFACE_API-1-NOMOREHWIDBNUMBERS : No more hardware IDB numbers can be issued. The maximum allowed numbers, [dec], has been reached for this platform.
| **Explanation** | No more hardware IDB numbers can be issued. The maximum allowed numbers has been reached for this platform.
| **Recommended Action** | In addition to the following, copy the information from show idb. LOG_STD_ACTION

| %INTERFACE_API-1-NOMORESWIDBNUMBERS : No more software IDB numbers can be issued. The maximum allowed numbers, [dec], has been reached for this platform.
| **Explanation** | No more software IDB numbers can be issued. The maximum allowed numbers has been reached for this platform.
| **Recommended Action** | In addition to the following, copy the information from show idb. LOG_STD_ACTION

| %INTERFACE_API-4-BADPAKOUTPUT : pak->if_output is not initialized on interface [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | If this message recurs, copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)) . Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-4-BADPOINTER : Function [chars] detected an invalid [chars] pointer of %08lX, ignoring
| **Explanation** | A software error has occurred, this message is displayed when an invalid pointer is detected.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-NODESTROYSUBBLOCK : The [chars] subblock named [chars] was not removed
| **Explanation** | A software error has occured, this message is displayed when IDB subblocks cannot be removed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-CANNOTGETMTU : Error [dec] received while getting MTU: [chars]. Using default [int]
| **Explanation** | A software error has occurred while attempting to retrieve the MTU value from the interface.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-NOSUBBLOCK : [chars] subblock does not exist on interface [chars]
| **Explanation** | An internal software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-4-TBLERROR : A error occurred while using the Index Table utility for [chars].
| **Explanation** | A software error has occurred; this message is displayed when an Index table feature could not be used successfully.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-BADIDBSTATUSCHANGECALL : Invalid function call at interrupt level.
| **Explanation** | An internal function was illegally called at interrupt level. This error might be caused by incorrectly coded creation or deletion of an interface, or during an OIR operation.
| **Recommended Action** | Perform a search of the Bug Toolkit, BUG_TOOLKIT . If you still require assistance, copy the error message exactly as it appears on the console or in the system log. Issue the show tech command and copy the output. If you performed any actions before the error message appeared, make a note of this. Open a case with the Technical Assistance Center via the Internet TAC_CASE_OPEN , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-IFNUMTOIDBERROR : Error occurred while using the ifnum to idb table for interface [chars], if number [dec], during [chars]
| **Explanation** | A software error has occurred. This message is displayed when an operation on the if_number to idb mapping table could not be performed successfully.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %INTERFACE_API-3-HWIDBQREENTRANT : [chars] in progress of being inserted/removed, ignoring new request to [chars]
| **Explanation** | A software error has occurred while attempting to insert or remove the interface into the system as there's already another attempt in progress to insert or remove this interface. The first attempt must complete before a new attempt can be started. The user should retry this operation at a later time.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOMD_INFRA

| %IOMD_INFRA-4-BADPOINTER : Function [chars] detected an invalid [chars] pointer of %08lX, ignoring
| **Explanation** | A software error has occurred, this message is displayed when an invalid pointer is detected.
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-IPCSENDFAIL : IOMD failed to send a message [chars] reason: [chars]
| **Explanation** | IOMD failed to send message to the RP
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-IPCALLOCFAIL : Failed to allocate IPC buffer [chars]
| **Explanation** | The IM failed to allocate a buffer for communication with RSP
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-6-TDLMSG_INCOMPATIBLE : Failed to copy message [chars] to buffer, not allowed for current domain.
| **Explanation** | Failure to marshal a message indicates an incompatibility \ with the intended recipient.
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-INVALID_SLOT_NUM : An invalid slot number is specified in one of the internal APIs. slot=[dec] max_slot=[dec]
| **Explanation** | Invalid slot number to find the TDL domain
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-INVALID_BAY_NUM : An invalid bay number is specified in one of the internal APIs. bay=[dec] max_bay=[dec]
| **Explanation** | Invalid bay number to find the TDL domain
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-4-INTR_OVER_LIMIT : IOMd main thread disabled interrupt for [int] msec.
| **Explanation** | IOMd main thread process disabled interrupt too long
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-INTR_EVENT : IOMd fast thread event ([dec]).
| **Explanation** | IOMd fast thread event
| **Recommended Action** | Examine the logs for IOMD. If the problem persists, copy the message exactly as it appears on the console or in the system log. Research and attempt to resolve the issue using the tools and utilities provided at [http://www.cisco.com/tac](http://www.cisco.com/tac). With some messages, these tools and utilities will supply clarifying information. Search for resolved software issues using the Bug Toolkit at [http://www.cisco.com/cgi-bin/Support/Bugtool/launch_bugtool.pl](http://www.cisco.com/cgi-bin/support/bugtool/launch_bugtool.pl). If you still require assistance, open a case with the Technical Assistance Center via the Internet at http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl, or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOMD_INFRA-3-I2C_WRITE : An I2C write has failed because [chars]
| **Explanation** | An I2C write has failed. This could be due to a hardware or software defect.
| **Recommended Action** | Note the time of the error message and examine the logs for I2C errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

| %IOMD_INFRA-3-I2C_READ : An I2C read has failed because [chars]
| **Explanation** | An I2C read has failed. This could be due to a hardware or software defect.
| **Recommended Action** | Note the time of the error message and examine the logs for I2C errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

| %IOMD_INFRA-3-LINECARDDIAGSFAILED : Module [chars] in Slot [dec] failed online diagnostics. Please use 'show post' for more details
| **Explanation** | Online Diag has failed. This could be due to a hardware or software defect.
| **Recommended Action** | Note the time of the error message and examine the logs for errors. If the logs provide information about a correctable problem, correct the problem. If the problem is not correctable or the logs are not helpful, collect the output of the error message, the logs, and the output of show tech-support and provide the gathered information to a Cisco technical support representative.

### IOSD

| %IOSD-3-BIPC_REJECT : Could not accept ipc connection: [chars]
| **Explanation** | This error occurs if shell-manager has denied an ipc connection request from IOS.
| **Recommended Action** | Check the connection request parameters.

| %IOSD-3-TDL_PROPERTIES : Could not set message properties for connection: [chars]
| **Explanation** | This error occurs if shell-manager is unable to set message properties for the IOS-sman connection
| **Recommended Action** | Check the connection request parameters.

### IOSD_INFRA

| %IOSD_INFRA-6-IFS_DEVICE_OIR : Device [chars] [chars]
| **Explanation** | USB inserted/removed
| **Recommended Action** | No action is required.

| %IOSD_INFRA-3-IFS_DEVICE_DETECT_FAIL : Device [chars] [chars]
| **Explanation** | USB detection failed
| **Recommended Action** | USB Insertion could not be handled completely. Device needs to be removed and re-inserted

### IOSXE_APS

| %IOSXE_APS-3-GROUP_CONFIG_FAIL : Group change for interface [chars] Group [dec] failed
| **Explanation** | Group change for interface has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-CONFIG_FAIL : config change for interface [chars] Group [dec] failed
| **Explanation** | config for an interface to forwarding plane has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-FLOWIDDELETIONFAILED : Deletion of APS flow ID with manager failed for interface [chars] group [dec]
| **Explanation** | An unexpected condition has occurred that deletion of APS flow ID.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-FLOWIDALLOCFAILED : Allocation of APS flow ID with manager failed for interface [chars] group [dec]
| **Explanation** | An unexpected condition has occurred that allocation of APS flow ID. failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-PAIR_CONFIG_FAIL : Pair config for interface [chars] Group [dec] failed
| **Explanation** | Pair config for interface has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-CCCONFIGFAILED : Pair config for interface [chars] Group [dec] failed
| **Explanation** | Pair config for interface has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-FLOWCONFIGTOCCFAILED : Flow id to cc for interface [chars] Group [dec] failed
| **Explanation** | Flow id to cc for an interface has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_APS-3-DOWNLOADFAIL : Unable to download [chars] message to [chars]
| **Explanation** | An unexpected condition has occurred which resulted in a configuration not being sent to the reported process.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_CXSC

| %IOSXE_CXSC-3-ALLOC : Failed to allocate message for proposition
| **Explanation** | When attempting to program the dataplane with a CXSC proposition object, there was no enough memory to allocate the message.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-MESSAGE : Failed to send message for proposition
| **Explanation** | When the proposition was being prepared for sending to the data plane, there was an error.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-ACTION : Unknown proposition action ([dec])
| **Explanation** | When the proposition was being sent to the data plane, the action was unknown error.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-BAD_PROPOSITION : Proposition obj corrupt
| **Explanation** | When the proposition was being sent to the data plane, the object itself is corrupt.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-BAD_SUMMARY : Summary obj corrupt
| **Explanation** | When the proposition summary was being sent to the data plane, the object itself is corrupt.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-4-DUAL_RP_UNSUPPORTED : Dual RPs are not supported in conjunction with CXSC
| **Explanation** | CXSC is not supported in a dual RP environment. To resolve this warning, either unconfigure CXSC or remove the redundant Route Processor.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-RF_INIT : Failed to initialize CXSC Redundancy Facility client
| **Explanation** | An unexpected condition occurred where the CXSC Redundancy Facility failed to initialize.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-STILE_ACTIVATE : Failed to activate NBAR classification: ([dec])
| **Explanation** | An unexpected condition occurred where the CXSC NBAR protocol classification failed to activate.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-STATISTICS_ALLOCATION : Unable to allocate space for statistics
| **Explanation** | During initialization, there was failure in the allocation of the memory to gather the statistics. It is non fatal, but after seeing this message, the CXSC subsystem will not be able to gather statistics.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-BAD_PROTOCOLPACK : Invalid Protocol Pack object
| **Explanation** | When the Protocol Pack was being sent to the data plane, the object's contents were invalid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-FILESYSTEM_ERR : FileSystem Error ([chars]): Unable to Copy File from [chars] to [chars]
| **Explanation** | Unable to copy the NBAR Protocol Pack File to the file system for subsequent loading. The system will revert to the previously loaded Protocol Pack.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-INSUFFICIENT_ALLOC_IOSXE_VER : Insufficent memory allocated for IOSXE version String
| **Explanation** | The input IOSXE Version String has insufficient memory to hold the IOSXE Version.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-INSUFFICIENT_ALLOC_NBAR_VER : Insufficent memory allocated for NBAR Engine Version String
| **Explanation** | The input NBAR Engine Version string has insufficient memory to hold the NBAR Engine Version.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_CXSC-3-PLATFORM_TYPE : Unrecognised platform type. CPU ID [dec]
| **Explanation** | The platform that the cxsc service is being installed on is not recognised. The most likely cause is that this platform is not supported.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_ETHERCHAN

| %IOSXE_ETHERCHAN-6-LINK_MTU : Interface [chars] MTU set to port-channel [chars] MTU [dec]
| **Explanation** | The MTU for the interface mentioned in the message is changed to match the MTU configured on the port channel interface
| **Recommended Action** | No action is required.

| %IOSXE_ETHERCHAN-3-LINK_MTU_FAIL : Failure in changing MTU of interface [chars] to port-channel [chars] MTU
| **Explanation** | The MTU for the interface mentioned in the message cannot be changed to match the MTU configured on the port channel interface
| **Recommended Action** | Remove the link mentioned in the message from the port-channel group

### IOSXE_EZMENU

| %IOSXE_EZMENU-3-VIRT_SRVC_REGISTER : Failed to register '[chars]' with virtual service manager
| **Explanation** | An unexpected error has occured while trying to register this virtual service with the virtual service manager. This has prevented the virtual service from being enabled/disabled.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP

| %IOSXE_FMANRP-4-MSGDISPATCHNULL : TDL messages NULL from IOS.
| **Explanation** | An unexpected condition has occurred while IOS trying to dispatch the TDL message handler functions for received TDL messages from Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-4-MSGDISPATCH : Unable to dispatch received TDL message '[chars]' from Forwarding Manager. LUID: [chars]
| **Explanation** | An unexpected condition has occurred while IOS trying to dispatch the TDL message handler functions for received TDL messages from Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-4-MSGIPCERR : Unable to process received IPC messages from Forwarding Manager, error: [chars].
| **Explanation** | An unexpected condition has occurred while IOS trying to process received IPC message from Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-3-EPOCHTDLMSGMARSHAL : Failed to copy epoch TDL message to IPC buffer, epoch number [dec]
| **Explanation** | This operation to build a TDL messages for epoch message has failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-3-MSGMARSHALERR : Unable to copy IPC messages into transport buffer. Message: [chars]
| **Explanation** | An unexpected condition has occurred while IOS trying to copy IPC message to transport buffer in order to send the message from IOSd to Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-3-MSGENQERR : Unable to enqueue IPC messages to IOS IPC queue. Message: [chars].
| **Explanation** | An unexpected condition has occurred while IOS trying to enqueue IPC message to IOS IPC queue in order to send the message to Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP-4-MSGNONTDLSTATSERR : Unable to process received non-TDL stats message from Forwarding Manager, error: [chars] ([dec]).
| **Explanation** | An unexpected condition has occurred while IOS trying to process received non-TDL stats message from Forwarding Manager.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

## IOSXE_FMANRP_ADJ through IOSXE_INFRA

-

IOSXE_FMANRP_ADJ

-

IOSXE_FMANRP_CCE

-

IOSXE_FMANRP_CEF

-

IOSXE_FMANRP_FPM

-

IOSXE_FMANRP_OBJID

-

IOSXE_FMANRP_OBJID2

-

IOSXE_FMANRP_RTMAP

-

IOSXE_FMANRP_URPF

-

IOSXE_FMANRP_ZONES

-

IOSXE_INFRA

### IOSXE_FMANRP_ADJ

| %IOSXE_FMANRP_ADJ-3-NOADJ : Adjacency entry is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of an adjacency entry structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show adjacency command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_ADJ-3-NOFIBHWIDB : FIB Interface [chars] is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB interface structure.
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show adj)

| %IOSXE_FMANRP_ADJ-3-ENQUEFAIL : Unable to send [chars] [chars] message to Forwarding Manager Process
| **Explanation** | An unexpected condition has occurred which resulted in a configuration not being sent to the Forwarding Manager Processs.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_ADJ-3-ENCSIZE : Invalid encap length [dec] which is larger than max allowed [dec] bytes
| **Explanation** | An unexpected condition has occurred which is due to invalid adjacency encapsulation size being larger than the maximum value allowed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_CCE

| %IOSXE_FMANRP_CCE-4-CCE_STACK_LIMIT : Failed to create class [dec] filter list
| **Explanation** | An operation to send a filter list to the forwarding processor for a particular class has failed due to a resource issue. This may imply that the notification was dropped.
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show class-map [type <class type> <name>])

| %IOSXE_FMANRP_CCE-3-CCE_INVALID_FILTER_RELN : Invalid filter relation [int]
| **Explanation** | An internal error occured when trying to build class-map information for one of the classes in a policy-map.
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show policy-map [type <policy type> <name>])

| %IOSXE_FMANRP_CCE-3-CCE_FILTER_OVERFLOW : Filter list overflow at type [chars]
| **Explanation** | An internal error occured when trying to build class-map information for one of the classes in a policy-map.
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show class-map [type <class type> <name>])

| %IOSXE_FMANRP_CCE-3-CCE_CLASS_CREATE : Unable to create class [int].[int]
| **Explanation** | An error occured when trying to create a class-map.
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show policy-map [type <policy type> <name>])

| %IOSXE_FMANRP_CCE-4-CCE_NESTED_CLASS_LIMIT : Nested class [dec] layers cannot exceed 4
| **Explanation** | When configure nested classes as match statements, the total levels of nested classes cannot exceed 4 layers
| **Recommended Action** | LOG_STD_SH_CMD_ACTION(show class-map [type <class type> <name>])

### IOSXE_FMANRP_CEF

| %IOSXE_FMANRP_CEF-3-NOFIB : FIB entry is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB entry structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip cef command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-NOFIBSB : FIB SB entry is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB SB entry structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip cef command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-NOFIBTABLE : FIB table is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB table structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip cef command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-NOFIBIDB : FIB interface is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB interface structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip cef command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-ENQUEFAIL : Unable to send [chars] [chars] message to Forwarding Manager Process
| **Explanation** | An unexpected condition has occurred which resulted in a configuration not being sent to the Forwarding Manager Processs.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-4-UPDFRAGSTATSERR : Update IP Fragmentation statistics error
| **Explanation** | An unexpected condition has occurred when updating fragmentation statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-4-UPDREASSSTATSERR : Update IP Reassembly statistics error
| **Explanation** | An unexpected condition has occurred when updating reassembly statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-4-UPDSTATSERR : Update CEF statistics error
| **Explanation** | An unexpected condition has occurred when updating cef statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-ROUTEMSGMARSHAL : Failed to copy route essage to IPC buffer for prefix [chars]/[dec] - [chars]
| **Explanation** | This operation to build a TDL messages for route download has failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-NOFIBPUSHCNT : FIB push counter is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a FIB push counter structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip cef command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_CEF-3-NONATADDR : NAT address is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of an NAT address.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip alias command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_FPM

| %IOSXE_FMANRP_FPM-4-INVALIDLENTYPE : Field length type in PHDF file is invalid
| **Explanation** | An unexpected condition has occurred which is due to the invalid field length type in PHDF file.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_FPM-4-INVALIDMATCHTYPE : FPM match type is invalid [dec]
| **Explanation** | An unexpected condition has occurred which is due to the invalid FPM match type in one of FPM class-map filter match entry
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_FPM-4-INVALIDACTION : FPM feature action is invalid [dec]
| **Explanation** | An unexpected condition has occurred which is due to the invalid action type when trying to bind FPM action with target class group.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_FPM-3-NOSTATUPDATE : Failed to update class-map statistics during periodic update
| **Explanation** | A statistics update for a class-map has failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_OBJID

| %IOSXE_FMANRP_OBJID-5-DUPCREATE : Duplicate forwarding object creation obj_handle [hex], type [int], existing obj_id [hex], type [int]
| **Explanation** | An unexpected condition has occurred which results in duplicate forwarding object creation.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_OBJID2

| %IOSXE_FMANRP_OBJID2-3-DUPCREATE : Duplicate forwarding object creation obj_handle [hex], type [int], existing obj_id [hex], type [int]
| **Explanation** | An unexpected condition has occurred which results in duplicate forwarding object creation with different object types.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_RTMAP

| %IOSXE_FMANRP_RTMAP-3-RTMAPNULL : The route-map structure for [chars] is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a route-map data structure.
| **Recommended Action** | show route-map

| %IOSXE_FMANRP_RTMAP-4-UNKOWNCLIANT : Unknown client type [dec] received
| **Explanation** | An unexpected known client type is received for route-map download.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_RTMAP-3-INVALID_LIST : NULL
| **Explanation** | An internal list structure has been detected as invalid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_RTMAP-3-RTMAP_UNSUPPORTED : Routemap ([chars]) contain unsupported match/set clause, ignored
| **Explanation** | A map contains unsupported match or set clause
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_URPF

| %IOSXE_FMANRP_URPF-4-NOV4SWIDB : v4 sub-interface is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a v4 swidb structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_URPF-4-NOV6SWIDB : v6 sub-interface is null
| **Explanation** | An unexpected condition has occurred which is due to the absence of a v6 swidb structure.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ipv6 interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_URPF-3-INVALIDIFHDL : Invalid interface handle [int] for interface (number= [int], swidb= [hex], name= [chars])
| **Explanation** | An unexpected condition has occurred which is due to an invalid interface handle
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_URPF-4-UPDV4STATSERR : Update v4 URPF statistics error
| **Explanation** | An unexpected condition has occurred when updating v4 URPF statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ip interface <name> command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_FMANRP_URPF-4-UPDV6STATSERR : Update v6 URPF statistics error
| **Explanation** | An unexpected condition has occurred when updating v6 URPF statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show ipv6 interface <name> command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_FMANRP_ZONES

| %IOSXE_FMANRP_ZONES-3-NOSTATUPDATE : Failed to update zone-pair statistics during periodic update (zone [chars], class [int])
| **Explanation** | A statistics update for a zone-pair has failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_INFRA

| %IOSXE_INFRA-3-INVALID_ERRMSG : Error message type [dec] not defined
| **Explanation** | Error message type used is not defined in IOSXE infrastruction
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_WQ_FAIL : IOSXE shim layer initialization failed: Can not create receiving queues
| **Explanation** | IOSXE IOS shim layer initialization of watched queue failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_WQ_CHASFS_FAIL : IOSXE shim layer initialization failed: Can not create receiving chasfs watched queue
| **Explanation** | IOSXE IOS shim layer initialization of watched queue failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_PROC_FAIL : IOSXE shim layer initialization failed: Dispatch process creation failed
| **Explanation** | IOSXE IOS shim layer initialization creating dispatch process failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_MEM_FAIL : IOSXE shim layer initialization failed: Memory initialization failed.
| **Explanation** | IOSXE IOS shim layer initialization of memory failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_NO_IPC_DISPATCH_HDL : IOSXE shim layer [chars] process message without IPC dispatch handler.
| **Explanation** | IOSXE IOS shim layer has no ipc dispatch handler set
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_RXMSG_NO_IPC_HDL : IOSXE shim layer without IPC handler for fd [dec], seqnum [dec].
| **Explanation** | IOSXE IOS shim layer cannot find ipc handler
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_TDL_FAIL : IOSXE shim layer initialization TDL Lib [chars] failed.
| **Explanation** | IOSXE IOS shim layer initialization of TDL library
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_INIT_DISPATCH_INIT_FAIL : IOSXE shim layer initialization, dispatch path init failed.
| **Explanation** | IOSXE IOS shim layer initialization of TDL disatch path
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INVALID_RUNTIME_IDX : Thread runtime index [dec] is not valid
| **Explanation** | Export the thread's running time failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-6-THEAD_SELECT_ERR : Inbound message or packet select error, [chars].
| **Explanation** | Socket select operation error in threads
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INJECT_HDR_LENGTH_ERR : Inject hdr size [int] exceeds limit
| **Explanation** | Inject header length exceeds pak header space
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INJECT_EMBEDDED_HDR_LENGTH_ERR : Can't allot space needed for embedded inject hdr size [int] exceeds limit
| **Explanation** | Can't allot space needed for embedded inject header, exceeds pak header space
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INJECT_NO_IF_OUTPUT_ERR : Output intf is NULL, [chars]
| **Explanation** | Output intf is requred to proceed, else skip the feautre
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_INV_PARAM : Invalid parameter: [chars]
| **Explanation** | Invalid parameter was passed when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_GET_FILE_NAME : Failed to get file name: [chars]
| **Explanation** | Could not form a file name when generating punt err logPunt keepalive log error seen
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_INV_FILE_ID : Invalid file descriptor: [dec]
| **Explanation** | Invalid file descriptor was found when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_KEEPALIVE_LOG_ERR_OPEN_FILE : Failed to open file: [chars]
| **Explanation** | Failed to open file when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_CLOSE_FILE : Failed to close file with descriptor: [dec]
| **Explanation** | Closing of file failed when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_KEEPALIVE_LOG_ERR_WRITE_TO_FILE : Write to file Id [dec] failed [dec] bytes, expected [dec] bytes
| **Explanation** | Write to file failed when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_KEEPALIVE_LOG_ERR_ALLOC_TTY : Failed to allocate a tty
| **Explanation** | Can't allocate a TTY when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_KEEPALIVE_LOG_ERR_ALLOC_CSB : Failed to allocate a csb
| **Explanation** | Can't allocate a csb when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_KEEPALIVE_LOG_ERR_PARSE_CMD : Failed to parse command: [chars]
| **Explanation** | Failed to parse a command when generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_GET_PROCID : Failed to get process id
| **Explanation** | Can't get identifier of the process generating punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-PUNT_KEEPALIVE_LOG_ERR_INV_PROCID : Invalid proc id [dec], expected [dec]
| **Explanation** | Invalid process trying to generate punt err log
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-NO_PUNT_KEEPALIVE : Keepalive not received for [int] seconds
| **Explanation** | Punt Inject keepalive message was not received
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-2-FATAL_NO_PUNT_KEEPALIVE : Keepalive not received for [int] seconds resetting
| **Explanation** | Punt Inject keepalive message was not received
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INJECT_GSB_CTL_INIT_FAIL : Inject adjacency subblock init failed
| **Explanation** | Adj subblock control or register failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_ADDR_RES_ENCAP_ERR : Punted address resolution packet with unknown encap [chars]
| **Explanation** | Punted packet for ARP/ND with encap not supported
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_SVC_PROC_ERR : Punt service [chars] create failed
| **Explanation** | Punt service process can not be created
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-VM_PAGE_TABLE_ERR : VM guarded page operation failed, address [hex], [chars]
| **Explanation** | VM guarded page avl tree operation error
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-PUNT_SVC_TYPE_UNKNOWN : Punted packet with unknown service type [int]
| **Explanation** | Punted pak with an unsupported service type
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-5-PUNT_SVC_CANT_ENQUEUE : Punted pak can't be enqueued for service
| **Explanation** | Punted pak enqueue failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-5-PUNT_SVC_INVALID_OPT_PKT : Invalid IPv4 options packet punted to RP
| **Explanation** | Invalid IPv4 options packet dropped in RP
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-INJECT_TUN_NONIP_WARN : pak with linktype [chars] gets into non-ip tunnel
| **Explanation** | IP/IPv6/MPLS packet should to go through GRE tunnel for non-IP payload
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-INJECT_FEATURE_ESS_ERR : ESS segment not found, type [dec] hdl [hex]
| **Explanation** | Packets to be injected to an unsupported ESS segment
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-6-PROCPATH_CLIENT_HOG : IOS shim client '[chars]' has taken %ld msec (runtime: %ld msec) to process a '[chars]' message
| **Explanation** | The specified IOSXE IOS shim client has taken too long to process a received IPC or chasfs message
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-6-AUXTHD_REQUEST : Too many outstanding requests for file system access
| **Explanation** | Resource temporarily unavailable
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-APP_SESS_OPEN_FAILED : An attempt to open [chars] with handle number [dec] has failed ([dec])
| **Explanation** | Application session between processes failed to estabish.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-CONSOLE_DBUG_DROP : System dropped [dec] bytes of console debug messages.
| **Explanation** | Debugging messages are being generated faster than they can be displayed on the console. The messages can not be guaranteed to be seen so this message replaces the lost messages.
| **Recommended Action** | Consider using conditional debugging or turning off console logging.

| %IOSXE_INFRA-3-PUNT_INCOMP_WRONG_ADJID : Punted address resolution packet linktype [chars], adj-id [dec] is with linktype [chars]
| **Explanation** | CPP needs to punt incomplete adjacency for resolution by specifying the adjacency-id, but the included adjacency-id does not match the incomplete adjacency this packet triggered.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-IFS_EXTLINK_ADD_FAIL : Could not add filesystem [chars] to IFS links
| **Explanation** | Attempt to add filesystem root to allow for links failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-IFS_UDEV_REMOVE_FAIL : Could not remove udev device [chars]
| **Explanation** | Attempt to remove udev device failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-IFS_DFLT_FS_REG_FAIL : Unable to set [chars] as a default file system.
| **Explanation** | IOSXE's platform dependent code failed to register the default file system.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-IFS_INIT_HIDDEN_FAIL : IOSXE shim layer initialization failed: Can not create receiving queues
| **Explanation** | IOSXE IOS shim layer initialization of hidden path watch failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BSO_MSG_HDR_LENGTH_ERR : BSO message header length [int] is incorrect
| **Explanation** | BSO message header length is incorrect
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BSO_MSG_HDR_MSGTYPE_ERR : BSO message header msgtype [int] is incorrect
| **Explanation** | BSO message header msgtype is incorrect
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BSO_MSG_UNMARSHAL_ERR : BSO message unmarshalling has failed
| **Explanation** | BSO message unmarshalling has failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BSO_MSG_CACHE_ERR : BSO message query cache update error - [chars]
| **Explanation** | BSO message query cache update error
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-4-BSO_MSG_RIB_WATCH_WARN : BSO message RIB watch start error
| **Explanation** | BSO message RIB watch start error
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-RELOAD_INFO_SAVE_FAIL : Unable to save reload information: [dec]: [chars].
| **Explanation** | IOSXE's platform dependent code failed to save the reload information.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SN_IPFRR_PROC_ERR : Static Nexthop IPFRR [chars] create failed
| **Explanation** | SN IPFRR process can not be created
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-6-CONSOLE_ACTIVE : [chars]
| **Explanation** | Indicates that the current instance of IOS is assuming active control of the console. This is informational.
| **Recommended Action** | No action is required.

| %IOSXE_INFRA-6-PLATFORM_RELOAD : [chars]
| **Explanation** | Indicates that the current instance of IOS is being reset by the platform code. This is part of a normal reset sequence and the message is informational.
| **Recommended Action** | No action is required.

| %IOSXE_INFRA-6-CHASFS_CLOCK_SET_FAIL : Failed to set Chasfs property on system time change
| **Explanation** | Unable to set chasfs property on system time change
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-CYAN_API_ERROR : Failed to retrieve platform dependent value of [chars] (err=[dec])
| **Explanation** | CYAN API function failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-6-SHIM_RXMSG_IPC_INFO : IOS shim layer process IPC msg for fd [dec], seq_num [dec], ipc_status [dec]
| **Explanation** |
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SHIM_IPC_NOT_PROCESSED : msg handler returned FALSE for IPC msg for fd [dec], seq_num [dec], service [chars]
| **Explanation** |
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-SWIFT_ORCH_PROC_FAIL : IOSXE SWIFT Orchestrator process creation failed
| **Explanation** | The SWIFT Orchestrator process could not be created
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BAD_GLIBC_BUF_FREE : An IOS buffer is freed into GLIBC buffer pool, buffer blockmagic [hex], flags [hex]
| **Explanation** | An IOS buffer is freed into GLIBC buffer pool.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_INFRA-3-BIPC_MGS_ALLOC_FAIL : Allocating [dec] byte for IPC [chars] msg failed: out of memory
| **Explanation** | system is out of memory
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

## IOSXE_MEMPOOL_MIB through IOSXE_RP_IF_FLOW_IDS

-

IOSXE_MEMPOOL_MIB

-

IOSXE_MGMTVRF

-

IOSXE_MLP

-

IOSXE_OIR

-

IOSXE_PEM

-

IOSXE_QFP

-

IOSXE_RP_ALARM

-

IOSXE_RP_CFG_NOT

-

IOSXE_RP_DPIDB

-

IOSXE_RP_IF_FLOW_IDS

### IOSXE_MEMPOOL_MIB

| %IOSXE_MEMPOOL_MIB-3-BUFFPOOL_REG_ERROR : Bufferpool register data exceeds allocated memory; Retrieved only [dec] entries.
| **Explanation** | Memory allocated is not enough
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

### IOSXE_MGMTVRF

| %IOSXE_MGMTVRF-3-PROCESS_CREATE_FAIL : Management VRF process creation failed, [chars]
| **Explanation** | Can not create IOS process for mgmt port init
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MGMTVRF-3-VRF_CREATE_FAIL : Management VRF creation failed [chars]
| **Explanation** | Can not create mgmt vrf during system init
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MGMTVRF-3-AFI_ATTACH_FAIL : Management VRF AFI [chars] attach failed
| **Explanation** | Can not create afi subblock for mgmt vrf
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MGMTVRF-3-INTF_ATTACH_FAIL : Management VRF attach to mgmt [chars] failed
| **Explanation** | Can not associate mgmt port to mgmt vrf
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MGMTVRF-3-SET_TABLEID_FAIL : Installing [chars] Management interface tableid [hex] failed
| **Explanation** | Fail to set mgmt port tableid into Linux kernel
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MGMTVRF-6-CREATE_SUCCESS_INFO : Management vrf [chars] created with ID [dec], ipv4 table-id [hex], ipv6 table-id [hex]
| **Explanation** | mgmt vrf and ipv4, ipv6 tables created for mgmt port
| **Recommended Action** |

### IOSXE_MLP

| %IOSXE_MLP-3-ENQUEFAIL : Unable to send [chars] [chars] message to Forwarding Manager Process
| **Explanation** | An unexpected condition has occurred which resulted in a configuration not being sent to the Forwarding Manager Processs.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MLP-4-UPDSTATSERR : Update MLP statistics error
| **Explanation** | An unexpected condition has occurred when updating mlp statistics
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_MLP-2-DB_ENTRY_ALLOC_FAIL : MLP link db entry allocation for link [chars] failed
| **Explanation** | MLP link database error. Memory chunk allocation for MLP link database entry has failed.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks and look for memory corruption causes. Execute 'show proc memory' command.

| %IOSXE_MLP-2-DB_INSERT_FAIL : MLP link db entry add for interface [chars] failed
| **Explanation** | MLP link database error. Insertion of a new entry into MLP link database has failed.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks, look for memory corruption causes, verify correct database management. Execute 'show proc memory' command.

| %IOSXE_MLP-2-DB_DELETE_FAIL : MLP link db entry delete for link [chars] failed
| **Explanation** | MLP link database error. Removal of entry from MLP link database has failed.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks, look for mamory corruption causes and check for correct database management. Execute 'show proc memory' command.

| %IOSXE_MLP-2-DB_ENTRY_FREE_FAIL : MLP link entry free failed
| **Explanation** | MLP link database error. Memory chunk free of MLP link database entry has failed.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks and look for memory corruption causes. Execute 'show proc memory' command.

| %IOSXE_MLP-2-DB_ALLOC_FAIL : MLP link db allocation failed
| **Explanation** | MLP link database error. Memory chunk creation for MLP link database has failed.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks and look for memory corruption causes. Execute 'show proc memory' command.

| %IOSXE_MLP-2-DB_DESTROY_FAIL : MLP link database destroy failed
| **Explanation** | MLP link database error. Memory chunk destroy has failed for MLP link database.
| **Recommended Action** | Check for accurate memory management. Perform memory leak checks and look for memory corruption causes. Execute show proc memory command.

### IOSXE_OIR

| %IOSXE_OIR-6-INSCARD : Card ([chars]) inserted in [chars]slot [chars]
| **Explanation** | The OIR facility detected the insertion of a card in the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-REMCARD : Card ([chars]) removed from [chars]slot [chars]
| **Explanation** | The OIR facility detected the removal of a card from the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-ONLINECARD : Card ([chars]) online in [chars]slot [chars]
| **Explanation** | The OIR facility detected the state change to online for the card in the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-OFFLINECARD : Card ([chars]) offline in [chars]slot [chars]
| **Explanation** | The OIR facility detected the state change to offline for the card in the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-CARDERR : Could not read state property for [chars] slot [dec]
| **Explanation** | The OIR facility detected a failure for exceeding the number of retries to find state chasfs property.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-SOFT_STARTSPA : SPA([chars]) restarted in [chars]
| **Explanation** | The SPA in the specified subslot is restarted by the command hw-module subslot slot#/subslot# start
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-SPA_INTF_ID_ALLOC_FAILED : Failed to allocate interface identifiers for SPA([chars]) in slot/bay: [int]/[int]
| **Explanation** | Failed to get CC buffer and flow control identifiers for the SPA in the specified subslot Traffic cannot flow through the SPA under this failure condition. This can happen if the system runs out of available identifiers.
| **Recommended Action** | Try to reduce the number of interfaces configured in the system either by physically removing the SPAs or by changing the system configuration

| %IOSXE_OIR-6-SOFT_STOPSPA : SPA([chars]) stopped in [chars], interfaces disabled
| **Explanation** | The SPA in the specified subslot is stopped by the command hw-module subslot slot#/subslot# stop The interfaces on that processor will be administratively shut down and marked as removed. The routing table will be flushed of any routes through the removed interfaces.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-SOFT_RELOADSPA : SPA([chars]) reloaded on [chars]
| **Explanation** | The SPA in the specified subslot is reloaded by the command hw-module subslot slot#/subslot# reload
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-SYNCSPA : SPA ([chars]) reloading to come up in [chars] mode
| **Explanation** | The SPA in the specified subslot is reloaded by the command hw-module subslot slot#/subslot# reload
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-INSSPA : SPA inserted in [chars]/[int]
| **Explanation** | The OIR facility detected the insertion of a SPA in the subslot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-REMSPA : SPA removed from [chars]/[int], interfaces disabled
| **Explanation** | The OIR facility detected the removal of a SPA from the subslot number specified in the message. The interfaces on that processor will be administratively shut down and marked as removed. The routing table will be flushed of any routes through the removed interfaces.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-INSSSFP : Smart SFP inserted in port [chars]
| **Explanation** | The OIR facility detected the insertion of TSoP/VCoP SSFP in the port number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-REMSSFP : Smart SFP removed from port [chars]
| **Explanation** | The OIR facility detected the removal of TSoP/VCoP SSFP in the port number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-SPARELOAD : SPA reloaded on subslot [int]/[int]
| **Explanation** | The SPA in the specified subslot is reloaded.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-6-CARDRECONCILE : SPA type changed on subslot [int]/[int] from [int] to [int]
| **Explanation** | The SPA in the specified subslot has been initialized, and it has been detected that it is of a different type to the SPA that was previously in this subslot.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-OIRTWICE : Subslot [int]/[int] OIR insertion/removal not paired up: [chars]
| **Explanation** | An internal OIR-related error occured for the specified SPA.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_OIR-3-QUIESCE_FAIL : Quiesce failed for subslot [int]/[int] (error = [dec])
| **Explanation** | The RP failed to contact the SPA during failover. The SPA will be reset.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-UNQUIESCE_FAIL : Unquiesce failed for subslot [int]/[int] (error = [dec])
| **Explanation** | The RP failed to unquiesce the SPA in the specified subslot. The SPA will be reset.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-POWER_CYCLE_IMMINENT : The SPA in subslot [int]/[int] will be power cycled in [dec] seconds.
| **Explanation** | The SPA in the specified subslot will be power cycled in the amount of time specified in the error message.
| **Recommended Action** | No action is required.

| %IOSXE_OIR-3-PROCMSG : Process msg send failed for process[dec]
| **Explanation** | Process message send failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_OIR-3-MODULE : Missing [chars] for [chars]
| **Explanation** | A hardware or software error occurred.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show tech-support command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_OIR-3-SPA_MDR_FAIL : Minimal Disruptive Restart process failed for SPA in subslot [int]/[int], reason [chars].
| **Explanation** | The SPA in the subslot failed Minimal Disruptive Restart. Minimal Disruptive Restart process is aborted and an attempt will be made to recover the SPA by resetting the SPA hardware.
| **Recommended Action** | No action is required.

### IOSXE_PEM

| %IOSXE_PEM-6-INSPEM_FM : PEM/FM [chars] inserted
| **Explanation** | The platform detected the insertion of a power/fan module in the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_PEM-6-REMPEM_FM : PEM/FM [chars] removed
| **Explanation** | The platform detected the removal of a power/fan module in the slot number specified in the message.
| **Recommended Action** | No action is required.

| %IOSXE_PEM-6-PEMOK : The PEM in [chars] is functioning properly
| **Explanation** | The PEM hardware may have been either switched off, or reporting a failure condition. This message indicates that the PEM is no longer either switched off, or reporting a failure
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-PEMFAIL : The PEM in [chars] is switched off or encountering a failure condition.
| **Explanation** | The PEM hardware has been either switched off, or is reporting a failure condition.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-6-FANOK : The fan in [chars]/[dec] is functioning properly
| **Explanation** | The fan was reporting a failure condition. This message indicates that the fan is no longer reporting a failure
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-FANFAIL : The fan in [chars]/[dec] is encountering a failure condition
| **Explanation** | The fan's hardware is reporting that the fan is failing. This is most likely because the hardware detects the fan as spinning below the minimum speed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-PEMCHASFSERR : The PEM in [chars] has encountered a system software error.
| **Explanation** | The PEM's underlying software for storing PEM state is not working properly.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-TEMPERATURE_RAISE : Sensor [chars] has reached maximum temeprature value, Leads to shutdown the system
| **Explanation** | The Temperature sensor reaching maximum threshold value working properly.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-FAN_FAIL_SHUTDOWN : More thatn one [chars] has failed, Leads to shutdown the system
| **Explanation** | The Temperature sensor reaching maximum threshold value working properly.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-SSFP_TEMPERATURE_RAISE : [chars] transceiver temeprature reached threshold value, Leads to shutdown the system
| **Explanation** | The Temperature sensor reaching maximum threshold value working properly.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-PEMREDLOWSTANDBY : Cannot activate [chars] configuration. Total power budget of standby power supplies is [dec]W. Standby power must be greater than or equal to the largest power supply capacity ([dec]W).
| **Explanation** | Operating in unprotected mode Should insert at least one ps in standby slots with a capacity greater than or equal to the largest capacity power supply in the system. The configuration will be applied automatically once requirements are met.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_PEM-3-PEMREDNOPWR : Cannot enable power redundancy mode [chars] because config would create mode with insufficient [chars] power
| **Explanation** | Configuration set by user is not valid as power supplies in the active slots do not contain enough power to meet the power requirements
| **Recommended Action** | Insert additional power supplies and configure them to be active or configure current standby power supplies to active such that power requirements are met

### IOSXE_QFP

| %IOSXE_QFP-2-LOAD_EXCEED : Slot: [int], QFP:[int], Load [int]%[hex]ceeds the setting threshold.
| **Explanation** | QFP Load exceeds setting threshold.
| **Recommended Action** | Monitor the traffic load.

| %IOSXE_QFP-2-LOAD_RECOVER : Slot: [int], QFP:[int], Load [int]%% recovered.
| **Explanation** | QFP Load recovered.
| **Recommended Action** | No action required (normal operation).

### IOSXE_RP_ALARM

| %IOSXE_RP_ALARM-6-INFO : [chars] [chars] [chars]: [chars] [chars]
| **Explanation** |
| **Recommended Action** |

| %IOSXE_RP_ALARM-6-INFO : [chars] [chars] [chars] [chars] [chars]
| **Explanation** | Alarm assertion or deassertion information.
| **Recommended Action** | No action is required.

| %IOSXE_RP_ALARM-2-PEM : [chars] [chars] [chars]: [chars] [chars]
| **Explanation** |
| **Recommended Action** |

| %IOSXE_RP_ALARM-2-PEM : [chars] [chars] [chars] [chars] [chars]
| **Explanation** | Power Entity Module missing information
| **Recommended Action** | No action is required.

| %IOSXE_RP_ALARM-2-ESP : [chars] [chars] [chars]: [chars] [chars]
| **Explanation** |
| **Recommended Action** |

| %IOSXE_RP_ALARM-2-ESP : [chars] [chars] [chars] [chars] [chars]
| **Explanation** | No ESP running alarm information
| **Recommended Action** | No action is required.

### IOSXE_RP_CFG_NOT

| %IOSXE_RP_CFG_NOT-3-MSGNOCAND : Can not construct a candidate entry for configuration export
| **Explanation** | This error usually indicates either an out of memory condition or a TDL error. If ample memory is available, then the the TDL error may indicate a version conflict with respect to configuration.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGNOPWARR : Can not construct an array for configuration export
| **Explanation** | This error usually indicates either an out of memory condition or a TDL error. If ample memory is available, then the the TDL error may indicate a version conflict with respect to configuration.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGNOUPDATEMSG : Can not construct an update message for configuration export
| **Explanation** | This error usually indicates either an out of memory condition or a TDL error. If ample memory is available, then the the TDL error may indicate a version conflict with respect to configuration.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGNOREPLMSG : Can not construct a replace message for configuration export
| **Explanation** | This error usually indicates either an out of memory condition or a TDL error. If ample memory is available, then the the TDL error may indicate a version conflict with respect to configuration.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-2-MSGNOEXP : Can not construct a '[chars]' message for configuration export: [chars]
| **Explanation** | This error usually indicates either an out of memory condition or a TDL error. If ample memory is available, then the the TDL error may indicate a version conflict with respect to configuration.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-2-MSGTDLINITERROR : Configuration Notification messaging module initialization failed: Unable to initialize messaging: [chars]
| **Explanation** | The Configuration Notification subsystem has failed to initialize the infrastructure for messaging with the Pluggable Services Daemon. Notification of configuration to critical modules cannot proceed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-2-MSGTDLERROR : Error processing TDL message. [dec]
| **Explanation** | An unexpected condition in which IOS has received a TDL message which it can not process.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-2-MSGIPCINITERROR : Error initializing IPC queue
| **Explanation** | An unexpected condition in which IOS could not initialize a message queue to the PSD.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGIPCTXERROR : IPC transmit error. [dec]
| **Explanation** | An unexpected condition in which IOS encountered an error trying to send a message to another process. %d
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGOBJNULL : An unexpected condition in which IOS has received a null pointer that it expects to be non-null.
| **Explanation** | An unexpected condition has occurred while IOS is trying to process a username command.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MSGENCRYPTINVALID : The mcprp_cfg_notify subsystem has seen an encryption type it does not recognize. [dec]
| **Explanation** | An unexpected condition has occurred while IOS is trying to process a username command.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-NVWRITE_EXPORT : Failed to export [chars] notification: [dec]
| **Explanation** | When a 'write memory' or 'write erase' operation occurs, the Configuration Notification subsystem exports this event into the chassis file system. This message indicates that the export failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MCP_DBPERSIST_STAT : Failed to read [chars] property: [dec]
| **Explanation** | When a 'reload' operation occurs, this chasfs property is read to determine the status of the DB persist/restore/delete operation. This message indicates that the read failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MCP_DBPERSIST_ERROR : System configuration update could not complete
| **Explanation** | When a 'reload' operation occurs, this chasfs property is read to determine the status of the DB persist/restore/delete operation. This message indicates that the operation failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MCP_FRU_LOCATION : Failed to get local FRU location: [dec]
| **Explanation** | Unable to get local FRU location
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-MCP_FRU_INVALID : Unknow FRU location: [chars]
| **Explanation** | Unknown FRU location
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-BOOT_VAR_NOT_SET : Boot variable either does not exist or buffer is too small. Keeping it blank.
| **Explanation** | Boot variable either does not exist or buffer is too small. Not able to set boot variable. Ignoring it.Aborting reload.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-3-BOOT_IMAGE_NOT_FOUND : Primary image is not found, the system is going to reload as per user request.
| **Explanation** | Primary image which is set in boot statement either does not exist or not found. Primary image is not found, it should prompt the user to see if they wish to proceed. Aborting reload.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_CFG_NOT-6-IOX_SERVICE_NOTSUPPORTED : IOx service not supported.
| **Explanation** | IOx service is not supported in this platform currently. This may be either due to the feature unavailability or due the current inadequate license level of the system.
| **Recommended Action** |

### IOSXE_RP_DPIDB

| %IOSXE_RP_DPIDB-3-IDXBADRANGE : Datapath IDB index [dec] is not in a valid range
| **Explanation** | An unexpected condition has occurred as the index of a datapath IDB is not valid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDXALLOCFAILED : Datapath IDB index allocation failed: [chars]
| **Explanation** | An unexpected condition has occurred as all the available of datapath IDB indices are used.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDXINSERTFAILED : Insertion of datapath IDB index [dec] into database failed
| **Explanation** | An unexpected condition has occurred that insertion of datapath IDB indices failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDXLOOKUPFAILED : Lookup of datapath IDB index from the database failed ([chars])
| **Explanation** | An unexpected condition has occurred that lookup of datapath IDB indices failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDXDELETIONFAILED : Deletion of datapath IDB index from the database failed ([chars] - [hex]) rc [dec]
| **Explanation** | An unexpected condition has occurred that deletion of datapath IDB indices failed.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-NOHWSUBBLOCK : HWIDB [chars] does not have a hardware subblock
| **Explanation** | An unexpected condition has occurred that no hardware subblock was previously allocated for a HWIDB.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-NOSWSUBBLOCK : SWIDB [chars] does not have a software subblock
| **Explanation** | An unexpected condition has occurred that no software subblock was previously allocated for a SWIDB.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDBBADTYPE : Datapath IDB type [dec] is not valid
| **Explanation** | An unexpected condition has occurred as the type of a datapath IDB is not valid.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDBEXIST : Datapath IDB already exists in this mapping entry: [chars]-[dec]
| **Explanation** | An unexpected condition has occurred that an attempt is made to save datapath IDB in a mapping entry filled by another.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDBNONEXIST : Datapath IDB does not exist in this mapping entry: [chars]-[dec]
| **Explanation** | Datapath IDB lookup points to empty mapping entry.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-RF : Datapath IDB RF operation failed - [chars]
| **Explanation** | Failure in some datapath ID RF activity.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-CF : Datapath IDB CF operation failed - [chars]
| **Explanation** | Failure in some datapath ID CF activity.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-RPC : Datapath IDB RPC operation failed - [chars]
| **Explanation** | Failure in some datapath ID RPC activity.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-REGISTRATION : ISSU [chars] failed for [chars]; [chars]
| **Explanation** | An ISSU registration for the set of initial capabilities and sessions failed due to the reason specified. This will have the effect of the DPIDX ISSU support being unavailable between peers.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-ISSU : [chars] [chars] failed; [chars]
| **Explanation** | An operation pertaining to the ISSU support for DPIDX failed to complete using either the CF or IPC transport context with the reason specified
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-TRANSFORM : [chars] of [chars] via [chars] failed for dpidx [int]
| **Explanation** | An attempt to either encode or decode a versioned synchronization message has failed due to an internal error encountered by the ISSU component.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-RECEIVE : Message via [chars] is [chars]
| **Explanation** | An attempt to receive and process a versioned negotiation or synchronization message has failed due to an internal error being detected by the information received from the IPC or CF components.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-TRANSMIT : Unable to send via [chars] [chars] [chars] [chars]; [chars]
| **Explanation** | An attempt to send a versioned negotiation or synchronization message has failed due to an internal error encountered by the IPC or CF components.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-NEGOTIATION : Failed to start ISSU [chars] session negotiation; [chars]
| **Explanation** | The ISSU negotiation with the peer failed to start for either the CF or IPC transport with the reason specified.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-6-READY : [chars] peer not ready, discarding [chars]
| **Explanation** | The synchronization attempt for the message has determined that the transport has lost communication with its peer. This is a normal situation which indicates that the standby route-processor is currently out of service implying a simplex redundancy mode.
| **Recommended Action** |

| %IOSXE_RP_DPIDB-6-RELOAD : [chars], reloading [chars]
| **Explanation** | A synchronization attempt between the active and standby RP peers has failed with the reason indicated. The standby peer is reloaded in an attempt to resynchronize when operating in a stateful redundant mode.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-DECODE : Decode via [chars] of [chars] failed
| **Explanation** | A message of the transport and type described failed in its attempt to be decoded on the standby. The resultant action taken by the standby route processor is an attempt to resynchronize.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-PROGRESSION : Unable to inform RF of bulk sync completion; [chars]
| **Explanation** | The active route processor has sent a notification to the standby to inform of the completion of the bulk synchronization of the DPIDX configuration. The standby has failed to respond to the active informing that it received the notification noting the reason for the failure. The resultant action taken by the standby route processor is an attempt to resynchronize.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-BULK_SYNC : Failed to send [chars] information to peer
| **Explanation** | The bulk synchronization of the DPIDX configuration to the standby RP has failed to complete successfully; DPIDX has therefore taken the action which will result in a reload of the peer in order to once more attempt to successfully synchronize the configuration state which may have failed initially to a transient condition.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-DYN_SYNC : Failed to process [chars] dynamic state
| **Explanation** | The incremental synchronization of the DPIDX configuration to the standby RP has failed to complete successfully. This implies that the configuration state between the active and standby RP is inconsistent.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interfaces command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-6-TIMEOUT : Bulk sync is flow controlled by [chars]
| **Explanation** | The bulk synchronization of the DPIDX configuration to the standby RP has encountered a flow control condition which has effected a timeout awaiting the condition to clear. This will result in a reload of the standby RP to allow the bulk synchronization to restart.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-IDBNOTVAI : Invalid API call for [chars]
| **Explanation** | Failure in an internal API
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-NULLTIMER : NULL timer
| **Explanation** | A timer is NULL
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-LIST : List [chars] failed for [chars]
| **Explanation** | List enqueue or removal failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-FASTNOTIFY : Fast notify failed for [chars]
| **Explanation** | A fast notify message failed
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-DOWNLOADFAIL : Unable to download [chars] message to [chars]
| **Explanation** | An unexpected condition has occurred which resulted in a configuration not being sent to the reported process.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-FRRLDFLOWIDDELETIONFAILED : Deletion of fast-reroute flow ID with manager failed
| **Explanation** | An unexpected condition has occurred that deletion of fast-reroute flow ID.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Issue the show interface command to gather data that may help identify the nature of the error. Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)) , or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-EFPSTATSFAILED : EFP stats message data get error: ([dec]) for EFP [int] on [chars]
| **Explanation** | An unexpected error occurred extracting fields from an EFP stats message.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_DPIDB-3-MTU_ALLOC_FAIL : No hardware resources for [int] byte MTU on [chars]
| **Explanation** | We reached to the threshold of maximum supported unique MTU on this platform.
| **Recommended Action** | No action is required.

| %IOSXE_RP_DPIDB-3-IP_MTU_ALLOC_FAIL : No hardware resources for [int] byte IP MTU on [chars]
| **Explanation** | We reached to the threshold of maximum supported unique IP MTU on this platform.
| **Recommended Action** | No action is required.

### IOSXE_RP_IF_FLOW_IDS

| %IOSXE_RP_IF_FLOW_IDS-3-NO_BUFF_FOR_SYNC : The Checkpoint Faclity reported the error [chars] during a request for a buffer length of [dec]. This [chars] CF client has failed to synchronize a transaction to the Standby RP.
| **Explanation** | This error indicates that the buffer management within the Checkpoint Facility has either run out of buffers, or has some other problem. If this occurs during Bulk Sync then Bulk Sync will terminate without completing. Otherwise the incremental Sync will fail.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-BUFF_OFFSET_NULL : Unable to utilize the memory buffer provided by the Checkpoint Facility. This [chars] CF client has failed to Bulk Sync.
| **Explanation** | This error indicates the Checkpoint Facility is having problems recognizing its own buffer layout. If this occurs during Bulk Sync then Bulk Sync will terminate without completing. Otherwise the incremental Sync will fail.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-CF_SEND_BULK_NONBLOCKED : The Checkpoint Facility reported the error [chars] while attempting to send a message. Bulk Sync of this [chars] CF client is terminating.
| **Explanation** | This error indicates the Checkpoint Facility has internal problems related to IPC, and cannot perform a non-blocked send operation.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-DEFERRED_DURING_BULK_SYNC : Encountered error [chars] while trying to place an [chars] transaction on the Deferred list during Bulk Sync for the [chars] CF client.
| **Explanation** | Unable to cache a deferred transaction while Bulk Sync is underway. This can adversely impact SSO state on the Standby RP.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-CF_SEND_INCR_NONBLOCKED : The Checkpoint Facility reported the error [chars] while attempting to send a non-blocked message. The Incremental Sync transaction for this [chars] CF client cannot be sent to the Standby RP.
| **Explanation** | This error indicates the Checkpoint Facility has internal problems related to IPC.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-6-CFPEER_CANNOT_RECV : The Checkpoint Peer is not ready to receive messages. The Incremental Sync transaction for this [chars] CF client will not occur.
| **Explanation** | This error indicates the Checkpoint Facility has signalled the peer has gone away.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-SEND_FAIL_RELOAD : Checkpoint Facility Failed to send a [chars] transaction for this [chars] CF client. Reloading the Standby RP.
| **Explanation** | This indicates the underlying Checkpoint Facility could not deliver a message sent from the active RP to the standby RP. The process will automatically reload the standby RP.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-4-DEF_LIST_REMOVE : Failed to remove one entry from the Deferred Sync list, for the [chars] CF client.
| **Explanation** | An unexpected condition occured during list maintenance.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-CF_CANNOT_REGISTER : The call to add this [chars] CF client to the Checkpoint Facility failed with the error [chars]. This client is unable to proceed and will not be registered.
| **Explanation** | For some reason the Checkpoint Facility will not register this client. As a result the Standby will never receive synchronized state from this CF client on the Active RP, The system is not capable of SSO and HA switchover.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_PEER_EVENT_BUFFER : This [chars] RF client is unable to acquire an event buffer to send an RF peer message, the error [chars] was returned.
| **Explanation** | This indicates the RF facility is unable to provide a message buffer needed to communicate with the RF peer. As a consequence the RF progression may be compromised.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_SEND_PEER : This [chars] RF client encountered error [chars], when attempting to send a peer message.
| **Explanation** | This indicates the RF facility could not send a message to the RF peer. As a consequence the RF progression may be compromised.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_PROCESS_FAILED : This [chars] RF client Failed to create the Bulk Sync Process.
| **Explanation** | The background process which performs the RF Bulk Sync failed to be created. As a consequence the Standby will never obtain the relevent SSO state to enable HA switchover.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_POOL_REGEN_PROCESS_FAILED : The [chars] RF client Failed to create the Id Pool Regeneration process.
| **Explanation** | The background process which performs Flow Control Id Pool regeneration failed to start. As a consequence the Standby will never obtain the relevent SSO state to enable HA switchover.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_POOL_REGEN_ERROR : Id Pool Regeneration encountered error code [dec], cannot switchover.
| **Explanation** | The background process which performs Flow Control Id Pool regeneration encountered an error. As a consequence the Standby does not have valid Flow Id pools and cannot progress to Active state.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_SPA_ID_REGEN_ERROR : Error code [dec] encountered trying to regenerate spa [chars] identifier in slot/subslot ([int]/[int])
| **Explanation** | The background process which performs Flow Control Id Pool regeneration encountered an error. As a consequence the Standby does not have valid Id pools and cannot progress to Active state.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_IF_ID_REGEN_ERROR : Error code [dec] encountered trying to regenerate interface flow-control identifer. If id [int] resides in slot/subslot/port ([int]/[int]/[int]).
| **Explanation** | The background process which performs Flow Control Id Pool regeneration encountered an error. As a consequence the Standby does not have valid Id pools and cannot progress to Active state.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RF_ADD_CLIENT_FAILED : The RF facility failed to add this [chars] client, reason given is [chars].
| **Explanation** | This indicates the RF facility could not add the client.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-REGISTRATION : ISSU [chars] failed for [chars]; [chars]
| **Explanation** | An ISSU registration for the set of initial capabilities and sessions failed due to the reason specified. This will have the effect of the SPA MARMOT ID ISSU support being unavailable between peers.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-ISSU_OP : [chars] [chars] failed; [chars]
| **Explanation** | An operation pertaining to the ISSU support for SPA MARMOT IDs failed to complete using the CF transport context with the reason specified
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-TRANSFORM : [chars] of [chars] via CF failed
| **Explanation** | An attempt to either encode or decode a versioned synchronization message has failed due to an internal error encountered by the ISSU component.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-TRANSMIT : Unable to send via [chars] [chars] [chars] [chars]; [chars]
| **Explanation** | An attempt to send a versioned negotiation or synchronization message has failed due to an internal error encountered by the CF component.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-NEGOTIATION : Failed to start ISSU [chars] session negotiation; [chars]
| **Explanation** | The ISSU negotiation with the peer failed to start for either the CF or IPC transport with the reason specified.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-6-READY : [chars] peer not ready, discarding [chars]
| **Explanation** | The synchronization attempt for the message has determined that the transport has lost communication with its peer. This is a normal situation which indicates that the standby route-processor is currently out of service implying a simplex redundancy mode.
| **Recommended Action** |

| %IOSXE_RP_IF_FLOW_IDS-3-DECODE : Decode via CF of [chars] failed
| **Explanation** | A message sent via the CF transport failed in its attempt to be decoded on the standby. The resultant action taken by the standby route processor is an attempt to resynchronize.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

| %IOSXE_RP_IF_FLOW_IDS-3-RECEIVE : Client reports message CF is [chars]
| **Explanation** | An attempt to receive and process a versioned negotiation or synchronization message has failed due to an internal error being detected by the information received from the CF component.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl](https://www.cisco.com/cgi-bin/Support/OutputInterpreter/home.pl)). Also perform a search of the Bug Toolkit ([http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl](http://www.cisco.com/cgi-bin/Support/Bugtool/home.pl)). If you still require assistance, open a case with the Technical Assistance Center via the Internet ([http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl](http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl)), or contact your Cisco technical support representative and provide the representative with the gathered information.

## IOSXE_RP_MGMTE through IOSXE_UTD

-

IOSXE_RP_MGMTE

-

IOSXE_RP_NV

-

IOSXE_RP_SPA

-

IOSXE_RP_VTYMGT

-

IOSXE_SERVICE_ENGINE

-

IOSXE_SPA

-

IOSXE_TIMESTAMP_ENGINE

-

IOSXE_UPGRADE_ROMMON

-

IOSXE_USB

-

IOSXE_UTD

### IOSXE_RP_MGMTE

| %IOSXE_RP_MGMTE-3-MSGCREATENULL : Cannot allocate [chars] TDL message
| **Explanation** | An unexpected condition in which IOS cannot allocate TDL message for Management ethernet.
| **Recommended Action** | Copy the error message exactly as it appears on the console or in the system log. Research and attempt to resolve the error using the output Interpreter ([https://www.cisco.com
