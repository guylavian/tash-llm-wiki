---
title: "Change the default offline address book in Exchange Online | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-change-default-offline-address-book
tier: reference
source: https://learn.microsoft.com/en-us/Exchange/address-books/offline-address-books/change-default-offline-address-book
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Change the default offline address book in Exchange Online - 2"
---

# Change the default offline address book in Exchange Online | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/Exchange/address-books/offline-address-books/change-default-offline-address-book (capture: 2025-08-25, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/Exchange/address-books/offline-address-books/change-default-offline-address-book (Microsoft Learn — Exchange Server documentation, fetched 2025-08-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Change the default offline address book in Exchange Online

- 2025-07-22

By default, the automatically-created OAB named Default Offline Address Book is the default OAB. You can set any OAB in your Exchange Online organization as the default OAB. The default OAB is used by:

-

Mailboxes without an address book policy (ABP) assigned, or where the assigned ABP policy has no OAB defined (by default, there are no ABPs).

-

Mailboxes without an OAB assigned (by default, all mailboxes).

If you delete the default OAB, Exchange Online doesn't automatically assign another OAB as the default. You need to manually designate another OAB as the default.

For additional management tasks related to OABs, see Offline address book procedures.

## What do you need to know before you begin?

-

Estimated time to complete this procedure: 5 minutes.

-

By default, the Address List role isn't assigned to any role groups in Exchange Online. To use any cmdlets that require the Address List role, you need to add the role to a role group. For more information, see Modify role groups.

-

You can only use Exchange Online PowerShell to perform the procedures in this topic. To connect to Exchange Online PowerShell, see Connect to Exchange Online PowerShell.

Tip

Having problems? Ask for help in the Exchange Online forum at Exchange Online.

## Use Exchange Online PowerShell to change the default OAB

This example sets the OAB named My OAB as the default OAB.

```
Set-OfflineAddressBook -Identity "My OAB" -IsDefault $true

```

For detailed syntax and parameter information, see Set-OfflineAddressBook.

## How do you know this worked?

To verify that you've successfully changed the default OAB, run the following command to verify the `IsDefault` property value:

```
Get-OfflineAddressBook | Format-List Name,IsDefault

```

---

## Additional resources
