---
title: "Remove an address book policy in Exchange Online | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-remove-an-address-book-policy-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/exchange/address-books/address-book-policies/remove-an-address-book-policy?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Remove an address book policy in Exchange Online Address book"
---

# Remove an address book policy in Exchange Online | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/address-books/address-book-policies/remove-an-address-book-policy?redirectedfrom=MSDN (capture: 2026-02-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/address-books/address-book-policies/remove-an-address-book-policy?redirectedfrom=MSDN (Microsoft Learn — Exchange Server documentation, fetched 2026-02-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Remove an address book policy in Exchange Online

Address book policies (ABPs) allow you to segment users into specific groups to give them customized global address lists (GALs) in Outlook and Outlook on the web (formerly known as Outlook Web App). For more information about ABPs, see Address book policies in Exchange Online.

You can only remove ABPs from your Exchange Online organization using Exchange Online PowerShell, and only if the ABP isn't assigned to a mailbox (active mailboxes or soft-deleted mailboxes that are still recoverable).

## What do you need to know before you begin?

-

Estimated time to complete: Less than 5 minutes.

-

By default, the Address List role isn't assigned to any role groups in Exchange Online. To use any cmdlets or features that require the Address List role, you need to add the role to a role group. For more information, see Modify role groups.

-

To connect to Exchange Online PowerShell, see Connect to Exchange Online PowerShell.

Tip

Having problems? Ask for help in the Exchange Online forum at Exchange Online.

## Use Exchange Online PowerShell to remove an ABP

### Step 1: Verify the ABP isn't assigned to a mailbox

1.

Replace <ABPName> with the name of the ABP, and run the following command to get the **DistinguishedName** (DN) value of the ABP that you want to remove:

```
Get-AddressBookPolicy -Identity "<ABPName>" | Format-List DistinguishedName

```

2.

To see if the ABP is assigned to an active mailbox, replace <ABPDistinguishedName> with the DN of the ABP and run the following command:

```
Get-Mailbox -ResultSize unlimited -Filter "AddressBookPolicy -eq '<ABPDistinguishedName>'"

```

To remove the ABP assignment from any active mailboxes that you find, replace <ABPDistinguishedName> with the DN of the ABP and run the following commands:

```
$a = Get-Mailbox -ResultSize unlimited -Filter "AddressBookPolicy -eq '<ABPDistinguishedName>'"

```

```
$a | foreach {Set-Mailbox -Identity $_.MicrosoftOnlineServicesID -AddressBookPolicy $null}

```

3.

To see if the ABP is assigned to a soft-deleted (recoverable) mailbox, replace <ABPDistinguishedName> with the DN of the ABP and run the following command:

```
Get-Mailbox -SoftDeletedMailbox -ResultSize unlimited -Filter "AddressBookPolicy -eq '<ABPDistinguishedName>'"

```

To remove the ABP assignment from any soft-deleted mailboxes that you find, replace <ABPDistinguishedName> with the DN of the ABP and run the following commands:

```
$s = Get-Mailbox -SoftDeletedMailbox -ResultSize unlimited -Filter "AddressBookPolicy -eq '<ABPDistinguishedName>'"

```

```
$s | foreach {Set-Mailbox -Identity $_.MicrosoftOnlineServicesID -AddressBookPolicy $null}

```

**Note**: If you don't assign an ABP to a mailbox, the GAL for your entire organization will be visible to the user in Outlook and Outlook on the web. Instead of using the value `$null`, you can specify the name of a different ABP (enclosed in quotation marks if the name contains spaces).

### Step 2: Remove the ABP

To remove an ABP, use this syntax:

```
Remove-AddressBookPolicy -Identity <ABPIdentity>

```

This example removes the ABP named ABP TailspinToys.

```
Remove-AddressBookPolicy -Identity "ABP TailspinToys"

```

For detailed syntax and parameter information, see Remove-AddressBookPolicy.

## How do you know this worked?

To verify that you've successfully removed an ABP, use either of these procedures in Exchange Online PowerShell:

-

Run the following command to verify that the ABP isn't listed:

```
Get-AddressBookPolicy

```

-

Replace *<ABPName>* with the name of the ABP, and run the following command to confirm that an error is returned:

```
Get-AddressBookPolicy -Identity "<ABPName>"

```

---

## Additional resources

---

- Last updated on 2023-02-22
