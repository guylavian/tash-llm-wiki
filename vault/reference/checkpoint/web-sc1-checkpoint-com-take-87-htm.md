---
title: "R81 Jumbo Hotfix Take 87"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-take-87-htm
tier: reference
source: http://sc1.checkpoint.com/documents/Jumbo_HFA/R81/R81.00/Take_87.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x R81 Jumbo Hotfix Take 87 | | | List of Resolved Issues and New Features | | Note - This Take contains all fixes from all earlier Takes. | ID | Product | Description"
---

# R81 Jumbo Hotfix Take 87

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Jumbo_HFA/R81/R81.00/Take_87.htm (capture: 2023-11-30, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Jumbo_HFA/R81/R81.00/Take_87.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2023-11-30)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# R81 Jumbo Hotfix Take 87

|

|

|

### List of Resolved Issues and New Features

|

|

Note - This Take contains all fixes from all earlier Takes.

|

ID

|

Product

|

Description

|

**Take 87**

Published on 27 June 2023 and declared as Recommended on 2 August 2023

|

PRJ-44424,
ACCESS-458

|

Security Management

|

NEW: Added a new field to the output of "*mgmt_cli show updatable-objects-repository-content*" command. This field displays the object's unique name as it is saved in the updatable objects repository.

|

PRJ-43520,
PMTR-89420

|

Security Management

|

NEW: It is now possible to add tags to Access rules and sections. A new field "tags" is added to the existing "*add/set rule & section*" Management APIs .

For example:

-

*mgmt_cli add access-section layer "Network" position 1 name "New Section 1" tags mytag*

-

*mgmt_cli add access-rule layer "Network" position 1 name "Rule 1" tags mytag*

|

PRJ-45294,
PMTR-86221

|

Security Management

|

