---
title: "Uninstalling Third-Party Anti-Virus Software Products"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-uninstalling-third-party-antivirus-software-products-htm-highlight-uninstalling-20third-party-20anti-virus-20software-20products
tier: reference
source: http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-Common-for-HEP/Uninstalling-Third-Party-Antivirus-Software-Products.htm?Highlight=Uninstalling%20Third-Party%20Anti-Virus%20Software%20Products
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Uninstalling Third-Party Anti-Virus Software Products | | Note - We recommend that you test this procedure on a test environment before you implement it on a live e"
---

# Uninstalling Third-Party Anti-Virus Software Products

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-Common-for-HEP/Uninstalling-Third-Party-Antivirus-Software-Products.htm?Highlight=Uninstalling%20Third-Party%20Anti-Virus%20Software%20Products (capture: 2024-11-26, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Topics-Common-for-HEP/Uninstalling-Third-Party-Antivirus-Software-Products.htm?Highlight=Uninstalling%20Third-Party%20Anti-Virus%20Software%20Products (Check Point product documentation portal (admin guides, static WebHelp), fetched 2024-11-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Uninstalling Third-Party Anti-Virus Software Products

|

|

Note - We recommend that you test this procedure on a test environment before you implement it on a live environment.

The* EPS.msi* file contains the *Products.json* file that has a pre-configured list of Anti-Virus Check Point Software Blade on a Security Gateway that uses real-time virus signatures and anomaly-based protections from ThreatCloud to detect and block malware at the Security Gateway before users are affected. Acronym: AV. software products that are automatically deleted when you install the Endpoint Security client E84.70 or higher. By default, this list contains Symantec, McAfee, and Kaspersky.

You can also uninstall Symantec, McAfee, and Kaspersky manually.

To uninstall Symantec, McAfee or Kaspersky manually:

Open the command prompt window and run:

`msiexec /i EPS.msi REMOVEPRODUCTS="Product"`, where `Product` is Symantec, McAfee or Kaspersky.

For example, to uninstall Symantec, run:

`msiexec /i EPS.msi REMOVEPRODUCTS="Symantec"`

To uninstall Symantec, McAfee and Kaspersky together manually:

Open the command prompt window and run:

`msiexec /i EPS.msi REMOVEPRODUCTS="Symantec, McAfee, Kaspersky"`

To uninstall any other Anti-Virus software manually:

Open the command prompt window and run:

`msiexec /i EPS.msi REMOVEPRODUCTS="{Product code or upgrade code of Product1} {Product code or upgrade code of Product2}"`

For example, to uninstall multiple Anti-Virus softwares, run:

`msiexec /i EPS.msi REMOVEPRODUCTS="{8D92DEB1-A516-4B03-8731-60974682B69C} {9BE518E6-ECC6-35A9-88E4-87755C07200F}"`

Tip - To find the product code, do any of these:

-

In the , navigate to the Uninstall folder under

*HKEY_LOCAL_MACHINE\SOFTWARE\.*

For example, *HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall*.

-

In , run:

*Get-WmiObject win32_product -Filter "name like '%any part of the product name%*”

-

To find the upgrade code using the product code, run:

*gwmi -Query "SELECT Value FROM Win32_Property WHERE Property='UpgradeCode' AND ProductCode='{YourGuid}”*

Note - With the Endpoint Security client 86.50 and higher, you can uninstall a product that is not listed in the default *Products.json* file by using an updated *Products.json* that contains the product. To get the updated *Products.json* file, contact [Check Point Customer Support](https://www.checkpoint.com/support-services/contact-support/).

To uninstall a product using the updated *Products.json* file, open the command prompt window and run:

`msiexec /i EPS.msi REMOVEPRODUCTS="Product" RPCONFIG="c:\users\admin\downloads\Products.json"`, where` Product` is the Anti-Virus software that you want to uninstall.

|

|

Notes -

-

Symantec.cloud is not supported by this command. To remove Symantec.cloud, navigate to

*C:\Program Files\Symantec.cloud\PlatformAgent\ *and run* Uninstall.exe.*

-

You cannot uninstall software products whose cached msi is not found on your computer.

25 November 2024 [© 2020 - 2024 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
