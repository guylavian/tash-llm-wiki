---
title: "Platform Guide: 4000 Series"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-b4000-platform-html
tier: reference
source: https://techdocs.f5.com/content/kb/en-us/products/big-ip_ltm/manuals/product/b4000-platform.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "Click here to view the PDF **Manual** : Platform Guide: 4000 Series Applies To: Show Versions BIG-IP AAM - 14.1.0, 14.0.0, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5."
---

# Platform Guide: 4000 Series

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/content/kb/en-us/products/big-ip_ltm/manuals/product/b4000-platform.html (capture: 2024-11-04, via wayback).
> Cite as `web:https://techdocs.f5.com/content/kb/en-us/products/big-ip_ltm/manuals/product/b4000-platform.html (F5 BIG-IP TechDocs, fetched 2024-11-04)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Click here to view the PDF
**Manual** : Platform Guide: 4000 Series

## Applies To:

Show Versions

### BIG-IP AAM

- 14.1.0, 14.0.0, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP APM

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP GTM

- 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP Analytics

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP Link Controller

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP LTM

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP AFM

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP PEM

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

### BIG-IP DNS

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0

### BIG-IP ASM

- 16.0.0, 15.1.0, 15.0.1, 15.0.0, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.3, 13.1.1, 13.1.0, 13.0.1, 13.0.0, 12.1.4, 12.1.3, 12.1.2, 12.1.1, 12.1.0, 11.6.4, 11.6.3, 11.6.2, 11.6.1, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

- Legal Notices

- Legal Notices

- The 4000 Series Platform

- About 4000 Series models
- About the platform
- Hardware included with the platform
- Peripheral hardware requirements
- LCD panel

- About the LCD menus

- Options menu
- System menu
- Screens menu

- Using the LCD panel

- Pausing on a screen
- Powering on the unit
- Halting the unit
- Putting the unit in standby mode
- Resetting the unit
- Clearing alerts

- Indicator LEDs

- Status LED
- Alarm LED
- Power supply LEDs
- Indicator LED behavior
- Defining custom alerts

- Platform interfaces

- About managing interfaces

- Viewing the status of a specific interface using tmsh
- Viewing the status of all interfaces using tmsh
- Viewing the status of all interfaces using the Configuration utility

- About interface media type and duplex mode

- Viewing valid media types for an interface
- Valid media types

- Network interface LED behavior

- RJ45 Copper interface LED behavior
- SFP port LED behavior
- SFP+ port LED behavior

- Transceiver module specifications
- Cable pinout specifications

- Always-On Management

- AOM Command Menu options
- Accessing the AOM Command Menu from the serial console
- Configuring the management network
- Accessing the AOM Command Menu using SSH

- Setting an SSH idle session timeout
- Disabling network configuration

- About the host console capture buffer

- Enabling the host console capture buffer
- Showing the host console capture buffer
- Disabling the host console capture buffer

- Platform Installation

- About installing the platform
- About general recommendations for rack mounting
- Unpacking the platform
- Determining which rack mounting kit to use
- About the quick-install rail kit
- About the front-mounting kit

- Front-mounting kit hardware
- Installing using a front-mounting kit

- Installing the rail lock brackets
- About grounding the platform

- Connecting the ground lug to the ground terminal

- Connecting the cables and other hardware
- Configuring a management IP address using the LCD panel
- Licensing the platform

- Platform Maintenance

- About maintaining the platform
- About AC power supplies

- Installing an AC power supply

- About DC power supplies

- Installing a DC power supply

- Environmental Guidelines

- General environmental and installation guidelines
- Guidelines for AC-powered equipment
- Guidelines for DC-powered equipment
- Platform airflow diagram

- Platform Specifications

- General specifications for system features
- Platform hardware specifications
- Platform environmental operating specifications
- Platform power specifications
- Safety requirements
- EMC requirements
- Acoustic, airflow, and altitude specifications

- China RoHS Requirements

- Hazardous substance levels for China

- Repackaging Guidelines

- About repackaging the platform
- Repackaging the platform

- Returned Material Data Security Statement

- About returned material data security
- About memory technologies used in F5 equipment

- Volatile memory
- Battery-backed volatile memory
- Non-volatile memory

- Inaccessible non-volatile memory
- Accessible non-volatile memory

- About removing data from F5 components

- Removing sensitive data from storage drives
- Removing IP address data from Always-On Management
- Removing sensitive data from an internal hardware security module (HSM)

[Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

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

©2023 F5 Networks, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
