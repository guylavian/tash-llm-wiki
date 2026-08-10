---
title: "ApplicationImpersonation role: Exchange 2013 Help | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-applicationimpersonation-role-exchange-2013-help-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/exchange/applicationimpersonation-role-exchange-2013-help?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. ApplicationImpersonation role ***Applies to:** Exchange Server 2013* The `Applica"
---

# ApplicationImpersonation role: Exchange 2013 Help | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/applicationimpersonation-role-exchange-2013-help?redirectedfrom=MSDN (capture: 2026-07-14, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/applicationimpersonation-role-exchange-2013-help?redirectedfrom=MSDN (Microsoft Learn — Exchange Server documentation, fetched 2026-07-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# ApplicationImpersonation role

***Applies to:** Exchange Server 2013*

The `ApplicationImpersonation` management role enables applications to impersonate users in an organization to perform tasks on behalf of the user.

For example, you might see these roles in the Exchange admin center:

- ISVMailboxUsers_<xxxxx>
- RIM-MailboxAdmins<xxxxxxxxxx>

Important

A process or application that's a member of the **ApplicationImpersonation** role can access the contents of a user's mailbox and act on behalf of that user, even if the user's account is disabled. This might let users access their mailboxes if you have applications, like Blackberry Enterprise Server, that use the **ApplicationImpersonation** role. Third-party products that don't use the **ApplicationImpersonation** role and instead use Exchange ActiveSync can't access a mailbox after its user account has been disabled.

To prevent an application that uses the **ApplicationImpersonation** role from accessing a mailbox or performing tasks on its behalf after its user account has been disabled, do one or more of the following:

- Disable or remove the user in the third-party application.
- Delete the mailbox.

## Default management role assignments

This role has role assignments to one or more role assignees. The following table indicates whether the role assignment is regular or delegating, and also indicates the management scopes applied to each assignment. The following list describes each column:

- **Regular assignment**: Regular role assignments enable the role assignee to access the permissions provided by the management role entries on this role.
- **Delegating assignment**: Delegating role assignments give the role assignee the ability to assign this role to role groups, users, or USGs.
- **Recipient read scope**: The recipient read scope determines what recipient objects the role assignee is allowed to read from Active Directory.
- **Recipient write scope**: The recipient write scope determines what recipient objects the role assignee is allowed to modify in Active Directory.
- **Configuration read scope**: The configuration read scope determines what configuration and server objects the role assignee is allowed to read from Active Directory.
- **Configuration write scope**: The configuration write scope determines what organizational and server objects the role assignee is allowed to modify in Active Directory.

### Default management role assignments for this role

| Role group | Regular assignment | Delegating assignment | Recipient read scope | Recipient write scope | Configuration read scope | Configuration write scope
| Hygiene Management | | X | `Organization` | `Organization` | `None` | `None`
| Organization Management | | X | `Organization` | `Organization` | `None` | `None`

---

## Additional resources

---

- Last updated on 2023-01-26