**UPDATE**: Added ability to block policy installation if this policy contradicts another policy installed on the Security Gateway. In this scenario, the "*install-policy*" Management API command will now fail with "*Requested policy X does not match currently installed policy Y on gateway Z. To ignore this warning, set the 'ignore-warnings' flag to 'true'*". Refer to [sk180792](https://support.checkpoint.com/results/sk/sk180792).

|

PRJ-45489,
PRHF-28303

|

Security Management

|

**UPDATE**: Significant performance improvement for policy installation when using many layers (up to four times faster).

|

PRJ-45202,

ODU-843

|

Web SmartConsole

|

**UPDATE**: New features and improvements are released in Take 76 via self-updatable package. Refer to [sk170314](https://support.checkpoint.com/results/sk/sk170314).

|

PRJ-45471,
ODU-827

|

CPView

|

**UPDATE**: First release of CPviewExporter Release Updates. Refer to [sk180521](https://support.checkpoint.com/results/sk/sk180521).

|

PRJ-45464,
ODU-835

|

CPView

|

**UPDATE**: First release of CPotelcol (OpenTelemetry Collector) Release Updates. Refer to [sk180522](https://support.checkpoint.com/results/sk/sk180522).

|

PRJ-46339,
PRHF-28674

|

Security Gateway

|

In rare scenarios, memory corruption occurs during packet correction requiring fragmentation, this may cause the Security Gateway crash or freeze.

|

PRJ-45461,
PRJ-46430,
ODU-890,
ODU-898

|

Threat Prevention

|

**UPDATE**: Added Update 18 and Update 19 of Autonomous Threat Prevention Management integration Release. Refer to [sk167109](https://support.checkpoint.com/results/sk/sk167109).

|

PRJ-44951,
PRHF-28082

|

IPS

|

**UPDATE**: Mapping of IPs to country/flag in the Logs & Monitor view > Logs is now automatically updated every day.

|

PRJ-43604,

PRHF-22566

|

SecureXL

|

**UPDATE**: Added a new kernel parameter allowing to control the size of fragments table in SecureXL. To use it, set the kernel parameter "*sim_frag_limit_override*" with the new value and install policy. This can prevent fragment drops when having multiple instances in the Firewall.

|

PRJ-47511,
PMTR-93037

|

GaiaOS

|

**UPDATE**: Added notifications about the Expert mode login on Gaia Servers. Refer to [sk181230:](https://support.checkpoint.com/results/sk/sk181230)

1) Gaia sends an audit log to the Management Server / Log Server (SmartConsole > Logs & Monitor).

2) Gaia writes a log message to the */var/log/messages* file (for a local login and an SSH login).

These Gaia Clish commands are available to work with this feature:

-

To see the current state of this feature: *show audit login-notifier*

-

To enable this feature (this is the default): *set audit login-notifier on*

-

To disable this feature: *set audit login-notifier off*

|

PRJ-45906,
ODU-946

|

Scalable Platforms

|

**UPDATE**: Added Take 23 of Check Point Support Data Collector (CPSDC) for Scalable Platforms and Maestro Security Appliances. Refer to [sk164414](https://support.checkpoint.com/results/sk/sk164414).

|

PRJ-44960,
PMTR-85311

|

Scalable Platforms

|

**UPDATE**: Added a new log file to indicate the reason of member reboots if they are triggered by configuration mismatch - */var/log/configuration_reboot_info.log*.

|

PRJ-44961,
PMTR-89393

|

Scalable Platforms

|

**UPDATE**: Added a new log file - */var/log/pull_config_report.log*. It includes the summary of the "pull_config" action when it is performed on a member to indicate the reason for pull_config pnote/failures.

|

PRJ-45387,
ODU-914

|

HCP

|

**UPDATE**: Added Update 12 of HealthCheck Point (HCP) Release. Refer to [sk171436](https://support.checkpoint.com/results/sk/sk171436).

|

PRJ-44450,
PRHF-27276

|

Security Management

|

In rare scenarios, in Multi-Domain Security Management environments with many administrators that have custom permissions, SmartConsole is slow, and operations take longer than usual. Refer to [sk180681](https://support.checkpoint.com/results/sk/sk180681).

|

PRJ-43185,
PRHF-26778

|

Security Management

|

If a Security Gateway is added to a group after configuring an installation policy preset, the policy may not be installed on that Security Gateway. Refer to [sk181461](https://support.checkpoint.com/results/sk/sk181461).

|

PRJ-45872,
PRHF-28640

|

Security Management

|

In some scenarios, Access Policy Verification fails but the name of the failed rule is not specified.

|

PRJ-35493,
PRHF-21009

|

Security Management

|

The Data Center object may change the status to "inaccessible/deleted", although the Virtual Machine in Azure was not deleted.

|

PRJ-42421,
PRHF-26275

|

Security Management

|

An upgrade may fail when a Network object Group contains more than 32000 members.

|

PRJ-45059,
PRHF-28094

|

Security Management

|

In large Multi-Domain Security Management environments, login to SmartConsole may fail while High Availability synchronization is running. Refer to [sk180858](https://support.checkpoint.com/results/sk/sk180858).

|

PRJ-43558,
PRHF-26971,
PRJ-45049,
PRHF-27847,
PRJ-42547,
PRHF-26016

|

Security Management

|

In rare scenarios, in multi-site environments, Install Policy presets fail with "*Timeout during task progress*" or "*You have reached the maximum number of active sessions*". Refer to [sk180897](https://support.checkpoint.com/results/sk/sk180897).

|

PRJ-47101,
PRHF-29329

|

Security Management

|

Policy installation may fail with "*Target is not defined in the database*" error when the target name has many underscore or dash characters.

|

PRJ-45157,
PRHF-28175

|

Security Management

|

APP_ID may not be initialized when adding a new Check Point application via API, this may cause blocked access to several websites.

|

PRJ-45486,
PRHF-21566

|

Security Management

|

In rare scenarios, updating or deleting a cluster fails with "*Failed to save object xxxx . Server error is: Data required for operation*".

|

PRJ-42038,
PRHF-25898

|

Security Management

|

Editing an object in SmartConsole may fail with "*Server error is: Object not found (Code: x08003001D, Could not access file for write operation)*".

|

PRJ-43567,
PRHF-27059

|

Security Management

|

After Full synchronization, SmartConsole login from a Domain Management Server to the Security Management Server that is configured as High Availability may fail.

|

PRJ-43810,
PRHF-27187

|

Security Management

|

Login to SmartConsole with a RADIUS administrator from the SmartEvent Server may fail if this Server was upgraded. Refer to [sk180584](https://support.checkpoint.com/results/sk/sk180584).

|

PRJ-42619,
PRHF-26287

|

Security Management

|

When using the "Deployment from Local Paths and URLs" option, and inserting a correct path, the client is being deployed through the Management Server and not Locally as it should be deployed.

|

PRJ-45653,
PRHF-28407

|

Security Management

|

Packet mode search in SmartConsole may show rules that do not match the query if the query contains source, destination, and service.

|

PRJ-44994,
PRHF-27895

|

Security Management

|

In rare scenarios, login to SmartConsole fails, and opening Security Gateway objects times out.

|

PRJ-41327,
PRHF-25274

|

Security Management

|

If the Security Management Server is behind NAT, remote Management API login fails.

|

PRJ-44084,
PRHF-27440

|

Security Management

|

Login with SmartConsole to a Security Management Server may fail if using a DNS name instead of an IP address. Refer to [sk180514](https://support.checkpoint.com/results/sk/sk180514).

|

PRJ-42551,
PRHF-26118

|

Multi-Domain Security Management

|

After restoring a Multi-Domain Security Management Server, High Availability synchronization may fail with "*The Security Management Servers contain different Hotfixes*".

|

PRJ-45053,
PRHF-27948

|

Multi-Domain Security Management

|

In rare scenarios, in Multi-Domain multi-site environments, an IPS update on the Multi-Domain Security Management Server remains locked.

|

PRJ-40737,
PRHF-24558

|

Multi-Domain Security Management

|

Deleting a Domain from SmartConsole fails after a Domain Server was removed and the Domain has no Domain Servers.

|

PRJ-44968,
PRHF-28002

|

Multi-Domain Security Management

|

In rare scenarios, in Multi-Domain Security Management environments with over 500K network objects, login to SmartConsole fails with "*Connection timed out*" or "*Unable to connect to server*" messages.

|

PRJ-46086,
PRHF-28685

|

Multi-Domain Security Management

|

A scheduled Install Policy Preset may not have its next run time updated when:

-

The Multi-Domain Security Management Server was down while the preset was scheduled to run

-

There are over 50 presets defined

|

PRJ-45067,
PRJ-46161,
PRHF-28192,
PRHF-28143

|

Multi-Domain Security Management

|

In rare scenarios, in a Multi-Domain Security Management environment:

-

Login to the Security Management Server may fail with timeout.

-

Publish operations may take a long time.

|

PRJ-46508,
PRHF-28930

|

SmartConsole

|

Data Center objects may not appear as unused objects in the Object Explorer view, although they should.

|

PRJ-43597,
PRHF-27209

|

SmartConsole

|

Typo in the Compliance report - "*OSFP*" instead of "*OSPF*".

|

PRJ-39254,
PRHF-23374

|

Logging

|

In rare scenarios, many open connections on port 18196 are observed on the Multi-Domain Security Management Server or Multi-Domain Log Security Management Server.

|

PRJ-41593,
PRHF-25533

|

Logging

|

SmartEvent may generate false Anti-Bot / Anti-Virus related logs which do not contain any information.

|

PRJ-20171,
PRHF-14263

|

Logging

|

In large environments, after policy installation or when loading Real Time Monitor, RTMD CPU consumption may be high for several minutes and the process may exit when 4 GB of memory is reached.

|

PRJ-38479,
SL-6728

|

Logging

|

In specific network configurations, after installing a policy, the target IP address of the Log Server may differ from what was configured.

|

PRJ-41665,
PRHF-25662

|

Logging

|

In some scenarios, in the Logs & Monitor view, no results are shown when filtering updatable object names by the "dst_uo_name" field.

|

PRJ-36111,
PRHF-21819

|

Security Gateway

|

When on Microsoft Active Directory the "*mobile*" attribute value in DynamicID authentication preferred method is changed to an email address and then back to a phone number, OTP may still be sent to the email.

|

PRJ-44094,
PRHF-27460

|

Security Gateway

|

In some scenarios, the FWD process may unexpectedly exit and cause a short outage related to the BGP failure.

|

PRJ-44231,
PRHF-27318

|

Security Gateway

|

After policy installation, a VSX High Availability Cluster member may have a failover and generate a vmcore.

|

PRJ-44919,
PRHF-27936

|

Security Gateway

|

After an upgrade, memory usage may increase on all Security Gateway Modules, and the "*pkt_handle_f2v_if_needed: dropping packet (failed to send notification)*" error is printed in logs.

|

PRJ-45495,
PRHF-28324

|

Security Gateway

|

On the Security Gateway with Management Data Plane Separation (MDPS) enabled:

-

when adding a RADIUS Server from WebUI, a new MDPS task with the IP address of the Server may not be added,

-

when deleting a RADIUS Server, the MDPS task may not be deleted.

|

PRJ-42357,
PMTR-88174

|

Security Gateway

|

Latency in connection caused by a packet flow change from F2V to F2F.

|

PRJ-45396,
PRHF-28037

|

Security Gateway

|

Login to Mobile Access Portal when authenticating with SAML may fail with an "*Error while processing the request*" message. Refer to [sk180801](https://support.checkpoint.com/results/sk/sk180801).

|

PRJ-44999,
PRHF-27844

|

Security Gateway

|

In a Maestro environment, an encrypted over SSH or RDP connection may get closed when handled by the wrong member.

|

PRJ-44310,
PRHF-27439

|

Security Gateway

|

In rare scenarios, modifying the "*fwmultik_temp_conns_enabled*" parameter on-the-fly leads to the Security Gateway crash.

|

PRJ-42529,
PRHF-25233

|

Security Gateway

|

In some scenarios, while processing H323 traffic, the Security Gateway may unexpectedly restart.

|

PRJ-45477,
PRHF-28350

|

Security Gateway

|

Security Gateway may crash when running kernel debugs of the "UP" module.

|

PRJ-44250,
PRHF-27426

|

Security Gateway

|

When setting "*cphwd_enable_ecmp = 1*" (to route by the source and destination IP address), the Security Gateway may route the traffic to the wrong MAC.

|

PRJ-44953,
PMTR-86007

|

Security Gateway

|

When Check Point Active Streaming (CPAS) is used, and the Server's MSS is bigger than the client's MSS, packet fragmentation may occur.

|

PRJ-44976,
PRHF-27997

|

Security Gateway

|

Latency in loading websites when using Security Gateway as a Proxy with HTTPS Inspection enabled. Refer to [sk180673](https://support.checkpoint.com/results/sk/sk180673).

|

PRJ-45185,
PMTR-90969

|

Security Gateway

|

Traffic stops working after a Security Gateway Member recovers from a failure. Refer to [sk180705](https://support.checkpoint.com/results/sk/sk180705).

|

PRJ-45448,
PRHF-28277

|

Security Gateway

|

When the Security Gateway handles specific HTTP requests, memory failure may occur. CPView registers SMEM failure.

|

PRJ-46686,
PMTR-91240

|

Security Gateway

|

When adding a new connection, the "Smart Connection Reuse" feature may cause errors in *fwk.elg* and connection drops.

|

PRJ-45954,
PMTR-83450

|

Security Gateway

|

When HTTPS Inspection is enabled, website loading in Firefox fails or is slow, after a few seconds, the "*NS_ERROR_ABORT*" error appears in the network tab of Firefox. Refer to [sk180873](https://support.checkpoint.com/results/sk/sk180873).

|

PRJ-38110,
PRHF-22608

|

Security Gateway

|

In some scenarios, the Security Gateway may crash.

|

PRJ-44603,
PMTR-86732

|

Security Gateway

|

Stack buffer overflow may occur in the FWGTP process.

|

PRJ-46536,
PRHF-12636

|

Security Gateway

|

The FWK process may unexpectedly exit while processing the mail flow and generate a core dump.

|

PRJ-41966,
PRHF-25829

|

Security Gateway

|

When adding another loopback interface in an MDPS environment, it is shown in MPLANE and not in DPLANE as expected.

|

PRJ-46644,
PRHF-28694

|

Security Gateway

|

Incorrect parsing of GTP-U traffic may cause anti-spoofing drops.

|

PRJ-44854,
PRHF-27465

|

Security Gateway

|

Web Security parsing error "*illegal header format detected: Missing quotation mark*" of content-disposition header - that contains a filename* parameter or an unquoted parameter.

|

PRJ-44751,
PRHF-27707

|

Security Gateway

|

Policy installation may fail with "*Error 2000240*" because of an IPv6 flow issue.

|

PRJ-44550,
PRHF-27765

|

Threat Prevention

|

In some scenarios, the FWD process unexpectedly exits, and the Security Group Members state flaps between Active and Down during an Anti-Bot Blade update.

|

PRJ-42584,
PMTR-88424

|

Threat Prevention

|

When using a host with automatic static NAT in a Threat Prevention policy object, the rule may not be enforced.

|

PRJ-44199,
PMTR-89130

|

Threat Prevention

|

When IPS Blade is enabled, the Security Gateway may crash.

|

PRJ-44569,
PRHF-27749

|

Threat Prevention

|

After an upgrade, adding an IoC feed with IP range indicator type may fail with "*Feed format problem. Bad or Empty feed*".

|

PRJ-45561,
PRHF-21271

|

Threat Prevention

|

In some scenarios, Anti-Virus and Anti-Bot updates on Maestro Security Group Members may fail.

|

PRJ-39346,
PRHF-23473

|

Identity Awareness

|

There may be connectivity issues and high CPU spikes on PDP when installing policy.

|

PRJ-44315,
PRHF-27270

|

Content Awareness

|

When Content Awareness Blade is enabled, there is a limitation of the file size ([sk118516](https://support.checkpoint.com/results/sk/sk180808)). However, when the source object of the Content Awareness rule does not match the current connection, the limitation is not applied on this connection.

|

PRJ-45427,
PRHF-28304

|

Application Control

|

Some TLS1.3 applications without SNI do not match the rules.

|

PRJ-41654,
PRHF-25585

|

IPS

|

Running the "*ips stats*" command in CLI may cause the IPS process to unexpectedly exit with core dumps.

|

PRJ-45754,
PRHF-15953

|

Anti-Virus

|

The RAD process CPU utilization may be high when Anti-Virus engine processes many reverse DNS queries.

|

PRJ-46278,
PRHF-28749

|

Anti-Virus

|

Importing a custom intelligence feed containing IP ranges may fail.

|

PRJ-45098

|

Mobile Access

|

SSL Network Extender (SNX) may randomly disconnect after a version upgrade. Refer to [sk173765](https://support.checkpoint.com/results/sk/sk173765).

|

PRJ-46401,
PRHF-28925

|

Mobile Access

|

Sending emails with attachments via Capsule Workspace may fail on iOS.

|

PRJ-45193,
PRHF-28182

|

Mobile Access

|

In rare scenarios, IOS users are unable to send emails using Capsule Workspace business mail.

|

PRJ-45162,
PMTR-91017

|

ClusterXL

|

A VRRP cluster member may be stuck in boot after a cluster upgrade.

|

PRJ-44873,
PRHF-27540

|

SecureXL

|

Traffic may be dropped and the FWACCEL core file is generated.

|

PRJ-44454,
PRHF-27561

|

ClusterXL

|

After several failovers in a cluster, connections may fail to synchronize. This can cause a timeout and the "*first packet isn't syn*" drops.

|

PRJ-44676,
PRHF-27803

|

SecureXL

|

After an upgrade, packets passing through a Remote Access VPN tunnel in a VSX environment may be silently dropped.

|

PRJ-45378,
PRHF-26701

|

Routing

|

A VRRP/VRRP6 interface may go into Master/Master state.

|

PRJ-41964,
MBS-16158

|

Routing

|

Routing log messages generated when Standby cluster members reconnect to members in Master state are not clear.

|

PRJ-44708,
PRHF-27240

|

Routing

|

An IGMP group with an expiration time of 7101 weeks should be deleted when it reaches 0 seconds, but instead, it may remain at 7101 weeks until a membership report is sent, then it resets to the interval of that interface.

|

PRJ-44939,
PRHF-23766

|

Routing

|

After an update, multicast traffic may be dropped.

|

PRJ-44923,
PMTR-90799

|

Routing

|

When PIM and state refresh are enabled, the state refresh message may not be sent automatically after a failback in ClusterXL HA Primary Up mode.

|

PRJ-41799,
PMTR-87520

|

Routing

|

Configuring OSPFv2 Graceful Restart and passive OSPF interfaces at the same time can cause graceful restart failures.

|

PRJ-45183
ROUT-2353

|

Routing

|

Cluster member may stop sending multicast PIM traffic after failover or a reboot. Refer to [sk180669](https://support.checkpoint.com/results/sk/sk180669).

|

PRJ-41116,
PRHF-23620

|

Routing

|

There may be high CPU utilization and slow recovery of the ROUTED process after a failover.

|

PRJ-41961,
MBS-16159

|

Routing

|

In some scenarios, a Security Group Member failover can trigger routes to be lost on other members in the Security Group.

|

PRJ-45832,
PMTR-82733

|

Routing

|

The ROUTED daemon may unexpectedly exit because of multi-threading issues.

|

PRJ-46127,
ROUT-2801

|

Routing

|

The ROUTED daemon may unexpectedly exit when aggregating routes with long AS paths.

|

PRJ-44704,
PRHF-27225

|

Routing

|

Multicast receivers send IGMP membership reports, but the outbound interfaces are missing from the routing table.

|

PRJ-46357,
PMTR-73657

|

Routing

|

Routes marked as "stale" may be redistributed via BGP during graceful restart.

|

PRJ-45467,
PRHF-28353

|

VPN

|

StrongSWAN Remote Access authentication fails when the LDAP lookup type is not the default method.

|

PRJ-44828,
PRHF-27569,

PRJ-44990,
PRHF-28061,

PRJ-46301,
PRHF-28849

|

VPN

|

-

Remote Access clients are unable to connect using Machine Certificate Authentication when the certificate has OCSP and CRL but the gateway is unable to resolve properly the OCSP or to get a proper answer from the OCSP server. Refer to [sk179434](https://support.checkpoint.com/results/sk/sk179434).

-

OCSP is disabled on the user's IIS Server, but the Security Gateway does not fall back to the CRL method. Refer to [sk179434](https://support.checkpoint.com/results/sk/sk179434).

-

Security Gateway sends *defaultCert* to the third party instead of an OCSP certificate. An unexpected OCSP response may cause a VPN gateway to stop using its certificate until the next policy installation. Refer to [sk180683](https://support.checkpoint.com/results/sk/sk180683).

|

PRJ-45918,
PRHF-28589

|

VPN

|

The FWM process may unexpectedly exit at startup because of an incorrect VPN key initiation.

|

PRJ-43826,
PRHF-27339

|

VPN

|

In a Site to Site VPN, when one of the sites is a cluster in Load Sharing mode, it can cause incorrect destination member calculation for asymmetric connection and the traffic might be dropped. Refer to [sk180855](https://support.checkpoint.com/results/sk/sk180855).

|

PRJ-41969,
PRHF-25866

|

VSX

|

Increasing the MTU value of a bonded tagged interface may not be possible.

|

PRJ-44088,
PRHF-27224

|

VSX

|

Values provided by the VSX OID tree: 1.3.6.1.4.1.2620.1.16.22.5.1 may be incorrect.

|

PRJ-45144,
PRHF-28154

|

VSX

|

Some packets may disappear when using the i40e driver, and VMAC is configured on the cluster.

|

PRJ-45400,
PRHF-28365

|

VSX

|

Warp interfaces may appear in VS0 and disrupt connectivity when editing a Virtual Switch with a bond and VLANs.

|

PRJ-44744,
PMTR-90616

|

VSX

|

Virtual System's interfaces may be missing when running the Clish command "*show/save configuration*".

|

PRJ-45004,
PRHF-28080

|

VSX

|

A VSX Security Gateway may crash while attempting to collect statistics after running the "*cpstop*" command.

|

PRJ-29905,
PMTR-72562

|

Gaia OS

|

It may not be possible to enter a snapshot description with more than one word.

|

PRJ-45862,
PMTR-91668

|

Gaia OS

|

Gaia backup may fail, leaving a temporary partition behind. Any new attempt to create a new backup returns an error.

|

PRJ-41908,
PRHF-25737

|

Gaia OS

|

Gaia WebUI logs are printed with "info" severity.

|

PRJ-42778,
PRHF-26416

|

Gaia OS

|

Scheduled SCP snapshots to a Windows Server may fail with the "*Failed to connect to remote server. Please validate connection*".

|

PRJ-45564,

ACCHA-2110

|

Gaia OS

|

The *$FWDIR/log/fwd.elg* file may get corrupted during log rotation. Refer to [sk180728](https://support.checkpoint.com/results/sk/sk180728).

|

PRJ-45791,
PRJ-42015

|

CloudGuard Network

|

Deleting one hundred IP addresses or more from the Security Gateway at once may fail, resulting in recurrent deletion retries.

|

PRJ-45539,
PRHF-27987

|

CloudGuard Network

|

AWS Data Center mapping fails when an interface subnet is missing from the list of subnets.

|

PRJ-46474,
PMTR-90803

|

VoIP

|

SIP traffic may be dropped and "*kiss_htab_bl_infra_slink: failed "earlynat_sport_ghtab_bl":3 reason: KISS_HTAB_BL_SLINK_LIMIT_REACHED*" is printed in the *fwk.elg* file.

|

PRJ-44613,
PRHF-27502

|

VoIP

|

In rare cases, SIP UDP traffic may cause Security Gateway to crash because of a memory allocation issue.

|

PRJ-43516,
PRHF-26939,

PRJ-32398,
PRHF-19493

|

VoIP

|

After an upgrade, VoIP, and SIP / H323 traffic may be dropped in the VPN tunnel. Refer to [sk179651](https://support.checkpoint.com/results/sk/sk179651).

|

PRJ-42616,
PMTR-76837

|

Scalable Platforms

|

The FW process may unexpectedly exit, producing a core dump file.

|

PRJ-45884,
PMTR-90935

|

Scalable Platforms

|

In VSLS mode, SNMP traffic may incorrectly be forwarded to SMO instead of DR manager of the corresponding Virtual System.

|

PRJ-44926,
PMTR-86526

|

Scalable Platforms

|

After an upgrade, local IPv6 traffic from Active members may fail.

|

PRJ-41940,
PMTR-87577

|

Scalable Platforms

|

When adding a new Virtual System and installing a policy, member state may change to Down.

|

PRJ-42513,
PMTR-88150

|

Scalable Platforms

|

Upon failover/failback, multicast packets are sent to Active members only. The member that changed state from Down to Active starts receiving the multicast packets before the route is resolved. This may impact traffic.

|

PRJ-42263,
ACCHA-2021

|

Scalable Platforms

|

Excessive "*cphwd_get_device_accelerated_ifs: too many interfaces (32,XXX)*" messages may log to *$FWDIR/log/fwk.elg*. Refer to [sk180439](https://support.checkpoint.com/results/sk/sk180439).

|

PRJ-32729,
PMTR-72467

|

Scalable Platforms

|

When there is a connectivity issue in the cluster, OSPF packets may be sent with delays and cause an outage.

|

PRJ-44527,
PMTR-78822

|

Scalable Platforms

|

License is not copied from SMO to all other members if other members are in Down state.

|

PRJ-43219,
CST-312

|

Carrier Security

|

Security Gateway drops GTP traffic with the reason "*Static IP not allowed*". See [sk181506](https://support.checkpoint.com/results/sk/sk181506).

|

PRJ-43223,
CST-316

|

Carrier Security

|

Security Gateway drops GTP Echo Response traffic with the reason "*Wrong Destination Port*". See [sk181507](https://support.checkpoint.com/results/sk/sk181507).

|

PRJ-46672,
PRHF-28770

|

Carrier Security

|

Packet corruption, leading to traffic and performance issues.

|

PRJ-46675,
PRJ-46681,
PRHF-29045,
PRHF-28963,

PRJ-46678,
PRHF-28973

|

Carrier Security

|

After an upgrade, GTP traffic and memory issues may occur.

22 November 2023 [© 2020 - 2023 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
