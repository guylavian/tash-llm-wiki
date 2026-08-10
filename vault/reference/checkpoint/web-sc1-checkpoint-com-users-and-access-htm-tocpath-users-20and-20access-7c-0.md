---
title: "Users and Access"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-users-and-access-htm-tocpath-users-20and-20access-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/LOM_HTML5_Card_AdminGuide/Content/Topics-LOM-HTML5-Card-AG/Users-and-Access.htm?tocpath=Users%20and%20Access%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Users and Access Signing In to the LOM Card Interface Procedure 1. Enter your username. 2. Enter your password. 3. Click . One of two messages appears for an unsucc"
---

# Users and Access

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/LOM_HTML5_Card_AdminGuide/Content/Topics-LOM-HTML5-Card-AG/Users-and-Access.htm?tocpath=Users%20and%20Access%7C_____0 (capture: 2026-03-09, via wayback).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/LOM_HTML5_Card_AdminGuide/Content/Topics-LOM-HTML5-Card-AG/Users-and-Access.htm?tocpath=Users%20and%20Access%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Users and Access

## Signing In to the LOM Card Interface

Procedure

1.

Enter your username.

2.

Enter your password.

3.

Click .

One of two messages appears for an unsuccessful login attempt.

Messages
|

Message

|

Explanation

|

`Login Failed`

|

Username or password is incorrect.

|

`User access is denied. Please contact the administrator.`

|

One of these is the case:

-

An administrator denied the user's access privileges.

See Changing a User's Privilege Level and Disabling a User Account.

-

The user exceeded the maximum number of failed login attempts.

See Login Block Settings (Failed Login Attempts).

## Signing Out of the LOM Card Interface

Procedure

1.

In the top right corner of the Home view, click your username.

A drop-down menu opens.

2.

In the bottom right corner of the menu, click .

## Making a New User Account

In the LOM Card interface, you can configure a maximum of nine users.

|

|

Note - To have more users, configure the LOM Card to use a RADIUS Server or an LDAP Server. Each user logs in with a username and password.

Procedure

1.

From the left navigation panel, click > > .

2.

Select a white rectangle with a plus sign in it.

The popup window opens.

3.

In the field, enter a username that fits these rules:

-

String of 4 to 16 alphanumeric characters

-

Starts with an alphabetical character

-

Is case sensitive

-

Does not include special characters

4.

In the field, enter a password.

Default rules:

-

At least eight characters

-

No spaces

-

Is case sensitive

-

Must not contain all of the user's account name

-

Must contain characters from three of these categories:

-

English uppercase characters ('`A`' through '`Z`')

-

English lowercase characters ('`a`' through '`z`')

-

Base 10 digits (`0` through `9`)

-

Non-alphanumeric characters (`~ ! @ # $ % ^ & *`)

|

|

Note - To disable the default password rules, select .

5.

Below , enter the new password again.

|

|

Important - For the new user to get access to the LOM Card, you must select .

6.

Select a privilege level for the user:

-

- Can use all features in the Home view.

-

- Can view all pages and settings in the Home view, but cannot change any settings or perform any actions. Cannot access the page.

-

- Can view these pages in the Home view- , , , , , and . Cannot change any settings or perform any actions. Cannot access the page.

-

- The user is saved in the system, but is not allowed to access the Home view.

7.

Click .

## Changing a User's Privilege Level and Disabling a User Account

For a user configured locally on the LOM Card, you can change the user's account privilege level, disable a user account, and configure settings for failed login attempts.

Procedure

1.

From the left navigation panel, click > > .

Select a user by clicking the three dots in the top right of the box that contains the name of the user.

Three dots icon:

2.

Select **Edit**.

3.

Select a privilege level:

-

- Can use all features in the Home view.

-

- Can view all pages and settings in the Home view, but cannot change any settings or perform any actions. Cannot access the page.

-

- Can view these pages in the Home view- , , , , , and . Cannot change any settings or perform any actions. Cannot access the page.

-

- The user is saved in the system, but is not allowed to access the Home view.

4.

Select how to apply to the user (see Login Block Settings (Failed Login Attempts)):

-

- Login block settings always apply to the user.

-

Example: If the Login Block Settings specify 5 Maximum Login Attempts and a Login Block Timeout of 15 minutes, then after 5 failed login attempts the user is blocked for 15 minutes.

-

- Login Block Settings never apply to the user. The user is never blocked as a result of failed login attempts.

-

- Starting from when you click , blocks the user for the duration of the Login Block Timeout time.

-

Example: If the Login Block Timeout time listed in the Login Block Settings is 10 minutes, then starting from when you click the user is blocked for 10 minutes.

-

- Always prevents the user from entering.

|

|

Best Practices:

-

To disable a user account for a short period, keep the privilege the same and clear the checkbox.

**Use Case:** Setting up an account a week or two before a new employee's start date.

-

To disable a user account for a long period, from the drop-down menu, select .

**Use Case:** Disabling access for an employee going on extended leave.

5.

Click .

The changes to configurations are saved.

## Changing a User's Password

You can change a password for a user configured locally on the LOM Card.

Procedure

1.

From the left navigation panel, click > > .

2.

