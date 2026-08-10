---
title: "R81.10 Jumbo Hotfix Take 113"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-take-113-htm
tier: reference
source: http://sc1.checkpoint.com/documents/Jumbo_HFA/R81.10/R81.10/Take_113.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x R81.10 Jumbo Hotfix Take 113 | | | | | Note - This Take contains all fixes from all earlier Takes. | ID | Product | Description | **Take 113** Released on 6 Septemb"
---

# R81.10 Jumbo Hotfix Take 113

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Jumbo_HFA/R81.10/R81.10/Take_113.htm (capture: 2023-11-30, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Jumbo_HFA/R81.10/R81.10/Take_113.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2023-11-30)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# R81.10 Jumbo Hotfix Take 113

|

|

|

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

**Take 113**

Released on 6 September 2023

|

PRJ-47121,
PMTR-92660

|

Anti-Spam

|

**NEW**: We have extended the grace period of Anti-Spam Blade to support you for 90 days following contract expiration to continue providing the best security value during the renewal process.

|

PRJ-48299,
PMTR-93298

|

SmartConsole

|

**UPDATE**: Added a pop-up message explaining that it is not possible to add an exception to a Global Domain policy from a local Domain when clicking "*add exception*" in a Global rule.

-

Requires installing SmartConsole Build 417 (or higher).

|

PRJ-48317,
ODU-1121

|

Web SmartConsole

|

