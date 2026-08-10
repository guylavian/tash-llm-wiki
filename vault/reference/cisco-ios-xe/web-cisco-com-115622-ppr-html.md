---
title: "Password Recovery for Cisco Prime Infrastructure (Appliances Only) - Cisco"
type: reference
domain: cisco-ios-xe
slug: web-cisco-com-115622-ppr-html
tier: reference
source: https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/prime-infrastructure/115622-ppr.html
family: web-cisco-com
documentKind: "Web"
abstract: "- - - Password Recovery for Cisco Prime Infrastructure (Appliances Only) Available Languages Download Options - PDF (7.1 KB) View with Adobe Reader on a variety of devices Updated:July 3, 2014 Document ID:115622 Bias-Free Language The documentation set for this product strives to"
---

# Password Recovery for Cisco Prime Infrastructure (Appliances Only) - Cisco

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/prime-infrastructure/115622-ppr.html (capture: 2026-04-13, via commoncrawl).
> Cite as `web:https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/prime-infrastructure/115622-ppr.html (Cisco support tech notes & troubleshooting docs, fetched 2026-04-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

-
-
-

# Password Recovery for Cisco Prime Infrastructure (Appliances Only)

### Available Languages

### Download Options

- PDF (7.1 KB)
View with Adobe Reader on a variety of devices

Updated:July 3, 2014 Document ID:115622

### Bias-Free Language

The documentation set for this product strives to use bias-free language. For the purposes of this documentation set, bias-free is defined as language that does not imply discrimination based on age, disability, gender, racial identity, ethnic identity, sexual orientation, socioeconomic status, and intersectionality. Exceptions may be present in the documentation due to language that is hardcoded in the user interfaces of the product software, language used based on RFP documentation, or language that is used by a referenced third-party product. [Learn more](https://www.cisco.com/site/us/en/about/purpose/social-impact/inclusive-language-policy.html) about how Cisco is using Inclusive Language.

## Contents

Introduction Step-by-Step Procedure Related Information

## Introduction

This document describes how to recover (reset) admin passwords on Cisco Prime Infrastructure servers. The procedure provided here is for Cisco-supplied appliances only. There is a separate procedure for servers installed as Open Virtual Appliances/Virtual machines on customer-supplied hardware.

## Step-by-Step Procedure

Follow these steps if the Cisco Prime Infrastructure server is a Cisco-supplied hardware appliance. You need to have a copy of the ISO image on a Dual Layer (DL) DVD before you begin this procedure.

1. Connect to the appliance with the keyboard and monitor or through the serial console port.
2. Place the recovery DVD in the appliance's optical drive and reboot the appliance. The console connection or the monitor displays the list of boot options as shown here.

```
Available boot options:

 [1] Network Control System Installation (Keyboard/Monitor)
 [2] Network Control System Installation (Serial Console)
 [3] Recover administrator password. (Keyboard/Monitor)
 [4] Recover administrator password. (Serial Console)
 <Enter> Boot existing OS from Hard Disk.

Enter boot option and press <return>.

boot:
```

3. Dependent upon how it is connected, enter option **3** or **4** in order to select the 'Recover AdministratorPassword' boot option.
4. Enter the number shown next to the admin username for which you want to recover (reset) the password.
5. Enter the new password and verify it with a second entry.
6. Enter **Y** to save your changes and reboot.

## Related Information

- **[Cisco Prime Infrastructure Support](http://www.cisco.com/en/US/partner/products/ps12239/tsd_products_support_general_information.html) **
- **[Technical Support & Documentation - Cisco Systems](http://www.cisco.com/cisco/web/support/index.html?referring_site=bodynav)**

### Revision History

| Revision | Publish Date | Comments
| 1.0 | 03-Jul-2014 | Initial Release

### Contributed by Cisco Engineers

-  Ram Krishnamoorthy Cisco TAC Engineer.

### Was this Document Helpful?

Feedback

### Contact Cisco

- [Open a Support Case](https://mycase.cloudapps.cisco.com/start?prodDocUrl=)
- (Requires a Cisco Service Contract)

### This Document Applies to These Products

- Prime Infrastructure
