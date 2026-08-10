---
title: "Create a new user | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-new-user-sample-view-azureadps-2-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/active-directory/new-user-sample?view=azureadps-2.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Create a new user | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/active-directory/new-user-sample?view=azureadps-2.0 (capture: 2024-07-19, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/active-directory/new-user-sample?view=azureadps-2.0 (Microsoft Learn — PowerShell documentation, fetched 2024-07-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/Azure/azure-docs-powershell-azuread/blob/live/docs-conceptual/azureadps-2.0/new-user-sample.md)

---

#### Share via

---

# Creating a new user in Azure AD

- Article
- 05/31/2022
-

This example shows how you can create a new user in Azure AD. In this example we will create a new user called "Abby Brown" in a directory called "contoso.com".

The cmdlet used is New-AzureADUser. This cmdlet has many parameters that you can use to decorate the new user object in Azure AD. In this example we'll only look at the mandatory parameters:

-

DisplayName - contains the display name for the new user, in our example this is "Abby Brown"

-

MailNickName - contains the email alias of the new user, we'll set it to "AbbyB"

-

UserPrincipalName - contains the UserPrincipalName (UPN) of this user. The UPN is what the user will use when they sign in into Azure AD. The common structure is <MailNickName>@<directory name>, so for Abby Brown in Contoso.com, the UPN would be "AbbyB@contoso.com"

-

AccountEnabled - this indicates whether the account is enabled for sign in. If you set it to $False, the user will not be able to use the account, but you can set it to $True right now or do that later if you need to perform other configuration tasks for the new user, such as assigning licenses or applications.

-

PasswordProfile - Specifies the user's password profile. Note that the parameter type for this parameter is "PasswordProfile". in order to pass a parameter of this type, you first need to create a variable in PowerShell with that type. We can do that with the New-Object cmdlet:

```
$PasswordProfile = New-Object -TypeName Microsoft.Open.AzureAD.Model.PasswordProfile

```

Then you can proceed to set the value of the password in this variable:

```
$PasswordProfile.Password = "<Password>"

```

To create the user, call the New-AzureADUser cmdlet with the parameter values:

```
New-AzureADUser -AccountEnabled $True -DisplayName "Abby Brown" -PasswordProfile $PasswordProfile -MailNickName "AbbyB" -UserPrincipalName "AbbyB@contoso.com"

```

PowerShell will return the new user object you just created and show the ObjectId:

```
ObjectId DisplayName UserPrincipalName UserType
-------- ----------- ----------------- --------
f36634c8-8a93-4909-9248-0845548bc515 New User AbbyB@contoso.com Member

```

---

## Feedback

Was this page helpful?

## Feedback

Coming soon: Throughout 2024 we will be phasing out GitHub Issues as the feedback mechanism for content and replacing it with a new feedback system. For more information see: [https://aka.ms/ContentUserFeedback](https://aka.ms/ContentUserFeedback).

Submit and view feedback for

This page [View all page feedback](https://github.com//issues)