**UPDATE**: New features and improvements are released in Take 81 via a self-updatable package. Refer to [sk170314](https://support.checkpoint.com/results/sk/sk170314).

|

PRJ-46557,
PMTR-92206

|

Security Gateway

|

**UPDATE**: Added a new option in *domains_tool*, which allows to retrieve IP addresses of multiple Domains - "*-md <list of domains>*". Refer to [sk161632](https://support.checkpoint.com/results/sk/sk161632).

|

PRJ-44243,
PMTR-87141

|

Mobile Access

|

**UPDATE**: Enhanced *PushReport* (a troubleshooting tool for Mobile Access Blade):

-

changes in the cloud service configuration,

-

stability improvement.

|

PRJ-46315,
PMTR-90870

|

ClusterXL

|

**UPDATE**: When enabling the VMAC feature, *link_monitoring* on the cluster members will now be configured automatically.

|

PRJ-47677,
PMTR-88036

|

VPN

|

**UPDATE**: Added SAML authentication support for Capsule Connect / Capsule VPN.

|

PRJ-44280,
PMTR-86206

|

VSX

|

**UPDATE**: In VSX, removed the redundant option to change CoreXL mode from USFW to Kernel mode.

|

PRJ-48339,
ODU-1081

|

CloudGuard Network

|

**UPDATE**: Added Take 20 of Public Cloud CA Bundle. Refer to [sk172188](https://support.checkpoint.com/results/sk/sk172188).

|

PRJ-45727,
PMTR-91551

|

Harmony Endpoint

|

**UPDATE**: Added new file types supported by Harmony Endpoint Threat Emulation blade.

|

PRJ-45771,
PMTR-90618

|

Scalable Platforms

|

**UPDATE**: Added ability to stop configuration mismatch repeated reboots for debugging purposes. The new command is " *cpha_blade_config auto_reboot <on/off>*".

|

PRJ-48196,
PMTR-91032

|

Scalable Platforms

|

**UPDATE**: Added ability to use Generic Data Centers and Dynamic Objects with Maestro cluster, not just for a separate Security Gateway.

|

PRJ-48404,
ODU-1113

|

HCP

|

**UPDATE**: Added Update 13 of HealthCheck Point (HCP) Release. Refer to [sk171436](https://support.checkpoint.com/results/sk/sk171436).

|

PRJ-45988,
PRHF-28558

|

Security Management

|

Deleting a Domain that is connected to an AD Group fails.

|

PRJ-44472,
PRHF-27659

|

Security Management

|

Excluding a network with anti-spoofing by name on the Security Gateway using the "set simple-gateway" Management API command fails with an "*Anti spoofing: excluded network object must be defined.*" validation error message.

|

PRJ-46731,
PRHF-28910

|

Security Management

|

In rare scenarios, opening the Install Policy view gets timed out, and SmartConsole unexpectedly closes. Refer to [sk181397](https://support.checkpoint.com/results/sk/sk181397).

|

PRJ-46796,
PRHF-29116

|

Security Management

|

The "*show-vpn-communities-star*" Management API command fails for VPN communities using Diffie-Hellman groups 15-18. Refer to [sk27054](https://support.checkpoint.com/results/sk/sk27054).

|

PRJ-45440,
PRHF-28361

|

Security Management

|

In rare scenarios, Global Policy Reassignment takes a long time to complete after deleting a Global IPS profile. Refer to [sk180787](https://support.checkpoint.com/results/sk/sk180787).

|

PRJ-46016,
PRHF-28592

|

Security Management

|

The "*show-nat-rulebase*" Management API command fails when Packet mode is enabled and "*match on any*" is set to "*false*". For example, "*show-nat-rulebase XXX package YYY filter-settings.search-mode packet filter-settings.packet-search-settings.match-on-any false filter ZZZ*".

|

PRJ-47258,

PRJ-47235,
PRHF-29374,
PRHF-29423

|

Security Management

|

If the HTTPS policy contains an Identity Awareness Gateway object in the "Source"/"Destination" column, policy installation may fail when selecting more than one policy target. Refer to [sk181097](https://support.checkpoint.com/results/sk/sk181097).

|

PRJ-41548,
PRHF-25551

|

Security Management

|

QoS policy cannot be installed if the policy package name contains a dot symbol.

|

PRJ-41244,
PRHF-25050

|

Security Management

|

When closing an application from SmartConsole without changes, a redundant revision is created.

|

PRJ-44987,
PRHF-28001

|

Security Management

|

A migrate export or CPUSE upgrade of a Security Management Server fails if a Rule Base contains more than 35,000 rules. Refer to [sk178325](https://support.checkpoint.com/results/sk/sk178325) to check the recommended size of Rule Bases.

|

PRJ-46003,
PRHF-28590

|

Security Management

|

Changing the cluster mode via the "*set simple-cluster*" Management API command to "*cluster-xl-ha*" or "*ospec-ha*" returns success but has no effect on the cluster object.

|

PRJ-45799,
PRHF-28187

|

Security Management

|

Security Management Server import fails with the "*Tried to persist object XXX with domain YYY while active domain is ZZZ*" error in the upgrade report.

|

PRJ-41460,
PRHF-24486

|

Security Management

|

In some scenarios, an automatic Trusted Certificate Authorities (CAs) update fails.

|

PRJ-47011,
PRHF-29254

|

Security Management

|

The "*show-objects*" Management API command with an "*in*" clause fails if the object name contains a period. For example, "*show-objects in.1 <name> in.2 <ab.c>*".

|

PRJ-47050,
PRHF-29196

|

Security Management

|

In rare scenarios. in a Multi-Domain Security Management environment:

-

Login to the Management Server may timeout and fail.

-

Publish operation may take a long time.

|

PRJ-45782,
PRHF-27471

|

Security Management

|

In rare scenarios, the High Availability synchronization status shows "*NGM failed to import data*", and then is cleared automatically within 15 minutes.

|

PRJ-47046,
PRHF-29104

|

Security Management

|

In rare scenarios, after an upgrade, the Security Management Server may fail to start.

|

PRJ-47042,
PRHF-29223

|

Security Management

|

When using the RADIUS username for authentication, login to SmartConsole may fail.

|

PRJ-45034,
PRHF-27706

|

Security Management

|

Upgrade of a Security Management Server or a Multi-Domain Security Management Server with over 2000 NAT rules may take over 10 hours to complete.

-

The fix requires the upgrade to be done using a Blink image or via the Advanced Upgrade method.

|

PRJ-46782,
PRHF-28958

|

Security Management

|

In an environment with many Security Gateways, SmartConsole may unexpectedly close when selecting a policy package to install.

|

PRJ-47169,
PRHF-29222

|

Security Management

|

In rare scenarios, Global Policy reassignment fails with "*IPS Update Failed On Assign*".

|

PRJ-46699,
PRHF-24917

|

Security Management

|

Global Policy assignment fails if it is configured to assign to specific Domain policies and one of these local Domain policies is deleted.

|

PRJ-40589,
PRHF-85028

|

SmartConsole

|

SmartConsole may crash while checking for updates.

-

Requires installing SmartConsole Build 417 (or higher).

|

PRJ-47469,
PMTR-92958

|

CPUSE

|

Tasks in SmartConsole may end unexpectedly during the Jumbo/ major version upgrade operation.

|

PRJ-45040,
PRHF-28139

|

Logging

|

The "*Low disk space*" warning may be incorrectly displayed in SmartConsole.

|

PRJ-41167,
PRHF-25147

|

Logging

|

The "*show-simple-gateway*" and "*set-simple-gateway*" Management API commands with the "*logs-settings.forward-logs-to-log-server-schedule-name*" parameter fail with "*generic_server_error*".

|

PRJ-44207,
PRHF-27544

|

Logging

|

Windows Syslog messages information may be displayed in the "Description" field of the log and not parsed into the suitable fields.

|

PRJ-45324,
PMTR-79944

|

Logging

|

Configuring log settings to delete logs if free disk space is lower than a certain percentage may not be applied.

|

PRJ-39450,
SL-6793

|

Logging

|

The Logs view may show a "*Failed to read record number*" message.

|

PRJ-46840,
PRHF-29149

|

Logging

|

In SmartView, filtering logs by Media Encryption & Port Protection Blade may fail.

|

PRJ-44115,
PRHF-5571

|

Security Gateway

|

High CPU is consumed when there are many rules with apps in the Access Rule Base. Refer to [sk181264](https://supportcenter.checkpoint.com/supportcenter/portal?eventSubmit_doGoviewsolutiondetails=&solutionid=sk181264).

|

PRJ-47889,
PMTR-80974

|

Security Gateway

|

When enabling Management Data Plane Separation (MDPS) in Clish, a "*Failed to commit the transaction on database*" error message may be displayed.

|

PRJ-44618,
PRHF-27190

|

Security Gateway

|

In a rare scenario, the FWD process listens to high ports that are not blocked by the "*auth_services_real_ports_block*" implied rule. Refer to [sk180505](https://support.checkpoint.com/results/sk/sk180505).

|

PRJ-44189,
PRHF-25647

|

Security Gateway

|

The Security Gateway may crash due to a memory issue.

|

PRJ-47558,
PRHF-29583

|

Security Gateway

|

FTP connection may fail in Port mode with NAT and specific FTP clients. Refer to [sk181165](https://support.checkpoint.com/results/sk/sk181165).

|

PRJ-47325,
PMTR-75350

|

Security Gateway

|

Benign files scanned by the ICAP Server may not be logged by Anti-Virus Blade.

|

PRJ-46377,
PMTR-84794

|

Security Gateway

|

Re-mirrored traffic may be re-ordered in the Mirror & Decrypt feature.

|

PRJ-45343,
PRHF-28058

|

Security Gateway

|

When two routes with similar attributes are added to different routing tables, and one is deleted, Anti-Spoofing may drop the traffic to that route.

|

PRJ-47602,
PRHF-29572

|

Internal CA

|

In rare scenarios, ICA certificate creation and enrollment fail.

|

PRJ-43727,
PMTR-89275

|

Threat Prevention

|

In some scenarios, CIFS parser is triggered when it is not needed, this leads to the Security Gateway not accelerating fully the SMB traffic.

|

PRJ-48191,
PRHF-29760

|

Threat Prevention

|

Anti-Virus Blade fails to parse external IoC feeds that contain specific delimiters.

|

PRJ-46837,
PMTR-92384

|

Threat Prevention

|

When SSH Deep Packet Inspection (SSH DPI) is enabled, the Security Gateway may have SSH connectivity issues because of an incorrect choice of Message Authentication Code (MAC) algorithm during the SSH handshake.

|

PRJ-44691,
PRHF-27890

|

Threat Prevention

|

In some scenarios, the Security Gateway fails to export or import IoC feeds.

|

PRJ-44766,
PRHF-27722

|

Threat Prevention

|

Fetching of Custom Intelligence Feeds fails when no proxy is configured on the Security Gateway.

|

PRJ-46117,
PMTR-91889

|

Threat Emulation

|

Multiple *ifiPython3* processes may utilize the Security Gateway memory, affecting the Anti-Virus Blade performance.

|

PRJ-47749,
PRJ-47646

|

IPS

|

In rare scenarios, there may be a memory leak in *ips_cmi_handler_match_cb_ex*.

|

PRJ-45836,
TPP-3445

|

Anti-Virus

|

DLPU process memory consumption may be increased when SMB protocol is enabled in the Anti-Virus policy.

|

PRJ-47784,
PRHF-29581

|

Anti-Virus

|

A memory leak may occur in the Security Gateway when a connection is not correctly released after the inspection.

|

PRJ-47182,
PRHF-29248

|

SSL Inspection

|

The Security Gateway may fail to enforce certificate blacklisting.

|

PRJ-47203,
PRHF-29309

|

Mobile Access

|

When copying special German characters to and from the Guacamole Server, they are replaced with unreadable symbols.

|

PRJ-47107,
PRHF-29247

|

Mobile Access

|

It may not be possible to connect to the RDP application with SNX in Application mode. Refer to [sk181155](https://support.checkpoint.com/results/sk/sk181155).

|

PRJ-45198,
PRHF-28013

|

ClusterXL

|

In a cluster/Maestro in Load Sharing mode, the Security Gateway may drop NAT traversal traffic with "*fwmultik_process_f2p_cookie_inner Reason: PSL Drop: No connection*".

|

PRJ-44275,
PRHF-27346

|

ClusterXL

|

A Standby member may initiate FTP data connection, although it should be sent from the Active member. As a result, the connection is teminated. Refer to [sk180531](https://support.checkpoint.com/results/sk/sk180531).

|

PRJ-44773,
PMTR-70190

|

SecureXL

|

The "*IOCTL command CPHWD_IOCTL_DOS_DENY_LIST_CLEAR was not successful*" error may be printed during *cpstart*. Refer to [sk180646](https://support.checkpoint.com/results/sk/sk180646).

|

PRJ-43639,
PMTR-89506

|

SecureXL

|

In some scenarios, incorrect MSS value calculation may lead to traffic drops and performance instability.

|

PRJ-47487,
PMTR-93015

|

Routing

|

When multicast traffic for an existing (S,G) entry arrives at a non-IIF interface, the entry may be deleted and re-added when the next multicast packet is released, although the entry should not be deleted.

|

PRJ-43248,
ROUT-2018

|

Routing

|

Traffic may be dropped when there are many OSPF routes of type 5.

|

PRJ-47940,
PMTR-93492

|

Routing

|

An OIF entry may be missing when multiple downstream neighbors are present on a LAN. Refer to [sk181354](https://support.checkpoint.com/results/sk/sk181354).

|

PRJ-48117,
PRHF-29848

|

Routing

|

The ROUTED process may exit with a core dump when querying details of OSPF Type 5 LSA.

|

PRJ-47801,
PRHF-29662

|

Routing

|

When a BFD session is added or removed, disabled sessions may incorrectly come up.

|

PRJ-41794,
ROUT-2195

|

Routing

|

Adding or deleting a multicast group from a configured static RP environment can lead to outages in traffic.

|

PRJ-44956,
PMTR-90731

|

VPN

|

A potential leak in VPN tunnels in a Multi-Version Cluster.

|

PRJ-41391,
PMTR-86796

|

VPN

|

When working with ClusterXL in Load Sharing mode, a VPN tunnel may fail to be established.

|

PRJ-47492,
PRHF-28831

|

VPN

|

Potential VPN outage during policy installation.

|

PRJ-42939,
PRHF-25665

|

VPN

|

Policy installation may take a long time and fail with "*Operation failed, install/uninstall has been improperly terminated.&CURRENTVERCMP *##MSG_IDENTIFY##*".

|

PRJ-47837,
PRHF-29698

|

VSX

|

In a rare scenario, affinity configuration on VSX may fail.

|

PRJ-44300,
PMTR-90180

|

VSX

|

When adding a route using *vsx_provisioning_tool* and the "*interface_name*" option, this route cannot be removed.

|

PRJ-43878,
PMTR-87205

|

VSX

|

When running "vsx_fetch" from a context that is not VS0, this output is displayed: "*Management rejected fetch for this module - sic name does not match. Couldn't fetch VSX configuration by IPs, trying to fetch by names.*"

|

PRJ-49350,
PRHF-30364

|

VSX

|

In some scenarios, in Maestro VSX environment with a Virtual Switch (VSW), TCP packets can be dropped as "*out of state*" or incorrectly dropped on the clean up rule.

|

PRJ-46275,
PRHF-28848

|

Gaia OS

|

When changing bond settings, the bond may be missing the global IPv6 Address.

|

PRJ-47773,
PRHF-28671

|

Gaia OS

|

Snapshot fails when the unpartitioned disk size is greater than 1TB. Refer to [sk181485](https://support.checkpoint.com/results/sk/sk181485).

|

PRJ-41337,
PRHF-25164

|

Harmony Endpoint

|

When downloading a dynamic package from the Endpoint Security Server and using the "*/createmsi*" command, the operation results with a "*CRITICAL ERROR: Unable to create MSI! Missing file: System32\FirewallMonitor.dll*"error.

|

PRJ-43571,
PRHF-27125

|

Harmony Endpoint

|

After the Deploy New Endpoint push operation is successfully done, the list of target devices may change to “*None*”. And it is not possible to delete this push operation manually, a "*Sorry, we had an API issue during request*" message is printed.

|

PRJ-46031,
PRHF-22912

|

Harmony Endpoint

|

Because of a rare race condition, AD scanners may get stuck in the initializing state with "*ERROR ajp-nio2-127.0.0.1-8009-exec-96 - Failed to enumerate scanner instances for SF-DC2.mapro.cat, scanner instance788b7398-5a79-91fb-6f68-137813a5556e (UsmDSConfigResponder)java.lang.NumberFormatException*".

|

PRJ-47055,
EPS-51960

|

Harmony Endpoint

|

Some devices added to a Virtual Group from the SmartEndpoint Reporting tab do not receive the assigned policy.

|

PRJ-42633,
PRHF-26426

|

Harmony Endpoint

|

After an Endpoint Security client is uninstalled via a push operation, there is no indication in the Asset Management that the client is successfully removed (only if it is inactive for more than 30 days, then it is deleted from the Server database). Although it should be immediately shown as non-active.

|

PRJ-46802,
PRHF-28984

|

Harmony Endpoint

|

In rare scenarios, when making changes in SmartConsole, it gets disconnected.

|

PRJ-48256,
PRHF-25142

|

Harmony Endpoint

|

The default policy configured in the Infinity Portal may not be exported with the new Endpoint Security client package.

|

PRJ-43609,
PRHF-27033

|

VoIP

|

SIP agent implements a keep-alive mechanism against the RFC, making each message arrive with a different tag in the "From" header, which may increase the memory of the Security Gateway, and these messages may be dropped once they hit the limit defined (the "*sim_max_reinvite*" parameter).

|

PRJ-47640,
PRHF-29629

|

Scalable Platforms

|

In a Scalable Platform environment, when opening an IPS Packet Capture originated on a local member, the "*Fetching in progress*" error is displayed, and a "*Capture file was not found on remote SGM*" entry is printed in the log.

|

PRJ-45233,
PRHF-24217

|

Scalable Platforms

|

The "*asg_dr_verifier*" command shows "*Status: Inconsistency found on some of the SGMs*", even if the OSPF neighbors are in Full state. Refer to [sk179921](https://support.checkpoint.com/results/sk/sk179921).

|

PRJ-48212,
PMTR-93744

|

Scalable Platforms

|

In rare scenarios, the CONFD process may get stuck. This may cause Maestro Orchestrator boot to hang and login to Gaia Portal to fail.

|

PRJ-49111

|

Scalable Platforms

|

After adding a new Security Group Member to a Security Group with the default shell */bin/gclish*, the status of the new Security Group Member is "Down" with a Critical Device "image_clone" pnote.

|

PRJ-47865,

ACCHA-3317

|

Scalable Platforms

|

Accessing the SMO WebUI and performing configuration changes may fail with the *"Error in acquiring buffer of member info (-1)" error.*"

29 November 2023 [© 2021 - 2023 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
