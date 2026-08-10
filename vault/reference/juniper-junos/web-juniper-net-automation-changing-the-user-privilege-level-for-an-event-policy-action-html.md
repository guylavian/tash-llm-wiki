---
title: "Change the User Privilege Level for an Event Policy Action | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-automation-changing-the-user-privilege-level-for-an-event-policy-action-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/topics/concept/automation-changing-the-user-privilege-level-for-an-event-policy-action.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Understanding the Default User Privilege Level - Change the User Privilege Level for Event Policy Actions That Use Root Privileges By Default - Change the User Pr"
---

# Change the User Privilege Level for an Event Policy Action | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/topics/concept/automation-changing-the-user-privilege-level-for-an-event-policy-action.html (capture: 2026-05-20, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/topics/concept/automation-changing-the-user-privilege-level-for-an-event-policy-action.html (Juniper Junos OS documentation, fetched 2026-05-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Understanding the Default User Privilege Level

-

Change the User Privilege Level for Event Policy Actions That Use Root Privileges By Default

-

Change the User Privilege Level for Python Event Scripts

-

Example: Associating an Optional User with an Event Policy Action

# Change the User Privilege Level for an Event Policy Action

## Understanding the Default User Privilege Level

By default, Junos devices execute most event policy actions as the `root` user, because the event process (eventd) runs with root privileges. Event policy actions that use root access privileges by default include:

-

Changing the configuration

-

Executing operational mode commands

-

Uploading files

-

Executing SLAX and XSLT event scripts

For security reasons, Junos devices handle Python event scripts differently. To prevent the execution of unauthorized Python code, Junos devices, by default, execute Python event scripts using the access privileges of the generic, unprivileged user and group `nobody`. As a result, Python event scripts generally cannot perform even basic operations without some additional configuration.

To change the user privilege level for event policy actions, see the following sections:

-

Change the User Privilege Level for Event Policy Actions That Use Root Privileges By Default

-

Change the User Privilege Level for Python Event Scripts

## Change the User Privilege Level for Event Policy Actions That Use Root Privileges By Default

By default, Junos devices execute most event policy actions with root privileges. In some cases, you might want a device to execute an event policy action with restricted access privileges instead of with root privileges. For example, suppose you configure an event policy that executes a SLAX event script and you want the script to execute with a restricted user profile. Or perhaps you want to upload files using a specific user.

For event policy actions that would default to using root privileges, you can instead associate the action with a user. When you configure a user for the event policy action, the device executes that operation using the access privileges of the configured user.

To execute an event policy action under the access privileges of a specific user, configure the `user-name` statement. You must specify a username that is configured at the `[edit system login]` hierarchy level.

You can include the `user-name` statement at the following hierarchy levels corresponding to the different event policy actions:

-

The `change-configuration` event policy action

-

The `event-script` event policy action for SLAX and XSLT scripts only

-

The `execute-commands` event policy action

Note:

If you include the `op url` command to execute a remote script as an event policy action, the `user-name` statement applies only to SLAX and XSLT scripts. In this scenario, the device always executes Python scripts using the access privileges of the generic, unprivileged user and group `nobody`.

-

The `upload` event policy action

## Change the User Privilege Level for Python Event Scripts

By default, Junos devices execute Python event scripts with the access privileges of the generic, unprivileged user and group `nobody`. You can execute a local Python event script under the access privileges of a specific user. To specify the user, configure the `python-script-user username` statement at the `[edit event-options event-script file filename]` hierarchy level.

The username that you specify for the `python-script-user` statement must be configured at the `[edit system login]` hierarchy level. You cannot configure Python event scripts to execute with root access privileges. You can use any other configured user, including users in the `super-user` login class.

Note:

To enable a user who does not belong to the file’s user or group class to execute an unsigned Python automation script, the script’s file permissions must include read permission for others.

## Example: Associating an Optional User with an Event Policy Action

This example shows several event policies that execute event policy actions with different user privilege levels. In the sample configuration:

-

Event policy `policy1` associates the `execute-commands` action with user `user1`. The system executes the `execute-commands` action with `user1` privileges.

-

Event policy `policy2` does not explicitly associate a user with the `event-script` action. This event policy executes a SLAX event script. In this case, the system executes the `event-script` action with root privileges.

-

Event policy `policy3` uses the `event-script` action to execute a Python event script. The Python event script configuration is at the `[edit event-options event-script file script3.py]` hierarchy level. The configuration sets the `python-script-user` statement to the user `python-user`. Thus, the event policy action executes `script3.py` with `python-user` privileges.

### Related Documentation

- user-name (Event Policy)
- python-script-user (Event and SNMP Scripts)
