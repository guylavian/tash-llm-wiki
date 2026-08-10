---
title: "Mapping LDAP or TACACS+ Users to Roles"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-b7063ba0-9644-4ae6-888c-804a92124e33-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-B7063BA0-9644-4AE6-888C-804A92124E33.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can assign roles to users of LDAP or TACACS+ remote authentication. The mappings are configured within NSX Advanced Load Balancer rather than the LDAP or TACACS+ server. To map LDAP or TACACS+ users to NSX Advanced Load Balancer roles, use the following steps. Multiple mappin"
---

# Mapping LDAP or TACACS+ Users to Roles

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-B7063BA0-9644-4AE6-888C-804A92124E33.html (capture: 2022-08-14, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-B7063BA0-9644-4AE6-888C-804A92124E33.html (VMware NSX documentation, fetched 2022-08-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can assign roles to users of LDAP or TACACS+ remote authentication. The mappings are configured within NSX Advanced Load Balancer rather than the LDAP or TACACS+ server.

##

To map LDAP or TACACS+ users to NSX Advanced Load Balancer roles, use the following steps. Multiple mappings can be configured if needed, for any combination of user group name and attribute:value pair.

## Prerequisites

NSX Advanced Load Balancer authentication/authorization is set to remote, and an LDAP or TACACS+ Auth profile has been applied.

Group names are case sensitive for LDAP mapping.

## Procedure

1. Navigate to Administration > Settings > Authentication/Authorization.
2. Click New Mapping to get started.
3. Select the filter for the LDAP group.

-

Any: Users in any LDAP group match the filter.

-

Member: Users must be members of the specified groups. If entering multiple group names, use commas between the names.

-

Not a Member: Users must not be members of the specified groups.

4. Select the filter for the LDAP attribute.

-

Any: Users match regardless of attributes or their values.

-

Contains: User must have the specified attribute, and the attribute must have one of the specified values.

-

Does Not Contain: User must not have the specified attribute and value(s).

5. Select the role from the User Role dropdown list.

-

From Select List: Displays a Roles pull-down list. Select the role from the list.

-

All: Assigns all roles.

-

Matching Attribute Value: Assigns the role whose name matches an attribute value from the LDAP server.

-

Matching Group Name: Assigns the role whose name matches a group name on the LDAP server.

6. If using multitenancy, users also can be mapped to tenants. See Tenant Settings.
7. Click on Save.

## Results

The new mapping appears in theTenant and Role Mapping table.

**

#####

#####

:

#####

|

x

#####

" "?
