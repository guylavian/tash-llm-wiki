---
title: "Managing systems using the RHEL 9 web console Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-55
tier: reference
source: http://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_systems_using_the_rhel_9_web_console/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Chapter 6. Managing user accounts in the web console The RHEL web console offers an interface for adding, editing, and removing system user accounts. After reading this section, you will know: - From where the existin"
---

# Managing systems using the RHEL 9 web console Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_systems_using_the_rhel_9_web_console/index (capture: 2023-11-12, via wayback).
> Cite as `web:http://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_systems_using_the_rhel_9_web_console/index (RHEL 9 documentation (html-single), fetched 2023-11-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

# Chapter 6. Managing user accounts in the web console

The RHEL web console offers an interface for adding, editing, and removing system user accounts.

After reading this section, you will know:

- From where the existing accounts come from.
- How to add new accounts.
- How to set password expiration.
- How and when to terminate user sessions.

**Prerequisites**

- Being logged into the RHEL web console with an account that has administrator permissions assigned. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console)

## 6.1. System user accounts managed in the web console

With user accounts displayed in the RHEL web console you can:

- Authenticate users when accessing the system.
- Set the access rights to the system.

The RHEL web console displays all user accounts located in the system. Therefore, you can see at least one user account just after the first login to the web console.

After logging into the RHEL web console, you can perform the following operations:

- Create new users accounts.
- Change their parameters.
- Lock accounts.
- Terminate user sessions.

## 6.2. Adding new accounts using the web console

Use the following steps for adding user accounts to the system and setting administration rights to the accounts through the RHEL web console.

**Prerequisites**

- The RHEL web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the RHEL web console.
2. Click Accounts.
3. Click Create New Account.
4.

In the **Full Name** field, enter the full name of the user.

The RHEL web console automatically suggests a user name from the full name and fills it in the **User Name** field. If you do not want to use the original naming convention consisting of the first letter of the first name and the whole surname, update the suggestion.

5.

In the **Password/Confirm** fields, enter the password and retype it for verification that your password is correct.

The color bar below the fields shows you the security level of the entered password, which does not allow you to create a user with a weak password.

6. Click Create to save the settings and close the dialog box.
7. Select the newly created account.
8.

In the **Groups** drop down menu, select the groups that you want to add to the new account.

Now you can see the new account in the **Accounts** settings and you can use its credentials to connect to the system.

## 6.3. Enforcing password expiration in the web console

By default, user accounts have set passwords to never expire. You can set system passwords to expire after a defined number of days. When the password expires, the next login attempt will prompt for a password change.

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Accounts.
3. Select the user account for which you want to enforce password expiration.
4.

Click edit on the **Password** line.

5. In the **Password expiration** dialog box, select **Require password change every …​ days** and enter a positive whole number representing the number of days after which the password expires.
6.

Click Change.

The web console immediately shows the date of the future password change request on the **Password** line.

## 6.4. Terminating user sessions in the web console

A user creates user sessions when logging into the system. Terminating user sessions means to log the user out from the system. It can be helpful if you need to perform administrative tasks sensitive to configuration changes, for example, system upgrades.

In each user account in the RHEL 9web console, you can terminate all sessions for the account except for the web console session you are currently using. This prevents you from loosing access to your system.

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Accounts.
3. Click the user account for which you want to terminate the session.
4.

Click Terminate Session.

If the Terminate Session button is inactive, the user is not logged in to the system.

The RHEL web console terminates the sessions.

# Chapter 7. Managing services in the web console

Learn how to manage system services in the RHEL web console interface. You can activate or deactivate services, restart or reload them, or manage their automatic startup.

## 7.1. Activating or deactivating system services in the web console

This procedure activates or deactivates system services using the web console interface.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

Procedure

You can filter the services by name or description and also by Enabled, Disabled, or Static automatic startup. The interface shows the current state of the service and its recent logs.

1.

Log in to the RHEL web console with administrator privileges.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Click **Services** in the web console menu on the left.
3. The default tab for **Services** is **System Services**. If you want to manage targets, sockets, timers, or paths, switch to the respective tab in the menu on top.
4. To open service settings, click on a selected service from the list. You can tell which services are active or inactive by checking the **State** column.
5.

Activate or deactivate a service:

-

To activate an inactive service, click the Start button.

-

To deactivate an active service, click the Stop button.

## 7.2. Restarting system services in the web console

This procedure restarts system services using the web console interface.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

Procedure

You can filter the services by name or description and also by Enabled, Disabled, or Static automatic startup. The interface shows the current state of the service and its recent logs.

1.

Log in to the RHEL web console with administrator privileges.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Click **Services** in the web console menu on the left.
3. The default tab for **Services** is **System Services**. If you want to manage targets, sockets, timers, or paths, switch to the respective tab in the menu on top.
4. To open service settings, click on a selected service from the list.
5. To restart a service, click the Restart button.

## 7.3. Overriding the manifest settings in the web console

You can modify the menu of the web console for a particular user and all users of the system. In the `cockpit` project, a package name is a directory name. A package contains the `manifest.json` file along with other files. Default settings are present in the `manifest.json` file. You can override the default `cockpit` menu settings by creating a `*<package-name>*.override.json` file at a specific location for the specified user.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1.

Override manifest settings in the `*<systemd>*.override.json` file in a text editor of your choice, for example:

1.

To edit for all users, enter:

```
# **vi /etc/cockpit/*<systemd>*.override.json**
```

2.

To edit for a single user, enter:

```
# **vi ~/.config/cockpit/*<systemd>*.override.json**
```

2.

Edit the required file with the following details:

```
{
"menu": {
"services": null,
"logs": {
"order": -1
}
}
}
```

- The `null` value hides the **services** tab
- The `-1` value moves the **logs** tab to the first place.

3.

Restart the `cockpit` service:

```
# **systemctl restart cockpit.service**
```

**Additional resources**

- `cockpit(1)` man page
- [Manifest overrides](https://cockpit-project.org/guide/latest/packages.html#package-manifest-override)

# Chapter 8. Configuring network bonds using the web console

Learn how network bonding works and configure network bonds in the RHEL 9 web console.

Note

The RHEL 9 web console is build on top of the NetworkManager service.

**Prerequisites**

- The RHEL 9 web console installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/index#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

## 8.1. Understanding network bonding

Network bonding is a method to combine or aggregate network interfaces to provide a logical interface with higher throughput or redundancy.

The `active-backup`, `balance-tlb`, and `balance-alb` modes do not require any specific configuration of the network switch. However, other bonding modes require configuring the switch to aggregate the links. For example, Cisco switches requires `EtherChannel` for modes 0, 2, and 3, but for mode 4, the Link Aggregation Control Protocol (LACP) and `EtherChannel` are required. For further details, see the documentation of your switch.

Important

Certain network bonding features, such as the fail-over mechanism, do not support direct cable connections without a network switch. For further details, see the [Is bonding supported with direct connection using crossover cables?](https://access.redhat.com/solutions/202583) KCS solution.

## 8.2. Bond modes

In RHEL 9 there are several mode options. Each mode option is characterize by specific load balancing and fault tolerance. The behavior of the bonded interfaces depends upon the mode. The bonding modes provide fault tolerance, load balancing or both.

**Load balancing modes**

- **Round Robin**: Sequentially transmit packets from the first available interface to the last one.

**Fault tolerance modes**

- **Active Backup**: Only when the primary interface fails, one of a backup interfaces replaces it. Only a MAC address used by active interface is visible.
-

**Broadcast**: All transmissions are sent on all interfaces.

Note

Broadcasting significantly increases network traffic on all the bonded interfaces.

**Fault tolerance and load balancing modes**

- **XOR**: The destination MAC addresses are distributed equally between interfaces with a modulo hash. Each interface then serves the same group of MAC addresses.
-

**802.3ad**: Sets an IEEE 802.3ad dynamic link aggregation policy. Creates aggregation groups that share the same speed and duplex settings. Transmits and receives on all interfaces in the active aggregator.

Note

This mode requires a switch that is 802.3ad compliant.

- **Adaptive transmit load balancing**: The outgoing traffic is distributed according to the current load on each interface. Incoming traffic is received by the current interface. If the receiving interface fails, another interface takes over the MAC address of the failed one.

-

**Adaptive load balancing**: Includes transmit and receive load balancing for IPv4 traffic.

Receive load balancing is achieved through Address Resolution Protocol (ARP) negotiation, therefore, it is necessary to set **Link Monitoring** to **ARP** in the bond’s configuration.

## 8.3. Configuring a network bond by using the RHEL web console

Use the RHEL web console to configure a network bond if you prefer to manage network settings using a web browser-based interface.

**Prerequisites**

- You are logged in to the RHEL web console.
- Two or more physical or virtual network devices are installed on the server.
- To use Ethernet devices as members of the bond, the physical or virtual Ethernet devices must be installed on the server.
-

To use team, bridge, or VLAN devices as members of the bond, create them in advance as described in:

- [Configuring a network team by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_configuring-a-network-team-by-using-the-rhel-web-console_configuring-network-teaming)
- [Configuring a network bridge by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-a-network-bridge_configuring-and-managing-networking#proc_configuring-a-network-bridge-by-using-the-rhel-web-console_configuring-a-network-bridge)
- [Configuring VLAN tagging by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-vlan-tagging_configuring-and-managing-networking#proc_configuring-vlan-tagging-by-using-the-rhel-web-console_configuring-vlan-tagging)

**Procedure**

1. Select the `Networking` tab in the navigation on the left side of the screen.
2. Click Add bond in the `Interfaces` section.
3. Enter the name of the bond device you want to create.
4. Select the interfaces that should be members of the bond.
5.

Select the mode of the bond.

If you select `Active backup`, the web console shows the additional field `Primary` in which you can select the preferred active device.

6. Set the link monitoring mode. For example, when you use the `Adaptive load balancing` mode, set it to `ARP`.
7.

Optional: Adjust the monitoring interval, link up delay, and link down delay settings. Typically, you only change the defaults for troubleshooting purposes.

8. Click Apply.
9.

By default, the bond uses a dynamic IP address. If you want to set a static IP address:

1. Click the name of the bond in the `Interfaces` section.
2. Click `Edit` next to the protocol you want to configure.
3. Select `Manual` next to `Addresses`, and enter the IP address, prefix, and default gateway.
4. In the `DNS` section, click the + button, and enter the IP address of the DNS server. Repeat this step to set multiple DNS servers.
5. In the `DNS search domains` section, click the + button, and enter the search domain.
6.

If the interface requires static routes, configure them in the `Routes` section.

7. Click Apply

**Verification**

1.

Select the `Networking` tab in the navigation on the left side of the screen, and check if there is incoming and outgoing traffic on the interface:

2.

Temporarily remove the network cable from the host.

Note that there is no method to properly test link failure events using software utilities. Tools that deactivate connections, such as the web console, show only the bonding driver’s ability to handle member configuration changes and not actual link failure events.

3.

Display the status of the bond:

```
# **cat /proc/net/bonding/*bond0***
```

## 8.4. Adding interfaces to the bond using the web console

Network bonds can include multiple interfaces and you can add or remove any of them at any time.

Learn how to add a network interface to an existing bond.

**Prerequisites**

- Having a bond with multiple interfaces configured as described in [Configuring a network bond using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-network-bonds-using-the-web-console_system-management-using-the-rhel-9-web-console#proc_configuring-a-network-bond-using-the-rhel-web-console_configuring-network-bonds-using-the-web-console)

**Procedure**

1.

Log in to the web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Open **Networking**.
3. In the **Interfaces** table, click on the bond you want to configure.
4. In the bond settings screen, scroll down to the table of members (interfaces).
5. Click the Add member drop down icon.
6. Select the interface in the drop down menu and click it.

**Verification steps**

- Check that the selected interface appeared in the **Interface members** table in the bond settings screen.

## 8.5. Removing or disabling an interface from the bond using the web console

Network bonds can include multiple interfaces. If you need to change a device, you can remove or disable particular interfaces from the bond, which will work with the rest of the active interfaces.

To stop using an interface included in a bond, you can:

- Remove the interface from the bond.
- Disable the interface temporarily. The interface stays a part of the bond, but the bond will not use it until you enable it again.

**Prerequisites**

- Having a bond with multiple interfaces configured as described in [Configuring a network bond using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-network-bonds-using-the-web-console_system-management-using-the-rhel-9-web-console#proc_configuring-a-network-bond-using-the-rhel-web-console_configuring-network-bonds-using-the-web-console)

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Open **Networking**.
3. Click the bond you want to configure.
4. In the bond settings screen, scroll down to the table of ports (interfaces).
5.

Select the interface and remove or disable it:

- To remove the interface, click the - button.
- To disable or enable the interface, toggle the switch next to the selected interface.

Based on your choice, the web console either removes or disables the interface from the bond and you can see it back in the **Networking** section as a standalone interface.

## 8.6. Removing or disabling a bond using the web console

Remove or disable a network bond using the web console. If you disable the bond, the interfaces stay in the bond, but the bond will not be used for network traffic.

**Prerequisites**

- There is an existing bond in the web console.

**Procedure**

1.

Log in to the web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Open **Networking**.
3. Click the bond you want to remove.
4.

In the bond settings screen, you can disable or enable the bond by toggling a switcher or click the Delete button to remove the bond permanently.

**Verification steps**

- Go back to **Networking** and verify that all the interfaces from the bond are now standalone interfaces.

# Chapter 9. Configuring network teams using the web console

Learn how network bonding works, what are the differences between network teams and network bonds, and what are the possibilities of configuration in the web console.

Additionally you can find guidelines for:

- Adding a new network team
- Adding new interfaces to an existing network team
- Removing interfaces from an existing network team
- Removing a network team

Important

Network teaming is deprecated in Red Hat Enterprise Linux 9. If you plan to upgrade your server to a future version of RHEL, consider using the kernel bonding driver as an alternative. For details, see [Configuring network bonding](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-bonding_configuring-and-managing-networking).

**Prerequisites**

-

The RHEL web console installed and enabled.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/index#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

## 9.1. Understanding network teaming

Network teaming is a feature that combines or aggregates network interfaces to provide a logical interface with higher throughput or redundancy.

Network teaming uses a kernel driver to implement fast handling of packet flows, as well as user-space libraries and services for other tasks. This way, network teaming is an easily extensible and scalable solution for load-balancing and redundancy requirements.

Important

Certain network teaming features, such as the fail-over mechanism, do not support direct cable connections without a network switch. For further details, see [Is bonding supported with direct connection using crossover cables?](https://access.redhat.com/solutions/202583)

## 9.2. Configuring a network team by using the RHEL web console

Use the RHEL web console to configure a network team if you prefer to manage network settings using a web browser-based interface.

Important

Network teaming is deprecated in Red Hat Enterprise Linux 9. Consider using the network bonding driver as an alternative. For details, see [Configuring network bonding](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-bonding_configuring-and-managing-networking).

**Prerequisites**

- The `teamd` and `NetworkManager-team` packages are installed.
- Two or more physical or virtual network devices are installed on the server.
- To use Ethernet devices as ports of the team, the physical or virtual Ethernet devices must be installed on the server and connected to a switch.
-

To use bond, bridge, or VLAN devices as ports of the team, create them in advance as described in:

- [Configuring a network bond by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-bonding_configuring-and-managing-networking#proc_configuring-a-network-bond-by-using-the-rhel-web-console_configuring-network-bonding)
- [Configuring a network bridge by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-a-network-bridge_configuring-and-managing-networking#proc_configuring-a-network-bridge-by-using-the-rhel-web-console_configuring-a-network-bridge)
- [Configuring VLAN tagging by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-vlan-tagging_configuring-and-managing-networking#proc_configuring-vlan-tagging-by-using-the-rhel-web-console_configuring-vlan-tagging)

**Procedure**

1. Select the `Networking` tab in the navigation on the left side of the screen.
2. Click Add team in the `Interfaces` section.
3. Enter the name of the team device you want to create.
4. Select the interfaces that should be ports of the team.
5.

Select the runner of the team.

If you select `Load balancing` or `802.3ad LACP`, the web console shows the additional field `Balancer`.

6.

Set the link watcher:

- If you select `Ethtool`, additionally, set a link up and link down delay.
- If you set `ARP ping` or `NSNA ping`, additionally, set a ping interval and ping target.

7. Click Apply.
8.

By default, the team uses a dynamic IP address. If you want to set a static IP address:

1. Click the name of the team in the `Interfaces` section.
2. Click `Edit` next to the protocol you want to configure.
3. Select `Manual` next to `Addresses`, and enter the IP address, prefix, and default gateway.
4. In the `DNS` section, click the + button, and enter the IP address of the DNS server. Repeat this step to set multiple DNS servers.
5. In the `DNS search domains` section, click the + button, and enter the search domain.
6.

If the interface requires static routes, configure them in the `Routes` section.

7. Click Apply

**Verification**

1.

Select the `Networking` tab in the navigation on the left side of the screen, and check if there is incoming and outgoing traffic on the interface.

2.

Display the status of the team:

```
# **teamdctl team0 state**
setup:
runner: activebackup
ports:
enp7s0
link watches:
link summary: up
instance[link_watch_0]:
name: ethtool
link: up
down count: 0
enp8s0
link watches:
link summary: up
instance[link_watch_0]:
name: ethtool
link: up
down count: 0
runner:
active port: enp7s0
```

In this example, both ports are up.

**Additional resources**

- [Network team runners](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#understanding-the-teamd-service-runners-and-link-watchers_configuring-network-teaming)

## 9.3. Adding new interfaces to the team using the web console

Network teams can include multiple interfaces and it is possible to add or remove any of them at any time. The following section describes how to add a new network interface to an existing team.

**Prerequisites**

- A network team with is configured.

**Procedure**

1.

Log in to the web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Switch to the **Networking** tab.
3. In the **Interfaces** table, click on the team you want to configure.
4. In the team settings window, scroll down to the **Ports** table.
5. Click on the + button.
6.

Select the interface you want to add from the drop down list.

The RHEL web console adds the interface to the team.

## 9.4. Removing or disabling an interface from the team using the web console

Network teams can include multiple interfaces. If you need to change a device, you can remove or disable particular interfaces from the network team, which will work together with the rest of active interfaces.

There are two options how to stop using an interface included in a team:

- Removing the interface from the team
- Temporarily disabling the interface. The interface then stays as part of the team, but the team will not use it until you enable it again.

**Prerequisites**

- A network team with multiple interfaces exists on the host.

**Procedure**

1.

Log in to the RHEL web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Switch to the **Networking** tab.
3. Click the team you want to configure.
4. In the team settings window, scroll down to the table of ports (interfaces).
5.

Select an interface and remove or disable it.

1. Switch the ON/OFF button to Off to disable the interface.
2.

Click the - button to remove the interface.

Based on your choice, the web console either removes or disables the interface. If you remove the interface, it will be available in **Networking** as a standalone interface.

## 9.5. Removing or disabling a team using the web console

Remove or disable a network team using the web console. If you only disable the team, interfaces in the team will stay in it but the team will not be used for network traffic.

**Prerequisites**

- A network team is configured on the host.

**Procedure**

1.

Log in to the web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Switch to the **Networking** tab.
3. Click the team you want to remove or disable.
4.

Remove or disable the selected team.

1. You can remove the team by clicking the Delete button.
2.

You can disable the team by moving the ON/OFF switch to a disabled position.

**Verification steps**

- If you removed the team, go to **Networking**, and verify that all the interfaces from your team are now listed as standalone interfaces.

# Chapter 10. Configuring network bridges in the web console

Network bridges are used to connect multiple interfaces to the one subnet with the same range of IP addresses.

**Prerequisites**

-

The RHEL 9 web console installed and enabled.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/index#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

## 10.1. Configuring a network bridge by using the RHEL web console

Use the RHEL web console to configure a network bridge if you prefer to manage network settings using a web browser-based interface.

**Prerequisites**

- Two or more physical or virtual network devices are installed on the server.
- To use Ethernet devices as ports of the bridge, the physical or virtual Ethernet devices must be installed on the server.
-

To use team, bond, or VLAN devices as ports of the bridge, you can either create these devices while you create the bridge or you can create them in advance as described in:

- [Configuring a network team using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_configuring-a-network-team-by-using-the-rhel-web-console_configuring-network-teaming)
- [Configuring a network bond using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_configuring-a-network-team-by-using-the-rhel-web-console_configuring-network-teaming)
- [Configuring VLAN tagging by using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-vlan-tagging_configuring-and-managing-networking#proc_configuring-vlan-tagging-by-using-the-rhel-web-console_configuring-vlan-tagging)

**Procedure**

1. Select the `Networking` tab in the navigation on the left side of the screen.
2. Click Add bridge in the `Interfaces` section.
3. Enter the name of the bridge device you want to create.
4. Select the interfaces that should be ports of the bridge.
5.

Optional: Enable the `Spanning tree protocol (STP)` feature to avoid bridge loops and broadcast radiation.

6. Click Apply.
7.

By default, the bridge uses a dynamic IP address. If you want to set a static IP address:

1. Click the name of the bridge in the `Interfaces` section.
2. Click `Edit` next to the protocol you want to configure.
3. Select `Manual` next to `Addresses`, and enter the IP address, prefix, and default gateway.
4. In the `DNS` section, click the + button, and enter the IP address of the DNS server. Repeat this step to set multiple DNS servers.
5. In the `DNS search domains` section, click the + button, and enter the search domain.
6.

If the interface requires static routes, configure them in the `Routes` section.

7. Click Apply

**Verification**

1.

Select the `Networking` tab in the navigation on the left side of the screen, and check if there is incoming and outgoing traffic on the interface:

## 10.2. Removing interfaces from the bridge using the web console

Network bridges can include multiple interfaces. You can remove them from the bridge. Each removed interface will be automatically changed to the standalone interface.

Learn how to remove a network interface from a software bridge created in the RHEL 9 system.

**Prerequisites**

- Having a bridge with multiple interfaces in your system.

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Open **Networking**.
3. Click the bridge you want to configure.
4. In the bridge settings screen, scroll down to the table of ports (interfaces).
5. Select an interface and click the - button.

**Verification steps**

- Go to **Networking** to check that you can see the interface as a standalone interface in the **Interface members** table.

## 10.3. Deleting bridges in the web console

You can delete a software network bridge in the RHEL web console. All network interfaces included in the bridge will be changed automatically to standalone interfaces.

**Prerequisites**

- Having a bridge in your system.

**Procedure**

1.

Log in to the RHEL web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Open the **Networking** section.
3. Click the bridge you want to configure.
4.

Click **Delete**.

**Verification steps**

- Go back to **Networking** and verify that all the network interfaces are displayed in the **Interface members** table.

Some interfaces that were previously part of the bridge can become inactive. If necessary, activate them and set network parameters manually.

# Chapter 11. Configuring VLANs in the web console

This section describes how to configure Virtual Local Area Network (VLAN). A VLAN is a logical network within a physical network. The VLAN interface tags packets with the VLAN ID as they pass through the interface, and removes tags of returning packets.

## 11.1. Configuring VLAN tagging by using the RHEL web console

Use the RHEL web console to configure VLAN tagging if you prefer to manage network settings using a web browser-based interface.

**Prerequisites**

- The interface you plan to use as a parent to the virtual VLAN interface supports VLAN tags.
-

If you configure the VLAN on top of a bond interface:

- The ports of the bond are up.
- The bond is not configured with the `fail_over_mac=follow` option. A VLAN virtual device cannot change its MAC address to match the parent’s new MAC address. In such a case, the traffic would still be sent with the incorrect source MAC address.
- The bond is usually not expected to get IP addresses from a DHCP server or IPv6 auto-configuration. Ensure it by disabling the IPv4 and IPv6 protocol creating the bond. Otherwise, if DHCP or IPv6 auto-configuration fails after some time, the interface might be brought down.

- The switch, the host is connected to, is configured to support VLAN tags. For details, see the documentation of your switch.

**Procedure**

1. Select the `Networking` tab in the navigation on the left side of the screen.
2. Click Add VLAN in the `Interfaces` section.
3. Select the parent device.
4. Enter the VLAN ID.
5.

Enter the name of the VLAN device or keep the automatically-generated name.

6. Click Apply.
7.

By default, the VLAN device uses a dynamic IP address. If you want to set a static IP address:

1. Click the name of the VLAN device in the `Interfaces` section.
2. Click `Edit` next to the protocol you want to configure.
3. Select `Manual` next to `Addresses`, and enter the IP address, prefix, and default gateway.
4. In the `DNS` section, click the + button, and enter the IP address of the DNS server. Repeat this step to set multiple DNS servers.
5. In the `DNS search domains` section, click the + button, and enter the search domain.
6.

If the interface requires static routes, configure them in the `Routes` section.

7. Click Apply

**Verification**

-

Select the `Networking` tab in the navigation on the left side of the screen, and check if there is incoming and outgoing traffic on the interface:

# Chapter 12. Configuring the web console listening port

Learn how to allow new ports or change the existing ports using the RHEL 9 web console.

## 12.1. Allowing a new port on a system with active SELinux

Enable the web console to listen on a selected port.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

-

For ports that are not defined by any other part of SELinux, run:

```
$ sudo semanage port -a -t websm_port_t -p tcp PORT_NUMBER
```

-

For ports that already are defined by other part of SELinux, run:

```
$ sudo semanage port -m -t websm_port_t -p tcp PORT_NUMBER
```

The changes should take effect immediately.

## 12.2. Allowing a new port on a system with `firewalld`

Enable the web console to receive connections on a new port.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `firewalld` service must be running.

**Procedure**

1.

To add a new port number, run the following command:

```
$ sudo firewall-cmd --permanent --service cockpit --add-port=PORT_NUMBER/tcp
```

2.

To remove the old port number from the `cockpit` service, run:

```
$ sudo firewall-cmd --permanent --service cockpit --remove-port=OLD_PORT_NUMBER/tcp
```

Important

If you only run the `firewall-cmd --service cockpit --add-port=PORT_NUMBER/tcp` without the `--permanent` option, your change will disappear with the next reload of `firewalld` or a system reboot.

## 12.3. Changing the web console port

Change default transmission control protocol (TCP) on port **9090** to a different one.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- If you have SELinux protecting your system, you need to set it to allow Cockpit to listen on a new port. For more information, see [Allowing a new port on a system with active SELinux](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-the-web-console-listening-port_system-management-using-the-rhel-9-web-console#allowing-a-new-port-with-selinux_configuring-the-web-console-listening-port).
- If you have `firewalld` configured as your firewall, you need to set it to allow Cockpit receive connections on a new port, for more information, see [Allowing a new port on a system with `firewalld`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-the-web-console-listening-port_system-management-using-the-rhel-9-web-console#allowing-a-new-port-on-a-firewall_configuring-the-web-console-listening-port).

**Procedure**

1.

Change the listening port with one of the following methods:

1.

Using the `systemctl edit cockpit.socket` command:

1.

Run the following command:

```
$ sudo systemctl edit cockpit.socket
```

This will open the `/etc/systemd/system/cockpit.socket.d/override.conf` file.

2.

Modify the content of `override.conf` or add a new content in the following format:

```
[Socket]
ListenStream=
ListenStream=PORT_NUMBER
```

The `ListenStream` option specifies the desired address and TCP port.

Note

The first line with an empty value is intentional. `systemd` allows multiple `ListenStream` directives to be declared in a single socket unit. An empty value in a drop-in file resets the list and disables the default port 9090 from the original unit.

2.

Alternatively, add the above mentioned content to the `/etc/systemd/system/cockpit.socket.d/listen.conf` file.

Create the `cockpit.socket.d.` directory and the `listen.conf` file if they do not exist yet.

2.

Run the following commands for changes to take effect:

```
$ sudo systemctl daemon-reload
$ sudo systemctl restart cockpit.socket
```

If you used `systemctl edit cockpit.socket` in the previous step, running `systemctl daemon-reload` is not necessary.

**Verification steps**

- To verify that the change was successful, try to connect to the web console with the new port.

# Chapter 13. Managing firewall using the web console

A firewall is a way to protect machines from any unwanted traffic from outside. It enables users to control incoming network traffic on host machines by defining a set of firewall rules. These rules are used to sort the incoming traffic and either block it or allow through.

**Prerequisites**

-

The RHEL 9 web console configures the `firewalld` service.

For details about the `firewalld` service, see [Getting started with firewalld](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_firewalls_and_packet_filters/using-and-configuring-firewalld_firewall-packet-filters#getting-started-with-firewalld_using-and-configuring-firewalld).

## 13.1. Running firewall using the web console

This section describes where and how to run the RHEL 9 system firewall in the web console.

Note

The RHEL 9 web console configures the **firewalld** service.

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Open the **Networking** section.
3.

In the **Firewall** section, click the slider to run the firewall.

If you do not see the **Firewall** slider, log in to the web console with the administrative privileges.

At this stage, your firewall is running.

To configure firewall rules, see [Enabling services on the firewall using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing_firewall_using_the_web_console#enabling-services-on-firewall-using-the-web-console_managing-firewall-using-the-web-console)

## 13.2. Stopping firewall using the web console

This section describes where and how to stop the RHEL 9 system firewall in the web console.

Note

The RHEL 9 web console configures the **firewalld** service.

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Open the **Networking** section.
3.

In the **Firewall** section, click the slider to stop the firewall.

If you do not see the **Firewall** slider, log in to the web console with the administrative privileges.

At this stage, the firewall has been stopped and does not secure your system.

## 13.3. Zones

⁠`firewalld` can be used to separate networks into different zones according to the level of trust that the user has decided to place on the interfaces and traffic within that network. A connection can only be part of one zone, but a zone can be used for many network connections.

`NetworkManager` notifies `firewalld` of the zone of an interface. You can assign zones to interfaces with:

- `NetworkManager`
- `firewall-config` tool
- `firewall-cmd` command-line tool
- The RHEL web console

The latter three can only edit the appropriate `NetworkManager` configuration files. If you change the zone of the interface using the web console, `firewall-cmd` or `firewall-config`, the request is forwarded to `NetworkManager` and is not handled by ⁠`firewalld`.

The predefined zones are stored in the `/usr/lib/firewalld/zones/` directory and can be instantly applied to any available network interface. These files are copied to the `/etc/firewalld/zones/` directory only after they are modified. The default settings of the predefined zones are as follows:

`block` Any incoming network connections are rejected with an icmp-host-prohibited message for `IPv4` and icmp6-adm-prohibited for `IPv6`. Only network connections initiated from within the system are possible. `dmz` For computers in your demilitarized zone that are publicly-accessible with limited access to your internal network. Only selected incoming connections are accepted. `drop` Any incoming network packets are dropped without any notification. Only outgoing network connections are possible. `external` For use on external networks with masquerading enabled, especially for routers. You do not trust the other computers on the network to not harm your computer. Only selected incoming connections are accepted. `home` For use at home when you mostly trust the other computers on the network. Only selected incoming connections are accepted. `internal` For use on internal networks when you mostly trust the other computers on the network. Only selected incoming connections are accepted. `public` For use in public areas where you do not trust other computers on the network. Only selected incoming connections are accepted. `trusted` All network connections are accepted. `work` For use at work where you mostly trust the other computers on the network. Only selected incoming connections are accepted.

One of these zones is set as the *default* zone. When interface connections are added to `NetworkManager`, they are assigned to the default zone. On installation, the default zone in `firewalld` is set to be the `public` zone. The default zone can be changed.

Note

The network zone names should be self-explanatory and to allow users to quickly make a reasonable decision. To avoid any security problems, review the default zone configuration and disable any unnecessary services according to your needs and risk assessments.

**Additional resources**

- The `firewalld.zone(5)` man page.

## 13.4. Zones in the web console

The Red Hat Enterprise Linux web console implements major features of the firewalld service and enables you to:

- Add predefined firewall zones to a particular interface or range of IP addresses
- Configure zones with selecting services into the list of enabled services
- Disable a service by removing this service from the list of enabled service
- Remove a zone from an interface

## 13.5. Enabling zones using the web console

You can apply predefined and existing firewall zones on a particular interface or a range of IP addresses through the RHEL web console.

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The firewall must be enabled. For details, see [Running firewall using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing_firewall_using_the_web_console#using-the-web-console-to-run-the-firewall_managing-firewall-using-the-web-console).

**Procedure**

1. Log in to the RHEL web console with administrative privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Networking**.
3.

Click on the Edit rules and zones button.

If you do not see the Edit rules and zones button, log in to the web console with the administrator privileges.

4. In the **Firewall** section, click **Add new zone**.
5.

In the **Add zone** dialog box, select a zone from the **Trust level** options.

The web console displays all zones predefined in the `firewalld` service.

6. In the **Interfaces** part, select an interface or interfaces on which the selected zone is applied.
7.

In the **Allowed Addresses** part, you can select whether the zone is applied on:

- the whole subnet
-

or a range of IP addresses in the following format:

- 192.168.1.0
- 192.168.1.0/24
- 192.168.1.0/24, 192.168.1.0

8.

Click on the Add zone button.

**Verification**

-

Check the configuration in the **Firewall** section:

## 13.6. Enabling services on the firewall using the web console

By default, services are added to the default firewall zone. If you use more firewall zones on more network interfaces, you must select a zone first and then add the service with port.

The RHEL 9 web console displays predefined `firewalld` services and you can add them to active firewall zones.

Important

The RHEL 9 web console configures the **firewalld** service.

The web console does not allow generic `firewalld` rules which are not listed in the web console.

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The firewall must be enabled. For details, see [Running firewall using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing_firewall_using_the_web_console#using-the-web-console-to-run-the-firewall_managing-firewall-using-the-web-console).

**Procedure**

1. Log in to the RHEL web console with administrator privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Networking**.
3.

Click on the Edit rules and zones button.

If you do not see the Edit rules and zones button, log in to the web console with the administrator privileges.

4.

In the **Firewall** section, select a zone for which you want to add the service and click **Add Services**.

5. In the **Add Services** dialog box, find the service you want to enable on the firewall.
6.

Enable desired services.

7. Click **Add Services**.

At this point, the RHEL 9 web console displays the service in the zone’s list of **Services**.

## 13.7. Configuring custom ports using the web console

The web console allows you to add:

- Services listening on standard ports: [Enabling services on the firewall using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing_firewall_using_the_web_console#enabling-services-on-firewall-using-the-web-console_managing-firewall-using-the-web-console)
- Services listening on custom ports.

This section describes how to add services with custom ports configured.

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The firewall must be enabled. For details, see [Running firewall using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing_firewall_using_the_web_console#using-the-web-console-to-run-the-firewall_managing-firewall-using-the-web-console).

**Procedure**

1. Log in to the RHEL web console with administrator privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Networking**.
3.

Click on the Edit rules and zones button.

If you do not see the Edit rules and zones button, log in to the web console with the administrative privileges.

4.

In the **Firewall** section, select a zone for which you want to configure a custom port and click **Add Services**.

5. In the **Add services** dialog box, click on the Custom Ports radio button.
6.

In the TCP and UDP fields, add ports according to examples. You can add ports in the following formats:

- Port numbers such as 22
- Range of port numbers such as 5900-5910
- Aliases such as nfs, rsync

Note

You can add multiple values into each field. Values must be separated with the comma and without the space, for example: 8080,8081,http

7.

After adding the port number in the **TCP** filed, the **UDP** filed, or both, verify the service name in the **Name** field.

The **Name** field displays the name of the service for which is this port reserved. You can rewrite the name if you are sure that this port is free to use and no server needs to communicate on this port.

8. In the **Name** field, add a name for the service including defined ports.
9.

Click on the Add Ports button.

To verify the settings, go to the **Firewall** page and find the service in the list of zone’s **Services**.

## 13.8. Disabling zones using the web console

This section describes how to disable a firewall zone in your firewall configuration using the web console.

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the RHEL web console with administrator privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Networking**.
3.

Click on the Edit rules and zones button.

If you do not see the Edit rules and zones button, log in to the web console with the administrator privileges.

4.

Click on the **Options** icon at the zone you want to remove.

5. Click **Delete**.

The zone is now disabled and the interface does not include opened services and ports which were configured in the zone.

# Chapter 14. Setting up system-wide cryptographic policies in the web console

You can set one of system-wide cryptographic policies and subpolicies directly in the RHEL web console interface. Besides the four predefined system-wide cryptographic policies, you can also apply the following combinations of policies and subpolicies through the graphical interface now:

`DEFAULT:SHA1` The `DEFAULT` policy with the `SHA-1` algorithm enabled. `LEGACY:AD-SUPPORT` The `LEGACY` policy with less secure settings that improve interoperability for Active Directory services. `FIPS:OSPP` The `FIPS` policy with further restrictions inspired by the Common Criteria for Information Technology Security Evaluation standard.

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing and enabling the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- You have `root` privileges or permissions to enter administrative commands with `sudo`.

**Procedure**

1. Log in to the web console. For more information, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2.

In the **Configuration** card of the **Overview** page, click your current policy value next to **Crypto policy**.

3.

In the **Change crypto policy** dialog window, click on the policy you want to start using on your system.

4. Click the Apply and reboot button.

**Verification**

- After the restart, log back in to web console, and check that the **Crypto policy** value corresponds to the one you selected. Alternatively, you can enter the `update-crypto-policies --show` command to display the current system-wide cryptographic policy in your terminal.

**Additional resources**

- For detailed information about each cryptographic policy, see the [System-wide cryptographic policies](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/using-the-system-wide-cryptographic-policies_security-hardening#system-wide-crypto-policies_using-the-system-wide-cryptographic-policies) section in the Security hardening document.

# Chapter 15. Applying a generated Ansible playbook

When troubleshooting issues with SELinux, the web console is able to generate a shell script or an Ansible playbook that you can then export and apply for more machines.

**Prerequisites**

-

The web console interface needs to be installed and accessible.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Click **SELinux**.
2.

Click "View the automation script" on the upper right side.

A window with the generated script opens. You can navigate between a shell script and an Ansible playbook generation options tab.

3. Click the Copy to clipboard button to select the script or playbook and apply it.

As a result, you have an automation script that you can apply to more machines.

**Additional resources**

- [Troubleshootng problems related to SELinux](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/using_selinux/troubleshooting-problems-related-to-selinux_using-selinux)
- [Deploying the same SELinux configuration on multiple systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/using_selinux/deploying-the-same-selinux-configuration-on-multiple-systems_using-selinux)
- For details about the `ansible-playbook` command, see the `ansible-playbook(1)` man page.

# Chapter 16. Managing partitions using the web console

Learn how to manage file systems on RHEL 9 using the web console.

For details about the available file systems, see the [Overview of available file systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/overview-of-available-file-systems_managing-file-systems).

## 16.1. Displaying partitions formatted with file systems in the web console

The **Storage** section in the web console displays all available file systems in the **Filesystems** table.

This section navigates you to get to the list of partitions formatted with file systems displayed in the web console.

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click on the **Storage** tab.

In the **Filesystems** table, you can see all available partitions formatted with file systems, its name, size and how much space is available on each partition.

## 16.2. Creating partitions in the web console

To create a new partition:

- Use an existing partition table
- Create a partition

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- An unformatted volume connected to the system visible in the **Other Devices** table of the **Storage** tab.

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click the **Storage** tab.
3. In the **Other Devices** table, click a volume in which you want to create the partition.
4. In the **Content** section, click the Create Partition button.
5. In the **Create partition** dialog box, select the size of the new partition.
6.

In the **Erase** drop down menu, select:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. Advantage of this option is speed of formatting.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole disk with zeros. This option is slower because the program has to go through the whole disk, but it is more secure. Use this option if the disk includes any data and you need to overwrite it.

7.

In the **Type** drop down menu, select a file system:

- **XFS** file system supports large logical volumes, switching physical drives online without outage, and growing an existing file system. Leave this file system selected if you do not have a different strong preference.
-

**ext4** file system supports:

- Logical volumes
- Switching physical drives online without outage
- Growing a file system
- Shrinking a file system

Additional option is to enable encryption of partition done by LUKS (Linux Unified Key Setup), which allows you to encrypt the volume with a passphrase.

8. In the **Name** field, enter the logical volume name.
9.

In the **Mounting** drop down menu, select **Custom**.

The **Default** option does not ensure that the file system will be mounted on the next boot.

10. In the **Mount Point** field, add the mount path.
11. Select **Mount at boot**.
12.

Click the Create Partition button.

Formatting can take several minutes depending on the volume size and which formatting options are selected.

After the formatting has completed successfully, you can see the details of the formatted logical volume on the **Filesystem** tab.

**Verification steps**

- To verify that the partition has been successfully added, switch to the **Storage** tab and check the **Filesystems** table.

## 16.3. Deleting partitions in the web console

The following procedure teaches you how to delete partitions in the web console interface.

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Unmount the partition’s file system.

For details about mounting and unmounting partitions, see [Mounting and unmounting file systems in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-partitions-using-the-web-console_system-management-using-the-rhel-9-web-console#mounting-and-unmounting-file-systems-in-the-web-console_managing-partitions-using-the-web-console)

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click on the **Storage** tab.
3. In the **Filesystems** table, select a volume in which you want to delete the partition.
4. In the **Content** section, click on the partition you want to delete.
5.

The partition rolls down and you can click on the Delete button.

The partition must not be mounted and used.

**Verification steps**

- To verify that the partition has been successfully removed, switch to the **Storage** tab and check the **Content** table.

## 16.4. Mounting and unmounting file systems in the web console

To be able to use partitions on RHEL systems, you need to mount a file system on the partition as a device.

Note

You also can unmount a file system and the RHEL system will stop using it. Unmounting the file system enables you to delete, remove, or re-format devices.

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- If you want to unmount a file system, ensure that the system does not use any file, service, or application stored in the partition.

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click on the **Storage** tab.
3. In the **Filesystems** table, select a volume in which you want to delete the partition.
4. In the **Content** section, click on the partition whose file system you want to mount or unmount.
5.

Click on the Mount or Unmount button.

At this point, the file system has been mounted or unmounted according to your action.

# Chapter 17. Managing NFS mounts in the web console

The RHEL 9 web console enables you to mount remote directories using the Network File System (NFS) protocol.

NFS makes it possible to reach and mount remote directories located on the network and work with the files as if the directory was located on your physical drive.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

- The `cockpit-storaged` package is installed on your system.
- NFS server name or IP address.
- Path to the directory on the remote server.

## 17.1. Connecting NFS mounts in the web console

Connect a remote directory to your file system using NFS.

**Prerequisites**

- NFS server name or IP address.
- Path to the directory on the remote server.

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Storage**.
3.

Click **+** in the **NFS mounts** section.

4. In the **New NFS Mount** dialog box, enter the server or IP address of the remote server.
5. In the **Path on Server** field, enter the path to the directory you want to mount.
6. In the **Local Mount Point** field, enter the path where you want to find the directory in your local system.
7. Select **Mount at boot**. This ensures that the directory will be reachable also after the restart of the local system.
8.

Optionally, select **Mount read only** if you do not want to change the content.

9. Click **Add**.

**Verification steps**

- Open the mounted directory and verify that the content is accessible.

To troubleshoot the connection, you can adjust it with the [Custom Mount Options](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-nfs-mounts-in-the-web-console_system-management-using-the-rhel-9-web-console#customizing-nfs-mount-options-in-the-web-console_managing-nfs-mounts-in-the-web-console).

## 17.2. Customizing NFS mount options in the web console

Edit an existing NFS mount and add custom mount options.

Custom mount options can help you to troubleshoot the connection or change parameters of the NFS mount such as changing timeout limits or configuring authentication.

**Prerequisites**

- NFS mount added.

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Storage**.
3. Click on the NFS mount you want to adjust.
4.

If the remote directory is mounted, click **Unmount**.

The directory must not be mounted during the custom mount options configuration. Otherwise the web console does not save the configuration and this will cause an error.

1. Click **Edit**.

1. In the **NFS Mount** dialog box, select **Custom mount option**.
2.

Enter mount options separated by a comma. For example:

- `nfsvers=4` — the NFS protocol version number
- `soft` — type of recovery after an NFS request times out
- `sec=krb5` — files on the NFS server can be secured by Kerberos authentication. Both the NFS client and server have to support Kerberos authentication.

For a complete list of the NFS mount options, enter `man nfs` in the command line.

1. Click **Apply**.
2. Click **Mount**.

**Verification steps**

- Open the mounted directory and verify that the content is accessible.

# Chapter 18. Managing Redundant Arrays of Independent Disks in the web console

Redundant Arrays of Independent Disks (RAID) represents a way how to arrange more disks into one storage. RAID protects data stored in the disks against disk failure.

RAID uses the following data distribution strategies:

- Mirroring — data are copied to two different locations. If one disk fails, you have a copy and your data is not lost.
- Striping — data are evenly distributed among disks.

Level of protection depends on the RAID level.

The RHEL web console supports the following RAID levels:

- RAID 0 (Stripe)
- RAID 1 (Mirror)
- RAID 4 (Dedicated parity)
- RAID 5 (Distributed parity)
- RAID 6 (Double Distributed Parity)
- RAID 10 (Stripe of Mirrors)

Before you can use disks in RAID, you need to:

- Create a RAID.
- Format it with file system.
- Mount the RAID to the server.

**Prerequisites**

- The RHEL 9 web console is installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.

## 18.1. Creating RAID in the web console

Configure RAID in the RHEL 9 web console.

**Prerequisites**

- Physical disks connected to the system. Each RAID level requires different amount of disks.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. Click the menu icon in the **Devices** table.
4. Click **Create RAID device**.
5. In the **Create RAID Device** dialog box, enter a name for a new RAID.
6. In the **RAID Level** drop-down list, select a level of RAID you want to use.
7.

In the **Chunk Size** drop-down list, leave the predefined value as it is.

The **Chunk Size** value specifies how large is each block for data writing. If the chunk size is 512 KiB, the system writes the first 512 KiB to the first disk, the second 512 KiB is written to the second disk, and the third chunk will be written to the third disk. If you have three disks in your RAID, the fourth 512 KiB will be written to the first disk again.

8. Select disks you want to use for RAID.
9. Click **Create**.

**Verification steps**

- Go to the **Storage** section and check that you can see the new RAID in the **RAID devices** box and format it.

You have the following options how to format and mount the new RAID in the web console:

[Formatting RAID](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-redundant-arrays-of-independent-disks-in-the-web-console_system-management-using-the-rhel-9-web-console#formatting-raid-in-the-web-console_managing-redundant-arrays-of-independent-disks-in-the-web-console)

[Creating partitions on partition table](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-redundant-arrays-of-independent-disks-in-the-web-console_system-management-using-the-rhel-9-web-console#creating-a-partition-table-on-raid-using-the-web-console_managing-redundant-arrays-of-independent-disks-in-the-web-console)

[Creating a volume group on top of RAID](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-redundant-arrays-of-independent-disks-in-the-web-console_system-management-using-the-rhel-9-web-console#creating-volume-group-on-top-of-raid-using-the-web-console_managing-redundant-arrays-of-independent-disks-in-the-web-console)

## 18.2. Formatting RAID in the web console

Format the new software RAID device created in the RHEL 9 web interface.

**Prerequisites**

- Physical disks are connected and visible by RHEL 9.
- RAID is created.
- Consider the file system which will be used for the RAID.
- Consider creating of a partitioning table.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. In the **RAID devices** box, choose the RAID you want to format by clicking on it.
4. In the RAID details screen, scroll down to the **Content** part.
5. Click to the newly created RAID.
6. Click the Format button.
7.

In the **Erase** drop-down list, select:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. Advantage of this option is speed of formatting.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole disk with zeros. This option is slower because the program has to go through the whole disk. Use this option if the RAID includes any data and you need to rewrite it.

8. In the **Type** drop-down list, select a XFS file system, if you do not have another strong preference.
9. Enter a name of the file system.
10.

In the **Mounting** drop down list, select **Custom**.

The **Default** option does not ensure that the file system will be mounted on the next boot.

11. In the **Mount Point** field, add the mount path.
12. Select **Mount at boot**.
13.

Click the Format button.

Formatting can take several minutes depending on the used formatting options and size of RAID.

After successful finish, you can see the details of the formatted RAID on the **Filesystem** tab.

14. To use the RAID, click **Mount**.

At this point, the system uses the mounted and formatted RAID.

## 18.3. Creating a partition table on RAID using the web console

Format RAID with the partition table on the new software RAID device created in the RHEL 9 interface.

RAID requires formatting as any other storage device. You have two options:

- Format the RAID device without partitions
- Create a partition table with partitions

**Prerequisites**

- Physical disks are connected and visible by .
- RAID is created.
- Consider the file system used for the RAID.
- Consider creating a partitioning table.

**Procedure**

1. Open the RHEL 9 console.
2. Click **Storage**.
3. In the **RAID devices** box, select the RAID you want to edit.
4. In the RAID details screen, scroll down to the **Content** part.
5. Click to the newly created RAID.
6. Click the Create partition table button.
7.

In the **Erase** drop-down list, select:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. Advantage of this option is speed of formatting.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole RAID with zeros. This option is slower because the program has to go through the whole RAID. Use this option if RAID includes any data and you need to rewrite it.

8.

In the **Partitioning** drop-down list, select:

- Compatible with modern system and hard disks > 2TB (GPT) — GUID Partition Table is a modern recommended partitioning system for large RAIDs with more than four partitions.
- Compatible with all systems and devices (MBR) — Master Boot Record works with disks up to 2 TB in size. MBR also support four primary partitions max.

9. Click **Format**.

At this point, the partitioning table has been created and you can create partitions.

For creating partitions, see [Creating partitions on RAID using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-redundant-arrays-of-independent-disks-in-the-web-console_system-management-using-the-rhel-9-web-console#creating-partitions-on-raid-using-the-web-console_managing-redundant-arrays-of-independent-disks-in-the-web-console).

## 18.4. Creating partitions on RAID using the web console

Create a partition in the existing partition table.

**Prerequisites**

- Partition table is created. For details, see [Creating a partition table on RAID using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-redundant-arrays-of-independent-disks-in-the-web-console_system-management-using-the-rhel-9-web-console#creating-a-partition-table-on-raid-using-the-web-console_managing-redundant-arrays-of-independent-disks-in-the-web-console)

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. In the **RAID devices** box, click to the RAID you want to edit.
4. In the RAID details screen, scroll down to the **Content** part.
5. Click to the newly created RAID.
6. Click **Create Partition**.
7. In the **Create partition** dialog box, set up the size of the first partition.
8.

In the **Erase** drop-down list, select:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. Advantage of this option is speed of formatting.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole RAID with zeros. This option is slower because the program have to go through the whole RAID. Use this option if RAID includes any data and you need to rewrite it.

9. In the **Type** drop-down list, select a XFS file system, if you do not have another strong preference.
10. Enter any name for the file system. Do not use spaces in the name.
11.

In the **Mounting** drop down list, select **Custom**.

The **Default** option does not ensure that the file system will be mounted on the next boot.

12. In the **Mount Point** field, add the mount path.
13. Select **Mount at boot**.
14. Click **Create partition**.

Formatting can take several minutes depending on used formatting options and the size of the RAID.

After a successful finish, you can continue with creating other partitions.

At this point, the system uses mounted and formatted RAID.

## 18.5. Creating a volume group on top of RAID using the web console

Build a volume group from software RAID.

**Prerequisites**

- RAID device, which is not formatted and mounted.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. Click the + button in the **Volume Groups** box.
4. In the **Create Volume Group** dialog box, enter a name for the new volume group.
5.

In the **Disks** list, select a RAID device.

If you do not see the RAID in the list, unmount the RAID from the system. The RAID device must not be used by the RHEL 9 system.

6. Click **Create**.

The new volume group has been created and you can continue with creating a logical volume.

# Chapter 19. Configuring LVM logical volumes using the web console

Red Hat Enterprise Linux 9 supports the LVM logical volume manager. When you install a Red Hat Enterprise Linux 9, it will be installed on LVM automatically created during the installation.

The screenshot shows the web console view of a clean installation of a RHEL 9 system with two logical volumes automatically created during the installation.

To find out more about logical volumes, follow the sections describing:

- What is logical volume manager and when to use it
- What are volume groups and how to create them
- What are logical volumes and how to create them
- How to format logical volumes
- How to resize logical volumes

**Prerequisites**

-

The RHEL 9 web console has been installed.

For instructions, see [Installing and enabling the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

- The `cockpit-storaged` package is installed on your system.
- Physical drives, RAID devices, or any other type of block device from which you can create the logical volume.

## 19.1. Logical Volume Manager in the web console

The RHEL 9 web console provides a graphical interface to create LVM volume groups and logical volumes.

Volume groups create a layer between physical and logical volumes. It makes you possible to add or remove physical volumes without influencing logical volume itself. Volume groups appear as one drive with capacity consisting of capacities of all physical drives included in the group.

You can join physical drives into volume groups in the web console.

Logical volumes act as a single physical drive and it is built on top of a volume group in your system.

Main advantages of logical volumes are:

- Better flexibility than the partitioning system used on your physical drive.
- Ability to connect more physical drives into one volume.
- Possibility of expanding (growing) or reducing (shrinking) capacity of the volume on-line, without restart.
- Ability to create snapshots.

**Additional resources**

- [Configuring and managing logical volumes](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_logical_volumes/index)

## 19.2. Creating volume groups in the web console

Create volume groups from one or more physical drives or other storage devices.

Logical volumes are created from volume groups. Each volume group can include multiple logical volumes.

For details, see [Managing LVM volume groups](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_logical_volumes/managing-lvm-volume-groups_configuring-and-managing-logical-volumes).

**Prerequisites**

- Physical drives or other types of storage devices from which you want to create volume groups.

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Storage.
3.

In the **Devices** section, select **Create LVM2 volume group** in the drop down menu.

4. In the **Name** field, enter a name of a group without spaces.
5.

Select the drives you want to combine to create the volume group.

It might happen that you cannot see devices as you expected. The RHEL web console displays only unused block devices. Used devices means, for example:

- Devices formatted with a file system
- Physical volumes in another volume group
-

Physical volumes being a member of another software RAID device

If you do not see the device, format it to be empty and unused.

6. Click Create.

The web console adds the volume group in the **Devices** section. After clicking the group, you can create logical volumes that are allocated from that volume group.

## 19.3. Creating logical volumes in the web console

Logical volumes act as physical drives. You can use the RHEL 9 web console to create LVM logical volumes in a volume group.

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- Volume group created. For details, see [Creating volume groups in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-8-web-console#creating-volume-groups-in-the-web-console_using-the-web-console-for-configuring-lvm-logical-volumes).

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Storage.
3. In the **Devices** section, click the volume group in which you want to create logical volumes.
4. In the **Logical volumes** section, click Create new Logical Volume.
5. In the **Name** field, enter a name for the new logical volume without spaces.
6.

In the Purpose drop down menu, select **Block device for filesystems**.

This configuration enables you to create a logical volume with the maximum volume size which is equal to the sum of the capacities of all drives included in the volume group.

7.

Define the size of the logical volume. Consider:

- How much space the system using this logical volume will need.
- How many logical volumes you want to create.

You do not have to use the whole space. If necessary, you can grow the logical volume later.

8. Click Create.

To verify the settings, click your logical volume and check the details.

At this stage, the logical volume has been created and you need to create and mount a file system with the formatting process.

## 19.4. Formatting logical volumes in the web console

Logical volumes act as physical drives. To use them, you must format them with a file system.

Warning

Formatting logical volumes erases all data on the volume.

The file system you select determines the configuration parameters you can use for logical volumes. For example, the XFS file system does not support shrinking volumes. For details, see [Resizing logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-9-web-console#resizing-logical-volumes-in-the-web-console_using-the-web-console-for-configuring-lvm-logical-volumes).

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- Logical volume created. For details, see [Creating logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-9-web-console#creating-logical-volumes-in-the-web-console_configuring-lvm-logical-volumes-using-the-web-console).
- You have root access privileges to the system.

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Storage.
3. In the **Devices** section, click the volume group in which the logical volume is placed.
4.

In the **Logical volumes** section, click Format.

5. In the **Name** field, enter a name for the file system.
6.

In the **Mount Point** field, add the mount path.

7.

In the Type drop-down menu, select a file system:

-

**XFS** file system supports large logical volumes, switching physical drives online without outage, and growing an existing file system. Leave this file system selected if you do not have a different strong preference.

XFS does not support reducing the size of a volume formatted with an XFS file system

-

**ext4** file system supports:

- Logical volumes
- Switching physical drives online without an outage
- Growing a file system
- Shrinking a file system

8.

Based on how you want to format the volume, select the **Overwrite** option:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. The advantage of this option is the short time required for the formatting process.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole disk with zeros. This option is slower because the program has to go through the whole disk. Use this option if the disk includes any data and you need to overwrite it.

9.

In the Encryption drop-down menu, select the type of encryption if you want to enable it on the logical volume.

You can select a version with either the LUKS1 (Linux Unified Key Setup) or LUKS2 encryption, which allows you to encrypt the volume with a passphrase.

10. In the At boot drop-down menu, select when you want the logical volume to mount after the system boots.
11. Select the required **Mount options**.
12.

Format the logical volume:

- If you want to format the volume and immediately mount it, click Format and mount.
-

If you want to format the volume without mounting it, click Format only.

Formatting can take several minutes depending on the volume size and which formatting options are selected.

**Verification**

1.

After the formatting completes successfully, you can see the details of the formatted logical volume on the **Filesystem** tab.

2. If you had selected the Format only option, click Mount to use the logical volume.

## 19.5. Resizing logical volumes in the web console

Learn how to extend or reduce logical volumes in the RHEL 9 web console.

Whether you can resize a logical volume depends on which file system you are using. Most file systems enable you to extend (grow) the volume online (without outage).

You can also reduce (shrink) the size of logical volumes, if the logical volume contains a file system which supports shrinking. It should be available, for example, in the ext3/ext4 file systems.

Warning

You cannot reduce volumes that contains GFS2 or XFS filesystem.

**Prerequisites**

- Existing logical volume containing a file system that supports resizing logical volumes.

**Procedure**

The following steps provide the procedure for growing a logical volume without taking the volume offline:

1. Log in to the RHEL web console.
2. Click Storage.
3. In the **Devices** section, click the volume group in which the logical volume is placed.
4. In the **Logical volumes** section, click the logical volume.
5.

On the Volume tab, click Grow.

6.

In the **Grow logical volume** dialog box, adjust volume size.

7. Click Grow.

LVM grows the logical volume without system outage.

## 19.6. Additional resources

- [Configuring and managing logical volumes](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_logical_volumes)

# Chapter 20. Configuring thin logical volumes using the web console

You can use thin-provisioned logical volumes to allocate more space for designated applications or servers than the actually available physical storage.

For details, see [Creating thin-provisioned snapshot volumes](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_logical_volumes/creating-and-managing-thin-provisioned-volumes_configuring-and-managing-logical-volumes).

The following sections describe:

- Creating pools for the thin-provisioned logical volumes.
- Creating thin logical volumes.
- Formatting thin logical volumes.
- Creating snapshots of thin logical volumes.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

- The `cockpit-storaged` package is installed on your system.
- Physical drives or other types of storage devices, which you want to use to create volume groups, are attached to your system.

## 20.1. Creating pools for thin logical volumes in the web console

Create a pool for thin-provisioned volumes.

**Prerequisites**

- [Volume group created](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-8-web-console#creating-volume-groups-in-the-web-console_configuring-lvm-logical-volumes-using-the-web-console).

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click **Storage**.
3. Click the volume group in which you want to create thin volumes.
4. Click **Create new Logical Volume**.
5. In the **Name** field, enter a name for the new pool of thin volumes without spaces.
6. In the **Purpose** drop down menu, select **Pool for thin-provisioned volumes**. This configuration enables you to create the thin volume.
7.

Define the size of the pool of thin volumes. Consider:

- How many thin volumes you will need in this pool?
- What is the expected size of each thin volume?

You do not have to use the whole space. If necessary, you can grow the pool later.

8.

Click **Create**.

The pool for thin volumes has been created and you can add thin volumes.

## 20.2. Creating thin logical volumes in the web console

Create a thin logical volume in the pool. The pool can include multiple thin volumes and each thin volume can be as large as the pool for thin volumes itself.

Important

Using thin volumes requires regular checkup of actual free physical space of the logical volume.

**Prerequisites**

-

Pool for thin volumes created.

For details, see [Creating pools for thin logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-thin-logical-volumes#creating-pools-for-thin-logical-volumes-in-the-web-console_configuring-thin-logical-volumes-using-the-web-console).

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click **Storage**.
3. Click the volume group in which you want to create thin volumes.
4. Click the desired pool.
5. Click **Create Thin Volume**.
6. In the **Create Thin Volume** dialog box, enter a name for the thin volume without spaces.
7. Define the size of the thin volume.
8. Click **Create**.

At this stage, the thin logical volume has been created and you need to format it.

## 20.3. Formatting logical volumes in the web console

Logical volumes act as physical drives. To use them, you must format them with a file system.

Warning

Formatting logical volumes erases all data on the volume.

The file system you select determines the configuration parameters you can use for logical volumes. For example, the XFS file system does not support shrinking volumes. For details, see [Resizing logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-9-web-console#resizing-logical-volumes-in-the-web-console_using-the-web-console-for-configuring-lvm-logical-volumes).

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- Logical volume created. For details, see [Creating logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-lvm-logical-volumes_system-management-using-the-rhel-9-web-console#creating-logical-volumes-in-the-web-console_configuring-lvm-logical-volumes-using-the-web-console).
- You have root access privileges to the system.

**Procedure**

1. Log in to the RHEL 9 web console.
2. Click Storage.
3. In the **Devices** section, click the volume group in which the logical volume is placed.
4.

In the **Logical volumes** section, click Format.

5. In the **Name** field, enter a name for the file system.
6.

In the **Mount Point** field, add the mount path.

7.

In the Type drop-down menu, select a file system:

-

**XFS** file system supports large logical volumes, switching physical drives online without outage, and growing an existing file system. Leave this file system selected if you do not have a different strong preference.

XFS does not support reducing the size of a volume formatted with an XFS file system

-

**ext4** file system supports:

- Logical volumes
- Switching physical drives online without an outage
- Growing a file system
- Shrinking a file system

8.

Based on how you want to format the volume, select the **Overwrite** option:

- **Don’t overwrite existing data** — the RHEL web console rewrites only the disk header. The advantage of this option is the short time required for the formatting process.
- **Overwrite existing data with zeros** — the RHEL web console rewrites the whole disk with zeros. This option is slower because the program has to go through the whole disk. Use this option if the disk includes any data and you need to overwrite it.

9.

In the Encryption drop-down menu, select the type of encryption if you want to enable it on the logical volume.

You can select a version with either the LUKS1 (Linux Unified Key Setup) or LUKS2 encryption, which allows you to encrypt the volume with a passphrase.

10. In the At boot drop-down menu, select when you want the logical volume to mount after the system boots.
11. Select the required **Mount options**.
12.

Format the logical volume:

- If you want to format the volume and immediately mount it, click Format and mount.
-

If you want to format the volume without mounting it, click Format only.

Formatting can take several minutes depending on the volume size and which formatting options are selected.

**Verification**

1.

After the formatting completes successfully, you can see the details of the formatted logical volume on the **Filesystem** tab.

2. If you had selected the Format only option, click Mount to use the logical volume.

## 20.4. Using the web console to create thin-provisioned snapshot volumes

You can create snapshots of thin logical volumes in the RHEL web console to backup changes recorded on the disk from the last snapshot.

**Prerequisites**

- The web console is installed and accessible. For more information, see [Installing and enabling the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.
- A thin-provisioned volume is created. For more information see [Configuring thin logical volumes using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-configuring-thin-logical-volumes).

**Procedure**

1. Log in to the RHEL web console. For more information, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. In the RHEL web console, click **Storage**.
3. In the **Devices** box, click the volume group that contains the required logical volume.
4. Find the volume in the **Logical volumes** table and click the menu button ⋮ on its line.
5.

Click **Create snapshot**.

6.

In the **Name** field, enter a snapshot name.

7. Click Create.
8.

Find the new snapshot in the **Logical volumes** table and click **Activate** to activate the volume.

# Chapter 21. Changing physical drives in volume groups using the web console

Change the drive in a volume group using the RHEL 9 web console.

The change of physical drives consists of the following procedures:

- Adding physical drives from logical volumes.
- Removing physical drives from logical volumes.

**Prerequisites**

-

The RHEL 9 web console has been installed.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

- The `cockpit-storaged` package is installed on your system.
- A new physical drive for replacing the old or broken one.
- The configuration expects that physical drives are organized in a volume group.

## 21.1. Adding physical drives to volume groups in the web console

The RHEL 9 web console enables you to add a new physical drive or other type of volume to the existing logical volume.

**Prerequisites**

- A volume group must be created.
- A new drive connected to the machine.

**Procedure**

1. Log in to the RHEL 9 console.
2. Click **Storage**.
3. In the **Volume Groups** box, click the volume group in which you want to add a physical volume.
4. In the **Physical Volumes** box, click the + button.
5. In the **Add Disks** dialog box, select the preferred drive and click **Add**.

As a result, the RHEL 9 web console adds the physical volume.

**Verification steps**

- Check the **Physical Volumes** for section, and the logical volume can immediately start to write on the drive.

## 21.2. Removing physical drives from volume groups in the web console

If a logical volume includes multiple physical drives, you can remove one of the physical drives online.

The system moves automatically all data from the drive to be removed to other drives during the removal process. Notice that it can take some time.

The web console also verifies, if there is enough space for removing the physical drive.

**Prerequisites**

- A volume group with more than one physical drive connected.

**Procedure**

The following steps describe how to remove a drive from the volume group without causing outage in the RHEL 9 web console.

1. Log in to the RHEL 9 web console.
2. Click **Storage**.
3. Click the volume group in which you have the logical volume.
4. In the **Physical Volumes** section, locate the preferred volume.
5.

Click the - button.

The RHEL 9 web console verifies whether the logical volume has enough free space for removing the disk. If not, you cannot remove the disk and it is necessary to add another disk first. For details, see [Adding physical drives to logical volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-changing-physical-drives-in-volume-groups_system-management-using-the-rhel-8-web-console#adding-physical-drives-to-volume-groups-in-the-web-console_changing-physical-drives-in-volume-groups-using-the-web-console).

As results, the RHEL 9 web console removes the physical volume from the created logical volume without causing an outage.

# Chapter 22. Managing Virtual Data Optimizer volumes using the web console

Configure the Virtual Data Optimizer (VDO) using the RHEL 9 web console.

You will learn how to:

- Create VDO volumes
- Format VDO volumes
- Extend VDO volumes

**Prerequisites**

- The RHEL 9 web console is installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.

## 22.1. VDO volumes in the web console

Red Hat Enterprise Linux 9 supports Virtual Data Optimizer (VDO).

VDO is a block virtualization technology that combines:

Compression For details, see [Enabling or disabling compression in VDO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/creating-a-deduplicated-and-compressed-logical-volume_deduplicating-and-compressing-logical-volumes-on-rhel#changing-the-compression-and-deduplication-settings-on-an-lvm-vdo-volume_creating-a-deduplicated-and-compressed-logical-volume). Deduplication For details, see [Enabling or disabling compression in VDO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/creating-a-deduplicated-and-compressed-logical-volume_deduplicating-and-compressing-logical-volumes-on-rhel#changing-the-compression-and-deduplication-settings-on-an-lvm-vdo-volume_creating-a-deduplicated-and-compressed-logical-volume). Thin provisioning For details, see [Creating and managing thin provisioned volumes (thin volumes)](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_logical_volumes/creating-and-managing-thin-provisioned-volumes_configuring-and-managing-logical-volumes).

Using these technologies, VDO:

- Saves storage space inline
- Compresses files
- Eliminates duplications
- Enables you to allocate more virtual space than how much the physical or logical storage provides
- Enables you to extend the virtual storage by growing

VDO can be created on top of many types of storage. In the RHEL 9 web console, you can configure VDO on top of:

-

LVM

Note

It is not possible to configure VDO on top of thinly-provisioned volumes.

- Physical volume
- Software RAID

For details about placement of VDO in the Storage Stack, see [System Requirements](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/lvm-vdo-requirements_deduplicating-and-compressing-logical-volumes-on-rhel#lvm-vdo-requirements_deduplicating-and-compressing-logical-volumes-on-rhel).

**Additional resources**

- For details about VDO, see [Deduplicating and compressing storage](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/index).

## 22.2. Creating VDO volumes in the web console

Create a VDO volume in the RHEL web console.

**Prerequisites**

- Physical drives, LVMs, or RAID from which you want to create VDO.

**Procedure**

1.

Log in to the RHEL 9 web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Click **Storage**.
3. Click the + button in the **VDO Devices** box.
4. In the **Name** field, enter a name of a VDO volume without spaces.
5. Select the drive that you want to use.
6.

In the **Logical Size** bar, set up the size of the VDO volume. You can extend it more than ten times, but consider for what purpose you are creating the VDO volume:

- For active VMs or container storage, use logical size that is ten times the physical size of the volume.
- For object storage, use logical size that is three times the physical size of the volume.

For details, see [Deploying VDO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/creating-a-deduplicated-and-compressed-logical-volume_deduplicating-and-compressing-logical-volumes-on-rhel#lvm-vdo-deployment-scenarios_creating-a-deduplicated-and-compressed-logical-volume).

7.

In the **Index Memory** bar, allocate memory for the VDO volume.

For details about VDO system requirements, see [System Requirements](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/lvm-vdo-requirements_deduplicating-and-compressing-logical-volumes-on-rhel#lvm-vdo-requirements_deduplicating-and-compressing-logical-volumes-on-rhel).

8.

Select the **Compression** option. This option can efficiently reduce various file formats.

For details, see [Enabling or disabling compression in VDO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/creating-a-deduplicated-and-compressed-logical-volume_deduplicating-and-compressing-logical-volumes-on-rhel#changing-the-compression-and-deduplication-settings-on-an-lvm-vdo-volume_creating-a-deduplicated-and-compressed-logical-volume).

9.

Select the **Deduplication** option.

This option reduces the consumption of storage resources by eliminating multiple copies of duplicate blocks. For details, see [Enabling or disabling compression in VDO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deduplicating_and_compressing_logical_volumes_on_rhel/creating-a-deduplicated-and-compressed-logical-volume_deduplicating-and-compressing-logical-volumes-on-rhel#changing-the-compression-and-deduplication-settings-on-an-lvm-vdo-volume_creating-a-deduplicated-and-compressed-logical-volume).

10. [Optional] If you want to use the VDO volume with applications that need a 512 bytes block size, select **Use 512 Byte emulation**. This reduces the performance of the VDO volume, but should be very rarely needed. If in doubt, leave it off.
11. Click **Create**.

**Verification steps**

- Check that you can see the new VDO volume in the **Storage** section. Then you can format it with a file system.

## 22.3. Formatting VDO volumes in the web console

VDO volumes act as physical drives. To use them, you need to format them with a file system.

Warning

Formatting VDO will erase all data on the volume.

The following steps describe the procedure to format VDO volumes.

**Prerequisites**

- A VDO volume is created. For details, see [Creating VDO volumes in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/using-the-web-console-for-managing-virtual-data-optimizer-volumes_system-management-using-the-rhel-8-web-console#creating-virtual-data-optimizer-in-the-web-console_managing-virtual-data-optimizer-volumes-using-the-web-console).

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Storage**.
3. Click the VDO volume.
4. Click on the **Unrecognized Data** tab.
5. Click **Format**.
6.

In the **Erase** drop down menu, select:

Don’t overwrite existing data The RHEL web console rewrites only the disk header. The advantage of this option is the speed of formatting. Overwrite existing data with zeros The RHEL web console rewrites the whole disk with zeros. This option is slower because the program has to go through the whole disk. Use this option if the disk includes any data and you need to rewrite them.
7.

In the **Type** drop down menu, select a filesystem:

-

The **XFS** file system supports large logical volumes, switching physical drives online without outage, and growing. Leave this file system selected if you do not have a different strong preference.

XFS does not support shrinking volumes. Therefore, you will not be able to reduce volume formatted with XFS.

- The **ext4** file system supports logical volumes, switching physical drives online without outage, growing, and shrinking.

You can also select a version with the LUKS (Linux Unified Key Setup) encryption, which allows you to encrypt the volume with a passphrase.

8. In the **Name** field, enter the logical volume name.
9.

In the **Mounting** drop down menu, select **Custom**.

The **Default** option does not ensure that the file system will be mounted on the next boot.

10. In the **Mount Point** field, add the mount path.
11. Select **Mount at boot**.
12.

Click **Format**.

Formatting can take several minutes depending on the used formatting options and the volume size.

After a successful finish, you can see the details of the formatted VDO volume on the **Filesystem** tab.

13. To use the VDO volume, click **Mount**.

At this point, the system uses the mounted and formatted VDO volume.

## 22.4. Extending VDO volumes in the web console

Extend VDO volumes in the RHEL 9 web console.

**Prerequisites**

- The `cockpit-storaged` package is installed on your system.
- The VDO volume created.

**Procedure**

1.

Log in to the RHEL 9 web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Click **Storage**.
3. Click your VDO volume in the **VDO Devices** box.
4. In the VDO volume details, click the Grow button.
5. In the **Grow logical size of VDO** dialog box, extend the logical size of the VDO volume.

1. Click **Grow**.

**Verification steps**

- Check the VDO volume details for the new size to verify that your changes have been successful.

# Chapter 23. Setting up Stratis file systems using the web console

Stratis runs as a service to manage pools of physical storage devices, simplifying local storage management with ease of use while helping you set up and manage complex storage configurations.

## 23.1. Creating an unencrypted Stratis pool using the web console

You can use the web console to create an unencrypted Stratis pool from one or more block devices.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- The block devices on which you are creating a Stratis pool are not in use and are not mounted.
- Each block device on which you are creating a Stratis pool is at least 1 GB.

Note

You cannot encrypt an unencrypted Stratis pool after it is created.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

Click the menu icon in the **Devices** table.

4. Click **Create Stratis pool**.
5.

In the **Create Stratis pool** dialog box, enter a name for the Stratis pool.

6. Select the **Block devices** from which you want to create the Stratis pool.
7. **Optional:** If you want to specify the maximum size for each file system that is created in pool, select **Manage filesystem sizes**.
8. Click Create.

**Verification**

- Go to the **Storage** section and verify that you can see the new Stratis pool in the **Devices** table.

## 23.2. Creating an encrypted Stratis pool using the web console

To secure your data, you can use the web console to create an encrypted Stratis pool from one or more block devices.

When creating an encrypted Stratis pool from one or more block devices, note the following:

- Each block device is encrypted using the cryptsetup library and implements the LUKS2 format.
- Each Stratis pool can either have a unique key or share the same key with other pools. These keys are stored in the kernel keyring.
- The block devices that comprise a Stratis pool must be either all encrypted or all unencrypted. It is not possible to have both encrypted and unencrypted block devices in the same Stratis pool.
- Block devices added to the data tier of an encrypted Stratis pool are automatically encrypted.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis v2.1.0 or later is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- The block devices on which you are creating a Stratis pool are not in use and are not mounted.
- Each block device on which you are creating a Stratis pool is at least 1 GB.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

Click the menu icon in the **Devices** table.

4. Click **Create Stratis pool**.
5.

In the **Create Stratis pool** dialog box, enter a name for the Stratis pool.

6. Select the **Block devices** from which you want to create the Stratis pool.
7.

Select the type of encryption, you can use a passphrase, a Tang keyserver, or both:

-

Passphrase:

1. Enter a passphrase.
2. Confirm the passphrase

-

Tang keyserver:

1. Enter the keyserver address. For more information, see [Deploying a Tang server with SELinux in enforcing mode](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/configuring-automated-unlocking-of-encrypted-volumes-using-policy-based-decryption_security-hardening#deploying-a-tang-server-with-selinux-in-enforcing-mode_configuring-automated-unlocking-of-encrypted-volumes-using-policy-based-decryption).

8. **Optional:** If you want to specify the maximum size for each file system that is created in pool, select **Manage filesystem sizes**.
9. Click Create.

**Verification**

- Go to the **Storage** section and verify that you can see the new Stratis pool in the **Devices** table.

## 23.3. Viewing a Stratis pool using the web console

You can use the web console to view an existing Stratis pool and the file systems it contains.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- You have an existing Stratis pool. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

In the **Devices** table, click the Stratis pool you want to view.

The Stratis pool page displays all the information about the pool and the file systems that you created in the pool.

## 23.4. Creating a file system on a Stratis pool using the web console

You can use the web console to create a file system on an existing Stratis pool.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- A Stratis pool is created. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

In the **Devices** table, click the Stratis pool on which you want to create a file system.

4. In the **Filesystems** tab, click Create new filesystem.
5.

In the **Create filesystem** dialog box, enter a **Name** for the file system.

6. Enter the **Mount point** for the file system.
7. Select the **Mount option**.
8. In the **At boot** drop down menu, select when to mount your file system.
9.

Create the file system:

- If you want to create and mount the file system, click Create and mount.
- If you want to only create the file system, click Create only.

**Verification**

-

The new file system should be visible in the **Filesystems** tab.

## 23.5. Deleting a file system from a Stratis pool using the web console

You can use the web console to delete a file system from an existing Stratis pool.

Note

Deleting a Stratis pool file system erases all the data it contains.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- You have an existing Stratis pool. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.
- You have created a file system on the Stratis pool. See Creating a file system on a Stratis pool.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

In the **Devices** table, click the Stratis pool from which you want to delete a file system.

4. In the **Filesystems** tab, click the menu button ⋮ next to the file system you want to delete.
5.

In the drop down menu, click delete.

6. In the **Confirm deletion** dialog box, click Delete.

## 23.6. Renaming a Stratis pool using the web console

You can use the web console to rename an existing Stratis pool.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- A Stratis pool is created. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. In the **Devices** table, click the Stratis pool you want to rename.
4.

On the Stratis pool page, click Rename.

5. In the **Rename Stratis pool** dialog box, enter a new name.
6. Click Rename.

## 23.7. Adding a block device to a Stratis pool using the web console

You can use the web console to add a block device to an existing Stratis pool. You can also add caches as a block device.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- A Stratis pool is created. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.
- The block devices on which you are creating a Stratis pool are not in use and are not mounted.
- Each block device on which you are creating a Stratis pool is at least 1 GB.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3.

In the **Devices** table, click the Stratis pool to which you want to add a block device.

4. In the **Block devices** tab, click the plus sign, +.
5.

In the **Add block devices** dialog box, select the **Tier**, whether you want to add a block device as data or cache.

6. **Optional:** If you are adding the block device to a Stratis pool that is encrypted with a passphrase, then you must enter the passphrase.
7. Under **Block devices**, select the devices you want to add to the pool.
8. Click Add.

## 23.8. Deleting a Stratis pool using the web console

You can use the web console to delete an existing Stratis pool.

Note

Deleting a Stratis pool erases all the data it contains.

**Prerequisites**

- The RHEL 9 web console is installed and enabled. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Stratis is installed.

The web console detects and installs Stratis by default. However, for manually installing Stratis, see [Installing Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_file_systems/index#installing-stratis_setting-up-stratis-file-systems).

- The `stratisd` service is running.
- You have an existing Stratis pool. See Creating an unencrypted Stratis pool or Creating an encrypted Stratis pool.

**Procedure**

1. Open the RHEL 9 web console.
2. Click **Storage**.
3. In the **Devices** table, click the Stratis pool you want to delete.
4.

On the Stratis pool page, click Delete.

5. In the **Permanently delete pool** dialog box, click Delete.

# Chapter 24. Locking data with LUKS password in the RHEL web console

In the web console’s **Storage** tab, you can now create, lock, unlock, resize, and otherwise configure encrypted devices using the LUKS (Linux Unified Key Setup) version 2 format.

This new version of LUKS offers:

- More flexible unlocking policies
- Stronger cryptography
- Better compatibility with future changes

**Prerequisites**

- The RHEL 9 web console has been installed. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.

## 24.1. LUKS disk encryption

Linux Unified Key Setup-on-disk-format (LUKS) provides a set of tools that simplifies managing the encrypted devices. With LUKS, you can encrypt block devices and enable multiple user keys to decrypt a master key. For bulk encryption of the partition, use this master key.

Red Hat Enterprise Linux uses LUKS to perform block device encryption. By default, the option to encrypt the block device is unchecked during the installation. If you select the option to encrypt your disk, the system prompts you for a passphrase every time you boot the computer. This passphrase unlocks the bulk encryption key that decrypts your partition. If you want to modify the default partition table, you can select the partitions that you want to encrypt. This is set in the partition table settings.

**Ciphers**

The default cipher used for LUKS is `aes-xts-plain64`. The default key size for LUKS is 512 bits. The default key size for LUKS with **Anaconda** XTS mode is 512 bits. The following are the available ciphers:

- Advanced Encryption Standard (AES)
- Twofish
- Serpent

**Operations performed by LUKS**

- LUKS encrypts entire block devices and is therefore well-suited for protecting contents of mobile devices such as removable storage media or laptop disk drives.
- The underlying contents of the encrypted block device are arbitrary, which makes it useful for encrypting swap devices. This can also be useful with certain databases that use specially formatted block devices for data storage.
- LUKS uses the existing device mapper kernel subsystem.
- LUKS provides passphrase strengthening, which protects against dictionary attacks.
- LUKS devices contain multiple key slots, which means you can add backup keys or passphrases.

Important

LUKS is not recommended for the following scenarios:

- Disk-encryption solutions such as LUKS protect the data only when your system is off. After the system is on and LUKS has decrypted the disk, the files on that disk are available to anyone who have access to them.
- Scenarios that require multiple users to have distinct access keys to the same device. The LUKS1 format provides eight key slots and LUKS2 provides up to 32 key slots.
- Applications that require file-level encryption.

**Additional resources**

- [LUKS Project Home Page](https://gitlab.com/cryptsetup/cryptsetup/blob/master/README.md)
- [LUKS On-Disk Format Specification](https://gitlab.com/cryptsetup/LUKS2-docs/blob/master/luks2_doc_wip.pdf)
- [FIPS 197: Advanced Encryption Standard (AES)](https://doi.org/10.6028/NIST.FIPS.197-upd1)

## 24.2. Configuring the LUKS passphrase in the web console

If you want to add encryption to an existing logical volume on your system, you can only do so through formatting the volume.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.
- Available existing logical volume without encryption.

**Procedure**

1.

Log in to the RHEL 9 web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. Click **Storage**.
3. Select the storage device you want to format.
4. Click the menu icon and select **Format** option.
5. Select the **Encrypt data** box to activate encryption on your storage device.
6. Set and confirm your new passphrase.
7. [Optional] Modify further encryption options.
8. Finalize formatting settings.
9. Click **Format**.

## 24.3. Changing the LUKS passphrase in the web console

Change a LUKS passphrase on an encrypted disk or partition in the web console.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).
- The `cockpit-storaged` package is installed on your system.

**Procedure**

1. Log in to the web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Storage**
3. In the Drives table, select the disk with encrypted data.
4. In **Content**, select the encrypted partition.
5. Click **Encryption**.
6. In the **Keys** table, click the pen icon.
7.

In the **Change passphrase** dialog window:

1. Enter your current passphrase.
2. Enter your new passphrase.
3. Confirm your new passphrase.

8. Click **Save**

# Chapter 25. Managing software updates in the web console

Lear how to manage software updates in the RHEL 9 web console and ways to automate them.

The Software Updates module in the web console is based on the `dnf` utility. For more information about updating software with `dnf`, see the [Updating packages](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_software_with_the_dnf_tool/assembly_updating-rhel-9-content_managing-software-with-the-dnf-tool#proc_updating-packages-with-yum_assembly_updating-rhel-9-content) section.

## 25.1. Managing manual software updates in the web console

This section describes how to manually update your software using the web console.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1.

Log in to the RHEL 9 web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2.

Click **Software Updates**.

The list of available updates refreshes automatically if the last check happened more than 24 hours ago. To trigger a refresh, click the Check for Updates button.

3.

Apply updates. You can watch the update log while the update is running.

1. To install all available updates, click the Install all updates button.
2. If you have security updates available, you can install them separately by clicking the Install Security Updates button.
3. If you have kpatch updates available, you can install them separately by clicking the Install kpatch updates button.

4.

Optional: You can turn on the **Reboot after completion** switch for an automatic restart of your system.

If you perform this step, you can skip the remaining steps of this procedure.

5.

After the system applies updates, you get a recommendation to restart your system.

We recommend this especially if the update included a new kernel or system services that you do not want to restart individually.

6.

Click **Ignore** to cancel the restart, or **Restart Now** to proceed with restarting your system.

After the system restart, log in to the web console and go to the **Software Updates** page to verify that the update has been successful.

## 25.2. Managing automatic software updates in the web console

In the web console, you can choose to apply all updates, or security updates and also manage periodicity and time of your automatic updates.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Software Updates**.
3. In the **Settings** table, click the Edit button.
4. Pick one of the types of automatic updates. You can select from **Security updates only**, or **All updates**.
5. To modify the day of the automatic update, click on the **every day** drop-down menu and select a specific day.
6. To modify the time of the automatic update, click into the **6:00** field and select or type a specific time.
7. If you want to disable automatic software updates, select the **No updates** type.

## 25.3. Managing on-demand restarting after applying software updates in the web console

The intelligent restarting feature informs the users whether it is necessary to reboot the whole system after you apply a software update or if it is sufficient to only restart certain services.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the RHEL 9 web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-8-web-console).
2. Click **Software Updates**.
3. Apply an update of your system.
4. After a successful update, click **Reboot system…​**, **Restart services…​**, or **Ignore**
5.

If you decide to ignore, you can return to the restart or reboot menu by doing one of the following:

1.

Rebooting:

1. Click the Reboot system button in the **Status** field of the **Software Updates** page.
2. (Optional) Write a message to the logged in users.
3. Select a delay from the **Delay** drop down menu.
4. Click **Reboot**.

2.

Restarting services:

1.

Click the Restart services…​ button in the **Status** field of the **Software Updates** page.

You will see a list of all the services that require a restart.

2.

Click **Restart services**.

Depending on your choice, the system will reboot or your services will restart.

## 25.4. Applying patches with kernel live patching in the web console

The web console allows users to apply kernel security patches without forcing reboots by using the `kpatch` framework. The following procedure shows how to set up the preferred type of patching.

**Prerequisites**

- The web console must be installed and accessible. For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the web console with administrative privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2. Click **Software Updates**.
3.

Check the status of your kernel patching settings.

1.

If the patching is not installed, click Install.

2.

To enable kernel patching, click Enable.

3. Check the check box for applying kernel patches.
4.

Select whether you want to apply patches for current and future kernels, or for the current kernel only. If you choose to subscribe to applying patches for future kernels, the system will apply patches also for the upcoming kernel releases.

5. Click Apply.

**Verification**

-

Check that the kernel patching is now **Enabled** in the **Settings** table of the **Software updates** section.

**Additional resources**

- [Applying patches with kernel live patching](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_monitoring_and_updating_the_kernel/applying-patches-with-kernel-live-patching_managing-monitoring-and-updating-the-kernel)

# Chapter 26. Managing subscriptions in the web console

Manage your subscription for Red Hat Enterprise Linux 9 from the web console.

To get a subscription for your Red Hat Enterprise Linux, you need to have an account in the [Red Hat Customer Portal](https://access.redhat.com) or an activation key.

This chapter covers:

- Subscription management in the RHEL 9 web console.
- Registering subscriptions for your system in the web console with the Red Hat user name and password.
- Registering subscriptions with the activation key.

**Prerequisites**

- Purchased subscriptions.
- The system subjected to subscription has to be connected to the internet because the web console needs to communicate with the Red Hat Customer Portal.

## 26.1. Subscription management in the web console

The RHEL 9 web console provides an interface for using Red Hat Subscription Manager installed on your local system.

The Subscription Manager connects to the Red Hat Customer Portal and verifies all available:

- Active subscriptions
- Expired subscriptions
- Renewed subscriptions

If you want to renew the subscription or get a different one in Red Hat Customer Portal, you do not have to update the Subscription Manager data manually. The Subscription Manager synchronizes data with Red Hat Customer Portal automatically.

## 26.2. Registering subscriptions with credentials in the web console

Use the following steps to register a newly installed Red Hat Enterprise Linux with account credentials using the RHEL web console.

**Prerequisites**

-

A valid user account on the Red Hat Customer Portal.

See the [Create a Red Hat Login](https://www.redhat.com/wapps/ugc/register.html) page.

- Active subscription for your RHEL system.

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2.

In the **Health** filed in the **Overview** page, click the **Not registered** warning, or click **Subscriptions** in the main menu to move to page with your subscription information.

.

3.

In the **Overview** filed, click **Register**.

4.

In the **Register system** dialog box, select that you want to register using your account credentials.

5. Enter your username.
6. Enter your password.
7.

Optionally, enter your organization’s name or ID.

If your account belongs to more than one organization on the Red Hat Customer Portal, you have to add the organization name or organization ID. To get the org ID, go to your Red Hat contact point.

- If you do not want to connect your system to Red Hat Insights, clear the **Insights** check box.

8. Click the Register button.

At this point, your Red Hat Enterprise Linux Enterprise Linux system has been successfully registered.

## 26.3. Registering subscriptions with activation keys in the web console

Use the following steps to register a newly installed Red Hat Enterprise Linux with an activation key using the RHEL web console.

**Prerequisites**

- If you do not have a user account in the portal, your vendor provides you with the activation key.

**Procedure**

1. Log in to the RHEL web console. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
2.

In the **Health** filed in the **Overview** page, click the **Not registered** warning, or click **Subscriptions** in the main menu to move to page with your subscription information.

.

3.

In the **Overview** filed, click **Register**.

4.

In the **Register system** dialog box, select that you want to register using an activation key.

5. Enter your key or keys.
6.

Enter your organization’s name or ID.

To get the organization ID, go to your Red Hat contact point.

- If you do not want to connect your system to Red Hat Insights, clear the **Insights** check box.

7. Click the Register button.

At this point, your Red Hat Enterprise Linux system has been successfully registered.

# Chapter 27. Configuring kdump in the web console

You can setup and test the `kdump` configuration by using the RHEL 9 web console. The web console is part of a default installation of RHEL 9 and enables or disables the `kdump` service at boot time. Further, the web console enables you to configure the reserved memory for `kdump`; or to select the *vmcore* saving location in an uncompressed or compressed format.

## 27.1. Configuring kdump memory usage and target location in web console

You can configure the memory reserve for the `kdump` kernel and also specify the target location to capture the `vmcore` dump file with the RHEL web console interface.

**Procedure**

1. In the web console, open the **Kernel Dump** tab and start the `kdump` service by setting the **Kernel crash dump** switch to on.
2. Configure the `kdump` memory usage in the command line.
3.

In the **Kernel Dump** tab, go to **Crash dump location** and click the link with the path to the dump location.

4.

Specify the target directory for saving the `vmcore` dump file:

-

For a local filesystem, select **Local Filesystem** from the drop-down menu.

-

For a remote system by using the SSH protocol, select **Remote over SSH** from the drop-down menu and specify the following fields:

- In the **Server** field, enter the remote server address
- In the **ssh key** field, enter the ssh key location
- In the **Directory** field, enter the target directory

-

For a remote system by using the NFS protocol, select **Remote over NFS** from the drop-down menu and specify the following fields:

- In the **Server** field, enter the remote server address
- In the **Export** field, enter the location of the shared folder of an NFS server
-

In the **Directory** field, enter the target directory

Note

You can reduce the size of the `vmcore` file by selecting the **Compression** check box.

**Verification**

1.

Click the **Test configuration**.

2.

Click **Crash system** under **Test kdump settings**.

Warning

When you initiate the system crash, the kernel’s operation stops and results in a system crash with data loss.

**Additional resources**

- [Supported kdump targets](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_monitoring_and_updating_the_kernel/supported-kdump-configurations-and-targets_managing-monitoring-and-updating-the-kernel#supported-kdump-targets_supported-kdump-configurations-and-targets)
- [Using secure communications between two systems with OpenSSH](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/assembly_using-secure-communications-between-two-systems-with-openssh_configuring-basic-system-settings)
- [Getting started using the RHEL web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console)

# Chapter 28. Managing virtual machines in the web console

To manage virtual machines in a graphical interface on a RHEL 9 host, you can use the `Virtual Machines` pane in the RHEL 9 web console.

## 28.1. Overview of virtual machine management using the web console

The RHEL 9 web console is a web-based interface for system administration. As one of its features, the web console provides a graphical view of virtual machines (VMs) on the host system, and makes it possible to create, access, and configure these VMs.

Note that to use the web console to manage your VMs on RHEL 9, you must first install [a web console plug-in](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/managing-virtual-machines-in-the-web-console_configuring-and-managing-virtualization#setting-up-the-rhel-web-console-to-manage-vms_managing-virtual-machines-in-the-web-console) for virtualization.

**Next steps**

- For instructions on enabling VMs management in your web console, see [Setting up the web console to manage virtual machines](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-virtual-machines-in-the-web-console_system-management-using-the-rhel-9-web-console#setting-up-the-rhel-web-console-to-manage-vms_managing-virtual-machines-in-the-web-console).
- For a comprehensive list of VM management actions that the web console provides, see [Virtual machine management features available in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-virtual-machines-in-the-web-console_system-management-using-the-rhel-9-web-console#virtual-machine-management-features-available-in-the-web-console_managing-virtual-machines-in-the-web-console).

## 28.2. Setting up the web console to manage virtual machines

Before using the RHEL 9 web console to manage virtual machines (VMs), you must install the web console virtual machine plug-in on the host.

**Prerequisites**

-

Ensure that the web console is installed and enabled on your machine.

```
# **systemctl status cockpit.socket**
cockpit.socket - Cockpit Web Service Socket
Loaded: loaded (/usr/lib/systemd/system/cockpit.socket
[...]
```

If this command returns `Unit cockpit.socket could not be found`, follow the [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console) document to enable the web console.

**Procedure**

-

Install the `cockpit-machines` plug-in.

```
# **dnf install cockpit-machines**
```

**Verification**

1. Access the web console, for example by entering the `https://localhost:9090` address in your browser.
2. Log in.
3.

If the installation was successful, Virtual Machines appears in the web console side menu.

**Additional resources**

- [Managing systems using the RHEL 9 web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/index)

## 28.3. Renaming virtual machines using the web console

After create a virtual machine (VM), you might wish to rename the VM to avoid conflicts or assign a new unique name based on your use case. You can use the RHEL web console to rename the VM.

**Prerequisites**

- The web console VM plug-in [is installed on your system](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-virtual-machines-in-the-web-console_system-management-using-the-rhel-9-web-console#setting-up-the-rhel-web-console-to-manage-vms_managing-virtual-machines-in-the-web-console).
- Ensure that the VM is shut down.

**Procedure**

1.

In the Virtual Machines interface, click the Menu button ⋮ of the VM that you want to rename.

A drop down menu appears with controls for various VM operations.

2.

Click Rename.

The Rename a VM dialog appears.

3. In the **New name** field, enter a name for the VM.
4. Click Rename.

**Verification**

- The new VM name should appear in the Virtual Machines interface.

## 28.4. Virtual machine management features available in the web console

Using the RHEL 9 web console, you can perform the following actions to manage the virtual machines (VMs) on your system.

**Table 28.1. VM tasks that can be performed in the RHEL 9 web console**

| Task | For details, see:
|

Create a VM and install it with a guest operating system

|

[Creating virtual machines and installing guest operating systems using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/assembly_creating-virtual-machines_configuring-and-managing-virtualization#creating-vms-and-installing-an-os-using-the-rhel-web-console_assembly_creating-virtual-machines)

|

Delete a VM.

|

[Deleting virtual machines using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/assembly_deleting-virtual-machines_configuring-and-managing-virtualization#deleting-vms-using-the-rhel-web-console_assembly_deleting-virtual-machines).

|

Start, shut down, and restart the VM

|

[Starting virtual machines using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/assembly_starting-virtual-machines_configuring-and-managing-virtualization#powering-up-vms-using-the-rhel-web-console_assembly_starting-virtual-machines) and [Shutting down and restarting virtual machines using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/assembly_shutting-down-virtual-machines_configuring-and-managing-virtualization#powering-down-and-restarting-vms-using-the-rhel-web-console_assembly_shutting-down-virtual-machines)

|

Connect to and interact with a VM using a variety of consoles

|

[Interacting with virtual machines using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/assembly_connecting-to-virtual-machines_configuring-and-managing-virtualization#viewing-vm-consoles-using-the-rhel-web-console_assembly_connecting-to-virtual-machines)

|

View a variety of information about the VM

|

[Viewing virtual machine information using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/viewing-information-about-virtual-machines_configuring-and-managing-virtualization#viewing-vm-information-using-the-rhel-web-console_viewing-information-about-virtual-machines)

|

Adjust the host memory allocated to a VM

|

[Adding and removing virtual machine memory using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/optimizing-virtual-machine-performance-in-rhel_configuring-and-managing-virtualization#adding-and-removing-virtual-machine-ram-using-the-web-console_configuring-virtual-machine-ram)

|

Manage network connections for the VM

|

[Using the web console for managing virtual machine network interfaces](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/configuring-virtual-machine-network-connections_configuring-and-managing-virtualization#managing-virtual-machine-network-interfaces-using-the-web-console_configuring-virtual-machine-network-connections)

|

Manage the VM storage available on the host and attach virtual disks to the VM

|

[Managing storage for virtual machines](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/managing-storage-for-virtual-machines_configuring-and-managing-virtualization#managing-storage-for-virtual-machines_configuring-and-managing-virtualization)

|

Configure the virtual CPU settings of the VM

|

[Managing virtual CPUs using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/optimizing-virtual-machine-performance-in-rhel_configuring-and-managing-virtualization#managing-virtual-cpus-using-the-web-console_optimizing-virtual-machine-cpu-performance)

|

Live migrate a VM

|

[Live migrating a virtual machine using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/migrating-virtual-machines_configuring-and-managing-virtualization#proc_live-migrating-a-virtual-machine-using-the-web-console_migrating-virtual-machines)

|

Rename a VM

|

[Renaming virtual machines using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-virtual-machines-in-the-web-console_system-management-using-the-rhel-9-web-console#proc_renaming-virtual-machines-using-the-web-console_managing-virtual-machines-in-the-web-console)

|

Share files between the host and the VM

|

[Sharing files between the host and its virtual machines](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/sharing-files-between-the-host-and-its-virtual-machines_configuring-and-managing-virtualization)

|

Manage host devices

|

[Managing virtual devices using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/managing-virtual-devices_configuring-and-managing-virtualization#assembly_managing-virtual-devices-using-the-web-console_managing-virtual-devices)

|

Manage virtual optical drives

|

[Managing virtual optical drives](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/managing-virtual-devices_configuring-and-managing-virtualization#managing-virtual-optical-drives_managing-virtual-devices)

|

Attach watchdog device

|

[Attaching a watchdog device to a virtual machine using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/managing-virtual-devices_configuring-and-managing-virtualization#Attaching-a-watchdog-device-to-a-virtual-machine-using-the-web-console_managing-virtual-devices)

# Chapter 29. Managing remote systems in the web console

Connect to the remote systems and manage them in the RHEL 9 web console.

The following chapter describes:

- The optimal topology of connected systems.
- How to add and remove remote systems.
- When, why, and how to use SSH keys for remote system authentication.
- How to configure a web console client to allow a user authenticated with a smart card to `SSH` to a remote host and access services on it.

**Prerequisites**

- Opened the SSH service on remote systems.

## 29.1. Remote system manager in the web console

Using the RHEL 9 web console to manage remote systems in the network requires considering the topology of connected servers.

For optimal security, Red Hat recommends the following connection setup:

- Use one system with the web console as a bastion host. The bastion host is a system with opened HTTPS port.
- All other systems communicate through SSH.

With the web interface running on the bastion host, you can reach all other systems through the SSH protocol using port 22 in the default configuration.

## 29.2. Adding remote hosts to the web console

This section helps you to connect other systems with a user name and password.

**Prerequisites**

- You need to be logged into the web console with administration privileges. For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1.

In the RHEL 9 web console, click on your `username@hostname` in the top left corner of the **Overview** page.

2.

In the drop down menu, click the Add new host button.

3. In the **Add new host** dialog box, specify the host you want to add.
4.

(Optional) Add the user name for the account to which you want to connect.

You can use any user account of the remote system. However, if you use credentials of a user account without administration privileges, you will not be able to perform administration tasks.

If you use the same credentials as for your local system, the web console will authenticate remote systems automatically every time you log in. However, using the same credentials on more machines could be a potential security risk.

5. (Optional) Click the **Color** field to change the color of the system.
6.

Click **Add**.

The new host will appear in the list of hosts in the `username@hostname` drop down menu.

Note

The web console does not save passwords used to log in to remote systems which means that you have to log in again after each system restart. Next time you log in, click the Log in button placed on the main screen of the disconnected remote system to open the login dialog.

## 29.3. Removing remote hosts from the web console

This section guides you on removing other systems from the web console.

**Prerequisites**

-

Remote systems added.

For details, see [Adding remote hosts to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/managing-remote-systems-in-the-web-console_system-management-using-the-rhel-9-web-console#adding-remote-hosts-to-the-web-console_managing-remote-systems-in-the-web-console).

-

You must be logged into the web console with administrator privileges.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1. Log in to the RHEL 9 web console.
2.

Click on your `username@hostname` in the top left corner of the **Overview** page.

3.

Click the Edit hosts icon.

4.

To remove a host from web console, click the red minus sign - button next to its host name. Note that you cannot remove a host you are currently connected to.

As a result, the server is removed from your web console.

## 29.4. Enabling SSH login for a new host

When you add a new host you can also log into it with an SSH key. If you already have an SSH key on your system, the web console will use the existing one; otherwise, the web console can create a key.

**Prerequisites**

-

You need to be logged into the web console with administration privileges.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

**Procedure**

1.

In the RHEL 9 web console, click on your `username@hostname` in the top left corner of the **Overview** page.

2.

In the drop down menu, click the Add new host button.

3. In the **Add new host** dialog box, specify the host you want to add.
4.

Add the user name for the account to which you want to connect.

You can use any user account of the remote system. However, if you use credentials of a user account without administration privileges, you will not be able to perform administration tasks.

5. (Optional) Click the **Color** field to change the color of the system.
6.

Click **Add**.

A new dialog window will appear asking for a password.

7. Enter the user account password.
8.

Check **Authorize ssh key** if you already have an SSH key.

9.

Check **Create a new SSH key and authorize it** if you do not have an SSH key. The web console will create it for you.

1. Add a password for the SSH key.
2. Confirm the password.

10.

Click **Log in**

The new host will appear in the list of hosts in the `username@hostname` drop down menu.

**Verification steps**

1. Log out.
2. Log back in.
3. Click **Log in** in the **Not connected to host** screen.
4.

Select **SSH key** as your authentication option.

5. Enter your key password.
6. Click **Log in**.

**Additional resources**

- [Using secure communications between two systems with OpenSSH](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/assembly_using-secure-communications-between-two-systems-with-openssh_configuring-basic-system-settings)

## 29.5. Constrained delegation in Identity Management

The Service for User to Proxy (`S4U2proxy`) extension provides a service that obtains a service ticket to another service on behalf of a user. This feature is known as **constrained delegation**. The second service is typically a proxy performing some work on behalf of the first service, under the authorization context of the user. Using constrained delegation eliminates the need for the user to delegate their full ticket-granting ticket (TGT).

Identity Management (IdM) traditionally uses the Kerberos `S4U2proxy` feature to allow the web server framework to obtain an LDAP service ticket on the user’s behalf. The IdM-AD trust system also uses constrained delegation to obtain a `cifs` principal.

You can use the `S4U2proxy` feature to configure a web console client to allow an IdM user that has authenticated with a smart card to achieve the following:

- Run commands with superuser privileges on the RHEL host on which the web console service is running without being asked to authenticate again.
- Access a remote host using `SSH` and access services on the host without being asked to authenticate again.

**Additional resources**

- [S4U2proxy](https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-sfu/bde93b0e-f3c9-4ddf-9f44-e1453be7af5a)
- [Service constrained delegation](https://www.freeipa.org/page/V4/Service_Constraint_Delegation)

## 29.6. Configuring a web console to allow a user authenticated with a smart card to SSH to a remote host without being asked to authenticate again

After you have logged in to a user account on the RHEL web console, as an Identity Management (IdM) system administrator you might need to connect to remote machines by using the `SSH` protocol. You can use the constrained delegation feature to use `SSH` without being asked to authenticate again.

Follow this procedure to configure the web console to use constrained delegation. In the example below, the web console session runs on the **myhost.idm.example.com** host and it is being configured to access the **remote.idm.example.com** host by using `SSH` on behalf of the authenticated user.

**Prerequisites**

- You have obtained an IdM `admin` ticket-granting ticket (TGT).
- You have `root` access to **remote.idm.example.com**.
- The web console service is present in IdM.
- The **remote.idm.example.com** host is present in IdM.
-

The web console has created an `S4U2Proxy` Kerberos ticket in the user session. To verify that this is the case, log in to the web console as an IdM user, open the `Terminal` page, and enter:

```
$ **klist**
Ticket cache: FILE:/run/user/1894000001/cockpit-session-3692.ccache
Default principal: user@IDM.EXAMPLE.COM

Valid starting Expires Service principal
**07/30/21 09:19:06 07/31/21 09:19:06 HTTP/myhost.idm.example.com@IDM.EXAMPLE.COM**
07/30/21 09:19:06 07/31/21 09:19:06 krbtgt/IDM.EXAMPLE.COM@IDM.EXAMPLE.COM
for client HTTP/myhost.idm.example.com@IDM.EXAMPLE.COM
```

**Procedure**

1.

Create a list of the target hosts that can be accessed by the delegation rule:

1.

Create a service delegation target:

```
$ **ipa servicedelegationtarget-add cockpit-target**
```

2.

Add the target host to the delegation target:

```
$ **ipa servicedelegationtarget-add-member cockpit-target \ --principals=host/remote.idm.example.com@IDM.EXAMPLE.COM**
```

2.

Allow `cockpit` sessions to access the target host list by creating a service delegation rule and adding the `HTTP` service Kerberos principal to it:

1.

Create a service delegation rule:

```
$ **ipa servicedelegationrule-add cockpit-delegation**
```

2.

Add the web console client to the delegation rule:

```
$ **ipa servicedelegationrule-add-member cockpit-delegation \ --principals=HTTP/myhost.idm.example.com@IDM.EXAMPLE.COM**
```

3.

Add the delegation target to the delegation rule:

```
$ **ipa servicedelegationrule-add-target cockpit-delegation \ --servicedelegationtargets=cockpit-target**
```

3.

Enable Kerberos authentication on the **remote.idm.example.com** host:

1. `SSH` to **remote.idm.example.com** as `root`.
2. Open the `/etc/ssh/sshd_config` file for editing.
3. Enable `GSSAPIAuthentication` by uncommenting the `GSSAPIAuthentication no` line and replacing it with `GSSAPIAuthentication yes`.

4.

Restart the `SSH` service on **remote.idm.example.com** so that the above changes take effect immediately:

```
$ **systemctl try-restart sshd.service**
```

**Additional resources**

- [Logging in to the web console with smart cards](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-smart-card-authentication-with-the-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console-with-smart-cards_configuring-smart-card-authentication-with-the-web-console)
- Constrained delegation in Identity Management

## 29.7. Using Ansible to configure a web console to allow a user authenticated with a smart card to SSH to a remote host without being asked to authenticate again

After you have logged in to a user account on the RHEL web console, as an Identity Management (IdM) system administrator you might need to connect to remote machines by using the `SSH` protocol. You can use the constrained delegation feature to use `SSH` without being asked to authenticate again.

Follow this procedure to use the `servicedelegationrule` and `servicedelegationtarget` `ansible-freeipa` modules to configure a web console to use constrained delegation. In the example below, the web console session runs on the **myhost.idm.example.com** host and it is being configured to access the **remote.idm.example.com** host by using `SSH` on behalf of the authenticated user.

**Prerequisites**

- The IdM `admin` password.
- `root` access to **remote.idm.example.com**.
- The web console service is present in IdM.
- The **remote.idm.example.com** host is present in IdM.
-

The web console has created an `S4U2Proxy` Kerberos ticket in the user session. To verify that this is the case, log in to the web console as an IdM user, open the `Terminal` page, and enter:

```
$ **klist**
Ticket cache: FILE:/run/user/1894000001/cockpit-session-3692.ccache
Default principal: user@IDM.EXAMPLE.COM

Valid starting Expires Service principal
**07/30/21 09:19:06 07/31/21 09:19:06 HTTP/myhost.idm.example.com@IDM.EXAMPLE.COM**
07/30/21 09:19:06 07/31/21 09:19:06 krbtgt/IDM.EXAMPLE.COM@IDM.EXAMPLE.COM
for client HTTP/myhost.idm.example.com@IDM.EXAMPLE.COM
```

-

You have configured your Ansible control node to meet the following requirements:

- You are using Ansible version 2.14 or later.
- You have installed the [`ansible-freeipa`](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_identity_management/installing-an-identity-management-server-using-an-ansible-playbook_installing-identity-management#installing-the-ansible-freeipa-package_server-ansible) package on the Ansible controller.
- The example assumes that in the **~/*MyPlaybooks*/** directory, you have created an [Ansible inventory file](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/using_ansible_to_install_and_manage_identity_management/preparing-your-environment-for-managing-idm-using-ansible-playbooks_using-ansible-to-install-and-manage-identity-management) with the fully-qualified domain name (FQDN) of the IdM server.
- The example assumes that the **secret.yml** Ansible vault stores your `ipaadmin_password`.

**Procedure**

1.

Navigate to your **~/*MyPlaybooks*/** directory:

```
$ **cd ~/*MyPlaybooks*/**
```

2.

Create a `web-console-smart-card-ssh.yml` playbook with the following content:

1.

Create a task that ensures the presence of a delegation target:

```
---
- name: Playbook to create a constrained delegation target
hosts: ipaserver

vars_files:
- /home/user_name/MyPlaybooks/secret.yml
tasks:
- name: Ensure servicedelegationtarget web-console-delegation-target is present
ipaservicedelegationtarget:
ipaadmin_password: "{{ ipaadmin_password }}"
name: web-console-delegation-target
```

2.

Add a task that adds the target host to the delegation target:

```
- name: Ensure servicedelegationtarget web-console-delegation-target member principal host/remote.idm.example.com@IDM.EXAMPLE.COM is present
ipaservicedelegationtarget:
ipaadmin_password: "{{ ipaadmin_password }}"
name: web-console-delegation-target
principal: host/remote.idm.example.com@IDM.EXAMPLE.COM
action: member
```

3.

Add a task that ensures the presence of a delegation rule:

```
- name: Ensure servicedelegationrule delegation-rule is present
ipaservicedelegationrule:
ipaadmin_password: "{{ ipaadmin_password }}"
name: web-console-delegation-rule
```

4.

Add a task that ensures that the Kerberos principal of the web console client service is a member of the constrained delegation rule:

```
- name: Ensure the Kerberos principal of the web console client service is added to the servicedelegationrule web-console-delegation-rule
ipaservicedelegationrule:
ipaadmin_password: "{{ ipaadmin_password }}"
name: web-console-delegation-rule
principal: HTTP/myhost.idm.example.com
action: member
```

5.

Add a task that ensures that the constrained delegation rule is associated with the web-console-delegation-target delegation target:

```
- name: Ensure a constrained delegation rule is associated with a specific delegation target
ipaservicedelegationrule:
ipaadmin_password: "{{ ipaadmin_password }}"
name: web-console-delegation-rule
target: web-console-delegation-target
action: member
```

3. Save the file.
4.

Run the Ansible playbook. Specify the playbook file, the file storing the password protecting the **secret.yml** file, and the inventory file:

```
$ **ansible-playbook --vault-password-file=password_file -v -i inventory web-console-smart-card-ssh.yml**
```

5.

Enable Kerberos authentication on **remote.idm.example.com**:

1. `SSH` to **remote.idm.example.com** as `root`.
2. Open the `/etc/ssh/sshd_config` file for editing.
3. Enable `GSSAPIAuthentication` by uncommenting the `GSSAPIAuthentication no` line and replacing it with `GSSAPIAuthentication yes`.

**Additional resources**

- [Logging in to the web console with smart cards](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-smart-card-authentication-with-the-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console-with-smart-cards_configuring-smart-card-authentication-with-the-web-console)
- Constrained delegation in Identity Management
- `README-servicedelegationrule.md` and `README-servicedelegationtarget.md` in the `/usr/share/doc/ansible-freeipa/` directory
- Sample playbooks in the `/usr/share/doc/ansible-freeipa/playbooks/servicedelegationtarget` and `/usr/share/doc/ansible-freeipa/playbooks/servicedelegationrule` directories

# Chapter 30. Configuring Single Sign-On for the RHEL 9 web console in the IdM domain

Learn how to use Single Sign-on (SSO) authentication provided by Identity Management (IdM) in the RHEL 9 web console.

Advantages:

- IdM domain administrators can use the RHEL 9 web console to manage local machines.
- Users with a Kerberos ticket in the IdM domain do not need to provide login credentials to access the web console.
- All hosts known to the IdM domain are accessible via SSH from the local instance of the RHEL 9 web console.
- Certificate configuration is not necessary. The console’s web server automatically switches to a certificate issued by the IdM certificate authority and accepted by browsers.

This chapter covers the following steps to configure SSO for logging into the RHEL web console:

1.

Add machines to the IdM domain using the RHEL 9 web console.

For details, see [Joining a RHEL 9 system to an IdM domain using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring_single_sign_on_for_the_rhel_8_web_console_in_the_idm_domain_system-management-using-the-rhel-9-web-console#joining-a-rhel-8-system-to-an-idm-domain-using-the-web-console_configuring-single-sign-on-for-the-web-console-in-the-idm-domain).

2.

If you want to use Kerberos for authentication, you need to obtain a Kerberos ticket on your machine.

For details, see [Logging in to the web console using Kerberos authentication](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring_single_sign_on_for_the_rhel_8_web_console_in_the_idm_domain_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console-using-a-kerberos-ticket_configuring-single-sign-on-for-the-web-console-in-the-idm-domain).

3.

Allow administrators on the IdM server to run any command on any host.

For details, see [Enabling admin sudo access to domain administrators on the IdM server](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring_single_sign_on_for_the_rhel_8_web_console_in_the_idm_domain_system-management-using-the-rhel-9-web-console#enabling-admin-sudo-access-to-domain-administrators-on-the-idm-server_configuring-single-sign-on-for-the-web-console-in-the-idm-domain)

**Prerequisites**

-

The RHEL web console installed on RHEL 9 systems.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

-

IdM client installed on systems with the RHEL web console.

For details, see [IdM client installation](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_identity_management/assembly_installing-an-idm-client_installing-identity-management).

## 30.1. Joining a RHEL 9 system to an IdM domain using the web console

You can use the web console to join the Red Hat Enterprise Linux 9 system to the Identity Management (IdM) domain.

**Prerequisites**

- The IdM domain is running and reachable from the client you want to join.
- You have the IdM domain administrator credentials.

**Procedure**

1.

Log into the RHEL web console.

For details, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).

2. In the **Configuration** field of the **Overview** tab click **Join Domain**.
3. In the **Join a Domain** dialog box, enter the host name of the IdM server in the **Domain Address** field.
4. In the **Domain administrator name** field, enter the user name of the IdM administration account.
5. In the **Domain administrator password**, add a password.
6. Click Join.

**Verification steps**

1. If the RHEL 9 web console did not display an error, the system has been joined to the IdM domain and you can see the domain name in the **System** screen.
2.

To verify that the user is a member of the domain, click the Terminal page and type the `id` command:

```
$ **id**
euid=548800004(example_user) gid=548800004(example_user) groups=548800004(example_user) context=unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
```

**Additional resources**

- [Planning Identity Management](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/planning_identity_management/index)
- [Installing Identity Management](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_identity_management/index)
- [Managing IdM users, groups, hosts, and access control rules](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_idm_users_groups_hosts_and_access_control_rules/index)

## 30.2. Logging in to the web console using Kerberos authentication

The following procedure describes steps on how to set up the RHEL 9 system to use Kerberos authentication.

Important

With SSO you usually do not have any administrative privileges in the web console. This only works if you configured passwordless sudo. The web console does not interactively ask for a sudo password.

**Prerequisites**

-

IdM domain running and reachable in your company environment.

For details, see [Joining a RHEL 9 system to an IdM domain using the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring_single_sign_on_for_the_rhel_8_web_console_in_the_idm_domain_system-management-using-the-rhel-9-web-console#joining-a-rhel-8-system-to-an-idm-domain-using-the-web-console_configuring-single-sign-on-for-the-web-console-in-the-idm-domain).

-

Enable the `cockpit.socket` service on remote systems to which you want to connect and manage them with the RHEL web console.

For details, see [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console).

- If the system does not use a Kerberos ticket managed by the SSSD client, try to request the ticket with the `kinit` utility manually.

**Procedure**

Log in to the RHEL web console with the following address: `https://dns_name:9090`.

At this point, you are successfully connected to the RHEL web console and you can start with configuration.

## 30.3. Enabling admin sudo access to domain administrators on the IdM server

The following procedure describes steps on how to allow domain administrators to run any command on any host in the Identity Management (IdM) domain.

To accomplish this, enable sudo access to the **admins** user group created automatically during the IdM server installation.

All users added to the **admins** group will have sudo access if you run `ipa-advise` script on the group.

**Prerequisites**

- The server runs IdM 4.7.1 or later.

**Procedure**

1. Connect to the IdM server.
2.

Run the ipa-advise script:

```
$ ipa-advise enable-admins-sudo | sh -ex
```

If the console did not display an error, the **admins** group have admin permissions on all machines in the IdM domain.

# Chapter 31. Configuring smart card authentication with the web console for centrally managed users

Configure smart card authentication in the RHEL web console for users who are centrally managed by:

- Identity Management
- Active Directory which is connected in the cross-forest trust with Identity Management

**Prerequisites**

- The system for which you want to use the smart card authentication must be a member of an Active Directory or Identity Management domain.
-

The certificate used for the smart card authentication must be associated with a particular user in Identity Management or Active Directory.

For more details about associating a certificate with the user in Identity Management, see [Adding a certificate to a user entry in the IdM Web UI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_smart_card_authentication/configuring-idm-for-smart-card-auth_managing-smart-card-authentication#proc-add-cert-idm-user-webui_configuring-idm-for-smart-card-auth) or [Adding a certificate to a user entry in the IdM CLI](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_smart_card_authentication/configuring-idm-for-smart-card-auth_managing-smart-card-authentication#proc-add-cert-idm-user-cli_configuring-idm-for-smart-card-auth).

## 31.1. Smart card authentication for centrally managed users

A smart card is a physical device, which can provide personal authentication using certificates stored on the card. Personal authentication means that you can use smart cards in the same way as user passwords.

You can store user credentials on the smart card in the form of a private key and a certificate. Special software and hardware is used to access them. You insert the smart card into a reader or a USB socket and supply the PIN code for the smart card instead of providing your password.

Identity Management (IdM) supports smart card authentication with:

- User certificates issued by the IdM certificate authority.
- User certificates issued by the Active Directory Certificate Service (ADCS) certificate authority.

Note

If you want to start using smart card authentication, see the hardware requirements: [Smart Card support in RHEL8+](https://access.redhat.com/articles/4253861).

## 31.2. Installing tools for managing and using smart cards

To configure your smart card, you need tools which can generate certificates and store them on a smart card.

You must:

- Install the `gnutls-utils` package, which helps you to manage certificates.
- Install the `opensc` package, which provides a set of libraries and utilities to work with smart cards.
- Start the `pcscd` service, which communicates with the smart card reader.

**Procedure**

1.

Install the `opensc` and `gnutls-utils` packages:

```
# dnf -y install opensc gnutls-utils
```

2.

Start the `pcscd` service.

```
# systemctl start pcscd
```

Verify that the `pcscd` service is up and running.

## 31.3. Preparing your smart card and uploading your certificates and keys to your smart card

Follow this procedure to configure your smart card with the `pkcs15-init` tool, which helps you to configure:

- Erasing your smart card
- Setting new PINs and optional PIN Unblocking Keys (PUKs)
- Creating a new slot on the smart card
- Storing the certificate, private key, and public key in the slot
- If required, locking the smart card settings as certain smart cards require this type of finalization

Note

The `pkcs15-init` tool may not work with all smart cards. You must use the tools that work with the smart card you are using.

**Prerequisites**

-

The `opensc` package, which includes the `pkcs15-init` tool, is installed.

For details, see [Installing tools for managing and using smart cards](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_smart_card_authentication/configuring-idm-for-smart-card-auth_managing-smart-card-authentication#installing-tools-for-managing-and-using-smart-cards_configuring-idm-for-smart-card-auth).

- The card is inserted in the reader and connected to the computer.
- You have the private key, public key, and certificate to store on the smart card. In this procedure, `testuser.key`, `testuserpublic.key`, and `testuser.crt` are the names used for the private key, public key, and the certificate.
- You have your current smart card user PIN and Security Officer PIN (SO-PIN).

**Procedure**

1.

Erase your smart card and authenticate yourself with your PIN:

```
$ pkcs15-init --erase-card --use-default-transport-keys
Using reader with a card: *Reader name*
PIN [Security Officer PIN] required.
Please enter PIN [Security Officer PIN]:
```

The card has been erased.

2.

Initialize your smart card, set your user PIN and PUK, and your Security Officer PIN and PUK:

```
$ pkcs15-init --create-pkcs15 --use-default-transport-keys \
--pin *963214* --puk *321478* --so-pin *65498714* --so-puk *784123*
Using reader with a card: *Reader name*
```

The `pcks15-init` tool creates a new slot on the smart card.

3.

Set the label and the authentication ID for the slot:

```
$ pkcs15-init --store-pin --label testuser \
--auth-id 01 --so-pin *65498714* --pin *963214* --puk *321478*
Using reader with a card: *Reader name*
```

The label is set to a human-readable value, in this case, `testuser`. The `auth-id` must be two hexadecimal values, in this case it is set to `01`.

4.

Store and label the private key in the new slot on the smart card:

```
$ pkcs15-init --store-private-key testuser.key --label testuser_key \
--auth-id 01 --id 01 --pin *963214*
Using reader with a card: *Reader name*
```

Note

The value you specify for `--id` must be the same when storing your private key and storing your certificate in the next step. Specifying your own value for `--id` is recommended as otherwise a more complicated value is calculated by the tool.

5.

Store and label the certificate in the new slot on the smart card:

```
$ pkcs15-init --store-certificate testuser.crt --label testuser_crt \
--auth-id 01 --id 01 --format pem --pin *963214*
Using reader with a card: *Reader name*
```

6.

(Optional) Store and label the public key in the new slot on the smart card:

```
$ pkcs15-init --store-public-key testuserpublic.key
--label testuserpublic_key --auth-id 01 --id 01 --pin *963214*
Using reader with a card: *Reader name*
```

Note

If the public key corresponds to a private key or certificate, specify the same ID as the ID of the private key or certificate.

7.

(Optional) Certain smart cards require you to finalize the card by locking the settings:

```
$ pkcs15-init -F
```

At this stage, your smart card includes the certificate, private key, and public key in the newly created slot. You have also created your user PIN and PUK and the Security Officer PIN and PUK.

## 31.4. Enabling smart card authentication for the web console

To be able to use smart card authentication in the web console, enable smart card authentication in the `cockpit.conf` file.

Additionally, you can disable password authentication in the same file.

**Prerequisites**

-

The RHEL web console has been installed.

**Procedure**

1. Log in to the RHEL web console with administrator privileges.
2. Click **Terminal**.
3.

In the `/etc/cockpit/cockpit.conf`, set the `ClientCertAuthentication` to `yes`:

```
[WebService]
ClientCertAuthentication = yes
```

4.

Optionally, disable password based authentication in `cockpit.conf` with:

```
[Basic]
action = none
```

This configuration disables password authentication and you must always use the smart card.

5.

Restart the web console to ensure that the `cockpit.service` accepts the change:

```
# systemctl restart cockpit
```

## 31.5. Logging in to the web console with smart cards

You can use smart cards to log in to the web console.

**Prerequisites**

- A valid certificate stored in your smart card that is associated to a user account created in a Active Directory or Identity Management domain.
- PIN to unlock the smart card.
- The smart card has been put into the reader.

**Procedure**

1.

Open your web browser and add the web console’s address in the address bar.

The browser asks you to add the PIN protecting the certificate stored on the smart card.

2. In the **Password Required** dialog box, enter PIN and click **OK**.
3. In the **User Identification Request** dialog box, select the certificate stored in the smart card.
4.

Select **Remember this decision**.

The system does not open this window next time.

Note

This step does not apply to Google Chrome users.

5. Click **OK**.

You are now connected and the web console displays its content.

## 31.6. Enabling password-less sudo for smart card users

Once you logged into web console with a certificate, you may need to switch to administrative mode (root privileges through `sudo`). If your user account has a password, it can be used to authenticate to `sudo`.

As an alternative, if you are using Red Hat Identity Management, you can declare the initial web console certificate authentication as trusted for authenticating to `sudo`, SSH, or other services. For that purpose, the web console automatically creates an S4U2Proxy Kerberos ticket in the user session.

**Prerequisites**

- Identity Management
- Active Directory connected in the cross-forest trust with Identity Management
- Smart card set up to log in to the web console. See [Configuring smart card authentication with the web console for centrally managed users](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/configuring-smart-card-authentication-with-the-web-console_system-management-using-the-rhel-9-web-console) for more information.

**Procedure**

1.

Set up constraint delegation rules to list which hosts the ticket can access.

**Example 31.1. Setting up constraint delegation rules**

The web console session runs host `host.example.com` and should be trusted to access its own host with `sudo`. Additionally, we are adding second trusted host - `remote.example.com`.

-

Create the following delegation:

-

Run the following commands to add a list of target machines a particular rule can access:

```
# ipa servicedelegationtarget-add cockpit-target
# ipa servicedelegationtarget-add-member cockpit-target \
--principals=host/host.example.com@EXAMPLE.COM \
--principals=host/remote.example.com@EXAMPLE.COM
```

-

To allow web console sessions (HTTP/principal) to access that host list, run the following commands:

```
# ipa servicedelegationrule-add cockpit-delegation
# ipa servicedelegationrule-add-member cockpit-delegation \
--principals=HTTP/host.example.com@EXAMPLE.COM
# ipa servicedelegationrule-add-target cockpit-delegation \
--servicedelegationtargets=cockpit-target
```

2.

Enable GSS authentication in the corresponding services:

1.

For sudo, enable the `pam_sss_gss` module in the `/etc/sssd/sssd.conf` file:

1.

As root, add an entry for your domain to the `/etc/sssd/sssd.conf` configuration file.

```
[domain/example.com]
pam_gssapi_services = sudo, sudo-i
```

2.

Enable the module in the `/etc/pam.d/sudo` file on the first line.

```
auth sufficient pam_sss_gss.so
```

2. For SSH, update the `GSSAPIAuthentication` option in the `/etc/ssh/sshd_config` file to `yes`.

Warning

The delegated S4U ticket is not forwarded to remote SSH hosts when connecting to them from the web console. Authenticating to sudo on a remote host with your ticket will not work.

**Verification**

1. Log in to the web console using a smart card.
2. Click the `Limited access` button.
3. Authenticate using your smart card.

OR

1. Try to connect to a different host with SSH.

## 31.7. Limiting user sessions and memory to prevent a DoS attack

Certificate authentication is protected by separating and isolating instances of the `cockpit-ws` web server against attackers who wants to impersonate another user. However, this introduces a potential Denial of Service (DoS) attack: A remote attacker could create a large number of certificates and send a large number of HTTPS requests to `cockpit-ws` each using a different certificate.

To prevent this DoS, the collective resources of these web server instances are limited. By default, limits to the number of connections and to memory usage are set to 200 threads and a 75% (soft) / 90% (hard) memory limit.

The following procedure describes resource protection by limiting the number of connections and memory.

**Procedure**

1.

In the terminal, open the `system-cockpithttps.slice` configuration file:

```
# systemctl edit system-cockpithttps.slice
```

2.

Limit the `TasksMax` to *100* and `CPUQuota` to *30%*:

```
[Slice]
# change existing value
TasksMax=100
# add new restriction
CPUQuota=30%
```

3.

To apply the changes, restart the system:

```
# systemctl daemon-reload
# systemctl stop cockpit
```

Now, the new memory and user session limits protect the `cockpit-ws` web server from DoS attacks.

# Chapter 32. Managing container images by using the RHEL web console

You can use the RHEL web console web-based interface to pull, prune, or delete your container images.

## 32.1. Prerequisites

- Installed and accessible web console. See [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console) and [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Installed the `cockpit-podman` add-on:

```
# **dnf install cockpit-podman**
```

## 32.2. Pulling container images in the web console

You can download container images to your local system and use them to create your containers.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Images** table, click the overflow menu in the upper-right corner and select **Download new image**.
3. The **Search for an image** dialog box appears.
4. In the **Search for** field, enter the name of the image or specify its description.
5. In the **in** drop-down list, select the registry from which you want to pull the image.
6. Optional: In the **Tag** field, enter the tag of the image.
7. Click Download

**Verification**

- Click **Podman containers** in the main menu. You can see the newly downloaded image in the **Images** table.

Note

You can create a container from the downloaded image by clicking the Create container in the **Images** table. To create the container, follow steps 3.-8. in [Creating containers in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/building_running_and_managing_containers/index#creating-containers-in-the-web-console_managing-containers-by-using-the-rhel-web-console).

## 32.3. Pruning container images in the web console

You can remove all unused images that do not have any containers based on it.

**Prerequisites**

- At least one container image is pulled.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Images** table, click the overflow menu in the upper-right corner and select **Prune unused images**.
3. The pop-up window with the list of images appears. Click **Prune** to confirm your choice.

**Verification**

- Click **Podman containers** in the main menu. The deleted images should not be listed in the **Images** table.

## 32.4. Deleting container images in the web console

You can delete the image.

**Prerequisites**

- At least one container image is pulled.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Images** table, select the image you want to delete and click the overflow menu and select **Delete**.
3. The pop-up window appears. Click **Delete tagged images** to confirm your choice.

**Verification**

- Click the **Podman containers** in the main menu. The deleted container should not be listed in the **Images** table.

# Chapter 33. Managing containers by using the RHEL web console

You can use the RHEL web console web-based interface to manage your containers and pods. You can create containers in the RHEL web console as a non-root user or as a root user.

- As a *root user*, you can create system containers with extra privileges and options.
-

As a *non-root* user you have two options:

- Log in to the web console with *limited privileges*, then you can create user containers.
- Log in to the web console with *administrative privileges*, then you can create both types of containers - user containers and system containers.

For details about Limited access and Administrative access, see [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console). For details about differences between root and rootless containers, see [Special considerations for rootless containers](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/building_running_and_managing_containers/index#con_special-considerations-for-rootless-containers_assembly_starting-with-containers).

## 33.1. Prerequisites

- Installed and accessible web console. See [Installing the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#installing-the-web-console_getting-started-with-the-rhel-9-web-console) and [Logging in to the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_systems_using_the_rhel_9_web_console/getting-started-with-the-rhel-9-web-console_system-management-using-the-rhel-9-web-console#logging-in-to-the-web-console_getting-started-with-the-rhel-9-web-console).
-

Installed the `cockpit-podman` add-on:

```
# **dnf install cockpit-podman**
```

## 33.2. Creating containers in the web console

You can create a container and add port mappings, volumes, environment variables, health checks, and so on.

**Procedure**

1. Click **Podman containers** in the main menu.
2. Click Create container.
3. In the **Name** field, enter the name of your container.
4.

Provide desired info in the **Details** tab.

- *Available only with the administrative access*: Select the Owner of the container: System or User.
-

In the **Image** drop down list select or search the container image in selected registries.

- Optional: Check the **Pull latest image** checkbox to pull the latest container image.

-

The **Command** field specifies the command. You can change the default command if you need.

- Optional: Check the **With terminal** checkbox to run your container with a terminal.

- The **Memory limit** field specifies the memory limit for the container. To change the default memory limit, check the checkbox and specify the limit.
- *Available only for system containers*: In the **CPU shares field**, specify the relative amount of CPU time. Default value is 1024. Check the checkbox to modify the default value.
-

*Available only for system containers*: In the **Restart policy** drop down menu, select one of the following options:

- No (default value): No action.
- On Failure: Restarts a container on failure.
- Always: Restarts container when exits or after system boot.

5.

Provide desired info in the **Integration** tab.

-

Click Add port mapping to add port mapping between container and host system.

- Enter the IP address, Host port, Container port and Protocol.

-

Click Add volume to add volume.

- Enter the host path, Container path. You can check the Writable checkbox to create a writable volume. In the SELinux drop down list, select one of the following options: No Label, Shared or Private.

-

Click Add variable to add environment variable.

- Enter the Key and Value.

6.

Provide desired info in the **Health check** tab.

- In the **Command** fields, enter the healthcheck command.
-

Specify the healthcheck options:

- Interval (default is 30 seconds)
- Timeout (default is 30 seconds)
- Start period
- Retries (default is 3) for the healthcheck command
-

When unhealthy: Select one of the following options:

- No action (default): Take no action.
- Restart: Restart the container.
- Stop: Stop the container.
- Force stop: Force stops the container, it does not wait for the container to exit.

7. Click Create and run to create and run the container.

Note

You can click Create to only create the container.

**Verification**

- Click **Podman containers** in the main menu. You can see the newly created container in the **Containers** table.

## 33.3. Inspecting containers in the web console

You can display detailed information about the container.

**Prerequisites**

- A container was created.

**Procedure**

1. Click **Podman containers** in the main menu.
2.

Click the > arrow icon to see details of the container.

-

In the **Details** tab, you can see container ID, Image, Command, Created (timestamp when the container was created), and its State.

- *Available only for system containers*: You can also see IP address, MAC address, and Gateway address.

- In the **Integration** tab, you can see environment variables, port mappings, and volumes.
- In the **Log** tab, you can see container logs.
- In the **Console** tab, you can interact with the container using the command line.

## 33.4. Changing the state of containers in the web console

You can change the status of the container.

**Prerequisites**

- A container was created.

**Procedure**

1. Click **Podman containers** in the main menu.
2.

In the **Containers** table, select the container you want to modify and click the overflow menu and select the action you want to perform:

- **Start**
- **Stop**
- **Force stop**
- **Restart**
- **Force restart**
- **Pause**
- **Rename**

## 33.5. Committing containers in the web console

You can create a new image based on the current state of the container.

**Prerequisites**

- A container was created.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Containers** table, select the container you want to modify and click the overflow menu and select **Commit**.
3.

In the **Commit container** form, add the following details:

- In the **New image name** field, enter the image name.
- Optional: In the **Tag** field, enter the tag.
- Optional: In the **Author** field, enter your name.
- Optional: In the **Command** field, change command if you need.
-

Optional: Check the Options you need:

- Pause container when creating image: The container and its processes are paused while the image is committed.
- Use legacy Docker format: if you do not use the Docker image format, the OCI format is used.

4. Click Commit.

**Verification**

- Click the **Podman containers** in the main menu. You can see the newly created image in the **Images** table.

## 33.6. Creating a container checkpoint in the web console

Using the web console, you can set a checkpoint on a running container or an individual application and store its state to disk.

Note

Creating a checkpoint is available only for system containers.

**Prerequisites**

- A container is running.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Containers** table, select the container you want to modify and click the overflow icon menu and select **Checkpoint**.
3.

Optional: In the **Checkpoint container** form, check the options you need:

- Keep all temporary checkpoint files: keep all temporary log and statistics files created by CRIU during checkpointing. These files are not deleted if checkpointing fails for further debugging.
- Leave running after writing checkpoint to disk: leave the container running after checkpointing instead of stopping it.
- Support preserving established TCP connections

4. Click Checkpoint.

**Verification**

- Click the **Podman containers** in the main menu. Select the container you checkpointed, click the overflow menu icon and verify that there is a **Restore** option.

## 33.7. Restoring a container checkpoint in the web console

You can use data saved to restore the container after a reboot at the same point in time it was checkpointed.

Note

Creating a checkpoint is available only for system containers.

**Prerequisites**

- A container was checkpointed.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Containers** table, select the container you want to modify and click the overflow menu and select **Restore**.
3.

Optional: In the **Restore container** form, check the options you need:

- Keep all temporary checkpoint files: Keep all temporary log and statistics files created by CRIU during checkpointing. These files are not deleted if checkpointing fails for further debugging.
- Restore with established TCP connections
- Ignore IP address if set statically: If the container was started with IP address the restored container also tries to use that IP address and restore fails if that IP address is already in use. This option is applicable if you added port mapping in the Integration tab when you create the container.
- Ignore MAC address if set statically: If the container was started with MAC address the restored container also tries to use that MAC address and restore fails if that MAC address is already in use.

4. Click Restore.

**Verification**

- Click the **Podman containers** in the main menu. You can see that the restored container in the **Containers** table is running.

## 33.8. Deleting containers in the web console

You can delete the container.

**Prerequisites**

- A container exists.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Containers** table, select the container you want to delete and click the overflow menu and select **Delete**.
3. The pop-up window appears. Click **Delete** to confirm your choice.

**Verification**

- Click the **Podman containers** in the main menu. The deleted container should not be listed in the **Containers** table.

## 33.9. Creating pods in the web console

You can create pods in the RHEL web console interface.

**Procedure**

1. Click **Podman containers** in the main menu.
2. Click Create pod.
3.

Provide desired information in the **Create pod** form:

- *Available only with the administrative access*: Select the Owner of the container: System or User.
- In the **Name** field, enter the name of your container.
-

Click Add port mapping to add port mapping between container and host system.

- Enter the IP address, Host port, Container port and Protocol.

-

Click Add volume to add volume.

- Enter the host path, Container path. You can check the Writable checkbox to create a writable volume. In the SELinux drop down list, select one of the following options: No Label, Shared or Private.

4. Click Create.

**Verification**

- Click **Podman containers** in the main menu. You can see the newly created pod in the **Containers** table.

## 33.10. Creating containers in the pod in the web console

You can create a container in a pod.

**Procedure**

1. Click **Podman containers** in the main menu.
2. Click Create container in pod.
3. Follow the steps 3.-8. in [Creating containers in the web console](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/building_running_and_managing_containers/index#creating-containers-in-the-web-console_managing-containers-by-using-the-rhel-web-console).

Note

The Owner of a container will be the same as the Owner of a pod.

Note

In the pod, you can inspect containers, change the status of containers, commit containers, or delete containers.

**Verification**

- Click **Podman containers** in the main menu. You can see the newly created container in the pod under the **Containers** table.

## 33.11. Changing the state of pods in the web console

You can change the status of the pod.

**Prerequisites**

- A pod was created.

**Procedure**

1. Click **Podman containers** in the main menu.
2.

In the **Containers** table, select the pod you want to modify and click the overflow menu and select the action you want to perform:

- **Start**
- **Stop**
- **Force stop**
- **Restart**
- **Force restart**
- **Pause**

## 33.12. Deleting pods in the web console

You can delete the pod.

**Prerequisites**

- A pod exists.

**Procedure**

1. Click **Podman containers** in the main menu.
2. In the **Containers** table, select the pod you want to delete and click the overflow menu and select **Delete**.
3. The pop-up window appears. Click **Delete** to confirm your choice.

Warning

All containers in a pod will be removed.

**Verification**

- Click the **Podman containers** in the main menu. The deleted pod should not be listed in the **Containers** table.

# Legal Notice

Copyright © 2023 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.
