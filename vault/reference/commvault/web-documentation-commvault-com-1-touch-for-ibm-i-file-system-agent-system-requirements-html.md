---
title: "1-Touch for IBM i File System Agent: System Requirements"
type: reference
domain: commvault
slug: web-documentation-commvault-com-1-touch-for-ibm-i-file-system-agent-system-requirements-html
tier: reference
source: https://documentation.commvault.com/11.20/1_touch_for_ibm_i_file_system_agent_system_requirements.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "The following are the requirements for the IBM i File System Agent 1-Touch Disaster Recovery: | Operating System | Architecture | IBM i | IBM i 7.3 Modification 0 | Power PC | | IBM i 7.2 | Power PC | | IBM i 7.1 | Power PC | | IBM i 6.1 | Power PC Disk Space Client The source cl"
---

# 1-Touch for IBM i File System Agent: System Requirements

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.20/1_touch_for_ibm_i_file_system_agent_system_requirements.html (capture: 2025-04-28, via wayback).
> Cite as `web:https://documentation.commvault.com/11.20/1_touch_for_ibm_i_file_system_agent_system_requirements.html (Commvault product documentation, fetched 2025-04-28)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

The following are the requirements for the IBM i File System Agent 1-Touch Disaster Recovery:

|

Operating System

|

Architecture

|

IBM i

|

IBM i 7.3 Modification 0

|

Power PC

| |

IBM i 7.2

|

Power PC

| |

IBM i 7.1

|

Power PC

| |

IBM i 6.1

|

Power PC

## Disk Space

### Client

The source client must have space to store the Reinstall DVD Image Catalog data, that is a minimum of 5-10 DVD images. The disk space depends on the client size.

### Target

The destination client must meet the following requirements:

-

The target system ASP must be the same size or larger than the source disk.

-

The target system must have the same IASP set and they must be the same size or larger than the source disk.

### Proxy

There are no additional space requirements for the proxy.

### Image Recover Client

The client computer that you use to recover the Reinstall DVD images must have sufficient space to store the images. The disk space depends on the client size and can be 21GB or more.

### VIOS or iHost

The VIOS or iHost must have sufficient space to store the all of the DVD images.

## Miscellaneous

### Network

TCP/IP services configured on the IBM i computer.

No firewall settings between the IBM i computer and the proxy client computer.

IPv6 is not supported.USER/SYSTEM Startup Script

## User/SYSTEM Startup Script

Use the following guidelines for the startup script that is specified in SYSTEM VALUE "QSTRUPPGM:

-

The name is QGPL/<Program name>.

-

The initial DR restore restores only *IBM QSYS2+QUSRSYS+QGPL. Any user startup scripts or programs that are executed from a script fail.

-

The start-up program that you specify for the system value QSTRUPPGM must exist in the system libraries (*IBM) or the system libraries with user data (QSYS2 or QUSRSYS or QGPL). If it does not, then the destination IBM i host does not properly start during the disaster recovery.

**Disclaimer** Third-party maintenance (minor) releases or service packs that are supported by the Commvault software may not be listed in our System Requirements. When possible, Commvault provides information on any known issues related to these minor releases or service packs. In some cases, these minor releases or service packs affect how the Commvault software works. Commvault software may experience changes in functionality as the result of the third-party minor release or service pack. These changes are beyond the control of Commvault. Platforms that are supported in the current version of Commvault software may not be supported in earlier versions of the software. Contact your software provider to ensure that third-party minor releases or service packs are compatible with the Commvault software. Additional considerations regarding minimum requirements and End-of-Life policies from third-party vendors also apply.

- Disk Space

- Client
- Target
- Proxy
- Image Recover Client
- VIOS or iHost

- Miscellaneous

- Network

- User/SYSTEM Startup Script

Loading...
