---
title: "Configuring and managing Identity Management Red Hat Enterprise Linux 8 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-22
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/configuring_and_managing_identity_management/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Chapter 15. Managing user groups in IdM Web UI This chapter introduces user groups management using the IdM web UI. A user group is a set of users with common privileges, password policies, and other characteristics."
---

# Configuring and managing Identity Management Red Hat Enterprise Linux 8 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/configuring_and_managing_identity_management/index (capture: 2024-02-29, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/configuring_and_managing_identity_management/index (RHEL 8 documentation (html-single), fetched 2024-02-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

# Chapter 15. Managing user groups in IdM Web UI

This chapter introduces user groups management using the IdM web UI.

A user group is a set of users with common privileges, password policies, and other characteristics.

A user group in Identity Management (IdM) can include:

- IdM users
- other IdM user groups
- external users, which are users that exist outside of IdM

## 15.1. The different group types in IdM

IdM supports the following types of groups:

POSIX groups (the default)

POSIX groups support Linux POSIX attributes for their members. Note that groups that interact with Active Directory cannot use POSIX attributes.

POSIX attributes identify users as separate entities. Examples of POSIX attributes relevant to users include `uidNumber`, a user number (UID), and `gidNumber`, a group number (GID).

Non-POSIX groups

Non-POSIX groups do not support POSIX attributes. For example, these groups do not have a GID defined.

All members of this type of group must belong to the IdM domain.

External groups

Use external groups to add group members that exist in an identity store outside of the IdM domain, such as:

- A local system
- An Active Directory domain
- A directory service

External groups do not support POSIX attributes. For example, these groups do not have a GID defined.

**Table 15.1. User groups created by default**

| Group name | Default group members
|

`ipausers`

|

All IdM users

|

`admins`

|

Users with administrative privileges, including the default `admin` user

|

`editors`

|

This is a legacy group that no longer has any special privileges

|

`trust admins`

|

Users with privileges to manage the Active Directory trusts

When you add a user to a user group, the user gains the privileges and policies associated with the group. For example, to grant administrative privileges to a user, add the user to the `admins` group.

Warning

Do not delete the `admins` group. As `admins` is a pre-defined group required by IdM, this operation causes problems with certain commands.

