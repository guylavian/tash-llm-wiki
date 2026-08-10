---
title: "Audit Logs role: Exchange 2013 Help | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-audit-logs-role-exchange-2013-help
tier: reference
source: https://learn.microsoft.com/en-us/exchange/audit-logs-role-exchange-2013-help
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Audit Logs role ***Applies to:** Exchange Server 2013* The `Audit Logs` managemen"
---

# Audit Logs role: Exchange 2013 Help | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/exchange/audit-logs-role-exchange-2013-help (capture: 2026-06-14, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/exchange/audit-logs-role-exchange-2013-help (Microsoft Learn — Exchange Server documentation, fetched 2026-06-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Audit Logs role

***Applies to:** Exchange Server 2013*

The `Audit Logs` management role enables administrators to configure the administrator audit log in an organization.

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
| Organization Management | X | X | `Organization` | `Organization` | `OrganizationConfig` | `OrganizationConfig`
| Records Management | X | | `Organization` | `Organization` | `OrganizationConfig` | `OrganizationConfig`

---

## Additional resources

---

- Last updated on 2023-01-26
