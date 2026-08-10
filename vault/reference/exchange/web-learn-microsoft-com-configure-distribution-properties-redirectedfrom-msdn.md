---
title: "Configure offline address book distribution properties in Exchange Online | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-configure-distribution-properties-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/exchange/address-books/offline-address-books/configure-distribution-properties?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Configure offline address book distribution properties in Exchange Online Fo"
---

# Configure offline address book distribution properties in Exchange Online | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/address-books/offline-address-books/configure-distribution-properties?redirectedfrom=MSDN (capture: 2026-07-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/address-books/offline-address-books/configure-distribution-properties?redirectedfrom=MSDN (Microsoft Learn — Exchange Server documentation, fetched 2026-07-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Configure offline address book distribution properties in Exchange Online

For each offline address book (OAB) distribution point in Exchange, you can configure two URLs: an internal URL that can be accessed only from your internal corporate network and an external URL that can be accessed from the internet.

For additional management tasks related to OABs, see Offline address book procedures.

## What do you need to know before you begin?

-

Estimated time to complete each procedure: 5 minutes.

-

You need to be assigned permissions before you can perform this procedure. In Exchange Online, this feature is available only in the Address Lists role, and by default, the role isn't assigned to any role groups. To use this cmdlet, you need to add the Address Lists role to a role group (for example, to the Organization Management role group). For more information, see Modify a role group in Exchange Online.

-

You can't use the Exchange admin center (EAC) to perform this procedure. You must use Exchange Online PowerShell.

-

For information about keyboard shortcuts that may apply to the procedures in this topic, see Keyboard shortcuts for the Exchange admin center.

Tip

Having problems? Ask for help in the Exchange Online forum at Exchange Online.

## Use Exchange Online PowerShell to configure OAB distribution properties

This example sets the polling interval for OAB distribution on the OAB virtual directory OAB (Default Web Site) to six hours.

```
Set-OABVirtualDirectory "OAB (Default Web Site)" -PollInterval 360

```

This example sets the external distribution point to `https://contoso.com/OAB` for the default OAB virtual directory OAB (Default Web Site).

```
Set-OABVirtualDirectory "OAB (Default Web Site)" -ExternalUrl https://contoso.com/OAB

```

For detailed syntax and parameter information, see set-OabVirtualDirectory.

## For More Information

Offline address books in Exchange Online

---

## Additional resources

---

- Last updated on 2025-07-22