In addition, IdM creates *user private groups* by default whenever a new user is created in IdM. For more information about private groups, see [Adding users without a private group](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/managing_idm_users_groups_hosts_and_access_control_rules/managing-user-groups-in-idm-cli_managing-users-groups-hosts#adding-users-without-a-user-private-group_managing-user-groups-in-idm-cli).

## 15.2. Direct and indirect group members

User group attributes in IdM apply to both direct and indirect members: when group B is a member of group A, all users in group B are considered indirect members of group A.

For example, in the following diagram:

- User 1 and User 2 are *direct members* of group A.
- User 3, User 4, and User 5 are *indirect members* of group A.

**Figure 15.1. Direct and Indirect Group Membership**

If you set a password policy for user group A, the policy also applies to all users in user group B.

## 15.3. Adding a user group using IdM Web UI

Follow this procedure to add a user group using the IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.

**Procedure**

1. Click **Identity → Groups**, and select **User Groups** in the left sidebar.
2. Click **Add** to start adding the group.
3.

Fill out the information about the group. For more information about user group types, see The different group types in IdM.

You can specify a custom GID for the group. If you do this, be careful to avoid ID conflicts. If you do not specify a custom GID, IdM automatically assigns a GID from the available ID range.

4. Click **Add** to confirm.

## 15.4. Deleting a user group using IdM Web UI

Follow this procedure to delete a user group using the IdM Web UI. Note that deleting a group does not delete the group members from IdM.

**Prerequisites**

- You are logged in to the IdM Web UI.

**Procedure**

1. Click **Identity → Groups** and select **User Groups**.
2. Select the group to delete.
3. Click **Delete**.
4. Click **Delete** to confirm.

## 15.5. Adding a member to a user group using IdM Web UI

You can add both users and user groups as members of a user group. For more information, see The different group types in IdM and Direct and indirect group members.

**Prerequisites**

- You are logged in to the IdM Web UI.

**Procedure**

1. Click **Identity → Groups** and select **User Groups** in the left sidebar.
2. Click the name of the group.
3.

Select the type of group member you want to add: **Users, User Groups,** or **External**.

4. Click **Add**.
5. Select the check box next to one or more members you want to add.
6.

Click the rightward arrow to move the selected members to the group.

7. Click **Add** to confirm.

## 15.6. Adding users or groups as member managers to an IdM user group using the Web UI

Follow this procedure to add users or groups as member managers to an IdM user group using the Web UI. Member managers can add users or groups to IdM user groups but cannot change the attributes of a group.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must have the name of the user or group you are adding as member managers and the name of the group you want them to manage.

**Procedure**

1. Click **Identity → Groups** and select **User Groups** in the left sidebar.
2. Click the name of the group.
3.

Select the type of group member manager you want to add: **Users** or **User Groups**.

4. Click **Add**.
5. Select the check box next to one or more members you want to add.
6.

Click the rightward arrow to move the selected members to the group.

7. Click **Add** to confirm.

Note

After you add a member manager to a user group, the update may take some time to spread to all clients in your Identity Management environment.

**Verification steps**

-

Verify the newly added user or user group has been added to the member manager list of users or user groups:

**Additional resources**

- See `ipa group-add-member-manager --help` for more information.

## 15.7. Viewing group members using IdM Web UI

Follow this procedure to view members of a group using the IdM Web UI. You can view both direct and indirect group members. For more information, see Direct and indirect group members.

**Prerequisites**

- You are logged in to the IdM Web UI.

**Procedure**

1. Select **Identity → Groups**.
2. Select **User Groups** in the left sidebar.
3. Click the name of the group you want to view.
4.

Switch between **Direct Membership** and **Indirect Membership**.

## 15.8. Removing a member from a user group using IdM Web UI

Follow this procedure to remove a member from a user group using the IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.

**Procedure**

1. Click **Identity → Groups** and select **User Groups** in the left sidebar.
2. Click the name of the group.
3.

Select the type of group member you want to remove: **Users, User Groups**, or **External**.

4. Select the check box next to the member you want to remove.
5. Click **Delete**.
6. Click **Delete** to confirm.

## 15.9. Removing users or groups as member managers from an IdM user group using the Web UI

Follow this procedure to remove users or groups as member managers from an IdM user group using the Web UI. Member managers can remove users or groups from IdM user groups but cannot change the attributes of a group.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must have the name of the existing member manager user or group you are removing and the name of the group they are managing.

**Procedure**

1. Click **Identity → Groups** and select **User Groups** in the left sidebar.
2. Click the name of the group.
3.

Select the type of member manager you want to remove: **Users** or **User Groups**.

4. Select the check box next to the member manager you want to remove.
5. Click **Delete**.
6. Click **Delete** to confirm.

Note

After you remove a member manager from a user group, the update may take some time to spread to all clients in your Identity Management environment.

**Verification steps**

-

Verify the user or user group has been removed from the member manager list of users or user groups:

**Additional resources**

- See `ipa group-add-member-manager --help` for more details.

# Chapter 16. Managing user groups using Ansible playbooks

This section introduces user group management using Ansible playbooks.

A user group is a set of users with common privileges, password policies, and other characteristics.

A user group in Identity Management (IdM) can include:

- IdM users
- other IdM user groups
- external users, which are users that exist outside of IdM

The section includes the following topics:

- The different group types in IdM
- Direct and indirect group members
- Ensuring the presence of IdM groups and group members using Ansible playbooks
- Using Ansible to enable AD users to administer IdM
- Ensuring the presence of member managers in IDM user groups using Ansible playbooks
- Ensuring the absence of member managers in IDM user groups using Ansible playbooks

## 16.1. The different group types in IdM

IdM supports the following types of groups:

POSIX groups (the default)

POSIX groups support Linux POSIX attributes for their members. Note that groups that interact with Active Directory cannot use POSIX attributes.

POSIX attributes identify users as separate entities. Examples of POSIX attributes relevant to users include `uidNumber`, a user number (UID), and `gidNumber`, a group number (GID).

Non-POSIX groups

Non-POSIX groups do not support POSIX attributes. For example, these groups do not have a GID defined.

All members of this type of group must belong to the IdM domain.

External groups

Use external groups to add group members that exist in an identity store outside of the IdM domain, such as:

- A local system
- An Active Directory domain
- A directory service

External groups do not support POSIX attributes. For example, these groups do not have a GID defined.

**Table 16.1. User groups created by default**

| Group name | Default group members
|

`ipausers`

|

All IdM users

|

`admins`

|

Users with administrative privileges, including the default `admin` user

|

`editors`

|

This is a legacy group that no longer has any special privileges

|

`trust admins`

|

Users with privileges to manage the Active Directory trusts

When you add a user to a user group, the user gains the privileges and policies associated with the group. For example, to grant administrative privileges to a user, add the user to the `admins` group.

Warning

Do not delete the `admins` group. As `admins` is a pre-defined group required by IdM, this operation causes problems with certain commands.

In addition, IdM creates *user private groups* by default whenever a new user is created in IdM. For more information about private groups, see [Adding users without a private group](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/managing_idm_users_groups_hosts_and_access_control_rules/managing-user-groups-in-idm-cli_managing-users-groups-hosts#adding-users-without-a-user-private-group_managing-user-groups-in-idm-cli).

## 16.2. Direct and indirect group members

User group attributes in IdM apply to both direct and indirect members: when group B is a member of group A, all users in group B are considered indirect members of group A.

For example, in the following diagram:

- User 1 and User 2 are *direct members* of group A.
- User 3, User 4, and User 5 are *indirect members* of group A.

**Figure 16.1. Direct and Indirect Group Membership**

If you set a password policy for user group A, the policy also applies to all users in user group B.

## 16.3. Ensuring the presence of IdM groups and group members using Ansible playbooks

The following procedure describes ensuring the presence of IdM groups and group members - both users and user groups - using an Ansible playbook.

**Prerequisites**

- You know the IdM administrator password.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

- The users you want to reference in your Ansible playbook exist in IdM. For details on ensuring the presence of users using Ansible, see Managing user accounts using Ansible playbooks.

**Procedure**

1.

Create an inventory file, for example `inventory.file`, and define `ipaserver` in it:

```
[ipaserver]
server.idm.example.com
```

2.

Create an Ansible playbook file with the necessary user and group information:

```
---
- name: Playbook to handle groups
hosts: ipaserver

vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Create group ops with gid 1234
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: ops
gidnumber: 1234

- name: Create group sysops
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: sysops
user:
- idm_user

- name: Create group appops
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: appops

- name: Add group members sysops and appops to group ops
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: ops
group:
- sysops
- appops
```

3.

Run the playbook:

```
$ **ansible-playbook --vault-password-file=password_file -v -i *path_to_inventory_directory/inventory.file* *path_to_playbooks_directory/add-group-members.yml***
```

**Verification steps**

You can verify if the **ops** group contains **sysops** and **appops** as direct members and **idm_user** as an indirect member by using the `ipa group-show` command:

1.

Log into `ipaserver` as administrator:

```
$ **ssh admin@server.idm.example.com**
Password:
[admin@server /]$
```

2.

Display information about *ops*:

```
ipaserver]$ **ipa group-show ops**
Group name: ops
GID: 1234
Member groups: sysops, appops
Indirect Member users: idm_user
```

The **appops** and **sysops** groups - the latter including the **idm_user** user - exist in IdM.

**Additional resources**

- See the `/usr/share/doc/ansible-freeipa/README-group.md` Markdown file.

## 16.4. Using Ansible to add multiple IdM groups in a single task

You can use the `ansible-freeipa` `ipagroup` module to add, modify, and delete multiple Identity Management (IdM) user groups with a single Ansible task. For that, use the `groups` option of the `ipagroup` module.

Using the `groups` option, you can also specify multiple group variables that only apply to a particular group. Define this group by the `name` variable, which is the only mandatory variable for the `groups` option.

Complete this procedure to ensure the presence of the **sysops** and the **appops** groups in IdM in a single task. Define the sysops group as a nonposix group and the appops group as an external group.

**Prerequisites**

-

On the control node:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package.
- You have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server in the **~/*MyPlaybooks*/** directory.
- You are using RHEL 8.9 and later.
- You have stored your `ipaadmin_password` in the **secret.yml** Ansible vault.

**Procedure**

1.

Create your Ansible playbook file **add-nonposix-and-external-groups.yml** with the following content:

```
---
- name: Playbook to add nonposix and external groups
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml

tasks:
- name: Add nonposix group sysops and external group appops
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
groups:
- name: sysops
nonposix: true
- name: appops
external: true
```

2.

Run the playbook:

```
$ **ansible-playbook --vault-password-file=password_file -v -i <path_to_inventory_directory>/hosts <path_to_playbooks_directory>/add-nonposix-and-external-groups.yml**
```

**Additional resources**

- [The group module in `ansible-freeipa` upstream docs](https://github.com/freeipa/ansible-freeipa/blob/master/README-group.md)

## 16.5. Using Ansible to enable AD users to administer IdM

Follow this procedure to use an Ansible playbook to ensure that a user ID override is present in an Identity Management (IdM) group. The user ID override is the override of an Active Directory (AD) user that you created in the Default Trust View after you established a trust with AD. As a result of running the playbook, an AD user, for example an AD administrator, is able to fully administer IdM without having two different accounts and passwords.

**Prerequisites**

- You know the IdM `admin` password.
- You have [installed a trust with AD](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-trust-between-idm-and-ad_installing-identity-management).
- The user ID override of the AD user already exists in IdM. If it does not, create it with the `ipa idoverrideuser-add 'default trust view' *ad_user@ad.example.com*` command.
- The [group to which you are adding the user ID override already exists in IdM](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/managing-user-groups-using-ansible-playbooks_configuring-and-managing-idm#ensuring-the-presence-of-IdM-groups-and-group-members-using-Ansible-playbooks_managing-user-groups-using-ansible-playbooks).
- You are using the 4.8.7 version of IdM or later. To view the version of IdM you have installed on your server, enter `ipa --version`.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Create an `add-useridoverride-to-group.yml` playbook with the following content:

```
---
- name: Playbook to ensure presence of users in a group
hosts: ipaserver

- name: Ensure the ad_user@ad.example.com user ID override is a member of the admins group:
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: admins
idoverrideuser:
- ad_user@ad.example.com
```

In the example:

- Secret123 is the IdM `admin` password.
- `admins` is the name of the IdM POSIX group to which you are adding the **ad_user@ad.example.com** ID override. Members of this group have full administrator privileges.
- **ad_user@ad.example.com** is the user ID override of an AD administrator. The user is stored in the AD domain with which a trust has been established.

3. Save the file.
4.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory add-useridoverride-to-group.yml**
```

**Additional resources**

- [ID overrides for AD users](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/enabling-ad-users-to-administer-idm_configuring-and-managing-idm#id-overrides-for-ad-users_enabling-ad-users-to-administer-idm)
- /usr/share/doc/ansible-freeipa/README-group.md
- /usr/share/doc/ansible-freeipa/playbooks/user
- [Using ID views in Active Directory environments](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/assembly_using-id-views-for-active-directory-users_configuring-and-managing-idm)
- [Enabling AD users to administer IdM](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/enabling-ad-users-to-administer-idm_configuring-and-managing-idm)

## 16.6. Ensuring the presence of member managers in IdM user groups using Ansible playbooks

The following procedure describes ensuring the presence of IdM member managers - both users and user groups - using an Ansible playbook.

**Prerequisites**

- You know the IdM administrator password.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

- You must have the name of the user or group you are adding as member managers and the name of the group you want them to manage.

**Procedure**

1.

Create an inventory file, for example `inventory.file`, and define `ipaserver` in it:

```
[ipaserver]
server.idm.example.com
```

2.

Create an Ansible playbook file with the necessary user and group member management information:

```
---
- name: Playbook to handle membership management
hosts: ipaserver

vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure user test is present for group_a
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: group_a
membermanager_user: test

- name: Ensure group_admins is present for group_a
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: group_a
membermanager_group: group_admins
```

3.

Run the playbook:

```
$ **ansible-playbook --vault-password-file=password_file -v -i *path_to_inventory_directory/inventory.file* *path_to_playbooks_directory/add-member-managers-user-groups.yml***
```

**Verification steps**

You can verify if the **group_a** group contains **test** as a member manager and **group_admins** is a member manager of **group_a** by using the `ipa group-show` command:

1.

Log into `ipaserver` as administrator:

```
$ **ssh admin@server.idm.example.com**
Password:
[admin@server /]$
```

2.

Display information about *managergroup1*:

```
ipaserver]$ **ipa group-show group_a**
Group name: group_a
GID: 1133400009
Membership managed by groups: group_admins
Membership managed by users: test
```

**Additional resources**

- See `ipa host-add-member-manager --help`.
- See the `ipa` man page.

## 16.7. Ensuring the absence of member managers in IdM user groups using Ansible playbooks

The following procedure describes ensuring the absence of IdM member managers - both users and user groups - using an Ansible playbook.

**Prerequisites**

- You know the IdM administrator password.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

- You must have the name of the existing member manager user or group you are removing and the name of the group they are managing.

**Procedure**

1.

Create an inventory file, for example `inventory.file`, and define `ipaserver` in it:

```
[ipaserver]
server.idm.example.com
```

2.

Create an Ansible playbook file with the necessary user and group member management information:

```
---
- name: Playbook to handle membership management
hosts: ipaserver

vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure member manager user and group members are absent for group_a
ipagroup:
ipaadmin_password: "{{ ipaadmin_password }}"
name: group_a
membermanager_user: test
membermanager_group: group_admins
action: member
state: absent
```

3.

Run the playbook:

```
$ **ansible-playbook --vault-password-file=password_file -v -i *path_to_inventory_directory/inventory.file* *path_to_playbooks_directory/ensure-member-managers-are-absent.yml***
```

**Verification steps**

You can verify if the **group_a** group does not contain **test** as a member manager and **group_admins** as a member manager of **group_a** by using the `ipa group-show` command:

1.

Log into `ipaserver` as administrator:

```
$ **ssh admin@server.idm.example.com**
Password:
[admin@server /]$
```

2.

Display information about group_a:

```
ipaserver]$ **ipa group-show group_a**
Group name: group_a
GID: 1133400009
```

**Additional resources**

- See `ipa host-remove-member-manager --help`.
- See the `ipa` man page.

# Chapter 17. Automating group membership using IdM CLI

Using automatic group membership allows you to assign users and hosts to groups automatically based on their attributes. For example, you can:

- Divide employees' user entries into groups based on the employees' manager, location, or any other attribute.
- Divide hosts based on their class, location, or any other attribute.
- Add all users or all hosts to a single global group.

This chapter covers the following topics:

- Benefits of automatic group membership
- Automember rules
- Adding an automember rule using IdM CLI
- Adding a condition to an automember rule using IdM CLI
- Viewing existing automember rules using IdM CLI
- Deleting an automember rule using IdM CLI
- Removing a condition from an automember rule using IdM CLI
- Applying automember rules to existing entries using IdM CLI
- Configuring a default automember group using IdM CLI

## 17.1. Benefits of automatic group membership

Using automatic membership for users allows you to:

-

**Reduce the overhead of manually managing group memberships**

You no longer have to assign every user and host to groups manually.

-

**Improve consistency in user and host management**

Users and hosts are assigned to groups based on strictly defined and automatically evaluated criteria.

-

**Simplify the management of group-based settings**

Various settings are defined for groups and then applied to individual group members, for example `sudo` rules, automount, or access control. Adding users and hosts to groups automatically makes managing these settings easier.

## 17.2. Automember rules

When configuring automatic group membership, the administrator defines automember rules. An automember rule applies to a specific user or host target group. It cannot apply to more than one group at a time.

After creating a rule, the administrator adds conditions to it. These specify which users or hosts get included or excluded from the target group:

-

**Inclusive conditions**

When a user or host entry meets an inclusive condition, it will be included in the target group.

-

**Exclusive conditions**

When a user or host entry meets an exclusive condition, it will not be included in the target group.

The conditions are specified as regular expressions in the Perl-compatible regular expressions (PCRE) format. For more information about PCRE, see the `pcresyntax(3)` man page.

Note

IdM evaluates exclusive conditions before inclusive conditions. In case of a conflict, exclusive conditions take precedence over inclusive conditions.

An automember rule applies to every entry created in the future. These entries will be automatically added to the specified target group. If an entry meets the conditions specified in multiple automember rules, it will be added to all the corresponding groups.

Existing entries are **not** affected by the new rule. If you want to change existing entries, see Applying automember rules to existing entries using IdM CLI.

## 17.3. Adding an automember rule using IdM CLI

Follow this procedure to add an automember rule using the IdM CLI. For information about automember rules, see Automember rules.

After adding an automember rule, you can add conditions to it using the procedure described in Adding a condition to an automember rule.

Note

Existing entries are **not** affected by the new rule. If you want to change existing entries, see Applying automember rules to existing entries using IdM CLI.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).
- The target group of the new rule must exist in IdM.

**Procedure**

1. Enter the `ipa automember-add` command to add an automember rule.
2.

When prompted, specify:

- **Automember rule**. This is the target group name.
- **Grouping Type**. This specifies whether the rule targets a user group or a host group. To target a user group, enter **group**. To target a host group, enter **hostgroup**.

For example, to add an automember rule for a user group named **user_group**:

```
$ **ipa automember-add**
Automember Rule: **user_group**
Grouping Type: **group**
--------------------------------
Added automember rule "user_group"
--------------------------------
Automember Rule: user_group
```

**Verification steps**

- You can display existing automember rules and conditions in IdM using Viewing existing automember rules using IdM CLI.

## 17.4. Adding a condition to an automember rule using IdM CLI

After configuring automember rules, you can then add a condition to that automember rule using the IdM CLI. For information about automember rules, see Automember rules.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).
- The target rule must exist in IdM. For details, see Adding an automember rule using IdM CLI.

**Procedure**

1. Define one or more inclusive or exclusive conditions using the `ipa automember-add-condition` command.
2.

When prompted, specify:

- **Automember rule**. This is the target rule name. See Automember rules for details.
- **Attribute Key**. This specifies the entry attribute to which the filter will apply. For example, **uid** for users.
- **Grouping Type**. This specifies whether the rule targets a user group or a host group. To target a user group, enter **group**. To target a host group, enter **hostgroup**.
- **Inclusive regex** and **Exclusive regex**. These specify one or more conditions as regular expressions. If you only want to specify one condition, press **Enter** when prompted for the other.

For example, the following condition targets all users with any value (.*) in their user login attribute (**uid**).

```
$ **ipa automember-add-condition**
Automember Rule: **user_group**
Attribute Key: **uid**
Grouping Type: **group**
[Inclusive Regex]: .*
[Exclusive Regex]:
----------------------------------
Added condition(s) to "user_group"
----------------------------------
Automember Rule: user_group
Inclusive Regex: uid=.*
----------------------------
Number of conditions added 1
----------------------------
```

As another example, you can use an automembership rule to target all Windows users synchronized from Active Directory (AD). To achieve this, create a condition that that targets all users with **ntUser** in their **objectClass** attribute, which is shared by all AD users:

```
$ **ipa automember-add-condition**
Automember Rule: **ad_users**
Attribute Key: **objectclass**
Grouping Type: **group**
[Inclusive Regex]: **ntUser**
[Exclusive Regex]:
-------------------------------------
Added condition(s) to "ad_users"
-------------------------------------
Automember Rule: ad_users
Inclusive Regex: objectclass=ntUser
----------------------------
Number of conditions added 1
----------------------------
```

**Verification steps**

- You can display existing automember rules and conditions in IdM using Viewing existing automember rules using IdM CLI.

## 17.5. Viewing existing automember rules using IdM CLI

Follow this procedure to view existing automember rules using the IdM CLI.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).

**Procedure**

1. Enter the `ipa automember-find` command.
2.

When prompted, specify the **Grouping type**:

- To target a user group, enter **group**.
-

To target a host group, enter **hostgroup**.

For example:

```
$ ipa automember-find
Grouping Type: **group**
---------------
1 rules matched
---------------
Automember Rule: user_group
Inclusive Regex: uid=.*
----------------------------
Number of entries returned 1
----------------------------
```

## 17.6. Deleting an automember rule using IdM CLI

Follow this procedure to delete an automember rule using the IdM CLI.

Deleting an automember rule also deletes all conditions associated with the rule. To remove only specific conditions from a rule, see Removing a condition from an automember rule using IdM CLI.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).

**Procedure**

1. Enter the `ipa automember-del` command.
2.

When prompted, specify:

- **Automember rule**. This is the rule you want to delete.
- **Grouping rule**. This specifies whether the rule you want to delete is for a user group or a host group. Enter **group** or **hostgroup**.

## 17.7. Removing a condition from an automember rule using IdM CLI

Follow this procedure to remove a specific condition from an automember rule.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).

**Procedure**

1. Enter the `ipa automember-remove-condition` command.
2.

When prompted, specify:

- **Automember rule**. This is the name of the rule from which you want to remove a condition.
- **Attribute Key**. This is the target entry attribute. For example, **uid** for users.
- **Grouping Type**. This specifies whether the condition you want to delete is for a user group or a host group. Enter **group** or **hostgroup**.
-

**Inclusive regex** and **Exclusive regex**. These specify the conditions you want to remove. If you only want to specify one condition, press **Enter** when prompted for the other.

For example:

```
$ **ipa automember-remove-condition**
Automember Rule: **user_group**
Attribute Key: **uid**
Grouping Type: **group**
[Inclusive Regex]: .*
[Exclusive Regex]:
-----------------------------------
Removed condition(s) from "user_group"
-----------------------------------
Automember Rule: user_group
------------------------------
Number of conditions removed 1
------------------------------
```

## 17.8. Applying automember rules to existing entries using IdM CLI

Automember rules apply automatically to user and host entries created after the rules were added. They are not applied retroactively to entries that existed before the rules were added.

To apply automember rules to previously added entries, you have to manually rebuild automatic membership. Rebuilding automatic membership re-evaluates all existing automember rules and applies them either to all user or hosts entries, or to specific entries.

Note

Rebuilding automatic membership **does not** remove user or host entries from groups, even if the entries no longer match the group’s inclusive conditions. To remove them manually, see [Removing a member from a user group using IdM CLI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/managing_idm_users_groups_hosts_and_access_control_rules/managing-user-groups-in-idm-cli_managing-users-groups-hosts#removing-a-member-from-a-user-group-using-idm-cli_managing-user-groups-in-idm-cli) or [Removing IdM host group members using the CLI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/managing_idm_users_groups_hosts_and_access_control_rules/managing-host-groups-using-the-idm-cli_managing-users-groups-hosts#removing-idm-host-group-members-using-the-cli_managing-host-groups-using-the-idm-cli).

**Prerequisites**

- You must be logged in as the administrator. For details, see link: [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).

**Procedure**

-

To rebuild automatic membership, enter the `ipa automember-rebuild` command. Use the following options to specify the entries to target:

-

To rebuild automatic membership for all users, use the `--type=group` option:

```
$ **ipa automember-rebuild --type=group**
--------------------------------------------------------
Automember rebuild task finished. Processed (9) entries.
--------------------------------------------------------
```

- To rebuild automatic membership for all hosts, use the `--type=hostgroup` option.
-

To rebuild automatic membership for a specified user or users, use the `--users=*target_user*` option:

```
$ **ipa automember-rebuild --users=target_user1 --users=target_user2**
--------------------------------------------------------
Automember rebuild task finished. Processed (2) entries.
--------------------------------------------------------
```

- To rebuild automatic membership for a specified host or hosts, use the `--hosts=*client.idm.example.com*` option.

## 17.9. Configuring a default automember group using IdM CLI

When you configure a default automember group, new user or host entries that do not match any automember rule are automatically added to this default group.

**Prerequisites**

- You must be logged in as the administrator. For details, see [Using kinit to log in to IdM manually](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/logging-in-to-ipa-from-the-command-line_configuring-and-managing-idm#using-kinit-to-log-in-to-ipa_logging-in-to-ipa-from-the-command-line).
- The target group you want to set as default exists in IdM.

**Procedure**

1. Enter the `ipa automember-default-group-set` command to configure a default automember group.
2.

When prompted, specify:

- **Default (fallback) Group**, which specifies the target group name.
-

**Grouping Type**, which specifies whether the target is a user group or a host group. To target a user group, enter **group**. To target a host group, enter **hostgroup**.

For example:

```
$ **ipa automember-default-group-set**
Default (fallback) Group: **default_user_group**
Grouping Type: **group**
---------------------------------------------------
Set default (fallback) group for automember "default_user_group"
---------------------------------------------------
Default (fallback) Group: cn=default_user_group,cn=groups,cn=accounts,dc=example,dc=com
```

Note

To remove the current default automember group, enter the `ipa automember-default-group-remove` command.

**Verification steps**

-

To verify that the group is set correctly, enter the `ipa automember-default-group-show` command. The command displays the current default automember group. For example:

```
$ **ipa automember-default-group-show**
Grouping Type: **group**
Default (fallback) Group: cn=default_user_group,cn=groups,cn=accounts,dc=example,dc=com
```

# Chapter 18. Automating group membership using IdM Web UI

Using automatic group membership enables you to assign users and hosts to groups automatically based on their attributes. For example, you can:

- Divide employees' user entries into groups based on the employees' manager, location, or any other attribute.
- Divide hosts based on their class, location, or any other attribute.
- Add all users or all hosts to a single global group.

This chapter covers the following topics:

- Benefits of automatic group membership
- Automember rules
- Adding an automember rule using IdM Web UI
- Adding a condition to an automember rule using IdM Web UI
- Viewing existing automember rules and conditions using IdM Web UI
- Deleting an automember rule using IdM Web UI
- Removing a condition from an automember rule using IdM Web UI
- Applying automember rules to existing entries using IdM Web UI
- Configuring a default user group using IdM Web UI
- Configuring a default host group using IdM Web UI

## 18.1. Benefits of automatic group membership

Using automatic membership for users allows you to:

-

**Reduce the overhead of manually managing group memberships**

You no longer have to assign every user and host to groups manually.

-

**Improve consistency in user and host management**

Users and hosts are assigned to groups based on strictly defined and automatically evaluated criteria.

-

**Simplify the management of group-based settings**

Various settings are defined for groups and then applied to individual group members, for example `sudo` rules, automount, or access control. Adding users and hosts to groups automatically makes managing these settings easier.

## 18.2. Automember rules

When configuring automatic group membership, the administrator defines automember rules. An automember rule applies to a specific user or host target group. It cannot apply to more than one group at a time.

After creating a rule, the administrator adds conditions to it. These specify which users or hosts get included or excluded from the target group:

-

**Inclusive conditions**

When a user or host entry meets an inclusive condition, it will be included in the target group.

-

**Exclusive conditions**

When a user or host entry meets an exclusive condition, it will not be included in the target group.

The conditions are specified as regular expressions in the Perl-compatible regular expressions (PCRE) format. For more information about PCRE, see the `pcresyntax(3)` man page.

Note

IdM evaluates exclusive conditions before inclusive conditions. In case of a conflict, exclusive conditions take precedence over inclusive conditions.

An automember rule applies to every entry created in the future. These entries will be automatically added to the specified target group. If an entry meets the conditions specified in multiple automember rules, it will be added to all the corresponding groups.

Existing entries are **not** affected by the new rule. If you want to change existing entries, see Applying automember rules to existing entries using IdM Web UI.

## 18.3. Adding an automember rule using IdM Web UI

Follow this procedure to add an automember rule using the IdM Web UI. For information about automember rules, see Automember rules.

Note

Existing entries are **not** affected by the new rule. If you want to change existing entries, see Applying automember rules to existing entries using IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.
- The target group of the new rule exists in IdM.

**Procedure**

1. Click **Identity → Automember**, and select either **User group rules** or **Host group rules**.
2. Click **Add**.
3.

In the **Automember rule** field, select the group to which the rule will apply. This is the target group name.

4. Click **Add** to confirm.
5. Optional: You can add conditions to the new rule using the procedure described in Adding a condition to an automember rule using IdM Web UI.

## 18.4. Adding a condition to an automember rule using IdM Web UI

After configuring automember rules, you can then add a condition to that automember rule using the IdM Web UI. For information about automember rules, see Automember rules.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.
- The target rule exists in IdM.

**Procedure**

1. Click **Identity → Automember**, and select either **User group rules** or **Host group rules**.
2. Click on the rule to which you want to add a condition.
3.

In the **Inclusive** or **Exclusive** sections, click Add.

4. In the **Attribute** field, select the required attribute, for example *uid*.
5. In the **Expression** field, define a regular expression.
6.

Click **Add**.

For example, the following condition targets all users with any value (.*) in their user ID (uid) attribute.

## 18.5. Viewing existing automember rules and conditions using IdM Web UI

Follow this procedure to view existing automember rules and conditions using the IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.

**Procedure**

1. Click **Identity → Automember**, and select either **User group rules** or **Host group rules** to view the respective automember rules.
2.

Optional: Click on a rule to see the conditions for that rule in the **Inclusive** or **Exclusive** sections.

## 18.6. Deleting an automember rule using IdM Web UI

Follow this procedure to delete an automember rule using the IdM Web UI.

Deleting an automember rule also deletes all conditions associated with the rule. To remove only specific conditions from a rule, see Removing a condition from an automember rule using IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.

**Procedure**

1. Click **Identity → Automember**, and select either **User group rules** or **Host group rules** to view the respective automember rules.
2. Select the check box next to the rule you want to remove.
3.

Click **Delete**.

4. Click **Delete** to confirm.

## 18.7. Removing a condition from an automember rule using IdM Web UI

Follow this procedure to remove a specific condition from an automember rule using the IdM Web UI.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.

**Procedure**

1. Click **Identity → Automember**, and select either **User group rules** or **Host group rules** to view the respective automember rules.
2. Click on a rule to see the conditions for that rule in the **Inclusive** or **Exclusive** sections.
3. Select the check box next to the conditions you want to remove.
4.

Click **Delete**.

5. Click **Delete** to confirm.

## 18.8. Applying automember rules to existing entries using IdM Web UI

Automember rules apply automatically to user and host entries created after the rules were added. They are not applied retroactively to entries that existed before the rules were added.

To apply automember rules to previously added entries, you have to manually rebuild automatic membership. Rebuilding automatic membership re-evaluates all existing automember rules and applies them either to all user or hosts entries, or to specific entries.

Note

Rebuilding automatic membership **does not** remove user or host entries from groups, even if the entries no longer match the group’s inclusive conditions. To remove them manually, see [Removing a member from a user group using IdM Web UI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/managing-user-groups-in-idm-web-ui_configuring-and-managing-idm#removing-a-member-from-a-user-group-using-idm-web-ui_managing-user-groups-in-idm-web-ui) or [Removing host group members in the IdM Web UI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_identity_management/managing-host-groups-using-the-idm-web-ui_configuring-and-managing-idm#removing-host-group-members-in-the-idm-web-ui_managing-host-groups-using-the-idm-web-ui).

### 18.8.1. Rebuilding automatic membership for all users or hosts

Follow this procedure to rebuild automatic membership for all user or host entries.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.

**Procedure**

1. Select **Identity** → **Users** or **Hosts**.
2.

Click **Actions** → **Rebuild auto membership**.

### 18.8.2. Rebuilding automatic membership for a single user or host only

Follow this procedure to rebuild automatic membership for a specific user or host entry.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.

**Procedure**

1. Select **Identity** → **Users** or **Hosts**.
2. Click on the required user or host name.
3.

Click **Actions** → **Rebuild auto membership**.

## 18.9. Configuring a default user group using IdM Web UI

When you configure a default user group, new user entries that do not match any automember rule are automatically added to this default group.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.
- The target user group you want to set as default exists in IdM.

**Procedure**

1. Click **Identity → Automember**, and select **User group rules**.
2.

In the **Default user group** field, select the group you want to set as the default user group.

## 18.10. Configuring a default host group using IdM Web UI

When you configure a default host group, new host entries that do not match any automember rule are automatically added to this default group.

**Prerequisites**

- You are logged in to the IdM Web UI.
- You must be a member of the `admins` group.
- The target host group you want to set as default exists in IdM.

**Procedure**

1. Click **Identity → Automember**, and select **Host group rules**.
2.

In the **Default host group** field, select the group you want to set as the default host group.

# Chapter 19. Using Ansible to automate group membership in IdM

Using automatic group membership, you can assign users and hosts user groups and host groups automatically, based on their attributes. For example, you can:

- Divide employees' user entries into groups based on the employees' manager, location, position or any other attribute. You can list all attributes by entering `ipa user-add --help` on the command-line.
- Divide hosts into groups based on their class, location, or any other attribute. You can list all attributes by entering `ipa host-add --help` on the command-line.
- Add all users or all hosts to a single global group.

You can use Red Hat Ansible Engine to automate the management of automatic group membership in Identity Management (IdM).

This section covers the following topics:

- Preparing your Ansible control node for managing IdM
- Using Ansible to ensure that an automember rule for an IdM user group is present
- Using Ansible to ensure that a condition is present in an IdM user group automember rule
- Using Ansible to ensure that a condition is absent in an IdM user group automember rule
- Using Ansible to ensure that an automember rule for an IdM group is absent
- Using Ansible to ensure that a condition is present in an IdM host group automember rule

## 19.1. Preparing your Ansible control node for managing IdM

As a system administrator managing Identity Management (IdM), when working with Red Hat Ansible Engine, it is good practice to do the following:

- Create a subdirectory dedicated to Ansible playbooks in your home directory, for example **~/MyPlaybooks**.
- Copy and adapt sample Ansible playbooks from the `/usr/share/doc/ansible-freeipa/*` and `/usr/share/doc/rhel-system-roles/*` directories and subdirectories into your **~/MyPlaybooks** directory.
- Include your inventory file in your **~/MyPlaybooks** directory.

By following this practice, you can find all your playbooks in one place and you can run your playbooks without invoking root privileges.

Note

You only need `root` privileges on the managed nodes to execute the `ipaserver`, `ipareplica`, `ipaclient`, `ipabackup`, `ipasmartcard_server` and `ipasmartcard_client` `ansible-freeipa` roles. These roles require privileged access to directories and the `dnf` software package manager.

Follow this procedure to create the **~/MyPlaybooks** directory and configure it so that you can use it to store and run Ansible playbooks.

**Prerequisites**

- You have installed an IdM server on your managed nodes, ***server.idm.example.com*** and ***replica.idm.example.com***.
- You have configured DNS and networking so you can log in to the managed nodes, ***server.idm.example.com*** and ***replica.idm.example.com***, directly from the control node.
- You know the IdM `admin` password.

**Procedure**

1.

Create a directory for your Ansible configuration and playbooks in your home directory:

```
$ **mkdir ~/MyPlaybooks/**
```

2.

Change into the **~/MyPlaybooks/** directory:

```
$ **cd ~/MyPlaybooks**
```

3.

Create the **~/MyPlaybooks/ansible.cfg** file with the following content:

```
[defaults]
inventory = /home/*your_username*/MyPlaybooks/inventory

[privilege_escalation]
become=True
```

4.

Create the **~/MyPlaybooks/inventory** file with the following content:

```
[ipaserver]
server.idm.example.com

[ipareplicas]
replica1.idm.example.com
replica2.idm.example.com

[ipacluster:children]
ipaserver
ipareplicas

[ipacluster:vars]
ipaadmin_password=SomeADMINpassword

[ipaclients]
ipaclient1.example.com
ipaclient2.example.com

[ipaclients:vars]
ipaadmin_password=SomeADMINpassword
```

This configuration defines two host groups, **eu** and **us**, for hosts in these locations. Additionally, this configuration defines the **ipaserver** host group, which contains all hosts from the **eu** and **us** groups.

5.

[Optional] Create an SSH public and private key. To simplify access in your test environment, do not set a password on the private key:

```
$ **ssh-keygen**
```

6.

Copy the SSH public key to the IdM `admin` account on each managed node:

```
$ **ssh-copy-id admin@server.idm.example.com**
$ **ssh-copy-id admin@replica.idm.example.com**
```

You must enter the IdM `admin` password when you enter these commands.

**Additional resources**

- [Installing an Identity Management server using an Ansible playbook](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management).
- [How to build your inventory](https://docs.ansible.com/ansible/latest/user_guide/intro_inventory.html).

## 19.2. Using Ansible to ensure that an automember rule for an IdM user group is present

The following procedure describes how to use an Ansible playbook to ensure an `automember` rule for an Identity Management (IdM) group exists. In the example, the presence of an `automember` rule is ensured for the **testing_group** user group.

**Prerequisites**

- You know the IdM `admin` password.
- The **testing_group** user group exists in IdM.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Copy the `automember-group-present.yml` Ansible playbook file located in the `/usr/share/doc/ansible-freeipa/playbooks/automember/` directory:

```
$ **cp /usr/share/doc/ansible-freeipa/playbooks/automember/automember-group-present.yml automember-group-present-copy.yml**
```

3. Open the `automember-group-present-copy.yml` file for editing.
4.

Adapt the file by setting the following variables in the `ipaautomember` task section:

- Set the `ipaadmin_password` variable to the password of the IdM `admin`.
- Set the `name` variable to **testing_group**.
- Set the `automember_type` variable to **group**.
- Ensure that the `state` variable is set to `present`.

This is the modified Ansible playbook file for the current example:

```
---
- name: Automember group present example
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure group automember rule admins is present
ipaautomember:
**ipaadmin_password: "{{ ipaadmin_password }}"**
**name: testing_group**
**automember_type: group**
**state: present**
```

5. Save the file.
6.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory automember-group-present-copy.yml**
```

**Additional resources**

- See Benefits of automatic group membership and Automember rules.
- See Using Ansible to ensure that a condition is present in an IdM user group automember rule.
- See the `README-automember.md` file in the `/usr/share/doc/ansible-freeipa/` directory.
- See the `/usr/share/doc/ansible-freeipa/playbooks/automember` directory.

## 19.3. Using Ansible to ensure that a specified condition is present in an IdM user group automember rule

The following procedure describes how to use an Ansible playbook to ensure that a specified condition exists in an `automember` rule for an Identity Management (IdM) group. In the example, the presence of a UID-related condition in the `automember` rule is ensured for the **testing_group** group. By specifying the **.*** condition, you ensure that all future IdM users automatically become members of the **testing_group**.

**Prerequisites**

- You know the IdM `admin` password.
- The **testing_group** user group and automember user group rule exist in IdM.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Copy the `automember-hostgroup-rule-present.yml` Ansible playbook file located in the `/usr/share/doc/ansible-freeipa/playbooks/automember/` directory and name it, for example, **automember-usergroup-rule-present.yml**:

```
$ **cp /usr/share/doc/ansible-freeipa/playbooks/automember/automember-hostgroup-rule-present.yml automember-usergroup-rule-present.yml**
```

3. Open the `automember-usergroup-rule-present.yml` file for editing.
4.

Adapt the file by modifying the following parameters:

- Rename the playbook to correspond to your use case, for example: **Automember user group rule member present**.
- Rename the task to correspond to your use case, for example: **Ensure an automember condition for a user group is present**.
-

Set the following variables in the `ipaautomember` task section:

- Set the `ipaadmin_password` variable to the password of the IdM `admin`.
- Set the `name` variable to **testing_group**.
- Set the `automember_type` variable to `group`.
- Ensure that the `state` variable is set to `present`.
- Ensure that the `action` variable is set to `member`.
- Set the `inclusive` `key` variable to `UID`.
- Set the `inclusive` `expression` variable to **.***

This is the modified Ansible playbook file for the current example:

```
---
- name: Automember user group rule member present
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- **name: Ensure an automember condition for a user group is present**
ipaautomember:
**ipaadmin_password: "{{ ipaadmin_password }}"**
**name: testing_group**
**automember_type: group**
**state: present**
**action: member**
inclusive:
- **key: UID**
**expression: .***
```

5. Save the file.
6.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory automember-usergroup-rule-present.yml**
```

**Verification steps**

1.

Log in as an IdM administrator.

```
$ **kinit admin**
```

2.

Add a user, for example:

```
$ **ipa user-add user101 --first user --last 101**
-----------------------
Added user "user101"
-----------------------
User login: user101
First name: user
Last name: 101
...
**Member of groups: ipausers, testing_group**
...
```

**Additional resources**

- See Applying automember rules to existing entries using the IdM CLI.
- See Benefits of automatic group membership and Automember rules.
- See the `README-automember.md` file in the `/usr/share/doc/ansible-freeipa/` directory.
- See the `/usr/share/doc/ansible-freeipa/playbooks/automember` directory.

## 19.4. Using Ansible to ensure that a condition is absent from an IdM user group automember rule

The following procedure describes how to use an Ansible playbook to ensure a condition is absent from an `automember` rule for an Identity Management (IdM) group. In the example, the absence of a condition in the `automember` rule is ensured that specifies that users whose `initials` are **dp** should be included. The automember rule is applied to the **testing_group** group. By applying the condition, you ensure that no future IdM user whose initials are **dp** becomes a member of the **testing_group**.

**Prerequisites**

- You know the IdM `admin` password.
- The **testing_group** user group and automember user group rule exist in IdM.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Copy the `automember-hostgroup-rule-absent.yml` Ansible playbook file located in the `/usr/share/doc/ansible-freeipa/playbooks/automember/` directory and name it, for example, **automember-usergroup-rule-absent.yml**:

```
$ **cp /usr/share/doc/ansible-freeipa/playbooks/automember/automember-hostgroup-rule-absent.yml automember-usergroup-rule-absent.yml**
```

3. Open the `automember-usergroup-rule-absent.yml` file for editing.
4.

Adapt the file by modifying the following parameters:

- Rename the playbook to correspond to your use case, for example: **Automember user group rule member absent**.
- Rename the task to correspond to your use case, for example: **Ensure an automember condition for a user group is absent**.
-

Set the following variables in the `ipaautomember` task section:

- Set the `ipaadmin_password` variable to the password of the IdM `admin`.
- Set the `name` variable to **testing_group**.
- Set the `automember_type` variable to **group**.
- Ensure that the `state` variable is set to `absent`.
- Ensure that the `action` variable is set to `member`.
- Set the `inclusive` `key` variable to `initials`.
- Set the `inclusive` `expression` variable to **dp**.

This is the modified Ansible playbook file for the current example:

```
---
- name: Automember user group rule member absent
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- **name: Ensure an automember condition for a user group is absent**
ipaautomember:
**ipaadmin_password: "{{ ipaadmin_password }}"**
**name: testing_group**
**automember_type: group**
**state: absent**
**action: member**
inclusive:
- **key: initials**
**expression: dp**
```

5. Save the file.
6.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory automember-usergroup-rule-absent.yml**
```

**Verification steps**

1.

Log in as an IdM administrator.

```
$ **kinit admin**
```

2.

View the automember group:

```
$ **ipa automember-show --type=group testing_group**
Automember Rule: testing_group
```

The absence of an `Inclusive Regex: initials=dp` entry in the output confirms that the **testing_group** automember rule does not contain the condition specified.

**Additional resources**

- See Applying automember rules to existing entries using the IdM CLI.
- See Benefits of automatic group membership and Automember rules.
- See the `README-automember.md` file in the `/usr/share/doc/ansible-freeipa/` directory.
- See the `/usr/share/doc/ansible-freeipa/playbooks/automember` directory.

## 19.5. Using Ansible to ensure that an automember rule for an IdM user group is absent

The following procedure describes how to use an Ansible playbook to ensure an `automember` rule is absent for an Identity Management (IdM) group. In the example, the absence of an `automember` rule is ensured for the **testing_group** group.

Note

Deleting an automember rule also deletes all conditions associated with the rule. To remove only specific conditions from a rule, see Using Ansible to ensure that a condition is absent in an IdM user group automember rule.

**Prerequisites**

- You know the IdM `admin` password.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Copy the `automember-group-absent.yml` Ansible playbook file located in the `/usr/share/doc/ansible-freeipa/playbooks/automember/` directory:

```
$ **cp /usr/share/doc/ansible-freeipa/playbooks/automember/automember-group-absent.yml automember-group-absent-copy.yml**
```

3. Open the `automember-group-absent-copy.yml` file for editing.
4.

Adapt the file by setting the following variables in the `ipaautomember` task section:

- Set the `ipaadmin_password` variable to the password of the IdM `admin`.
- Set the `name` variable to **testing_group**.
- Set the `automember_type` variable to **group**.
- Ensure that the `state` variable is set to `absent`.

This is the modified Ansible playbook file for the current example:

```
---
- name: Automember group absent example
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure group automember rule admins is absent
ipaautomember:
**ipaadmin_password: "{{ ipaadmin_password }}"**
**name: testing_group**
**automember_type: group**
**state: absent**
```

5. Save the file.
6.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory automember-group-absent.yml**
```

**Additional resources**

- See Benefits of automatic group membership and Automember rules.
- See the `README-automember.md` file in the `/usr/share/doc/ansible-freeipa/` directory.
- See the `/usr/share/doc/ansible-freeipa/playbooks/automember` directory.

## 19.6. Using Ansible to ensure that a condition is present in an IdM host group automember rule

Follow this procedure to use Ansible to ensure that a condition is present in an IdM host group automember rule. The example describes how to ensure that hosts with the `FQDN` of **.*.idm.example.com** are members of the **primary_dns_domain_hosts** host group and hosts whose `FQDN` is **.*.example.org** are not members of the **primary_dns_domain_hosts** host group.

**Prerequisites**

- You know the IdM `admin` password.
- The **primary_dns_domain_hosts** host group and automember host group rule exist in IdM.
-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-idm) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Copy the `automember-hostgroup-rule-present.yml` Ansible playbook file located in the `/usr/share/doc/ansible-freeipa/playbooks/automember/` directory:

```
$ **cp /usr/share/doc/ansible-freeipa/playbooks/automember/automember-hostgroup-rule-present.yml automember-hostgroup-rule-present-copy.yml**
```

3. Open the `automember-hostgroup-rule-present-copy.yml` file for editing.
4.

Adapt the file by setting the following variables in the `ipaautomember` task section:

- Set the `ipaadmin_password` variable to the password of the IdM `admin`.
- Set the `name` variable to **primary_dns_domain_hosts**.
- Set the `automember_type` variable to **hostgroup**.
- Ensure that the `state` variable is set to `present`.
- Ensure that the `action` variable is set to `member`.
- Ensure that the `inclusive` `key` variable is set to `fqdn`.
- Set the corresponding `inclusive` `expression` variable to **.*.idm.example.com**.
- Set the `exclusive` `key` variable to `fqdn`.
- Set the corresponding `exclusive` `expression` variable to **.*.example.org**.

This is the modified Ansible playbook file for the current example:

```
---
- name: Automember user group rule member present
hosts: ipaserver
vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure an automember condition for a user group is present
ipaautomember:
**ipaadmin_password: "{{ ipaadmin_password }}"**
**name: primary_dns_domain_hosts**
**automember_type: hostgroup**
**state: present**
**action: member**
inclusive:
**- key: fqdn**
**expression: .*.idm.example.com**
exclusive:
- **key: fqdn**
**expression: .*.example.org**
```

5. Save the file.
6.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory automember-hostgroup-rule-present-copy.yml**
```

**Additional resources**

- See Applying automember rules to existing entries using the IdM CLI.
- See Benefits of automatic group membership and Automember rules.
- See the `README-automember.md` file in the `/usr/share/doc/ansible-freeipa/` directory.
- See the `/usr/share/doc/ansible-freeipa/playbooks/automember` directory.

## 19.7. Additional resources

- Managing user accounts using Ansible playbooks
- Managing hosts using Ansible playbooks
- Managing user groups using Ansible playbooks
- Managing host groups using the IdM CLI

# Chapter 20. Access control in IdM

Access control defines the rights or permissions users have been granted to perform operations on other users or objects, such as hosts or services. Identity Management (IdM) provides several access control areas to make it clear what kind of access is being granted and to whom it is granted. As part of this, IdM draws a distinction between access control to resources within the domain and access control to the IdM configuration itself.

This chapter outlines the different internal access control mechanisms that are available for IdM users both to the resources within the domain and to the IdM configuration itself.

## 20.1. Access control instructions in IdM

The Identity Management (IdM) access control structure is based on the 389 Directory Server access control. By using access control instructions (ACIs), you can grant or deny specific IdM users access over other entries. All entries, including IdM users, are stored in LDAP.

An ACI has three parts:

Actor The entity that is being granted permission to do something. In LDAP access control models, you can, for example, specify that the ACI rule is applied only when a user binds to the directory using their distinguished name (DN). Such a specification is called the *bind rule*: it defines who the user is and can optionally require other limits on the bind attempt, such as restricting attempts to a certain time of day or a certain machine. Target The entry that the actor is allowed to perform operations on. Operation type Determines what kinds of actions the actor is allowed to perform. The most common operations are add, delete, write, read, and search. In IdM, the read and search rights of a non-administrative user are limited, and even more so in the IdM Web UI than the IdM CLI.

When an LDAP operation is attempted, the following occurs:

1. The IdM client sends user credentials to an IdM server as part of the bind operation.
2. The IdM server DS checks the user credentials.
3. The IdM server DS checks the user account to see if the user has a permission to perform the requested operation.

## 20.2. Access control methods in IdM

Identity Management (IdM) divides access control methods into the following categories:

Self-service rules Define what operations a user can perform on the user’s own personal entry. This access control type only allows write permissions to specific attributes within the user entry. Users can update the values of specific attributes but cannot add or delete the attributes as such. Delegation rules By using a delegation rule, you can allow a specific user group to perform write, that is edit, operations on specific attributes of users in another user group. Similarly to self-service rules, this form of access control rule is limited to editing the values of specific attributes. It does not grant the ability to add or remove whole entries or control over unspecified attributes. Role-based access control

Creates special access control groups that are then granted much broader authority over all types of entities in the IdM domain. Roles can be granted edit, add, and delete rights, meaning they can be granted complete control over entire entries, not just selected attributes.

Certain roles are already available in IdM by default, for example `Enrollment Administrator`, `IT Security Specialist`, and `IT Specialist`. You can create additional roles to manage any types of entries, such as hosts, automount configuration, netgroups, DNS settings, and IdM configuration.

**Additional resources**

- Using Ansible playbooks to manage self-service rules in IdM
- Delegating permissions to user groups to manage users using Ansible playbooks
- Using Ansible playbooks to manage role-based access control in IdM

# Chapter 21. Managing self-service rules in IdM using the CLI

Learn about self-service rules in Identity Management (IdM) and how to create and edit self-service access rules in the command-line interface (CLI).

## 21.1. Self-service access control in IdM

Self-service access control rules define which operations an Identity Management (IdM) entity can perform on its IdM Directory Server entry: for example, IdM users have the ability to update their own passwords.

This method of control allows an authenticated IdM entity to edit specific attributes within its LDAP entry, but does not allow `add` or `delete` operations on the entire entry.

Warning

Be careful when working with self-service access control rules: configuring access control rules improperly can inadvertently elevate an entity’s privileges.

## 21.2. Creating self-service rules using the CLI

Follow this procedure to create self-service access rules in IdM using the command-line interface (CLI).
