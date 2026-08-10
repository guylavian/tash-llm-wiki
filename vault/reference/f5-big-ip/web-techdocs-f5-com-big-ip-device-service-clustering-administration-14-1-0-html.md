---
title: "AskF5 | Manual: BIG-IP Device Service Clustering: Administration"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-big-ip-device-service-clustering-administration-14-1-0-html
tier: reference
source: https://techdocs.f5.com/content/techdocs/en-us/bigip-14-1-0/big-ip-device-service-clustering-administration-14-1-0.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual** : BIG-IP Device Service Clustering: Administration Applies To: Show Versions BIG-IP AAM - 15.0.1, 15.0.0, 14.1.2, 14.1.0 BIG-IP APM - 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0 BIG-IP Analytics"
---

# AskF5 | Manual: BIG-IP Device Service Clustering: Administration

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/content/techdocs/en-us/bigip-14-1-0/big-ip-device-service-clustering-administration-14-1-0.html (capture: 2021-10-26, via wayback).
> Cite as `web:https://techdocs.f5.com/content/techdocs/en-us/bigip-14-1-0/big-ip-device-service-clustering-administration-14-1-0.html (F5 BIG-IP TechDocs, fetched 2021-10-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual** : BIG-IP Device Service Clustering: Administration

## Applies To:

Show Versions

### BIG-IP AAM

- 15.0.1, 15.0.0, 14.1.2, 14.1.0

### BIG-IP APM

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP Analytics

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP Link Controller

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP LTM

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP PEM

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP AFM

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP DNS

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

### BIG-IP ASM

- 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.4, 14.1.3, 14.1.2, 14.1.0

**Updated Date: ** 10/26/2021 **Original Publication Date: **05/20/2019
**Updated Date: **10/26/2021
Introducing BIG-IP Device Service ClusteringWhat is BIG-IP device service clustering?DSC componentsDSC configuration workflowWorking with DSC DevicesWhat is a DSC device?About IP addresses for config sync, failover, and mirroringAbout device propertiesAbout device statusManaging Device TrustWhat is device trust?Types of trust authorityDevice identityDevice discovery in a local trust domainEstablishing device trustAdding a device to the local trust domainTroubleshooting tips for establishing trustManaging trust authority for a deviceViewing status for device trustWorking with Device GroupsAbout Sync-Failover device groupsCreating a Sync-Failover device groupViewing a list of device groupsViewing the members of a device groupAdding a device to a device groupA note about folders and overlapping device groupsManaging Configuration SynchronizationAbout configuration synchronizationSpecifying an IP address for config syncViewing config sync status for the local deviceViewing config sync status for all device groups and membersManually synchronizing the BIG-IP configurationAbout automatic vs. manual syncAbout full vs. incremental syncTroubleshooting the config sync processManaging FailoverIntroduction to failoverSpecifying IP addresses for failover communicationAbout traffic groupsManaging failover using HA groupsAbout next-active device selectionAbout MAC masquerade addressesManaging Connection MirroringAbout connection mirroringAbout connection mirroring for VIPRION systemsConnection mirroring and traffic groupsTask summary for configuring connection mirroringWorking with FoldersAbout folders on the BIG-IP systemAbout folder attributes for redundancyAbout the root folderViewing redundancy attributes for the root folderConfiguring the traffic group attribute for the root folderCreating an Active-Standby Configuration Using the Setup UtilityOverview: Creating a basic active-standby configurationCreating an Active-Active Configuration Using the Setup UtilityOverview: Creating a basic active-active configurationCreating an Active-Standby Configuration using the Configuration UtilityOverview: Creating an active-standby DSC configurationCreating an Active-Active Configuration using the Configuration UtilityOverview: Creating an active-active DSC configurationDSC prerequisite worksheetSpecifying an IP address for config syncSpecifying an IP address for connection mirroringEstablishing device trustCreating a Sync-Failover device groupSyncing the BIG-IP configuration to the device groupSpecifying IP addresses for failover communicationCreating a second traffic group for the device groupAssigning traffic-group-2 to a floating virtual IP addressAssigning traffic-group-2 to floating self IP addressesSyncing the BIG-IP configuration to the device groupForcing a traffic group to a standby stateUseful troubleshooting toolsUseful command-line troubleshooting toolsLegal NoticesLegal notices

#### Have a Question?

[Support and Sales >](https://www.f5.com/company/contact)

---

#### About F5

- [Corporate Information](https://f5.com/about-us)
- [Newsroom](https://f5.com/about-us/news)
- [Investor Relations](https://f5.com/about-us/investor-relations)
- [Careers](https://f5.com/careers)
- [About AskF5](https://support.f5.com/csp/about)

#### Education

- [Training](https://f5.com/education/training)
- [Certification](https://f5.com/education/certification)
- [F5 University](https://university.f5.com/)
- [Free Online Training](https://f5.com/education/training/free-courses)

#### F5 Sites

- [F5.com](https://f5.com/)
- [DevCentral](https://devcentral.f5.com/)
- [Support Portal](https://support.f5.com/csp/home)
- [Partner Central](https://partners.f5.com/)
- [F5 Labs](https://www.f5.com/labs)

#### Support Tasks

- [Read Support Policies](https://f5.com/support/support-policies)
- [Create Service Request](https://support.f5.com/csp/my-support/service-request)
- [Leave feedback [+]](https://support.f5.com/csp/siteFeedback)

©2021 F5, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
