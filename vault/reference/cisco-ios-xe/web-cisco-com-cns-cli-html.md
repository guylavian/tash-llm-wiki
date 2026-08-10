---
title: "Cisco Networking Services Configuration Guide, Cisco IOS XE Gibraltar 16.10.x - Cisco Networking Services Interactive CLI [Cisco IOS XE 16] - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-cns-cli-html
tier: reference
source: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cns/configuration/xe-16-10/cns-xe-16-10-book/cns-cli.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Cisco Networking Services Configuration Guide, Cisco IOS XE Gibraltar 16.10.x Bias-Free Language The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discri"
---

# Cisco Networking Services Configuration Guide, Cisco IOS XE Gibraltar 16.10.x - Cisco Networking Services Interactive CLI [Cisco IOS XE 16] - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cns/configuration/xe-16-10/cns-xe-16-10-book/cns-cli.html (capture: 2026-04-14, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/cns/configuration/xe-16-10/cns-xe-16-10-book/cns-cli.html (Cisco IOS / IOS XE configuration guides, fetched 2026-04-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Cisco Networking Services Configuration Guide, Cisco IOS XE Gibraltar 16.10.x

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/c/en/us/about/social-justice/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

Book Contents

- Read Me First
- Configuring Cisco Networking Services
- CNS Configuration Agent
- Cisco Networking Services Config Retrieve Enhancement with Retry and Interval
- Cisco Networking Services Interactive CLI
- Command Scheduler (Kron)
- Network Configuration Protocol
- NETCONF over SSHv2
- NETCONF Access for Configurations over BEEP

Find Matches in This Book Log in to Save Content Available Languages

Download Options

- PDF - Complete Book (2.56 MB) PDF - This Chapter (0.97 MB)

View with Adobe Reader on a variety of devices

## Results

Updated: January 18, 2019

## Chapter: Cisco Networking Services Interactive CLI

- Cisco Networking Services Interactive CLI
- Finding Feature Information
- Information About CNS Interactive CLI

- Cisco Networking Services Interactive CLI

- Additional References
- Feature Information for CNS Interactive CLI

# Cisco Networking Services Interactive CLI

## Finding Feature Information

Your software release may not support all the features documented in this module. For the latest caveats and feature information, see [Bug Search Tool](http://www.cisco.com/cisco/psn/bssprt/bss) and the release notes for your platform and software release. To find information about the features documented in this module, and to see a list of the releases in which each feature is supported, see the feature information table at the end of this module.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/go/cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required.

Information About CNS Interactive CLI

## Cisco Networking Services Interactive CLI

The Cisco Networking Services Interactive CLI feature provides a XML interface that allows you to send interactive commands to a device, such as commands that generate prompts for user input. A benefit of this feature is that interactive commands can be aborted before they have been fully processed. For example, for commands that generate a significant amount of output, the XML interface can be customized to limit the size of the output or the length of time allowed for the output to accumulate. The capability to use a programmable interface to abort a command before its normal termination (similar to manually aborting a command) can greatly increase the efficiency of diagnostic applications that might use this functionality. The new XML interface also allows for multiple commands to be processed in a single session. The response for each command is packaged together and sent in a single response event.

## Additional References

### Related Documents

|

Related Topic

|

Document Title

|

Cisco IOS commands

|

*[Cisco IOS Master Commands List, All Releases](http://www.cisco.com/en/US/docs/ios/mcl/allreleasemcl/all_book.html)*

|

Cisco Networking Services commands: complete command syntax, command mode, command history, defaults, usage guidelines, and examples

|

*[Cisco IOS Cisco Networking Services Command Reference](http://www.cisco.com/en/US/docs/ios-xml/ios/cns/command/cns-cr-book.html)*

|

Cisco Networking Services Configuration Engine

|

*[Cisco CNS Configuration Engine Administrator Guide, 1.3](http://www.cisco.com/en/US/partner/docs/net_mgmt/configuration_engine/1.3/administration/guide/ag13.html)*

### Technical Assistance

|

Description

|

Link

|

The Cisco Support and Documentation website provides online resources to download documentation, software, and tools. Use these resources to install and configure the software and to troubleshoot and resolve technical issues with Cisco products and technologies. Access to most tools on the Cisco Support and Documentation website requires a Cisco.com user ID and password.

|

[http://www.cisco.com/cisco/web/support/index.html](http://www.cisco.com/support)

## Feature Information for CNS Interactive CLI

The following table provides release information about the feature or features described in this module. This table lists only the software release that introduced support for a given feature in a given software release train. Unless noted otherwise, subsequent releases of that software release train also support that feature.

Use Cisco Feature Navigator to find information about platform support and Cisco software image support. To access Cisco Feature Navigator, go to [www.cisco.com/go/cfn](http://www.cisco.com/go/cfn). An account on Cisco.com is not required. Table 1. Feature Information for Cisco Networking Services Interactive CLI
|

Feature Name

|

Releases

|

Feature Information

|

Cisco Networking Services Interactive CLI

|

Cisco IOS XE Release 2.1

12.0(28)S

12.2(18)SXE

12.2(18)SXF2

12.2(33)SRC

12.2(33)SXI

|

The Cisco Networking Services Interactive CLI feature introduces an XML interface that allows you to send interactive commands to a device, such as commands that generate prompts for user input.

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)
