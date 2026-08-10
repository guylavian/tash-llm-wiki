---
title: "Hierarchical address books in Exchange Online | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-hierarchical-address-books-toc-2fpurview-2ftoc-json-bc-2fpurview-2fbreadcrumb-2ftoc-json
tier: reference
source: https://learn.microsoft.com/en-us/exchange/address-books/hierarchical-address-books/hierarchical-address-books?toc=%2Fpurview%2Ftoc.json&bc=%2Fpurview%2Fbreadcrumb%2Ftoc.json
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Hierarchical address books in Exchange Online The hierarchical address book"
---

# Hierarchical address books in Exchange Online | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/address-books/hierarchical-address-books/hierarchical-address-books?toc=%2Fpurview%2Ftoc.json&bc=%2Fpurview%2Fbreadcrumb%2Ftoc.json (capture: 2026-06-15, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/address-books/hierarchical-address-books/hierarchical-address-books?toc=%2Fpurview%2Ftoc.json&bc=%2Fpurview%2Fbreadcrumb%2Ftoc.json (Microsoft Learn — Exchange Server documentation, fetched 2026-06-15)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Hierarchical address books in Exchange Online

The hierarchical address book (HAB) allows users to look for recipients in their address book using an organizational hierarchy. Normally, users are limited to the default global address list (GAL) and its recipient properties and the structure of the GAL often doesn't reflect the management or seniority relationships of recipients in your organization. Being able to customize an HAB that maps to your organization's unique business structure provides your users with an efficient method for locating internal recipients.

## Using hierarchical address books

In an HAB, your root organization (for example, Contoso, Ltd) is used as the top-level tier. Under this top-level tier, you can add several child tiers to create a customized HAB that's segmented by division, department, or any other organizational tier you want to specify. The following figure illustrates an HAB for Contoso, Ltd with the following structure:

-

The top-level tier represents the root organization Contoso, Ltd.

-

The second-level child tiers represent the business divisions within Contoso, Ltd: Corporate Office, Product Support Organization, and Sales & Marketing Organization.

-

The third-level child tiers represent departments within the Corporate Office division: Human Resources, Accounting Group, and Administration Group.

You can provide an additional level of hierarchical structure by using the *SeniorityIndex* parameter. When creating an HAB, use the *SeniorityIndex* parameter to rank individual recipients or organizational groups by seniority within these organizational tiers. This ranking specifies the order in which the recipients or groups are displayed in the HAB. For example, in the preceding example, the *SeniorityIndex* parameter for the recipients in the Corporate Office division is set to the following:

-

`100` for David Hamilton

-

`50` for Rajesh M. Patel

-

`25` for Amy Alberts

Note

If the *SeniorityIndex* parameter isn't set or is equal for two or more users, the HAB sorting order uses the *PhoneticDisplayName* parameter value to list the users in ascending alphabetical order. If the *PhoneticDisplayName* parameter value isn't set, the HAB defaults to the *DisplayName* parameter value and lists the users in ascending alphabetical order.

## Configuring hierarchical address books

Detailed instructions for creating HABs are included in the topic Enable or disable hierarchical address books. The general steps are as follows:

1.

Create a distribution group that will be used for the root organization (top-level tier).

2.

Create distribution groups for the child tiers and designate them as members of the HAB. Modify the *SeniorityIndex* parameter of these groups so they're listed in the proper hierarchical order within the root organization.

3.

Add organization members. Modify the *SeniorityIndex* parameter of the members so they're listed in the proper hierarchical order within the child tiers.

4.

For accessibility purposes, you can use the *PhoneticDisplayName* parameter, which specifies a phonetic pronunciation of the *DisplayName* parameter, and is also used for the sort order if the *SeniorityIndex* parameter value isn't set.

---

## Additional resources

---

- Last updated on 2023-02-22
