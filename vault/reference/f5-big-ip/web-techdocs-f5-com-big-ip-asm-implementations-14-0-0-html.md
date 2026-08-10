---
title: "AskF5 | Manual: BIG-IP Application Security Manager: Implementations"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-big-ip-asm-implementations-14-0-0-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-asm-implementations-14-0-0.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual** : BIG-IP Application Security Manager: Implementations Applies To: Show Versions BIG-IP ASM - 14.0.0 **Original Publication Date: **08/10/2019 **Updated Date: **08/16/2020 Preventing DoS Attacks on ApplicationsWhat is a DoS attack?Overview: Preventing DoS attacks on ap"
---

# AskF5 | Manual: BIG-IP Application Security Manager: Implementations

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-asm-implementations-14-0-0.html (capture: 2021-05-09, via wayback).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-asm-implementations-14-0-0.html (F5 BIG-IP TechDocs, fetched 2021-05-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual** : BIG-IP Application Security Manager: Implementations

## Applies To:

Show Versions

### BIG-IP ASM

- 14.0.0

**Original Publication Date: **08/10/2019
**Updated Date: **08/16/2020
Preventing DoS Attacks on ApplicationsWhat is a DoS attack?Overview: Preventing DoS attacks on applicationsImplementation ResultViewing DoS Reports, Statistics, and LogsOverview: Viewing DoS reports and logsConfiguring DoS Policy SwitchingOverview: Configuring DoS policy switchingImplementation resultsUsing Shun with Layer 7 DoSOverview: Using Shun with Layer 7 DoSCreating Login Pages for Secure Application AccessAbout login pagesAbout creating login and logout pagesMitigating Brute Force AttacksAbout brute force attacksAbout configuring brute force protectionOverview: Mitigating brute force attacksDetecting and Preventing Web ScrapingOverview: Detecting and preventing web scrapingImplementation ResultSetting Up IP Intelligence BlockingOverview: Setting up IP intelligence blockingIP intelligence categoriesManaging IP Address ExceptionsOverview: Managing IP address exceptionsDisallowing Application Use at Specific GeolocationsOverview: Disallowing application use in certain geolocationsDisallowing application use in certain geolocationsSetting up geolocation enforcement from a requestProtecting Sensitive Data with Data GuardAbout protecting sensitive data with Data GuardResponse headers that Data Guard inspectsProtecting sensitive dataMasking Credit Card Numbers in LogsOverview: Masking credit card numbers in logsMonitoring ASM System ResourcesCollecting ASM resource and health statisticsDisplaying Reports and Monitoring ASMASM Reporting ToolsDisplaying an application security overview reportAnalyzing requests with violationsGenerating PCI Compliance reportsLogging Application Security EventsAbout logging profilesHow to use multiple logging profilesCreating a logging profile for local storageSetting up remote loggingAssociating a logging profile with a security policyFiltering logging informationViewing application security logsPreventing Session Hijacking and Tracking User SessionsOverview: Preventing session hijackingOverview: Tracking user sessions using login pagesOverview: Tracking application security sessions using APMMitigating Open RedirectsOverview: Mitigating open redirectsImplementation resultsSetting Up Cross-Domain Request EnforcementAbout cross-domain request enforcementImplementing Web Services SecurityOverview: Implementing web services securityFine-tuning Advanced XML Security Policy SettingsFine-tuning XML defense configurationAdvanced XML defense configuration settingsMasking sensitive XML dataOverriding meta characters based on contentManaging SOAP methodsAdding JSON Support to an Existing Security PolicyOverview: Adding JSON support to existing security policiesImplementation resultCreating Security Policies for AJAX ApplicationsApplication security for applications that use AJAXOverview: Creating a security policy for applications that use AJAXOverview: Adding AJAX blocking and login response behaviorSecuring Web Applications Created with Google Web ToolkitOverview: Securing Java web applications created with Google Web Toolkit elementsImplementation resultAdding Server Technologies to a PolicyOverview: Adding server technologies to a policyAutomatically adding server technologiesRefining Security Policies with LearningAbout learningAbout learning suggestionsWhat violations are unlearnable?Configuring how entities are learnedLearning from responsesLearning based on response codesReviewing learning suggestionsViewing requests that caused learning suggestionsViewing and allowing ignored suggestionsAbout enforcement readinessEnforcing entitiesExploring security policy action itemsChanging How a Security Policy is BuiltOverview: Changing how a security policy is builtConfiguring Security Policy BlockingAbout security policy blockingConfiguring What Happens if a Request is BlockedOverview: Configuring what happens if a request is blockedAdding Entities to a Security PolicyAdding File Types to a Security PolicyAdding Parameters to a Security PolicyAdding URLs to a Security PolicyAdding CookiesAdding Allowed Methods to a Security PolicySecuring Applications That Use WebSocketOverview: Securing applications that use WebSocket connectionsConfiguring HTTP Headers that Require Special TreatmentAbout mandatory headersAbout header normalizationAbout default HTTP headersOverview: Configuring HTTP headersImplementation ResultChanging Security Policy SettingsAbout security policy settingsConfiguring General ASM System OptionsChanging your system preferencesAdjusting system variablesChanging ASM cookiesIncorporating external antivirus protectionCreating user accounts for application securityValidating regular expressionsWorking with ViolationsAbout violationsAbout violation ratingInvestigating potential attacksOverview: Creating user-defined violationsMaintaining Security PoliciesOverview: Comparing security policiesOverview: Importing and exporting security policiesConfiguring ASM with Local Traffic PoliciesOverview: Configuring ASM with local traffic policiesImplementation resultsAutomatically Synchronizing Application Security ConfigurationsOverview: Automatically synchronizing ASM systemsImplementation resultManually Synchronizing Application Security ConfigurationsOverview: Manually synchronizing ASM systemsImplementation resultSynchronizing Application Security Configurations Across LANsOverview: Synchronizing ASM systems across LANsImplementation resultIntegrating ASM with Database Security ProductsOverview: Integrating ASM with database security productsImplementation resultIntegrating ASM and APM with Database Security ProductsOverview: Integrating ASM and APM with database security productsPrerequisites for integrating ASM and APM with database securityImplementation resultSecuring FTP TrafficOverview: Securing FTP traffic using default valuesOverview: Securing FTP traffic using a custom configurationSecuring SMTP TrafficOverview: Securing SMTP traffic using system defaultsOverview: Creating a custom SMTP security profileWorking with Anti-Bot Mobile Application SDKAbout anti-bot mobile application SDKWorking with Passive MonitoringOverview: Configuring the BIG-IP System Passive MonitoringPassive monitoring DoS profilePassive monitoring test considerationsLegal NoticesLegal notices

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

©2020 F5, Inc. All rights reserved.

[Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [Trademarks](https://f5.com/about-us/policies/trademarks)
