---
title: "System Message Guide for Cisco IOS XE Cupertino 17.8.x - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-b-system-message-guide-17-8-x-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-8-x/b-system-message-guide-17-8-x.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - System Message Guide for Cisco IOS XE Cupertino 17.8.x Available Languages Download Options - PDF (21.0 MB) View with Adobe Reader on a variety of devices Updated:May 8, 2022 Bias-Free Language The documentation set for this product strives to use bias-free language. For th"
---

# System Message Guide for Cisco IOS XE Cupertino 17.8.x - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-8-x/b-system-message-guide-17-8-x.html (capture: 2026-05-21, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-8-x/b-system-message-guide-17-8-x.html (Cisco IOS / IOS XE configuration guides, fetched 2026-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# System Message Guide for Cisco IOS XE Cupertino 17.8.x

### Available Languages

### Download Options

- PDF (21.0 MB)
View with Adobe Reader on a variety of devices

Updated:May 8, 2022

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

# System Message Guide for Cisco IOS XE Cupertino 17.8.x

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

## System and Error Messages in Cisco IOS XE Cupertino 17.8.x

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

-

|

5-Notice

|

-

|

Two devices with random MACs generated the same MAC address. \n\ The second device has been rejected.

|

SISF_COMP_NAME

|

"The second device will need to regenerate its random MAC."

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

-

|

5-Notice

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

5-Notice

|

fmt \extern const struct message_ msg_ ## fac ## _ ## name

|

-

|

-

|

-

|

-

|

3-Error

|

fmt { \ size_t len = strlen

|

-

|

-

|

-

|

-

|

3-Error

|

fmt { \ size_t len = strlen

|

-

|

-

|

-

|

-

|

3-Error

|

fmt printf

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

-

|

3-Error

|

fmt \ syslog_

|

-

|

-

|

-

|

-

|

3-Error

|

\ fmt

|

-

|

-

|

-

|

-

|

3-Error

|

-

|

BULKSTAT Service Enabled

|

SRVNAME_BULKSTAT

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

BULKSTAT Service Disabled

|

SRVNAME_BULKSTAT

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CORE Service nabled

|

SRVNAME_DCM_CORE

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CORE Service Disabled

|

SRVNAME_DCM_CORE

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CLI_DP Service nabled

|

SRVNAME_DCM_CLI_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CLI_DP Service Disabled

|

SRVNAME_DCM_CLI_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_SNMP_DP Service nabled

|

SRVNAME_DCM_SNMP_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_SNMP_DP Service Disabled

|

SRVNAME_DCM_SNMP_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

fmt \local_errmsg_t msg_ ## fac ## _ ## name = { #name

|

-

|

-

|

-

|

-

|

3-Error

|

fmt \extern C local_errmsg_t msg_ ## fac ## _ ## name

|

-

|

-

|

-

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

-

|

5-Notice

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

5-Notice

|

fmt \extern const struct message_ msg_ ## fac ## _ ## name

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

-

|

3-Error

|

fmt \ syslog_

|

-

|

-

|

-

|

-

|

3-Error

|

\ fmt

|

-

|

-

|

-

|

-

|

3-Error

|

-

|

BULKSTAT Service Enabled

|

SRVNAME_BULKSTAT

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

BULKSTAT Service Disabled

|

SRVNAME_BULKSTAT

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CORE Service nabled

|

SRVNAME_DCM_CORE

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CORE Service Disabled

|

SRVNAME_DCM_CORE

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CLI_DP Service nabled

|

SRVNAME_DCM_CLI_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_CLI_DP Service Disabled

|

SRVNAME_DCM_CLI_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_SNMP_DP Service nabled

|

SRVNAME_DCM_SNMP_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

|

-

|

DCM_SNMP_DP Service Disabled

|

SRVNAME_DCM_SNMP_DP

|

SYSLOGDOC_NO_ACTION

|

-

|

3-Error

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

3-Error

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

3-Error

|

-

|

-

|

ipv6

|

"A low rate of vetoed resolutions is not serious. \n\ If there is a high rate of vetos this might suggest that \n\ the link is under attack. Investigate the source of the \n\ packets driving these resolution requests"

|

-

|

3-Error

|

-

|

Two devices with random MACs generated the same MAC address. \n\ The second device has been rejected.

|

SISF_COMP_NAME

|

"The second device will need to regenerate its random MAC."

|

-

|

3-Error

|

fmt { \ size_t len = strlen

|

-

|

-

|

-

|

-

|

3-Error

|

fmt { \ size_t len = strlen

|

-

|

-

|

-

|

-

|

3-Error

|

fmt printf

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

-

|

5-Notice

|

fmt \local_errmsg_t msg_ ## fac ## _ ## name = { #name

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

fmt \extern C local_errmsg_t msg_ ## fac ## _ ## name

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

-

|

-

|

4-Warning

|

fmt \extern const struct message_ msg_ ## fac ## _ ## name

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

fmt \static message_stats_ptr fac ## _ ## name ## _stat_redir_ptr __crb_sysrgn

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

-

|

3-Error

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

3-Error

|

fmt \extern const struct message_ msg_ ## fac ## _ ## name

|

-

|

-

|

-

|

_NEW_APP_NAME_-3-MSG_ERR

|

3-Error

|

[chars]

|

Error Messages

|

pagent

|

"try debug command"

|

_NEW_APP_NAME_-6-MSG_INF

|

6-Information

|

[chars]

|

Program information

|

-

|

-

|

_NEW_APP_NAME_-7-MSG_DBG

|

7-Debug

|

[chars]

|

Debug Messages

|

-

|

-

|

AAA_CACHE-3-NULL_TREE_PERIODIC_PROC

|

3-Error

|

Cache Tree pointer is of null value

|

The cache tree pointer is of null value.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAA_CACHE-3-NULL_TREE_PERIODIC_PROC

|

3-Error

|

Cache Tree pointer is of null value

|

The cache tree pointer is of null value.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAA-2-AAAMULTILINKERROR

|

2-Critical

|

[chars]%08X: Acct db for Id %08X absent

|

AAA internal error

|

aaa

|

LOG_STD_ACTION

|

AAA-2-AAAMULTILINKERROR

|

2-Critical

|

[chars]%08X: Acct db for Id %08X absent

|

AAA internal error

|

aaa

|

LOG_STD_ACTION

|

AAA-2-AAAMULTILINKERROR

|

2-Critical

|

[chars]%08X: Acct db for Id %08X absent

|

AAA internal error

|

aaa

|

LOG_STD_ACTION

|

AAA-2-AAAMULTILINKERROR

|

2-Critical

|

[chars]%08X: Acct db for Id %08X absent

|

AAA internal error

|

aaa

|

LOG_STD_ACTION

|

AAA-2-FORKFAIL

|

2-Critical

|

Cannot fork process [chars]

|

Attempted to fork a process and failed. The reason could be either hardware or software.

|

aaa

|

LOG_STD_ACTION

|

AAA-2-FORKFAIL

|

2-Critical

|

Cannot fork process [chars]

|

Attempted to fork a process and failed. The reason could be either hardware or software.

|

aaa

|

LOG_STD_ACTION

|

AAA-2-FORKFAIL

|

2-Critical

|

Cannot fork process [chars]

|

Attempted to fork a process and failed. The reason could be either hardware or software.

|

aaa

|

LOG_STD_ACTION

|

AAA-2-FORKFAIL

|

2-Critical

|

Cannot fork process [chars]

|

Attempted to fork a process and failed. The reason could be either hardware or software.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_IOMEM_LOW

|

3-Error

|

AAA ACCT process suspended : low I/O memory

|

AAA ACCT process has been suspended due to insufficient IO memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_IOMEM_LOW

|

3-Error

|

AAA ACCT process suspended : low I/O memory

|

AAA ACCT process has been suspended due to insufficient IO memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_IOMEM_LOW

|

3-Error

|

AAA ACCT process suspended : low I/O memory

|

AAA ACCT process has been suspended due to insufficient IO memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_IOMEM_LOW

|

3-Error

|

AAA ACCT process suspended : low I/O memory

|

AAA ACCT process has been suspended due to insufficient IO memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_IO_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient I/O memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough I/O memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_IO_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient I/O memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough I/O memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_IO_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient I/O memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough I/O memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_IO_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient I/O memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough I/O memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_MEM_UID_FAIL

|

3-Error

|

AAA unable to create UID for incoming calls due to insufficient processor memory

|

Stop creating the AAA UID due to LOW processor memory

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_MEM_UID_FAIL

|

3-Error

|

AAA unable to create UID for incoming calls due to insufficient processor memory

|

Stop creating the AAA UID due to LOW processor memory

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_MEM_UID_FAIL

|

3-Error

|

AAA unable to create UID for incoming calls due to insufficient processor memory

|

Stop creating the AAA UID due to LOW processor memory

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_MEM_UID_FAIL

|

3-Error

|

AAA unable to create UID for incoming calls due to insufficient processor memory

|

Stop creating the AAA UID due to LOW processor memory

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_PROC_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient processor memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough processor memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_PROC_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient processor memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough processor memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_PROC_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient processor memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough processor memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_LOW_PROC_MEM_TRASH

|

3-Error

|

AAA unable to handle accounting requests due to insufficient processor memory and could be trashing the queued accounting records

|

Dropping the accounting request as there is no enough processor memory. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_UNKNOWN_REASON_TRASH

|

3-Error

|

AAA unable to handle accounting requests reason unknown and could be trashing the queued accounting records

|

Dropping the accounting request reason unknown. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_UNKNOWN_REASON_TRASH

|

3-Error

|

AAA unable to handle accounting requests reason unknown and could be trashing the queued accounting records

|

Dropping the accounting request reason unknown. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_UNKNOWN_REASON_TRASH

|

3-Error

|

AAA unable to handle accounting requests reason unknown and could be trashing the queued accounting records

|

Dropping the accounting request reason unknown. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ACCT_UNKNOWN_REASON_TRASH

|

3-Error

|

AAA unable to handle accounting requests reason unknown and could be trashing the queued accounting records

|

Dropping the accounting request reason unknown. Hence all queued accounting requests shall be trashed

|

aaa

|

LOG_STD_ACTION

|

AAA-3-ATTRFORMATERR

|

3-Error

|

Attribute with unknown format [dec]

|

An attribute was found with an invalid format.

|

aaa

|

"Attribute with unknown format in definition. Enable AAA " "debug and try to replicate the steps to get the message. " "If the meassage appears again Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-ATTRFORMATERR

|

3-Error

|

Attribute with unknown format [dec]

|

An attribute was found with an invalid format.

|

aaa

|

"Attribute with unknown format in definition. Enable AAA " "debug and try to replicate the steps to get the message. " "If the meassage appears again Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-ATTRFORMATERR

|

3-Error

|

Attribute with unknown format [dec]

|

An attribute was found with an invalid format.

|

aaa

|

"Attribute with unknown format in definition. Enable AAA " "debug and try to replicate the steps to get the message. " "If the meassage appears again Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-ATTRFORMATERR

|

3-Error

|

Attribute with unknown format [dec]

|

An attribute was found with an invalid format.

|

aaa

|

"Attribute with unknown format in definition. Enable AAA " "debug and try to replicate the steps to get the message. " "If the meassage appears again Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-AUTH_LOW_IOMEM

|

3-Error

|

RADIUS process is unable to handle the requests due to insufficient I/O memory

|

RADIUS process unable to handle request due to insufficient IO memory. Hence returning failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-AUTH_LOW_IOMEM

|

3-Error

|

RADIUS process is unable to handle the requests due to insufficient I/O memory

|

RADIUS process unable to handle request due to insufficient IO memory. Hence returning failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-AUTH_LOW_IOMEM

|

3-Error

|

RADIUS process is unable to handle the requests due to insufficient I/O memory

|

RADIUS process unable to handle request due to insufficient IO memory. Hence returning failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-AUTH_LOW_IOMEM

|

3-Error

|

RADIUS process is unable to handle the requests due to insufficient I/O memory

|

RADIUS process unable to handle request due to insufficient IO memory. Hence returning failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-AUTHORMLISTUNDEF

|

3-Error

|

Authorization method list '[chars]' is not defined. Please define it.

|

A given method list was listed in a command without defining it first. The method list should be defined before use.

|

aaa

|

"Define the method list before using it."

|

AAA-3-AUTHORMLISTUNDEF

|

3-Error

|

Authorization method list '[chars]' is not defined. Please define it.

|

A given method list was listed in a command without defining it first. The method list should be defined before use.

|

aaa

|

"Define the method list before using it."

|

AAA-3-AUTHORMLISTUNDEF

|

3-Error

|

Authorization method list '[chars]' is not defined. Please define it.

|

A given method list was listed in a command without defining it first. The method list should be defined before use.

|

aaa

|

"Define the method list before using it."

|

AAA-3-AUTHORMLISTUNDEF

|

3-Error

|

Authorization method list '[chars]' is not defined. Please define it.

|

A given method list was listed in a command without defining it first. The method list should be defined before use.

|

aaa

|

"Define the method list before using it."

|

AAA-3-BADCURSOR

|

3-Error

|

invalid cursor index [dec] max [dec] service [chars] protocol [chars]

|

A AAA client has provided an invalid attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADCURSOR

|

3-Error

|

invalid cursor index [dec] max [dec] service [chars] protocol [chars]

|

A AAA client has provided an invalid attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADCURSOR

|

3-Error

|

invalid cursor index [dec] max [dec] service [chars] protocol [chars]

|

A AAA client has provided an invalid attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADCURSOR

|

3-Error

|

invalid cursor index [dec] max [dec] service [chars] protocol [chars]

|

A AAA client has provided an invalid attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADLIST

|

3-Error

|

invalid list AAA ID [dec]

|

A AAA client has provided an invalid attribute list to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADLIST

|

3-Error

|

invalid list AAA ID [dec]

|

A AAA client has provided an invalid attribute list to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADLIST

|

3-Error

|

invalid list AAA ID [dec]

|

A AAA client has provided an invalid attribute list to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADLIST

|

3-Error

|

invalid list AAA ID [dec]

|

A AAA client has provided an invalid attribute list to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMAGIC

|

3-Error

|

Data structure failed magic number sanity check

|

A corrupted data structure has been found which was stored internally.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMAGIC

|

3-Error

|

Data structure failed magic number sanity check

|

A corrupted data structure has been found which was stored internally.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMAGIC

|

3-Error

|

Data structure failed magic number sanity check

|

A corrupted data structure has been found which was stored internally.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMAGIC

|

3-Error

|

Data structure failed magic number sanity check

|

A corrupted data structure has been found which was stored internally.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHOD

|

3-Error

|

Cannot process [chars] method [dec]

|

A method list function encountered a method list that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHOD

|

3-Error

|

Cannot process [chars] method [dec]

|

A method list function encountered a method list that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHOD

|

3-Error

|

Cannot process [chars] method [dec]

|

A method list function encountered a method list that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHOD

|

3-Error

|

Cannot process [chars] method [dec]

|

A method list function encountered a method list that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHODERROR

|

3-Error

|

Cannot process [chars] method [chars]

|

A method list function encountered a method type that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHODERROR

|

3-Error

|

Cannot process [chars] method [chars]

|

A method list function encountered a method type that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHODERROR

|

3-Error

|

Cannot process [chars] method [chars]

|

A method list function encountered a method type that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADMETHODERROR

|

3-Error

|

Cannot process [chars] method [chars]

|

A method list function encountered a method type that was unknown or could not be handled.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-BADSERVERTYPEERROR

|

3-Error

|

Cannot process [chars] server type [chars]

|

A method list function encountered a server type that was unknown or could not be handled. This may be due to a server misconfiguration.

|

aaa

|

"Research the cause of the misconfiguration and " "attempt to correct it otherwise take the following " "action. "LOG_STD_ACTION

|

AAA-3-BADSERVERTYPEERROR

|

3-Error

|

Cannot process [chars] server type [chars]

|

A method list function encountered a server type that was unknown or could not be handled. This may be due to a server misconfiguration.

|

aaa

|

"Research the cause of the misconfiguration and " "attempt to correct it otherwise take the following " "action. "LOG_STD_ACTION

|

AAA-3-BADSERVERTYPEERROR

|

3-Error

|

Cannot process [chars] server type [chars]

|

A method list function encountered a server type that was unknown or could not be handled. This may be due to a server misconfiguration.

|

aaa

|

"Research the cause of the misconfiguration and " "attempt to correct it otherwise take the following " "action. "LOG_STD_ACTION

|

AAA-3-BADSERVERTYPEERROR

|

3-Error

|

Cannot process [chars] server type [chars]

|

A method list function encountered a server type that was unknown or could not be handled. This may be due to a server misconfiguration.

|

aaa

|

"Research the cause of the misconfiguration and " "attempt to correct it otherwise take the following " "action. "LOG_STD_ACTION

|

AAA-3-BUFFER_OVERFLOW

|

3-Error

|

Radius I/O buffer has overflowed

|

An unusually large number of RADIUS attributes has caused AAA to overflow its RADIUS I/O buffer.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-BUFFER_OVERFLOW

|

3-Error

|

Radius I/O buffer has overflowed

|

An unusually large number of RADIUS attributes has caused AAA to overflow its RADIUS I/O buffer.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-BUFFER_OVERFLOW

|

3-Error

|

Radius I/O buffer has overflowed

|

An unusually large number of RADIUS attributes has caused AAA to overflow its RADIUS I/O buffer.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-BUFFER_OVERFLOW

|

3-Error

|

Radius I/O buffer has overflowed

|

An unusually large number of RADIUS attributes has caused AAA to overflow its RADIUS I/O buffer.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-DROPACCTFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]

|

An attempt to send an accounting record to a server failed. This happens when device exhaust all its retries and retransmission. The cause for this be the servers may not be operational or the NAS is not configured properly.

|

aaa

|

"Check the server whether they are " "operational or not. Next check whether " "the device is configured properly. Refer to" "the server configuration section of the " "cisco IOS documentation. Finally check " "that the NAS can communicate with the server. " "If the problem persist Enter <CmdBold>show running-" "config<NoCmdBold> command contact your cisco technical " "support representative and provide all the information " "gathered to the representative."

|

AAA-3-DROPACCTFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]

|

An attempt to send an accounting record to a server failed. This happens when device exhaust all its retries and retransmission. The cause for this be the servers may not be operational or the NAS is not configured properly.

|

aaa

|

"Check the server whether they are " "operational or not. Next check whether " "the device is configured properly. Refer to" "the server configuration section of the " "cisco IOS documentation. Finally check " "that the NAS can communicate with the server. " "If the problem persist Enter <CmdBold>show running-" "config<NoCmdBold> command contact your cisco technical " "support representative and provide all the information " "gathered to the representative."

|

AAA-3-DROPACCTFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]

|

An attempt to send an accounting record to a server failed. This happens when device exhaust all its retries and retransmission. The cause for this be the servers may not be operational or the NAS is not configured properly.

|

aaa

|

"Check the server whether they are " "operational or not. Next check whether " "the device is configured properly. Refer to" "the server configuration section of the " "cisco IOS documentation. Finally check " "that the NAS can communicate with the server. " "If the problem persist Enter <CmdBold>show running-" "config<NoCmdBold> command contact your cisco technical " "support representative and provide all the information " "gathered to the representative."

|

AAA-3-DROPACCTFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]

|

An attempt to send an accounting record to a server failed. This happens when device exhaust all its retries and retransmission. The cause for this be the servers may not be operational or the NAS is not configured properly.

|

aaa

|

"Check the server whether they are " "operational or not. Next check whether " "the device is configured properly. Refer to" "the server configuration section of the " "cisco IOS documentation. Finally check " "that the NAS can communicate with the server. " "If the problem persist Enter <CmdBold>show running-" "config<NoCmdBold> command contact your cisco technical " "support representative and provide all the information " "gathered to the representative."

|

AAA-3-HA_INIT_FAILURE

|

3-Error

|

High availability initialization failure: [chars]

|

The AAA subsystem was unable to perform necessary high-availability related initialization. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem will be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INIT_FAILURE

|

3-Error

|

High availability initialization failure: [chars]

|

The AAA subsystem was unable to perform necessary high-availability related initialization. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem will be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INIT_FAILURE

|

3-Error

|

High availability initialization failure: [chars]

|

The AAA subsystem was unable to perform necessary high-availability related initialization. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem will be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INIT_FAILURE

|

3-Error

|

High availability initialization failure: [chars]

|

The AAA subsystem was unable to perform necessary high-availability related initialization. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem will be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INTERNAL_ERROR

|

3-Error

|

High availability internal error for unique id 0x%8x: [chars]

|

The AAA subsystem was suffered an internal error. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem may be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INTERNAL_ERROR

|

3-Error

|

High availability internal error for unique id 0x%8x: [chars]

|

The AAA subsystem was suffered an internal error. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem may be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INTERNAL_ERROR

|

3-Error

|

High availability internal error for unique id 0x%8x: [chars]

|

The AAA subsystem was suffered an internal error. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem may be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-HA_INTERNAL_ERROR

|

3-Error

|

High availability internal error for unique id 0x%8x: [chars]

|

The AAA subsystem was suffered an internal error. In the event of switchover to a standby device sessions depending on high availability capabilities in the AAA subsystem may be forced to renegotiate.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDPARM

|

3-Error

|

invalid parameter was used when accessing AAA function

|

A AAA client tried to use a AAA function with an invalid parameter.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDPARM

|

3-Error

|

invalid parameter was used when accessing AAA function

|

A AAA client tried to use a AAA function with an invalid parameter.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDPARM

|

3-Error

|

invalid parameter was used when accessing AAA function

|

A AAA client tried to use a AAA function with an invalid parameter.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-INVALIDPARM

|

3-Error

|

invalid parameter was used when accessing AAA function

|

A AAA client tried to use a AAA function with an invalid parameter.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-IPILLEGALMSG

|

3-Error

|

Invalid use of ip_pid[dec]

|

This error means a process sent an illegal message.

|

-

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-IPILLEGALMSG

|

3-Error

|

Invalid use of ip_pid[dec]

|

This error means a process sent an illegal message.

|

-

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-IPILLEGALMSG

|

3-Error

|

Invalid use of ip_pid[dec]

|

This error means a process sent an illegal message.

|

-

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-IPILLEGALMSG

|

3-Error

|

Invalid use of ip_pid[dec]

|

This error means a process sent an illegal message.

|

-

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-ISDNINTF

|

3-Error

|

[chars] [chars]: Can not apply configuration to ISDN channel:\n \[chars]\

|

Configuration can not be applied to individual ISDN channels.

|

aaa

|

"You need virtual-profiles and virtual-access " "interfaces to apply configuration to ISDN. " "Refer to the section on \"Configuring virtual " "profile by AAA Configuration\" in the Cisco IOS " "Dial Technologies Configuration Guide."

|

AAA-3-ISDNINTF

|

3-Error

|

[chars] [chars]: Can not apply configuration to ISDN channel:\n \[chars]\

|

Configuration can not be applied to individual ISDN channels.

|

aaa

|

"You need virtual-profiles and virtual-access " "interfaces to apply configuration to ISDN. " "Refer to the section on \"Configuring virtual " "profile by AAA Configuration\" in the Cisco IOS " "Dial Technologies Configuration Guide."

|

AAA-3-ISDNINTF

|

3-Error

|

[chars] [chars]: Can not apply configuration to ISDN channel:\n \[chars]\

|

Configuration can not be applied to individual ISDN channels.

|

aaa

|

"You need virtual-profiles and virtual-access " "interfaces to apply configuration to ISDN. " "Refer to the section on \"Configuring virtual " "profile by AAA Configuration\" in the Cisco IOS " "Dial Technologies Configuration Guide."

|

AAA-3-ISDNINTF

|

3-Error

|

[chars] [chars]: Can not apply configuration to ISDN channel:\n \[chars]\

|

Configuration can not be applied to individual ISDN channels.

|

aaa

|

"You need virtual-profiles and virtual-access " "interfaces to apply configuration to ISDN. " "Refer to the section on \"Configuring virtual " "profile by AAA Configuration\" in the Cisco IOS " "Dial Technologies Configuration Guide."

|

AAA-3-LOW_MEM

|

3-Error

|

[chars] process is unable to handle the incoming packet due to low memory

|

Please check the processor memory or IO memory. Most likely one is them has less available memory or worst case both may have insufficient memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-LOW_MEM

|

3-Error

|

[chars] process is unable to handle the incoming packet due to low memory

|

Please check the processor memory or IO memory. Most likely one is them has less available memory or worst case both may have insufficient memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-LOW_MEM

|

3-Error

|

[chars] process is unable to handle the incoming packet due to low memory

|

Please check the processor memory or IO memory. Most likely one is them has less available memory or worst case both may have insufficient memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-LOW_MEM

|

3-Error

|

[chars] process is unable to handle the incoming packet due to low memory

|

Please check the processor memory or IO memory. Most likely one is them has less available memory or worst case both may have insufficient memory.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-MLIST_INTERNAL_ERROR

|

3-Error

|

