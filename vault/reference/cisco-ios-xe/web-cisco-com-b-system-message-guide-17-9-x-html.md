---
title: "System Message Guide for Cisco IOS XE Cupertino 17.9.x - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-b-system-message-guide-17-9-x-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-9-x/b-system-message-guide-17-9-x.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - System Message Guide for Cisco IOS XE Cupertino 17.9.x Available Languages Download Options - PDF (16.5 MB) View with Adobe Reader on a variety of devices Updated:August 1, 2022 Bias-Free Language The documentation set for this product strives to use bias-free language. For"
---

# System Message Guide for Cisco IOS XE Cupertino 17.9.x - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-9-x/b-system-message-guide-17-9-x.html (capture: 2026-05-20, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-9-x/b-system-message-guide-17-9-x.html (Cisco IOS / IOS XE configuration guides, fetched 2026-05-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# System Message Guide for Cisco IOS XE Cupertino 17.9.x

### Available Languages

### Download Options

- PDF (16.5 MB)
View with Adobe Reader on a variety of devices

Updated:August 1, 2022

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

# System Message Guide for Cisco IOS XE Cupertino 17.9.x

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

## **System and Error Messages in Cisco IOS XE Cupertino 17.9.x**

The following tables list system and error messages and recommended actions. Scroll right to see the **Recommendation Action**. Alternatively, you can download the system and error messages in the excel format here: [System Message Guide for Cisco IOS XE Cupertino 17.9.x](https://www.cisco.com/content/dam/en/us/td/docs/switches/lan/sys_messages/17-9/smg_179x.xlsx).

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

ACCESS_SESSION_TRACE-3-TRACE_INIT_FAIL

|

3-Error

|

"Access session trace initialization failed with code: %d."

|

"Failed to initialize access-session trace."

|

polaris-smd

|

"Review smd logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log."

|

ACCESS_SESSION_TRACE-3-TRACE_REG_FAIL

|

3-Error

|

"Component %s registration failed. Error code: %d"

|

"Component failed to register with access-session trace"

|

polaris-smd

|

"Review smd logs taking note of the timestamp information to select specific information to review. Copy the message and other related information exactly as it appears on the console or in the system log."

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

ACLMGR_MESSAGE-3-ACL_LEN_ERR

|

3-Error

|

Error in %s

|

ewlc ACL flex push error message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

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

AP_POWER_PROFILE_TRACE_MESSAGE-3-WLC_GEN_ERR

|

3-Error

|

Error in %s

|

General Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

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

APMGR_AUDIT_MESSAGE-3-FIPS_AUDIT_FCS_CKM_2_GTK_UNABLE_TO_UPDATE_BROADCAST_KEYS_TO_AP

|

3-Error

|

User ID: %s - Unable to update broadcast keys to AP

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

AP %s User ID: %s %s %s %s %s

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

AWIPS alarm:%s (%d)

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

BSSID cleanup timeout

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-2-WLAN_CRIT_ERR

|

2-Critical

|

WLAN Error : %s

|

Critical issue seen with WLAN config. Make a note of any recent changes made to the network or the device configuration which may have triggered this and proceed to the suggested action.

|

ewlc-ap

|

Copy the error message exactly as it appears on the console or in the system log. Open a case with the Technical Assistance Center via the Internet http://www.cisco.com/cgi-bin/front.x/case_tools/caseOpen.pl

|

APMGR_TRACE_MESSAGE-2-WLAN_CRIT_INFO

|

2-Critical

|

CRITICAL

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-2-WLC_APMGR_CRIT_MSG

|

2-Critical

|

CRITICAL

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-3-AP_NTP_SYNC

|

3-Error

|

AP %s MAC %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-3-AP_RADIO_STUCK_ALARM

|

3-Error

|

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_ANTENNA_SET_ERROR

|

3-Error

|

Antenna set error: %s

|

Antenna id enable/disable operation has resulted in error. please follow error message for details

|

ewlc-rrm

|

"Please follow error message string and take corrective action"

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_AP_REG_DOMAIN_MISMATCH

|

3-Error

|

Error: Cannot set country code %s for AP MAC:%s

|

-

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-EWLC_APMGR_UNSUPPORTED_COUNTRY

|

3-Error

|

Regulatory domain error while setting country code for AP MAC:%s

|

-

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-EWLC_GEN_CHAN_ERR

|

3-Error

|

Error in %s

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

event change: %s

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

Error in %s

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

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EWLC_WLAN_MPSK_MSG

|

3-Error

|

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EWLC_WLAN_MPSK_PSK_MSG

|

3-Error

|

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_INVALID_SLOT

|

3-Error

|

Executed exec-cli is not applicable for AP: %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_NOT_5G_DUAL_RADIO_AP

|

3-Error

|

Executed exec-cli is not applicable for AP: %s because AP does not support dual 5ghz radio.

|

The executed EXEC CLI is not applicable for this AP

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-3-EXEC_CLI_NOT_MASTER_RADIO

|

3-Error

|

Executed exec-cli is applicable for only master radio for AP : %s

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

Tx Power Config Notification: Radio Role is AUTO. So

|

-

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-WLC_AP_AUDIT_REPORT_ERR

|

3-Error

|

Error in %s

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

error received from AP %s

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

The DCA Channel list is empty for 24ghz rf profile %s

|

DCA Channel list for 24ghz radio is empty

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_5G_DCA_CHANNEL_LIST_EMPTY

|

3-Error

|

The DCA Channel list is empty for 5ghz rf profile %s

|

DCA Channel list for 5ghz radio is empty

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_6G_DCA_CHANNEL_LIST_EMPTY

|

3-Error

|

The DCA Channel list is empty for 6ghz rf profile %s

|

DCA Channel list for 6ghz radio is empty

|

ewlc-rrm

|

-

|

APMGR_TRACE_MESSAGE-3-WLC_AP_JOIN_CRIT_ERR

|

3-Error

|

AP Join/Disjoin Error: %s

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

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-3-WLC_AP_PACKET_CAPTURE_ERR

|

3-Error

|

Error in %s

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

%% Error: %s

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

Error in %s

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

Error mDNS AP : %s

|

Error Message related to mDNS AP

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-4-AP_CPU_ALARM

|

4-Warning

|

AP %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-4-AP_MEM_ALARM

|

4-Warning

|

AP %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-4-AP_MERAKI_CONVERSION_FAILURE

|

4-Warning

|

AP %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-4-EASYPSK_UNSUPPORTED_AP_MODE

|

4-Warning

|

Unsupported AP mode for Easy-PSK WLAN %d on AP %s

|

-

|

ewlc-spwifi

|

-

|

APMGR_TRACE_MESSAGE-4-WLC_APMGR_WARNING_MSG

|

4-Warning

|

Warning

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-4-WLC_CONFIG_CHECKER_WARNING

|

4-Warning

|

config check: %s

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

Warning mDNS AP : %s

|

Warning message related to mDNS AP

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-5-EWLC_APMGR_NOTICE

|

5-Notice

|

event change: %s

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

Unsupported AP mode. %s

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

AP %s

|

-

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-6-CHAN_ZERO_DETECTED

|

6-Information

|

AP: %s reported channel 0 on slot %d

|

AP has reported Channel 0 on one of the radio slots. This generally happens when the configurations on the AP are set to factory default. WLC recovers this by rebooting the AP. Unless the message repeatedly appears

|

ewlc-ap

|

-

|

APMGR_TRACE_MESSAGE-6-EWC_APMGR_OLD_VERSION

|

6-Information

|

AP Event: %s Please upgrade AP to 8.10 or 16.12 or higher before joining a EWC network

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

APMGR_TRACE_MESSAGE-6-WLC_AP_JOIN

|

6-Information

|

AP Join Info : %s

|

AP Join/Disjoin Wireless LAN Controller Error Message.

|

ewlc-ap

|

LOG_STD_ACTION

|

APMGR_TRACE_MESSAGE-6-WLC_APMGR_INFO

|

6-Information

|

Info : - %s

|

General Wireless LAN Controller info message

|

ewlc-ap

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

AUTO_FPD-3-FRU_HWPRG_UPG_ERR

|

3-Error

|

Error reason:%s

|

"Some error occurred during auto upgrade"

|

iosxe-binos-utils

|

"Retry upgrade"

|

AUTO_FPD-3-FRU_HWPRG_UPG_FAILED

|

3-Error

|

%s in slot %s failed to program. error: %s

|

"The hw-programmable was upgraded failed"

|

iosxe-binos-utils

|

"Retry upgrade"

|

AUTO_FPD-5-FRU_HWPRG_UPG_START

|

5-Notice

|

%s in slot %s are upgrading

|

-

|

iosxe-binos-utils

|

-

|

AUTO_FPD-5-FRU_HWPRG_UPG_SUCCESS

|

5-Notice

|

%s in slot %s are successfully programmed.

|

"The hw-programmable was upgraded succesfully"

|

iosxe-binos-utils

|

"No action is required. This is informational message"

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

AUTO_UPGRADE_MODULAR-3-AUTO_ERR_SMU_SYNC_FAILED

|

3-Error

|

Failed to sync SMUs to standby. Make sure that SMU files are present on active and there is space enough to copy SMUs on standby.

|

"SMU sync failed. Most probable cause are the smu files may have been removed from the active switch using IOS/linux commands. Another reason is there is no space enough to copy the files to the standby"

|

iosxe-p-smu

|

"If the files are removed from the active bring it back to same location. Make sure there is enough space to copy the files on the standby"

|

AUTO_UPGRADE_MODULAR-3-AUTO_NOTICE_RUN_CORRECTION_FAILED

|

3-Error

|

Failed to correct the SMU mismatch between the running version on active and standby. Pls abort the smu installation using 'install abort'

|

"The system tried to recover from the missmatch

|

iosxe-p-smu

|

-

|

AUTO_UPGRADE_MODULAR-5-AUTO_ADVISE_SW_MISSMATCH

|

5-Notice

|

Active and standby are running differnt versions

|

-

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE_MODULAR-5-AUTO_NOTICE_RUN_MISSMATCH_STBY_RELOAD

|

5-Notice

|

Missmatch between running version of SMUs. Trying to recover. Standby will reload

|

"There is a missmatch on the running version. This will happen when the standby reloads after activate/deactivate and before commit. The machine will try to correct it. One reload is required for correcting the chanages."

|

iosxe-binos-utils

|

"No action required."

|

AUTO_UPGRADE_MODULAR-5-AUTO_NOTICE_STBY_RELOAD

|

5-Notice

|

Installing SMUs on standby. Standby will reload

|

"No explanation required."

|

iosxe-binos-utils

|

"No action required."

|

AUTO_UPGRADE_MODULAR-5-SMU_AUTO_UPGRADE_INITIATING

|

5-Notice

|

Initiating SMU autoupgrade for %s %d/R%d

|

"No explanation required."

|

iosxe-binos-utils

|

"Boot the member with same software."

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_COM_BUNDLED

|

3-Error

|

Switch %d running incompatible bundled software has been added to the stack. Switch %d must be running compatible bundled software in order to join the stack.

|

"No explanation required."

|

iosxe-binos-utils

|

"Boot the member with compatible software."

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_FAILED_PLATFORM

|

3-Error

|

Failed to determine platform hardware type of switch %d

|

"Somehow the platform type could not determined."

|

iosxe-binos-utils

|

"Add an action"

|

AUTO_UPGRADE-3-AUTO_ADVISE_SW_MODE_UNKNOWN

|

3-Error

|

Switch %d has been added to the stack. Failed to initiate auto advise for switch %d because switch %d is not running installed or bundled software

|

"No explanation required."

|

iosxe-binos-utils

|

"Boot the member with compatible software."

|

AUTO_UPGRADE-3-AUTO_CONF_EXEC

|

3-Error

|

Auto upgrade is enabled by config. Please disable auto upgrade configuration to execute auto upgrade manually using exec CLI.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_COPY

|

3-Error

|

Failed to copy upgrade packages from %s %d to %s %d/R%d.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_DISK

|

3-Error

|

%s %d/%d doesn't have enough free disk space to perform auto upgrade. A minimum of %d KB of free disk space is required Initiating the auto-delete of the old images on joining member/FRU. (Default is oldest image in configuration mode)

|

"There might be older files because of which there is not enough memory."

|

iosxe-binos-utils

|

"Clean up disk space in the remote switch."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_EXPAND

|

3-Error

|

Failed to install the running software on switch %d

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"No action required."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_MEM

|

3-Error

|

%s %d doesn't have enough free memory to perform auto upgrade. A minimum of %d KB of free memory is required

|

"There might be older files because of which there is not enough memory."

|

iosxe-binos-utils

|

"Clean up disk space in the remote switch."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_PLATFORM

|

3-Error

|

Failed to determine platform hardware type of %s %d/R%d

|

"Somehow the platform type could not determined."

|

iosxe-binos-utils

|

"Add an action"

|

AUTO_UPGRADE-3-AUTO_UPGRADE_FAILED_STATE

|

3-Error

|

A previous provisioning action is pending reboot. Please reboot the %s %d.

|

"The user has run an operation that requires a reboot to take action."

|

iosxe-binos-utils

|

"Reload the switch"

|

AUTO_UPGRADE-3-AUTO_UPGRADE_INTERNAL_ERROR

|

3-Error

|

Local chassis/RP number did not publish yet

|

"Somehow the chassis/FRU number is missing."

|

iosxe-binos-utils

|

"Try to do it again."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_MODE_UNKNOWN

|

3-Error

|

Switch %d has been added to the stack. Failed to initiate auto upgrade for switch %d because switch %d is not running installed or bundled software

|

"No explanation required."

|

iosxe-binos-utils

|

"Boot the member with compatible software."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NO_DOWNGRADE

|

3-Error

|

Skip auto-upgrade on chassis %d. The Active chassis's software version %s is lower than this chassis's minimum software version requirement %s.

|

"Skip auto-downgrade scenario when the active switch does not fulfill the minimum software release version requirment. The active switch is running an image lower than the remote chassis's minimum software version."

|

iosxe-binos-utils

|

" Upgrade the stack to a higher release version or remove the switch from the stack."

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOT_SUPPORTED

|

3-Error

|

The system is not running installed software. Auto upgrade for %s %d/R%d cannot be initiated

|

"A system with incompatible software has been detected in the stack. The auto upgrade functionality cannot be initiated because the stack/HA system is not running installed software. The user must manually upgrade the incompatible switch/FRU."

|

iosxe-binos-utils

|

"Perform the one shot cli to convert system is install mode. Boot the system from the boot directory (bootflash/harddisk) using 'boot bootflash:packages.conf' "

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOTHING_TO_CLEAN

|

3-Error

|

Couldn't find enough old install images on incompatible standby/member for deletion. Please manually free up %d MB space on incompatible standby/member and try again using 'install autoupgrade'.

|

"If there is no old images are found on joining standby/member's boot directory"

|

iosxe-binos-utils

|

"User will have to manually delete old files using IOS delete command"

|

AUTO_UPGRADE-3-AUTO_UPGRADE_NOTHING_TO_UPGRADE

|

3-Error

|

No incompatible standby/member is found

|

-

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE-3-AUTO_UPGRADE_PLATMISMATCH

|

3-Error

|

No software was found to upgrade %s %d/R%d

|

"Happens because of incompatible switches. For example

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE-3-AUTO_UPGRADE_ROMMON_NOT_UPDATED

|

3-Error

|

Unable to confirm boot config on %s %d/R%d

|

-

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE-3-SMU_SYNC_FAILED

|

3-Error

|

SMU upgrade failed on switch %d. Auto upgrade of image will pass with out syncing SMUs on this switch. SMUs will be synced at boot time of the switch %d

|

"SMU sync failed because of some reason."

|

iosxe-p-smu

|

"No action required

|

AUTO_UPGRADE-3-SMU_UPGRADE_FAILED_DISK

|

3-Error

|

Switch %d doesn't have enough free disk space to sync SMU. A minimum of %d KB of free disk space is required. Auto upgrade will pass with out syncing SMUs on this switch

|

"There might be older files because of which there is not enough memory."

|

iosxe-p-smu

|

"Clean up disk space in the remote switch."

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_BUNDLED

|

5-Notice

|

switch %d running installed software has been added to the stack. Switch %d must be running bundled software in order to join the stack.

|

"No explanation required."

|

iosxe-binos-utils

|

"Boot the member with compatible software."

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_CONV

|

5-Notice

|

%s %d running bundled software has been added to the stack that is running installed software. The 'install autoupgrade' command can be used to convert %s %d to the installed running mode by installing its running software.

|

"No explanation required."

|

iosxe-binos-utils

|

"No specific action required."

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_FOUND

|

5-Notice

|

Found donor switch %d to auto upgrade switch %d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_INITIATED

|

5-Notice

|

Auto advise initiated for %s %d.

|

"A system with incompatible software has been detected in the stack. The stack will now determine whether or not software is available to be copied to the incompatible system

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_MSG

|

5-Notice

|

%s %d/R%d with incompatible software has been added to the system/stack. all system/stack members were scanned and it has been determined that the 'install autoupgrade' command can be used to install compatible software on %s %d/R%d.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_SEARCH

|

5-Notice

|

Searching stack for software to upgrade %s %d/R%d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_ADVISE_SW_START

|

5-Notice

|

Upgrading %s %d with software from %s %d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_CONV

|

5-Notice

|

Converting %s %d to installed mode by installing its running software.

|

"This needs to be converted as part of the auto upgrade."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_FINISH

|

5-Notice

|

Finished installing software on %s %d/R%d.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-5-AUTO_UPGRADE_FOUND

|

5-Notice

|

Found donor %s %d to auto upgrade %s %d/R%d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_INITIATED

|

5-Notice

|

Auto upgrade initiated for %s %d/R%d.

|

"A system with incompatible software has been detected in the stack. The stack will first attempt to download software from a previously-configured location

|

iosxe-binos-utils

|

-

|

AUTO_UPGRADE-5-AUTO_UPGRADE_INSTALLED

|

5-Notice

|

Finished installing the running software on %s %d.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-5-AUTO_UPGRADE_RELOAD

|

5-Notice

|

Reloading %s %d to complete the auto upgrade.

|

"Part of autoupgrade"

|

iosxe-binos-utils

|

"Just wait until the reload completes."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_RELOAD_INSTALLED

|

5-Notice

|

Reloading %s %d to boot in installed mode.

|

"TODO: add an explanation."

|

iosxe-binos-utils

|

"TODO: add an action"

|

AUTO_UPGRADE-5-AUTO_UPGRADE_SEARCH

|

5-Notice

|

Searching stack for software to upgrade %s %d/R%d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_START

|

5-Notice

|

Upgrading %s %d/R%d with software from %s %d.

|

"Just an init message."

|

iosxe-binos-utils

|

"No action is required."

|

AUTO_UPGRADE-5-AUTO_UPGRADE_START_CHECK

|

5-Notice

|

Auto upgrade start checking for incompatible switches.

|

"Part of autoupgrade"

|

iosxe-binos-utils

|

"NO action is required."

|

AUTO_UPGRADE-5-SMU_RB_SYNC_FAILED

|

5-Notice

|

SMU rollback sync failed on %s. Rollback operations may be affeced

|

"SMU rollback sync failed on some reason. Most probable causes are SMUs are not present on the media or the media is full."

|

iosxe-p-smu

|

"Bring back the SMUs deleted and check whether there is enough space in remote member/SMUs"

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

AUTORP-4-PAK_ERR

|

4-Warning

|

AutoRP [chars] packet is received on interface [chars] with Source address=[inet] Destination address=[inet] TTL=[dec] IP length=[dec] Datagram size/UDP length=[dec]

|

The AutoRP packet was received with wrong packet length. The packet has been dropped as it may be a malformed packet.

|

-

|

LOG_STD_NO_ACTION

|

AUTORP-4-PRM_DEL

|

4-Warning

|

Error expiring semi-static RP-mapping entry [inet]/[dec] RP:[inet]

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AUTORP-4-RADIXINSERT

|

4-Warning

|

Error inserting a new entry into the RP-mapping radix tree

|

An internal software error occurred.

|

-

|

LOG_STD_SH_TECH_ACTION

|

AUTORP-5-CRP_REMOVED

|

5-Notice

|

C-RP [inet] on interface [chars] has been removed

|

This is performed either because PIM is disabled on the interface or \n the interface card has been removed

|

-

|

LOG_STD_NO_ACTION

|

AUTORP-5-MAPPING

|

5-Notice

|

RP for [inet]/[dec] is now [inet]

|

A new RP has been elected for the subject group prefix

|

-

|

LOG_STD_NO_ACTION

|

AUTORP-6-RP_MAPPING_IDB_DEL

|

6-Information

|

AutoRP RP-MAPPING IDB [chars] is deleted

|

The configured rp-mapping idb has been deleted.

|

-

|

LOG_STD_NO_ACTION

|

AUTOSEC-3-CONFSAVE_FAIL

|

3-Error

|

Applying AutoSecure config to running-conf failed with error [dec]

|

Configuration of the AutoSecure session could not be applied to the running configuration

|

security keyword:autosec

|

LOG_STD_ACTION

|

AUTOSEC-5-ENABLED

|

5-Notice

|

AutoSecure is configured on the device

|

Security configuration of the device is done using AutoSecure.

|

none

|

"Notification message only. No action required."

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

AVC_MESSAGE-3-EWLC_AVC_FNF_CLI_ERR

|

3-Error

|

CLI validation error: %s

|

General AVC FNF CLI validation error

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

BACKUP_INTERFACE-5-PREEMPT

|

5-Notice

|

Preempting interface [chars] in backup pair [chars] [chars] preemption mode is [chars]

|

Preempting the current forwarding interface in the backup interface pair.

|

backup_int

|

LOG_STD_NO_ACTION

|

BACKUP_INTERFACE-5-VLB_NON_TRUNK

|

5-Notice

|

Warning: Flexlink VLB is not allowed on non-trunk ports. Please configure [chars] to be a trunk port.

|

Flexlink VLB detects a non-trunk port.

|

backup_int

|

LOG_STD_NO_ACTION

|

BACKWALK-2-TOO_MANY_DEPENDENTS

|

2-Critical

|

UEA OCE backwalk aborted - too many dependents

|

Too many dependent objects > 200k were encountered during backwalk from an OCE chain object

|

rsp3-layer3

|

"Please reduce the number of IGP routes below " "200k."

|

BAP-4-NOSTATE

|

4-Warning

|

[chars] [chars] [chars] in illegal state [dec]

|

An internal software error occurred.

|

-

|

"Call your technical support representative and report the error\n\ message the system version and the router configuration. Use the\n\ <bold> show version <nobold> command to obtain the software version."

|

BAP-4-WAVL

|

4-Warning

|

Failed to initialize AVL tree BAP not started

|

BAP will not be operational and will not be negotiated.

|

-

|

"Call your technical support representative and report the error\n\ message the system version and the router configuration. Use the\n\ <bold> show version <nobold> command to obtain the software version."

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

BCM_BFD-3-BCM_BFD_CREATE_FAIL

|

3-Error

|

BFD endpoint create failed for ld [dec] on asic [dec]

|

BCM BFD endpoint create failed

|

rsp3-bfd

|

"Please collect nile mgr and uea mgr pman logs" "from shell"

|

BCM_BFD-3-BCM_BFD_DELETE_FAIL

|

3-Error

|

BFD endpoint create failed for ld [dec] on asic [dec]

|

BCM BFD endpoint delete failed

|

rsp3-bfd

|

"Please collect nile mgr and uea mgr pman logs" "from shell"

|

BCM_INIT-3-BCM_KBP_INIT_APPL_FAIL

|

3-Error

|

KBP Application INIT Failure on asic [dec]

|

KBP appl initialation failed during the BCM init

|

rsp3-infra

|

"Please collect nile mgr and uea mgr pman logs" "from shell"

|

BCM_INIT-3-BCM_KBP_INIT_APPL_FAIL

|

3-Error

|

KBP Application INIT Failure on asic [dec]

|

KBP appl initialation failed during the BCM init

|

dominica-infra

|

"Please collect uea mgr pman logs from shell"

|

BCM_INIT-3-BCM_KBP_INIT_ILKN_FAIL

|

3-Error

|

KBP ILKN INIT Failure on asic [dec]

|

KBP ilkn initialation failed during the BCM init

|

rsp3-infra

|

"Please collect nile mgr and uea mgr pman logs" "from shell"

|

BCM_INIT-3-BCM_KBP_INIT_ILKN_FAIL

|

3-Error

|

KBP ILKN INIT Failure on asic [dec]

|

KBP ilkn initialation failed during the BCM init

|

dominica-infra

|

"Please collect uea mgr pman logs from shell"

|

BCM_TRAPS-2-BCM_SNOOP_CREATE_FAIL

|

2-Critical

|

Snoop command create failed for cpuq [dec]

|

BCM Snoop command create failed

|

rsp3-traps

|

"Please collect nile mgr and uea mgr pman logs" "from shell"

|

BCM-4-COR_ECC_HIGH

|

4-Warning

|

High correctable ECC error rate detected\n L2 cache data errors = [dec]\n L2 cache tag errors = [dec]\n Memory data errors = [dec]\n

|

A high rate of soft-parity errors from the memory has been detected. Normal system operation may be affected.

|

-

|

"If there is a regular or sustained occurrence " "of this message reseat the memory or replace " "the memory with memory that is known to " "be operational. "LOG_STD_RECUR_ACTION

|

BCM-4-ECC_L2CACHE

|

4-Warning

|

Corrected ECC from L2 cache

|

A soft-parity error from the Layer 2 cache has been detected and corrected. Normal system operation should continue.

|

-

|

"If there is a regular or sustained occurrence of this message copy" "the error message exactly as it appears and report it to" "technical support representative."

|

BCM-4-ECC_MEMORY

|

4-Warning

|

Corrected ECC from memory

|

A soft-parity error from the memory has been detected and corrected. Normal system operation should continue.

|

-

|

"If there is a regular or sustained occurrence of this message copy" "the error message exactly as it appears and report it to" "technical support representative."

|

BCM3142-3-LATE_MAP_FLUSH_INT

|

3-Error

|

Mg[dec] Rcvr [dec] lch [dec]: LATE_MAP_FLUSH interrupt received from BCM3142 reg_mask_lo [hec] reg_mask_hi [hec] reg_count [dec] resend_mask_lo [hec] resend_mask_hi [hec] resend_count [dec]

|

A receiver LATE_MAP_FLUSH interrupt was received from the BCM3142.

|

cmts-infra

|

"Shut and not shut the upstream"

|

BCM3220-1-INITFAIL

|

1-Alert

|

msgtxt_initfail

|

The hardware failed to initialize correctly.

|

-

|

"Repair or replace the controller."

|

BCM3220-3-BADUNIT

|

3-Error

|

msgtxt_badunit

|

An internal software error occurred.

|

-

|

"If either message recurs call your technical support representative\n\ for assistance."

|

BCM3220-3-OWNERR

|

3-Error

|

msgtxt_ownerror

|

An Ethernet interface is malfunctioning or an internal software error\n\ occurred.

|

-

|

"Repair or replace the controller."

|

BCM3220-3-TXERR

|

3-Error

|

CM trasmission error occurred.

|

-

|

-

|

""

|

BCM5396-3- BAD_MODEL_ID

|

3-Error

|

Unexpected model id: 0x%X

|

The model ID of the part was not correct

|

ubr10k-sw

|

"Investigate possible error with Raven or GigE switch."

|

BCM5396-3- MDIO_TIMEOUT

|

3-Error

|

MDIO Timeout [chars]

|

No response was received from the GigE switch MDIO interface

|

ubr10k-sw

|

"Investigate possible Raven MDIO interface"

|

BCM5396-3- MODEL_ID

|

3-Error

|

Failed to read model id

|

Failed to read a register via MDIO.

|

ubr10k-sw

|

"Investigate possible error with Raven or GigE switch."

|

BCM5396-3- READ_TIMEOUT

|

3-Error

|

Timeout waiting for read pg [dec] addr [dec] len [dec]

|

Failed to read a page register via MDIO.

|

ubr10k-sw

|

"Investigate possible error with Raven or GigE switch."

|

BCM5396-3- WRITE_TIMEOUT

|

3-Error

|

Timeout waiting for write pg [dec] addr [dec] len [dec]

|

Failed to read a page register via MDIO.

|

ubr10k-sw

|

"Investigate possible error with Raven or GigE switch."

|

BCRDU-3-PATCH_ACTIVATE_FAIL_MESSAGE

|

3-Error

|

Failed to activate patch. The patch name is %s and the reason is: %s

|

During system reload

|

iosxe-binos-utils

|

-

|

BCRPGC-3-REFERENCE_STUBBED

|

3-Error

|

Stubbed %s is referenced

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

uswap error - no space on %s

|

Path for USWAP files.

|

iosxe-binos-utils

|

If this error is seen

|

BD_VIF-5-CREATE_DELETE

|

5-Notice

|

Interface [chars] is [chars]

|

BD-VIF interface create/delete events.

|

l2-bdomain

|

LOG_STD_NO_ACTION

|

BDI_IF-5-CREATE_DELETE

|

5-Notice

|

Interface [chars] is [chars]

|

BDI interface create/delete events.

|

l2-bdomain

|

LOG_STD_NO_ACTION

|

BDOMAIN_BE_SW-3-BDI_ENCAP_NOT_SUPPORTED

|

3-Error

|

BDI Encap is not supported in IOL use EFP to pop vlan tags

|

-

|

-

|

-

|

BDOMAIN_BE_SW-3-L2FIB_ENTRY_GENERAL

|

3-Error

|

[chars]

|

The bridge-domain receives wrong info from L2FIB

|

l2fib

|

"If the error persists the router may need to " "be reloaded"

|

BDOMAIN_BE_SW-3-L2FIB_ENTRY_INVALID

|

3-Error

|

Null SW Handle from L2FIB [chars]

|

The bridge-domain receives a null handle from L2FIB

|

l2fib

|

"If the error persists the router may need to " "be reloaded"

|

BDOMAIN_BE_SW-3-PORT_MACS_NOT_ZERO

|

3-Error

|

The port [chars] is being removed while MAC entries still exist

|

The specified port is being removed before all learned MAC entries have been removed.

|

ether-infra

|

"If other error messages related to removing MAC " "entries have been reported then copy those down " "exactly. Contact your Cisco technical support " "representative and provide the gathered " "information."

|

BDOMAIN_BE_SW-3-REM_MAC_ENTRY_FAILED

|

3-Error

|

Unable to remove MAC entry [enet] in bridge-domain [dec]

|

The bridge-domain was unable to remove the learned MAC address entry from it's database.

|

ether-infra

|

"If the error persists the router may need to " "be reloaded"

|

BDOMAIN_BE_SW-4-PORT_MAX_MAC_ENTRIES

|

4-Warning

|

The port [chars] has reached the maximum number of learned MAC entries [dec]

|

The specified port has reached the maximum number of learned MAC entries. It will not learn more until some of the entries are removed. This may happen when the entries age out. If this error persists it may indicate that there are too many nodes on the specified port or that the age out timer is too long.

|

ether-infra

|

"MAC entries should be removed by the system as " "they age out. No action is required."

|

BDOMAIN-3-MACSEC_BE_INIT_FAIL

|

3-Error

|

Bridge-domain MAC Security back-end subsystem did not initialize correctly Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-3-MAT_BE_DEL_FAIL

|

3-Error

|

Bridge-domain back-end subsystem failed to delete BD [dec] MAC Table entry [chars] Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-3-MAT_BE_INIT_FAIL

|

3-Error

|

Bridge-domain MAC Table back-end subsystem did not initialize correctly Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-3-PP_VFI_CFG_FAIL

|

3-Error

|

Unable to add this neighbor to the target bridge-domain Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-3-STAMAC_BE_INIT_FAIL

|

3-Error

|

Bridge-domain Static MAC back-end subsystem did not initialize correctly Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-3-STAMAC_SSP_SSO_STAMAC_CFG_FAIL

|

3-Error

|

Standby-SP cannot configure Static MAC to back-end subsystem after reaching SSO mode Reason: [chars].

|

An internal software error occurred.

|

ether-infra

|

LOG_STD_ACTION

|

BDOMAIN-4-MAC_LIMIT_VIOL_BD_LIMIT

|

4-Warning

|

Attempt to learn a new MAC on [chars] caused configured bridge-domain limit [dec] to be exceeded.

|

The bridge-domain specified in the system message is not allowed to learn addresses beyond the limit specified in the system message. A service instance belonging to this bridge-domain received a frame with unknown source MAC address and if this address is learnt it would cause the bridge-domain limit to be exceeded. The address has not been learnt.

|

ether-infra

|

-

|

BDOMAIN-4-MAC_LIMIT_VIOL_INST_LIMIT

|

4-Warning

|

Attempt to learn a new MAC on [chars] caused configured service instance limit [dec] to be exceeded.

|

The ethernet service instance specified in the system message is not allowed to learn addresses beyond the limit specified in the system message. This service instance received a frame with unknown source MAC address and if this address is learnt it would cause the limit to be exceeded. The address has not been learnt.

|

ether-infra

|

-

|

BDOMAIN-4-MAC_LIMIT_VIOL_SYS_LIMIT

|

4-Warning

|

Attempt to learn a new MAC on [chars] caused system limit [dec] to be exceeded.

|

It is not allowed to learn addresses beyond the system limit. A service instance received a frame with unknown source MAC address and if this address is learnt it would cause the system limit to be exceeded. The address has not been learnt.

|

ether-infra

|

-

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

BERT-3-BERT_ALREADY_TEST

|

3-Error

|

A BERT is already running

|

-

|

-

|

""

|

BERT-3-BERT_BAD_INTERFACE

|

3-Error

|

Interface [dec] is down BERT cannot be executed on this interface

|

-

|

-

|

""

|

BERT-3-BERT_INVPROFILE

|

3-Error

|

The Profile [dec] is not Valid

|

-

|

-

|

""

|

BERT-3-BERT_INVPROFILE_CHANGE

|

3-Error

|

Profile [dec] currently under test cannot modify

|

-

|

-

|

""

|

BERT-3-BERT_NO_CONT

|

3-Error

|

Controller [dec] does not exist

|

-

|

-

|

""

|

BERT-6-BERT_FINISH_TIMESLOTS

|

6-Information

|

Finished Generation of Data for timeslots [dec] to [dec] on interface [dec] using profile [dec]

|

-

|

-

|

""

|

BERT-6-BERT_RESULTS

|

6-Information

|

[chars]

|

-

|

-

|

""

|

BERT-6-BERT_START

|

6-Information

|

Starting BERT on Interface [dec] with Profile [chars]

|

-

|

-

|

""

|

BERT-6-BERT_TIMESLOTS

|

6-Information

|

No Results will be generated for this Test

|

-

|

-

|

""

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

BFD_HA-2-ET

|

2-Critical

|

[chars][dec]

|

Enhanced-timer error

|

c3pl

|

LOG_STD_ACTION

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

BFD_OFFLOAD-3-ALLOC_FAILED

|

3-Error

|

Allocation of [chars] memory failed for BFD Offload feature in QFP

|

Allocation of memory by the QFP BFD Offload feature microcode failed. The name of the memory chunk is specified in the message. This indicates a software failure

|

asr1k-bfd

|

LOG_STD_ACTION

|

BFD_OFFLOAD-3-HA_BULK_SYNC_FAIL

|

3-Error

|

rg [dec]

|

There was a failure such that BFD Offload domain bulk sync did not occur

|

cpp-ucode

|

LOG_STD_ACTION

|

BFD_OFFLOAD-3-HA_INVALID_STATE

|

3-Error

|

state [dec]

|

An invalid HA state was received from the HA infrastructure.

|

cpp-ucode

|

LOG_STD_ACTION

|

BFD_OFFLOAD-3-INIT_FAILED

|

3-Error

|

Initialization of the BFD Offload feature in QFP failed

|

Initialization of the BFD Offload feature in the QFP failed. This indicates a software failure.

|

asr1k-bfd

|

LOG_STD_ACTION

|

BFD_OFFLOAD-3-PKT_REPLICA_INIT_FAILED

|

3-Error

|

Failed to register with generic packet replication for BFD Offload feature in QFP

|

BFD Offload initialization of packet replication registration failed.

|

asr1k-bfd

|

LOG_STD_ACTION

|

BFD_PROXY-2-PROXY_IPC_INIT_FAILED

|

2-Critical

|

QFP BFD Proxy IPC interface initialization failure result: [dec].

|

Cisco internal software error. QFP BFD Proxy initialization detected that the IPC interface initialization failed. QFP BFD proxy will not be functional while this condition exists.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-3-BFD_MEM_EXTEND_FAILED

|

3-Error

|

BFD IPC subtype: [dec]

|

Extending memory failed.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-3-BFD_MEM_REQ_FAILED

|

3-Error

|

BFD IPC subtype: [dec]

|

Requesting more memory failed.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-3-PROXY_BAD_MSG

|

3-Error

|

QFP BFD Proxy received bad length message type [dec]

|

Cisco internal software error. QFP BFD Proxy received a corrupted message from control plane. This message will be ignored.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-3-PROXY_IPC_ALLOC_FAILED

|

3-Error

|

QFP BFD Proxy [chars] message lost due to message buffer allocation failure.

|

Cisco internal software error. QFP BFD Proxy message processing detected a message buffer allocation failure. The message is lost as the result of this condition.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-3-PROXY_IPC_SEND_FAILED

|

3-Error

|

QFP BFD Proxy [chars] message lost due to message sent failure result: [dec].

|

Cisco internal software error. QFP BFD Proxy message processing detected a message sent failure. The message is lost as the result of this condition.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-4-PROXY_INVALID_MSG

|

4-Warning

|

QFP BFD Proxy received invalid message type [dec]

|

Cisco internal software error. QFP BFD Proxy received an invalid message from control plane. This message will be ignored.

|

asr1k-bfd keyword:bfd

|

LOG_STD_ACTION

|

BFD_PROXY-4-PROXY_INVALID_MSG_LEN

|

4-Warning

|

QFP BFD Proxy IPC invalid length [dec]:[dec] len [dec] flags 0x[hec] source [dec]

|

Cisco internal software error. QFP BFD Proxy received invalid IPC message length from control plane. This message will be ignored.

|

asr1k-bfd keyword:bfd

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

BGP_LMM-3-ASSERT

|

3-Error

|

Assert failed at [chars]:[dec]

|

An internal software error has occurred

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-AUTOGEN

|

3-Error

|

[chars] Neighbor: [chars] Interface: [chars]

|

There was an error while auto-generating the mpls bgp forwarding command on an interface

|

mpls-vpn

|

"Manually configure the mpls bgp forwarding command" " on the interface referenced in the error message." "If the problem persists copy the message exactly as" "it appears and report it to your customer service" "representative"

|

BGP_LMM-3-CFC1

|

3-Error

|

[chars] [chars]

|

Error in BGP LMM and CFC interaction

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-CFC2

|

3-Error

|

[chars] [chars] [chars]

|

Interaction error between BGP LMM and CFC

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-IPRMCONNECT

|

3-Error

|

[chars] Address-family [chars]

|

BGP LMM AF registration/de-registration with IPRM failed

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-LSD1

|

3-Error

|

[chars] [chars]

|

Error in BGP LMM and LSD interaction

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-LSD2

|

3-Error

|

[chars] [chars] [chars]

|

Interaction error between BGP LMM and LSD

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-MEM

|

3-Error

|

[chars]

|

Error in memory management

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-NBRROUTE

|

3-Error

|

[chars] Neighbor: [chars] Interface: [chars]

|

A host route to an MPLS enabled BGP neighbor was not present in the routing table the problem was corrected by installing the route

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-PATH

|

3-Error

|

[chars] label: [dec] next hop: [dec]

|

Invalid information in a BGP path

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-REENTRY

|

3-Error

|

[chars]

|

A non re-entrant routine has been re-entered

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-SIZEMISMATCH

|

3-Error

|

Label table size [dec] mismatch checkpoint key creation failed

|

MPLS Label Table ID size mismatch.

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-3-VRFAGGR

|

3-Error

|

[chars] [dec]

|

Error during per VRF aggregate label processing

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-4-LABEL

|

4-Warning

|

[chars] [chars]

|

Error during allocation/freeing of a label

|

mpls-vpn

|

LOG_STD_ACTION

|

BGP_LMM-6-AUTOGEN1

|

6-Information

|

[chars] interface: [chars]

|

The mpls bgp forwarding command has been automatically configured on an interface

|

-

|

"This is an informational message no action is " "required by the operator"

|

BGP_LMM-6-MPLS_INIT

|

6-Information

|

MPLS has been [chars] for the BGP address-family [chars]

|

MPLS has been enabled/disabled for a given BGP address-family

|

-

|

"This is an informational message no action is " "required by the operator"

|

BGP_LMM-6-PERCE1

|

6-Information

|

Per CE label global keyid wrap trigger label reallocation

|

Per CE label global keyid wrap trigger label reallocation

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

BINDLABEL-3-BINDLABEL_ERR

|

3-Error

|

Bind label error [chars]

|

An error happen when create/lookup bind label.

|

BINDLABEL_COMPONENT

|

LOG_STD_ACTION

|

BINOS_LOGIN-3-AUTHERR

|

3-Error

|

The authentication process failed

|

-

|

iosxe-binos-utils

|

-

|

BINOS_LOGIN-3-NOTROOT

|

3-Error

|

login attempted to run without proper credentials.

|

"login can not be run without proper credentials."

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

"login can not be run without stdin set to tty"

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-PAMERR

|

3-Error

|

PAM error %s encountered.

|

"The system encountered a PAM error."

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BINOS_LOGIN-3-PWNOENT

|

3-Error

|

No entry for user %s in passwd file

|

"The username/password authenticated correctly

|

iosxe-binos-utils

|

-

|

BINOS_LOGIN-6-PAMAUTHDENY

|

6-Information

|

User was not authenticated

|

"User was not authenticated"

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

"The user tried and failed too many times to login."

|

iosxe-binos-utils

|

LOG_STD_NO_ACTION

|

BIPC-3-BIPC_PERFORMANCE

|

3-Error

|

buffer size request %u failed

|

"An internal buffer allocation has failed."

|

iosxe-binos-utils

|

"No action is required. If the problem persists

|

BIPC-3-SESSION_INVALID

|

3-Error

|

Invalid Session Slot=[dec] Session=0x%08x

|

An internal software error has occured. The IPC session was incorrectly not deleted when the slot went down.

|

DDTS_COMPONENT

|

LOG_STD_ACTION

|

BIPC-6-SESSION_DOWN

|

6-Information

|

IPCCL Session to [chars][dec] is DOWN

|

An internal software debug info to notify IPCCL session to specific slot went down.

|

DDTS_COMPONENT

|

"No action is required."

|

BIPC-6-SESSION_UP

|

6-Information

|

IPCCL Session to [chars][dec] is UP

|

An internal software debug info to notify IPCCL session to specific slot went up.

|

DDTS_COMPONENT

|

"No action is required."

|

BIPCMGR-3-INVALID_TDL_ERROR_ON_MARSHAL

|

3-Error

|

TDL epoch error on marshal %d unexpected: %s

|

The bipc manager has attempt to marshal a message to be sent. The tdl library has generated an error on marshal that is unexpected. The message was not sent.

|

iosxe-binos-utils

|

This is unexpected. Report this to Cisco TAC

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

BLACKBIRD_LIB-5-BB_INT_DETECTED

|

5-Notice

|

%s non-maskable interrupt detected

|

"NMI

|

cbr-platform-infra

|

-

|

BOOST_PERFORMANCE-2-CONFIG_REMOVED

|

2-Critical

|

Boost capability removed. Throughput will be defaulted on next reload. Reason: [chars]

|

Device no longer support boost throughput level

|

isr-smart-lic

|

-

|

BOOT_HOST_DHCP-3-ABORTING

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

BOOT_HOST_DHCP-4-WARNING

|

4-Warning

|

[chars]

|

Configure a Device via DHCP feature has experienced an unexpected condition which did not cause a failure but suggests things did not go correctly.

|

-

|

LOG_STD_NO_ACTION

|

BOOT_HOST_DHCP-6-INFO

|

6-Information

|

[chars]

|

This is an informational message generated while configuring a device via the dhcp feature.

|

-

|

LOG_STD_NO_ACTION

|

BOOT-0-APP_STARTFAILCRIT

|

0-Emergency

|

Failed to launch a critical process %s

|

"A process important to the chassis has failed."

|

iosxe-binos-utils

|

"Note the time of the message and investigate the error message logs to learn more about the problem. If the problem persists or cannot be resolved

|

BOOT-0-BOOT_BADDIMM

|

0-Emergency

|

WARNING: This memory configuration: %s is not supported on this platform!

|

"This memory configuration isn't supported on this platform."

|

iosxe-binos-utils

|

"Change memory configuration to a supported one."

|

BOOT-0-BOOT_COMPLETE_FAIL

|

0-Emergency

|

Critical boot tasks failed: %s

|

"The system has encountered a critical failure preventing successful boot."

|

iosxe-binos-utils

|

"Note the time of the error message and system logs for additional information on the problem. If you are unable to resolve this problem

|

BOOT-0-BOOT_NOSPACE

|

0-Emergency

|

WARNING: No space on bootflash %s for packages

|

-

|

iosxe-binos-utils

|

-

|

BOOT-0-BOOT_VERITY_CORRUPT

|

0-Emergency

|

Verity device %s is corrupted. Reloading FRU.

|

"The integrity check of the verity mapped device has failed."

|

iosxe-binos-utils

|

"Check image integrity."

|

BOOT-0-DRV_INITFAIL

|

0-Emergency

|

%s driver failed to initialize properly

|

"A kernel driver that is critical to the functioning of the system failed to initialialize properly."

|

iosxe-binos-utils

|

"Note the time of the error message and check the kernel error logs for additional information on the problem. If you are unable to resolve this problem

|

BOOT-0-DRV_LOADFAIL

|

0-Emergency

|

Failed to load driver %s ( %s )

|

"A kernel driver that was critical to the functioning of the system failed to load."

|

iosxe-binos-utils

|

"Note the time of the error message and check the kernel error logs for additional information on the problem. If you are unable to resolve this problem

|

BOOT-3-APP_STARTFAIL

|

3-Error

|

Failed to launch process %s

|

"A process that does not affect the forwarding of network traffic failed to start."

|

iosxe-binos-utils

|

"If the failed process is not something that needs to be corrected

|

BOOT-3-BOOTTIME_GET_ISSU_INFO_OF_REMOTE_CHASSIS_FAILED

|

3-Error

|

No format

|

Failed to get remote switch information for compatibility check. This could be for multiple underlying failures such as reachability of peer member lost or remote member not responding

|

iosxe-binos-utils

|

If standby is stuck retry with reloading standby. If standby does not comes up even after reloading attempts

|

BOOT-3-BOOTTIME_INCOMPATIBLE_SW_DETECTED

|

3-Error

|

Incompatible software detected. Details: %s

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

Mismatch detected. Details: %s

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

SMU file %s missing and system impact will be unknown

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

Failed to correct the SMU mismatch between the running version on active and %s. Pls abort the smu installation using 'install abort'

|

"The system tried to recover from the missmatch

|

iosxe-p-smu

|

-

|

BOOT-3-BOOTTIME_SMU_SYNC_FAILED

|

3-Error

|

Failed to copy the SMUs to switch %s. Reload cancelled and switch will be declared incompatible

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

"If chasfs/issu directory is missing on active

|

iosxe-binos-utils

|

-

|

BOOT-3-DUAL_BOOT_MEMORY

|

3-Error

|

Dual IOS boot indicated in ROMMON (%s)

|

-

|

iosxe-binos-utils

|

-

|

BOOT-3-EXT_ISSU_CHK_FAILED

|

3-Error

|

Detected booting up of standby RP with image beyond the ISSU domain of active RP by the %s process. The standby RP is forced to reset.

|

"If standby RP is booted up with an image which is beyond the ISSU software domain of the active RP's image

|

iosxe-binos-utils

|

-

|

BOOT-3-FLASH_READ_FAIL

|

3-Error

|

failed to get %s from flash

|

"Property not populated."

|

iosxe-binos-utils

|

"No user action is necessary. This is informative message."

|

BOOT-3-FSCK_FAILED

|

3-Error

|

filesystem on %s contains errors fsck couldn't resolve.

|

"A device's file system consistency check failed & fsck utility was unable to repair it."

|

iosxe-binos-utils

|

"If this occurs frequently

|

BOOT-3-MODECHANGE_FAIL

|

3-Error

|

[chars]. Requested by [chars]

|

This log indicates that device-mode operation failure While device-mode change and there are errors seen and requested by specified client

|

-

|

LOG_STD_NO_ACTION

|

BOOT-3-OPMODE_ERR

|

3-Error

|

Device-mode error : %s

|

"The system has encountered a device-mode failure during boot."

|

iosxe-binos-utils

|

"The device-mode booting err information captured with console logging For information

|

BOOT-3-PARTIAL_CORE_CLEANUP_FAILURE

|

3-Error

|

Partial core clean up failed for %s: %s

|

"During RP boot

|

iosxe-binos-utils

|

-

|

BOOT-3-SYSD_STARTFAIL

|

3-Error

|

Failed to launch boot task %s ( %s )

|

"A boot task failed to start."

|

iosxe-binos-utils

|

"If the failed boot task is not something that needs to be corrected

|

BOOT-4-BOOT_CORRUPT

|

4-Warning

|

Boot Partition corrupted.

|

"Boot Parition on the router is corrupted. Router booting from bootflash."

|

iosxe-binos-utils

|

"Contact Cisco technical support."

|

BOOT-5-BOOTTIME_RB_SYNC_FAILED

|

5-Notice

|

Failed to sync the SMUs to switch %s. Install rollback operation may get affected.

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

SMU mismatch from active detected. SMUs will be copied and switch %s will be reloaded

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

Running SMU mismatch from active dectected. System will try to correct it

|

-

|

iosxe-p-smu

|

-

|

BOOT-5-BOOTTIME_SMU_TEMP_ACTIVE_DETECTED

|

5-Notice

|

SMU file %s active temporary... SMU commit is pending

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

SMU file %s deactive temporary... SMU commit is pending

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

Device-mode logging : %s

|

"The device-mode booting information.:"

|

iosxe-binos-utils

|

"The device-mode booting information captured with console logging For information

|

BOOT-6-APP_START

|

6-Information

|

The process %s has started

|

"The process has successful launched and begun executing."

|

iosxe-binos-utils

|

"No user action is necessary. This message indicates the system is functioning normally and is provided for informational purposes only."

|

BOOT-6-DRV_LOAD

|

6-Information

|

Loaded driver %s

|

"A kernel driver that was critical to the functioning of the system was successfully loaded."

|

iosxe-binos-utils

|

"No user action is necessary. This message indicates the system is functioning normally and is provided for informational purposes only."

|

BOOT-6-MODECHANGE

|

6-Information

|

[chars]

|

This log indicates that device-mode operation is successful While mode change and there are no errors seen

|

-

|

LOG_STD_NO_ACTION

|

BOOT-6-PARTIAL_CORE_REMOVED

|

6-Information

|

Removed incomplete core file: %s

|

"On boot of the RP

|

iosxe-binos-utils

|

-

|

BP_CRIMSON-3-INITFAIL

|

3-Error

|

Initialization of the IOS BP Crimson facility failed [chars].

|

-

|

-

|

-

|

BPE-3-INVALID_IDB_TYPE

|

3-Error

|

Invalid IDB type passed [[dec] - [chars]]

|

Idb type passed is not supported by this function

|

-

|

LOG_STD_ACTION

|

BPE-3-INVALID_MAC

|

3-Error

|

Invalid MAC for slot [[dec]/[dec]/[dec]]

|

Could not get proper MAC address for a given slot/subcard/port

|

-

|

LOG_STD_ACTION

|

BPE-3-INVALID_PORT

|

3-Error

|

Port number[[dec]] is not valid

|

Port number is invalid

|

-

|

LOG_STD_ACTION

|

BPE-3-INVALID_SLOT

|

3-Error

|

Slot number[[dec]] is not valid

|

Slot number is invalid

|

-

|

LOG_STD_ACTION

|

BPE-3-MALLOC_FAILURE

|

3-Error

|

Malloc Failed [[chars]]

|

Could not allocate memory

|

-

|

LOG_STD_ACTION

|

BPE-3-NOT_REGISTERED

|

3-Error

|

Interface[[chars]] MAC is not registered

|

Interface registration with BPE driver is missing

|

-

|

LOG_STD_ACTION

|

BPE-3-NULL_IDB

|

3-Error

|

Null idb pointer [[chars]:[hec]]

|

Interface pointer is not initialized

|

-

|

LOG_STD_ACTION

|

BRELAY-3-LOCATE_FRU

|

3-Error

|

Command could not be executed. Target FRU could not be resolved

|

The brelay process is responsible for determining the target of a command

|

iosxe-binos-utils

|

-

|

BRI-1-INITFAIL

|

1-Alert

|

msgtxt_initfail

|

The hardware failed to initialize correctly.

|

-

|

"Repair or replace the controller."

|

BRI-1-NOMEMORY

|

1-Alert

|

msgtxt_nomemory

|

The requested operation could not be accomplished because of a low\n\ memory condition.

|

-

|

"Reduce other system activity to ease memory demands. If conditions\n\ warrant upgrade to a larger memory configuration."

|

BRI-4-NOSWITCH

|

4-Warning

|

msgtxt_initfail

|

ISDN leased line requires an ISDN switch type configure.

|

-

|

-

|

BRI-4-OVERSIZE_B1_MTU

|

4-Warning

|

Failed to set MTU of [dec] on [chars]. Can't support MTU over [dec].

|

User config IP MTU size not supported by BRI hardware.

|

-

|

"Reconfigure IP MTU base on the suggested range."

|

BRI-4-OVERSIZE_B2_MTU

|

4-Warning

|

Failed to set MTU of [dec] on [chars]. Can't support MTU over [dec].

|

User config IP MTU size not supported by BRI hardware.

|

-

|

"Reconfigure IP MTU base on the suggested range."

|

BRI-4-OVERSIZE_D_MTU

|

4-Warning

|

Failed to set MTU of [dec] on [chars]. Can't support MTU over [dec].

|

User config IP MTU size not supported by BRI hardware.

|

-

|

"Reconfigure IP MTU base on the suggested range."

|

BRIMUX-1-BADCODE

|

1-Alert

|

Software error: [chars]

|

An internal software error occurred.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADBRIMUX

|

3-Error

|

Slot [dec] [chars]

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADDLACK

|

3-Error

|

Slot [dec] BRIC failed to acknowledge download data block [dec]

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADDPM

|

3-Error

|

Slot [dec] DPM test failed at offset 0x[hec] expect 0x[hec] read 0x[hec]

|

A BRIMUX board hardware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADULADDR

|

3-Error

|

Slot [dec] BRIC wrong upload address received 0x[hec] requested 0x[hec]

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADULBLK

|

3-Error

|

Slot [dec] BRIC wrong block [dec] for data upload expect [dec]

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADULLEN

|

3-Error

|

Slot [dec] BRIC upload data length read [dec] truncate to [dec] bytes

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-3-BADULREQ

|

3-Error

|

Slot [dec] BRIC failed to send upload data block [dec]

|

A BRIMUX firmware problem may be present.

|

as

|

LOG_STD_ACTION

|

BRIMUX-4-HEARTBEAT

|

4-Warning

|

Slot [dec] BRIC lost heartbeat for [dec] seconds

|

A BRIMUX board hardware or firmware problem may be present.

|

as

|

LOG_STD_RECUR_ACTION

|

BRIMUX-5-CHANUPDOWN

|

5-Notice

|

B[dec] of BRI[dec] on slot [dec] BRIC changed state to [chars]

|

A B-channel on the BRIMUX board changed state.

|

as

|

LOG_STD_NO_ACTION

|

BRIMUX-5-PORTUPDOWN

|

5-Notice

|

BRI[dec] on slot [dec] BRIC changed state to [chars]

|

A port on the BRIMUX board changed state.

|

as

|

LOG_STD_NO_ACTION

|

BRIMUX-5-UPDOWN

|

5-Notice

|

Slot [dec] BRIC changed state to [chars]

|

A BRIMUX board changed state.

|

as

|

LOG_STD_NO_ACTION

|

BSC-2-NOMEM

|

2-Critical

|

No buffers available on interface [chars].

|

This message indicates that memory in the router was exhausted.

|

-

|

"Perform diagnostics on the router to locate the subsystem or interface\n\ responsible for consuming memory. The only method that will clear this\n\ situation is to reload the router."

|

BSC-3-BADLINESTATE

|

3-Error

|

Line state Tx when receiving [chars] on line [chars]

|

An unexpected receive occurred during a transmission.

|

-

|

"Verify that the line has been consistently defined in regards to the\n\ carrier. If a message report was sent hard-on stop and start the\n\ bisynchronous interface in question."

|

BSC-3-BADPEERTYPE

|

3-Error

|

Peer [chars] is incorrect type

|

This message occurs only when BSC local-ack is configured. It\n\ indicates the serial interfaces that are using the BSTUN tunnel are\n\ configured incorrectly that is both have been configured as a\n\ secondary.

|

-

|

"Reconfigure the serial interfaces correctly to be a primary and\n\ secondary pair."

|

BSR-4-CRP_NOT_CONFIGURED

|

4-Warning

|

Bootstrap message received from [inet] on [chars] SDWAN running SPT-only mode but Candidate-RP not configured locally.

|

In SDWAN spt-only networks it is expected that the cEdge is the candidate RP and elected RP if PIM BSR is running.

|

-

|

LOG_STD_ACTION

|

BSR-5-CBSR_REMOVED

|

5-Notice

|

Candidate-BSR on interface [chars] has been removed

|

This is performed because the interface card has been removed

|

-

|

LOG_STD_NO_ACTION

|

BSR-5-CRP_REMOVED

|

5-Notice

|

Candidate-RP on interface [chars] has been removed

|

This is performed because the interface card has been removed

|

-

|

LOG_STD_NO_ACTION

|

BSR-6-NO_FORWARD_BSR

|

6-Information

|

Dropping No-Forward Bootstrap message from [chars] on [chars]

|

This is performed because RFC 5059 No-Forward BSM is not supported.

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-2-NOBUF

|

2-Critical

|

Interface [chars] no buffer available to [chars]

|

A memory shortage existed at the time that the configuration command\n\ was issued. This condition is rare and under normal conditions\n\ temporary.

|

-

|

"Reconfigure the BSTUN group. If memory shortages persist call your\n\ technical support representative for assistance."

|

BSTUN-3-BADCONN

|

3-Error

|

CONN: bad connection [dec] peer: [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-BADLENOP

|

3-Error

|

[chars]: bad len or unknown op op [dec] len [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-BADMAGIC

|

3-Error

|

[chars]: wrong magic mine [hec] theirs [hec] [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-BADMAGICTCP

|

3-Error

|

[chars]: peer [chars] wrong magic mine [hec] theirs [hec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-BADPASSIVEOPEN

|

3-Error

|

passive open from [inet][dec] -> [dec] failed

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-CONNILLSTATE

|

3-Error

|

CONN: Peer [chars] illegal state [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-IFNOTSETUP

|

3-Error

|

Could not setup interface for protocol [chars]

|

BSTUN was unable to start the interface for handling the specified protocol traffic.

|

-

|

"If this message appears while you are configuring BSTUN check for\n\ other system errors such as no available memory in the router or the interface\n\ shutting down. If no obvious problem can be detected record all the displayed\n\ values and any other BSTUN error messages and contact your technical support\n\ representative."

|

BSTUN-3-NOGRPDEF

|

3-Error

|

No bstun group defined on interface [chars]

|

An action was taken that requires the previous definition of a BSTUN\n\ group number.

|

-

|

"Make sure "encapsulation bstun" and the "bstun group" have been\n\ defined for the interface."

|

BSTUN-3-NOPEER

|

3-Error

|

No peer configured to route frame with destination address [chars] bstun group [dec]

|

A BSTUN route has not been configured for the frame with a destination address.

|

-

|

"If this message appears while you are debugging bstun it indicates that no\n\ specific bstun route has been configured for the frames being received with\n\ the device address listed in the packet debug trace. You may choose to configure\n\ a bstun route or ignore this message."

|

BSTUN-3-SENDPUNT

|

3-Error

|

[chars]: sent [chars] to [chars]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-3-UNKPROTOEV

|

3-Error

|

Unknown protocol event [dec] on interface [chars]

|

An event passed to the BSTUN layer for processing could not\n\ be decoded.

|

-

|

"Perform a hard restart on the indicated interface."

|

BSTUN-4-DUPROUTE

|

4-Warning

|

Cannot define duplicate route on the\n\same group

|

This route command is defined on another interface belonging to the\n\same group. Cannot define duplicate route on the same group

|

-

|

"Consider defining a new group and moving this interface onto that\n\group"

|

BSTUN-4-PEERSTATE

|

4-Warning

|

Peer [chars] wrong state [dec] [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-4-SENDPUNTTCP

|

4-Warning

|

[chars]: sent [chars] to [[dec]][inet]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-6-CONNOPENFAIL

|

6-Information

|

CONN: peer [chars] open failed [chars] [[dec]]

|

An attempt to connect to a remote TCP BSTUN peer failed.

|

-

|

"Verify that the remote peer is accessible from this router that it is\n\ running software capable of supporting BSTUN and that it is configured\n\ correctly."

|

BSTUN-6-ERR

|

6-Information

|

[chars]: [chars]: [chars] op [hec] len [dec]

|

An internal software error occurred.

|

-

|

LOG_STD_RECUR_ACTION

|

BSTUN-6-OPENED

|

6-Information

|

[chars]: peer [chars] opened [previous state [chars]]

|

-

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-6-OPENING

|

6-Information

|

CONN: opening peer [chars] [dec]

|

-

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-6-PASSIVEOPEN

|

6-Information

|

passive open [inet][dec] -> [dec]

|

-

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-6-PEERSHUTDOWN

|

6-Information

|

shutting down peer [chars] on [chars]

|

A connection to a remote peer is being shut down. This is typically\n\ the result of user intervention in BSTUN reconfiguration or disabling.\n\ This is good expected behavior.

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-6-PROCEXIT

|

6-Information

|

Process terminating. Due to signal [dec]. Subcode [dec]. Address [hec].

|

The BSTUN background process is terminating.

|

-

|

"If this message appears while you are unconfiguring BSTUN no action\n\ is required. Otherwise record all the displayed values and any other\n\ BSTUN error messages and contact your technical support\n\ representative."

|

BSTUN-6-RECONNECT

|

6-Information

|

PHDR: reconnect from peer [chars]

|

A remote peer reestablished a connection to this router.

|

-

|

LOG_STD_NO_ACTION

|

BSTUN-6-TCPFINI

|

6-Information

|

peer [chars] closed [previous state [chars]]

|

A remote peer closed a BSTUN connection with this router.

|

-

|

"Examine the other router to see why it closed this connection with\n\ this peer. This can be caused by normal events such as\n\ reconfiguration."

|

BSTUN-6-TCPPEERSHUT

|

6-Information

|

[chars] [chars] [inet][dec]

|

This route closed a BSTUN connection with a remote peer.

|

-

|

"Examine this router to see why it closed this connection with this\n\ peer. This can be caused by normal events such as reconfiguration."

|

BTRACE_MANAGER-3-BTRT_ERR_MSG

|

3-Error

|

Btrace Rotate Error: %s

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

Btrace Manager UTF Filter Applied from conf file: %s

|

Btrace Filter Manager

|

polaris-trace

|

-

|

BTRACE_MANAGER-7-BTRT_LOG_MSG

|

7-Debug

|

Btrace Manager UTF Filter Applied from conf file: %s

|

Btrace Filter Manager

|

polaris-trace

|

-

|

BTRACE_TEST-3-BTRC_ERR_MSG

|

3-Error

|

BTRACE sample ERR errmsg

|

Btrace error message.

|

iosxe-binos-utils

|

This is a sample message.

|

BTRACE_TEST-4-BTRC_WARNING_MSG

|

4-Warning

|

BTRACE sample WARNING errmsg

|

Btrace warning message.

|

iosxe-binos-utils

|

This is a sample message.

|

BTRACE_TEST-5-BTRC_NOTICE_MSG

|

5-Notice

|

BTRACE sample NOTICE errmsg

|

Btrace notice message.

|

iosxe-binos-utils

|

This is a sample message.

|

BTRACE_TEST-6-BTRC_INFO_MSG

|

6-Information

|

BTRACE sample info errmsg

|

Btrace info message.

|

iosxe-binos-utils

|

This is a sample message.

|

BTRACE_TEST-7-BTRC_DEBUG_MSG

|

7-Debug

|

BTRACE sample DEBUGerrmsg

|

Btrace debug message.

|

iosxe-binos-utils

|

This is a sample message.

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

BUNDLES-3-ALLOCATION

|

3-Error

|

Bundle allocation error: [chars]

|

An internal software error occurred. It is likely that this error is caused by a low memory condition

|

OCE_DDTS_COMPONENT

|

LOG_STD_ACTION

|

BUNDLES-3-PLATFORMSPACE

|

3-Error

|

Platform attempted to access unreserved space

|

An internal software error occurred.

|

OCE_DDTS_COMPONENT

|

LOG_STD_ACTION

|

BUNDLES-3-TYPENOTISSUAWARE

|

3-Error

|

Bundle type [chars] must be ISSU aware to send to slots [chars]

|

-

|

-

|

-

|

BW_LICENSE-4-THROUGHPUT_MAX_LEVEL

|

4-Warning

|

Average throughput rate approached the licensed bandwidth of [chars] during [dec] sampling periods in the last 24 hours sampling period is [dec] seconds

|

-

|

-

|

-

|

BW_LICENSE-5-THROUGHPUT_THRESHOLD_LEVEL

|

5-Notice

|

Average throughput rate exceeded [dec] percent of licensed bandwidth of [chars] during [dec] sampling periods in the last 24 hours sampling period is [dec] seconds

|

-

|

-

|

-

|

C2950_MONITOR-3-C2950MONITOR_UNKNOWN_PARAM

|

3-Error

|

Unknown trap type:[dec] received in emt_call function.

|

Unknow trap type. Some feature requires this trap type to be handled

|

-

|

-

|

C3PL_TARGET-4- NOREG

|

4-Warning

|

No [chars] callback registered for [chars]. Using default function.

|

A support function for a specific kind of QoS attachment point is not available. A default behavior was applied instead.

|

C3PL_TARGET_DDTS_COMPONENT

|

-

|

C4K_IOSINTF-4-INTVLANALLOCFAIL

|

4-Warning

|

Failed to allocate internal VLAN for interface [chars]. The interface will remain down.

|

When a routed port or port channel interface is enabled it must allocate an internal VLAN in order to operate. If there are no internal VLANs available when an interface is enabled the interface remains down and this message is logged.

|

-

|

"An internal VLAN can be freed up by disabling some other routed port " "or port channel interface or by deleting a user configured VLAN in " "the 1006 to 4094 range. Once a VLAN is made available the interface " "will come up if it is disabled and re-enabled."

|

C4K_IOSINTF-4-REFLEXIVEACLNOTSUPPORTED

|

4-Warning

|

Reflexive Acls are not supported. Ignoring the [chars] entry.

|

Reflexive Acls are not supported. Aces with Evaluate and Reflect keywords are ignored.

|

-

|

"Do not configure Aces with Evaluate or Reflect keyword. "

|

C4K_IOSINTF-5-NOTXVLAN

|

5-Notice

|

Router Port [chars] has no internal vlan assigned to transmit packet

|

The L3 Interface specified does not have an internal vlan assigned.

|

-

|

-

|

C4K_IOSINTF-5-STALEPHYPORT

|

5-Notice

|

Dropping packets to be transmitted out on port [chars] Linecard in Slot [dec] may have been removed

|

During hot-swapping operations sometimes a prevously queued packet may be transmitted after a delay by which time the linecard does not exist anymore. This indicates such packets are being dropped

|

-

|

"This occurs when there are queued packets that are transmitted by which " "time the linecard in that slot has been removed already. If the problem " "persists even without any hotswapping operations please contact your " "Cisco Technical Support representative "

|

C4K_IOSINTF-5-TXL3PKTONPHYPORT

|

5-Notice

|

Transmitting L3 packet on a physical port [chars] that is part of [chars] [dec] packets. Make sure the physical port in the L3 port

|

The L3 protocols operate at the logical port level and not on physical port level. This message indicates an situation that causes L3 protocol packets to be sent on a physical port that is part of a bundle. This can happen if there is a misconfiguration. Maybe there is an ip address assigned to a physical port that is part of a layer 3 port channel

|

-

|

LOG_STD_ACTION

|

C4K_IOSINTF-5-TXPKTDROPONETHERCHANNEL

|

5-Notice

|

Dropping transmit packet out of interface [chars]

|

A packet to be transmitted out of a Port-Channel is being dropped during transitions in the Port-Channel membership

|

-

|

"This occurs when a packet is being transmitted out of the aggregate " "port by higher layer protocols but the software cannot find specific " "state information. This can temporarily happen when physical ports " "transition into or out of the channel. If the problem persists please " "contact your Cisco Technical Support representative"

|

C4K_IOSSYS-7-INVALIDVALUE

|

7-Debug

|

[chars] Type [dec] not handled returning a default of 0

|

This message is for debugging purposes. When you see this message report it to your technical support representative.

|

cat4000

|

LOG_STD_ACTION

|

C4K_REDUNDANCY-2- IOS_VERSION_CHECK_FAIL

|

2-Critical

|

[chars]

|

For proper operation of redundancy the system must be configured with symmetrical hardware and software. Here we have detected an IOS version mismatch between the Active and Standby. In this condition redundancy operations are not guaranteed.

|

-

|

"Configure the system so that the Active and Standby supervisors are running the same version of IOS."

|

C4K_REDUNDANCY-2- NON_SYMMETRICAL_REDUNDANT_SYSTEM

|

2-Critical

|

[chars]

|

For proper operation of redundancy the system must be configured with symmetrical hardware. Here we have detected mismatch between the Active and Standby hardware. In this condition redundancy operations are not guaranteed.

|

-

|

"Configure the hardware so that the Active and Standby supervisors are identical in all respects."

|

C4K_REDUNDANCY-2- POSTFAIL

|

2-Critical

|

POST failure on [chars] supervisor detected

|

Active supervisor failed POST. Standby supervisor will reset current active and attempt to become active.

|

-

|

"Please run offline diagnostics on the failed supervisor to isolate the failure"

|

C4K_REDUNDANCY-4- CONFIGSYNCFAIL

|

4-Warning

|

Persistent-config Sync to Standby supervisor failed.

|

Active supervisor failed to receive PLATFORM_SYNC_DONE message from Standby. Potential problem with Standby.

|

-

|

""

|

C4K_REDUNDANCY-5- CONFIGSYNC

|

5-Notice

|

The [chars] has been successfully synchronized to the standby supervisor

|

The configuration has been successfully synchronized to the standby supervisor

|

-

|

"This is an informational message. No action is required."

|

C4K_REDUNDANCY-5- CONFIGSYNC_RATELIMIT

|

5-Notice

|

The [chars] has been successfully synchronized to the standby supervisor

|

The configuration has been successfully synchronized to the standby supervisor This is a rate limited message. These messages are logged at 1 min interval when lots of messages are generated continuously

|

-

|

"This is an informational message. No action is required."

|

C4K_REDUNDANCY-6- ACTIVESUPNOTFOUND

|

6-Information

|

Active supervisor not found.

|

Informational message on standby supervisor when it fails to communicate with active supervisor

|

-

|

""

|

C4K_REDUNDANCY-6- ATTEMPTINGTOBECOMEACTIVE

|

6-Information

|

Attempting to become active supervisor.

|

Informational message on standby supervisor when it fails to communicate with active supervisor and attempts to takeover as active supervisor

|

-

|

""

|

C4K_REDUNDANCY-6- SWITCHOVER

|

6-Information

|

Switchover activity detected changing role from STANDBY to ACTIVE

|

Informational message on standby supervisor when it detects switchover activity

|

-

|

""

|

C4K_REDUNDANCY-6-INIT

|

6-Information

|

Initializing as [chars] supervisor

|

Informational message regarding the state of the supervisor

|

-

|

""

|

C4K_REDUNDANCY-6-MODE

|

6-Information

|

[chars] supervisor initializing for [chars] mode

|

Informational message regarding the redundancy mode of the supervisor

|

-

|

""

|

C5RSP-3-C5_BADIPC

|

3-Error

|

bad message received from the NMP

|

An unsolicited in band IPC message was received by the router from the NMP.

|

-

|

LOG_STD_NO_ACTION

|

C5RSP-3-C5_MACADRFAIL

|

3-Error

|

can't get C5 Line Card Mac Addr

|

An attempt by the RSP to query the C5IP for Vlan 0 IP address failed.

|

-

|

"Try these actions to remedy the problem: Reset the router from the NMP's console. If problems persist please RMA the router and or Catalyst 5000"

|

C5RSP-3-C5_NMPMACADRFAIL

|

3-Error

|

can't get NMP Mac Addr

|

An attempt by the RSP to query the C5IP for Vlan 0 MAC address failed.

|

-

|

"Try these actions to remedy the problem: Reset the router from the NMP's console. If problems persist please contact Cisco for replacement"

|

C5RSP-3-C5_SAGE0FAIL

|

3-Error

|

Length error occurred on dma channel 0

|

A hardware error has occurred on dma channel 0

|

-

|

"Report this error to your technical support representative."

|

C5RSP-3-C5_SAGE1FAIL

|

3-Error

|

Length error occurred on dma channel 1

|

A hardware error has occurred on dma channel 1

|

-

|

"Report this error to your technical support representative."

|

C5RSP-3-C5IP_SLOTFAIL

|

3-Error

|

can't get Catalyst 5000 Slot number of router

|

An attempt by the RSP to query the C5IP for theslot it is plugged into has failed.

|

-

|

"Try these actions to remedy the problem: Reset the router from the NMP's console. If problem persists please contact Cisco for replacement."

|

C5RSP-3-CANT_CREATE_VLAN

|

3-Error

|

vlan [dec] can not be created. media not supported

|

An attempt to create a vlan of a media that is not supported has failed

|

-

|

"Try these actions to remedy the problem: Configure the vlan with a different media type."

|

C5RSP-3-INVALID_LOVE_LETTER

|

3-Error

|

Invalid loveletter type [dec] sent by c5ip\n

|

IOS is receiving bogus messages from the C5IP.

|

-

|

LOG_STD_RECUR_ACTION

|

C5RSP-3-MAXVLAN_EXCEEDED

|

3-Error

|

can't configure more than 256 VLANS

|

The Vlan Router product can configure a maximum of 256 vlans.

|

-

|

"Try these actions to remedy the problem: Delete unused vlans before configure new ones."

|

C5RSP-3-NMP_DELETE_VLAN

|

3-Error

|

having problems deleting vlan [dec] on the NMP

|

In band IPC message to the NMP from the router to delete a vlan has failed.

|

-

|

"Try these actions to remedy the problem: Check the state of Vlan 0. Check the state of the C5IP via the front panel LED. Check the state of the NMP. Reset the router"

|

C5RSP-3-NMP_INIT_FAIL

|

3-Error

|

can't talk to NMP during initialization

|

In band IPC router initialization message to the NMP has failed

|

-

|

"Try these actions to remedy the problem: Check the state of Vlan 0. Check the state of the C5IP via the front panel LED. Check the state of the NMP. Reset the router"

|

C5RSP-3-NMP_PROG_FAIL

|

3-Error

|

NMP won't allow vlan [dec] configuration

|

In band IPC message to the NMP from the router to create a vlan has failed.

|

-

|

"Try these actions to remedy the problem: Check the state of Vlan 0. Check the state of the C5IP via the front panel LED. Check the state of the NMP. Reset the router"

|

C5RSP-3-RSM_NMP_BRIDGE_INVALID

|

3-Error

|

NMP returned invalid bridge id [dec] for [dec]\n

|

NMP returned invalid bridge id to the RSM

|

-

|

"Make sure that the tr-brf vlan on the RSM is configured on the NMP"

|

C5RSP-3-RSM_NMP_CONFIG_MISMATCH

|

3-Error

|

RSM NMP mismatch in config for [dec] RSM [dec] NMP [dec]\n

|

There is mismatch in config for this vlan on NMP and RSM

|

-

|

"Make sure that the params for this vlan are the same on NMP and on the RSM"

|

C5RSP-3-UNKNOWN_NMP_PROG

|

3-Error

|

unknown timer for NMP programming

|

An unknown timer event has expired.

|

-

|

LOG_STD_NO_ACTION

|

C5RSP-6-BRIDGE_AFU

|

6-Information

|

vlan [dec] could/could not be configured for bridging

|

A Vlan could not be reset with the proper bridging information.

|

-

|

"Try these actions to remedy the problem: Configure the vlan with or with bridging."

|

C5RSP-6-NOSWIDB

|

6-Information

|

vlan [dec] missing IDB

|

Internal data structure of the Vlan is missing.

|

-

|

LOG_STD_ACTION

|

C5RSP-6-VLAN_INFO_MISSING

|

6-Information

|

vlan [dec] info errant. something very wrong

|

Internal information about the Vlan is missing.

|

-

|

LOG_STD_ACTION

|

CABLE_CLC-3-CONFIG_MISMATCH

|

3-Error

|

Card type mismatch. config: [chars] is not consistent with the working mode in slot [dec]

|

There are several scenarios that the error message will be reported. Some cases can be recovered by CLC auto reloading. Eg. Kobal-R can work as 10GE or 100GE ifmod for DPIC-G2. If system reload with card pre-configured as DPIC-G2-10GE 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy DPIC-G2-10GE' while .board.conf was saved as DPIC-G2 100GE mode and Kobal boot up before card precfg parsing. Some cases need to shut down the lc first then change the configuration or change the pic card Eg. if the card is pre-configured as RPHY with the command 'card <slot_num>/0 cBR-CCAP-LC-40G r-phy' but a rf-pic card was inserted to the same slot. Or the card is pre-configured as ICMTS with the command 'card <slot_num>/0 cBR-CCAP-LC-40G' but a dpic card was inserted to the same slot. Or DPIC type is pre-configured as DPIC-G2 with the command 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy DPIC-G2-10GE' but a DPIC-G1 card was inserted to the same slot. Or DPIC type is pre-configured as DPIC-G1 with the command 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy' but a DPIC-G2 card was inserted to the same slot.

|

cmts-platform-infra

|

LOG_STD_ACTION

|

CABLE_CLC-3-UNSUPPORTED_DATA

|

3-Error

|

Data conversion error [chars] 0x%X

|

An internal software error has occured when converting the data specified in the message from one representation to another.

|

DDTS_COMPONENT

|

LOG_STD_SH_TECH_ACTION

|

CABLE_CLC-4-LCLOG_PARSE_ERR

|

4-Warning

|

Error parsing logger message: [chars] from subslot [dec]/[dec]

|

The carrier card passed down a logger message that could not be parsed.

|

cmts-platform-infra

|

LOG_STD_ACTION

|

CABLE_CLC-4-LCLOG_TOOLONG

|

4-Warning

|

Message too long from slot [dec]/[dec]: [dec] bytes

|

The carrier card passed down a logger message that is too long for\n\ the RP to handle.

|

cmts-platform-infra

|

LOG_STD_ACTION

|

CABLE_CLC-4-LOGGERMSGTOOBIG

|

4-Warning

|

Logger message length [dec] bytes exceeds the maximum allowed size

|

The carrier card attempted to send a large message to the Route Processor

|

cmts-platform-infra

|

LOG_STD_ACTION

|

CABLE_CLC-5-LOGGER_LC_REMOVED

|

5-Notice

|

Carrier Card [dec] removed

|

The carrier card was removed

|

cmts-platform-infra

|

LOG_STD_NO_ACTION

|

CABLE_IPCCL_LIB-4-EAGAIN

|

4-Warning

|

ipccl port %s throttling on

|

-

|

cbr-platform-infra

|

-

|

CABLE_IPCCL_LIB-4-SVC_EAGAIN

|

4-Warning

|

ipccl svc_id %s throttling on

|

-

|

cbr-platform-infra

|

-

|

CABLE_IPCCL_LIB-5-LOW_WATERMARK

|

5-Notice

|

ipccl port %s hit low watermark

|

-

|

cbr-platform-infra

|

-

|

CABLE_IPCCL_LIB-5-SVC_LOW_WATERMARK

|

5-Notice

|

ipccl svc_id %s hit low watermark

|

-

|

cbr-platform-infra

|

-

|

CABLE_UTIL-4-DC_INVOKE_ERR

|

4-Warning

|

Dynamic Command [chars] invoke failure

|

There are several scenarios that the error message will be reported. One case is line card boot up mode for different PIC type does not match to pre-configured PIC type. There two modes of the line card : ICMTS&RPHY and Kobal-R can work with DPIC-G1 or DPIC-G2 with different FW. Eg. if the card is pre-configured as RPHY with the command 'card <slot_num>/0 cBR-CCAP-LC-40G r-phy' but a rf-pic card was inserted to the same slot. Or the card is pre-configured as ICMTS with the command 'card <slot_num>/0 cBR-CCAP-LC-40G' but a dpic card was inserted to the same slot. Or DPIC type is pre-configured as DPIC-G2 with the command 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy DPIC-G2-<ifmod>' but a DPIC-G1 card was inserted to the same slot. Or DPIC type is pre-configured as DPIC-G1 with the command 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy' but a DPIC-G2 card was inserted to the same slot. Another case is Kobal-R working ifmod mismatch to precfg. Eg. if system reload with card pre-configured as DPIC-G2-10GE 'card <slot_num>/0 CBR-CCAP-LC-G2-R r-phy DPIC-G2-10GE' while .board.conf was saved as DPIC-G2 100GE mode and Kobal boot up before card precfg parsing then this error message will be reported however it can be recovered by CLC auto reloading.

|

DDTS_COMPONENT

|

"change the pre-config to another mode" "or replace the pic card"

|

CAC_TRACE_MESSAGE-5-EWLC_GEN_ERR

|

5-Notice

|

Call admission control : %s

|

General ewlc Error Message.

|

iosxe-binos-utils

|

LOG_STD_ACTION

|

CAC-3-MODIFY_FAIL

|

3-Error

|

CAC is enabled and per-flow rate modification results in CAC inconsistency. Remove and reapply CAC action in the class.

|

This is an issue in CAC. Probable cause: CAC state update fails. Check internal data bases.

|

qos

|

LOG_STD_ACTION

|

CAC-3-QOS_MODIFY_FAIL

|

3-Error

|

CAC is already functioning and configuration modification results in CAC inconsistency. Remove and reapply CAC action in the class.

|

This is an issue in CAC. Probable cause: CAC state update fails. Check internal data bases.

|

qos

|

LOG_STD_ACTION

|

CAC-6-MODIFY

|

6-Information

|

CAC is already functioning and configuration of per flow [dec] kbps will restart CAC invalidating CAC status for all flows.

|

This is a user modification. Active CAC flows will all unadmitted till reneg. After reneg flow admit/un-admit status may vary.

|

qos

|

LOG_STD_ACTION

|

CAC-6-QOS_MODIFY

|

6-Information

|

CAC is already functioning and a configuration modification will restart CAC invalidating current status for all flows.

|

This is a user modification. Active CAC flows will all unadmitted till reneg. After reneg flow admit/un-admit status may vary.

|

qos

|

LOG_STD_ACTION

|

CAF_CHECK-5-CAF_STATUS

|

5-Notice

|

CAF process is dead. Restarting it... .

|

"This is a test to test CAF Explanation part. "

|

iosxe-binos-utils

|

"This is a test to test CAF action part."

|

CALL_CONTROL-3-CCAPI_DB_ERR

|

3-Error

|

ccapi database error

|

Internal CCAPI conference or call record database error. This message represents an internal software fault and may manifest itself as dropped or hung calls.

|

voice-callcontrol

|

"Contact your technical support representative include the full text of\n\ the error message."

|

CALL_CONTROL-3-INVALID_PARAMETER

|

3-Error

|

An invalid parameter is passed to the function

|

This is due to coding error.

|

voice-callcontrol

|

"No action is required for the users"

|

CALL_CONTROL-3-NORAWMSG

|

3-Error

|

no free raw msg structure available from [chars] for signaling message

|

There were no rawmsg structures remaining in the system pools to alert the\n\ router of a voice or signaling event.

|

voice-callcontrol

|

"Check that the voice port for which the event was reported is\n\ still operational. If not clear the voice port."

|

CALL_CONTROL-3-STAT_MEMORY_CORRUPTED

|

3-Error

|

Memory corruption detected in memory=[hec] allocated for RTCP statistic

|

This is due to coding error

|

voice-callcontrol

|

"No action is required for the users"

|

CALL_CONTROL-6-APP_NOT_EXIST

|

6-Information

|

The requested application does not exist any more. The event for the callid [dec] is being discarded.\n

|

The event points to a session application which does not exist any more. The event is being discarded.

|

voice-callcontrol

|

"No action is required for the users"

|

CALL_CONTROL-6-APP_NOT_FOUND

|

6-Information

|

Application [chars] in dial-peer [dec] not found. Handing callid [dec] to the alternate app [chars].\n

|

The inbound dial-peer points to an unavailable application. The call is being handed to the alternate application or is rejected.

|

voice-callcontrol

|

"Reconfigure the dial-peer to have a valid application name or verify " "the application is accesible at its location."

|

CALL_CONTROL-6-CALL_LOOP

|

6-Information

|

The incoming call has a global identifier already present in the list of currently handled calls. It is being refused.\n

|

The incoming call has a global identifier already present in the list of currently handled calls. It means that the voice gateway has detected a loop in the call route.

|

voice-callcontrol

|

"Please check your configuration."

|

CALL_CONTROL-6-MAX_CONNECTIONS

|

6-Information

|

Maximum number of connections reached for dial-peer [dec]\n

|

The dial-peer in question has reached its maximum connections configurations. No more calls will be taken on this dial-peer.

|

voice-callcontrol

|

"No action is required however to increase the number of connections " "allowed to this dial peer see 'maximum connections' configuration under " "the dial-peer configuration mode."

|

CALL_CONTROL-6-NUMBERING_TYPE_NO_MATCH

|

6-Information

|

The called number numbering type did not match The event for the callid [dec] is being discarded.\n

|

The event points to a session application which does not exist any more. The event is being discarded.

|

voice-callcontrol

|

"No action is required for the users"

|

CALL_CONTROL-6-UNKNOWN_EXT_AGENT_RESET_ATTEMPT

|

6-Information

|

Request to reset an uknown external agent ID [dec] attempted.

|

A request to reset an external agent eg H323 Gatekeeper or MGCP CA etc

|

voice-callcontrol

|

LOG_STD_ACTION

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

CALL_MGMT-1-CALL_LIST

|

1-Alert

|

[chars]

|

The specific message text is supplied by the Call Management\n\ software. This indicates that internal data was corrupted\n\ due to a software error

|

-

|

LOG_STD_SH_TECH_ACTION

|

CALL_MGMT-1-CPM_Q_POOL

|

1-Alert

|

[chars]

|

The specific message text is supplied by the Call Management\n\ software. This indicates a memory exhaustion condition.

|

-

|

LOG_STD_REDUCE_ACTION

|

CALL_MGMT-1-INITSYS

|

1-Alert

|

[chars]

|

The specific message text is supplied by the Call Management\n\ software. This indicates an initialization failure. When this\n\ occurs the Call Management subsystem is not operational.

|

-

|

LOG_STD_ACTION

|

CALL_MGMT-4-CALL_DISC

|

4-Warning

|

[chars]

|

The specific message text is supplied by the Call Management\n\ software. This indicates that a call record is missing from\n\ active call list

|

-

|

LOG_STD_ACTION

|

CALLPROG-3-API_INIT

|

3-Error

|

api front init failed for [chars]

|

Failed to get free element from front end queue.

|

Call Progress Notification

|

"Platform requires additional free elements to properly function.\n\ Stop using Call Progress Notification applications.\n\ Call TAC to report the problem"

|

CALLRECORD-3-MCOM_TERSE_CALL_FAILED_REC

|

3-Error

|

[chars]

|

Terse Mcom Call Failed Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-3-MCOM_TERSE_CALL_REC

|

3-Error

|

[chars]

|

Terse Mcom Call Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-3-MICA_TERSE_CALL_FAILED_REC

|

3-Error

|

[chars]

|

Terse Mica Call Failed Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-3-MICA_TERSE_CALL_REC

|

3-Error

|

[chars]

|

Terse Mica Call Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-3-MODEM_CALL_REC_ERROR

|

3-Error

|

[chars]

|

Record Generated Exceeded Syslog Capability

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-6-MICA_TERSE_CALL_FAILED_REC

|

6-Information

|

[chars]

|

Terse Mica Call Failed Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLRECORD-6-MICA_TERSE_CALL_REC

|

6-Information

|

[chars]

|

Terse Mica Call Record

|

modem-management

|

LOG_STD_NO_ACTION

|

CALLTREAT_NOSIGNAL-3-HIGH_CPU_5SEC_LOAD

|

3-Error

|

System experiencing high cpu utilization.\n

|

System does not have enough CPU resources available to allocate \n\ a new resource.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Enter the <CmdBold>show proc cpu<NoCmdBold>\n\ command to see which processes are consuming the most CPU\n\ capacity and if appropriate reduce other system activity to \n\ ease CPU demands. By default the system will reject calls \n\ if the five-second CPU utilization on the gateway exceeds 89%. \n\ The default value can be overridden by enabling call treatment \n\ and entering the <CmdBold>call threshold global cpu-5sec<NoCmdBold> \n\ command."

|

CALLTREAT_NOSIGNAL-3-HIGH_CPU_AVERAGE_LOAD

|

3-Error

|

System experiencing high average cpu utilization.\n

|

Based on the average CPU utilization over a 60-second interval or an\n\ interval configured through the <CmdBold>call threshold\n\ poll-interval<NoCmdBold> command the system does not have \n\ enough CPU resources available to accept a new call.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Check to see if the current call setup\n\ rate is supported on this gateway. Enter the <CmdBold>show proc\n\ cpu<NoCmdBold> command to see which processes are consuming the \n\ most CPU capacity and if appropriate reduce other system\n\ activity to ease CPU demands. By default the system will reject \n\ calls if the five-second CPU utilization on the gateway exceeds 98%.\n\ The default value can be overridden by enabling call treatment and\n\ entering the <CmdBold>call threshold global cpu-avg<NoCmdBold>\n\ command."

|

CALLTREAT_NOSIGNAL-3-HIGH_CPU_ONE_MIN_LOAD

|

3-Error

|

System experiencing high cpu utilization over one minute interval.\n

|

Based on the average CPU utilization over a 60 second interval \n\ the system does not have enough CPU resources available.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Enter the <CmdBold>show proc cpu<NoCmdBold>\n\ command to see which processes are consuming\n\ the most CPU capacity and if appropriate reduce other system\n\ activity to ease CPU demands. By default the system will reject \n\ resource allocation if the five-second CPU utilization on the gateway exceeds 98%. "

|

CALLTREAT_NOSIGNAL-3-HIGH_IOMEM_USAGE

|

3-Error

|

System running low on I/O memory.\n

|

The system does not have enough free I/O memory.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of I/O memory\n\ for this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold> \n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ The high and low thresholds for I/O memory utilization can be\n\ configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global io-mem<NoCmdBold> command."

|

CALLTREAT_NOSIGNAL-3-HIGH_MEMORY_USAGE

|

3-Error

|

System running low on memory.

|

The system does not have enough free memory to allocated new resource.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of memory for\n\ this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold> \n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ By default the system will reject calls if there is less than 2% free\n\ processor memory on the gateway. This value can be overridden by \n\ enabling call treatment and entering the\n\ <CmdBold>call threshold global total-mem<NoCmdBold> command."

|

CALLTREAT_NOSIGNAL-3-HIGH_PROCMEM_USAGE

|

3-Error

|

System running low on processor memory.\n

|

The system does not have enough free processor memory.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of processor memory\n\ for this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold>\n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ The high and low thresholds for processor memory utilization can be\n\ configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global proc-mem<NoCmdBold> command."

|

CALLTREAT_NOSIGNAL-3-HIGH_TOTAL_CALLS

|

3-Error

|

High call volume.\n

|

The system is experiencing a high call volume.

|

call-treatment

|

"Disable call threshold modify the call threshold global\n\ high and low values or investigate the cause of the high resource\n\ utilization. The high and low thresholds for total number of calls\n\ can be configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global proc-mem<NoCmdBold> command."

|

CALLTREAT-3-HIGH_CPU_5SEC_LOAD

|

3-Error

|

System experiencing high cpu utilization. Processing for callID[dec] is rejected.\n

|

System does not have enough CPU resources available to accept\n\ a new call. The specified call was rejected.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Enter the <CmdBold>show proc cpu<NoCmdBold>\n\ command to see which processes are consuming the most CPU\n\ capacity and if appropriate reduce other system activity to \n\ ease CPU demands. By default the system will reject calls \n\ if the five-second CPU utilization on the gateway exceeds 89%. \n\ The default value can be overridden by enabling call treatment \n\ and entering the <CmdBold>call threshold global cpu-5sec<NoCmdBold> \n\ command."

|

CALLTREAT-3-HIGH_CPU_AVERAGE_LOAD

|

3-Error

|

System experiencing high average cpu utilization. Processing for callID[dec] is rejected.\n

|

Based on the average CPU utilization over a 60-second interval or an\n\ interval configured through the <CmdBold>call threshold\n\ poll-interval<NoCmdBold> command the system does not have \n\ enough CPU resources available to accept a new call. The specified \n\ call was rejected.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Check to see if the current call setup\n\ rate is supported on this gateway. Enter the <CmdBold>show proc\n\ cpu<NoCmdBold> command to see which processes are consuming the \n\ most CPU capacity and if appropriate reduce other system\n\ activity to ease CPU demands. By default the system will reject \n\ calls if the five-second CPU utilization on the gateway exceeds 98%.\n\ The default value can be overridden by enabling call treatment and\n\ entering the <CmdBold>call threshold global cpu-avg<NoCmdBold>\n\ command."

|

CALLTREAT-3-HIGH_CPU_ONE_MIN_LOAD

|

3-Error

|

System experiencing high cpu utilization over one minute interval. Processing for callID[dec] is rejected.\n

|

Based on the average CPU utilization over a 60 second interval \n\ the system does not have enough CPU resources available to accept\n\ a new call. The specified call was rejected.

|

call-treatment

|

"Ensure that the call setup rate is within the supported capacity of\n\ this gateway. Enter the <CmdBold>show proc cpu<NoCmdBold>\n\ command to see which processes are consuming\n\ the most CPU capacity and if appropriate reduce other system\n\ activity to ease CPU demands. By default the system will reject \n\ calls if the five-second CPU utilization on the gateway exceeds 98%. "

|

CALLTREAT-3-HIGH_IOMEM_USAGE

|

3-Error

|

System running low on I/O memory. Processing for callID[dec] is rejected.\n

|

The system does not have enough free I/O memory to accept a new call.\n\ The specified call was rejected.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of I/O memory\n\ for this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold> \n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ The high and low thresholds for I/O memory utilization can be\n\ configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global io-mem<NoCmdBold> command."

|

CALLTREAT-3-HIGH_MEMORY_USAGE

|

3-Error

|

System running low on memory. Processing for callID[dec] is rejected.\n

|

The system does not have enough free memory to accept a new call. \n\ The specified call was rejected.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of memory for\n\ this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold> \n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ By default the system will reject calls if there is less than 2% free\n\ processor memory on the gateway. This value can be overridden by \n\ enabling call treatment and entering the\n\ <CmdBold>call threshold global total-mem<NoCmdBold> command."

|

CALLTREAT-3-HIGH_PROCMEM_USAGE

|

3-Error

|

System running low on processor memory. Processing for callID[dec] is rejected.\n

|

The system does not have enough free processor memory to accept a new\n\ call. The specified call was rejected.

|

call-treatment

|

"Ensure that the gateway has the recommended amount of processor memory\n\ for this Cisco IOS feature set and version. Enter the \n\ <CmdBold>show mem<NoCmdBold> and <CmdBold>show proc mem<NoCmdBold>\n\ commands to see which processes are consuming the\n\ most memory. Check to see if the memory usage is appropriate for these\n\ processes and if so reduce other system activity to ease CPU demands.\n\ The high and low thresholds for processor memory utilization can be\n\ configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global proc-mem<NoCmdBold> command."

|

CALLTREAT-3-HIGH_TOTAL_CALLS

|

3-Error

|

High call volume. Processing for callID[dec] is rejected.\n

|

The system is experiencing a high call volume. There are not\n\ enough resources to accept a new call. The specified call was \n\ rejected.

|

call-treatment

|

"Disable call threshold modify the call threshold global\n\ high and low values or investigate the cause of the high resource\n\ utilization. The high and low thresholds for total number of calls\n\ can be configured by enabling call treatment and entering the\n\ <CmdBold>call threshold global proc-mem<NoCmdBold> command."

|

CALLTRKR-3-CALL_REC_ERROR

|

3-Error

|

[chars]

|

Record Generated Exceeded Syslog Capability

|

CallTracker

|

LOG_STD_NO_ACTION

|

CALLTRKR-3-NO_MEM

|

3-Error

|

Memory allocation failed for CT [chars] [dec] bytes

|

Calltracker couldn't allocate new record due to no free memory.

|

CallTracker

|

"Disable calltracker [no calltracker enable]. Run show memory to\n\ find out where is the memory been allocated."

|

CALLTRKR-3-PRINT_BUFFER

|

3-Error

|

calltrkr cli print buffer [chars]

|

calltrkr cli internal print buffer overflow.

|

Calltracker

|

"Stop to using calltrkr show commands call TAC to report the problem"

|

CALLTRKR-3-PROC

|

3-Error

|

can't spawn [chars]

|

Couldn't spawn calltracker process.

|

CallTracker

|

"Disable calltracker first [no calltracker enable] enable it again."

|

CALLTRKR-6-CALL_RECORD

|

6-Information

|

[chars]

|

Terse CallTracker Call Record

|

CallTracker

|

LOG_STD_NO_ACTION

|

CALLTRKR-6-MODEM_CALL_REC

|

6-Information

|

[chars]

|

Modem Verbose CallTracker Call Record

|

CallTracker

|

LOG_STD_NO_ACTION

|

CALLTRKR-6-MODEM_INFO_CALL_REC

|

6-Information

|

[chars]

|

Modem Information Verbose CallTracker Call Record

|

CallTracker

|

LOG_STD_NO_ACTION

|

CALLTRKR-6-MODEM_LINE_CALL_REC

|

6-Information

|

[chars]

|

Modem Line Verbose CallTracker Call Record

|

CallTracker

|

LOG_STD_NO_ACTION

|

CALLTRKR-6-MODEM_NEG_CALL_REC

|

6-Information

|

[chars]

|

Modem Negotiation Verbose CallTracker Call Record

|

CallTracker

|

LOG_STD_NO_ACTION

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

CAPWAP_FRAG-2-UNENABLED

|

2-Critical

|

[chars] feature not enabled at interface [chars] packet cannot be processed

|

Capwap Fragmentation feature as indicated not enabled by the control plane. This is a critical problem.

|

qfp

|

LOG_STD_ACTION

|

CAPWAP_FRAG-3-CAPWAP_FRAG_DBG

|

3-Error

|

Capwap Fragmentation encountered an error: [chars] [chars] %lu [chars] %lu

|

Capwap Fragmentation encountered a runtime error as indicated in the message with parameter data for debug

|

qfp

|

LOG_STD_ACTION

|

CAPWAP_FRAG-3-CAPWAP_FRAG_ERR

|

3-Error

|

Capwap Fragmentation encountered an error: [chars]

|

Capwap Fragmentation encountered a runtime error as indicated

|

qfp

|

LOG_STD_ACTION

|

CAPWAP_FRAG-3-INIT_FAILED

|

3-Error

|

Initialization of the CAPWAP_FRAG feature in QFP failed

|

Initialization of the CAPWAP_FRAG feature in the QFP failed. This indicates a software failure.

|

qfp

|

LOG_STD_ACTION

|

CAPWAP_FRAG-3-INVALID_QFP_NO

|

3-Error

|

Invalid qfp device no.: [chars]

|

Invalid qfp device no.

|

qfp

|

LOG_STD_ACTION

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_ACTIVE_CHECK_FAILED

|

3-Error

|

Unable to determine name of AP running active controller. Please ensure internal AP has joined and try again

|

Installer needs to check that the configured preferred master matches the current active controller AP name before reloading. However it was unable to determine the active controller AP name

|

ewcap-image

|

-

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

Failed to start downloading AP image version with error %s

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

External download for internal AP cannot start

|

-

|

ewcap-image

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_EXTERNAL_DOWNLOAD_IN_PROGRESS

|

3-Error

|

Controller performs another external transfer

|

-

|

ewcap-image

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_EWC_AP_GEN_ERR

|

3-Error

|

%% Error: %s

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

No sufficient space on flash to hold the image

|

iosxe-binos-utils

|

-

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

Internal AP has not joined the controller. Once internal AP is up

|

-

|

ewcap-image

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-3-CAPWAPIMGDWNLD_GEN_ERR

|

3-Error

|

%% Error: %s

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

Configured image download profile downloads AP image version %s; requires AP image version %s to join this controller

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

Image predownload is still in progress

|

-

|

ewcap-image

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-5-CAPWAPIMGDWNLD_EWC_AP_AP_LIST_EVENTS

|

5-Notice

|

List Event: %s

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

AP Event: Downloaded AP image %s was deleted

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

AP Event: Downloaded AP image %s without image node was deleted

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

Configured image download profile downloads AP image version %s

|

-

|

ewcap-image

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_DWNLD_COMPLETE_WITHOUT_NODE_DELETED

|

6-Information

|

AP Event: External Download complete and deleted for AP image %s without image node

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

corefiles and/or tracelogs have been deleted

|

-

|

iosxe-binos-utils

|

-

|

CAPWAP_IMGDWNLD_TRACE_MESSAGE-6-CAPWAPIMGDWNLD_EWC_AP_IMAGE_MMAPED

|

6-Information

|

EWC-AP Event: EWC-AP Controller image %s mmaped ... Timer started to unmap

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

EWC-AP Event: EWC-AP Controller image %s already mmaped in memory ... Timer to unmap reset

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

EWC-AP Event: EWC-AP Controller image %s unmapped from memory ... Timer to unmap Stopped

|

Controller image unmapped fro