Select a user by clicking the three dots in the top right of the box that contains the name of the user.

Three dots icon:

3.

Select .

4.

In the field, enter a password.

Default rules:

-

At least eight characters

-

No spaces

-

Is case sensitive

-

Must not contain all of the user's account name

-

Must contain characters from three of these categories:

-

English uppercase characters ('`A`' through '`Z`')

-

English lowercase characters ('`a`' through '`z`')

-

Base 10 digits (`0` through `9`)

-

Non-alphanumeric characters (`~ ! @ # $ % ^ & *`)

|

|

Note - To disable the default password rules, select .

5.

Click .

The selected user's password is changed.

## Deleting a User Account

You can delete an account for a user configured locally on the LOM Card.

Procedure

1.

From the left navigation panel, click > > .

2.

Select a user by clicking the three dots in the top right of the box that contains the name of the user.

Three dots icon:

3.

Select .

4.

A popup window opens.

5.

Click .

The selected user account is removed permanently.

|

|

Note - You cannot remove a user account while you are logged in with it.

## Login Block Settings (Failed Login Attempts)

You can prevent users from accessing the LOM Card for a set time period after a specified number of failed login attempts.

apply to all users that have set to . See Changing a User's Privilege Level and Disabling a User Account.

Procedure

1.

From the left navigation panel, click > > .

2.

Below , enter a number:

-

Minimum: 1

-

Maximum: 99

-

Default Maximum: 5

3.

Below , enter a number of minutes:

-

Minimum: 1

-

Maximum: 180

-

Default Maximum: 15

4.

Click .

The login block settings are updated.

|

|

Note - After a firmware update, all login block settings return to default values. See Maintenance.

## Connecting the LOM Card to a RADIUS Server

You can configure a RADIUS server to authenticate LOM Card users.

Procedure

1.

From the left navigation panel, click > > .

2.

Select Enable RADIUS authentication.

3.

Configure these settings:

-

Server address: must be IPv4 or IPv6 address

-

Port:

-

Default port: 1812

-

Port value range: 1 - 65535

-

Secret:

-

At least 4 characters

-

No spaces

-

Maximum: 32 characters

-

Timeout:

-

Default: 3 seconds

-

Range: 3 - 50 seconds

4.

To connect a second RADIUS server as a backup:

1.

Select .

2.

Configure the settings.

5.

Click .

The RADIUS server is configured to authenticate LOM Card users.

## Connecting the LOM Card to an LDAP Server

You can configure an LDAP server to authenticate LOM Card users.

Procedure
|

|

Note - If you enabled a feature and then disabled it, fields stay populated but the field background changes from white to gray. This means the settings are saved but not active.

1.

Select an encryption type:

-

-

-

: If you select this option, shows as an option below .

2.

Common Name Type:

-

If you selected or , then is the only available option and is selected by default.

-

If you selected , then an option shows for . is selected by default. Select to configure an FQDN as an alternative to an IP address.

3.

Below , enter an IPv4 address, an IPv6 address, or an FQDN.

4.

Enter these:

-

-

-

(the LDAP bind password)

-

5.

Under , select one of these:

-

-

6.

If you selected encryption, select the folder icon.

Upload these required files from your computer:

-

-

-

7.

Click .

The LDAP server is configured to authenticate LOM Card users.

## Adding an LDAP Group

You can use the LOM Card interface to add groups to a configured LDAP server and to assign privilege levels to each group.

Procedure

1.

From the left navigation panel, click > > .

2.

Select a white rectangle with a plus sign in it.

3.

A popup window opens called .

4.

Enter a .

5.

Enter a .

6.

From the drop-down menu, select a . This privilege level applies to all members of the group.

-

- Can use all features in the Home view.

-

- Can view all pages and settings in the Home view, but cannot change any settings or perform any actions. Cannot access the page.

-

- Can view these pages in the Home view- , , , , , and . Cannot change any settings or perform any actions. Cannot access the page.

-

- The user is saved in the system, but is not allowed to access the Home view.

7.

Click .

The LOM Card recognizes the LDAP group.

## Changing the Privilege Level of an LDAP Group

You can change the privilege level of an LDAP group.

Procedure

1.

From the left navigation panel, click > > .

2.

Select the LDAP group by clicking the three dots in the top right of the box that contains the name of the LDAP group.

Three dots icon:

3.

Select .

4.

From the drop-down menu, select a . This privilege level to apply to all members of the group.

-

- Can use all features in the Home view.

-

- Can view all pages and settings in the Home view, but cannot change any settings or perform any actions. Cannot access the page.

-

- Can view these pages in the Home view- , , , , , and . Cannot change any settings or perform any actions. Cannot access the page.

-

- The user is saved in the system, but is not allowed to access the Home view.

5.

Click .

The new privilege level applies to the LDAP group.

## Renaming an LDAP Group

You can rename an LDAP group in the LOM Card WebUI.

Procedure

1.

From the left navigation panel, click the > > .

2.

Click the three dots in the top right corner of the rectangle that contains the name of the LDAP group.

Three dots icon:

3.

Select .

4.

Below , enter a new name.

5.

Click .

The new name appears for the LDAP group in the LOM Card WebUI.

26 August 2025 [© 2021 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
