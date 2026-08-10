---
title: "Overview: Access Policies for F5 Access"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-c-f5-access-chapter-title-access-pol-overview-html-2
tier: reference
source: https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-ios-3-0-9/c_f5_access_chapter_title_access_pol_overview.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Overview: Access Policies for F5 Access Applies To: Show Versions BIG-IP APM - 21.1.0 , 21.0.0, 17.5.1, 17.5.0, 17.1.3, 17.1.2, 17.1.1, 17.1.0, 17.0.0, 16.1.6, 16.1.5, 16.1.4, 16.1.3, 16.1.2, 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.10, 15.1.9, 15.1.8, 15.1.7, 15"
---

# Overview: Access Policies for F5 Access

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-ios-3-0-9/c_f5_access_chapter_title_access_pol_overview.html (capture: 2026-05-15, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/apm-f5-access/apm-f5-access-ios-3-0-9/c_f5_access_chapter_title_access_pol_overview.html (F5 BIG-IP TechDocs, fetched 2026-05-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Overview: Access Policies for F5 Access

## Applies To:

Show Versions

### BIG-IP APM

- 21.1.0 , 21.0.0, 17.5.1, 17.5.0, 17.1.3, 17.1.2, 17.1.1, 17.1.0, 17.0.0, 16.1.6, 16.1.5, 16.1.4, 16.1.3, 16.1.2, 16.1.1, 16.1.0, 16.0.1, 16.0.0, 15.1.10, 15.1.9, 15.1.8, 15.1.7, 15.1.6, 15.1.5, 15.1.4, 15.1.3, 15.1.2, 15.1.1, 15.1.0, 15.0.1, 15.0.0, 14.1.5, 14.1.4, 14.1.3, 14.1.2, 14.1.0, 14.0.1, 14.0.0, 13.1.5, 13.1.4, 13.1.3, 13.1.1, 13.1.0

# Overview: Access Policies for F5 Access

## About access policy branches for F5 Access

You can configure separate access policy branches for F5 Access. F5 Access does not support client-side checks; however, you can configure an access policy that provides network access for iOS clients by using any of these methods:

- Create an access policy using Client-Side Capability. This provides a branch for clients that do not support client-side checks. Assign authentication and a network access resource to this branch.
- Use an existing access policy with client-side checks. The iOS client will fail to the fallback branch of the first client-side check. Assign authentication and a network access resource to this branch.
- Add a Client OS Access Policy item, and assign authentication and resources to the iOS branch.

F5 Access for iOS is detected with the following access policy items:
| Access policy item | Value
| Client Type | Edge Client
| Client OS | iOS

### Example of basic access policy that supports F5 Access

You can configure an access policy branch to direct iOS device users to F5 Access, and direct non-F5 Access device users to a fallback branch. This example displays a simple access policy. [Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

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

©2023 F5, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