method list '[chars]': [chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-MLIST_INTERNAL_ERROR

|

3-Error

|

method list '[chars]': [chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-MLIST_INTERNAL_ERROR

|

3-Error

|

method list '[chars]': [chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-MLIST_INTERNAL_ERROR

|

3-Error

|

method list '[chars]': [chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-MLIST_TOO_MANY_METHODS

|

3-Error

|

method list '[chars]'

|

This is an internal software error. An AAA client attempted to add too many methods to a method list.

|

aaa

|

"This is an internal software error. Check bug tool-kit " "on Cisco web-site for the issue. If you didn't find one " "Collect the error message and report it to your " "technical support representative."

|

AAA-3-MLIST_TOO_MANY_METHODS

|

3-Error

|

method list '[chars]'

|

This is an internal software error. An AAA client attempted to add too many methods to a method list.

|

aaa

|

"This is an internal software error. Check bug tool-kit " "on Cisco web-site for the issue. If you didn't find one " "Collect the error message and report it to your " "technical support representative."

|

AAA-3-MLIST_TOO_MANY_METHODS

|

3-Error

|

method list '[chars]'

|

This is an internal software error. An AAA client attempted to add too many methods to a method list.

|

aaa

|

"This is an internal software error. Check bug tool-kit " "on Cisco web-site for the issue. If you didn't find one " "Collect the error message and report it to your " "technical support representative."

|

AAA-3-MLIST_TOO_MANY_METHODS

|

3-Error

|

method list '[chars]'

|

This is an internal software error. An AAA client attempted to add too many methods to a method list.

|

aaa

|

"This is an internal software error. Check bug tool-kit " "on Cisco web-site for the issue. If you didn't find one " "Collect the error message and report it to your " "technical support representative."

|

AAA-3-NOTABLE

|

3-Error

|

AAA ID [dec]

|

Resource failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NOTABLE

|

3-Error

|

AAA ID [dec]

|

Resource failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NOTABLE

|

3-Error

|

AAA ID [dec]

|

Resource failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NOTABLE

|

3-Error

|

AAA ID [dec]

|

Resource failure.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLCURSOR

|

3-Error

|

Null cursor

|

A AAA client has provided a nonexistent attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLCURSOR

|

3-Error

|

Null cursor

|

A AAA client has provided a nonexistent attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLCURSOR

|

3-Error

|

Null cursor

|

A AAA client has provided a nonexistent attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLCURSOR

|

3-Error

|

Null cursor

|

A AAA client has provided a nonexistent attribute cursor to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLVRF

|

3-Error

|

Null vrf entry

|

A NULL VRF entry found while comparing the AAA VRF attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLVRF

|

3-Error

|

Null vrf entry

|

A NULL VRF entry found while comparing the AAA VRF attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLVRF

|

3-Error

|

Null vrf entry

|

A NULL VRF entry found while comparing the AAA VRF attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-NULLVRF

|

3-Error

|

Null vrf entry

|

A NULL VRF entry found while comparing the AAA VRF attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-PARSEERR

|

3-Error

|

Error[dec] parser is unable to parse [chars] per-user command

|

All attempts to parse this per_user unconfigure command failed. The unconfigure command is called when an error occurs while configuring per-user commands to revert back. The unconfiguration may fail due to parser or AAA error.

|

parser and aaa

|

"The given unconfigure command was not executed. " "Switch on the debug peruser command and repeat " "the steps that caused the error. If you get the error " "Report it to your technical support representative."

|

AAA-3-PARSEERR

|

3-Error

|

Error[dec] parser is unable to parse [chars] per-user command

|

All attempts to parse this per_user unconfigure command failed. The unconfigure command is called when an error occurs while configuring per-user commands to revert back. The unconfiguration may fail due to parser or AAA error.

|

parser and aaa

|

"The given unconfigure command was not executed. " "Switch on the debug peruser command and repeat " "the steps that caused the error. If you get the error " "Report it to your technical support representative."

|

AAA-3-PARSEERR

|

3-Error

|

Error[dec] parser is unable to parse [chars] per-user command

|

All attempts to parse this per_user unconfigure command failed. The unconfigure command is called when an error occurs while configuring per-user commands to revert back. The unconfiguration may fail due to parser or AAA error.

|

parser and aaa

|

"The given unconfigure command was not executed. " "Switch on the debug peruser command and repeat " "the steps that caused the error. If you get the error " "Report it to your technical support representative."

|

AAA-3-PARSEERR

|

3-Error

|

Error[dec] parser is unable to parse [chars] per-user command

|

All attempts to parse this per_user unconfigure command failed. The unconfigure command is called when an error occurs while configuring per-user commands to revert back. The unconfiguration may fail due to parser or AAA error.

|

parser and aaa

|

"The given unconfigure command was not executed. " "Switch on the debug peruser command and repeat " "the steps that caused the error. If you get the error " "Report it to your technical support representative."

|

AAA-3-PASSWDRESTRICTERR

|

3-Error

|

AAA password restriction failed.- [chars]\n

|

The password/secret/key entered is not meeting the password restrictions configured

|

aaa

|

LOG_STD_ACTION

|

AAA-3-PASSWDRESTRICTERR

|

3-Error

|

AAA password restriction failed.- [chars]\n

|

The password/secret/key entered is not meeting the password restrictions configured

|

aaa

|

LOG_STD_ACTION

|

AAA-3-PASSWDRESTRICTERR

|

3-Error

|

AAA password restriction failed.- [chars]\n

|

The password/secret/key entered is not meeting the password restrictions configured

|

aaa

|

LOG_STD_ACTION

|

AAA-3-PASSWDRESTRICTERR

|

3-Error

|

AAA password restriction failed.- [chars]\n

|

The password/secret/key entered is not meeting the password restrictions configured

|

aaa

|

LOG_STD_ACTION

|

AAA-3-SERVER_INTERNAL_ERROR

|

3-Error

|

Server '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SERVER_INTERNAL_ERROR

|

3-Error

|

Server '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SERVER_INTERNAL_ERROR

|

3-Error

|

Server '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SERVER_INTERNAL_ERROR

|

3-Error

|

Server '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SG_DEADTIME_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

AAA-3-SG_DEADTIME_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

AAA-3-SG_DEADTIME_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

AAA-3-SG_DEADTIME_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find " "one Enter <CmdBold>Show tech-support<NoCmdBold> " "command collect all the information and error " "message and report it to your technical support " "representative."

|

AAA-3-SG_INTERNAL_ERROR

|

3-Error

|

server group '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug " "toolkit on Cisco website for the issue. If you " "didn't find one Enter <CmdBold>Show tech-support" "<NoCmdBold> command collect all the information " "and error message report it to your technical " "support representative."

|

AAA-3-SG_INTERNAL_ERROR

|

3-Error

|

server group '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug " "toolkit on Cisco website for the issue. If you " "didn't find one Enter <CmdBold>Show tech-support" "<NoCmdBold> command collect all the information " "and error message report it to your technical " "support representative."

|

AAA-3-SG_INTERNAL_ERROR

|

3-Error

|

server group '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug " "toolkit on Cisco website for the issue. If you " "didn't find one Enter <CmdBold>Show tech-support" "<NoCmdBold> command collect all the information " "and error message report it to your technical " "support representative."

|

AAA-3-SG_INTERNAL_ERROR

|

3-Error

|

server group '[chars]': [chars]

|

This is an internal software error in the AAA server group subsystem.

|

aaa

|

"This is an internal software error. Check bug " "toolkit on Cisco website for the issue. If you " "didn't find one Enter <CmdBold>Show tech-support" "<NoCmdBold> command collect all the information " "and error message report it to your technical " "support representative."

|

AAA-3-SG_TESTPROC_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SG_TESTPROC_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SG_TESTPROC_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SG_TESTPROC_FORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

"If this message recurs. Check bug toolkit " "on Cisco website for the issue. If you didn't find one " "Enter <CmdBold>Show tech-support<NoCmdBold> command " "Collect all the information and error message and report " "it to your technical support representative."

|

AAA-3-SORTFAIL

|

3-Error

|

[chars] :Peruser Could not sort the [chars] attributes

|

Sorting of the attributes received from AAA server failed.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-SORTFAIL

|

3-Error

|

[chars] :Peruser Could not sort the [chars] attributes

|

Sorting of the attributes received from AAA server failed.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-SORTFAIL

|

3-Error

|

[chars] :Peruser Could not sort the [chars] attributes

|

Sorting of the attributes received from AAA server failed.

|

aaa

|

LOG_STD_ACTION

|

AAA-3-SORTFAIL

|

3-Error

|

[chars] :Peruser Could not sort the [chars] attributes

|

Sorting of the attributes received from AAA server failed.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-LOCAL_USER_BLOCKED

|

5-Notice

|

User [chars] blocked for login till [chars]

|

User blocked since the number of authentication failures in the watch time exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-LOCAL_USER_BLOCKED

|

5-Notice

|

User [chars] blocked for login till [chars]

|

User blocked since the number of authentication failures in the watch time exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_LOCKED

|

5-Notice

|

User [chars] locked out on authentication failure

|

User locked out since the number of authentication failures exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_LOCKED

|

5-Notice

|

User [chars] locked out on authentication failure

|

User locked out since the number of authentication failures exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_LOCKED

|

5-Notice

|

User [chars] locked out on authentication failure

|

User locked out since the number of authentication failures exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_LOCKED

|

5-Notice

|

User [chars] locked out on authentication failure

|

User locked out since the number of authentication failures exceeded the configured threshold.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_RESET

|

5-Notice

|

User [chars] failed attempts reset by [chars]

|

User's number of failed authentication attempts so far has been reset to zero

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_RESET

|

5-Notice

|

User [chars] failed attempts reset by [chars]

|

User's number of failed authentication attempts so far has been reset to zero

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_RESET

|

5-Notice

|

User [chars] failed attempts reset by [chars]

|

User's number of failed authentication attempts so far has been reset to zero

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_RESET

|

5-Notice

|

User [chars] failed attempts reset by [chars]

|

User's number of failed authentication attempts so far has been reset to zero

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_UNLOCKED

|

5-Notice

|

User [chars] unlocked by [chars]

|

User unlocked by the system administrator. User is enabled to login to the system.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_UNLOCKED

|

5-Notice

|

User [chars] unlocked by [chars]

|

User unlocked by the system administrator. User is enabled to login to the system.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_UNLOCKED

|

5-Notice

|

User [chars] unlocked by [chars]

|

User unlocked by the system administrator. User is enabled to login to the system.

|

aaa

|

LOG_STD_ACTION

|

AAA-5-USER_UNLOCKED

|

5-Notice

|

User [chars] unlocked by [chars]

|

User unlocked by the system administrator. User is enabled to login to the system.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-ACCTSESSIDWRAP

|

6-Information

|

Accounting-Session-ID [dec] exceeded max value allowed

|

Accounting-Session-ID value exceeded max value allowed. Now it is wrapping.

|

aaa

|

"This is informational only not an error."

|

AAA-6-ACCTSESSIDWRAP

|

6-Information

|

Accounting-Session-ID [dec] exceeded max value allowed

|

Accounting-Session-ID value exceeded max value allowed. Now it is wrapping.

|

aaa

|

"This is informational only not an error."

|

AAA-6-ACCTSESSIDWRAP

|

6-Information

|

Accounting-Session-ID [dec] exceeded max value allowed

|

Accounting-Session-ID value exceeded max value allowed. Now it is wrapping.

|

aaa

|

"This is informational only not an error."

|

AAA-6-ACCTSESSIDWRAP

|

6-Information

|

Accounting-Session-ID [dec] exceeded max value allowed

|

Accounting-Session-ID value exceeded max value allowed. Now it is wrapping.

|

aaa

|

"This is informational only not an error."

|

AAA-6-BADHDL

|

6-Information

|

invalid hdl AAA ID [dec] hdl [hec] [chars]

|

A AAA client has provided an invalid attribute list handle to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-BADHDL

|

6-Information

|

invalid hdl AAA ID [dec] hdl [hec] [chars]

|

A AAA client has provided an invalid attribute list handle to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-BADHDL

|

6-Information

|

invalid hdl AAA ID [dec] hdl [hec] [chars]

|

A AAA client has provided an invalid attribute list handle to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-BADHDL

|

6-Information

|

invalid hdl AAA ID [dec] hdl [hec] [chars]

|

A AAA client has provided an invalid attribute list handle to AAA.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-INVALIDROUTE

|

6-Information

|

Syntax error in route statement: [chars]

|

Currently downloading route contains syntax error.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-INVALIDROUTE

|

6-Information

|

Syntax error in route statement: [chars]

|

Currently downloading route contains syntax error.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-INVALIDROUTE

|

6-Information

|

Syntax error in route statement: [chars]

|

Currently downloading route contains syntax error.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-INVALIDROUTE

|

6-Information

|

Syntax error in route statement: [chars]

|

Currently downloading route contains syntax error.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-SKIP_MOH_ATTRIBUTE

|

6-Information

|

Warning: Hardware idb is NULL. No Modem. MoH attribute can not be applied and it is Skipped for authorization.

|

\nTo handle Modem-on-Hold attribute we need connectivity with modems supporting V.92 modem standards. If there is no modem there wouldn't be any tty without which we cannot use MOH attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-SKIP_MOH_ATTRIBUTE

|

6-Information

|

Warning: Hardware idb is NULL. No Modem. MoH attribute can not be applied and it is Skipped for authorization.

|

\nTo handle Modem-on-Hold attribute we need connectivity with modems supporting V.92 modem standards. If there is no modem there wouldn't be any tty without which we cannot use MOH attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-SKIP_MOH_ATTRIBUTE

|

6-Information

|

Warning: Hardware idb is NULL. No Modem. MoH attribute can not be applied and it is Skipped for authorization.

|

\nTo handle Modem-on-Hold attribute we need connectivity with modems supporting V.92 modem standards. If there is no modem there wouldn't be any tty without which we cannot use MOH attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-SKIP_MOH_ATTRIBUTE

|

6-Information

|

Warning: Hardware idb is NULL. No Modem. MoH attribute can not be applied and it is Skipped for authorization.

|

\nTo handle Modem-on-Hold attribute we need connectivity with modems supporting V.92 modem standards. If there is no modem there wouldn't be any tty without which we cannot use MOH attributes.

|

aaa

|

LOG_STD_ACTION

|

AAA-6-USER_BLOCKED

|

6-Information

|

Enable view requires to be authenticated by non-none methods Please use the appropriate method with the login authentication

|

\nNone method authentication is not allowed in CLI

|

aaa

|

LOG_STD_ACTION

|

AAA-6-USER_BLOCKED

|

6-Information

|

Enable view requires to be authenticated by non-none methods Please use the appropriate method with the login authentication

|

\nNone method authentication is not allowed in CLI

|

aaa

|

LOG_STD_ACTION

|

AAA-6-USER_BLOCKED

|

6-Information

|

Enable view requires to be authenticated by non-none methods Please use the appropriate method with the login authentication

|

\nNone method authentication is not allowed in CLI

|

aaa

|

LOG_STD_ACTION

|

AAA-6-USER_BLOCKED

|

6-Information

|

Enable view requires to be authenticated by non-none methods Please use the appropriate method with the login authentication

|

\nNone method authentication is not allowed in CLI

|

aaa

|

LOG_STD_ACTION

|

AAA-6-USER_FAIL_VIEW_AAA

|

6-Information

|

User [chars] failed to enter view '[chars]'.

|

You have provided wrong User ID or Password for the requested view

|

aaa

|

"This message is for information only. No action" " is required."

|

AAA-6-USER_FAIL_VIEW_AAA

|

6-Information

|

User [chars] failed to enter view '[chars]'.

|

You have provided wrong User ID or Password for the requested view

|

aaa

|

"This message is for information only. No action" " is required."

|

AAA-6-USER_FAIL_VIEW_AAA

|

6-Information

|

User [chars] failed to enter view '[chars]'.

|

You have provided wrong User ID or Password for the requested view

|

aaa

|

"This message is for information only. No action" " is required."

|

AAA-6-USER_FAIL_VIEW_AAA

|

6-Information

|

User [chars] failed to enter view '[chars]'.

|

You have provided wrong User ID or Password for the requested view

|

aaa

|

"This message is for information only. No action" " is required."

|

AAAA-3-AAAFORKFAIL

|

3-Error

|

Failed to start AAA process. AAA requests may not be processed.

|

Failed to create the AAA process.

|

aaa

|

"Free up some memory."

|

AAAA-3-AAAFORKFAIL

|

3-Error

|

Failed to start AAA process. AAA requests may not be processed.

|

Failed to create the AAA process.

|

aaa

|

"Free up some memory."

|

AAAA-3-AAAFORKFAIL

|

3-Error

|

Failed to start AAA process. AAA requests may not be processed.

|

Failed to create the AAA process.

|

aaa

|

"Free up some memory."

|

AAAA-3-AAAFORKFAIL

|

3-Error

|

Failed to start AAA process. AAA requests may not be processed.

|

Failed to create the AAA process.

|

aaa

|

"Free up some memory."

|

AAAA-3-ACCTATTR

|

3-Error

|

last accounting attribute:

|

The data buffer overflowed while building the accounting packet.The accounting attribute that was being written to the buffer while the buffer overflow occured was logged.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTATTR

|

3-Error

|

last accounting attribute:

|

The data buffer overflowed while building the accounting packet.The accounting attribute that was being written to the buffer while the buffer overflow occured was logged.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTATTR

|

3-Error

|

last accounting attribute:

|

The data buffer overflowed while building the accounting packet.The accounting attribute that was being written to the buffer while the buffer overflow occured was logged.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTATTR

|

3-Error

|

last accounting attribute:

|

The data buffer overflowed while building the accounting packet.The accounting attribute that was being written to the buffer while the buffer overflow occured was logged.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTDUMP

|

3-Error

|

dump of accounting data:

|

The data buffer overflowed while building the accounting packet as the total length of the attributes exceed the buffer size. Last 128 bytes of buffer data is dumped.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTDUMP

|

3-Error

|

dump of accounting data:

|

The data buffer overflowed while building the accounting packet as the total length of the attributes exceed the buffer size. Last 128 bytes of buffer data is dumped.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTDUMP

|

3-Error

|

dump of accounting data:

|

The data buffer overflowed while building the accounting packet as the total length of the attributes exceed the buffer size. Last 128 bytes of buffer data is dumped.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTDUMP

|

3-Error

|

dump of accounting data:

|

The data buffer overflowed while building the accounting packet as the total length of the attributes exceed the buffer size. Last 128 bytes of buffer data is dumped.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs by" " using commands #debug aaa api#debug aaa attr#debug aaa accounting"

|

AAAA-3-ACCTFORKFAIL

|

3-Error

|

Failed to start accounting process. Accounting records may not be sent.

|

Failed to create the accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-ACCTFORKFAIL

|

3-Error

|

Failed to start accounting process. Accounting records may not be sent.

|

Failed to create the accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-ACCTFORKFAIL

|

3-Error

|

Failed to start accounting process. Accounting records may not be sent.

|

Failed to create the accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-ACCTFORKFAIL

|

3-Error

|

Failed to start accounting process. Accounting records may not be sent.

|

Failed to create the accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-BADARG

|

3-Error

|

%% AAA: bad argument %0#4x

|

We tried to NVGEN a non-existent AAA command.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADARG

|

3-Error

|

%% AAA: bad argument %0#4x

|

We tried to NVGEN a non-existent AAA command.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADARG

|

3-Error

|

%% AAA: bad argument %0#4x

|

We tried to NVGEN a non-existent AAA command.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADARG

|

3-Error

|

%% AAA: bad argument %0#4x

|

We tried to NVGEN a non-existent AAA command.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADAUTHENSTR

|

3-Error

|

Bad authentication data: [chars]

|

The data buffer overflowed while building the authentication packet as the total length of the attributes exceeded the buffer size.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs" " by using the commands #debug aaa api#debug aaa attr#debug aaa" " authentication"

|

AAAA-3-BADAUTHENSTR

|

3-Error

|

Bad authentication data: [chars]

|

The data buffer overflowed while building the authentication packet as the total length of the attributes exceeded the buffer size.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs" " by using the commands #debug aaa api#debug aaa attr#debug aaa" " authentication"

|

AAAA-3-BADAUTHENSTR

|

3-Error

|

Bad authentication data: [chars]

|

The data buffer overflowed while building the authentication packet as the total length of the attributes exceeded the buffer size.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs" " by using the commands #debug aaa api#debug aaa attr#debug aaa" " authentication"

|

AAAA-3-BADAUTHENSTR

|

3-Error

|

Bad authentication data: [chars]

|

The data buffer overflowed while building the authentication packet as the total length of the attributes exceeded the buffer size.

|

AAA

|

LOG_STD_ACTION"Collect the logs with these debugs" " by using the commands #debug aaa api#debug aaa attr#debug aaa" " authentication"

|

AAAA-3-BADCOMM

|

3-Error

|

Trying config command but should not be.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADCOMM

|

3-Error

|

Trying config command but should not be.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADCOMM

|

3-Error

|

Trying config command but should not be.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADCOMM

|

3-Error

|

Trying config command but should not be.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADLIST

|

3-Error

|

%% AAA: bad [chars] list [chars]

|

One of the AAA methods does not seem to have a list associated with it.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADLIST

|

3-Error

|

%% AAA: bad [chars] list [chars]

|

One of the AAA methods does not seem to have a list associated with it.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADLIST

|

3-Error

|

%% AAA: bad [chars] list [chars]

|

One of the AAA methods does not seem to have a list associated with it.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADLIST

|

3-Error

|

%% AAA: bad [chars] list [chars]

|

One of the AAA methods does not seem to have a list associated with it.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADREG

|

3-Error

|

Illegal registry call.

|

An internal software error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADREG

|

3-Error

|

Illegal registry call.

|

An internal software error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADREG

|

3-Error

|

Illegal registry call.

|

An internal software error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADREG

|

3-Error

|

Illegal registry call.

|

An internal software error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADSTATE

|

3-Error

|

\n%% AAA: Bad state for [chars] list name [dec]

|

A AAA method list is neither default nor named. This is bad.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADSTATE

|

3-Error

|

\n%% AAA: Bad state for [chars] list name [dec]

|

A AAA method list is neither default nor named. This is bad.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADSTATE

|

3-Error

|

\n%% AAA: Bad state for [chars] list name [dec]

|

A AAA method list is neither default nor named. This is bad.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADSTATE

|

3-Error

|

\n%% AAA: Bad state for [chars] list name [dec]

|

A AAA method list is neither default nor named. This is bad.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-BADSTR

|

3-Error

|

Bad accounting data: [chars]

|

During AAA accounting operations the internal database of accounting information for a user was found to be corrupt. In all cases this indicates an internal software error and that accounting information for a particular user session has been lost.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-BADSTR

|

3-Error

|

Bad accounting data: [chars]

|

During AAA accounting operations the internal database of accounting information for a user was found to be corrupt. In all cases this indicates an internal software error and that accounting information for a particular user session has been lost.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-BADSTR

|

3-Error

|

Bad accounting data: [chars]

|

During AAA accounting operations the internal database of accounting information for a user was found to be corrupt. In all cases this indicates an internal software error and that accounting information for a particular user session has been lost.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-BADSTR

|

3-Error

|

Bad accounting data: [chars]

|

During AAA accounting operations the internal database of accounting information for a user was found to be corrupt. In all cases this indicates an internal software error and that accounting information for a particular user session has been lost.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-DLRFORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-DLRFORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-DLRFORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-DLRFORKFAIL

|

3-Error

|

Failed to fork process for [chars].

|

Quite likely we ran out of memory. Other explanations are possible.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-DROPACCTFULLQ

|

3-Error

|

Accounting record dropped due to a full aaa accounting queue: [chars]-[chars] [chars] [chars]

|

An accounting record was dropped because there are too many accounting packets enqueued.

|

aaa

|

"Disable periodic accounting if it is on. The accounting queue may " "have grown to be large which is usually due to a non-responsive " "AAA server. Use 'show radius statistics' or 'show tacacs' to see " "if the number of timeouts is increasing or if the response delay is " "unusually high."

|

AAAA-3-DROPACCTFULLQ

|

3-Error

|

Accounting record dropped due to a full aaa accounting queue: [chars]-[chars] [chars] [chars]

|

An accounting record was dropped because there are too many accounting packets enqueued.

|

aaa

|

"Disable periodic accounting if it is on. The accounting queue may " "have grown to be large which is usually due to a non-responsive " "AAA server. Use 'show radius statistics' or 'show tacacs' to see " "if the number of timeouts is increasing or if the response delay is " "unusually high."

|

AAAA-3-DROPACCTFULLQ

|

3-Error

|

Accounting record dropped due to a full aaa accounting queue: [chars]-[chars] [chars] [chars]

|

An accounting record was dropped because there are too many accounting packets enqueued.

|

aaa

|

"Disable periodic accounting if it is on. The accounting queue may " "have grown to be large which is usually due to a non-responsive " "AAA server. Use 'show radius statistics' or 'show tacacs' to see " "if the number of timeouts is increasing or if the response delay is " "unusually high."

|

AAAA-3-DROPACCTFULLQ

|

3-Error

|

Accounting record dropped due to a full aaa accounting queue: [chars]-[chars] [chars] [chars]

|

An accounting record was dropped because there are too many accounting packets enqueued.

|

aaa

|

"Disable periodic accounting if it is on. The accounting queue may " "have grown to be large which is usually due to a non-responsive " "AAA server. Use 'show radius statistics' or 'show tacacs' to see " "if the number of timeouts is increasing or if the response delay is " "unusually high."

|

AAAA-3-DROPACCTLOWMEM

|

3-Error

|

Accounting record dropped due to low memory: [chars]-[chars] [chars] [chars]

|

An accounting record dropped due to low memory.

|

aaa

|

"Disable periodic accounting if it is on. Try to reduce the load " "on the router."

|

AAAA-3-DROPACCTLOWMEM

|

3-Error

|

Accounting record dropped due to low memory: [chars]-[chars] [chars] [chars]

|

An accounting record dropped due to low memory.

|

aaa

|

"Disable periodic accounting if it is on. Try to reduce the load " "on the router."

|

AAAA-3-DROPACCTLOWMEM

|

3-Error

|

Accounting record dropped due to low memory: [chars]-[chars] [chars] [chars]

|

An accounting record dropped due to low memory.

|

aaa

|

"Disable periodic accounting if it is on. Try to reduce the load " "on the router."

|

AAAA-3-DROPACCTLOWMEM

|

3-Error

|

Accounting record dropped due to low memory: [chars]-[chars] [chars] [chars]

|

An accounting record dropped due to low memory.

|

aaa

|

"Disable periodic accounting if it is on. Try to reduce the load " "on the router."

|

AAAA-3-DROPACCTQUEUEEXCEEDED

|

3-Error

|

accounting record dropped output record queue full: [chars]-[chars] [chars] [chars]\n\

|

An accounting record was dropped. The record could not be enqueued because the number of records in the output queue has exceeded the system limit.

|

aaa

|

"Disable periodic accounting if it is on. " "<CmdBold>[no] aaa accounting update newinfo " "periodic <interval><NoCmdBold>"

|

AAAA-3-DROPACCTQUEUEEXCEEDED

|

3-Error

|

accounting record dropped output record queue full: [chars]-[chars] [chars] [chars]\n\

|

An accounting record was dropped. The record could not be enqueued because the number of records in the output queue has exceeded the system limit.

|

aaa

|

"Disable periodic accounting if it is on. " "<CmdBold>[no] aaa accounting update newinfo " "periodic <interval><NoCmdBold>"

|

AAAA-3-DROPACCTQUEUEEXCEEDED

|

3-Error

|

accounting record dropped output record queue full: [chars]-[chars] [chars] [chars]\n\

|

An accounting record was dropped. The record could not be enqueued because the number of records in the output queue has exceeded the system limit.

|

aaa

|

"Disable periodic accounting if it is on. " "<CmdBold>[no] aaa accounting update newinfo " "periodic <interval><NoCmdBold>"

|

AAAA-3-DROPACCTQUEUEEXCEEDED

|

3-Error

|

accounting record dropped output record queue full: [chars]-[chars] [chars] [chars]\n\

|

An accounting record was dropped. The record could not be enqueued because the number of records in the output queue has exceeded the system limit.

|

aaa

|

"Disable periodic accounting if it is on. " "<CmdBold>[no] aaa accounting update newinfo " "periodic <interval><NoCmdBold>"

|

AAAA-3-DROPACCTSNDFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]-[chars] [chars] [chars]

|

An attempt to send an accounting record to a server failed.

|

aaa

|

"Check that the server TACACS+ or RADIUS is operational. Next "

|

AAAA-3-DROPACCTSNDFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]-[chars] [chars] [chars]

|

An attempt to send an accounting record to a server failed.

|

aaa

|

"Check that the server TACACS+ or RADIUS is operational. Next "

|

AAAA-3-DROPACCTSNDFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]-[chars] [chars] [chars]

|

An attempt to send an accounting record to a server failed.

|

aaa

|

"Check that the server TACACS+ or RADIUS is operational. Next "

|

AAAA-3-DROPACCTSNDFAIL

|

3-Error

|

Accounting record dropped send to server failed: [chars]-[chars] [chars] [chars]

|

An attempt to send an accounting record to a server failed.

|

aaa

|

"Check that the server TACACS+ or RADIUS is operational. Next "

|

AAAA-3-ILLEGALNAME

|

3-Error

|

Illegal [chars] [chars] name \[chars]\ rejected

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-3-ILLEGALNAME

|

3-Error

|

Illegal [chars] [chars] name \[chars]\ rejected

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-3-ILLEGALNAME

|

3-Error

|

Illegal [chars] [chars] name \[chars]\ rejected

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-3-ILLEGALNAME

|

3-Error

|

Illegal [chars] [chars] name \[chars]\ rejected

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-3-ILLSGNAME

|

3-Error

|

Illegal server-group name [chars] type [chars].

|

The given server-group name is a name that could conflict with internally chosen lists.

|

aaa

|

"Please pick a different server-group name."

|

AAAA-3-ILLSGNAME

|

3-Error

|

Illegal server-group name [chars] type [chars].

|

The given server-group name is a name that could conflict with internally chosen lists.

|

aaa

|

"Please pick a different server-group name."

|

AAAA-3-ILLSGNAME

|

3-Error

|

Illegal server-group name [chars] type [chars].

|

The given server-group name is a name that could conflict with internally chosen lists.

|

aaa

|

"Please pick a different server-group name."

|

AAAA-3-ILLSGNAME

|

3-Error

|

Illegal server-group name [chars] type [chars].

|

The given server-group name is a name that could conflict with internally chosen lists.

|

aaa

|

"Please pick a different server-group name."

|

AAAA-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDATTRLIST

|

3-Error

|

aaa attribute list CLI is not valid when configuring in sub-mode.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDLIST

|

3-Error

|

%% AAA: invalid [chars] list [dec].

|

One of the AAA methods lists has inconsistent settings

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDLIST

|

3-Error

|

%% AAA: invalid [chars] list [dec].

|

One of the AAA methods lists has inconsistent settings

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDLIST

|

3-Error

|

%% AAA: invalid [chars] list [dec].

|

One of the AAA methods lists has inconsistent settings

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVALIDLIST

|

3-Error

|

%% AAA: invalid [chars] list [dec].

|

One of the AAA methods lists has inconsistent settings

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVSTATE

|

3-Error

|

[chars] AUTHOR/[chars]: Internal state is invalid: astruct 0x[hec] ustruct 0x[hec]

|

One of the two mentioned data-structures is not set but is needed here. This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVSTATE

|

3-Error

|

[chars] AUTHOR/[chars]: Internal state is invalid: astruct 0x[hec] ustruct 0x[hec]

|

One of the two mentioned data-structures is not set but is needed here. This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVSTATE

|

3-Error

|

[chars] AUTHOR/[chars]: Internal state is invalid: astruct 0x[hec] ustruct 0x[hec]

|

One of the two mentioned data-structures is not set but is needed here. This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-INVSTATE

|

3-Error

|

[chars] AUTHOR/[chars]: Internal state is invalid: astruct 0x[hec] ustruct 0x[hec]

|

One of the two mentioned data-structures is not set but is needed here. This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-LISTCREATE

|

3-Error

|

The list [dec] for [chars] is NULL. This should never be.

|

One of the method-lists created at startup wasn't created. This may cause a reload

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-LISTCREATE

|

3-Error

|

The list [dec] for [chars] is NULL. This should never be.

|

One of the method-lists created at startup wasn't created. This may cause a reload

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-LISTCREATE

|

3-Error

|

The list [dec] for [chars] is NULL. This should never be.

|

One of the method-lists created at startup wasn't created. This may cause a reload

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-LISTCREATE

|

3-Error

|

The list [dec] for [chars] is NULL. This should never be.

|

One of the method-lists created at startup wasn't created. This may cause a reload

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-MKTIMERFAIL

|

3-Error

|

Failed to create periodic accounting timer for user [chars]. This user may not generate periodic accounting records.

|

Failed to malloc a timer struct for periodic accounting.

|

aaa

|

"Free up some memory and have user re-authenticate."

|

AAAA-3-MKTIMERFAIL

|

3-Error

|

Failed to create periodic accounting timer for user [chars]. This user may not generate periodic accounting records.

|

Failed to malloc a timer struct for periodic accounting.

|

aaa

|

"Free up some memory and have user re-authenticate."

|

AAAA-3-MKTIMERFAIL

|

3-Error

|

Failed to create periodic accounting timer for user [chars]. This user may not generate periodic accounting records.

|

Failed to malloc a timer struct for periodic accounting.

|

aaa

|

"Free up some memory and have user re-authenticate."

|

AAAA-3-MKTIMERFAIL

|

3-Error

|

Failed to create periodic accounting timer for user [chars]. This user may not generate periodic accounting records.

|

Failed to malloc a timer struct for periodic accounting.

|

aaa

|

"Free up some memory and have user re-authenticate."

|

AAAA-3-MKTIMERINVALID

|

3-Error

|

Invalid request to create periodic accounting timer for user [chars]. Timer already exists.

|

Invalid client usuage of timer struct for periodic accounting.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-MKTIMERINVALID

|

3-Error

|

Invalid request to create periodic accounting timer for user [chars]. Timer already exists.

|

Invalid client usuage of timer struct for periodic accounting.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-MKTIMERINVALID

|

3-Error

|

Invalid request to create periodic accounting timer for user [chars]. Timer already exists.

|

Invalid client usuage of timer struct for periodic accounting.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-MKTIMERINVALID

|

3-Error

|

Invalid request to create periodic accounting timer for user [chars]. Timer already exists.

|

Invalid client usuage of timer struct for periodic accounting.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NOADMINPROC

|

3-Error

|

[chars]

|

Administrative process has been enabled but somehow could not run

|

-

|

-

|

AAAA-3-NOADMINPROC

|

3-Error

|

[chars]

|

Administrative process has been enabled but somehow could not run

|

-

|

-

|

AAAA-3-NOADMINPROC

|

3-Error

|

[chars]

|

Administrative process has been enabled but somehow could not run

|

-

|

-

|

AAAA-3-NOADMINPROC

|

3-Error

|

[chars]

|

Administrative process has been enabled but somehow could not run

|

-

|

-

|

AAAA-3-NOFREELISTS

|

3-Error

|

%% AAA: No free [chars] lists for \[chars]\

|

You have reached the maximum number of possible authentication lists for this method.

|

aaa

|

LOG_STD_RECUR_ACTION

|

AAAA-3-NOFREELISTS

|

3-Error

|

%% AAA: No free [chars] lists for \[chars]\

|

You have reached the maximum number of possible authentication lists for this method.

|

aaa

|

LOG_STD_RECUR_ACTION

|

AAAA-3-NOFREELISTS

|

3-Error

|

%% AAA: No free [chars] lists for \[chars]\

|

You have reached the maximum number of possible authentication lists for this method.

|

aaa

|

LOG_STD_RECUR_ACTION

|

AAAA-3-NOFREELISTS

|

3-Error

|

%% AAA: No free [chars] lists for \[chars]\

|

You have reached the maximum number of possible authentication lists for this method.

|

aaa

|

LOG_STD_RECUR_ACTION

|

AAAA-3-NOLIST

|

3-Error

|

[chars]: no method list-name.

|

An internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOLIST

|

3-Error

|

[chars]: no method list-name.

|

An internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOLIST

|

3-Error

|

[chars]: no method list-name.

|

An internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOLIST

|

3-Error

|

[chars]: no method list-name.

|

An internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOREG

|

3-Error

|

[chars] method [dec] has no registry!

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOREG

|

3-Error

|

[chars] method [dec] has no registry!

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOREG

|

3-Error

|

[chars] method [dec] has no registry!

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOREG

|

3-Error

|

[chars] method [dec] has no registry!

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSERV

|

3-Error

|

No name for servergroup in method [chars]

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSERV

|

3-Error

|

No name for servergroup in method [chars]

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSERV

|

3-Error

|

No name for servergroup in method [chars]

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSERV

|

3-Error

|

No name for servergroup in method [chars]

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSG

|

3-Error

|

No server-group passed through parser.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSG

|

3-Error

|

No server-group passed through parser.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSG

|

3-Error

|

No server-group passed through parser.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NOSG

|

3-Error

|

No server-group passed through parser.

|

An internal error has occurred

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-NULPORT

|

3-Error

|

Could not establish port information

|

This message indicates an internal software error. AAA could not determine a valid port string based on the information provided to it via a client.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULPORT

|

3-Error

|

Could not establish port information

|

This message indicates an internal software error. AAA could not determine a valid port string based on the information provided to it via a client.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULPORT

|

3-Error

|

Could not establish port information

|

This message indicates an internal software error. AAA could not determine a valid port string based on the information provided to it via a client.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULPORT

|

3-Error

|

Could not establish port information

|

This message indicates an internal software error. AAA could not determine a valid port string based on the information provided to it via a client.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULUSR

|

3-Error

|

accounting for null user

|

This message indicates an internal software error. During shutdown of a line or interface the system tried to send accounting information via AAA but could not find the user to which the accounting information belonged. The most likely reason for this error is trying to do accounting twice for the same event. This error message can occur without any loss of accounting information.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULUSR

|

3-Error

|

accounting for null user

|

This message indicates an internal software error. During shutdown of a line or interface the system tried to send accounting information via AAA but could not find the user to which the accounting information belonged. The most likely reason for this error is trying to do accounting twice for the same event. This error message can occur without any loss of accounting information.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULUSR

|

3-Error

|

accounting for null user

|

This message indicates an internal software error. During shutdown of a line or interface the system tried to send accounting information via AAA but could not find the user to which the accounting information belonged. The most likely reason for this error is trying to do accounting twice for the same event. This error message can occur without any loss of accounting information.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-NULUSR

|

3-Error

|

accounting for null user

|

This message indicates an internal software error. During shutdown of a line or interface the system tried to send accounting information via AAA but could not find the user to which the accounting information belonged. The most likely reason for this error is trying to do accounting twice for the same event. This error message can occur without any loss of accounting information.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-OVERWRITE

|

3-Error

|

Overwrote internal buffer space [chars]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-OVERWRITE

|

3-Error

|

Overwrote internal buffer space [chars]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-OVERWRITE

|

3-Error

|

Overwrote internal buffer space [chars]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-OVERWRITE

|

3-Error

|

Overwrote internal buffer space [chars]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-PERIODICFORKFAIL

|

3-Error

|

Failed to start periodic accounting process. Periodic accounting records may not be sent.

|

Failed to create the periodic accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-PERIODICFORKFAIL

|

3-Error

|

Failed to start periodic accounting process. Periodic accounting records may not be sent.

|

Failed to create the periodic accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-PERIODICFORKFAIL

|

3-Error

|

Failed to start periodic accounting process. Periodic accounting records may not be sent.

|

Failed to create the periodic accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-PERIODICFORKFAIL

|

3-Error

|

Failed to start periodic accounting process. Periodic accounting records may not be sent.

|

Failed to create the periodic accounting process.

|

aaa

|

"Free up some memory."

|

AAAA-3-PERNOTIMER

|

3-Error

|

AAA/ACCT/TIMER: Periodic update but no timer.

|

We are trying to free a timer and the method is PERIODIC but no timer seems to exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-PERNOTIMER

|

3-Error

|

AAA/ACCT/TIMER: Periodic update but no timer.

|

We are trying to free a timer and the method is PERIODIC but no timer seems to exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-PERNOTIMER

|

3-Error

|

AAA/ACCT/TIMER: Periodic update but no timer.

|

We are trying to free a timer and the method is PERIODIC but no timer seems to exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-PERNOTIMER

|

3-Error

|

AAA/ACCT/TIMER: Periodic update but no timer.

|

We are trying to free a timer and the method is PERIODIC but no timer seems to exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-RELOGIN

|

3-Error

|

sanity check in re-login [chars] to [chars]

|

A software or hardware error occurred.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-RELOGIN

|

3-Error

|

sanity check in re-login [chars] to [chars]

|

A software or hardware error occurred.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-RELOGIN

|

3-Error

|

sanity check in re-login [chars] to [chars]

|

A software or hardware error occurred.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-RELOGIN

|

3-Error

|

sanity check in re-login [chars] to [chars]

|

A software or hardware error occurred.

|

aaa

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AAAA-3-SGDUPFREE

|

3-Error

|

Duplicate free of server group 0x[hec]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-SGDUPFREE

|

3-Error

|

Duplicate free of server group 0x[hec]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-SGDUPFREE

|

3-Error

|

Duplicate free of server group 0x[hec]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-SGDUPFREE

|

3-Error

|

Duplicate free of server group 0x[hec]

|

This is an internal software error.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-STRCREATE

|

3-Error

|

str_create overwrote its internal buffer.

|

An internal buffer used to assemble a string was exceeded thus possibly corrupting other memory.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-STRCREATE

|

3-Error

|

str_create overwrote its internal buffer.

|

An internal buffer used to assemble a string was exceeded thus possibly corrupting other memory.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-STRCREATE

|

3-Error

|

str_create overwrote its internal buffer.

|

An internal buffer used to assemble a string was exceeded thus possibly corrupting other memory.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-STRCREATE

|

3-Error

|

str_create overwrote its internal buffer.

|

An internal buffer used to assemble a string was exceeded thus possibly corrupting other memory.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-SUBTYPE

|

3-Error

|

Bad Subtype [dec] for \[chars]\ [dec]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-SUBTYPE

|

3-Error

|

Bad Subtype [dec] for \[chars]\ [dec]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-SUBTYPE

|

3-Error

|

Bad Subtype [dec] for \[chars]\ [dec]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-SUBTYPE

|

3-Error

|

Bad Subtype [dec] for \[chars]\ [dec]

|

An internal software error.

|

aaa

|

"Report to tac@cisco.com."

|

AAAA-3-TIMERNOPER

|

3-Error

|

AAA/ACCT/TIMER: No periodic update but timer set.

|

We are trying to free a timer but the update method is not PERIODIC and so no timer should exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-TIMERNOPER

|

3-Error

|

AAA/ACCT/TIMER: No periodic update but timer set.

|

We are trying to free a timer but the update method is not PERIODIC and so no timer should exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-TIMERNOPER

|

3-Error

|

AAA/ACCT/TIMER: No periodic update but timer set.

|

We are trying to free a timer but the update method is not PERIODIC and so no timer should exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-3-TIMERNOPER

|

3-Error

|

AAA/ACCT/TIMER: No periodic update but timer set.

|

We are trying to free a timer but the update method is not PERIODIC and so no timer should exist.

|

aaa

|

LOG_STD_ACTION

|

AAAA-4-BADMETHNAME

|

4-Warning

|

Bad [chars] method-list name \[chars]\ this is only a warning

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-4-BADMETHNAME

|

4-Warning

|

Bad [chars] method-list name \[chars]\ this is only a warning

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-4-BADMETHNAME

|

4-Warning

|

Bad [chars] method-list name \[chars]\ this is only a warning

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-4-BADMETHNAME

|

4-Warning

|

Bad [chars] method-list name \[chars]\ please choose another name

|

A method-list name should not be the same as a method name. Please choose a different name for the method list.

|

aaa

|

"Pick a different method-list name that is not also a method-name."

|

AAAA-4-BADSGNAME

|

4-Warning

|

Bad server-group name [chars] type [chars].

|

The given server-group name either doesn't exist or the given type does not match the defined server-group.

|

aaa

|

"Verify that the group exists and has the same " "type."

|

AAAA-4-BADSGNAME

|

4-Warning

|

Bad server-group name [chars] type [chars].

|

The given server-group name either doesn't exist or the given type does not match the defined server-group.

|

aaa

|

"Verify that the group exists and has the same " "type."

|

AAAA-4-BADSGNAME

|

4-Warning

|

Bad server-group name [chars] type [chars].

|

The given server-group name either doesn't exist or the given type does not match the defined server-group.

|

aaa

|

"Verify that the group exists and has the same " "type."

|

AAAA-4-BADSGNAME

|

4-Warning

|

Bad server-group name [chars] type [chars].

|

The given server-group name either doesn't exist or the given type does not match the defined server-group.

|

aaa

|

"Verify that the group exists and has the same " "type."

|

AAAA-4-BADSGTYPE

|

4-Warning

|

Server-group [chars] is not of type [chars].

|

The given server-group name does not match the specified type

|

aaa

|

"Verify that the group exists and has " "the same type."

|

AAAA-4-BADSGTYPE

|

4-Warning

|

Server-group [chars] is not of type [chars].

|

The given server-group name does not match the specified type

|

aaa

|

"Verify that the group exists and has " "the same type."

|

AAAA-4-BADSGTYPE

|

4-Warning

|

Server-group [chars] is not of type [chars].

|

The given server-group name does not match the specified type

|

aaa

|

"Verify that the group exists and has " "the same type."

|

AAAA-4-BADSGTYPE

|

4-Warning

|

Server-group [chars] is not of type [chars].

|

The given server-group name does not match the specified type

|

aaa

|

"Verify that the group exists and has " "the same type."

|

AAAA-4-CLI_DEPRECATED

|

4-Warning

|

[chars]

|

CLI deprecated. New CLI to be used

|

aaa

|

LOG_STD_ACTION

|

AAAA-4-CLI_DEPRECATED

|

4-Warning

|

[chars]

|

CLI deprecated. New CLI to be used

|

aaa

|

LOG_STD_ACTION

|

AAAA-4-CLI_DEPRECATED

|

4-Warning

|

[chars]

|

CLI deprecated. New CLI to be used

|

aaa

|

LOG_STD_ACTION

|

AAAA-4-CLI_DEPRECATED

|

4-Warning

|

[chars]

|

CLI deprecated. New CLI to be used

|

aaa

|

LOG_STD_ACTION

|

AAAA-4-DNISGPUNDEF

|

4-Warning

|

Warning: DNIS group [chars] is not defined.

|

The DNIS group was used without defining it first. It should be defined before use.

|

aaa

|

"Define the DNIS group before using it."

|

AAAA-4-DNISGPUNDEF

|

4-Warning

|

Warning: DNIS group [chars] is not defined.

|

The DNIS group was used without defining it first. It should be defined before use.

|

aaa

|

"Define the DNIS group before using it."

|

AAAA-4-DNISGPUNDEF

|

4-Warning

|

Warning: DNIS group [chars] is not defined.

|

The DNIS group was used without defining it first. It should be defined before use.

|

aaa

|

"Define the DNIS group before using it."

|

AAAA-4-DNISGPUNDEF

|

4-Warning

|

Warning: DNIS group [chars] is not defined.

|

The DNIS group was used without defining it first. It should be defined before use.

|

aaa

|

"Define the DNIS group before using it."

|

AAAA-4-NOCACHEPROC

|

4-Warning

|

The aaa cache process is not created. Please configure aaa cache profile first

|

Cache was listed in a method-list without defining it first. Cache profile should be defined before use.

|

aaa

|

"Define the cache profile before using it."

|

AAAA-4-NOCACHEPROC

|

4-Warning

|

The aaa cache process is not created. Please configure aaa cache profile first

|

Cache was listed in a method-list without defining it first. Cache profile should be defined before use.

|

aaa

|

"Define the cache profile before using it."

|

AAAA-4-NOCACHEPROC

|

4-Warning

|

The aaa cache process is not created. Please configure aaa cache profile first

|

Cache was listed in a method-list without defining it first. Cache profile should be defined before use.

|

aaa

|

"Define the cache profile before using it."

|

AAAA-4-NOCACHEPROC

|

4-Warning

|

The aaa cache process is not created. Please configure aaa cache profile first

|

Cache was listed in a method-list without defining it first. Cache profile should be defined before use.

|

aaa

|

"Define the cache profile before using it."

|

AAAA-4-NOSERVER

|

4-Warning

|

Warning: Server [chars] is not defined.

|

The given server is not on the master-list and should be defined or unexpected things might happen.

|

aaa

|

"Please define the server on the appropriate " "master-list as soon as possible."

|

AAAA-4-NOSERVER

|

4-Warning

|

Warning: Server [chars] is not defined.

|

The given server is not on the master-list and should be defined or unexpected things might happen.

|

aaa

|

"Please define the server on the appropriate " "master-list as soon as possible."

|

AAAA-4-NOSERVER

|

4-Warning

|

Warning: Server [chars] is not defined.

|

The given server is not on the master-list and should be defined or unexpected things might happen.

|

aaa

|

"Please define the server on the appropriate " "master-list as soon as possible."

|

AAAA-4-NOSERVER

|

4-Warning

|

Warning: Server [chars] is not defined.

|

The given server is not on the master-list and should be defined or unexpected things might happen.

|

aaa

|

"Please define the server on the appropriate " "master-list as soon as possible."

|

AAAA-4-SERVNOGRP

|

4-Warning

|

Warning: Server [inet]:[dec][dec] is not part of server group [chars].

|

The server does not belong to the specified server group

|

aaa

|

"Please check that the specified server belongs " "to the server group"

|

AAAA-4-SERVNOGRP

|

4-Warning

|

Warning: Server [inet]:[dec][dec] is not part of server group [chars].

|

The server does not belong to the specified server group

|

aaa

|

"Please check that the specified server belongs " "to the server group"

|

AAAA-4-SERVNOGRP

|

4-Warning

|

Warning: Server [inet]:[dec][dec] is not part of server group [chars].

|

The server does not belong to the specified server group

|

aaa

|

"Please check that the specified server belongs " "to the server group"

|

AAAA-4-SERVNOGRP

|

4-Warning

|

Warning: Server [inet]:[dec][dec] is not part of server group [chars].

|

The server does not belong to the specified server group

|

aaa

|

"Please check that the specified server belongs " "to the server group"

|

AAAA-4-SERVNORADIUS

|

4-Warning

|

The server-group \[chars]\ is not a radius server group. Please define \[chars]\ as a radius server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a radius server-group."

|

AAAA-4-SERVNORADIUS

|

4-Warning

|

The server-group \[chars]\ is not a radius server group. Please define \[chars]\ as a radius server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a radius server-group."

|

AAAA-4-SERVNORADIUS

|

4-Warning

|

The server-group \[chars]\ is not a radius server group. Please define \[chars]\ as a radius server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a radius server-group."

|

AAAA-4-SERVNORADIUS

|

4-Warning

|

The server-group \[chars]\ is not a radius server group. Please define \[chars]\ as a radius server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a radius server-group."

|

AAAA-4-SERVNOTACPLUS

|

4-Warning

|

The server-group \[chars]\ is not a tacacs+ server group. Please define \[chars]\ as a tacacs+ server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a tacacs+ server-group."

|

AAAA-4-SERVNOTACPLUS

|

4-Warning

|

The server-group \[chars]\ is not a tacacs+ server group. Please define \[chars]\ as a tacacs+ server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a tacacs+ server-group."

|

AAAA-4-SERVNOTACPLUS

|

4-Warning

|

The server-group \[chars]\ is not a tacacs+ server group. Please define \[chars]\ as a tacacs+ server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a tacacs+ server-group."

|

AAAA-4-SERVNOTACPLUS

|

4-Warning

|

The server-group \[chars]\ is not a tacacs+ server group. Please define \[chars]\ as a tacacs+ server group.

|

The protocol used by the server-group doesn't support the configured aaa action.

|

aaa

|

"Use a tacacs+ server-group."

|

AAAA-4-SERVUNDEF

|

4-Warning

|

The server-group \[chars]\ is not defined. Please define it.

|

A given server-group was listed in a method-list without defining it first. Server-groups should be defined before use.

|

aaa

|

"Define the server-group before using it."

|

AAAA-4-SERVUNDEF

|

4-Warning

|

The server-group \[chars]\ is not defined. Please define it.

|

A given server-group was listed in a method-list without defining it first. Server-groups should be defined before use.

|

aaa

|

"Define the server-group before using it."

|

AAAA-4-SERVUNDEF

|

4-Warning

|

The server-group \[chars]\ is not defined. Please define it.

|

A given server-group was listed in a method-list without defining it first. Server-groups should be defined before use.

|

aaa

|

"Define the server-group before using it."

|

AAAA-4-SERVUNDEF

|

4-Warning

|

The server-group \[chars]\ is not defined. Please define it.

|

A given server-group was listed in a method-list without defining it first. Server-groups should be defined before use.

|

aaa

|

"Define the server-group before using it."

|

AAAA-4-UNSUPWAITSTART

|

4-Warning

|

%% AAA: Unsupported option wait-start mapped to start-stop.

|

wait-start accounting is not supported. It is being mapped to start-stop

|

aaa

|

"wait-start accounting is not supported. It is being mapped to start-stop"

|

AAAA-4-UNSUPWAITSTART

|

4-Warning

|

%% AAA: Unsupported option wait-start mapped to start-stop.

|

wait-start accounting is not supported. It is being mapped to start-stop

|

aaa

|

"wait-start accounting is not supported. It is being mapped to start-stop"

|

AAAA-4-UNSUPWAITSTART

|

4-Warning

|

%% AAA: Unsupported option wait-start mapped to start-stop.

|

wait-start accounting is not supported. It is being mapped to start-stop

|

aaa

|

"wait-start accounting is not supported. It is being mapped to start-stop"

|

AAAA-4-UNSUPWAITSTART

|

4-Warning

|

%% AAA: Unsupported option wait-start mapped to start-stop.

|

wait-start accounting is not supported. It is being mapped to start-stop

|

aaa

|

"wait-start accounting is not supported. It is being mapped to start-stop"

|

AAAA-6-ACCTLOCAL

|

6-Information

|

Username: [chars] Privilege level: [dec] Command: [chars]

|

AAA local accounting log message

|

aaa

|

"This information is to store buffered logs" "locally and send to SYSLOG server"

|

AAAA-6-ACCTLOCAL

|

6-Information

|

Username: [chars] Privilege level: [dec] Command: [chars]

|

AAA local accounting log message

|

aaa

|

"This information is to store buffered logs" "locally and send to SYSLOG server"

|

AAAA-6-ACCTSTART

|

6-Information

|

[chars]

|

A AAA accounting start message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTART

|

6-Information

|

[chars]

|

A AAA accounting start message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTART

|

6-Information

|

[chars]

|

A AAA accounting start message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTART

|

6-Information

|

[chars]

|

A AAA accounting start message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTOP

|

6-Information

|

[chars]

|

A AAA accounting stop message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTOP

|

6-Information

|

[chars]

|

A AAA accounting stop message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTOP

|

6-Information

|

[chars]

|

A AAA accounting stop message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTSTOP

|

6-Information

|

[chars]

|

A AAA accounting stop message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTWATCH

|

6-Information

|

[chars]

|

A AAA accounting watchdog/update message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTWATCH

|

6-Information

|

[chars]

|

A AAA accounting watchdog/update message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTWATCH

|

6-Information

|

[chars]

|

A AAA accounting watchdog/update message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ACCTWATCH

|

6-Information

|

[chars]

|

A AAA accounting watchdog/update message.

|

aaa

|

"This information is for information only."

|

AAAA-6-ADMINMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This administrative message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-ADMINMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This administrative message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-ADMINMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This administrative message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-ADMINMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This administrative message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-SERVERMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-SERVERMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-SERVERMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

|

AAAA-6-SERVERMSG

|

6-Information

|

[chars] [chars]: [chars]

|

This message was passed to the NAS from the AAA server

|

aaa

|

"No action need be taken but the message may " "contain usefull information regarding some event " "on the server"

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

ACCESS_IE-3-INVALID_HANDLE

|

3-Error

|

Caller passed in invalid handle - traceback to follow.

|

An invalid handle was encountered in the Access IE library.

|

-

|

LOG_STD_ACTION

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

ACCESS_TUNNEL_ISSU-3-BUFFER

|

3-Error

|

ACCESS_TUNNEL ISSU client failed to get buffer for message error [dec]

|

ACCESS_TUNNEL ISSU client failed to get buffer for building\n\ a negotiation message. Hence it can not send the negotiation\n\ message to the standby unit. When there is a problem in\n\ the negotiaiton the standby unit can not be brought up.

|

accsw-p-securefab

|

"show logging and show checkpoint client"

|

ACCESS_TUNNEL_ISSU-3-CAP_INVALID_SIZE

|

3-Error

|

ACCESS_TUNNEL ISSU client capability list is empty.

|

The ACCESS_TUNNEL ISSU client capability exchange list size\n\ is invalid.

|

accsw-p-securefab

|

"show issu capability entries <Client_ID>"

|

ACCESS_TUNNEL_ISSU-3-CAP_NOT_COMPATIBLE

|

3-Error

|

ACCESS_TUNNEL ISSU client capability exchange result incompatible.

|

The ACCESS_TUNNEL ISSU client capability exchange has negotiated\n\ as incompatible with the peer.

|

accsw-p-securefab

|

"show issu negotiated capability <Session_ID>"

|

ACCESS_TUNNEL_ISSU-3-CAPABILITY

|

3-Error

|

ACCESS_TUNNEL ISSU client [chars]

|

ACCESS_TUNNEL ISSU client observed an error during capability\n\ negotiation. When this error happens there is a mismatch\n\ between the client capability between the active and\n\ standby unit.

|

accsw-p-securefab

|

"show issu capability entries <client_id> and \n\ show issu session <client_id> and \n\ show issu negotiated capability <session_id>"

|

ACCESS_TUNNEL_ISSU-3-INIT

|

3-Error

|

ACCESS_TUNNEL ISSU client initialization failed at [chars] error [chars]

|

ACCESS_TUNNEL ISSU client could not be initiailzed this will\n\ cause catstrophic failure when ISSU upgrade or downgrade\n\ is performed.

|

accsw-p-securefab

|

LOG_STD_SH_TECH_ACTION

|

ACCESS_TUNNEL_ISSU-3-MSG_NOT_OK

|

3-Error

|

ACCESS_TUNNEL ISSU client message [dec] is not compatible

|

ACCESS_TUNNEL ISSU client received an incompatible message\n\ from the peer unit. Since the message is not compatible\n\ it can not be processed by this unit

|

accsw-p-securefab

|

"show issu message group <client_id> and\n\ show issu session <client_id> and \n\ show issu negotiated version <session_id>"

|

ACCESS_TUNNEL_ISSU-3-MSG_SIZE

|

3-Error

|

ACCESS_TUNNEL ISSU client failed to get the message size for message [dec]

|

ACCESS_TUNNEL ISSU client failed to calculate message size\n\ for the message specified. The ACCESS_TUNNEL ISSU client will not\n\ be able to send message to the standby unit.

|

accsw-p-securefab

|

"show issu message group <client_id> and\n\ show issu session <client_id> and \n\ show issu negotiated version <session_id>"

|

ACCESS_TUNNEL_ISSU-3-POLICY

|

3-Error

|

ACCESS_TUNNEL ISSU client message type [dec] is [chars]

|

ACCESS_TUNNEL ISSU client received an message type which it\n\ does not support. The policy is applied to make the session\n\ compatible.

|

accsw-p-securefab

|

"show issu session <client_id>"

|

ACCESS_TUNNEL_ISSU-3-SEND_FAILED

|

3-Error

|

ACCESS_TUNNEL ISSU client failed to send a negotiation message error [dec]

|

ACCESS_TUNNEL ISSU client could not send a session negotiation\n\ message to the peer. When there is a problem in the \n\ negotiation the standby unit can not be brought up.

|

accsw-p-securefab

|

"show logging and show checkpoint client"

|

ACCESS_TUNNEL_ISSU-3-SESSION

|

3-Error

|

ACCESS_TUNNEL ISSU client [chars]

|

ACCESS_TUNNEL ISSU client observed an error during a session\n\ negotiation with the peer unit. When there is a problem\n\ with the session the standby unit can not be brought up.

|

accsw-p-securefab

|

"show issu capability entries <client_id> and \n\ show issu session <client_id> and \n\ show issu negotiated capability <session_id>"

|

ACCESS_TUNNEL_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

ACCESS_TUNNEL ISSU client failed to unregister session information. Error: [dec] [chars]

|

The ACCESS_TUNNEL ISSU client failed to unregister session information.

|

accsw-p-securefab

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ACCESS_TUNNEL_ISSU-3-TRANSFORM

|

3-Error

|

ACCESS_TUNNEL ISSU client [chars] transform failed error [chars]

|

ACCESS_TUNNEL ISSU client could not transform the message.\n\ If the transmit transformation failed it means that the\n\ checkpoint message can not be sent to the standby unit.\n\ If the receive transformation failed it means that the\n\ checkpoint message can not be applied on the standby\n\ unit. In both cases the ACCESS_TUNNEL state will not\n\ be indentical with the active unit.

|

accsw-p-securefab

|

"show issu session <client_id> and \n\ show issu negotiated version <session_id>"

|

ACE-2-CRYPTOENGERR

|

2-Critical

|

Crypto engine error: [chars] [dec]

|

A crypto engine operation did not complete. This error condition can indicate that the crypto engine cannot bind or unbind an interface to a crypto engine. It can also indicate that the crypto engine cannot query an interface ID.

|

-

|

"Remove the cryptomap set from the interface by issuing " "<CmdBold>no crypto map<noCmdBold> command. Then reattach the cryptomap " "set to the interface using <CmdBold>crypto map<noCmdBold> command. " "Although removing and reattaching the crypto map might fix the " "cryptographic engine operation failure report the failure to your " "technical support representative along with the sequence of commands " "that lead to the failure".

|

ACE-2-INTTABOPERR

|

2-Critical

|

Internal [chars] table error: [chars]

|

Internal table operation fails. This means the state of the module is mostly like inconsistent.

|

iosxe-ipsec

|

"Contact your technical support representative"

|

ACE-3-BOOTMSGERR

|

3-Error

|

[chars]: boot error: [chars]

|

The ACE completed booting but with an error status code. ACE will not operate and it will not register with the crypto subsystem.

|

-

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-CEAL_REGISTRATION

|

3-Error

|

ACE [chars] failed to register.

|

The ACE failed to register with CEAL

|

iosxe-ipsec

|

"Reset the hw module"

|

ACE-3-CRASHDUMPERR

|

3-Error

|

[chars]: crashdump retrieval error: [chars] [chars]

|

An error occurred during crashdump file retrieval from ACE.

|

-

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-CRASHDUMPSTART

|

3-Error

|

[chars]: crashdump retrieval initiated to file [chars]

|

The ACE crashed and was rebooted. Upon reboot a crashdump file was detected and uploaded to the sup-bootflash filesystem.

|

-

|

"Report the crash and transfer the crashdump file to your technical" "support representative."

|

ACE-3-HAPITRUNC

|

3-Error

|

[chars]: Received truncated HAPI message tlen=[dec] actual=[dec]

|

An IPsec packet was unexpectedly forwarded to the RP

|

iosxe-ipsec

|

"If this message was seen in the context of the router booting " "enabling the hardware crypto accelerator then this message is normal " "and can be safely ignored. " "Otherwise please copy the error message exactly as it appears " "and report it to your technical support representative."

|

ACE-3-INITFAIL

|

3-Error

|

[chars]: initialization failed [chars]

|

An error occured in the indicated control transaction.

|

iosxe-ipsec

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-INVTID

|

3-Error

|

[chars]: [chars] of invalid [chars] trans id [dec]

|

An invalid transaction ID of for the indicated transaction\n\ type was encountered

|

iosxe-ipsec

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-NOENGINESLOT

|

3-Error

|

Interface [chars] has no crypto engine slot

|

An IKE SA was requested for a given interface but no crypto engine slot was assigned to that interface

|

iosxe-ipsec

|

"Configure the interface in question with the" " `crypto engine [sub]slot' command"

|

ACE-3-NOMORETID

|

3-Error

|

[chars]: out of [chars] transactions

|

Transaction pool for the indicated transaction type was\n\ exhausted.

|

iosxe-ipsec

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-OUTOFID_RL

|

3-Error

|

Too many [chars] IDs in the system. Cannot allocate a new one

|

All the IDs of the specified type are in use

|

iosxe-ipsec

|

"Reduce the traffic load number of IPSec tunnels and/or frequency of re-key." "If this message was seen under light loading conditions then" "copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-3-OUTOFRES

|

3-Error

|

Too many [chars] in the system. Cannot allocate a new one

|

All VPN-accelerator resources of a particular are in used and thus this allocation request fails.

|

iosxe-ipsec

|

"Remove the cryptomap set from the interface. " "Reduce the number of that resource in the " "system. For ACL reduce the number of ACL " "permit ACE in the system. For cryptomap reduce the" "number of cryptomaps in the system. For SPD and " "SPD map reduce the number of interface with " "cryptomap set attached."

|

ACE-4-BV_IDMGR_DESTROY

|

4-Warning

|

ACE failed to destroy [chars] ID manager. Leaking memory.

|

The ACE failed to destroy memory space for ID management.

|

iosxe-ipsec

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ACE-6-BOOTMSGINFO

|

6-Information

|

[chars]: boot info: [chars]

|

The ACE completed booting but with a non-zero informational status code. This does not indicate an error and ACE will run normally.

|

-

|

"No action is necessary."

|

ACE-6-CRASHDUMPEND

|

6-Information

|

[chars]: crashdump retrieval complete

|

The ACE crashed and was rebooted. Upon reboot a crashdump file was detected and uploaded to the sup-bootflash filesystem.

|

-

|

"Report the crash and transfer the crashdump file to your technical" "support representative."

|

ACE-6-INFO

|

6-Information

|

[chars]: [chars]

|

This is informational message from ACE

|

iosxe-ipsec

|

"This is informational message from ACE. This occurs " "in normal operation."

|

ACE-6-SWITCHOVER

|

6-Information

|

VPN-SM switchover: [dec]/[dec] has been [chars] [dec]/[dec]

|

An negative acknowledge occured in the indicated control transaction.

|

iosxe-ipsec

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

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

ACL-3-UNEXPECTED_PKT_TYPE

|

3-Error

|

type [dec] int [dec] [chars]put

|

ACL logging has encountered unexpected pkt type.

|

cpp-ucode

|

LOG_STD_ACTION

|

ACL-3-UNEXPECTED_STATE

|

3-Error

|

type [dec] int [chars] [chars]put w0: 0x%p w1: 0x[hec]

|

An error has occurred in the setup of ACL hardware.

|

cpp-ucode

|

LOG_STD_ACTION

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

ACLMERGE-3-CUDDERROR

|

3-Error

|

A CUDD Library error was detected in [chars]

|

An error was detected by the CUDD Library the ACL-Merge for this invokation has failed. This could result in more traffic being switched by software. The effect of this could be lower performance for the interface for which the merge failed.

|

aclmerge

|

"Copy and save this message. Report this to Engineering along with the ACL configuration of this device. Use Topic to search for a similar DDTS. If none found write a DDTS for this problem"

|

ACLMERGE-3-CUDDWARN

|

3-Error

|

A CUDD Library warning message for interest in this event in [chars]

|

Debug message only. No action required

|

aclmerge

|

"Copy and save this message. Report this to Engineering along with the ACL configuration of the device. This is just a debug message of interest to engineering to investigate the case why this happened"

|

ACLMGR-2-NOMAP

|

2-Critical

|

Cannot create ACL Manager data structures for VLAN Map [chars]

|

The ACL Manager could not allocate the data structures needed to describe a VLAN Map in a form that can be loaded into hardware. Probably caused by lack of free memory.

|

firmware

|

LOG_STD_REDUCE_ACTION

|

ACLMGR-2-NOVLB

|

2-Critical

|

Cannot create memory block for VLAN [dec]

|

The ACL Manager was unable to save per-VLAN information needed for its correct operation. Some per-interface features such as access groups or VLAN maps will not be configured correctly.

|

firmware

|

"Use a less complicated configuration that " "requires less memory."

|

ACLMGR-2-NOVMR

|

2-Critical

|

Cannot generate hardware representation of access list [chars]

|

There were insufficient resources available for generating a hardware representation of the access list. Either lack of available logical operation units or lack of memory can cause this problem. Logical operation units are needed when a match on TCP flags is specified or when any test other than eq that is: ne gt lt or range is

|

firmware

|

"Modify the ACL configuration to use fewer resources."

|

ACLMGR-3-AUGMENTFAIL

|

3-Error

|

Augmenting of access-map [chars] on [chars] label [dec] failed

|

The system ran out of CPU DRAM when attempting to merge internally required elements with the configured access maps.

|

firmware

|

LOG_STD_REDUCE_ACTION

|

ACLMGR-3-FEATUREMISMATCH

|

3-Error

|

[chars] can not be supported with the image running on switch-[dec]

|

A feature has been configured on the stack but can not be supported on one or more switches in the stack. This feature will continue to work on the rest of the switches that support it but will not be applied to the switches that can not support it. All other features continue to work as expected on the stack.

|

firmware

|

"Upgrade the software running on switches that " "can not support this feature. Upgrade to a " "software version that supports this feature."

|

ACLMGR-3-IECPORTLABELERROR

|

3-Error

|

ACL labels are out-of-sync on interface [chars] label [dec] is not available on asic [dec]

|

An internal software error has occurred.

|

firmware

|

LOG_STD_ACTION

|

ACLMGR-3-INSERTFAIL

|

3-Error

|

Insert of access-map [chars] #[dec] into [chars] label [dec] failed

|

The system ran out of CPU DRAM when trying to merge sections of an access map.

|

firmware

|

LOG_STD_REDUCE_ACTION

|

ACLMGR-3-INTTABLE

|

3-Error

|

Not in truth table: VLMAP [dec] RACL [dec] Rtprot [dec] Mcb [dec] Feat [dec]

|

An unrecoverable software error occurred while trying to merge the configured input features.

|

firmware

|

"show running-config"

|

ACLMGR-3-INVALIDL4PORTINDEX

|

3-Error

|

Invalid L4 port array index while processing [chars]

|

ACL Manager module received invalid value for L4 port array index. The problem can be due to memory corruption or bad system memory.

|

firmware

|

NACL_L4OP_ERROR

|

ACLMGR-3-INVALIDPARAM

|

3-Error

|

Invalid [chars] [dec] encountered

|

ACL Manager has encountered an invalid parameter value.

|

firmware

|

"show running-config"

|

ACLMGR-3-MAXRECURSION

|

3-Error

|

Too many [dec] levels of recursion while merging ACLs code [dec].

|

The configuration is too complicated for the platform specific ACL merge code to support. Most likely cause is including too many separate access lists in a single VLAN map or policy map.

|

firmware

|

"Reduce the number IP or MAC access lists" " considered separately in any one VLAN or policy"

|

ACLMGR-3-MERGEFAIL

|

3-Error

|

[chars] ACL merge error [dec] [chars] on [chars] label [dec]

|

The ACL Manager was unable to complete the merge of the configured features into a form suitable for loading into the hardware. Packets potentially affected by this feature will be sent to the CPU for processing instead. The most likely cause is specifying an ACL that is too large or too complex for the system to handle.

|

firmware

|

"Try specifying a smaller and less complicated " "configuration."

|

ACLMGR-3-NOLABEL

|

3-Error

|

Cannot allocate [chars] label for vlan-id [dec]

|

The ACL Manager was unable to allocate a label for the features on this interface. This means that the hardware cannot be programmed to implement the features and packets for this interface will be filtered in software. There is a limit of 256 labels per direction.

|

firmware

|

"Allocate more space to the relevant section " "of the TCAM and reboot or else use a simpler " "configuration. Use the same ACLs on multiple " "interfaces if possible."

|

ACLMGR-3-OUTTTABLE

|

3-Error

|

Not in truth table: RACL [dec] VLMAP [dec]

|

An unrecoverable software error occurred while trying to merge the configured output features.

|

firmware

|

"show running-config"

|

ACLMGR-3-PACLTTABLE

|

3-Error

|

Not in truth table: IPSrcGrd [dec] PACL [dec] Rtprot [dec]

|

An unrecoverable software error occurred while trying to merge the configured port acl features.

|

firmware

|

"show running-config"

|

ACLMGR-3-QOSTTABLE

|

3-Error

|

Not in truth table: ACL [dec] in map action [dec]

|

A software error occurred while trying to merge a QoS Policy Map

|

firmware

|

"show running-config"

|

ACLMGR-3-UNKNOWNACTION

|

3-Error

|

Unknown VMR access group action 0x[hec]

|

An internal software error has occurred.

|

firmware

|

LOG_STD_ACTION

|

ACLMGR-3-UNKNOWNL4OPERATION

|

3-Error

|

Unknown L4 operation 0x[hec]

|

ACL Manager module received invalid value for L4 operation. The problem can be due to memory corruption or bad system memory.

|

firmware

|

NACL_L4OP_ERROR

|

ACLMGR-4-ACLTCAMFULL

|

4-Warning

|

[chars]ACL TCAM Full. Software Forwarding packets on [chars] label [dec] on [chars] [chars]

|

The ACL configuration is too large to fit in the platform -specific ACL TCAM table.

|

firmware

|

"Simplify the ACLs applied to interfaces or reduce" " their number."

|

ACLMGR-4-ACLTCAMFULL

|

4-Warning

|

ACL TCAM Full. [chars] [chars] [chars] [chars]

|

The ACL configuration is too large to fit in the platform -specific ACL TCAM table.

|

firmware

|

"Simplify the ACLs applied to interfaces or reduce" " their number."

|

ACLMGR-4-RELOADED

|

4-Warning

|

Reloading [chars] [chars] label [dec] [chars] [chars]feature

|

The ACL Manager was able to fit more of the configured features on this label into the hardware. One or more features had previously been unloaded because of lack of space.

|

firmware

|

LOG_STD_NO_ACTION

|

ACLMGR-4-RELOADEDFSPAN

|

4-Warning

|

Reloading [chars] session [dec] [chars] feature

|

The ACL Manager was able to fit more of the configured Flow based SPAN features on this session into the hardware. One or more features had previously been unloaded because of lack of space.

|

firmware

|

LOG_STD_NO_ACTION

|

ACLMGR-4-UNLOADING

|

4-Warning

|

Unloading [chars] [chars] label [dec] [chars] [chars]feature

|

The ACL Manager was unable to fit the complete configuration into the hardware so some features will have to be applied in software. This prevents some or all of the packets in a VLAN/port from being forwarded in hardware and requires them to be forwarded by the CPU. Multicast packets may be dropped entirely instead of being forwarded.

|

firmware

|

"Allocate more space to the relevant section " "of the TCAM and reboot or else use a simpler " "configuration. Use the same ACLs on multiple " "interfaces if possible."

|

ACLMGR-4-UNLOADINGFSPAN

|

4-Warning

|

Unloading [chars] session [dec] [chars] feature

|

The ACL Manager was unable to fit the complete Flow based SPAN configuration into the hardware so this feature has been temporarily disabled for the given session.

|

firmware

|

"Allocate more space to the ACL section of the " "TCAM by choosing an SDM template with more ACL " "TCAM space and reboot the switch. You may also " "use a simpler ACL configuration and/or use the " "same ACLs on multiple interfaces if possible."

|

ACR-1-ISSU_NOMEMORY

|

1-Alert

|

msgtxt_nomemory

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

ACR_DDTS_COMPONENT

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

ACR-3- ACRIFADD

|

3-Error

|

[chars] interface add failed for ACR group [dec].

|

Addition of interface to ACR group failed

|

ACR_DDTS_COMPONENT

|

"Get the output of \"show acr all \" immediately after this error." "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-3- ACRIFDEL

|

3-Error

|

[chars] interface del failed for ACR group [dec].

|

Delete of interface from ACR group failed

|

ACR_DDTS_COMPONENT

|

"Get the output of \"show acr all \" immediately after this error." "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-3- ACRPVCDISABLE

|

3-Error

|

PVC Disable failed for VCD= [dec] on [chars] interface of ACR interface [chars].

|

PVC disable failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"Get the output of \"show acr group \" and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-3- ACRVPDISABLE

|

3-Error

|

VP Disable failed for VPI= [dec] on [chars] interface of ACR interface [chars].

|

VP disable failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"Get the output of \"show acr group \" and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-3- ACRVPENABLE

|

3-Error

|

VP Enable failed for VPI= [dec] on [chars] interface of ACR interface [chars].

|

VP enable failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"Get the output of \"show acr group \" and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-3-ISSU_SENDFAILED

|

3-Error

|

\nACR ISSU: send message failed rc = [dec]\n

|

The sending of a message has failed.

|

ACR_DDTS_COMPONENT

|

LOG_STD_SH_TECH_ACTION

|

ACR-4-ISSU_INCOMPATIBLE

|

4-Warning

|

\nacr-issu-compat: returned FALSE

|

The compatibility checking has failed

|

ACR_DDTS_COMPONENT

|

LOG_STD_SH_TECH_ACTION

|

ACR-4-ISSU_XFORM

|

4-Warning

|

\n[chars]: failed rc=[chars]

|

The transform has failed.

|

ACR_DDTS_COMPONENT

|

LOG_STD_SH_TECH_ACTION

|

ACR-6- ACRPVCADD

|

6-Information

|

PVC creation failed for VCD= [dec] on [chars] interface of ACR interface [chars].

|

PVC creation attempt failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"If message is seen continuously get the output of \"show acr group \" \n\ and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-6- ACRPVCDEL

|

6-Information

|

PVC deletion failed for VCD= [dec] on [chars] interface of ACR group [chars].

|

PVC deletion attempt failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"If message is seen continuously get the output of \"show acr group \" \n\ and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-6- ACRPVCENABLE

|

6-Information

|

PVC Enable failed for VCD= [dec] on [chars] interface of ACR interface [chars].

|

PVC enable attempt failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"If message is seen continuously get the output of \"show acr group \" \n\ and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-6- ACRVPADD

|

6-Information

|

VP creation failed for VPI= [dec] on [chars] interface of ACR group [chars].

|

VP creation attempt failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"If message is seen continuously get the output of \"show acr group \" \n\ and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

|

ACR-6- ACRVPDEL

|

6-Information

|

PVC deletion failed for VPI= [dec] on [chars] interface of ACR group [chars].

|

VP deletion attempt failed on ACR physical interface.

|

ACR_DDTS_COMPONENT

|

"If message is seen continuously get the output of \"show acr group \" \n\ and \"show acr group <> detail\" " "Copy the message exactly as it appears and report it to your technical " "support representative."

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

ADJ-3-ADJ_XKEYS

|

3-Error

|

Adj extended keys error [chars]: [chars]

|

An initialization error occurred for extended keys.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJ_XKEYS

|

3-Error

|

Adj extended keys error [chars]: [chars]

|

An initialization error occurred for extended keys.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJGENALLOCATEFAIL

|

3-Error

|

Failed to allocate memory [chars]

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJGENALLOCATEFAIL

|

3-Error

|

Failed to allocate memory [chars]

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJGENDEALLOCATEFAIL

|

3-Error

|

Failed to deallocate memory [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJGENDEALLOCATEFAIL

|

3-Error

|

Failed to deallocate memory [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency summary event block

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency summary event block

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRDISPATCHFAIL

|

3-Error

|

Failed to enqueue an adjacency summary event block

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRDISPATCHFAIL

|

3-Error

|

Failed to enqueue an adjacency summary event block

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRREFRESHFAIL

|

3-Error

|

Failed to dispatch a refresh adjacency summary event

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJMGRREFRESHFAIL

|

3-Error

|

Failed to dispatch a refresh adjacency summary event

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJSTACK2

|

3-Error

|

Adj stack2 error [chars]: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ADJSTACK2

|

3-Error

|

Adj stack2 error [chars]: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ALLOCATEONDOWN

|

3-Error

|

Allocating adj when adj subsystem down

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ALLOCATEONDOWN

|

3-Error

|

Allocating adj when adj subsystem down

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADADDRLEN

|

3-Error

|

Zero address length detected distributing adj [chars]

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADADDRLEN

|

3-Error

|

Zero address length detected distributing adj [chars]

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADADDRTYPE

|

3-Error

|

Using an unsupported address type [dec] when trying to add/delete/modify/find an adjacency

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADADDRTYPE

|

3-Error

|

Using an unsupported address type [dec] when trying to add/delete/modify/find an adjacency

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADLINKTYPE

|

3-Error

|

Using an unsupported linktype [chars] when trying to add/delete/modify/find an adjacency

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADLINKTYPE

|

3-Error

|

Using an unsupported linktype [chars] when trying to add/delete/modify/find an adjacency

|

An internal software error occurred. An attempt to reference an adjacency with an unsupported address type has been made.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMACALIGN

|

3-Error

|

adjacency mac string end [hec] not [chars] aligned

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMACALIGN

|

3-Error

|

adjacency mac string end [hec] not [chars] aligned

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMACALIGN2

|

3-Error

|

Adjacency mac string for [chars] not byte aligned offset [hec] length [hec]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMACALIGN2

|

3-Error

|

Adjacency mac string for [chars] not byte aligned offset [hec] length [hec]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMAGIC

|

3-Error

|

adjacency [chars] is followed by bad magic

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BADMAGIC

|

3-Error

|

adjacency [chars] is followed by bad magic

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BOARDENCAP

|

3-Error

|

Generation of encapsulation string for [chars] failed

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BOARDENCAP

|

3-Error

|

Generation of encapsulation string for [chars] failed

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BROKERINITFAIL

|

3-Error

|

Failed to initialise adjacency RP broker facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BROKERINITFAIL

|

3-Error

|

Failed to initialise adjacency RP broker facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BUNDLES

|

3-Error

|

Adj bundles: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-BUNDLES

|

3-Error

|

Adj bundles: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INCOMPATIBLE_ID

|

3-Error

|

Connection id [dec] could not be transformed: [chars]

|

A connection id could not be transformed from a lower revision.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INCOMPATIBLE_ID

|

3-Error

|

Connection id [dec] could not be transformed: [chars]

|

A connection id could not be transformed from a lower revision.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INVALID

|

3-Error

|

Connection id [dec] not recognized [chars]

|

A supplied connection id did not exist in the managed id database.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INVALID

|

3-Error

|

Connection id [dec] not recognized [chars]

|

A supplied connection id did not exist in the managed id database.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INVALID_KEY

|

3-Error

|

Unexpected connection-id parameter: Expecting [chars] when encoding [chars]

|

An application has provided an invalid key for computing a connection-id.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_INVALID_KEY

|

3-Error

|

Unexpected connection-id parameter: Expecting [chars] when encoding [chars]

|

An application has provided an invalid key for computing a connection-id.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_POOL_EXHAUSTED

|

3-Error

|

Pool of connection ids is fully utilized. It may not be possible to encode new sets of extended keys.

|

Either there are too many unique sets of extended keys in the system or ids have been leaking.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_POOL_EXHAUSTED

|

3-Error

|

Pool of connection ids is fully utilized. It may not be possible to encode new sets of extended keys.

|

Either there are too many unique sets of extended keys in the system or ids have been leaking.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_TREE_MISMATCH

|

3-Error

|

Supplied connid [dec] and extended keys [chars] do not match

|

An adjacency has a connection id and extended keys mapping that doesn't match what's in the managed connection id database. This will likely result in a rejected adjacency update or sync.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_TREE_MISMATCH

|

3-Error

|

Supplied connid [dec] and extended keys [chars] do not match

|

An adjacency has a connection id and extended keys mapping that doesn't match what's in the managed connection id database. This will likely result in a rejected adjacency update or sync.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_TREE_OP_FAIL

|

3-Error

|

Tree [chars] failed for [chars] for id [dec] connid [dec]

|

A tree operation failed for the connection-id manager. An inability to correctly construct a tree will have negative consequences for the system.

|

-

|

LOG_STD_ACTION

|

ADJ-3-CONNID_TREE_OP_FAIL

|

3-Error

|

Tree [chars] failed for [chars] for id [dec] connid [dec]

|

A tree operation failed for the connection-id manager. An inability to correctly construct a tree will have negative consequences for the system.

|

-

|

LOG_STD_ACTION

|

ADJ-3-DBGFILTERALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency debug filter block

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-DBGFILTERALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency debug filter block

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency interest list subblock

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILALLOCATEFAIL

|

3-Error

|

Failed to allocate an adjacency interest list subblock

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILDEALLOCATEFAIL

|

3-Error

|

Failed to deallocate an adjacency interest list subblock

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILDEALLOCATEFAIL

|

3-Error

|

Failed to deallocate an adjacency interest list subblock

|

An internal software error occurred. This is probably because not enough memory was available.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILINITFAIL

|

3-Error

|

Failed to initialise adjacency interest list facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILINITFAIL

|

3-Error

|

Failed to initialise adjacency interest list facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILLEGALARGS

|

3-Error

|

Illegal arguments - [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ILLEGALARGS

|

3-Error

|

Illegal arguments - [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-ISSU_REG

|

3-Error

|

ISSU client [chars] [dec] entity [dec] failed ISSU registration: [chars]

|

ISSU negotiation failed for this XDR client.

|

-

|

"This error indicates a coding problem. It is an error that will occur" "every time this image is run and requires a code change to fix it."

|

ADJ-3-ISSU_REG

|

3-Error

|

ISSU client [chars] [dec] entity [dec] failed ISSU registration: [chars]

|

ISSU negotiation failed for this XDR client.

|

-

|

"This error indicates a coding problem. It is an error that will occur" "every time this image is run and requires a code change to fix it."

|

ADJ-3-LCXDRCLIENT

|

3-Error

|

Adjacency distribution client: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-LCXDRCLIENT

|

3-Error

|

Adjacency distribution client: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-MACOVERFLOW

|

3-Error

|

Adjacency mac address for [chars] overflowed by [dec] bytes

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-MACOVERFLOW

|

3-Error

|

Adjacency mac address for [chars] overflowed by [dec] bytes

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-MACSTRING_PD_ERROR

|

3-Error

|

Platform request for header type [chars] from adjacency [chars] [chars][chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-MACSTRING_PD_ERROR

|

3-Error

|

Platform request for header type [chars] from adjacency [chars] [chars][chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-NOFIBIDB

|

3-Error

|

CEF Interface not found - [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-NOFIBIDB

|

3-Error

|

CEF Interface not found - [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-RPXDRCLIENT

|

3-Error

|

Adjacency distribution client: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-RPXDRCLIENT

|

3-Error

|

Adjacency distribution client: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-SBINITFAIL

|

3-Error

|

Failed to initialise adjacency subblock facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-SBINITFAIL

|

3-Error

|

Failed to initialise adjacency subblock facility

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-STATETRANSITION

|

3-Error

|

Unexpected state transition from [chars] to [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-STATETRANSITION

|

3-Error

|

Unexpected state transition from [chars] to [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_ACTION

|

ADJ-3-XKEYS_XDR_LEN

|

3-Error

|

Expected [dec] bytes of extended adjacency keys: decoded [dec] bytes

|

The XDR message was incorrectly formatted and may contain bad xkey data.

|

-

|

LOG_STD_ACTION

|

ADJ-3-XKEYS_XDR_LEN

|

3-Error

|

Expected [dec] bytes of extended adjacency keys: decoded [dec] bytes

|

The XDR message was incorrectly formatted and may contain bad xkey data.

|

-

|

LOG_STD_ACTION

|

ADJ-5-ADJISSUINCOMPATIBLE

|

5-Notice

|

All or part of adjacency message for [chars] not sent to incompatible CEF instance for [chars]

|

The adjacency is not distributed in whole to the remote CEF instance. This may impact traffic forwarding on remote CEF instance

|

-

|

LOG_STD_NO_ACTION

|

ADJ-5-ADJISSUINCOMPATIBLE

|

5-Notice

|

All or part of adjacency message for [chars] not sent to incompatible CEF instance for [chars]

|

The adjacency is not distributed in whole to the remote CEF instance. This may impact traffic forwarding on remote CEF instance

|

-

|

LOG_STD_NO_ACTION

|

ADJ-5-PARENT

|

5-Notice

|

Midchain parent maintenance for [chars] - [chars]

|

A midchain adjacency failed to stack onto output chain because a loop was detected. Traffic through the adjacency will be dropped until the adj is restacked. This condition is typically transient and is rectified by the control plane driving stacking. E.g. if an ip tunnel destination resolves through the tunnel transiently this message would appear. The situation would be rectified either by learning the tunnel destination through an interface other than the tunnel itself or by bringing the tunnel down. Monitor 'show adjacency internal' to determine if the problem has been resolved.

|

-

|

LOG_STD_NO_ACTION

|

ADJ-5-PARENT

|

5-Notice

|

Midchain parent maintenance for [chars] - [chars]

|

A midchain adjacency failed to stack onto output chain because a loop was detected. Traffic through the adjacency will be dropped until the adj is restacked. This condition is typically transient and is rectified by the control plane driving stacking. E.g. if an ip tunnel destination resolves through the tunnel transiently this message would appear. The situation would be rectified either by learning the tunnel destination through an interface other than the tunnel itself or by bringing the tunnel down. Monitor 'show adjacency internal' to determine if the problem has been resolved.

|

-

|

LOG_STD_NO_ACTION

|

ADJ-5-RESOLVE_REQ_FAIL

|

5-Notice

|

Adj resolve request failed for [chars] on [chars]

|

The source e.g. ARP or ND could not resolve the address.

|

-

|

LOG_STD_ACTION

|

ADJ-5-RESOLVE_REQ_FAIL

|

5-Notice

|

Adj resolve request failed for [chars] on [chars]

|

The source e.g. ARP or ND could not resolve the address.

|

-

|

LOG_STD_ACTION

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

AGGMGR-0-NO_SPACE

|

0-Emergency

|

No space left for creator \[chars]\ to add data item to agg list items [dec] max [dec] remaining [dec]

|

An attempt was made to add an item to an aggregation list that had just been successfully created but for some reason the add failed. This situation should never occur. If it does occur then it is the result of a program error which would be found during development and considered an internal error. There is no work around.

|

cosmos

|

LOG_STD_ACTION

|

AIP-3-AIPFAILSETUPVC

|

3-Error

|

[chars] Failed to setup vc [dec] Cause: [chars]

|

-

|

-

|

-

|

AIP-3-AIPFAILSETUPVCAVG

|

3-Error

|

Interface [chars] Failed to setup vc [dec] Cause: [chars] Expected range [[dec] .. [dec]]Kbps for AIP Average Rate Metering. Average Rate=Peak Rate= [dec] Kbps turns Average Rate Metering OFF

|

A software or hardware error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ALARM_PERSISTENCY-3-ALARM_CHUNK_INFO_FAIL

|

3-Error

|

[chars]

|

Failed to create the chunk-pool for the persistent alarm info

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_CHUNK_QUEUE_FAIL

|

3-Error

|

[chars]

|

Failed to create the chunk-pool for the persistent alarm queue

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_CHUNK_DESTROY_FAIL

|

3-Error

|

Failed to destroy [chars] chunk pool

|

Failed to destroy a chunk pool

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_FILE_CREATE_ERROR

|

3-Error

|

Failed to create [chars]/[chars] file error:[chars]

|

Failed to create persistent_alarm_log file

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_FILE_OPEN_ERROR

|

3-Error

|

Failed to open [chars]/[chars] file error:[chars]

|

Failed to open persistent_alarm_log file

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_FILE_WRITE_ERROR

|

3-Error

|

Failed to write to [chars]/[chars] file actual:[dec] written:[dec] error:[chars]

|

Failed to open persistent_alarm_log file

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_NULL

|

3-Error

|

Persistent alarm queue alarm info is NULL

|

alarm_info of the persistence queue is NULL

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_INFO_PROCESS_FAIL

|

3-Error

|

Failed to create mcprp_spa_persistence_logger process

|

Failed to create mcprp_spa_persistence_logger process

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_PROFILE_NULL

|

3-Error

|

[chars]

|

Alarm profile is enabled with a wrong profile name

|

-

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-ALARM_QUEUE_NULL

|

3-Error

|

Persistent alarm queue info is NULL

|

alarm_info of the persistence queue is NULL

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-3-NULL_DATA_STRUCTURE

|

3-Error

|

[chars] is NULL

|

Data-structure is NULL

|

asr900-lotr-im

|

LOG_STD_ACTION

|

ALARM_PERSISTENCY-6-ALARM_CHUNK_INFO_CREATED

|

6-Information

|

[chars]

|

Created the chunk-pool for the persistenct alarm info

|

-

|

LOG_STD_NO_ACTION

|

ALARM_PERSISTENCY-6-ALARM_CHUNK_QUEUE_CREATED

|

6-Information

|

[chars]

|

Created the chunk-pool for the persistent alarm queue

|

-

|

LOG_STD_NO_ACTION

|

ALARM_PERSISTENCY-6-ALARM_INFO_FILE_CREATED

|

6-Information

|

Successfully created [chars]/[chars] file

|

Successfully created alarm_persistency file

|

-

|

LOG_STD_NO_ACTION

|

ALARM_PERSISTENCY-6-ALARM_INFO_FILE_ROTATED

|

6-Information

|

Switching to [chars] file \nafter writing [dec] records to [chars] file

|

Switched to other file after reaching a specified limit

|

-

|

LOG_STD_NO_ACTION

|

ALARM_PERSISTENCY-6-ALARM_INFO_PROCESS_CREATE

|

6-Information

|

created mcprp_spa_persistence_logger process:[dec]

|

Created mcprp_spa_persistence_logger process

|

-

|

LOG_STD_NO_ACTION

|

ALARM_PERSISTENCY-6-ALARM_RECORDS_FULL

|

6-Information

|

Persistent alarm info queue is full with [dec] elements

|

persistent alarm_records in the persistence queue are full

|

-

|

LOG_STD_NO_ACTION

|

ALARM-3-CLEAR

|

3-Error

|

[chars] [chars] [chars] [chars] [chars]

|

-

|

-

|

""

|

ALARM-3-CLEAR

|

3-Error

|

[chars] [chars] [chars] [chars] [chars]

|

-

|

-

|

""

|

ALARM-3-NOMEM

|

3-Error

|

OUT of Memory: [chars]

|

-

|

-

|

""

|

ALARM-3-NOMEM

|

3-Error

|

OUT of Memory: [chars]

|

-

|

-

|

""

|

ALARM-6-DEFAULT_ALARM_PROFILE

|

6-Information

|

[chars]

|

Telcordia profile enable or disable information

|

-

|

LOG_STD_NO_ACTION

|

ALARM-6-ENTITY_INFO

|

6-Information

|

[chars] [chars] [chars] [chars] [chars]

|

Entity alarm assertion or deassertion information.

|

-

|

LOG_STD_NO_ACTION

|

ALARM-6-ENTITY_INFO

|

6-Information

|

[chars] [chars] [chars] [chars] [chars]

|

Entity alarm assertion or deassertion information.

|

-

|

LOG_STD_NO_ACTION

|

ALG_COM-3-ALG_COND_DEBUG_REG_FAILED

|

3-Error

|

[chars]

|

-

|

-

|

-

|

ALG_COM-3-ALG_REGISTER_FAILED

|

3-Error

|

[dec]

|

ALG registration failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_COM-3-CHUNK_CREATE_FAIL

|

3-Error

|

[chars]

|

A request to create a chunk failed

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_COM-3-CHUNK_EXTEND_FAIL

|

3-Error

|

[chars]

|

A request to create a chunk failed

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_COM-3-IPC_INIT_FAILED

|

3-Error

|

[dec]

|

IPC handler initialization failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_PROXY-3-PROXY_IPC_FAIL

|

3-Error

|

rc= [dec]

|

The ALG proxy has experienced a failure when trying to send an IPC

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_PROXY-3-PROXY_MEM_EXTEND_FAILED

|

3-Error

|

ALG IPC subtype: [dec]

|

Extending memory failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_PROXY-3-PROXY_MEM_REQ_FAILED

|

3-Error

|

ALG IPC subtype: [dec]

|

Requesting more memory failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_PROXY-4-PROXY_IPC_INVALID_MSG

|

4-Warning

|

[dec]

|

Invalid IPC message subtype.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG_PROXY-4-PROXY_IPC_INVALID_MSG_LEN

|

4-Warning

|

[dec]:[dec] len [dec] flags 0x[hec] source [dec]

|

Invalid IPC message length.

|

cpp-ucode

|

LOG_STD_ACTION

|

ALG-3-ALG_REGISTRY_RC

|

3-Error

|

An ALG registry call failed with rc[chars]

|

The return code from an ALG registry call indicates an\n\ error.

|

alg

|

LOG_STD_ACTION

|

ALG-3-API_FAILED

|

3-Error

|

NULL

|

A call to the API of another component has indicated an\n\ error.

|

alg

|

LOG_STD_ACTION

|

ALG-3-BAD_MAGIC

|

3-Error

|

Invalid magic number%#10x

|

An internal data structure is corrupt.

|

alg

|

LOG_STD_ACTION

|

ALG-3-EEXIST

|

3-Error

|

NULL

|

An item unexpectedly exists already.

|

alg

|

LOG_STD_ACTION

|

ALG-3-EINVAL

|

3-Error

|

NULL

|

An unexpected input value to a function was incorrect

|

alg

|

LOG_STD_ACTION

|

ALG-3-ENOENT

|

3-Error

|

NULL

|

A lookup failed unexpectedly.

|

alg

|

LOG_STD_ACTION

|

ALG-3-ENOMEM

|

3-Error

|

Memory allocation failed

|

An attempt to allocae memory has failed.

|

alg

|

LOG_STD_ACTION

|

ALG-3-INIT_FAILED

|

3-Error

|

An initialization failed rc[chars]

|

-

|

-

|

-

|

ALG-3-RUNAWAY_LOOP

|

3-Error

|

NULL

|

A loop has exceeded the expected number of iterations.

|

alg

|

LOG_STD_ACTION

|

ALG-3-UNINITIALIZED

|

3-Error

|

ALG feature is not properly initialized

|

A function call was made when the system was not properly\n\ initialized.

|

alg

|

LOG_STD_ACTION

|

ALIGN-3-CORRECT

|

3-Error

|

Alignment correction made at [chars] [chars]ing 0x[hec]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-CORRECT

|

3-Error

|

Alignment correction made at 0x[hec] [chars]ing 0x[hec]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-CORRECT

|

3-Error

|

Alignment correction made at [chars] [chars]ing 0x[hec]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-CORRECT

|

3-Error

|

Alignment correction made at 0x[hec] [chars]ing 0x[hec]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-CORRECT_SO

|

3-Error

|

Alignment correction made at [chars] [chars]ing [chars]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-CORRECT_SO

|

3-Error

|

Alignment correction made at [chars] [chars]ing [chars]

|

A software component within the router needs memory optimization.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-FULL

|

3-Error

|

Alignment log is full - no new entries will be recorded

|

The router identified more software components in need of memory\n\ optimization than it can record.

|

cpu

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-FULL

|

3-Error

|

Alignment log is full - no new entries will be recorded

|

The router identified more software components in need of memory\n\ optimization than it can record.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-FULL

|

3-Error

|

Alignment log is full - no new entries will be recorded

|

The router identified more software components in need of memory\n\ optimization than it can record.

|

cpu

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-FULL

|

3-Error

|

Alignment log is full - no new entries will be recorded

|

The router identified more software components in need of memory\n\ optimization than it can record.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-READEXCEPTION

|

3-Error

|

Warning : read accees failed at [chars] still continuing \n

|

In ls1010 read access failures do not make the box reload. They can \n\ be caused by either a bad register value in the asp ver 3.3 or earlier\n\ or a real problem in the hardware

|

-

|

"If the ASP version is 3.3 or more report it to your\n\ technical support representative."

|

ALIGN-3-READEXCEPTION

|

3-Error

|

Warning : read accees failed at [chars] still continuing \n

|

In ls1010 read access failures do not make the box reload. They can \n\ be caused by either a bad register value in the asp ver 3.3 or earlier\n\ or a real problem in the hardware

|

-

|

"If the ASP version is 3.3 or more report it to your\n\ technical support representative."

|

ALIGN-3-RO_WRITE

|

3-Error

|

Spurious memory access made at [chars] writing to 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

cpu

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-RO_WRITE

|

3-Error

|

Spurious memory access made at [chars] writing to 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

cpu

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at [chars] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

cpu

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at [chars] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at 0x[hec] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at [chars] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

cpu

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at [chars] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at 0x[hec] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS

|

3-Error

|

Spurious memory access made at [chars] reading 0x[hec]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS_SO

|

3-Error

|

Spurious memory access made at [chars] reading [chars]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-SPURIOUS_SO

|

3-Error

|

Spurious memory access made at [chars] reading [chars]

|

An attempted but illegal access to a low memory address within a software component in the router has been temporarily blocked.

|

-

|

"Copy the error message exactly as it appears on the console or in the " "system log. Issue the <CmdBold>show alignment<noCmdBold> command to " "gather data that may help identify the nature of the error. If you " "cannot determine the nature of the error from the error message text " "or from the <CmdBold>show alignment<noCmdBold> output call your " "Cisco technical support representative and provide the representative " "with the gathered information."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

cpu

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= %08x %08x %08x %08x %08x %08x %08x %08x

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

cpu

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= %08x %08x %08x %08x %08x %08x %08x %08x

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE_SO

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACE_SO

|

3-Error

|

-Traceback= [chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACEX

|

3-Error

|

[chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACEX

|

3-Error

|

[chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACEX

|

3-Error

|

[chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

|

ALIGN-3-TRACEX

|

3-Error

|

[chars]

|

A trace that shows where the previous ALIGN error occurred.

|

-

|

"Copy the error message exactly as it appears and report it to your\n\ technical support representative."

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

ALPS-3-ALPSFAIL

|

3-Error

|

ALPS: Assertion failed: [chars]

|

An internal software error has occurred.

|

-

|

LOG_STD_ACTION

|

ALPS-3-ASCU_FSM_ERR

|

3-Error

|

ASCU %02x on interface [chars] has an internal FSM error.

|

Internal error.

|

-

|

"Turn debug flags on capture traces & contact Cisco technical support"

|

ALPS-3-ASCU_IF_STUCK

|

3-Error

|

Polling for ASCU %02x on interface [chars] is stalled.

|

The polling mechanism for an ALPS interface has become stuck.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-ASCU_DISABLED_ASCU_STUCK

|

5-Notice

|

ASCU %02x on interface [chars] has been disabled since 4 consecutive messages were received from same SID.

|

An ALPS ASCU has been automatically disabled.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-ASCU_DOWN

|

5-Notice

|

ASCU %02x on interface [chars] is down.

|

An ALPS ASCU has transitioned from up to down.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-ASCU_UP

|

5-Notice

|

ASCU %02x on interface [chars] is up.

|

An ALPS ASCU has transitioned from down to up.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-CIRCUIT_CLOSED

|

5-Notice

|

Circuit [chars] changed state to closed rsn = [chars].

|

An ALPS circuit has tranistioned from open to closed

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-CIRCUIT_OPEN

|

5-Notice

|

Circuit [chars] changed state to open.

|

An ALPS circuit has transitioned from closed to open.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-PEER_CLOSED

|

5-Notice

|

Peer [inet] [chars] changed state to closed.

|

An ALPS peer connection is now closed.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-PEER_CLOSED_DYNAMIC_INACTIVITY

|

5-Notice

|

Peer [inet] [chars] closed due to inactivity.

|

An ALPS peer connection is now closed due to inactivity.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-PEER_CONN_ID_CHANGE

|

5-Notice

|

Peer [inet] [chars] ID modified to [inet] [chars].

|

An ALPS peer connection identifier has changed.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-5-PEER_OPEN

|

5-Notice

|

Peer [inet] [chars] changed state to open.

|

An ALPS peer connection is now open.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-CIRCUIT_ASCU_REJECT

|

6-Information

|

Circuit [chars] received a Circuit Open Confirm with a list of rejected ascus

|

An ALPS circuit sent a Circuit Open Request message and\n\ received a Circuit Open Confirm with a list of rejected ascus.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-CIRCUIT_BUSY_START

|

6-Information

|

Circuit [chars] has entered a congested state.

|

An ALPS circuit is experiencing congestion.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-CIRCUIT_OPEN_FAILED

|

6-Information

|

Circuit [chars] received a Circuit Open Failed message rsn = [chars].

|

An ALPS circuit sent a Circuit Open Request message and\n\ received a Circuit Open Failed message as a reply.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-CIRCUIT_UPDATE_FAILED

|

6-Information

|

Circuit [chars] received a Circuit Open Failed message rsn = [chars].

|

An ALPS circuit sent a Circuit Update message and\n\ received a Circuit Open Failed message as a reply.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-CIRCUIT_X25_VC_STUCK

|

6-Information

|

Host unresponsive on X.25 VC for circuit [chars]

|

The X.25 or EMTOX host is not advancing the transmit window\n\ for extended periods of time. This may be indicative of a\n\ temporary problem with the host application. An X.25 Reset \n\ is sent to reset the transmit and receive windows to\n\ allow communication to proceed.

|

-

|

"None"

|

ALPS-6-PEER_BUSY_END

|

6-Information

|

Peer [inet] [chars] has exited a congested state.

|

An ALPS peer connection is no longer experiencing congestion.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-PEER_BUSY_START

|

6-Information

|

Peer [inet] [chars] has entered a congested state.

|

An ALPS peer connection is experiencing congestion.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-6-PEER_OPEN_FAIL

|

6-Information

|

Peer [inet] [chars] open failed rsn = [chars]

|

An ALPS peer connection attempted to open but failed to open.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_BUSY_END

|

7-Debug

|

Circuit [chars] has exited a congested state.

|

An ALPS circuit is no longer experiencing congestion.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_DROPS_CKT_DISABLED

|

7-Debug

|

Threshold exceeded for circuit disabled drops for circuit [chars]

|

The number of ALPS circuit drops due to circuit disabled \n\ exceeds the ALPS circuit threshold value.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_DROPS_INVALID_ASCU

|

7-Debug

|

Threshold exceeded for invalid ASCU drops for circuit [chars]

|

The number of ALPS circuit drops due to invalid ASCU identifier \n\ exceeds the ALPS circuit threshold value.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_DROPS_LIFETIME_EXPIRED

|

7-Debug

|

Threshold exceeded for lifetime timer expiration drops for circuit [chars]

|

The number of ALPS circuit drops due to lifetime timer \n\ expiration exceeds the ALPS circuit threshold value.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_DROPS_QUEUE_OVERFLOW

|

7-Debug

|

Threshold exceeded for queue overflow drops for circuit [chars]

|

The number of ALPS circuit drops due to queue overflow \n\ exceeds the ALPS circuit threshold value.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-CIRCUIT_DROPS_VC_RESET

|

7-Debug

|

Threshold exceeded for X.25 VC Reset drops for circuit [chars]

|

The number of ALPS circuit drops due to X.25 VC Reset \n\ exceeds the ALPS circuit threshold value.

|

-

|

LOG_STD_NO_ACTION

|

ALPS-7-PEER_DROPS_MAX_SIZE_EXCEEDED

|

7-Debug

|

Threshold exceeded for maximum size exceeded drops for peer [inet] [chars].

|

-

|

-

|

-

|

ALPS-7-PEER_DROPS_PEER_UNREACHABLE

|

7-Debug

|

Threshold exceeded for peer unreachable peer drops for peer [inet] [chars].

|

-

|

-

|

-

|

ALPS-7-PEER_DROPS_QUEUE_OVERFLOW

|

7-Debug

|

Threshold exceeded for TCP Queue overflow peer drops for peer [inet] [chars].

|

-

|

-

|

-

|

ALPS-7-PEER_DROPS_VERSION_MISMATCH

|

7-Debug

|

Threshold exceeded for version mismatch peer drops for peer [inet] [chars].

|

-

|

-

|

-

|

AMD79C971_FE-5-FAILED_SUSPEND

|

5-Notice

|

Failed to suspend the amd79c971 chip

|

Failed to suspend the amd79c971 chip

|

Mid-Ethernet

|

LOG_STD_ACTION

|

AMDP2_FE-1-DISCOVER

|

1-Alert

|

Only found [dec] interfaces on bay [dec] shutting down bay

|

The software could not identify the interface card.

|

pas-ethernet

|

"Power down reseat the interface card " "and reboot. If the message recurs call your " "technical support representative for assistance."

|

AMDP2_FE-1-INITFAIL

|

1-Alert

|

[chars] CSR[dec]=0x%04x

|

The software failed to initialize/restart an Ethernet/Fast Ethernet interface.

|

pas-ethernet

|

"Try resetting the interface by doing a <CmdBold>shutdown <NoCmdBold> followed by " "a <CmdBold>no shutdown<NoCmdBold>. If the message recurs try reseating the Port " "Adaptor. If reseating also does not work call your technical " "support representative for assistance."

|

AMDP2_FE-1-MEMERR

|

1-Alert

|

[chars] CSR[dec]=0x%04x

|

The interface could not access system resources for a long time. This problem may occur under very heavy loads.

|

pas-ethernet

|

"The system should recover. No action is required. If the message " "recurs call your technical support representative for assistance."

|

AMDP2_FE-1-NOMII

|

1-Alert

|

[chars] MII transceiver not connected

|

The MII transceiver was disconnected while the MII port was selected.

|

pas-ethernet

|

"Connect the transceiver and enter the <bold> " "shut <nobold> and <bold> no shut <nobold> commands for the " "interface in the configuration menu."

|

AMDP2_FE-1-NOTSUPPORTED

|

1-Alert

|

2FE PA not supported on NPE100 shutting down bay

|

2FE PA is not supported on a 7200 with NPE100.

|

pas-ethernet

|

"NPE150 or better is needed for 2FE PA."

|

AMDP2_FE-2-NOISL

|

2-Critical

|

[chars] hardware does not support ISL

|

The interface cannot be configured as an ISL trunk.

|

pas-ethernet

|

"Check the configuration."

|

AMDP2_FE-3-NOTAMDP2

|

3-Error

|

Slot [dec] device ID seen as [hex] expected [hex]

|

The software could not recognize the interface chips.

|

pas-ethernet

|

"Power down reseat the interface card and " "reboot. If the message recurs call your " "technical support representative for assistance."

|

AMDP2_FE-3-OWNERR

|

3-Error

|

[chars] packet buffer pak=0x[hec]

|

The software detected an error in descriptor ownership.

|

pas-ethernet

|

"Try a later version of the software. If the message " "recurs call your technical support representative " "for assistance."

|

AMDP2_FE-3-SPURIDON

|

3-Error

|

[chars] spurious chip init CSR[dec]=0x%04x

|

An illegal condition indicating initialization done has occurred.

|

pas-ethernet

|

"Clear the interface. " "If this message recurs call your technical support " "representative for assistance."

|

AMDP2_FE-3-TOOMANYPART

|

3-Error

|

Bad packet with [dec] particles pak=0x[hec]

|

The software detected an invalid packet.

|

pas-ethernet

|

"Try a later version of the software. If the message " "recurs call your technical support representative " "for assistance."

|

AMDP2_FE-3-UNDERFLO

|

3-Error

|

[chars] transmit error

|

While transmitting a frame the controller chip's local buffer received insufficient data because data could not be transferred to the chip fast enough to keep pace with its output rate. Normally such a problem is temporary depending on transient peak loads within the system.

|

pas-ethernet

|

"The system should recover. No action is required."

|

AMDP2_FE-4-BABBLE

|

4-Warning

|

[chars] transmit problem CSR0=[hex]

|

The transmitter has been on the channel longer than the time taken to transmit the largest frame

|

pas-ethernet

|

"The system should recover. No action is required."

|

AMDP2_FE-5-LATECOLL

|

5-Notice

|

[chars] transmit error

|

Late collisions occurred on the Ethernet/Fast Ethernet interface. When a collision occurs after the preamble has been transmitted then such a collision is called a LATE collision. The packet will be retransmitted but this condition could also indicate that another device is failing to detect when the network is in use.

|

pas-ethernet

|

"If the interface is Fast Ethernet verify that both " "peers are in the same duplex mode. For regular " "Ethernet the system should recover. No action is " "required."

|

AMDP2_FE-5-LOSTCARR

|

5-Notice

|

[chars] cable/transceiver problem?

|

The cable and/or transceiver is not connected.

|

pas-ethernet

|

"Connect the cable and/or transceiver."

|

AMDP2_FE-6-EXCESSCOLL

|

6-Information

|

[chars] TDR=[dec] TRC=[dec]

|

Ethernet/Fast Ethernet is seeing multiple collisions. This may occur under heavy loads.

|

pas-ethernet

|

"The system should recover. No action is " "required."

|

AMT-2-ADD_GATEWAY

|

2-Critical

|

Error adding new Gateway

|

Can't get memory for a new Gateway [chars] port [dec]

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-ADD_GATEWAY

|

2-Critical

|

Error adding new Gateway

|

Can't get memory for a new Gateway [chars] port [dec]

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-GATEWAY_INIT

|

2-Critical

|

Error initializing AMT Gateway

|

Insufficient memory is available to initialize Gateway

|

-

|

LOG_STD_SH_TECH_ACTION

|

AMT-2-GATEWAY_INIT

|

2-Critical

|

Error initializing AMT Gateway

|

Insufficient memory is available to initialize Gateway

|

-

|

LOG_STD_SH_TECH_ACTION

|

AMT-2-MSGTYPE_ERR

|

2-Critical

|

[chars] AMT message with invalid type [dec]

|

AMT type is not 1-7

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-MSGTYPE_ERR

|

2-Critical

|

[chars] AMT message with invalid type [dec]

|

AMT type is not 1-7

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-PROCESS_ERR

|

2-Critical

|

Error initializing AMT process

|

Can't start the AMT process

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-PROCESS_ERR

|

2-Critical

|

Error initializing AMT process

|

Can't start the AMT process

|

-

|

LOG_STD_NO_ACTION

|

AMT-2-RELAY_INIT

|

2-Critical

|

Error initializing AMT Relay

|

Insufficient memory is available to initialize Relay

|

-

|

LOG_STD_SH_TECH_ACTION

|

AMT-2-RELAY_INIT

|

2-Critical

|

Error initializing AMT Relay

|

Insufficient memory is available to initialize Relay

|

-

|

LOG_STD_SH_TECH_ACTION

|

AMT-2-RPT_WAVLINIT

|

2-Critical

|

Error initializing IGMP Unsolicited Report handler

|

Insufficient memory is available to initialize the IGMP \n\ Unsolicited Report handler.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AMT-2-RPT_WAVLINIT

|

2-Critical

|

Error initializing IGMP Unsolicited Report handler

|

Insufficient memory is available to initialize the IGMP \n\ Unsolicited Report handler.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AN-3-ACP_CHANNEL_TO_NBR_FAILED

|

3-Error

|

Failed to create ACP [chars] from Device Addr [chars]

|

Autonomic Network Control Plane Channel has not been created to the neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_CHANNEL_TO_NBR_FAILED

|

3-Error

|

Failed to create ACP [chars] from Device Addr [chars]

|

Autonomic Network Control Plane Channel has not been created to the neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_DIKE_TO_NBR_FAILED

|

3-Error

|

Failed to create DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - Failed to create DIKE tunnel to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_DIKE_TO_NBR_FAILED

|

3-Error

|

Failed to create DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - Failed to create DIKE tunnel to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_IPSEC_TO_NBR_FAILED

|

3-Error

|

Failed to create IPSEC on ACP from device Addr [chars]

|

Autonomic Network Control plane - Failed to create IPSEC tunnel to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_IPSEC_TO_NBR_FAILED

|

3-Error

|

Failed to create IPSEC on ACP from device Addr [chars]

|

Autonomic Network Control plane - Failed to create IPSEC tunnel to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_VRF_GLOBAL_CREATE_FAIL

|

3-Error

|

Device UDI [chars] failed to create

|

Autonomic network VRF has not been created globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_VRF_GLOBAL_CREATE_FAIL

|

3-Error

|

Device UDI [chars] failed to create

|

Autonomic network VRF has not been created globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_VRF_INTERFACE_CREATE_FAIL

|

3-Error

|

Device UDI [chars] failed to create Autonomic VRF

|

Autonomic network VRF has not been created on the interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ACP_VRF_INTERFACE_CREATE_FAIL

|

3-Error

|

Device UDI [chars] failed to create Autonomic VRF

|

Autonomic network VRF has not been created on the interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ANR_WHITELIST_FILE_ERROR

|

3-Error

|

Autonomic Registrar with Addr [chars] encountered error in

|

The autonomic registeration authority encountered file error when reading from whitelist file check the file name and its contents

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-ANR_WHITELIST_FILE_ERROR

|

3-Error

|

Autonomic Registrar with Addr [chars] encountered error in

|

The autonomic registeration authority encountered file error when reading from whitelist file check the file name and its contents

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-DOMAIN_KEY_GEN_FAIL

|

3-Error

|

The bootstrapping device with key label [chars]

|

The key pair generation failed at the device for triggering BS request message to Autonomic registrar. Can be due to failure in RSA key pair generation in the crypto library

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-DOMAIN_KEY_GEN_FAIL

|

3-Error

|

The bootstrapping device with key label [chars]

|

The key pair generation failed at the device for triggering BS request message to Autonomic registrar. Can be due to failure in RSA key pair generation in the crypto library

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-IDP_INTENT_FILE_ERROR

|

3-Error

|

Device Addr [chars] encountered error [chars] when reading from

|

The Intent Distribution Protocol Module encountered file error when reading from intent file check the file name and its contents

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-IDP_INTENT_FILE_ERROR

|

3-Error

|

Device Addr [chars] encountered error [chars] when reading from

|

The Intent Distribution Protocol Module encountered file error when reading from intent file check the file name and its contents

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-MSG_INVALID_HEADER

|

3-Error

|

Invalid message header type [dec] received

|

The message packet header got corrupted and invalid header received

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-MSG_INVALID_HEADER

|

3-Error

|

Invalid message header type [dec] received

|

The message packet header got corrupted and invalid header received

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_EXPIRED

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] has expired

|

The domain certificate of the neighbor device has expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_EXPIRED

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] has expired

|

The domain certificate of the neighbor device has expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_INVALID

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] is invalid

|

The domain certificate of the neighbor device is invalid

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_INVALID

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] is invalid

|

The domain certificate of the neighbor device is invalid

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_REVOKED

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] is revoked

|

The domain certificate of the neighbor device has been revoked

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-NBR_DOMAIN_CERT_REVOKED

|

3-Error

|

Domain certificate of Neighbor with Addr [chars] connected on interface [chars] is revoked

|

The domain certificate of the neighbor device has been revoked

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-TLV_PARSE_ALIGN_ERROR

|

3-Error

|

TLV parsed Len [dec] Next TLV could be misaligned

|

Parsed TLV message is not a multiple of 4 and the next TLV message can be misaligned

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-TLV_PARSE_ALIGN_ERROR

|

3-Error

|

TLV parsed Len [dec] Next TLV could be misaligned

|

Parsed TLV message is not a multiple of 4 and the next TLV message can be misaligned

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-TLV_PARSE_LEN_INCORRECT

|

3-Error

|

TLV parsed len [dec] > original message length [dec]

|

Parsed TLV message length is greater than original message length

|

AN

|

LOG_STD_NO_ACTION

|

AN-3-TLV_PARSE_LEN_INCORRECT

|

3-Error

|

TLV parsed len [dec] > original message length [dec]

|

Parsed TLV message length is greater than original message length

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-ANR_SIGN_VERIFY_FAIL

|

4-Warning

|

Device UDI [chars] signature verification of Autonomic registrar

|

The new device joining the network verified the signature of autonomic registrar as a part of mutual authentication and the verification failed

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-ANR_SIGN_VERIFY_FAIL

|

4-Warning

|

Device UDI [chars] signature verification of Autonomic registrar

|

The new device joining the network verified the signature of autonomic registrar as a part of mutual authentication and the verification failed

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-DEVICE_ALREADY_REGISTERED_BY_ANR

|

4-Warning

|

Device with UDI [chars] connected to Proxy Addr [chars] on interface [chars] is already registered by

|

The autonomic network registration authority will not allow this device to join as it already registered with a different public key

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-DEVICE_ALREADY_REGISTERED_BY_ANR

|

4-Warning

|

Device with UDI [chars] connected to Proxy Addr [chars] on interface [chars] is already registered by

|

The autonomic network registration authority will not allow this device to join as it already registered with a different public key

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-DEVICE_NOT_IN_WHITELIST

|

4-Warning

|

Device with UDI [chars]

|

The autonomic network registration authority will not allow this device to join as it is not in whitelist

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-DEVICE_NOT_IN_WHITELIST

|

4-Warning

|

Device with UDI [chars]

|

The autonomic network registration authority will not allow this device to join as it is not in whitelist

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUDIT_LOG_FAIL

|

4-Warning

|

Device with udi [chars] is not in the audit log of MASA

|

The manufacturer authorised signing authority audit log doesnt contain this device in its database

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUDIT_LOG_FAIL

|

4-Warning

|

Device with udi [chars] is not in the audit log of MASA

|

The manufacturer authorised signing authority audit log doesnt contain this device in its database

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUTH_FAIL

|

4-Warning

|

Device with udi [chars] is not authorized by MASA

|

The MASA - manufacturer authorised signing authority has not authorised this device in its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUTH_FAIL

|

4-Warning

|

Device with udi [chars] is not authorized by MASA

|

The MASA - manufacturer authorised signing authority has not authorised this device in its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUTH_TOKEN_PARSE_ERROR

|

4-Warning

|

Error while parsing authentication token from MASA server for device udi-[chars]

|

Encountered error while parsing the authentication token response string from MASA server

|

AN

|

LOG_STD_NO_ACTION

|

AN-4-MASA_AUTH_TOKEN_PARSE_ERROR

|

4-Warning

|

Error while parsing authentication token from MASA server for device udi-[chars]

|

Encountered error while parsing the authentication token response string from MASA server

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-ANR_DOWN

|

5-Notice

|

Disabled autonomic registrar with Addr [chars]

|

The autonomic network registration authority functionality is disabled

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-ANR_DOWN

|

5-Notice

|

Disabled autonomic registrar with Addr [chars]

|

The autonomic network registration authority functionality is disabled

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-ANR_UP

|

5-Notice

|

A New Autonomic Registrar has been configured in domain [chars] and it has been assigned IP Addr [chars]

|

The autonomic network registration authority has been confgiured and is locally up

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-ANR_UP

|

5-Notice

|

A New Autonomic Registrar has been configured in domain [chars] and it has been assigned IP Addr [chars]

|

The autonomic network registration authority has been confgiured and is locally up

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-CD_STATE_CHANGED

|

5-Notice

|

[chars] Channel [dec] [chars] - Our Intf [chars]

|

CD L2 or Reuse Channel Created/Removed/Expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-CD_STATE_CHANGED

|

5-Notice

|

[chars] Channel [dec] [chars] - Our Intf [chars]

|

CD L2 or Reuse Channel Created/Removed/Expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-DEVICE_BOOTSTRAPPED_BY_ANR

|

5-Notice

|

Device with UDI [chars] and Addr [chars] has been boot strapped by autonomic registrar in autonomic domain [chars]

|

The autonomic network registration authority has bootstrapped this device

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-DEVICE_BOOTSTRAPPED_BY_ANR

|

5-Notice

|

Device with UDI [chars] and Addr [chars] has been boot strapped by autonomic registrar in autonomic domain [chars]

|

The autonomic network registration authority has bootstrapped this device

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-IDP_INTENT_VER_OLD_DISCARD

|

5-Notice

|

Device Addr [chars] discarded the older intent version [dec]

|

The device received an old intent file by Intent Distribution Protocol and is discarding it

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-IDP_INTENT_VER_OLD_DISCARD

|

5-Notice

|

Device Addr [chars] discarded the older intent version [dec]

|

The device received an old intent file by Intent Distribution Protocol and is discarding it

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-IDP_INTENT_VER_UPDATED

|

5-Notice

|

Device Addr [chars] updated to a new Intent version [dec]

|

The device received a new intent file by Intent Distribution Protocol

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-IDP_INTENT_VER_UPDATED

|

5-Notice

|

Device Addr [chars] updated to a new Intent version [dec]

|

The device received a new intent file by Intent Distribution Protocol

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_ADDED

|

5-Notice

|

Device with UDI [chars] is added as a Neighbor to Device with Addr [chars] on the interface [chars]

|

A hello message is received and the device is added in the neighbor table

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_ADDED

|

5-Notice

|

Device with UDI [chars] is added as a Neighbor to Device with Addr [chars] on the interface [chars]

|

A hello message is received and the device is added in the neighbor table

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_IN_DOMAIN

|

5-Notice

|

Neighbor with Addr [chars] connected via interface [chars] to device Addr [chars] is brought inside my domain [chars]

|

The device has been admitted into the autonomic domain

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_IN_DOMAIN

|

5-Notice

|

Neighbor with Addr [chars] connected via interface [chars] to device Addr [chars] is brought inside my domain [chars]

|

The device has been admitted into the autonomic domain

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_LOST

|

5-Notice

|

Device with ACP Addr [chars] lost connectivity to its Neighbor Addr [chars] on interface [chars]

|

Lost connectivity to the neighboring device & it is no longer part of autonomic domain

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_LOST

|

5-Notice

|

Device with ACP Addr [chars] lost connectivity to its Neighbor Addr [chars] on interface [chars]

|

Lost connectivity to the neighboring device & it is no longer part of autonomic domain

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_OUT_DOMAIN

|

5-Notice

|

Neighbor with Addr [chars] connected via interface [chars]

|

The device is removed from the autonomic domain it can happen if the domain certificate is NULL or if the domain certificate is invalid

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-NBR_OUT_DOMAIN

|

5-Notice

|

Neighbor with Addr [chars] connected via interface [chars]

|

The device is removed from the autonomic domain it can happen if the domain certificate is NULL or if the domain certificate is invalid

|

AN

|

LOG_STD_NO_ACTION

|

AN-5-SERVICE_LEARNT

|

5-Notice

|

Device with Addr [chars] learnt Autonomic service with Service Type [dec] Service IP Addr [chars]

|

-

|

-

|

-

|

AN-5-SERVICE_LEARNT

|

5-Notice

|

Device with Addr [chars] learnt Autonomic service with Service Type [dec] Service IP Addr [chars]

|

-

|

-

|

-

|

AN-6-ACP_CHANNEL_TO_NBR_CREATED

|

6-Information

|

Established ACP [chars] from Device Addr [chars] to

|

Autonomic Network Control plane Channel has been created to the neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_CHANNEL_TO_NBR_CREATED

|

6-Information

|

Established ACP [chars] from Device Addr [chars] to

|

Autonomic Network Control plane Channel has been created to the neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_CHANNEL_TO_NBR_REMOVED

|

6-Information

|

Removed ACP [chars] from Device Addr [chars] to

|

Autonomic Network Control Plane Channel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_CHANNEL_TO_NBR_REMOVED

|

6-Information

|

Removed ACP [chars] from Device Addr [chars] to

|

Autonomic Network Control Plane Channel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_DIKE_TO_NBR_CREATED

|

6-Information

|

Established DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - DIKE tunnel established to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_DIKE_TO_NBR_CREATED

|

6-Information

|

Established DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - DIKE tunnel established to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_DIKE_TO_NBR_REMOVED

|

6-Information

|

Removed DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - DIKE tunnel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_DIKE_TO_NBR_REMOVED

|

6-Information

|

Removed DIKE on ACP [chars] from Device Addr [chars]

|

Autonomic Network Control plane - DIKE tunnel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_IPSEC_TO_NBR_CREATED

|

6-Information

|

Established IPSEC on ACP from Device Addr [chars]

|

Autonomic Network Control plane - IPSEC tunnel established to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_IPSEC_TO_NBR_CREATED

|

6-Information

|

Established IPSEC on ACP from Device Addr [chars]

|

Autonomic Network Control plane - IPSEC tunnel established to neighbor

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_IPSEC_TO_NBR_REMOVED

|

6-Information

|

Removed IPSEC on ACP from Device Addr [chars] to

|

Autonomic Network Control plane - IPSEC tunnel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_IPSEC_TO_NBR_REMOVED

|

6-Information

|

Removed IPSEC on ACP from Device Addr [chars] to

|

Autonomic Network Control plane - IPSEC tunnel to neighbor is removed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_GLOBAL_DISABLE

|

6-Information

|

Removed OSPFv3 routing globally pid [dec]

|

OSPF routing has been disabled globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_GLOBAL_DISABLE

|

6-Information

|

Removed OSPFv3 routing globally pid [dec]

|

OSPF routing has been disabled globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_GLOBAL_ENABLED

|

6-Information

|

Enabled global OSPFv3 pid [dec]rid [inet]area [dec]

|

OSPF routing has been enabled globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_GLOBAL_ENABLED

|

6-Information

|

Enabled global OSPFv3 pid [dec]rid [inet]area [dec]

|

OSPF routing has been enabled globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_INTERFACE_ENABLED

|

6-Information

|

OSPF routing enabled on interface: [chars] pid [dec]rid [inet] area [dec]

|

OSPF routing has been enabled on all physical interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_ROUTING_INTERFACE_ENABLED

|

6-Information

|

OSPF routing enabled on interface: [chars] pid [dec]rid [inet] area [dec]

|

OSPF routing has been enabled on all physical interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_GLOBAL_CREATE_SUCCESS

|

6-Information

|

Device UDI [chars] Autonomic VRF

|

Autonomic network VRF has been created globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_GLOBAL_CREATE_SUCCESS

|

6-Information

|

Device UDI [chars] Autonomic VRF

|

Autonomic network VRF has been created globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_GLOBAL_REMOVE

|

6-Information

|

Device UDI [chars] Autonomic VRF

|

Autonomic network VRF has been removed globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_GLOBAL_REMOVE

|

6-Information

|

Device UDI [chars] Autonomic VRF

|

Autonomic network VRF has been removed globally

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_INTERFACE_CREATE_SUCCESS

|

6-Information

|

Device UDI [chars]

|

Autonomic network VRF has been created on the interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ACP_VRF_INTERFACE_CREATE_SUCCESS

|

6-Information

|

Device UDI [chars]

|

Autonomic network VRF has been created on the interface

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_CONSOLE_INPUT

|

6-Information

|

Autonomic disabled due to User intervention on console. configure 'autonomic' to enable it.

|

User entered into configuration mode So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_CONSOLE_INPUT

|

6-Information

|

Autonomic disabled due to User intervention on console. configure 'autonomic' to enable it.

|

User entered into configuration mode So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_MANUAL_CONFIG_DETECTED

|

6-Information

|

Autonomic disabled due to detection of new configuration.

|

Some other process configures something. So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_MANUAL_CONFIG_DETECTED

|

6-Information

|

Autonomic disabled due to detection of new configuration.

|

Some other process configures something. So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_NO_AUTONOMIC

|

6-Information

|

Autonomic disabled due to 'no autonomic' command.

|

'No autonomic' command is entered So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-AN_ABORTED_BY_NO_AUTONOMIC

|

6-Information

|

Autonomic disabled due to 'no autonomic' command.

|

'No autonomic' command is entered So AN is disabled An process is stopped

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ANR_WHITELIST_CONFIG

|

6-Information

|

Autonomic registrar with Addr [chars] Domain id [chars] has whitelist- will allow only these devices in autonomic network

|

The autonomic registeration authority has been configured with white list and will allow only these devices to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ANR_WHITELIST_CONFIG

|

6-Information

|

Autonomic registrar with Addr [chars] Domain id [chars] has whitelist- will allow only these devices in autonomic network

|

The autonomic registeration authority has been configured with white list and will allow only these devices to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ANR_WHITELIST_NOT_CONFIG

|

6-Information

|

Autonomic registrar with Addr [chars] has no whitelist- will allow all devices

|

The autonomic registeration authority has not been configured with white list and will allow all devices to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-ANR_WHITELIST_NOT_CONFIG

|

6-Information

|

Autonomic registrar with Addr [chars] has no whitelist- will allow all devices

|

The autonomic registeration authority has not been configured with white list and will allow all devices to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_FAILED

|

6-Information

|

Config download on the Device Addr [chars] has FAILED

|

Failed to download the config file to the Running config

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_FAILED

|

6-Information

|

Config download on the Device Addr [chars] has FAILED

|

Failed to download the config file to the Running config

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_STARTED

|

6-Information

|

Config download started on the Device Addr [chars]

|

Config download is triggerred

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_STARTED

|

6-Information

|

Config download started on the Device Addr [chars]

|

Config download is triggerred

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_SUCCESS

|

6-Information

|

Config download at the Device Addr [chars]

|

Download of the config file to the Running config is Successful

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_DOWNLOAD_SUCCESS

|

6-Information

|

Config download at the Device Addr [chars]

|

Download of the config file to the Running config is Successful

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_SAVE

|

6-Information

|

Issuing 'write memory' to save config

|

Saving configurations to startup-config by AN process

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-CONFIG_SAVE

|

6-Information

|

Issuing 'write memory' to save config

|

Saving configurations to startup-config by AN process

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-DEVICE_ALLOWED_BY_ANR

|

6-Information

|

Device with udi [chars] is allowed by autonomic registrar in its Domain ID [chars] with addr [chars] and Device ID [chars]

|

The autonomic network registration authority has authorised this device to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-DEVICE_ALLOWED_BY_ANR

|

6-Information

|

Device with udi [chars] is allowed by autonomic registrar in its Domain ID [chars] with addr [chars] and Device ID [chars]

|

The autonomic network registration authority has authorised this device to enter its network

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-DEVICE_ENROLLED

|

6-Information

|

Device with UDI [chars] connected to Proxy Addr [chars] on the interface [chars] is allowed by Autonomic registrar Addr [chars]

|

The autonomic network registration authority has enrolled this device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-DEVICE_ENROLLED

|

6-Information

|

Device with UDI [chars] connected to Proxy Addr [chars] on the interface [chars] is allowed by Autonomic registrar Addr [chars]

|

The autonomic network registration authority has enrolled this device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MASA_NOT_CONFIG

|

6-Information

|

Autonomic registrar with udi [chars] has no reachability to MASA -not configured Cant verify device udi [chars]

|

The manufacturer authorised signing authority has not been configured cannot do the verification of device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MASA_NOT_CONFIG

|

6-Information

|

Autonomic registrar with udi [chars] has no reachability to MASA -not configured Cant verify device udi [chars]

|

The manufacturer authorised signing authority has not been configured cannot do the verification of device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MY_DOMAIN_CERT_EXPIRED

|

6-Information

|

Domain certificate of this device Addr [chars] has expired

|

The domain certificate of this device has expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MY_DOMAIN_CERT_EXPIRED

|

6-Information

|

Domain certificate of this device Addr [chars] has expired

|

The domain certificate of this device has expired

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MY_DOMAIN_CERT_RENEWED

|

6-Information

|

Domain certificate of device Addr [chars] has been renewed

|

The domain certificate of this device is renewed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-MY_DOMAIN_CERT_RENEWED

|

6-Information

|

Domain certificate of device Addr [chars] has been renewed

|

The domain certificate of this device is renewed

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-NBR_DOMAIN_CERT_VALID

|

6-Information

|

Domain certificate of Neighbor with Addr [chars]

|

The domain certificate of the neighbor device is validated successfully

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-NBR_DOMAIN_CERT_VALID

|

6-Information

|

Domain certificate of Neighbor with Addr [chars]

|

The domain certificate of the neighbor device is validated successfully

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-SUDI_AVAILABLE

|

6-Information

|

secure UDI - [chars]

|

Secure unique device identification number is available on the device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-SUDI_AVAILABLE

|

6-Information

|

secure UDI - [chars]

|

Secure unique device identification number is available on the device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-UDI_AVAILABLE

|

6-Information

|

UDI - [chars]

|

Unique device identification number is available on the device

|

AN

|

LOG_STD_NO_ACTION

|

AN-6-UDI_AVAILABLE

|

6-Information

|

UDI - [chars]

|

Unique device identification number is available on the device

|

AN

|

LOG_STD_NO_ACTION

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

APM-3-CACHE_SIZE

|

3-Error

|

Configured cache size is too large. Value has been limited to [dec]100 x platform default.

|

configured cache size is too big

|

media-mon

|

LOG_STD_ACTION

|

APM-3-CACHE_SIZE

|

3-Error

|

Configured cache size is too large. Value has been limited to [dec]100 x platform default.

|

configured cache size is too big

|

media-mon

|

LOG_STD_ACTION

|

APM-3-INIT

|

3-Error

|

[chars]

|

Easy Perf Mon Initialization failed

|

media-mon

|

LOG_STD_ACTION

|

APM-3-INIT

|

3-Error

|

[chars]

|

Easy Perf Mon Initialization failed

|

media-mon

|

LOG_STD_ACTION

|

APM-3-LIST

|

3-Error

|

[chars] [chars]

|

List operation error occurred.

|

media-mon

|

LOG_STD_ACTION

|

APM-3-LIST

|

3-Error

|

[chars] [chars]

|

List operation error occurred.

|

media-mon

|

LOG_STD_ACTION

|

APM-3-MEM

|

3-Error

|

Memory [chars] failed - [chars]

|

Memory operation failed

|

media-mon

|

LOG_STD_ACTION

|

APM-3-MEM

|

3-Error

|

Memory [chars] failed - [chars]

|

Memory operation failed

|

media-mon

|

LOG_STD_ACTION

|

APPFW-3-HTTP_APPFW_CONF_ERROR

|

3-Error

|

Application Firewall configuration error -- [chars]

|

An error has occurred during Application Firewall configuration.

|

appfw

|

"This message indicates an error during firewall configuration " "and may be a potential security problem."

|

APPFW-3-HTTP_MAX_REQ_EXCEED

|

3-Error

|

Maximum of [dec] unanswered HTTP requests exceeded from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ transfer encoding application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_CONT_LENGTH

|

4-Warning

|

content-length

|

The HTTP message has been detected to violate the content-length \n\ application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_CONT_TYPE_MATCH

|

4-Warning

|

Sig:[dec] Content type not found - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ content-type-verification application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_CONT_TYPE_SIZE

|

4-Warning

|

Sig:[dec] Content size %lu out of range - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ content-type-verification application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_CONT_TYPE_VERIFY

|

4-Warning

|

Sig:[dec] Content type does not match the specified type - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ content-type-verification application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_DEOBFUSCATE

|

4-Warning

|

Sig:[dec] Deobfuscation signature detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ deobfuscate application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_MATCH_REQ_RESP

|

4-Warning

|

Sig:[dec] Content type: [chars] does not match the Accept-Type from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ content-type-verification application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_MAX_HDR_LEN

|

4-Warning

|

Sig:[dec] HTTP Header length exceeded. Received %lu byte of header - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ max-hdr-len application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_MAX_URI_LEN

|

4-Warning

|

Sig:[dec] HTTP URI length exceeded. Received %lu byte of URL - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ max-uri-len application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_PORT_MISUSE_IM

|

4-Warning

|

Sig:[dec] HTTP Instant Messenger detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ port misuse application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_PORT_MISUSE_P2P

|

4-Warning

|

Sig:[dec] HTTP Peer-to-Peer detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ port misuse application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_PORT_MISUSE_TUNNEL

|

4-Warning

|

Sig:[dec] HTTP Tunnel detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ port misuse application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_REQ_METHOD_EXT

|

4-Warning

|

Sig:[dec] HTTP Extension method illegal - [chars] '[chars]' from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ request-method application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_REQ_METHOD_RFC

|

4-Warning

|

Sig:[dec] HTTP RFC method illegal - [chars] '[chars]' from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ request-method application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_STRICT_PROTOCOL

|

4-Warning

|

Sig:[dec] HTTP protocol violation detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the strict-http \n\ application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-4-HTTP_TRANSFER_ENCODE

|

4-Warning

|

Sig:[dec] HTTP Transfer encoding violation detected - [chars] [chars] from [inet]:[dec] to [inet]:[dec]

|

The HTTP message has been detected to violate the \n\ transfer encoding application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-6-HTTP_SESSION_AUDIT_TRAIL

|

6-Information

|

HTTP session initiator [inet]:[dec] sends [dec] bytes - responder [inet]:[dec] sends [dec] bytes

|

The HTTP message has been detected to violate the \n\ transfer encoding application firewall inspection rule.

|

appfw

|

"This message is for informational purposed only but may indicate \n\ a security problem."

|

APPFW-6-IM_AOL_CLIENT_VERSION

|

6-Information

|

im-aol [inet]:[dec] attempting to establish connection with aol server [inet]:[dec] using an unsupported version of the client

|

The AOL client version is not supported

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_AOL_SESSION

|

6-Information

|

im-aol [chars] service session initiator [inet]:[dec] [chars] [dec] bytes [chars] responder [inet]:[dec]

|

The AIM well known service message has been detected.

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_MSN_CLIENT_VERSION

|

6-Information

|

im-msn [inet]:[dec] attempting to establish connection with msn server [inet]:[dec] using an unsupported version of the client

|

The MSN client version is not supported

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_MSN_SESSION

|

6-Information

|

im-msn [chars] service session initiator [inet]:[dec] [chars] [dec] bytes [chars] responder [inet]:[dec]

|

The MSNMSGR well known service message has been detected.

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_YAHOO_CLIENT_VERSION

|

6-Information

|

im-yahoo [inet]:[dec] attempting to establish connection with yahoo server [inet]:[dec] using an unsupported version of the client

|

The YAHOO client version is not supported

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_YAHOO_P2P_CHAT

|

6-Information

|

im-yahoo text-chat service session: [inet]:[dec] establishing a direct chat with [dec].[dec].[dec].[dec]

|

A specific service yyyy has been detected to establish\n\ a direct connection with another peer in a Yahoo! Instant Messenger \n\ application and the application firewall inspection policy has been\n\ configured to send an alarm for this event. Typical services are ñ \n\ text-chat voice-chat file-transfer etc.

|

appfw

|

"This message is for informational purposed only."

|

APPFW-6-IM_YAHOO_SESSION

|

6-Information

|

im-yahoo [chars] service session initiator [inet]:[dec] [chars] [dec] bytes [chars] responder [inet]:[dec]

|

The YMSGR well known service message has been detected.

|

appfw

|

"This message is for informational purposed only."

|

APPNAV_CLIENT-3-CFT_INIT_FAILED

|

3-Error

|

AppNav failed initialize flow table - [dec].

|

Flow table is a critical component of AppNav. The failure is likely due to lack of memory DRAM on the ESP. The

|

service-controller

|

LOG_STD_REDUCE_ACTION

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

APS-1-NO_ACTIVE

|

1-Alert

|

No Active Port In Group [chars]

|

After an active interface failure the system\n\ switches over to the standby interface if APS has\n\ been enabled. This message is posted if after a\n\ switchover the system finds no active interface\n\ i.e. both working and protection interfaces are\n\ found to be nonoperational.

|

-

|

"Isolate the cause of failure on both working\n\ and protection interfaces."

|

APS-2-CHNLCFGMM

|

2-Critical

|

Group [chars]: Channel Config Mismatch

|

Working and Protection interfaces do not point to the\n\ same path on local and remote network elements

|

-

|

"Configure working and protection interfaces\n\ to point to the same path on local and remote\n\ network elements"

|

APS-2-CHNLMISMATCH

|

2-Critical

|

Group [chars]: Channel Mismatch - [chars]

|

-

|

-

|

"Check for any failures on the APS commnication\n\ channel. If APS communication channel is\n\ operational contact Cisco TAC."

|

APS-2-FEPF

|

2-Critical

|

Group [chars]: Far End Prot Failure - [chars]

|

-

|

-

|

"Isolate the cause of failure on the protection\n\ channel on the remote network element."

|

APS -2-INITSYS

|

2-Critical

|

[chars]

|

A software error occurred during initialization of\n\ the APS subsystem

|

-

|

"Check for sufficient processor memory." LOG_STD_ACTION

|

APS-2-INTRNLERR

|

2-Critical

|

[chars] [dec]

|

APS software detected an internal error

|

-

|

LOG_STD_ACTION

|

APS-2-MODEMISMATCH

|

2-Critical

|

Group [chars]: Mode Mismatch - [chars]

|

-

|

-

|

"Configure the remote APS group for\n\ bidirectional operation."

|

APS-2-NOSOCKET

|

2-Critical

|

Failed To Open Socket

|

This message is posted when the APS subsystem fails\n\ to create a UDP socket for exchanging APS channel\n\ protocol messages over APS message channel configured\n\ for IP. This usually is due to a low memory condition\n\ in the system

|

-

|

LOG_STD_REDUCE_ACTION

|

APS-2-PSBF

|

2-Critical

|

Group [chars]: Prot Switch Byte Failure - [chars]

|

-

|

-

|

"Check for failures on the APS communication\n\ channel. Isolate the cause for such failures\n\ and restore the communication channel to\n\ working condition"

|

APS-3-PORT_FAIL

|

3-Error

|

[chars] Port Fail On [chars]

|

This message is posted when APS subsystem receives\n\ a port fail indication from the driver subsystem.\n\ This message indicates that the specified interface\n\ has detected a failure condition\n\ e.g. Loss Of Light.

|

-

|

"Isolate the cause of the failure and restore\n\ the interface to normal operational\n\ condition."

|

APS-6-ADJUSTMODE

|

6-Information

|

Group [chars]: Mode Mismatch - [chars]

|

This message is posted by the local network element\n\ if the local APS group has been configured for\n\ bidirectional operation but the associated remote\n\ APS group has been configured for unidirectional\n\ operation. This message is posted after the local\n\ network element detects the mismatch and changes\n\ the operation to unidirectional.

|

-

|

"Configure the remote APS group for\n\ bidirectional operation."

|

APS-6-AUTOFOVER

|

6-Information

|

Auto-Failover - Group [chars]

|

This message is posted if APS hardware\n\ successfully switched over to the standby interface\n\ after the failure of the active interface. This is\n\ informational only.

|

-

|

"Isolate the cause of failure of the previous\n\ active interface and restore it to a working\n\ condition."

|

APS-6-BIDIRSWCH

|

6-Information

|

Group [chars]: Remote Request - [chars]

|

This message is posted by the local network element\n\ after an APS switchover that is triggered by an APS\n\ request from the remote network element. This is\n\ informational only.

|

-

|

LOG_STD_NO_ACTION

|

APS-6-CHNLACTIVE

|

6-Information

|

Group [chars] - [chars] channel is now ACTIVE

|

This message is posted when a previously standby\n\ channel becomes the active channel. This is\n\ informational only.

|

-

|

LOG_STD_NO_ACTION

|

APS-6-DISAUTFOV

|

6-Information

|

Disable Auto-Failover On [chars]

|

APS has disabled auto-failover for the indicated\n\ group

|

-

|

show aps group <name>

|

APS-6-ENAUTFOVR

|

6-Information

|

Enable Auto-Failover On [chars]

|

This message is posted when APS software enables\n\ hardware to perform APS actions for failures\n\ detected by the hardware. This is informational\n\ only.

|

-

|

LOG_STD_NO_ACTION

|

ARAP-0-DEFAULT

|

0-Emergency

|

TTY [dec]

|

An internal software error occured.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ARAP-0-NOTNULLRESEND

|

0-Emergency

|

TTY [dec]

|

An internal software error occured.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ARAP-0-NULLRESEND

|

0-Emergency

|

TTY [dec]

|

An internal software error occured.

|

-

|

"Report this error to you technical support representative."

|

ARAP-0-VSERROR

|

0-Emergency

|

TTY [dec]: VS queued error

|

An internal software error occured.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ARAP-0-WAITBADMSG

|

0-Emergency

|

TTY [dec]: arg msg bad [hec]

|

The router received an invalid packet during ARAP MNP4 connection\ setup phase.

|

-

|

"Check for excessive line noise.\ Check the ARAP client software configuration for\ possible problems."

|

ARAP-2-NOLOG

|

2-Critical

|

TTY [dec]: Could not malloc log

|

Memory not available for internal MNP4 logging.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ARAP-3-ABORTED

|

3-Error

|

TTY [dec]: arap callback aborted

|

An unexpected message was received during the Microcom Networking\n\ Protocol version 4 MNP4 link setup.

|

-

|

LOG_STD_ACTION

|

ARAP-3-BADCONFIG

|

3-Error

|

TTY [dec]: unhandled configuration command

|

A configuration command was not recognized.

|

-

|

"Check the configuration file on the server for any invalid\n\ configuration commands."

|

ARAP-3-BADPAK

|

3-Error

|

TTY [dec]: Bad packet type in arap_send_msg

|

Internal data structures are corrupted.

|

-

|

"Check for abnormally high CPU usage."

|

ARAP-3-REMOTEERROR

|

3-Error

|

TTY [dec]: arap input error

|

ARAP connection was terminated without a known cause.

|

-

|

LOG_STD_ACTION

|

ARAP-3-TIMEOUT

|

3-Error

|

TTY [dec]: arap expected message timeout

|

The SCP process has been terminated.

|

-

|

"If this message recurs copy the error message exactly as it appears\n\ and report it to your technical support representative."

|

ARAP-4-CONFAILED

|

4-Warning

|

TTY [dec]: ARAP connection failed: [chars]

|

The ARA protocol client was denied access probably due to a\n\ configuration problem on the server. The error message should indicate\n\ the problem. This message does not indicate access denials due to bad\n\ passwords.

|

-

|

"Investigate the problem reported in the error message."

|

ARAP-4-NOEXTTACACS

|

4-Warning

|

TTY [dec]: arap TACACS is configured but extended TACACS is not.

|

-

|

-

|

"Configure extended TACACS."

|

ARAP-5-INITCONFUSED

|

5-Notice

|

TTY [dec]: ARAP unexpected initialization packet [chars]

|

The startup negotiation between a client and the ARA protocol server\n\ fell out of order. If this message is received sporadically it\n\ indicates line noise.

|

-

|

"If this message recurs reinstall the ARA client software."

|

ARAP-5-PAKINVALID

|

5-Notice

|

TTY [dec]: ARAP invalid packet received

|

This message appears only when ARA protocol logging is configured. The\n\ message notes that an ARA protocol user has logged out.

|

-

|

LOG_STD_NO_ACTION

|

ARAP-6-BADEXIT

|

6-Information

|

TTY [dec]: exited user [chars]: [chars]

|

A user was disconnected from ARA protocol at an unexpected time. The\n\ disconnection may be due to modems dropping server error client\n\ problems or any number of other difficulties.

|

-

|

"To determine the cause of the disconnection correlate the receipt of\n\ this message with the user problem reports."

|

ARAP-6-LRPHASERROR

|

6-Information

|

TTY [dec]: Received LT in CONNECTION PHASE

|

The router received an invalid packet during ARA connection setup\ phase.

|

-

|

"Check for excessive line noise.\ Check the ARAP client software configuration for\ possible problems."

|

ARAP-6-MAXRESENDS

|

6-Information

|

TTY [dec]

|

The router resent MNP4 packets maximum number of times without\ receiving an acknowledgement.

|

-

|

"To determine the cause of the disconnection correlate the receipt of\n\ this message with the user problem reports."

|

ARAP-6-MNP4RCVDISC

|

6-Information

|

TTY [dec]: MNP4 input disconnect

|

This indicates that the router received disconnect request\ from the remote Macintosh client.

|

-

|

LOG_STD_NO_ACTION

|

ARAP-6-MNP4T401

|

6-Information

|

TTY [dec]: T401 [dec] baud rate [dec]

|

This message indicates that the router received MNP4 connection\ request. MNP4 acknowledgement timer value is also indicated.

|

-

|

LOG_STD_NO_ACTION

|

ARAP-6-RCVGIANT

|

6-Information

|

TTY [dec]: Rcv giant. dropping frame

|

The router received an oversized MNP4 frame.

|

-

|

"Check for excessive line noise.\ Check the ARAP client software configuration for\ possible problems."

|

ARAP-6-RCVNOPAK

|

6-Information

|

TTY [dec]: Receive getbuffer failure. dropping frame

|

No buffer exists for an incoming packet.

|

-

|

"Examine buffer usage statistics. Possibly more memory is\ required."

|

ARAP-6-RESENDSLOW

|

6-Information

|

TTY [dec]

|

The router repeated resending of MNP4 packets as the\ Macintosh client failed to acknowledge previously resent packets.

|

-

|

"If this error message persists for several ARAP connections\ report it to your technical support representative."

|

ARAP-6-TIMERERROR

|

6-Information

|

TTY [dec]: MNP4 timeout error

|

The router is dropping the connection after doing maximum resends.

|

-

|

"To determine the cause of the disconnection correlate the receipt of\n\ this message with the user problem reports."

|

ARAP-6-XTICKLE

|

6-Information

|

TTY [dec]: exited user [chars]: Other side stopped answering ARAP tickles\ mnp4 pak resent [dec] mnp4 pak sent [dec] last [dec] now [dec]

|

The router disconnected as the remote Macintosh client stopped\ sending ARAP tickle or data packets.

|

-

|

"To determine the cause of the disconnection correlate the receipt of\n\ this message with the user problem reports."

|

ARCHIVE_CONFIG-4-ARCHIVE_DELETE_FAILED

|

4-Warning

|

Delete of a previously saved archive of the router configuration could not be completed.

|

The router could not delete a file that was previously written. The file that was being deleted file contains an archive of the router configuration. This could occur for example if the file was manually deleted.

|

-

|

"None"

|

ARCHIVE_CONFIG-4-ARCHIVE_DELETE_FAILED

|

4-Warning

|

Delete of a previously saved archive of the router configuration could not be completed.

|

The router could not delete a file that was previously written. The file that was being deleted file contains an archive of the router configuration. This could occur for example if the file was manually deleted.

|

-

|

"None"

|

ARCHIVE_CONFIG-4-ARCHIVE_SKIPPED

|

4-Warning

|

Archive of router configuration was skipped due to a previous initiation.

|

Only one archive can be created at a time. Two or more simultaneous archives in progress is not allowed. This could occur for example if two users attempt to create an archive simultaneouly.

|

-

|

"Retry the archive creation later when the previous archive has finished being written."

|

ARCHIVE_CONFIG-4-ARCHIVE_SKIPPED

|

4-Warning

|

Archive of router configuration was skipped due to a previous initiation.

|

Only one archive can be created at a time. Two or more simultaneous archives in progress is not allowed. This could occur for example if two users attempt to create an archive simultaneouly.

|

-

|

"Retry the archive creation later when the previous archive has finished being written."

|

ARCHIVE_CONFIG-6-ARCHIVE_CREATE_FAILED_STANDBY

|

6-Information

|

Could not create an archive of the router configuration on the standby RP.

|

The router could not create an archive file on the standby RP. The file that was being created contains an archive of the router configuration. This could occur for example if the active RP cannot communicate with the standby RP.

|

-

|

"None"

|

ARCHIVE_CONFIG-6-ARCHIVE_CREATE_FAILED_STANDBY

|

6-Information

|

Could not create an archive of the router configuration on the standby RP.

|

The router could not create an archive file on the standby RP. The file that was being created contains an archive of the router configuration. This could occur for example if the active RP cannot communicate with the standby RP.

|

-

|

"None"

|

ARCHIVE_CONFIG-6-ARCHIVE_DELETE_FAILED_STANDBY

|

6-Information

|

Delete of a previously saved archive of the router configuration could not be completed on the standby RP.

|

The router could not delete a file that was previously written on the standby RP. The file that was being deleted file contains an archive of the router configuration. This could occur for example if the file was manually deleted. Alternatively the file could not be deleted when the active RP cannot communicate with the standby RP.

|

-

|

"None"

|

ARCHIVE_CONFIG-6-ARCHIVE_DELETE_FAILED_STANDBY

|

6-Information

|

Delete of a previously saved archive of the router configuration could not be completed on the standby RP.

|

The router could not delete a file that was previously written on the standby RP. The file that was being deleted file contains an archive of the router configuration. This could occur for example if the file was manually deleted. Alternatively the file could not be deleted when the active RP cannot communicate with the standby RP.

|

-

|

"None"

|

ARCHIVE_DIFF-3-DIFF_CMD_INIT_FAILED

|

3-Error

|

Failed to register the special case [chars] command:\[chars]\ during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

An internal software error occurred during initialization - Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_CMD_INIT_FAILED

|

3-Error

|

Failed to register the special case [chars] command:\[chars]\ during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

An internal software error occurred during initialization - Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_CMD_INIT_FAILED

|

3-Error

|

Failed to register the special case [chars] command:\[chars]\ during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

An internal software error occurred during initialization - Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_CMD_INIT_FAILED

|

3-Error

|

Failed to register the special case [chars] command:\[chars]\ during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

An internal software error occurred during initialization - Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_INIT_FAILED

|

3-Error

|

Could not initialize the Config Diff and Rollback subsystem

|

An internal software error occurred during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_INIT_FAILED

|

3-Error

|

Could not initialize the Config Diff and Rollback subsystem

|

An internal software error occurred during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_INIT_FAILED

|

3-Error

|

Could not initialize the Config Diff and Rollback subsystem

|

An internal software error occurred during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-3-DIFF_INIT_FAILED

|

3-Error

|

Could not initialize the Config Diff and Rollback subsystem

|

An internal software error occurred during initialization. Config Diff and Rollback cannot be used as a result of this error.

|

-

|

"Copy the error message exactly as it appears. Copy down the system's " "configuration along with any other relevant information. Contact your " "technical support representative for assistance."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_BACKUP

|

5-Notice

|

Backing up current running config to [chars]

|

The current running config is saved so that when the timer expires if no confirmation has been received from user to confirm what they've configured the system will rollback to the saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_BACKUP

|

5-Notice

|

Backing up current running config to [chars]

|

The current running config is saved so that when the timer expires if no confirmation has been received from user to confirm what they've configured the system will rollback to the saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_BACKUP

|

5-Notice

|

Backing up current running config to [chars]

|

The current running config is saved so that when the timer expires if no confirmation has been received from user to confirm what they've configured the system will rollback to the saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_BACKUP

|

5-Notice

|

Backing up current running config to [chars]

|

The current running config is saved so that when the timer expires if no confirmation has been received from user to confirm what they've configured the system will rollback to the saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CANCEL

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Rollback Confirmed Change is cancelled due to [chars] failure

|

Rollback Confirmed Change is normally configured along with other configuration operations such as \config term\ or \config replace\. If those operation failed Rollback Confirmed Change should not be activated.

|

-

|

"Remove the error condition and try again later."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CANCEL

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Rollback Confirmed Change is cancelled due to [chars] failure

|

Rollback Confirmed Change is normally configured along with other configuration operations such as \config term\ or \config replace\. If those operation failed Rollback Confirmed Change should not be activated.

|

-

|

"Remove the error condition and try again later."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CANCEL

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Rollback Confirmed Change is cancelled due to [chars] failure

|

Rollback Confirmed Change is normally configured along with other configuration operations such as \config term\ or \config replace\. If those operation failed Rollback Confirmed Change should not be activated.

|

-

|

"Remove the error condition and try again later."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CANCEL

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Rollback Confirmed Change is cancelled due to [chars] failure

|

Rollback Confirmed Change is normally configured along with other configuration operations such as \config term\ or \config replace\. If those operation failed Rollback Confirmed Change should not be activated.

|

-

|

"Remove the error condition and try again later."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CONFIRM

|

5-Notice

|

User: [chars]: Confirm the configuration change

|

The configuration change is confirmed. The timer for rolling to the previously saved config is cancelled

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CONFIRM

|

5-Notice

|

User: [chars]: Confirm the configuration change

|

The configuration change is confirmed. The timer for rolling to the previously saved config is cancelled

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CONFIRM

|

5-Notice

|

User: [chars]: Confirm the configuration change

|

The configuration change is confirmed. The timer for rolling to the previously saved config is cancelled

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_CONFIRM

|

5-Notice

|

User: [chars]: Confirm the configuration change

|

The configuration change is confirmed. The timer for rolling to the previously saved config is cancelled

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_ABSTIMER

|

5-Notice

|

User: [chars]: Reset Rollback Confirmed Change timerabsolute to %lu minute

|

Reset Rollback Confirmed Change timerabsolute to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_ABSTIMER

|

5-Notice

|

User: [chars]: Reset Rollback Confirmed Change timerabsolute to %lu minute

|

Reset Rollback Confirmed Change timerabsolute to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_ABSTIMER

|

5-Notice

|

User: [chars]: Reset Rollback Confirmed Change timerabsolute to %lu minute

|

Reset Rollback Confirmed Change timerabsolute to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_ABSTIMER

|

5-Notice

|

User: [chars]: Reset Rollback Confirmed Change timerabsolute to %lu minute

|

Reset Rollback Confirmed Change timerabsolute to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_IDLETIMER

|

5-Notice

|

User: [chars] Reset Rollback Confirmed Change timeridle to %lu minute

|

Reset Rollback Confirmed Change timeridle to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_IDLETIMER

|

5-Notice

|

User: [chars] Reset Rollback Confirmed Change timeridle to %lu minute

|

Reset Rollback Confirmed Change timeridle to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_IDLETIMER

|

5-Notice

|

User: [chars] Reset Rollback Confirmed Change timeridle to %lu minute

|

Reset Rollback Confirmed Change timeridle to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_RESET_IDLETIMER

|

5-Notice

|

User: [chars] Reset Rollback Confirmed Change timeridle to %lu minute

|

Reset Rollback Confirmed Change timeridle to a new value

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_REVERTNOW

|

5-Notice

|

User: [chars]: Rollback immediately.

|

Rollback immediately and cancel the timer

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_REVERTNOW

|

5-Notice

|

User: [chars]: Rollback immediately.

|

Rollback immediately and cancel the timer

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_REVERTNOW

|

5-Notice

|

User: [chars]: Rollback immediately.

|

Rollback immediately and cancel the timer

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_REVERTNOW

|

5-Notice

|

User: [chars]: Rollback immediately.

|

Rollback immediately and cancel the timer

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_RETRY

|

5-Notice

|

Failed to acquire configuration lock. Rollback did not start. Schedule to retry in 5 minutes

|

Failed to acquire configuration lock. Rollback did not start. In this case retry will be scheduled.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_RETRY

|

5-Notice

|

Failed to acquire configuration lock. Rollback did not start. Schedule to retry in 5 minutes

|

Failed to acquire configuration lock. Rollback did not start. In this case retry will be scheduled.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_RETRY

|

5-Notice

|

Failed to acquire configuration lock. Rollback did not start. Schedule to retry in 5 minutes

|

Failed to acquire configuration lock. Rollback did not start. In this case retry will be scheduled.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_RETRY

|

5-Notice

|

Failed to acquire configuration lock. Rollback did not start. Schedule to retry in 5 minutes

|

Failed to acquire configuration lock. Rollback did not start. In this case retry will be scheduled.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_START

|

5-Notice

|

Start rolling to: [chars]

|

The timer for Rollback Confirmed Change has expired. System will rollback to the previously saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_START

|

5-Notice

|

Start rolling to: [chars]

|

The timer for Rollback Confirmed Change has expired. System will rollback to the previously saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_START

|

5-Notice

|

Start rolling to: [chars]

|

The timer for Rollback Confirmed Change has expired. System will rollback to the previously saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_ROLLBACK_START

|

5-Notice

|

Start rolling to: [chars]

|

The timer for Rollback Confirmed Change has expired. System will rollback to the previously saved config.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_ABSTIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] in %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_ABSTIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] in %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_ABSTIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] in %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_ABSTIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] in %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_IDLETIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] if session has been idle for %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_IDLETIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] if session has been idle for %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_IDLETIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] if session has been idle for %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_START_IDLETIMER

|

5-Notice

|

User: [chars]Priv: [dec] View: [dec]: Scheduled to rollback to config [chars] if session has been idle for %lu minutes

|

The system will wait for the user to confirm that they wish to keep what they've configured until the timer expires. If the confirmation is not received in time the router will rollback.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_ABSTIMER

|

5-Notice

|

System will rollback to config [chars] in one minute. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_ABSTIMER

|

5-Notice

|

System will rollback to config [chars] in one minute. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_ABSTIMER

|

5-Notice

|

System will rollback to config [chars] in one minute. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_ABSTIMER

|

5-Notice

|

System will rollback to config [chars] in one minute. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_IDLETIMER

|

5-Notice

|

User [chars] on tty [dec] has been idle for %lu minutes. System will rollback to config [chars] in oneminute if it continues to be idle. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_IDLETIMER

|

5-Notice

|

User [chars] on tty [dec] has been idle for %lu minutes. System will rollback to config [chars] in oneminute if it continues to be idle. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_IDLETIMER

|

5-Notice

|

User [chars] on tty [dec] has been idle for %lu minutes. System will rollback to config [chars] in oneminute if it continues to be idle. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_DIFF-5-ROLLBK_CNFMD_CHG_WARNING_IDLETIMER

|

5-Notice

|

User [chars] on tty [dec] has been idle for %lu minutes. System will rollback to config [chars] in oneminute if it continues to be idle. Enter \configure confirm\ if you wish to keep what you've configured

|

Rollback will start in one minute. User could enter \configure confirm\ if they wish to keep what they've configured.

|

-

|

"This message DOES NOT denote any error condition. It is a part of the " "normal operation of the rollback confirmed change."

|

ARCHIVE_ISSU-2-GET_BUFFER

|

2-Critical

|

Archive ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The Archive ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

parser

|

"show logging and show checkpoint client"

|

ARCHIVE_ISSU-2-GET_BUFFER

|

2-Critical

|

Archive ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The Archive ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

parser

|

"show logging and show checkpoint client"

|

ARCHIVE_ISSU-2-INIT

|

2-Critical

|

Archive ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The Archive ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

parser

|

LOG_STD_ACTION

|

ARCHIVE_ISSU-2-INIT

|

2-Critical

|

Archive ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The Archive ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

parser

|

LOG_STD_ACTION

|

ARCHIVE_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

Archive ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The Archive ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

parser

|

"show logging and show checkpoint client"

|

ARCHIVE_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

Archive ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The Archive ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

parser

|

"show logging and show checkpoint client"

|

ARCHIVE_ISSU-2-SESSION_NEGO_FAIL_START

|

2-Critical

|

Failed to start Archive ISSU session negotiation. Error: [dec] [chars]

|

The Archive ISSU client failed to start session negotition. If a problem occurs with the ISSU session start the standby device cannot be brought up properly.

|

parser

|

"show issu session <client_id>"

|

ARCHIVE_ISSU-2-SESSION_NEGO_FAIL_START

|

2-Critical

|

Failed to start Archive ISSU session negotiation. Error: [dec] [chars]

|

The Archive ISSU client failed to start session negotition. If a problem occurs with the ISSU session start the standby device cannot be brought up properly.

|

parser

|

"show issu session <client_id>"

|

ARCHIVE_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

Archive ISSU client failed to register session information. Error: [dec] [chars]

|

The Archive ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

parser

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

Archive ISSU client failed to register session information. Error: [dec] [chars]

|

The Archive ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

parser

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-3-INVALID_SESSION

|

3-Error

|

Archive ISSU client does not have a valid registered session.

|

The Archive ISSU client does not have a valid registered session.

|

parser

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-3-INVALID_SESSION

|

3-Error

|

Archive ISSU client does not have a valid registered session.

|

The Archive ISSU client does not have a valid registered session.

|

parser

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-3-MSG_NOT_OK

|

3-Error

|

Archive ISSU client 'Message Type [dec]' is not compatible

|

The Archive ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

parser

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARCHIVE_ISSU-3-MSG_NOT_OK

|

3-Error

|

Archive ISSU client 'Message Type [dec]' is not compatible

|

The Archive ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

parser

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARCHIVE_ISSU-3-MSG_SIZE

|

3-Error

|

Archive ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The Archive ISSU client failed to calculate the MTU for the specified message. The Archive ISSU client is not able to send the message to the standby device.

|

parser

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARCHIVE_ISSU-3-MSG_SIZE

|

3-Error

|

Archive ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The Archive ISSU client failed to calculate the MTU for the specified message. The Archive ISSU client is not able to send the message to the standby device.

|

parser

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARCHIVE_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

Archive ISSU client failed to unregister session information. Error: [dec] [chars]

|

The Archive ISSU client failed to unregister session information.

|

parser

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

Archive ISSU client failed to unregister session information. Error: [dec] [chars]

|

The Archive ISSU client failed to unregister session information.

|

parser

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

ARCHIVE_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

Archive ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The Archive ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the Archive state between the active device and the standby device is not identical.

|

parser

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARCHIVE_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

Archive ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The Archive ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the Archive state between the active device and the standby device is not identical.

|

parser

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

ARP-3-ARPHAMSGFMT

|

3-Error

|

Malformed ARP HA checkpointing message size = [dec] entry count = [dec]\n

|

-

|

-

|

-

|

ARP-3-ARPINIT

|

3-Error

|

Internal software error during ARP subsystem initialization\n

|

An internal software error has occurred during ARP subsystem initialization.

|

ip

|

LOG_STD_RECUR_ACTION

|

ARP-3-ARPINT

|

3-Error

|

ARP table accessed at interrupt level [dec]\n

|

ARP table is accessed at interrupt level which is forbidden.

|

ip

|

LOG_STD_RECUR_ACTION

|

ARP-3-ARPINVALIDEENTRY

|

3-Error

|

ARP system internal error. Returns NULL arp entry on node %p\n

|

An internal software error has occurred in ARP subsystem an NULL arp entry is got.

|

ip

|

LOG_STD_RECUR_ACTION

|

ARP-3-NULL_IF_INPUT

|

3-Error

|

ARP packet with NULL if_Input

|

ARP received a packet with NULL input interface

|

ip

|

"If this message recurs call your technical support " "representative for assistance."

|

ARP-3-STCKYARPOVR

|

3-Error

|

Attempt to overwrite Sticky ARP entry: [inet] hw: [enet] by hw: [enet]\n

|

Multiple stations configured with same IP in Private VLAN. Possible case of IP address stealing.

|

-

|

"Change the IP address of one of the two systems."

|

ARP-3-TABLEERR

|

3-Error

|

Internal software error during ARP table operation for ARP entry\n

|

An internal software error has occurred during an ARP table operation.

|

ip

|

LOG_STD_RECUR_ACTION

|

ARP-4-ARPADJ

|

4-Warning

|

Received CEF Adjacency updation request on different interfaces: [inet] on [chars]\n

|

A request to update CEF adjacency came on two different interfaces.

|

ip

|

LOG_STD_RECUR_ACTION

|

ARP-4-ARPLEARNTHRES

|

4-Warning

|

Learned ARP entries have reached to threshold level %lu

|

This message indicates that the number of dynamically learned ARP entries has reached a preconfigured max. limit in ARP Table.

|

-

|

"First inspect the ARP entries on the interface. If they are " "valid entries either increase the configured max limit or " "reconfigure the network to reduce ARP peers."

|

ARP-4-NULL_SRC_MAC

|

4-Warning

|

NULL MAC address from [inet] on [chars]

|

Application or peer tried to insert entry with NULL SRC MAC

|

ip

|

"If this message recurs call your technical support " "representative for assistance."

|

ARP-6-ARPLEARNRESUME

|

6-Information

|

Resuming Learn ARP entries to install in ARP table.

|

This message indicates that the number of dynamically learned ARP entries is in range of permit threshold value.System is allowing new Learned ARP entries to install in ARP table.

|

-

|

LOG_STD_NO_ACTION

|

ASPP-3-NOTTY

|

3-Error

|

[chars]: Unable to set Rx/Tx tty async service hooks.

|

This message occurs only when ASP is configured. It\n\ indicates the serial interface using ASP is configured\n\ incorrectly or does not support asynchronous mode.

|

-

|

"Verify the correct hardware interface type is being used."

|

ASR1000_PTP-3-FPGA_VER_ERR

|

3-Error

|

Please consider upgrading the FPGA for PTP to function properly. [chars] 0x[hec]

|

Router is currently running on FPGA version which is lesser than what is required by PTP to work properly

|

asr1000-ptp

|

LOG_STD_ACTION

|

ASR1000_PTP-3-MSGDISPATCH

|

3-Error

|

Unable to dispatch received TDL message from PTP daemon [chars] - [chars]

|

An unexpected condition has occurred while IOS was trying to dispatch a TDL message received from PTP daemon.

|

asr1000-ptp

|

LOG_STD_ACTION

|

ASR1000_PTP-3-MSGINITFAIL

|

3-Error

|

Failed to initalize required PTP resource: [chars]

|

During the initialization of the resources required by PTP a failure occured. This has prevented PTP from being activated.

|

asr1000-ptp

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_DPIDB_ALLOC_FAIL

|

3-Error

|

Failed to allocate a data plane identifier for interface [chars] for VCD [dec]

|

The SPA driver is not able to allocate the datapath identifier for the VCD under the interface specified in the message. This indicates a software error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_DPIDB_GET_FAIL

|

3-Error

|

Failed to get a data plane identifier for interface [chars] for VCD [dec]

|

The SPA driver is not able to obtain the datapath identifier for the VCD under the interface specified in the message. This indicates a software error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_FLOWID_GET_FAIL

|

3-Error

|

Failed to get a flow control identifier for interface [chars] for index [dec]

|

The SPA driver is not able to obtain the datapath flow control identifier for the data path identifier under the interface specified in the message. This indicates a software error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_FLOWID_OUT_OF_RANGE

|

3-Error

|

Flow control identifiers for interface [chars] chan lo [hec] chan hi [hec]

|

The flow control identifier received for the interface is out of range. This indicates SPA driver is responding with out of range flow control identifier

|

asr1k-atm

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_PER_SPA_MAX_VC_LIMIT_REACHED

|

3-Error

|

total active atm vc per ATM SPA reached limitation of [dec]

|

total number of active atm vc per ATM SPA has reached max limit

|

-

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_SPA_AUTOVC_FAIL

|

3-Error

|

[chars]: atm autovc discovery configuration failed reason: [chars]

|

A command to configure the atm autovc discovery on an atm interface has failed

|

-

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_SPA_VC_MAX_LIMIT_REACHED

|

3-Error

|

total active atm vc reached system limitation of [dec]

|

total number of active atm vc has reached max limit allowed on the system

|

-

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_TXCHANL_GET_FAIL

|

3-Error

|

Failed to get a valid tx_chan id for interface [chars] for VCD [dec]

|

The SPA driver is not able to obtain the datapath tx channel identifier for the VCD under the interface specified in the message. This indicates a SPA occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_CFG_SEND_FAIL

|

3-Error

|

Error in sending message to SPA on interface [chars] when [chars] for VCD [dec] ebfc_id [dec]

|

The SPA give a error response for ATM setup or response timeout in atm vc setup message. This indicates a SPA occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_CON_SET_FAIL

|

3-Error

|

Failed set ATM con for interface [chars] [dec]/[dec] VCD [dec]

|

Could not get VC encapsulation information when get SPA VCOPEN or VCMODFY response This indicates ATM occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_CORE_GET_FAIL

|

3-Error

|

Failed to get a ATM VC core info for interface [chars] VCD [dec]

|

Could not get VC core information when get SPA VCOPEN or VCMODIRY response. This indicates a ATM information error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_DPIDX_GET_FAIL

|

3-Error

|

Failed to get ATM dpidx for interface [chars] VCD [dec]

|

Could not get VC dpidx information when get SPA VCOPEN or VCMODFY response This indicates ATM occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_EGRESSID_UPDATE_FAIL

|

3-Error

|

Failed to update ATM egress id for interface [chars] VCD [dec] egress_id [dec]

|

Could not update VC egress id when get SPA VCOPEN or VCMODFY response This indicates ATM occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_ENCAP_GET_FAIL

|

3-Error

|

Failed to get ATM encapsulation for interface [chars] [dec]/[dec] VCD [dec]

|

Could not get VC encapsulation information when get SPA VCOPEN or VCMODFY response This indicates ATM occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_ERROR_ENCAP_TYPE

|

3-Error

|

Get ATM ERROR encapsulation for interface [chars] [dec]/[dec] VCD [dec]

|

Get a ERROR VC encapsulation information when get SPA VCOPEN or VCMODFY response This indicates ATM occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_INGRESS_ID_ALLOC_FAIL

|

3-Error

|

Failed to allocate VC ingress identifier on interface [chars] for VCD [dec] ebfc_id [dec] when [chars]

|

The ATM SHIM is not able to allocate the ingress identifier for the VCD under the interface specified in the message. This indicates a software error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-ATM_VC_SPA_SETUP_FAIL

|

3-Error

|

SPA Error response on interface [chars] when [chars] for VCD [dec] ebfc_id [dec] ret_val [dec]

|

The SPA give a error response for ATM setup or response timeout in atm vc setup message. This indicates a SPA occur error.

|

ask1k-atm

|

LOG_STD_NO_ACTION

|

ASR1000_RP_ATM_SPA-3-PROCESS_FAIL

|

3-Error

|

process creation failed for [chars]

|

The Periodic one second process creation failed. This indicates a software error.

|

asr1k-atm

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-4-ATM_SPA_VC_ABOVE_WM_WARNING

|

4-Warning

|

total active atm vc approaching [dec] percent of system limitation of [dec]

|

total number of active atm vc is approaching the high water mark of sysyem limitation

|

-

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-4-SETUPVC

|

4-Warning

|

Interface [chars] VC [dec] setup failed reason = [dec]

|

A command to setup a VC has failed on RP.

|

asr1k-spa-atm

|

"The SPA ATM driver has detected a problem creating the internal OAM" "VC. Reload the indicated SPA card to reconfigure the internal OAM VC." "If the error messages persists copy the error message exactly as " "it appears. Next research and attempt to resolve the issue using " "the SPA hardware troubleshooting documentation as well as the tools " "and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ASR1000_RP_ATM_SPA-4-TEARDOWNVC

|

4-Warning

|

Interface [chars] VC [dec] teardown failed vc state = [dec]/[dec]

|

A command to remove a VC config has failed on RP.

|

asr1k-spa-atm

|

"The SPA ATM driver has detected a problem tearing down the internal" "OAM VC. Reload the indicated SPA card to do a clean tear down of the " "internal OAM VC. If the error messages persists copy the error " "message exactly as it appears. Next research and attempt to resolve " "the issue using the SPA hardware troubleshooting documentation as well" " as the tools and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ASR1000_RP_ATM_SPA-5-ATM_SPA_VC_BELOW_WM_NOTICE

|

5-Notice

|

total active atm vc below [dec] percent of system limitation of [dec]

|

total number of active atm vc below the high water mark of sysyem limitation

|

asr1k-atm

|

LOG_STD_ACTION

|

ASR1000_RP_ATM_SPA-5-MPVCVPSETUP

|

5-Notice

|

Interface [chars] has a VC/VP [dec] configured already VC/VP [dec] cannot

|

The SPA ATM driver supports configuring only one VC/VP under a point to multi point sub-interface. The sub-interface specified in the message already has VP/VC configured.

|

-

|

LOG_STD_NO_ACTION

|

ASR1000_RP_CTE1_SPA-3-CCIPCFAIL

|

3-Error

|

Communication with the CC has failed for Interface [dec]/[dec]

|

Communication with Card-Carrier down.

|

mcp-io

|

"Either try to configure the Sharded Port Adapter at a later time or " "reload the Card Carrier."

|

ASR1000_RP_CTE1_SPA-3-IPCERR

|

3-Error

|

Internal IPC error [chars]

|

Internal IPC error.

|

mcp-io

|

"Either try to configure the Sharded Port Adapter at a later time or " "reload the SPA and/or Card Carrier."

|

ASR1000_RP_CTE1_SPA-3-UNSUPERR

|

3-Error

|

NULL

|

An internal error as resulted from an unsupported or unexpected message.

|

mcp-io

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ASR1000_RP_POS_SPA-4-ALLOCFAIL

|

4-Warning

|

Interface [dec]/[dec] allocation failed: [chars]

|

required resources unavailable.

|

mcp-io

|

"Either upgrade system memory or reconfigure memory usage."

|

ASR1000_RP_POS_SPA-4-APSGETFAIL

|

4-Warning

|

Interface [chars]

|

failed to get aps state from cc

|

asr1k-spa-pos

|

"Copy the error message exactly as it appears on the console\n\ or in the system log. Call your Cisco technical support\n\ representative and provide the representative\n\ with the gathered information."

|

ASR1000_RP_POS_SPA-4-SFSDTHRESHOLDFAIL

|

4-Warning

|

Interface [chars]

|

failed to update CC about BER_SF_SD thresholds

|

asr1k-spa-pos

|

"Copy the error message exactly as it appears on the console\n\ or in the system log. Call your Cisco technical support\n\ representative and provide the representative\n\ with the gathered information."

|

ASR1000_SIP_CTE1_SPA-3-TDL_ARG_ERR

|

3-Error

|

Interface [dec]/[dec]/[dec]: Bad parameter in message from RP: [chars]

|

Bad parameter in message from RP.

|

mcp-io

|

"Either try to configure the Sharded Port Adapter at a later time or " "reload the Card Carrier."

|

ASR1000_SIP_CTE1_SPA-3-UNSUPERR

|

3-Error

|

NULL

|

An internal error as resulted from an unsupported or unexpected message.

|

mcp-io

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

ASR1000_SIP_POS_SPA-3-APS

|

3-Error

|

APS[dec] [chars]

|

RP deadman timer expired on CC CC is sending LAIS to far end

|

mcp-io

|

"Copy the error message exactly as it appears on the console \n\ or in the system log. Call your Cisco technical support \n\ representative and provide the representative \n\ with the gathered information."

|

ASR1000_SIP_POS_SPA-4-ALLOCFAIL

|

4-Warning

|

SPA resource allocation failed for subslot [dec]/[dec] while [chars]

|

The SPA driver in the subslot specified in the message is\n\ not able to allocate a system resource. The required system resource is\n\ specified in the message.

|

mcp-io

|

"Copy the error message exactly as it appears on the console \n\ or in the system log. Call your Cisco technical support \n\ representative and provide the representative \n\ with the gathered information."

|

ASR1000_SPA_ETHER_DAMSELFLY-3-PLIM_QOS

|

3-Error

|

Interface [chars] failed to apply PLIM QOS [chars] value = 0x%X

|

Attempt to apply the configured input classification for the specified interface failed

|

asr1k-io-internal

|

"This indicates an internal software failure"

|

ASR1000_SPA_ETHER_DAMSELFLY-3-UNSUPPORTED_XCVR

|

3-Error

|

Transceiver type [chars] is not allowed on spa [chars] port [dec]

|

This transceiver is not allowed on the SPA

|

asr1k-io-internal

|

"Consult the documentation and ensure supported " "transceivers and plugged into the SPA"

|

ASR1000_SPA_ETHER_LC-3-NP_HW_SW_MISMATCH

|

3-Error

|

The hardware and software copies of NP client do not match. This indicates reconciliation failure.

|

During reconcilation phase of Minimal Disruptive Restart it is found that the software and hardware copies of a register in phy do not match. This indicates an error and the SPA will be reset as normal and impact traffic.

|

asr1k-ether-lc

|

"Open a case with Cisco Technical Assistance Center for further " "assistance"

|

ASR1000_SPA_ETHER_LC-3-PHY_HW_SW_MISMATCH

|

3-Error

|

The hardware and software copies of a register in the phy for port [dec] do not match. This indicates reconciliation failure.

|

During reconcilation phase of Minimal Disruptive Restart it is found that the software and hardware copies of a register in phy do not match. This indicates an error and the SPA will be reset as normal and impact traffic.

|

asr1k-ether-lc

|

"Open a case with Cisco Technical Assistance Center for further " "assistance"

|

ASR1000_SPA_ETHER-3-HSRPDA_TCAM_REGION_FULL

|

3-Error

|

Failed to add in HSPRDA region for interface [chars]

|

The TCAM HSRPDA table on the SPA is full The specified HSRPDA identifier will not be added to the TCAM table.

|

mcp-io

|

"Try to remove some of the Virtual MAC addresses for the interface by " "command."

|

ASR1000_SPA_ETHER-3-TCAM_QINQ_VLAN_ERROR

|

3-Error

|

Failed to [chars] VLAN outer [dec] inner [dec]-[dec] to/from interface [chars] status = [dec]

|

The access to update the TCAM VLAN filtering table on the SPA failed. The error message indicates the SPA subslot and the affected interface and the VLAN entry that failed.

|

mcp-io

|

LOG_STD_ACTION

|

ASR1000_SPA_ETHER-3-TCAM_QINQ_VLAN_TABLE_FULL

|

3-Error

|

Failed to add VLAN outer [dec] inner [dec]-[dec] to interface [chars]

|

The TCAM VLAN filtering table on the SPA is full. The error message indicates the SPA subslot and the affected interface and the VLAN entry that failed. The specified VLAN identifier will not be added to the TCAM table.

|

mcp-io

|

"Try to remove some of the registered VLANs for the interface by " "changing the interface configuration. To verify the VLAN IDs currently " "in use by an interface enter the <CmdBold>show vlans<NoCmdBold> " "command."

|

ASR1000_SPA_ETHER-3-TCAM_VLAN_ERROR

|

3-Error

|

Failed to [chars] VLAN [dec] to/from interface [chars] status = [dec]

|

The access to update the TCAM VLAN filtering table on the SPA failed. The error message indicates the SPA subslot and the affected interface and the VLAN entry that failed.

|

mcp-io

|

LOG_STD_ACTION

|

ASR1000_SPA_ETHER-3-TCAM_VLAN_TABLE_FULL

|

3-Error

|

Failed to add VLAN [dec] to interface [chars]

|

The TCAM VLAN filtering table on the SPA is full. The error message indicates the SPA subslot and the affected interface and the VLAN entry that failed. The specified VLAN identifier will not be added to the TCAM table.

|

mcp-io

|

"Try to remove some of the registered VLANs for the interface by " "changing the interface configuration. To verify the VLAN IDs currently " "in use by an interface enter the <CmdBold>show vlans<NoCmdBold> " "command."

|

ASR900_PLATFORM-3-BP_AUTH_FAIL

|

3-Error

|

Failed to Authenticate the backplane quack deivice. This device may not be a quacked properly or not CISCO manufactured.

|

During the router boot-up we check if this router is cisco manufactured or not. If this device is not quacked properly or not CISCO manufactured this error is expected.

|

asr900-csl

|

LOG_STD_ACTION

|

ASR900_PLATFORM-3-PUNT_KEEPALIVE_PROP_CREATE_ERR

|

3-Error

|

Failed to create chasfs property [chars] rc=[dec]

|

Failure occured while creating chasfs property

|

asr900-system-rsp3

|

LOG_STD_ACTION

|

ASR900_PLATFORM-3-PUNT_KEEPALIVE_PROP_SET_ERR

|

3-Error

|

Failed to set chasfs property [chars] with [chars] rc=[dec]

|

Failure occured while updating chasfs property

|

asr900-system-rsp3

|

LOG_STD_ACTION

|

ASR900_PROTECTION-3-TDL_MSG_FAIL

|

3-Error

|

Failed to send the protection-physical [chars] TDL msg for protection interface [chars] and member [chars]

|

Whenever there is any error while sending the TDL msg for binding/unbinding a physical controller with UPSR/ACR controller

|

asr900-protection

|

LOG_STD_ACTION

|

ASR900_PTP-3-MSGDISPATCH

|

3-Error

|

Unable to dispatch received TDL message from PTP daemon

|

An unexpected condition has occurred while IOS was trying to dispatch a TDL message received from PTP daemon.

|

asr900-ptp

|

LOG_STD_ACTION

|

ASR900_PTP-3-MSGINITFAIL

|

3-Error

|

Failed to initalize required PTP resource: [chars]

|

During the initialization of the resources required by PTP a failure occured. This has prevented PTP from being activated.

|

asr900-ptp

|

LOG_STD_ACTION

|

ASR900_RP_ATM_SPA-3-ATM_PER_SPA_MAX_VC_LIMIT_REACHED

|

3-Error

|

total active atm vc per ATM SPA reached limitation of [dec]

|

total number of active atm vc per ATM SPA has reached max limit

|

-

|

LOG_STD_ACTION

|

ASR900IM-3-DIFF_IM_INSERTED

|

3-Error

|

[chars] - [chars] in bay [dec]

|

A different IM type has been inserted in the bay which previously had another IM type. If the interfaces were set to default before swap the IM will boot up fine. If not IM will goto Out-of-service state. Kindly insert the previous IM type use hw-module subslot 0/x default and then proceed with the IM swap. If not might need to reload the box for recovery

|

-

|

-

|

ASR900IM-3-INCOMPATIBLE

|

3-Error

|

[chars]-[dec]

|

P1D and onwards Cu IM.... is not backward compatible with P1A/P1B/P1C Cu IM use the same build of Cu IM or reload the router to use the new build.

|

-

|

-

|

ASR900IM-3-INVALID_COMBINATION

|

3-Error

|

[chars] is not allowed in bay [dec] can be supported only in bays [chars]

|

The inserted IM is not supported in the specified subslot given the combination of existing IMs in the chassis.

|

-

|

-

|

ASR900IM-3-INVALID_MODE

|

3-Error

|

[chars] with mode [chars] is not allowed in bay [dec] can be supported only in bays [chars]

|

The inserted IM is not supported in the specified subslot given the combination of existing IMs in the chassis.

|

-

|

-

|

ASR900IM-3-UNSUPPORTED

|

3-Error

|

This Interface Module is not supported in subslot [dec]

|

The inserted IM is not supported in the specified subslot. Kindly check the supported slots for the IM type.

|

-

|

-

|

ASR900IM-3-UNSUPPORTED_DYING_GASP

|

3-Error

|

Command rejected Cannnot co-exist with [chars] present in subslot [dec]. Please retry after removing IM and rebooting.

|

The inserted IM cannot co-exist in the specified subslot after enabling dying gasp internal port. Kindly check the supported slots for the IM type.

|

-

|

-

|

ASR900IM-3-UNSUPPORTED_IPSEC

|

3-Error

|

[chars] will not be operational in subslot [dec] after reboot due to payload encryption support with IPsec license

|

The inserted IM will not be supported in the specified subslot after reboot due to payload encryption support with IPsec license. Kindly check the supported slots for the IM type.

|

-

|

-

|

ASR900IM-3-UNSUPPORTED_PLATFORM

|

3-Error

|

This Interface Module is not supported in [chars] platform

|

The inserted IM is not supported in the specified platform

|

-

|

-

|

ASR900INTF-3-UNSUPPORTED

|

3-Error

|

Interface [chars] is not supported in subslot [dec] by the [chars] module

|

The Interface specified in the error message is not supported in the specified Subslot by the version of the operating system currently running on the system.

|

-

|

-

|

ASR903_CFC-3-PUNT_KEEPALIVE_ERR_ALLOC_CSB

|

3-Error

|

Failed to allocate a csb

|

Can't allocate a csb when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-3-PUNT_KEEPALIVE_ERR_ALLOC_TTY

|

3-Error

|

Failed to allocate a tty

|

Can't allocate a TTY when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-3-PUNT_KEEPALIVE_ERR_OPEN_FILE

|

3-Error

|

Failed to open file: [chars]

|

Failed to open file when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-3-PUNT_KEEPALIVE_ERR_WRITE_TO_FILE

|

3-Error

|

Write to file Id [dec] failed [dec] bytes expected [dec] bytes

|

Write to file failed when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-4-PUNT_KEEPALIVE_ERR_CLOSE_FILE

|

4-Warning

|

Failed to close file with descriptor: [dec]

|

Closing of file failed when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-4-PUNT_KEEPALIVE_ERR_GET_FILE_NAME

|

4-Warning

|

Failed to get file name

|

Could not form a file name when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-4-PUNT_KEEPALIVE_ERR_INV_FILE_ID

|

4-Warning

|

Invalid file descriptor: [dec]

|

Invalid file descriptor was found when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASR903_CFC-4-PUNT_KEEPALIVE_ERR_INV_PARAM

|

4-Warning

|

Invalid parameter: [chars]

|

Invalid parameter was passed when generating punt err log

|

asr903-cfc

|

LOG_STD_ACTION

|

ASYNC_IF-0-DSR_READ_FAIL

|

0-Emergency

|

Failed to read DSR state..

|

Failed to read DSR Data Set Ready state.

|

IIOT_COMPONENT

|

LOG_ERR

|

ASYNC_IF-0-DTR_SET_FAIL

|

0-Emergency

|

Failed to set DTR state..

|

Failed to set DTR Data Terminal Ready state.

|

esr6k3-async

|

LOG_ERR

|

AT-1-NOMEM

|

1-Alert

|

Could not allocate memory for [chars] at line [dec] in [chars]

|

An internal software error occurred.

|

atalk

|

LOG_STD_SH_TECH_ACTION

|

AT-2-ASSERTFAILED

|

2-Critical

|

AppleTalk assertion failed: [chars]

|

The software detected an inconsistency. Although this error is serious the router attempts to continue. AppleTalk processing might be impaired.

|

atalk

|

"Copy the message exactly as it appears note any AppleTalk problems " "you experience and call your technical support representative."

|

AT-3-DOMLOOP

|

3-Error

|

Loop detected on domain [dec] [[chars]]

|

The domain router detected a routing loop. Routing loops are not allowed. The domain router runs a background loop detection process. The domain router starts this process when it receives a new zone list from a domain that is identical to the list in the main routing table and whose network range length matches that in this list. The loop detection process sends several AppleTalk NBP loopback packets. When one of these packets is received on an interface that does not belong to the original domain the domain router first shuts off all the domains involved in the loop and then shuts off all the interfaces in these domains. The loop detection does not catch all types of loops. It is your responsibility to make sure that no loop exists.

|

atalk

|

"Disable the cause of the routing loop. Then use the clear appletalk " "command to restart the interfaces involved."

|

AT-3-DOMOVERFLOW

|

3-Error

|

Remap range overflow for [chars] domain [dec]

|

The remap range overflowed. If a network range cannot fit inside the

|

atalk

|

"Use the appletalk domain remap-range command to increase the remapping " "range. Then restart the interfaces."

|

AT-3-INVNBPCMD

|

3-Error

|

Invalid NBPtest command [chars]

|

An unrecognized command was specified in the Name Binding Protocol NBP test facility.

|

atalk

|

"Enter a valid command."

|

AT-3-NOBESTPATH

|

3-Error

|

Could not compute best path for network %#A

|

A path to the specified network could not be found.

|

atalk

|

"Use the show appletalk route command to verify that a path to the " "specified network exists. If it does copy the error message exactly " "as it appears and report it along with the output of the show " "appletalk route command to your technical support representative."

|

AT-3-NOROUTE

|

3-Error

|

No route to destination [atalk_address]

|

You attempted to remove a route from the routing table by issuing the clear appletalk route command. The command failed because the route was on a directly connected interface that is it was created when you configured the router.

|

atalk

|

"Remove the route by reconfiguring the directly connected interface " "with which it is associated."

|

AT-3-NOSOCKET

|

3-Error

|

[chars]: client tried to open socket but failed

|

-

|

-

|

-

|

AT-3-NOSUCHNBR

|

3-Error

|

No such neighbor %#a

|

You specified a nonexistent neighbor address in a show appletalk neighbor or clear appletalk neighbor.

|

atalk

|

"Specify a valid neighbor address that is one that appears in the " "output of the show appletalk neighbor command."

|

AT-3-NOTRUNNING

|

3-Error

|

AppleTalk not running

|

An AppleTalk interface that was previously shut down was restarted.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-3-NOVIRTUAL

|

3-Error

|

[chars]: client tried to connect but no virtual network is declared

|

A hardware or software error occurred.

|

atalk

|

"Copy the error message exactly as it appears and report it to your " "technical support representative."

|

AT-3-OUTOFSYNC

|

3-Error

|

[chars]: AURP connection out of sync...terminating

|

The router detected a conflicting cable range. A router is configured with a cable range that overlaps with an existing range but does not match the entry exactly.

|

aurp

|

"Use the show appletalk command to identify the overlapped cable range " "and then reconfigure the misconfigured router."

|

AT-3-SUBROUTINE_ERROR

|

3-Error

|

AppleTalk error: [chars]

|

An internal error occurred. Specifically a programming assertion in the AppleTalk networking code was violated.

|

atalk

|

LOG_STD_ACTION

|

AT-4-MACIPBADCONF

|

4-Warning

|

[chars]: MacIP inoperable configuration [inet]

|

If the appletalk event-logging command is configured this message appears on the console when a MacIP server cannot begin or recover operations because of an invalid IP address configuration. This condition only occurs when the configured MacIP server's IP address is not valid on the same cable of any operable IP interface. The AppleTalk zone served by the MacIP server replaces the zone specified in the appletalk zone command. The IP address configured on the MacIP server replaces the IP address configured by the ip address command. When this error occurs the MacIP configuration is considered invalid and is deleted.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-4-MACIPNOCABLE

|

4-Warning

|

[chars]: MacIP inoperable IP interface [inet]

|

If the appletalk event-logging command is configured this message appears on the console when a MacIP server can no longer operate due to a change in the condition of the IP interface it serves. This condition can occur if IP routing is shut down on the interface or the IP address of the interface is changed so that the MacIP server's IP address is no longer valid on the same cable. The AppleTalk zone served by the MacIP server replaces the zone specified in the appletalk zone command. The IP address configured on the MacIP server replaces the IP address configured by the ip address command.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-5-COMPATERR1

|

5-Notice

|

[chars]: AppleTalk internet compatibility mode required by %#a

|

Although this router has neighbors that require your internetwork to observe compatibility rules AppleTalk has learned of a route that has a cable range greater than 1. This condition can cause node inconsistencies on your AppleTalk network.

|

atalk

|

"Upgrade the routers that support only the original AppleTalk " "specification. In the meantime observe the compatibility rules " "for AppleTalk Phase 1 and Phase 2 routers."

|

AT-5-FDDICOMPAT

|

5-Notice

|

AppleTalk FDDI neighbor %#a using obsolete FDDI addressing

|

An attempt was made to configure an interface to have the same or a conflicting AppleTalk address or cable range as another interface on the same router.

|

atalk

|

"Verify that you are not specifying an AppleTalk address or cable range " "used previously on this router and reconfigure the interface."

|

AT-5-NOSUCHROUTE

|

5-Notice

|

No such route [dec]

|

You specified a nonexistent route in a show appletalk route or clear appletalk route command.

|

atalk

|

"Specify a valid route that is one that appears in the output of the " "show appletalk route command."

|

AT-5-PATHCHANGE

|

5-Notice

|

Route to %#A is now using path of type [chars] on [chars] via %#a

|

The path to a network changed because either the old path went down or the new path was better.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-5-RTMPSTATE

|

5-Notice

|

[chars]: RTMP path to %#A via %#a now in [chars] state metric [dec] [dec] hops

|

A new AppleTalk path has been learned. The message indicates the source of the path its distance in hops its metric and the type of path.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-BADROUTE

|

6-Information

|

Route to %#A has gone bad

|

The system did not detect a route within the required timeout period. Therefore the route is marked as bad. A network might have become unreachable for some reason perhaps because of a broken connection. This message does not necessarily indicate an error condition.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-MACIPDOWN

|

6-Information

|

[chars]: MacIP server shutting down [inet]

|

If the appletalk event-logging command is configured this message appears on the console when a MacIP server is no longer operational for any reason. MacIP servers shut down in response to MacIP configuration changes or errors or a change in the condition or configuration of an AppleTalk or IP interface for which the MacIP server is providing service. The AppleTalk zone served by the MacIP server replaces the zone specified in the appletalk zone command. The IP address configured on the MacIP server replaces the IP address configured by the ip address command.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-MACIPUP

|

6-Information

|

[chars]: MacIP server operational [inet]

|

If the appletalk event-logging command is configured this message appears on the console when a MacIP server is fully initialized and is ready to accept client requests. The AppleTalk zone served by the MacIP server replaces the zone specified in the appletalk zone command. The IP address configured on the MacIP server replaces the IP address configured by the ip address command.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-NBRDELETED

|

6-Information

|

Neighbor entry for %#a deleted

|

The clear appletalk neighbor command displays this command when it completes successfully.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-PATHDEL

|

6-Information

|

[chars]: AppleTalk [chars] path to %#A via %#a has been deleted

|

An AppleTalk node sent a GetNet Info request to this router specifying an invalid network number for the source of the GetNet Info request. This situation occurs when an AppleTalk end node is moved to another network and is therefore misconfigured for the current network.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-6-REGPENDING

|

6-Information

|

NBP registration of [chars] at [[chars]] pending

|

A name registration call is being performed.

|

atalk

|

LOG_STD_NO_ACTION

|

AT-7-BUGREPORT

|

7-Debug

|

AppleTalk bug: [chars]

|

The software detected an unexpected condition. The router takes corrective action and continues.

|

atalk

|

"Copy the message exactly as it appears note any AppleTalk problems " "you experience and call your technical support representative."

|

AT-7-DEBUGMSG

|

7-Debug

|

AppleTalk debug: [chars]

|

This message is generated by a debug command and provides additional information about an AppleTalk condition.

|

atalk

|

"Copy the message exactly as it appears note any AppleTalk problems " "you experience and call your technical support representative."

|

ATA-3-ATA_STATUS_ERROR

|

3-Error

|

Error occurred while querying the status of ATA device. Return: [dec] stat_reg: 0x[hec]

|

An error occurred while querying the status of ATA device. Device not responding

|

ata-filesystem

|

"Replace the new ATA device and retry the operation. " "If the problem persists " "1 Run 'show tech' command."

|

ATA-6-ATA_STATUS_TIMEOUT

|

6-Information

|

Timeout occurred while querying the status of ATA device. Status returned :0x[hec] event: [dec]

|

A timeout occurred while querying the status of ATA device.

|

-

|

"Replace the new ATA device and retry the operation. " "If the problem persists " "1 Run 'show tech' command."

|

ATM-1-ISSU_NOMEMORY

|

1-Alert

|

msgtxt_nomemory

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

atmcommon

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

ATM-1-ISSU_NOMEMORY

|

1-Alert

|

msgtxt_nomemory

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

atmcommon

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

ATM-1-NOPUSRAM

|

1-Alert

|

Unit [dec] not enough interface memory

|

The specified ATM interface hardware has run out of interface memory.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATM-1-NOPUSRAM

|

1-Alert

|

Unit [dec] not enough interface memory

|

The specified ATM interface hardware has run out of interface memory.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATM-2-FAILATMSWDB

|

2-Critical

|

Fail malloc atm_swdb at [chars]

|

System memory exhaustion caused an internal software error in the ATM subsystem.

|

-

|

"If the system exhibits any unexpected behavior as a result of " "this memory exhaustion it may need to be reset to clear the error." LOG_STD_REDUCE_ACTION

|

ATM-2-FAILATMSWDB

|

2-Critical

|

Fail malloc atm_swdb at [chars]

|

System memory exhaustion caused an internal software error in the ATM subsystem.

|

-

|

"If the system exhibits any unexpected behavior as a result of " "this memory exhaustion it may need to be reset to clear the error." LOG_STD_REDUCE_ACTION

|

ATM-3-ATM_WAVL_TREE_ERROR

|

3-Error

|

ATMNode1 [chars] VCD [dec] [dec]/[dec] Node2 [chars] VCD [dec] [dec]/[dec]

|

A software error occured.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ATM_WAVL_TREE_ERROR

|

3-Error

|

ATMNode1 [chars] VCD [dec] [dec]/[dec] Node2 [chars] VCD [dec] [dec]/[dec]

|

A software error occured.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-FAILCREATEVC

|

3-Error

|

ATM failed to create VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-FAILCREATEVC

|

3-Error

|

ATM failed to create VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-FAILREMOVESERVICEPOLICYONATMVC

|

3-Error

|

ATM failed to remove service policy on VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

The DSL line rate has been changed for the PVC to support the guaranteed bandwidth configured for the virtual circuits.

|

atmcommon

|

LOG_STD_ACTION

|

ATM-3-FAILREMOVESERVICEPOLICYONATMVC

|

3-Error

|

ATM failed to remove service policy on VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

The DSL line rate has been changed for the PVC to support the guaranteed bandwidth configured for the virtual circuits.

|

atmcommon

|

LOG_STD_ACTION

|

ATM-3-FAILREMOVEVC

|

3-Error

|

ATM failed to remove VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-FAILREMOVEVC

|

3-Error

|

ATM failed to remove VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-ILMIINTERNALERR

|

3-Error

|

[chars] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ILMIINTERNALERR

|

3-Error

|

[chars] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ILMISYNCINTERNERR

|

3-Error

|

[chars] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ILMISYNCINTERNERR

|

3-Error

|

[chars] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ILMISYNCINTFERR

|

3-Error

|

[chars] [%08X=[chars]] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ILMISYNCINTFERR

|

3-Error

|

[chars] [%08X=[chars]] [chars]:[dec]

|

Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ISSU_SENDFAILED

|

3-Error

|

\nATM ISSU: send message failed rc = [dec]\n

|

The sending of a message has failed.

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-ISSU_SENDFAILED

|

3-Error

|

\nATM ISSU: send message failed rc = [dec]\n

|

The sending of a message has failed.

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-3-MLPDEQUEUE

|

3-Error

|

MLPPP failed CosQ=[hec] MLP=[hec] OQDQ=[hec] [hec] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-MLPDEQUEUE

|

3-Error

|

MLPPP failed CosQ=[hec] MLP=[hec] OQDQ=[hec] [hec] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-MLPOATM_ERROR

|

3-Error

|

MLPoATM not configured properly on \n\ Link [chars] Bundle [chars] :[chars]

|

The configuration of MLPPP-over-ATM MLPoATM on the ATM PVC is either incorrect or incomplete.

|

atmcommon

|

"Ensure that the service policy has been attached to " "the Virtual Template and that the queueing strategy on the ATM interface " "is per VC queueing and queueing algorithm is FIFO. To verify the " "configuration use the <CmdBold>show inteface atm <noCmdBold> and " "<CmdBold>show running-config virtual-template<noCmdBold> commands."

|

ATM-3-MLPOATM_ERROR

|

3-Error

|

MLPoATM not configured properly on \n\ Link [chars] Bundle [chars] :[chars]

|

The configuration of MLPPP-over-ATM MLPoATM on the ATM PVC is either incorrect or incomplete.

|

atmcommon

|

"Ensure that the service policy has been attached to " "the Virtual Template and that the queueing strategy on the ATM interface " "is per VC queueing and queueing algorithm is FIFO. To verify the " "configuration use the <CmdBold>show inteface atm <noCmdBold> and " "<CmdBold>show running-config virtual-template<noCmdBold> commands."

|

ATM-3-OUT_OF_VCDS

|

3-Error

|

ATM failed to create VC on Interface [chars]

|

The ATM subsystem ran out of internal resources necessary to create a new virtual circuit. This may indicate a software error.

|

-

|

LOG_STD_ACTION

|

ATM-3-OUT_OF_VCDS

|

3-Error

|

ATM failed to create VC on Interface [chars]

|

The ATM subsystem ran out of internal resources necessary to create a new virtual circuit. This may indicate a software error.

|

-

|

LOG_STD_ACTION

|

ATM-3-OVERSUBSCRIBED

|

3-Error

|

Interface [chars]: Total [chars] allocation [dec][chars] exceeded maximum [chars] of [dec][chars].

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

ATM-3-OVERSUBSCRIBED

|

3-Error

|

Interface [chars]: Total [chars] allocation [dec][chars] exceeded maximum [chars] of [dec][chars].

|

A software or hardware error occurred.

|

-

|

LOG_STD_ACTION

|

ATM-3-PPPOEOA_VCFLAG

|

3-Error

|

ATM: [chars] PVC [dec]/[dec] : Error in PPPoE flag

|

The ATM PVC PPPoE flag is still set while it should not be set. ATM uses a flag to indicate whether or not it should process PPPoE frames. In some rare conditions the flag can still be set for ATM to process PPPoE frames while it should not be. This condition can cause PPPoE frames to be processed when they should be dropped.

|

atmcommon

|

"In most cases no action is required as the system will set the flag " "so that ATM will not process PPPoE frames and the system " "will continue to operate normally. However If the ATM PVC " "specified in the error message is repeatedly experiencing problems " "involving PPPoE unconfigure all commands under the PVC " "and remove and then reconfigure the PVC. Enter the " "<CmdBold>interface atm<NoCmdBold> interface.subinterface-number " "command in global configuration mode to enter atm interface " "configuration mode. Then specify the PVC you would like to " "unconfigure and enter the <CmdBold>no encapsulation<NoCmdBold> " "command. Specify the PVC you just unconfigured then reconfigure " "the PVC using the <CmdBold>encapsulation<NoCmdBold> command."

|

ATM-3-PPPOEOA_VCFLAG

|

3-Error

|

ATM: [chars] PVC [dec]/[dec] : Error in PPPoE flag

|

The ATM PVC PPPoE flag is still set while it should not be set. ATM uses a flag to indicate whether or not it should process PPPoE frames. In some rare conditions the flag can still be set for ATM to process PPPoE frames while it should not be. This condition can cause PPPoE frames to be processed when they should be dropped.

|

atmcommon

|

"In most cases no action is required as the system will set the flag " "so that ATM will not process PPPoE frames and the system " "will continue to operate normally. However If the ATM PVC " "specified in the error message is repeatedly experiencing problems " "involving PPPoE unconfigure all commands under the PVC " "and remove and then reconfigure the PVC. Enter the " "<CmdBold>interface atm<NoCmdBold> interface.subinterface-number " "command in global configuration mode to enter atm interface " "configuration mode. Then specify the PVC you would like to " "unconfigure and enter the <CmdBold>no encapsulation<NoCmdBold> " "command. Specify the PVC you just unconfigured then reconfigure " "the PVC using the <CmdBold>encapsulation<NoCmdBold> command."

|

ATM-3-REJECTVC

|

3-Error

|

ATM failed to create VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-REJECTVC

|

3-Error

|

ATM failed to create VCVCD=[dec] VPI=[dec] VCI=[dec] on Interface [chars] Cause of the failure: [chars]

|

-

|

-

|

-

|

ATM-3-UNSUPPORTED_QOS_PARAMS

|

3-Error

|

ATM failed to create VC on Interface [chars]

|

Either the configuration contains invalid traffic shaping parameters or the software ran out of rate queues.

|

-

|

"Check the configuration for errors."

|

ATM-3-UNSUPPORTED_QOS_PARAMS

|

3-Error

|

ATM failed to create VC on Interface [chars]

|

Either the configuration contains invalid traffic shaping parameters or the software ran out of rate queues.

|

-

|

"Check the configuration for errors."

|

ATM-4-ILMICONFIGCHANGE

|

4-Warning

|

ILMI[chars]: Restarting ATM signalling and ILMI. Peer Configuration change detected.

|

Configuration of adjacent peer device has been changed.

|

-

|

"Wait for the interface to restart itself."

|

ATM-4-ILMICONFIGCHANGE

|

4-Warning

|

ILMI[chars]: Restarting ATM signalling and ILMI. Peer Configuration change detected.

|

Configuration of adjacent peer device has been changed.

|

-

|

"Wait for the interface to restart itself."

|

ATM-4-ILMIKEEPALIVEFAIL

|

4-Warning

|

ILMI[chars]: Restarting ATM signalling and ILMI. Keepalive failure detected.

|

Adjacent peer device is not responding to ILMI Keepalive polling.

|

-

|

"Check the connection of the ATM interface and the status of the " "adjacent peer device. Correct them if neccessary. Wait and check " "if ILMI Keepalive comes up again. If the problem persists " "copy this warning message exactly as it appears and report it to " "your technical support representative."

|

ATM-4-ILMIKEEPALIVEFAIL

|

4-Warning

|

ILMI[chars]: Restarting ATM signalling and ILMI. Keepalive failure detected.

|

Adjacent peer device is not responding to ILMI Keepalive polling.

|

-

|

"Check the connection of the ATM interface and the status of the " "adjacent peer device. Correct them if neccessary. Wait and check " "if ILMI Keepalive comes up again. If the problem persists " "copy this warning message exactly as it appears and report it to " "your technical support representative."

|

ATM-4-ILMISYNCINTFWARN

|

4-Warning

|

[chars] [%08X=[chars]] [chars]:[dec]

|

Recoverable Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-ILMISYNCINTFWARN

|

4-Warning

|

[chars] [%08X=[chars]] [chars]:[dec]

|

Recoverable Internal Error see message occurs during ILMI Primary to Secondary Sync

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-ISSU_INCOMPATIBLE

|

4-Warning

|

\natm-issu-compat: returned FALSE

|

The compatibility checking has failed

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-ISSU_INCOMPATIBLE

|

4-Warning

|

\natm-issu-compat: returned FALSE

|

The compatibility checking has failed

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-ISSU_XFORM

|

4-Warning

|

\n[chars]: failed rc=[chars]

|

The transform has failed.

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-ISSU_XFORM

|

4-Warning

|

\n[chars]: failed rc=[chars]

|

The transform has failed.

|

atmcommon

|

LOG_STD_SH_TECH_ACTION

|

ATM-4-MTUCALLMISMATCH

|

4-Warning

|

Call from: \n ATM NSAP - [chars]\n has mismatched PDU size - forward size is [dec]\n - backward size is [dec]\n int [chars] PDU size [chars] [chars]

|

The calling or called party has a maximum transmission unit MTU size

|

-

|

"Either change the configured MTU size on the current interface to that " "of the caller's or called party's interface or change the caller's or " "called party's interface to match the current interface."

|

ATM-4-MTUCALLMISMATCH

|

4-Warning

|

Call from: \n ATM NSAP - [chars]\n has mismatched PDU size - forward size is [dec]\n - backward size is [dec]\n int [chars] PDU size [chars] [chars]

|

The calling or called party has a maximum transmission unit MTU size

|

-

|

"Either change the configured MTU size on the current interface to that " "of the caller's or called party's interface or change the caller's or " "called party's interface to match the current interface."

|

ATM-4-STUCK_VCD

|

4-Warning

|

clearing stuck VCD [dec] from map on [chars]

|

A SVC map entry has a stuck VCD attached to it which has been previously cleared in the driver.

|

-

|

"No action required as the stuck VCD condition is detected " "and cleared."

|

ATM-4-STUCK_VCD

|

4-Warning

|

clearing stuck VCD [dec] from map on [chars]

|

A SVC map entry has a stuck VCD attached to it which has been previously cleared in the driver.

|

-

|

"No action required as the stuck VCD condition is detected " "and cleared."

|

ATM-4-UNMATCHUNIVERSION

|

4-Warning

|

[dec]/[dec]/[dec]:[dec]: [chars]. Please verify peer UNI version

|

The ATM peer equipment appears to be running an old version of ATM UNI. Communication with it is not possible.

|

-

|

"The peer equipment needs to be upgraded in " "order to communicate with this system."

|

ATM-4-UNMATCHUNIVERSION

|

4-Warning

|

[dec]/[dec]/[dec]:[dec]: [chars]. Please verify peer UNI version

|

The ATM peer equipment appears to be running an old version of ATM UNI. Communication with it is not possible.

|

-

|

"The peer equipment needs to be upgraded in " "order to communicate with this system."

|

ATM-4-VPIVCIRANGE

|

4-Warning

|

VPI/VCI range parameters are dis-joint on [chars]

|

MinSvccVci > MaxVci after negotiation with the peer through ILMI.

|

-

|

"Disable auto-cinfiguration on both sides and change the " "port configuration appropriately so that SVCCs can be setup."

|

ATM-4-VPIVCIRANGE

|

4-Warning

|

VPI/VCI range parameters are dis-joint on [chars]

|

MinSvccVci > MaxVci after negotiation with the peer through ILMI.

|

-

|

"Disable auto-cinfiguration on both sides and change the " "port configuration appropriately so that SVCCs can be setup."

|

ATM-5-ATMSOFTSTART

|

5-Notice

|

Restarting ATM signalling and ILMI on [chars].

|

The command just entered causes ATM Soft Restart.

|

-

|

"Stand by and let ATM Signalling and ILMI to restart."

|

ATM-5-ATMSOFTSTART

|

5-Notice

|

Restarting ATM signalling and ILMI on [chars].

|

The command just entered causes ATM Soft Restart.

|

-

|

"Stand by and let ATM Signalling and ILMI to restart."

|

ATM-5-ILMIACCFILTER

|

5-Notice

|

New access filter setting will be applied to registration of new addresses on [chars].

|

The command just entered sets up new ilmi access filter for address registration. It only affects new addresses to be registered. The addresses already registered will not be affected.

|

-

|

"Enter the shutdown and no shutdown commands on this interface to " "restart address registration if need to remove addresses already " "registered but not permitted by the new access filter."

|

ATM-5-ILMIACCFILTER

|

5-Notice

|

New access filter setting will be applied to registration of new addresses on [chars].

|

The command just entered sets up new ilmi access filter for address registration. It only affects new addresses to be registered. The addresses already registered will not be affected.

|

-

|

"Enter the shutdown and no shutdown commands on this interface to " "restart address registration if need to remove addresses already " "registered but not permitted by the new access filter."

|

ATM-5-ILMIADDREG

|

5-Notice

|

Address registration on [chars] is enabled.

|

The command just entered enables atm address registration.

|

-

|

"No action required."

|

ATM-5-ILMIADDREG

|

5-Notice

|

Address registration on [chars] is enabled.

|

The command just entered enables atm address registration.

|

-

|

"No action required."

|

ATM-5-ILMIDEFACCFILTER

|

5-Notice

|

New global default access filter setting will be applied to registration of new addresses on interfaces using global default access filter.

|

The command just entered sets up new global default access filter for addres registration. It only affects new addresses to be registered on interfaces using the global default. The addresses already registered will not be affected.

|

-

|

"Enter the shutdown and no shutdown commands on desired " "interfaces to restart address registration if need to remove addresses " "already registered but not permitted by the new global " "default access filter."

|

ATM-5-ILMIDEFACCFILTER

|

5-Notice

|

New global default access filter setting will be applied to registration of new addresses on interfaces using global default access filter.

|

The command just entered sets up new global default access filter for addres registration. It only affects new addresses to be registered on interfaces using the global default. The addresses already registered will not be affected.

|

-

|

"Enter the shutdown and no shutdown commands on desired " "interfaces to restart address registration if need to remove addresses " "already registered but not permitted by the new global " "default access filter."

|

ATM-5-ILMIINTFREDUNDENCY

|

5-Notice

|

ILMI[chars]: [chars]

|

Informational Message for ILMI Redundency Support

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-5-ILMIINTFREDUNDENCY

|

5-Notice

|

ILMI[chars]: [chars]

|

Informational Message for ILMI Redundency Support

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-5-ILMIREDUNDENCY

|

5-Notice

|

[chars]

|

Informational Message for ILMI Redundency Support

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-5-ILMIREDUNDENCY

|

5-Notice

|

[chars]

|

Informational Message for ILMI Redundency Support

|

as

|

LOG_STD_SH_TECH_ACTION

|

ATM-5-UPDOWN

|

5-Notice

|

Interface [chars] Changing autovc [dec]/[dec] to [chars]

|

The ATM Auto VC is either created removed activated \n\ or deactivated.

|

-

|

"No action required if status change is intended\n\ otherwise the cause for status change may deserve to be noticed.\n\ The shut and no shut CLI command deactivates/activates VC."

|

ATM-5-UPDOWN

|

5-Notice

|

Interface [chars] Changing autovc [dec]/[dec] to [chars]

|

The ATM Auto VC is either created removed activated \n\ or deactivated.

|

-

|

"No action required if status change is intended\n\ otherwise the cause for status change may deserve to be noticed.\n\ The shut and no shut CLI command deactivates/activates VC."

|

ATM-6-AUTOPPP

|

6-Information

|

ATM[chars]: VCVCD=[dec] VPI=[dec] VCI=[dec] Auto Detected Encap Type is [chars].

|

ATM VC AutoPPP Encapsulation Type has been changed automatically`.

|

atmcommon

|

"don't do anything."

|

ATM-6-AUTOPPP

|

6-Information

|

ATM[chars]: VCVCD=[dec] VPI=[dec] VCI=[dec] Auto Detected Encap Type is [chars].

|

ATM VC AutoPPP Encapsulation Type has been changed automatically`.

|

atmcommon

|

"don't do anything."

|

ATM-6-ILMIAUTOCFGALREADY

|

6-Information

|

ILMI[chars]: Auto-configuration already enabled.

|

Atm auto-configuration has been enabled already. 'atm auto-configuration' command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-ILMIAUTOCFGALREADY

|

6-Information

|

ILMI[chars]: Auto-configuration already enabled.

|

Atm auto-configuration has been enabled already. 'atm auto-configuration' command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-ILMIAUTOCFGENABLEERR

|

6-Information

|

ILMI[chars]: Auto-configuration cannot be enabled.

|

Auto-configuration cannot be enabled if there are some conflicting configuration on an interface. Like if there are VCs with vpi > 255 auto-configuration cannot be done till these VCs are removed as with auto-configuration enabled vpi > 255 cannot be supported.

|

-

|

"Undo the conflicting configuration on the interface for " "this command to succeed."

|

ATM-6-ILMIAUTOCFGENABLEERR

|

6-Information

|

ILMI[chars]: Auto-configuration cannot be enabled.

|

Auto-configuration cannot be enabled if there are some conflicting configuration on an interface. Like if there are VCs with vpi > 255 auto-configuration cannot be done till these VCs are removed as with auto-configuration enabled vpi > 255 cannot be supported.

|

-

|

"Undo the conflicting configuration on the interface for " "this command to succeed."

|

ATM-6-ILMINOAUTOCFG

|

6-Information

|

ILMI[chars]: Auto-configuration is disabled current

|

The command just entered causes auto-configuration to be disabled the most recently entered interface parameters will be used at next interface restart.

|

-

|

"Be aware of what parameteres have been configured."

|

ATM-6-ILMINOAUTOCFG

|

6-Information

|

ILMI[chars]: Auto-configuration is disabled current

|

The command just entered causes auto-configuration to be disabled the most recently entered interface parameters will be used at next interface restart.

|

-

|

"Be aware of what parameteres have been configured."

|

ATM-6-ILMINOAUTOCFGALREADY

|

6-Information

|

ILMI[chars]: Auto configuration already disabled.

|

Atm auto-configuration has been enabled already. 'no atm auto-configuration' command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-ILMINOAUTOCFGALREADY

|

6-Information

|

ILMI[chars]: Auto configuration already disabled.

|

Atm auto-configuration has been enabled already. 'no atm auto-configuration' command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-ILMITERMINATINGPORT

|

6-Information

|

ILMI[chars]: This command does not apply to internal terminating port.

|

Internal terminating does not need to be configured with this command. The command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-ILMITERMINATINGPORT

|

6-Information

|

ILMI[chars]: This command does not apply to internal terminating port.

|

Internal terminating does not need to be configured with this command. The command just entered is ignored.

|

-

|

"No action required."

|

ATM-6-PVC_STATE_CHANGE

|

6-Information

|

ATM[chars]: PVCVCD=[dec] VPI=[dec] VCI=[dec] state changed to [chars].

|

ATM PVC status has changed.

|

-

|

LOG_NO_ACTION

|

ATM-6-PVC_STATE_CHANGE

|

6-Information

|

ATM[chars]: PVCVCD=[dec] VPI=[dec] VCI=[dec] state changed to [chars].

|

ATM PVC status has changed.

|

-

|

LOG_NO_ACTION

|

ATMCORE_RED-2-INTERNAL_CRITICAL

|

2-Critical

|

[chars]

|

The ATM core redundancy subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE_RED-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

The ATM core redundancy subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE_RED-4-INTERNAL_WARNING

|

4-Warning

|

[chars]

|

The ATM core redundancy subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE-2-INTERNAL_CRITICAL

|

2-Critical

|

[chars]

|

The ATM core subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE-3-INTERNAL_ERROR

|

3-Error

|

[chars]

|

The ATM core subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE-4-ATM_SYS_ERROR

|

4-Warning

|

[chars]

|

The ATM core subsystem encountered an internal software error. The error message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMCORE-4-CONFIG_ERROR

|

4-Warning

|

Configuration Error: [chars]

|

This message indicates a configuration error. The message will display more specific information about the problem location.

|

-

|

"Change the configuration to correct the error."

|

ATMCORE-4-INTERNAL_WARNING

|

4-Warning

|

[chars]

|

This warning is generated by the ATM core subsystem to the user. This could arise because the user request may not be granted due to some existing configuration on the device. This message serves as an alert to the user. This message contains text which can be used to help identify the nature of the problem.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_CUG_DELETE_FAILED

|

3-Error

|

ATMSIG[chars]

|

A software error occurred during removal of a member from a\n\ closed user group. Other error messages appearing\n\ immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_CUG_INSERT_FAILED

|

3-Error

|

ATMSIG[chars]

|

A software error occurred during addition of a member to a\n\ closed user group. Other error messages appearing\n\ immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_LISTEN_FAILED_DUP

|

3-Error

|

Duplicate LISTEN by [chars] for existing NSAP [chars] owned by [chars]

|

An application attempted to either LISTEN on an NSAP owned by \n\ another application or to LISTEN for the same NSAP twice

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_PRTY_DELETE_FAILED

|

3-Error

|

ATMSIG[chars] [dec][dec] - %04d/%02d avl prty del failed:svc 0x[hec] party 0x[hec]

|

A software error occurred during removal of a party from a\n\ point-to-multipoint call. Other error messages appearing \n\ immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_PRTY_INSERT_FAILED

|

3-Error

|

ATMSIG[chars] [dec][dec] - %04d/%02d avl prty ins failed:svc 0x[hec] party 0x[hec]

|

A software error occurred during addition of a party to a\n\ point-to-multipoint call. Other error messages appearing\n\ immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_SVC_DELETE_FAILED

|

3-Error

|

ATMSIG[chars] [dec][dec] - %04d/%02d SVC wavl del failed:svc 0x[hec]

|

A software error occurred during closure of an SVC. Other error\n\ messages appearing immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ATMSIG_SVC_INSERT_FAILED

|

3-Error

|

ATMSIG[chars] [dec][dec] - %04d/%02d SVC wavl ins failed:svc 0x[hec]

|

A software error occurred during creation of an SVC. Other error\n\ messages appearing immediately prior to this one may be related.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-DBINITFAIL

|

3-Error

|

Signalling control block initialization failure [chars]

|

An internal software or resource error occurred

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-ENQFAIL

|

3-Error

|

process_enqueue failed [chars]

|

An internal software error occurred while handling a user request.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-FAIL1STHALFLEG

|

3-Error

|

1st halfLeg failed [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-FAIL2NDHALFLEG

|

3-Error

|

2nd halfLeg failed [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-FAILASSERT

|

3-Error

|

Assertion failed: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-FAILHALFLEGREM

|

3-Error

|

halfLeg removal failed [chars]

|

An internal software error occurred. This message should only\n\ be displayed when verbose debugging is enabled for an SVC.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-FAILXCONN

|

3-Error

|

Xconnect failed [chars]

|

An internal software error occurred during installation of an\n\ SVC cross-connect.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-INVPNNIMSG

|

3-Error

|

Invalid msg from routing/pnni : [chars]

|

This message indicates an error in the PNNI routing subsystem.\n\ It could be caused by an internal software error or by bad\n\ control information received from peer equipment. The message\n\ will contain additional information that can help locate the\n\ cause. Any message with 'NULL' probably indicates a problem\n\ with this system others probably point at the peer equipment.

|

-

|

"Check this system and the peer equipment for any obvious errors. " LOG_STD_RECUR_ACTION

|

ATMSIG-3-NOCALLREF

|

3-Error

|

Cannot find a Callref value to allocate: [chars]

|

This indicates an internal software error probably including\n\ memory exhaustion.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-NOSVC

|

3-Error

|

no SVC [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSIG-3-PNNI_TRACE_INTERNAL

|

3-Error

|

[chars]

|

An internal software error or unexpected condition occured during\n\ PNNI Connection/Path Trace related processing

|

-

|

-

|

ATMSIG-4-CONFIG_ERROR

|

4-Warning

|

Configuration Error: [chars] [chars]

|

This message indicates a configuration error in the ATM Signaling\n\ subsystem. The message will display more specific information\n\ about the problem location.

|

-

|

"Change the configuration to correct the error."

|

ATMSPA-2-INITFAIL

|

2-Critical

|

[chars] - Init Failed return code: [dec]

|

The SPA failed to complete hardware initialization. One of the devices in the SPA failed to initialize successfully. Information about the failed device is specified in the message text on the console or in the system log.

|

-

|

"Please power down and reseat the indicated SPA card. If the condition " "persists copy the error message exactly as it appears. Next research " "and attempt to resolve the issue using the SPA hardware troubleshooting " "documentation as well as the tools and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ATMSPA-3-ATM_SPA_AUTOVC_FAIL

|

3-Error

|

[chars]: atm autovc discovery configuration failed reason: [chars]

|

A command to configure the atm autovc discovery on an atm interface has failed

|

spa-atm-all

|

LOG_STD_ACTION

|

ATMSPA-3-DATA_ERROR

|

3-Error

|

[chars] Error 0x[hec] [chars]

|

A datapath protocol violation or sequence error has been detected.

|

-

|

"The message text on the console or in the " "system log provides more information " "on the specific nature of the error. " LOG_STD_SH_TECH_ACTION

|

ATMSPA-3-FATAL_ERROR

|

3-Error

|

occurred on [chars]. Resetting SPA

|

The SPA has been reset due to a critical error in one of its devices. The error could either be a single occurrence of an event or multiple occurrences within a period of time. The message text on the console or in the system log provides more information on the specific nature of the error.

|

spa-atm-all

|

"If the SPA is reset more than once copy the error " "message exactly as it appears. Next research and attempt to resolve the " "issue using the SPA hardware troubleshooting documentation as well " "as the tools and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ATMSPA-3-FPD_VER_DEPENDENCY_NOTE

|

3-Error

|

Cannot perform the requested FPD update operation because [chars] in subslot [dec]/[dec] has incompatible HW version [dec].[dec] with FPD image version [dec].[dec] for FPD ID [dec]. Only image version greater than [dec].[dec] can be used in the update operation of [chars] with HW version greater than [dec].[dec].

|

The version of the FPD image from the FPD image bundle or package is not compatible with the HW version of the target card

|

spa-atm-all

|

LOG_STD_ACTION

|

ATMSPA-3-GEN_ERROR

|

3-Error

|

[chars] Error 0x[hec] [chars]

|

The specified error has been detected.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSPA-3-HW_ERROR

|

3-Error

|

[chars] Error 0x[hec] [chars]

|

The specified hardware error has been detected.

|

-

|

"The message text on the console or in the " "system log provides more information " "on the specific nature of the error. " LOG_STD_SH_TECH_ACTION

|

ATMSPA-3-KEEPALIVE_FAILURE

|

3-Error

|

occurred on [chars]. Resetting SPA

|

One of the devices of the SPA failed to respond to keepalives due to which SPA has been reset. The message text on the console or in the system log provides more information on which device failed to respond.

|

spa-atm-all

|

"If the SPA is reset more than once copy the error " "message exactly as it appears. Next research and attempt to resolve the " "issue using the SPA hardware troubleshooting documentation as well " "as the tools and utilities provided at " BUG_TOOLKIT "If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " TAC_CASE_OPEN " or contact your Cisco technical " "support representative. Be sure to provide the information you have " "gathered and <cmdBold>show tech-support<nocmdBold> to your support " "representative or attach it to your case"

|

ATMSPA-3-QOS_ALLOC_FAILED

|

3-Error

|

[chars] [chars] [chars]: [dec]

|

Traffic shaping parameters could not be configured because the number of unique shaping parameters that are configured on the PVCs or PVPs in this specified ATM SPA is over the maximum limit. The maximum number of unique shaping parameters that can be configured on the PVCs or PVPs is 4096.

|

spa-atm-all

|

"Ensure that the total number of unique shaping parameters " "that are configured on both PVCs and PVPs does not exceed " "the maximum limit of 4096."

|

ATMSPA-3-SW_ERROR

|

3-Error

|

[chars] Error 0x[hec] [chars]

|

The specified software error has been detected.

|

-

|

LOG_STD_SH_TECH_ACTION

|

ATMSPA-3-VCQ_ERROR

|

3-Error

|

[chars]: VC queue configuration failed due to un-initialized queue table global identifier [dec]

|

Software configuration of a VC queue failed due to un-initialized queue table.

|

-

|

"Attempt to perform a soft OIR operation by entering the command " "that is described in the shared port adapter software configuration " "guide. If the condition persists copy the error message exactly as it " "appears and report it to your technical support representative. " "Also supply a 'show tech-support' at that time."

|

ATMSPA-4-SETUPVC

|

4-Warning

|

Interface [chars] VC [dec] setup failed reason = [dec]

|

A command to setup a VC has failed on RP.

|

spa-atm-all

|

"The SPA ATM driver has detected a problem creating the internal OAM" "VC. Reload the indicated SPA card to reconfigure the internal OAM VC." "If the error messages persists copy the error message exactly as " "it appears. Next research and attempt to resolve the issue using " "the SPA hardware troubleshooting documentation as well as the tools " "and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ATMSPA-4-TEARDOWNVC

|

4-Warning

|

Interface [chars] VC [dec] teardown failed reason = [dec]

|

A command to remove a VC config has failed on RP.

|

spa-atm-all

|

"The SPA ATM driver has detected a problem tearing down the internal" "OAM VC. Reload the indicated SPA card to do a clean tear down of the " "internal OAM VC. If the error messages persists copy the error " "message exactly as it appears. Next research and attempt to resolve " "the issue using the SPA hardware troubleshooting documentation as well" " as the tools and utilities provided at " "http://www.cisco.com/public/support/tac/tools.shtml. If you still " "require assistance open a case with the Technical Assistance Center " "via the Internet at " "http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl or contact " "your Cisco technical support representative. Be sure to provide the " "the information you have gathered and a 'show tech-support' to " "your support representative or attach it to your case in non-zipped " "plain text format .txt."

|

ATMSPA-4-VCSETUP

|

4-Warning

|

[chars]: VC setup command received on the LC for an existing VC VCD [dec]

|

A command to set up a VC has been received for a VC that has already been set up. The VC has already been configured by a previous setup VC command from the RP. A duplicate setup command may indicate that the RP did not receive a response from the LC for the previous setup command.

|

-

|

LOG_STD_NO_ACTION

|

ATMSPA-4-VCTEARDOWN

|

4-Warning

|

[chars]: VC tear down command received on the LC for a non-existing VC VCD [dec]

|

The VC does not exist on the LC. Most likely it has been torn down by a previous teardown command from RP. A duplicate teardown command may indicate that the RP did not receive a response from the LC for the previous teardown command.

|

-

|

LOG_STD_NO_ACTION

|

ATMSPA-4-VPSETUP

|

4-Warning

|

[chars]: VP setup command received on the LC for an existing VP VPI [dec]

|

A command to set up a VP has been received for a VP that has already been set up. The VP has already been configured by a previous setup VP command from the RP. A duplicate setup command may indicate that the RP did not receive a response from the LC for the previous setup command.

|

-

|

LOG_STD_NO_ACTION

|

ATMSPA-4-VPTEARDOWN

|

4-Warning

|

[chars]: VP tear down command received on the LC for a non-existing VP VPI [dec]

|

The VP does not exist on the LC. Most likely it has been torn down by a previous teardown command from RP. A duplicate teardown command may indicate that the RP did not receive a response from the LC for the previous teardown command.

|

-

|

LOG_STD_NO_ACTION

|

ATMSSCOP-3-SSCOPERR

|

3-Error

|

INIT SSCOP -\nIntf : [chars] Event : [chars] State : [chars].

|

A software error occurred in the ATM SSCOP subsystem.

|

-

|

LOG_STD_SH_CMD_ACTION

|

ATMSSCOP-4-UNMATCHUNIVERSION

|

4-Warning

|

[chars]: [chars]. Please verify peer UNI version

|

The ATM peer equipment appears to be running an old version of\n\ ATM UNI. Communication with it is not possible.

|

-

|

"The ATM peer equipment may need attention. \Please verify its UNI version is at least 3.1 and upgrade if necessary."

|

ATMSSCOP-5-SSCOPINIT

|

5-Notice

|

- Intf : [chars] Event : [chars] State : [chars].

|

This message indicates a routine step of the ATM SSCOP\n\ initialization sequence.

|

-

|

LOG_STD_NO_ACTION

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

ATOM_NP_CLIENT-3-INFO

|

3-Error

|

[chars]

|

ATOM NP Client failed to initialize properly which will result in\n\ improper operation of Any Transport Over MPLS feature

|

vsp-mid

|

"Try to reload the IOS image on the affected card or platform. If the\n\ error persists record the output from the following commands:\n\\n\ <Bullet><par><Bold>show tech <NoBold>\n\ <Bullet><par><Bold>show log <NoBold>\n\ <Body><par>Provide this information to your technical support\n\ representative."

|

ATOM_NP_CLIENT-3-NOMEM

|

3-Error

|

[chars]

|

ATOM NP Client failed to initialize properly which will result in\n\ improper operation of Any Transport Over MPLS feature

|

vsp-mid

|

"This error may indicate that more memory must be installed on the\n\ affected card or platform in order to service all the features and\n\ related entities enabled via the configuration.\n\\n\ Try to reload the IOS image on the affected card or platform. If the\n\ error persists record the output from the following commands:\n\\n\ <Bullet><par><Bold>show tech <NoBold>\n\ <Bullet><par><Bold>show log <NoBold>\n\ <Body><par>Provide this information to your technical support\n\ representative."

|

ATOM_NP_CLIENT-4-WARN

|

4-Warning

|

[chars] [dec] [chars]

|

AToM Entry could not be added because:\n\ 1. Entry passed is invalid.

|

vsp-mid

|

"Try to reload the IOS image on the affected card or platform. If the\n\ error persists record the output from the following commands:\n\\n\ <Bullet><par><Bold>show tech <NoBold>\n\ <Bullet><par><Bold>show log <NoBold>\n\ <Body><par>Provide this information to your technical support\n\ representative."

|

ATOM_SEG-3-CHUNKFREE

|

3-Error

|

Error freeing [chars]

|

ATOM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-CHUNKFREE

|

3-Error

|

Error freeing [chars]

|

ATOM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-ILLEGALUPD

|

3-Error

|

Illegal label [dec] update [chars]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-ILLEGALUPD

|

3-Error

|

Illegal label [dec] update [chars]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-NOTSUPP

|

3-Error

|

Unsupported update [chars]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-NOTSUPP

|

3-Error

|

Unsupported update [chars]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-UNSUPPORTEDADDR

|

3-Error

|

Unsupported address type [dec]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

|

ATOM_SEG-3-UNSUPPORTEDADDR

|

3-Error

|

Unsupported address type [dec]

|

AToM Segment Handler error

|

mpls-mfi

|

LOG_STD_ACTION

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

ATTN-2-MBOX_REG_FAIL

|

2-Critical

|

return code [dec]

|

Registration of handler function for mailbox event failed mailbox event failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ATTN-2-PROXY_INIT_FAIL_IPC_REG

|

2-Critical

|

return code [dec]

|

Initialization of attention proxy failed due to error registering IPC handler function.

|

cpp-ucode

|

LOG_STD_ACTION

|

ATTN-3-PROXY_IPC_ALLOC_FAILED

|

3-Error

|

[chars]

|

Allocation of an IPC packet buffer by the attention proxy failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ATTN-3-PROXY_IPC_SEND_FAILED

|

3-Error

|

[chars]

|

Transmission of an IPC message by the attention proxy failed.

|

cpp-ucode

|

LOG_STD_ACTION

|

ATTN-3-PROXY_UNHANDLED_MSG

|

3-Error

|

subtype [dec]

|

Attention proxy received a message with an unknown subtype.

|

cpp-ucode

|

LOG_STD_ACTION

|

ATTN-3-SYNC_TIMEOUT

|

3-Error

|

msecs since last timeout %llu missing packets [dec]

|

Attention sync command timed out.

|

cpp-ucode

|

LOG_STD_ACTION

|

AUDIT-1-FILE_ROLLOVER

|

1-Alert

|

Audit File Roll-over: [dec]

|

Audit Circular File Rolled Over.

|

-

|

"Increase Audit filesize."

|

AUDIT-3-FILE_RESIZE_ERR

|

3-Error

|

Cannot resize Audit file.

|

File system error while resizing the audit file.

|

-

|

"Check DISK filesystems on the router."

|

AUDIT-3-FILE_WRITE_ERR

|

3-Error

|

Cannot write to Audit file.

|

File system error while writing to the audit file.

|

-

|

"Check DISK filesystems on the router."

|

AUDIT-3-NOFILE

|

3-Error

|

Cannot create Audit file.

|

File system error while creating the audit file.

|

-

|

"Check DISK filesystems on the router."

|

AUDIT-3-NOPROC

|

3-Error

|

Cannot create Audit process.

|

Insufficient internal resource available to create process.

|

-

|

"Check available memory on router."

|

AUDIT-5-AUDIT_DISABLED

|

5-Notice

|

Auditing disabled

|

Audit was disabled on the router.

|

-

|

"Check if Audit was disabled by someone authorized to do so"

|

AUDIT-5-AUDIT_ENABLED

|

5-Notice

|

Auditing enabled

|

Audit was enabled on the router.

|

-

|

"Audit logs can be verified if changes are valid"

|

AUDIT-5-FILESYSTEM

|

5-Notice

|

Filesystem changed. Hash: [chars]

|

FLASH/DISK Filesystems on the router changed.

|

-

|

"Check if it is a valid change."

|

AUDIT-5-HARDWARE_CONFIG

|

5-Notice

|

Hardware changed. Hash: [chars]

|

Hardware on the router changed.

|

-

|

"Check if it is a valid change."

|

AUDIT-5-RUN_CONFIG

|

5-Notice

|

Running Configuration changed. Hash: [chars]

|

Running Config on the router changed.

|

-

|

"Check if it is a valid change in config."

|

AUDIT-5-RUN_VERSION

|

5-Notice

|

Running Version changed. Hash: [chars]

|

Running Version on the router changed.

|

-

|

"Check if it is a valid change."

|

AUDIT-5-STARTUP_CONFIG

|

5-Notice

|

Startup Configuration changed. Hash: [chars]

|

Startup config on the router changed.

|

-

|

"Check if it is a valid change."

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

AUTO_IP_RING-5-AUTOIP_ADDRESS_POOL_EXHAUST

|

5-Notice

|

Free IP addresses are not available in the Auto-IP Server pool. Configure additional pools to get IP addresses for the requesting

|

The Auto-IP server is configured with pools of Auto-IP addresses. The IP addresses are assigned to the requesting ring ports. The Auto-IP address pool is exhaused and there are no more free addresses.

|

auto_ip_ring

|

"Configure additional address pools in the" " Auto-IP server by using the configuration command" " 'auto-ip-ring server' and the sub command" " 'ipv4-address-pool <auto-ip-base-address> <num of nodes in ring>"

|

AUTO_IP_RING-5-AUTOIP_HOST_ADD_SUCCESS

|

5-Notice

|

IP address[inet]/31 is assigned to the ring port[chars] and

|

IP address is assigned to the ring port and the device is added to the ring successfully

|

auto_ip_ring

|

"Use the 'show auto-ip-ring' or 'show run' command" " on the device to view the configured IP address on the ring port."

|

AUTO_IP_RING-5-AUTOIP_HOST_INSERT_SUCCESS

|

5-Notice

|

IP addresses[inet]/31 [inet]/31 are assigned to the ring ports[chars] [chars]

|

IP addresses are assigned to the ring ports and the device is inserted into the ring successfully

|

auto_ip_ring

|

"Use the 'show auto-ip-ring' or 'show run' command" " on the device to view the configured IP addresses on the ring ports."

|

AUTO_IP_RING-5-AUTOIP_IP_ADDR_SUCCESS_PORT

|

5-Notice

|

IP address[inet] is assigned to the ring port[chars] successfully

|

IP address is assigned to the ring port successfully.

|

auto_ip_ring

|

"Use the 'sh ip interface' or 'show run' command" " to view the IP address of the ring port."

|

AUTO_IP_RING-5-DUPL_AUTOIP_ADDRESS

|

5-Notice

|

Neighbor device advertised the same configured Auto-IP address[inet]

|

Auto-IP Ring feature requires each device to configure a unique auto-ip address different from those on other devices. The local device is configured with an Auto-IP address. However the local device has also received the same Auto-IP address from a neighbor device. This may indicate that two devices are configured with the same Auto-IP address.

|

auto_ip_ring

|

"Use the 'show auto-ip-ring' or 'show run' command" " on both devices to view the configured Auto-IP address. If two edge" " devices show the same configured Auto-IP address then the duplicate" " configured Auto-IP address needs to be removed."

|

AUTO_IP_RING-5-EQUAL_AUTOIP_PRIORITY

|

5-Notice

|

Port[chars]: Received the same priority[dec] as the peer device

|

Auto-IP Ring feature requires two neighbor devices to exchange different Auto-IP priority for IP auto-negotiation to happen. If they advertise the same Auto-IP priority then the IP auto-negotiation will not happen. This may indicate that the ring ports of the two devices are either wrongly wired or there is a missing seed configuration.

|

auto_ip_ring

|

"Use the 'show auto-ip-ring' or 'show run' command" " on both devices to view the IP addresses of the ring ports and the" " advertised/received Auto-IP priorities. If the Auto-IP priority is both 2" " or both 0 it represents a faulty wire connection that can be fixed by" " switching the two ring ports on one of the devices as necessary." " If the Auto-IP priority is both 1 there are two possibilities based on" " the mode. In pre-config mode manually configure an IP address on one" " device to start the Auto-IP negotiation. In auto-config mode if the" " Auto-IP server is reachable then configure 'auto-ip-ring <ring-d> seed'" " on one ring port of the device."

|

AUTO_IP_RING-5-LLDP_NOT_ENABLE_ON_THIS_INTERFACE

|

5-Notice

|

port [chars]: lldp not enabled for interface please enable lldp on

|

Auto-ip depends on lldp to communicate with it's peer. So configure lldp before auto-ip configuration

|

auto_ip_ring

|

"Configure 'lldp run' in global config mode and" " check 'sh lldp neighbors'"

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

AUTOQOS_ISSU-2-GET_BUFFER

|

2-Critical

|

AutoQoS ISSU client failed to get buffer for message. Error: [dec] [chars]

|

The AutoQoS ISSU client failed to get buffer space for building a negotiation message. A negotiation message cannot be sent to the standby device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

autoqos

|

"show logging and show checkpoint client"

|

AUTOQOS_ISSU-2-INIT

|

2-Critical

|

AutoQoS ISSU client initialization failed to [chars]. Error: [dec] [chars]

|

The AutoQoS ISSU client could not be initialized. This initialization failure must be addressed before in-service software upgrade or downgrade can be performed successfully. If you do not address this failure there will be downtime during software upgrade or downgrade.

|

autoqos

|

LOG_STD_ACTION

|

AUTOQOS_ISSU-2-SEND_NEGO_FAILED

|

2-Critical

|

AutoQoS ISSU client failed to send negotiation message. Error: [dec] [chars]

|

The AutoQoS ISSU client failed to send a session negotiation message to the peer device. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

autoqos

|

"show logging and show checkpoint client"

|

AUTOQOS_ISSU-2-SESSION_NEGO

|

2-Critical

|

AutoQoS ISSU client encountered unexpected client nego_done. Error: [dec] [chars]

|

An ISSU-compliant client transitions through a series of internal states. The AutoQoS ISSU client encountered a 'client negotiation done' state that was unexpected. If a problem occurs with the ISSU session negotiation the standby device cannot be brought up properly.

|

autoqos

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

AUTOQOS_ISSU-2-SESSION_REGISTRY

|

2-Critical

|

AutoQoS ISSU client failed to register session information. Error: [dec] [chars]

|

The AutoQoS ISSU client failed to register session information. If a problem occurs with the ISSU session registration the standby device cannot be brought up properly.

|

autoqos

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

AUTOQOS_ISSU-3-INVALID_SESSION

|

3-Error

|

AutoQoS ISSU client does not have a valid registered session.

|

The AutoQoS ISSU client does not have a valid registered session.

|

autoqos

|

"show issu capability entries <client_id> and " "show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

AUTOQOS_ISSU-3-MSG_NOT_OK

|

3-Error

|

AutoQoS ISSU client 'Message Type [dec]' is not compatible

|

The AutoQoS ISSU client received an incompatible message from the peer device. The message cannot be processed.

|

autoqos

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

AUTOQOS_ISSU-3-MSG_SIZE

|

3-Error

|

AutoQoS ISSU client failed to get the MTU for Message Type [dec]. Error: [dec] [chars]

|

The AutoQoS ISSU client failed to calculate the MTU for the specified message. The AutoQoS ISSU client is not able to send the message to the standby device.

|

autoqos

|

"show issu message group <client_id> and " "show issu session <client_id> and " "show issu negotiated version <session_id>"

|

AUTOQOS_ISSU-3-SESSION_UNREGISTRY

|

3-Error

|

AutoQoS ISSU client failed to unregister session information. Error: [dec] [chars]

|

The AutoQoS ISSU client failed to unregister session information.

|

autoqos

|

"show issu session <client_id> and " "show issu negotiated capability <session_id>"

|

AUTOQOS_ISSU-3-TRANSFORM_FAIL

|

3-Error

|

AutoQoS ISSU client [chars] transform failed for 'Message Type [dec]'. Error: [dec] [chars]

|

The AutoQoS ISSU client could not transform the specified message type. If the transmit transformation failed the checkpoint message was not sent to the standby device. If the receive transformation failed the checkpoint message was not applied on the standby device. In both cases the AutoQoS state between the active device and the standby device is not identical.

|

autoqos

|

"show issu session <client_id> and " "show issu negotiated version <session_id>"

|

AUTORP-2-RADIXINIT

|

2-Critical

|

Error initializing the Auto-RP radix tree

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AUTORP-2-RADIXINIT

|

2-Critical

|

Error initializing the Auto-RP radix tree

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AUTORP-4-OVERLAP

|

4-Warning

|

AutoRP [chars] packet group [inet] with mask [inet] removed because of multicast boundary for [inet] with mask [inet]

|

The multicast boundary has a longer network mask than the AutoRP encoded group.

|

-

|

"Use postive permit clauses in the AutoRP Access " "Control List"

|

AUTORP-4-OVERLAP

|

4-Warning

|

AutoRP [chars]
