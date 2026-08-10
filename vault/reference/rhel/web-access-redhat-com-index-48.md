---
title: "Configuring and using network file services Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-48
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_using_network_file_services/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge 1.5. Setting up Samba as an AD domain member server If you are running an AD or NT4 domain, use Samba to add your Red Hat Enterprise Linux server as a member to the domain to gain the following: - Access domain resour"
---

# Configuring and using network file services Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_using_network_file_services/index (capture: 2024-06-07, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_using_network_file_services/index (RHEL 9 documentation (html-single), fetched 2024-06-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

## 1.5. Setting up Samba as an AD domain member server

If you are running an AD or NT4 domain, use Samba to add your Red Hat Enterprise Linux server as a member to the domain to gain the following:

- Access domain resources on other domain members
- Authenticate domain users to local services, such as `sshd`
- Share directories and printers hosted on the server to act as a file and print server

### 1.5.1. Joining a RHEL system to an AD domain

Samba Winbind is an alternative to the System Security Services Daemon (SSSD) for connecting a Red Hat Enterprise Linux (RHEL) system with Active Directory (AD). You can join a RHEL system to an AD domain by using `realmd` to configure Samba Winbind.

**Procedure**

1.

If your AD requires the deprecated RC4 encryption type for Kerberos authentication, enable support for these ciphers in RHEL:

```
# **update-crypto-policies --set DEFAULT:AD-SUPPORT**
```

2.

Install the following packages:

```
# **dnf install realmd oddjob-mkhomedir oddjob samba-winbind-clients \**
**samba-winbind samba-common-tools samba-winbind-krb5-locator**
```

3.

To share directories or printers on the domain member, install the `samba` package:

```
# **dnf install samba**
```

4.

Backup the existing `/etc/samba/smb.conf` Samba configuration file:

```
# **mv /etc/samba/smb.conf /etc/samba/smb.conf.bak**
```

5.

Join the domain. For example, to join a domain named `ad.example.com`:

```
# **realm join --membership-software=samba --client-software=winbind ad.example.com**
```

Using the previous command, the `realm` utility automatically:

- Creates a `/etc/samba/smb.conf` file for a membership in the `ad.example.com` domain
- Adds the `winbind` module for user and group lookups to the `/etc/nsswitch.conf` file
- Updates the Pluggable Authentication Module (PAM) configuration files in the `/etc/pam.d/` directory
- Starts the `winbind` service and enables the service to start when the system boots

6. Optionally, set an alternative ID mapping back end or customized ID mapping settings in the `/etc/samba/smb.conf` file.

For details, see Understanding and configuring Samba ID mapping.

1.

Verify that the `winbind` service is running:

```
# **systemctl status winbind**
...
Active: active (running) since Tue 2018-11-06 19:10:40 CET; 15s ago
```

Important

To enable Samba to query domain user and group information, the `winbind` service must be running before you start `smb`.

2.

If you installed the `samba` package to share directories and printers, enable and start the `smb` service:

```
# **systemctl enable --now smb**
```

3. Optionally, if you are authenticating local logins to Active Directory, enable the `winbind_krb5_localauth` plug-in. See Using the local authorization plug-in for MIT Kerberos.

**Verification steps**

1.

Display an AD user’s details, such as the AD administrator account in the AD domain:

```
# **getent passwd "AD\administrator"**
AD\administrator:*:10000:10000::/home/administrator@AD:/bin/bash
```

2.

Query the members of the domain users group in the AD domain:

```
# **getent group "AD\Domain Users"**
AD\domain users:x:10000:user1,user2
```

3.

Optionally, verify that you can use domain users and groups when you set permissions on files and directories. For example, to set the owner of the `/srv/samba/example.txt` file to `AD\administrator` and the group to `AD\Domain Users`:

```
# **chown "AD\administrator":"AD\Domain Users" /srv/samba/example.txt**
```

4.

Verify that Kerberos authentication works as expected:

1.

On the AD domain member, obtain a ticket for the `administrator@AD.EXAMPLE.COM` principal:

```
# **kinit administrator@AD.EXAMPLE.COM**
```

2.

Display the cached Kerberos ticket:

```
# **klist**
Ticket cache: KCM:0
Default principal: administrator@AD.EXAMPLE.COM

Valid starting Expires Service principal
01.11.2018 10:00:00 01.11.2018 20:00:00 krbtgt/AD.EXAMPLE.COM@AD.EXAMPLE.COM
renew until 08.11.2018 05:00:00
```

5.

Display the available domains:

```
# **wbinfo --all-domains**
BUILTIN
SAMBA-SERVER
AD
```

**Additional resources**

- If you do not want to use the deprecated RC4 ciphers, you can enable the AES encryption type in AD. See
- [Enabling the AES encryption type in Active Directory using a GPO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_trust_between_idm_and_ad/ensuring-support-for-common-encryption-types-in-ad-and-rhel_installing-trust-between-idm-and-ad#enabling-the-aes-encryption-type-in-active-directory-using-a-gpo_ensuring-support-for-common-encryption-types-in-ad-and-rhel)
- `realm(8)` man page

### 1.5.2. Using the local authorization plug-in for MIT Kerberos

The `winbind` service provides Active Directory users to the domain member. In certain situations, administrators want to enable domain users to authenticate to local services, such as an SSH server, which are running on the domain member. When using Kerberos to authenticate the domain users, enable the `winbind_krb5_localauth` plug-in to correctly map Kerberos principals to Active Directory accounts through the `winbind` service.

For example, if the `sAMAccountName` attribute of an Active Directory user is set to `EXAMPLE` and the user tries to log with the user name lowercase, Kerberos returns the user name in upper case. As a consequence, the entries do not match and authentication fails.

Using the `winbind_krb5_localauth` plug-in, the account names are mapped correctly. Note that this only applies to GSSAPI authentication and not for getting the initial ticket granting ticket (TGT).

**Prerequisites**

- Samba is configured as a member of an Active Directory.
- Red Hat Enterprise Linux authenticates log in attempts against Active Directory.
- The `winbind` service is running.

**Procedure**

Edit the `/etc/krb5.conf` file and add the following section:

```
[plugins]
localauth = {
module = winbind:/usr/lib64/samba/krb5/winbind_krb5_localauth.so
enable_only = winbind
}
```

**Additional resources**

- `winbind_krb5_localauth(8)` man page.

## 1.6. Setting up Samba on an IdM domain member

You can set up Samba on a host that is joined to a Red Hat Identity Management (IdM) domain. Users from IdM and also, if available, from trusted Active Directory (AD) domains, can access shares and printer services provided by Samba.

Important

Using Samba on an IdM domain member is an unsupported Technology Preview feature and contains certain limitations. For example, IdM trust controllers do not support the Active Directory Global Catalog service, and they do not support resolving IdM groups using the Distributed Computing Environment / Remote Procedure Calls (DCE/RPC) protocols. As a consequence, AD users can only access Samba shares and printers hosted on IdM clients when logged in to other IdM clients; AD users logged into a Windows machine can not access Samba shares hosted on an IdM domain member.

Customers deploying Samba on IdM domain members are encouraged to provide feedback to Red Hat.

If users from AD domains need to access shares and printer services provided by Samba, ensure the AES encryption type is enabled is AD. For more information, see [Enabling the AES encryption type in Active Directory using a GPO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/integrating_rhel_systems_directly_with_windows_active_directory/connecting-rhel-systems-directly-to-ad-using-sssd_integrating-rhel-systems-directly-with-active-directory#enabling-the-aes-encryption-type-in-active-directory-using-a-gpo_ensuring-support-for-common-encryption-types-in-ad-and-rhel).

**Prerequisites**

- The host is joined as a client to the IdM domain.
- Both the IdM servers and the client must run on RHEL 9.0 or later.

### 1.6.1. Preparing the IdM domain for installing Samba on domain members

Before you can set up Samba on an IdM client, you must prepare the IdM domain using the `ipa-adtrust-install` utility on an IdM server.

Note

Any system where you run the `ipa-adtrust-install` command automatically becomes an AD trust controller. However, you must run `ipa-adtrust-install` only once on an IdM server.

**Prerequisites**

- IdM server is installed.
- You need root privileges to install packages and restart IdM services.

**Procedure**

1.

Install the required packages:

```
[root@ipaserver ~]# **dnf install ipa-server-trust-ad samba-client**
```

2.

Authenticate as the IdM administrative user:

```
[root@ipaserver ~]# **kinit admin**
```

3.

Run the `ipa-adtrust-install` utility:

```
[root@ipaserver ~]# **ipa-adtrust-install**
```

The DNS service records are created automatically if IdM was installed with an integrated DNS server.

If you installed IdM without an integrated DNS server, `ipa-adtrust-install` prints a list of service records that you must manually add to DNS before you can continue.

4.

The script prompts you that the `/etc/samba/smb.conf` already exists and will be rewritten:

```
WARNING: The smb.conf already exists. Running ipa-adtrust-install will break your existing Samba configuration.

Do you wish to continue? [no]: yes
```

5.

The script prompts you to configure the `slapi-nis` plug-in, a compatibility plug-in that allows older Linux clients to work with trusted users:

```
Do you want to enable support for trusted domains in Schema Compatibility plugin?
This will allow clients older than SSSD 1.9 and non-Linux clients to work with trusted users.

Enable trusted domains support in slapi-nis? [no]: yes
```

6.

When prompted, enter the NetBIOS name for the IdM domain or press **Enter** to accept the name suggested:

```
Trust is configured but no NetBIOS domain name found, setting it now.
Enter the NetBIOS name for the IPA domain.
Only up to 15 uppercase ASCII letters, digits and dashes are allowed.
Example: EXAMPLE.

NetBIOS domain name [IDM]:
```

7.

You are prompted to run the SID generation task to create a SID for any existing users:

```
Do you want to run the ipa-sidgen task? [no]: yes
```

This is a resource-intensive task, so if you have a high number of users, you can run this at another time.

8.

**(Optional)** By default, the Dynamic RPC port range is defined as `49152-65535` for Windows Server 2008 and later. If you need to define a different Dynamic RPC port range for your environment, configure Samba to use different ports and open those ports in your firewall settings. The following example sets the port range to `55000-65000`.

```
[root@ipaserver ~]# **net conf setparm global 'rpc server dynamic port range' 55000-65000**
[root@ipaserver ~]# **firewall-cmd --add-port=55000-65000/tcp**
[root@ipaserver ~]# **firewall-cmd --runtime-to-permanent**
```

9.

Restart the `ipa` service:

```
[root@ipaserver ~]# **ipactl restart**
```

10.

Use the `smbclient` utility to verify that Samba responds to Kerberos authentication from the IdM side:

```
[root@ipaserver ~]# smbclient -L server.idm.example.com -U *user_name* --use-kerberos=required
lp_load_ex: changing to config backend registry
Sharename Type Comment
--------- ---- -------
IPC$ IPC IPC Service (Samba 4.15.2)
...
```

### 1.6.2. Installing and configuring a Samba server on an IdM client

You can install and configure Samba on a client enrolled in an IdM domain.

**Prerequisites**

- Both the IdM servers and the client must run on RHEL 9.0 or later.
- The IdM domain is prepared as described in Preparing the IdM domain for installing Samba on domain members.
- If IdM has a trust configured with AD, enable the AES encryption type for Kerberos. For example, use a group policy object (GPO) to enable the AES encryption type. For details, see [Enabling AES encryption in Active Directory using a GPO](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_trust_between_idm_and_ad/ensuring-support-for-common-encryption-types-in-ad-and-rhel_installing-trust-between-idm-and-ad#enabling-the-aes-encryption-type-in-active-directory-using-a-gpo_ensuring-support-for-common-encryption-types-in-ad-and-rhel).

**Procedure**

1.

Install the `ipa-client-samba` package:

```
[root@idm_client]# **dnf install ipa-client-samba**
```

2.

Use the `ipa-client-samba` utility to prepare the client and create an initial Samba configuration:

```
[root@idm_client]# **ipa-client-samba**
Searching for IPA server...
IPA server: DNS discovery
Chosen IPA master: *idm_server.idm.example.com*
SMB principal to be created: cifs/*idm_client.idm.example.com*@*IDM.EXAMPLE.COM*
NetBIOS name to be used: *IDM_CLIENT*
Discovered domains to use:

Domain name: *idm.example.com*
NetBIOS name: *IDM*
SID: *S-1-5-21-525930803-952335037-206501584*
ID range: *212000000 - 212199999*

Domain name: *ad.example.com*
NetBIOS name: *AD*
SID: None
ID range: *1918400000 - 1918599999*

Continue to configure the system with these values? [no]: **yes**
Samba domain member is configured. Please check configuration at /etc/samba/smb.conf and start smb and winbind services
```

3.

By default, `ipa-client-samba` automatically adds the `[homes]` section to the `/etc/samba/smb.conf` file that dynamically shares a user’s home directory when the user connects. If users do not have home directories on this server, or if you do not want to share them, remove the following lines from `/etc/samba/smb.conf`:

```
[homes]
read only = no
```

4.

Share directories and printers. For details, see:

- Setting up a Samba file share that uses POSIX ACLs
- Setting up a share that uses Windows ACLs
- Setting up Samba as a print server

5.

Open the ports required for a Samba client in the local firewall:

```
[root@idm_client]# **firewall-cmd --permanent --add-service=samba-client**
[root@idm_client]# **firewall-cmd --reload**
```

6.

Enable and start the `smb` and `winbind` services:

```
[root@idm_client]# **systemctl enable --now smb winbind**
```

**Verification steps**

Run the following verification step on a different IdM domain member that has the `samba-client` package installed:

-

List the shares on the Samba server using Kerberos authentication:

```
$ smbclient -L *idm_client.idm.example.com* -U *user_name* --use-kerberos=required
lp_load_ex: changing to config backend registry

Sharename Type Comment
--------- ---- -------
*example* Disk
IPC$ IPC IPC Service (Samba 4.15.2)
...
```

**Additional resources**

- `ipa-client-samba(1)` man page

### 1.6.3. Manually adding an ID mapping configuration if IdM trusts a new domain

Samba requires an ID mapping configuration for each domain from which users access resources. On an existing Samba server running on an IdM client, you must manually add an ID mapping configuration after the administrator added a new trust to an Active Directory (AD) domain.

**Prerequisites**

- You configured Samba on an IdM client. Afterward, a new trust was added to IdM.
- The DES and RC4 encryption types for Kerberos must be disabled in the trusted AD domain. For security reasons, RHEL 9 does not support these weak encryption types.

**Procedure**

1.

Authenticate using the host’s keytab:

```
[root@idm_client]# **kinit -k**
```

2.

Use the `ipa idrange-find` command to display both the base ID and the ID range size of the new domain. For example, the following command displays the values for the `ad.example.com` domain:

```
[root@idm_client]# **ipa idrange-find --name="*AD.EXAMPLE.COM*_id_range" --raw**
---------------
1 range matched
---------------
cn: *AD.EXAMPLE.COM*_id_range
ipabaseid: *1918400000*
ipaidrangesize: *200000*
ipabaserid: 0
ipanttrusteddomainsid: *S-1-5-21-968346183-862388825-1738313271*
iparangetype: ipa-ad-trust
----------------------------
Number of entries returned 1
----------------------------
```

You need the values from the `ipabaseid` and `ipaidrangesize` attributes in the next steps.

3.

To calculate the highest usable ID, use the following formula:

```
maximum_range = ipabaseid + ipaidrangesize - 1
```

With the values from the previous step, the highest usable ID for the `ad.example.com` domain is `1918599999` (1918400000 + 200000 - 1).

4.

Edit the `/etc/samba/smb.conf` file, and add the ID mapping configuration for the domain to the `[global]` section:

```
idmap config *AD* : range = *1918400000* - *1918599999*
idmap config *AD* : backend = sss
```

Specify the value from `ipabaseid` attribute as the lowest and the computed value from the previous step as the highest value of the range.

5.

Restart the `smb` and `winbind` services:

```
[root@idm_client]# **systemctl restart smb winbind**
```

**Verification steps**

-

List the shares on the Samba server using Kerberos authentication:

```
$ smbclient -L *idm_client.idm.example.com* -U *user_name* --use-kerberos=required
lp_load_ex: changing to config backend registry

Sharename Type Comment
--------- ---- -------
*example* Disk
IPC$ IPC IPC Service (Samba 4.15.2)
...
```

### 1.6.4. Additional resources

- [Installing an Identity Management client](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_identity_management/assembly_installing-an-idm-client_installing-identity-management)

Permissions

This value can be either a hex value that represents one or more Windows permissions or an `smbcacls` alias:

-

A hex value that represents one or more Windows permissions.

The following table displays the advanced Windows permissions and their corresponding value in hex format:

Multiple permissions can be combined as a single hex value using the bit-wise `OR` operation.

For details, see ACE mask calculation.

-

An `smbcacls` alias. The following table displays the available aliases:

Note

You can combine single-letter aliases when you set permissions. For example, you can set `RD` to apply the Windows permission `Read` and `Delete`. However, you can neither combine multiple non-single-letter aliases nor combine aliases and hex values.

## 1.13. Configuring Samba for macOS clients

The `fruit` virtual file system (VFS) Samba module provides enhanced compatibility with Apple server message block (SMB) clients.

### 1.13.1. Optimizing the Samba configuration for providing file shares for macOS clients

The `fruit` module provides enhanced compatibility of Samba with macOS clients. You can configure the module for all shares hosted on a Samba server to optimize the file shares for macOS clients.

Note

Enable the `fruit` module globally. Clients using macOS negotiate the server message block version 2 (SMB2) Apple (AAPL) protocol extensions when the client establishes the first connection to the server. If the client first connects to a share without AAPL extensions enabled, the client does not use the extensions for any share of the server.

**Prerequisites**

- Samba is configured as a file server.

**Procedure**

1.

Edit the `/etc/samba/smb.conf` file, and enable the `fruit` and `streams_xattr` VFS modules in the `[global]` section:

```
vfs objects = fruit streams_xattr
```

Important

You must enable the `fruit` module before enabling `streams_xattr`. The `fruit` module uses alternate data streams (ADS). For this reason, you must also enable the `streams_xattr` module.

2.

Optionally, to provide macOS Time Machine support on a share, add the following setting to the share configuration in the `/etc/samba/smb.conf` file:

```
fruit:time machine = yes
```

3.

Verify the `/etc/samba/smb.conf` file:

```
# **testparm**
```

4.

Reload the Samba configuration:

```
# **smbcontrol all reload-config**
```

**Additional resources**

- `vfs_fruit(8)` man page.
-

Configuring file shares:

- Setting up a Samba file share that uses POSIX ACLs
- Setting up a share that uses Windows ACLs.

## 1.15. Setting up Samba as a print server

If you set up Samba as a print server, clients in your network can use Samba to print. Additionally, Windows clients can, if configured, download the driver from the Samba server.

Parts of this section were adopted from the [Setting up Samba as a Print Server](https://wiki.samba.org/index.php/Setting_up_Samba_as_a_Print_Server) documentation published in the Samba Wiki. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Authors and contributors: See the [history](https://wiki.samba.org/index.php?title=Setting_up_Samba_as_a_Print_Server&action=history) tab on the Wiki page.

**Prerequisites**

Samba has been set up in one of the following modes:

- Standalone server
- Domain member

### 1.15.1. Enabling print server support in Samba

By default, print server support is not enabled in Samba. To use Samba as a print server, you must configure Samba accordingly.

Note

Print jobs and printer operations require remote procedure calls (RPCs). By default, Samba starts the `rpcd_spoolss` service on demand to manage RPCs. During the first RPC call, or when you update the printer list in CUPS, Samba retrieves the printer information from CUPS. This can require approximately 1 second per printer. Therefore, if you have more than 50 printers, tune the `rpcd_spoolss` settings.

**Prerequisites**

-

The printers are configured in a CUPS server.

For details about configuring printers in CUPS, see the documentation provided in the CUPS web console (https://*printserver*:631/help) on the print server.

**Procedure**

1.

Edit the `/etc/samba/smb.conf` file:

1.

Add the `[printers]` section to enable the printing backend in Samba:

```
**[printers]**
**comment = All Printers**
**path = /var/tmp/**
**printable = yes**
**create mask = 0600**
```

Important

The `[printers]` share name is hard-coded and cannot be changed.

2.

If the CUPS server runs on a different host or port, specify the setting in the `[printers]` section:

```
**cups server = *printserver.example.com*:*631***
```

3.

If you have many printers, set the number of idle seconds to a higher value than the numbers of printers connected to CUPS. For example, if you have 100 printers, set in the `[global]` section:

```
**rpcd_spoolss:idle_seconds = 200**
```

If this setting does not scale in your environment, also increase the number of `rpcd_spoolss` workers in the `[global]` section:

```
**rpcd_spoolss:num_workers = 10**
```

By default, `rpcd_spoolss` starts 5 workers.

2.

Verify the `/etc/samba/smb.conf` file:

```
# **testparm**
```

3.

Open the required ports and reload the firewall configuration using the `firewall-cmd` utility:

```
# **firewall-cmd --permanent --add-service=samba**
# **firewall-cmd --reload**
```

4.

Restart the `smb` service:

```
# **systemctl restart smb**
```

After restarting the service, Samba automatically shares all printers that are configured in the CUPS back end. If you want to manually share only specific printers, see Manually sharing specific printers.

**Verification**

-

Submit a print job. For example, to print a PDF file, enter:

```
# **smbclient -U*user* //*sambaserver.example.com*/*printer_name* -c "print *example.pdf*"**
```

### 1.15.2. Manually sharing specific printers

If you configured Samba as a print server, by default, Samba shares all printers that are configured in the CUPS back end. The following procedure explains how to share only specific printers.

**Prerequisites**

- Samba is set up as a print server

**Procedure**

1.

Edit the `/etc/samba/smb.conf` file:

1.

In the `[global]` section, disable automatic printer sharing by setting:

```
load printers = no
```

2.

Add a section for each printer you want to share. For example, to share the printer named `example` in the CUPS back end as `Example-Printer` in Samba, add the following section:

```
[Example-Printer]
path = /var/tmp/
printable = yes
printer name = example
```

You do not need individual spool directories for each printer. You can set the same spool directory in the `path` parameter for the printer as you set in the `[printers]` section.

2.

Verify the `/etc/samba/smb.conf` file:

```
# **testparm**
```

3.

Reload the Samba configuration:

```
# **smbcontrol all reload-config**
```

## 1.16. Setting up automatic printer driver downloads for Windows clients on Samba print servers

If you are running a Samba print server for Windows clients, you can upload drivers and preconfigure printers. If a user connects to a printer, Windows automatically downloads and installs the driver locally on the client. The user does not require local administrator permissions for the installation. Additionally, Windows applies preconfigured driver settings, such as the number of trays.

Parts of this section were adopted from the [Setting up Automatic Printer Driver Downloads for Windows Clients](https://wiki.samba.org/index.php/Setting_up_Automatic_Printer_Driver_Downloads_for_Windows_Clients) documentation published in the Samba Wiki. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Authors and contributors: See the [history](https://wiki.samba.org/index.php?title=Setting_up_Automatic_Printer_Driver_Downloads_for_Windows_Clients&action=history) tab on the Wiki page.

**Prerequisites**

- Samba is set up as a print server

### 1.16.1. Basic information about printer drivers

This section provides general information about printer drivers.

##### Supported driver model version

Samba only supports the printer driver model version 3 which is supported in Windows 2000 and later, and Windows Server 2000 and later. Samba does not support the driver model version 4, introduced in Windows 8 and Windows Server 2012. However, these and later Windows versions also support version 3 drivers.

##### Package-aware drivers

Samba does not support package-aware drivers.

##### Preparing a printer driver for being uploaded

Before you can upload a driver to a Samba print server:

- Unpack the driver if it is provided in a compressed format.
-

Some drivers require to start a setup application that installs the driver locally on a Windows host. In certain situations, the installer extracts the individual files into the operating system’s temporary folder during the setup runs. To use the driver files for uploading:

1. Start the installer.
2. Copy the files from the temporary folder to a new location.
3. Cancel the installation.

Ask your printer manufacturer for drivers that support uploading to a print server.

##### Providing 32-bit and 64-bit drivers for a printer to a client

To provide the driver for a printer for both 32-bit and 64-bit Windows clients, you must upload a driver with exactly the same name for both architectures. For example, if you are uploading the 32-bit driver named `Example PostScript` and the 64-bit driver named `Example PostScript (v1.0)`, the names do not match. Consequently, you can only assign one of the drivers to a printer and the driver will not be available for both architectures.

### 1.16.2. Enabling users to upload and preconfigure drivers

To be able to upload and preconfigure printer drivers, a user or a group needs to have the `SePrintOperatorPrivilege` privilege granted. A user must be added into the `printadmin` group. Red Hat Enterprise Linux automatically creates this group when you install the `samba` package. The `printadmin` group gets assigned the lowest available dynamic system GID that is lower than 1000.

**Procedure**

1.

For example, to grant the `SePrintOperatorPrivilege` privilege to the `printadmin` group:

```
# **net rpc rights grant "printadmin" SePrintOperatorPrivilege -U "*DOMAIN*\administrator"**
Enter *DOMAIN*\administrator's password:
Successfully granted rights.
```

Note

In a domain environment, grant `SePrintOperatorPrivilege` to a domain group. This enables you to centrally manage the privilege by updating a user’s group membership.

2.

To list all users and groups having `SePrintOperatorPrivilege` granted:

```
# **net rpc rights list privileges SePrintOperatorPrivilege -U "*DOMAIN*\administrator"**
Enter administrator's password:
SePrintOperatorPrivilege:
BUILTIN\Administrators
*DOMAIN*\printadmin
```

**Additional resources**

- Enabling users to upload and preconfigure drivers.

### 1.16.4. Creating a GPO to enable clients to trust the Samba print server

For security reasons, recent Windows operating systems prevent clients from downloading non-package-aware printer drivers from an untrusted server. If your print server is a member in an AD, you can create a Group Policy Object (GPO) in your domain to trust the Samba server.

**Prerequisites**

- The Samba print server is a member of an AD domain.
- The Windows computer you are using to create the GPO must have the Windows Remote Server Administration Tools (RSAT) installed. For details, see the Windows documentation.

**Procedure**

1. Log into a Windows computer using an account that is allowed to edit group policies, such as the AD domain `Administrator` user.
2. Open the `Group Policy Management Console`.
3.

Right-click to your AD domain and select `Create a GPO in this domain, and Link it here`.

4. Enter a name for the GPO, such as `Legacy Printer Driver Policy` and click `OK`. The new GPO will be displayed under the domain entry.
5. Right-click to the newly-created GPO and select `Edit` to open the `Group Policy Management Editor`.
6.

Navigate to Computer Configuration → Policies → Administrative Templates → Printers.

7.

On the right side of the window, double-click `Point and Print Restriction` to edit the policy:

1.

Enable the policy and set the following options:

1. Select `Users can only point and print to these servers` and enter the fully-qualified domain name (FQDN) of the Samba print server to the field next to this option.
2.

In both check boxes under `Security Prompts`, select `Do not show warning or elevation prompt`.

2. Click OK.

8.

Double-click `Package Point and Print - Approved servers` to edit the policy:

1. Enable the policy and click the `Show` button.
2.

Enter the FQDN of the Samba print server.

3. Close both the `Show Contents` and the policy’s properties window by clicking `OK`.

9. Close the `Group Policy Management Editor`.
10. Close the `Group Policy Management Console`.

After the Windows domain members applied the group policy, printer drivers are automatically downloaded from the Samba server when a user connects to a printer.

**Additional resources**

- For using group policies, see the Windows documentation.

### 1.16.5. Uploading drivers and preconfiguring printers

Use the `Print Management` application on a Windows client to upload drivers and preconfigure printers hosted on the Samba print server. For further details, see the Windows documentation.

## 1.17. Running Samba on a server with FIPS mode enabled

This section provides an overview of the limitations of running Samba with FIPS mode enabled. It also provides the procedure for enabling FIPS mode on a Red Hat Enterprise Linux host running Samba.

### 1.17.1. Limitations of using Samba in FIPS mode

The following Samba modes and features work in FIPS mode under the indicated conditions:

- Samba as a domain member only in Active Directory (AD) or Red Hat Identity Management (IdM) environments with Kerberos authentication that uses AES ciphers.
- Samba as a file server on an Active Directory domain member. However, this requires that clients use Kerberos to authenticate to the server.

Due to the increased security of FIPS, the following Samba features and modes do not work if FIPS mode is enabled:

- NT LAN Manager (NTLM) authentication because RC4 ciphers are blocked
- The server message block version 1 (SMB1) protocol
- The stand-alone file server mode because it uses NTLM authentication
- NT4-style domain controllers
- NT4-style domain members. Note that Red Hat continues supporting the primary domain controller (PDC) functionality IdM uses in the background.
- Password changes against the Samba server. You can only perform password changes using Kerberos against an Active Directory domain controller.

The following feature is not tested in FIPS mode and, therefore, is not supported by Red Hat:

- Running Samba as a print server

### 1.17.2. Using Samba in FIPS mode

You can enable the FIPS mode on a RHEL host that runs Samba.

**Prerequisites**

- Samba is configured on the Red Hat Enterprise Linux host.
- Samba runs in a mode that is supported in FIPS mode.

**Procedure**

1.

Enable the FIPS mode on RHEL:

```
# **fips-mode-setup --enable**
```

2.

Reboot the server:

```
# **reboot**
```

3.

Use the `testparm` utility to verify the configuration:

```
# **testparm -s**
```

If the command displays any errors or incompatibilities, fix them to ensure that Samba works correctly.

**Additional resources**

- Section 1.17.1, “Limitations of using Samba in FIPS mode”

## 1.18. Tuning the performance of a Samba server

Learn what settings can improve the performance of Samba in certain situations, and which settings can have a negative performance impact.

Parts of this section were adopted from the [Performance Tuning](https://wiki.samba.org/index.php/Performance_Tuning) documentation published in the Samba Wiki. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Authors and contributors: See the [history](https://wiki.samba.org/index.php?title=Performance_Tuning&action=history) tab on the Wiki page.

**Prerequisites**

- Samba is set up as a file or print server

### 1.18.1. Setting the SMB protocol version

Each new SMB version adds features and improves the performance of the protocol. The recent Windows and Windows Server operating systems always supports the latest protocol version. If Samba also uses the latest protocol version, Windows clients connecting to Samba benefit from the performance improvements. In Samba, the default value of the server max protocol is set to the latest supported stable SMB protocol version.

Note

To always have the latest stable SMB protocol version enabled, do not set the `server max protocol` parameter. If you set the parameter manually, you will need to modify the setting with each new version of the SMB protocol, to have the latest protocol version enabled.

The following procedure explains how to use the default value in the `server max protocol` parameter.

**Procedure**

1. Remove the `server max protocol` parameter from the `[global]` section in the `/etc/samba/smb.conf` file.
2.

Reload the Samba configuration

```
# **smbcontrol all reload-config**
```

### 1.18.2. Tuning shares with directories that contain a large number of files

Linux supports case-sensitive file names. For this reason, Samba needs to scan directories for uppercase and lowercase file names when searching or accessing a file. You can configure a share to create new files only in lowercase or uppercase, which improves the performance.

**Prerequisites**

- Samba is configured as a file server

**Procedure**

1.

Rename all files on the share to lowercase.

Note

Using the settings in this procedure, files with names other than in lowercase will no longer be displayed.

2.

Set the following parameters in the share’s section:

```
case sensitive = true
default case = lower
preserve case = no
short preserve case = no
```

For details about the parameters, see their descriptions in the `smb.conf(5)` man page.

3.

Verify the `/etc/samba/smb.conf` file:

```
# **testparm**
```

4.

Reload the Samba configuration:

```
# **smbcontrol all reload-config**
```

After you applied these settings, the names of all newly created files on this share use lowercase. Because of these settings, Samba no longer needs to scan the directory for uppercase and lowercase, which improves the performance.

### 1.18.3. Settings that can have a negative performance impact

By default, the kernel in Red Hat Enterprise Linux is tuned for high network performance. For example, the kernel uses an auto-tuning mechanism for buffer sizes. Setting the `socket options` parameter in the `/etc/samba/smb.conf` file overrides these kernel settings. As a result, setting this parameter decreases the Samba network performance in most cases.

To use the optimized settings from the Kernel, remove the `socket options` parameter from the `[global]` section in the `/etc/samba/smb.conf`.

## 1.19. Configuring Samba to be compatible with clients that require an SMB version lower than the default

Samba uses a reasonable and secure default value for the minimum server message block (SMB) version it supports. However, if you have clients that require an older SMB version, you can configure Samba to support it.

### 1.19.1. Setting the minimum SMB protocol version supported by a Samba server

In Samba, the `server min protocol` parameter in the `/etc/samba/smb.conf` file defines the minimum server message block (SMB) protocol version the Samba server supports. You can change the minimum SMB protocol version.

Note

By default, Samba on RHEL 8.2 and later supports only SMB2 and newer protocol versions. Red Hat recommends to not use the deprecated SMB1 protocol. However, if your environment requires SMB1, you can manually set the `server min protocol` parameter to `NT1` to re-enable SMB1.

**Prerequisites**

- Samba is installed and configured.

**Procedure**

1.

Edit the `/etc/samba/smb.conf` file, add the `server min protocol` parameter, and set the parameter to the minimum SMB protocol version the server should support. For example, to set the minimum SMB protocol version to `SMB3`, add:

```
server min protocol = SMB3
```

2.

Restart the `smb` service:

```
# **systemctl restart smb**
```

**Additional resources**

- `smb.conf(5)` man page

## 1.20. Frequently used Samba command-line utilities

This chapter describes frequently used commands when working with a Samba server.

### 1.20.1. Using the net ads join and net rpc join commands

Using the `join` subcommand of the `net` utility, you can join Samba to an AD or NT4 domain. To join the domain, you must create the `/etc/samba/smb.conf` file manually, and optionally update additional configurations, such as PAM.

Important

Red Hat recommends using the `realm` utility to join a domain. The `realm` utility automatically updates all involved configuration files.

**Procedure**

1.

Manually create the `/etc/samba/smb.conf` file with the following settings:

-

For an AD domain member:

```
[global]
workgroup = *domain_name*
security = ads
passdb backend = tdbsam
realm = *AD_REALM*
```

-

For an NT4 domain member:

```
[global]
workgroup = *domain_name*
security = user
passdb backend = tdbsam
```

2. Add an ID mapping configuration for the `*` default domain and for the domain you want to join to the `[global`] section in the `/etc/samba/smb.conf` file.
3.

Verify the `/etc/samba/smb.conf` file:

```
# **testparm**
```

4.

Join the domain as the domain administrator:

-

To join an AD domain:

```
# **net ads join -U "DOMAIN\administrator"**
```

-

To join an NT4 domain:

```
# **net rpc join -U "DOMAIN\administrator"**
```

5.

Append the `winbind` source to the `passwd` and `group` database entry in the `/etc/nsswitch.conf` file:

```
passwd: files winbind
group: files winbind
```

6.

Enable and start the `winbind` service:

```
# **systemctl enable --now winbind**
```

7.

Optionally, configure PAM using the `authselect` utility.

For details, see the `authselect(8)` man page.

8.

Optionally for AD environments, configure the Kerberos client.

For details, see the documentation of your Kerberos client.

**Additional resources**

- Joining Samba to a domain.
- Understanding and configuring Samba ID mapping.

### 1.20.2. Using the net rpc rights command

In Windows, you can assign privileges to accounts and groups to perform special operations, such as setting ACLs on a share or upload printer drivers. On a Samba server, you can use the `net rpc rights` command to manage privileges.

##### Listing privileges you can set

To list all available privileges and their owners, use the `net rpc rights list` command. For example:

```
# **net rpc rights list -U "*DOMAIN*\administrator"**
Enter *DOMAIN*\administrator's password:
SeMachineAccountPrivilege Add machines to domain
SeTakeOwnershipPrivilege Take ownership of files or other objects
SeBackupPrivilege Back up files and directories
SeRestorePrivilege Restore files and directories
SeRemoteShutdownPrivilege Force shutdown from a remote system
SePrintOperatorPrivilege Manage printers
SeAddUsersPrivilege Add users and groups to the domain
SeDiskOperatorPrivilege Manage disk shares
SeSecurityPrivilege System security
```

##### Granting privileges

To grant a privilege to an account or group, use the `net rpc rights grant` command.

For example, grant the `SePrintOperatorPrivilege` privilege to the `*DOMAIN*\printadmin` group:

```
# **net rpc rights grant "*DOMAIN*\printadmin" SePrintOperatorPrivilege -U "*DOMAIN*\administrator"**
Enter *DOMAIN*\administrator's password:
Successfully granted rights.
```

##### Revoking privileges

To revoke a privilege from an account or group, use the `net rpc rights revoke` command.

For example, to revoke the `SePrintOperatorPrivilege` privilege from the `*DOMAIN*\printadmin` group:

```
# **net rpc rights remoke "*DOMAIN*\printadmin" SePrintOperatorPrivilege -U "*DOMAIN*\administrator"**
Enter *DOMAIN*\administrator's password:
Successfully revoked rights.
```

### 1.20.4. Using the net user command

The `net user` command enables you to perform the following actions on an AD DC or NT4 PDC:

- List all user accounts
- Add users
- Remove Users

Note

Specifying a connection method, such as `ads` for AD domains or `rpc` for NT4 domains, is only required when you list domain user accounts. Other user-related subcommands can auto-detect the connection method.

Pass the `-U *user_name*` parameter to the command to specify a user that is allowed to perform the requested action.

##### Listing domain user accounts

To list all users in an AD domain:

```
# **net ads user -U "*DOMAIN*\administrator"**
```

To list all users in an NT4 domain:

```
# **net rpc user -U "*DOMAIN*\administrator"**
```

##### Adding a user account to the domain

On a Samba domain member, you can use the `net user add` command to add a user account to the domain.

For example, add the `user` account to the domain:

1.

Add the account:

```
# **net user add *user* *password* -U "*DOMAIN*\administrator"**
User *user* added
```

2.

Optionally, use the remote procedure call (RPC) shell to enable the account on the AD DC or NT4 PDC. For example:

```
# **net rpc shell -U *DOMAIN*\administrator -S *DC_or_PDC_name***
Talking to domain DOMAIN (*S-1-5-21-1424831554-512457234-5642315751*)

net rpc> user edit disabled *user*: no
Set *user*'s disabled flag from [yes] to [no]

net rpc> exit
```

##### Deleting a user account from the domain

On a Samba domain member, you can use the `net user delete` command to remove a user account from the domain.

For example, to remove the `user` account from the domain:

```
# **net user delete *user* -U "*DOMAIN*\administrator"**
User *user* deleted
```

### 1.20.5. Using the rpcclient utility

The `rpcclient` utility enables you to manually execute client-side Microsoft Remote Procedure Call (MS-RPC) functions on a local or remote SMB server. However, most of the features are integrated into separate utilities provided by Samba. Use `rpcclient` only for testing MS-PRC functions.

**Prerequisites**

- The `samba-client` package is installed.

##### Examples

For example, you can use the `rpcclient` utility to:

-

Manage the printer Spool Subsystem (SPOOLSS).

**Example 1.7. Assigning a Driver to a Printer**

```
# **rpcclient *server_name* -U "*DOMAIN*\administrator" -c 'setdriver "*printer_name*" "*driver_name*"'**
Enter *DOMAIN*\administrators password:
Successfully set *printer_name* to driver *driver_name*.
```

-

Retrieve information about an SMB server.

**Example 1.8. Listing all File Shares and Shared Printers**

```
# **rpcclient *server_name* -U "*DOMAIN*\administrator" -c 'netshareenum'**
Enter *DOMAIN*\administrators password:
netname: *Example_Share*
remark:
path: *C:\srv\samba\example_share\*
password:
netname: *Example_Printer*
remark:
path: *C:\var\spool\samba\*
password:
```

-

Perform actions using the Security Account Manager Remote (SAMR) protocol.

**Example 1.9. Listing Users on an SMB Server**

```
# **rpcclient *server_name* -U "*DOMAIN*\administrator" -c 'enumdomusers'**
Enter *DOMAIN*\administrators password:
user:[*user1*] rid:[*0x3e8*]
user:[*user2*] rid:[*0x3e9*]
```

If you run the command against a standalone server or a domain member, it lists the users in the local database. Running the command against an AD DC or NT4 PDC lists the domain users.

**Additional resources**

- `rpcclient(1)` man page

### 1.20.6. Using the samba-regedit application

Certain settings, such as printer configurations, are stored in the registry on the Samba server. You can use the ncurses-based `samba-regedit` application to edit the registry of a Samba server.

**Prerequisites**

- The `samba-client` package is installed.

**Procedure**

To start the application, enter:

```
# **samba-regedit**
```

Use the following keys:

- Cursor up and cursor down: Navigate through the registry tree and the values.
- **Enter**: Opens a key or edits a value.
- **Tab**: Switches between the `Key` and `Value` pane.
- **Ctrl**+**C**: Closes the application.

### 1.20.7. Using the smbcontrol utility

The `smbcontrol` utility enables you to send command messages to the `smbd`, `nmbd`, `winbindd`, or all of these services. These control messages instruct the service, for example, to reload its configuration.

**Prerequisites**

- The `samba-common-tools` package is installed.

**Procedure**

- Reload the configuration of the `smbd`, `nmbd`, `winbindd` services by sending the `reload-config` message type to the `all` destination:

```
# **smbcontrol all reload-config**
```

**Additional resources**

- `smbcontrol(1)` man page

### 1.20.8. Using the smbpasswd utility

The `smbpasswd` utility manages user accounts and passwords in the local Samba database.

**Prerequisites**

- The `samba-common-tools` package is installed.

**Procedure**

1.

If you run the command as a user, `smbpasswd` changes the Samba password of the user who run the command. For example:

```
[user@server ~]$ **smbpasswd**
New SMB password: *password*
Retype new SMB password: *password*
```

2.

If you run `smbpasswd` as the `root` user, you can use the utility, for example, to:

-

Create a new user:

```
[root@server ~]# **smbpasswd -a *user_name***
New SMB password: ***password***
Retype new SMB password: ***password***
Added user *user_name*.
```

Note

Before you can add a user to the Samba database, you must create the account in the local operating system. See the [Adding a new user from the command line](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/managing-users-and-groups_configuring-basic-system-settings#adding-a-user-from-the-command-line_managing-users-from-the-command-line) section in the Configuring basic system settings guide.

-

Enable a Samba user:

```
[root@server ~]# **smbpasswd -e *user_name***
Enabled user *user_name*.
```

-

Disable a Samba user:

```
[root@server ~]# **smbpasswd -x *user_name***
Disabled user *user_name*
```

-

Delete a user:

```
[root@server ~]# **smbpasswd -x *user_name***
Deleted user *user_name*.
```

**Additional resources**

- `smbpasswd(8)` man page

### 1.20.9. Using the smbstatus utility

The `smbstatus` utility reports on:

- Connections per PID of each `smbd` daemon to the Samba server. This report includes the user name, primary group, SMB protocol version, encryption, and signing information.
- Connections per Samba share. This report includes the PID of the `smbd` daemon, the IP of the connecting machine, the time stamp when the connection was established, encryption, and signing information.
- A list of locked files. The report entries include further details, such as opportunistic lock (oplock) types

**Prerequisites**

- The `samba` package is installed.
- The `smbd` service is running.

**Procedure**

```
# **smbstatus**

Samba version 4.15.2
PID Username Group Machine Protocol Version Encryption Signing
....-------------------------------------------------------------------------------------------------------------------------
963 *DOMAIN*\administrator *DOMAIN*\domain users client-pc (ipv4:192.0.2.1:57786) SMB3_02 - AES-128-CMAC

Service pid Machine Connected at Encryption Signing:
....---------------------------------------------------------------------------
example 969 192.0.2.1 Thu Nov 1 10:00:00 2018 CEST - AES-128-CMAC

Locked files:
Pid Uid DenyMode Access R/W Oplock SharePath Name Time
....--------------------------------------------------------------------------------------------------------
969 10000 DENY_WRITE 0x120089 RDONLY LEASE(RWH) /srv/samba/example file.txt Thu Nov 1 10:00:00 2018
```

**Additional resources**

- `smbstatus(1)` man page

### 1.20.10. Using the smbtar utility

The `smbtar` utility backs up the content of an SMB share or a subdirectory of it and stores the content in a `tar` archive. Alternatively, you can write the content to a tape device.

**Prerequisites**

- The `samba-client` package is installed.

**Procedure**

-

Use the following command to back up the content of the `demo` directory on the `//server/example/` share and store the content in the `/root/example.tar` archive:

```
# **smbtar -s *server* -x *example* -u *user_name* -p *password* -t */root/example.tar***
```

**Additional resources**

- `smbtar(1)` man page

### 1.20.11. Using the wbinfo utility

The `wbinfo` utility queries and returns information created and used by the `winbindd` service.

**Prerequisites**

- The `samba-winbind-clients` package is installed.

**Procedure**

You can use `wbinfo`, for example, to:

-

List domain users:

```
# **wbinfo -u**
AD\administrator
AD\guest
...
```

-

List domain groups:

```
# **wbinfo -g**
AD\domain computers
AD\domain admins
AD\domain users
...
```

-

Display the SID of a user:

```
# **wbinfo --name-to-sid="AD\administrator"**
*S-1-5-21-1762709870-351891212-3141221786-500* SID_USER (1)
```

-

Display information about domains and trusts:

```
# **wbinfo --trusted-domains --verbose**
Domain Name DNS Domain Trust Type Transitive In Out
BUILTIN None Yes Yes Yes
*server* None Yes Yes Yes
*DOMAIN1* *domain1.example.com* None Yes Yes Yes
*DOMAIN2* *domain2.example.com* External No Yes Yes
```

**Additional resources**

- `wbinfo(1)` man page

## 1.21. Additional resources

- `smb.conf(5)` man page
- `/usr/share/docs/samba-version/` directory contains general documentation, example scripts, and LDAP schema files, provided by the Samba project
- [Setting up Samba and the Clustered Trivial Database (CDTB) to share directories stored on an GlusterFS volume](https://access.redhat.com/documentation/en-us/red_hat_gluster_storage/3.5/html/administration_guide/sect-smb)
- [Mounting an SMB Share on Red Hat Enterprise Linux](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/mounting-an-smb-share-on-red-hat-enterprise-linux_managing-file-systems)

# Chapter 2. Deploying an NFS server

By using the Network File System (NFS) protocol, remote users can mount shared directories over a network and use them as they were mounted locally. This enables you to consolidate resources onto centralized servers on the network.

## 2.1. Key features of minor NFSv4 versions

Each minor NFSv4 version brings enhancements aimed at improving performance and security. Use these improvements to utilize the full potential of NFSv4, ensuring efficient and reliable file sharing across networks.

**Key features of NFSv4.2**

Server-side copy Server-side copy is a capability of the NFS server to copy files on the server without transferring the data back and forth over the network. Sparse files Enables files to have one or more empty spaces, or gaps, which are unallocated or uninitialized data blocks consisting only of zeros. This enables applications to map out the location of holes in the sparse file. Space reservation Clients can reserve or allocate space on the storage server before writing data. This prevents the server from running out of space. Labeled NFS Enforces data access rights and enables SELinux labels between a client and a server for individual files on an NFS file system. Layout enhancements Provides functionality to enable Parallel NFS (pNFS) servers to collect better performance statistics.

**Key features of NFSv4.1**

Client-side support for pNFS The support of high-speed I/O to clustered servers enables you to store data on multiple machines, to provide direct access to data, and synchronization of updates to metadata. Sessions Sessions maintain the server’s state relative to the connections belonging to a client. These sessions provide improved performance and efficiency by reducing the overhead associated with establishing and terminating connections for each Remote Procedure Call (RPC) operation.

**Key features of NFSv4.0**

RPC and security The `RPCSEC_GSS` framework enhances RPC security. The NFSv4 protocol introduces a new operation for in-band security negotiation. This enables clients to query server policies for accessing file system resources securely. Procedure and operation structure NFS 4.0 introduces the `COMPOUND` procedure, which enables clients to merge multiple operations into a single request to reduce RPCs. File system model

NFS 4.0 retains the hierarchical file system model, treating files as byte streams and encoding names with UTF-8 for internationalization.

-

**File handle types**

With volatile file handles, servers can adjust to file system changes and enable clients to adapt as needed without requiring permanent file handles.

-

**Attribute types**

The file attribute structure includes required, recommended, and named attributes, each serving distinct purposes. Required attributes, derived from NFSv3, are essential for distinguishing file types, while recommended attributes, such as ACLs, provide enhanced access control.

-

**Multi-server namespace**

Namespaces span across multiple servers, simplify file system transfers based on attributes, support referrals, redundancy, and seamless server migration.

OPEN and CLOSE operations These operations can combine file lookup, creation, and semantic sharing at a single point and make the file access management more efficient. File locking File locking is part of the protocol, eliminating the need for RPC callbacks. File lock state is managed by the server under a lease-based model, where failure to renew the lease may result in state release by the server. Client caching and delegation Caching resembles previous versions, with client-determined timeouts for attribute and directory caching. Delegations in NFS 4.0 allow the server to assign certain responsibilities to the client, guaranteeing specific file sharing semantics and enabling local file operations without immediate server interaction.

## 2.2. The AUTH_SYS authentication method

The `AUTH_SYS` method, which is also known as `AUTH_UNIX`, is a client authentication mechanism. With `AUTH_SYS`, the client sends the User ID (UID) and Group ID (GID) of the user to the server to verify its identity and permissions when accessing files. It is considered less secure as it relies on the client-provided information, making it susceptible to unauthorized access if misconfigured.

Mapping mechanisms ensure that NFS clients can access files with the appropriate permissions on the server, even if the UID and GID assignments differ between systems. UIDs and GIDs are mapped between NFS client and server by the following mechanisms:

Direct mapping

UIDs and GIDs are directly mapped by NFS servers and clients between local and remote systems. This requires consistent UID and GID assignments across all systems participating in NFS file sharing. For example, a user with UID 1000 on a client can only access the files on a share that a user with UID 1000 on the server has access to.

For a simplified ID management in an NFS environment, administrators often rely on centralized services, such as LDAP or Network Information Service (NIS) to manage UID and GID mappings across multiple systems.

User and Group ID mapping NFS servers and clients can use the `idmapd` service to translate UIDs and GIDs between different systems for consistent identification and permission assignment.

## 2.3. The AUTH_GSS authentication method

Kerberos is a network authentication protocol that allows secure authentication for clients and servers over a non-secure network. It uses symmetric key cryptography and requires a trusted Key Distribution Center (KDC) to authenticate users and services.

Unlike `AUTH_SYS`, with the `RPCSEC_GSS` Kerberos mechanism, the server does not depend on the client to correctly represent which user is accessing the file. Instead, cryptography is used to authenticate users to the server, which prevents a malicious client from impersonating a user without having that user’s Kerberos credentials.

In the `/etc/exports` file, the `sec` option defines one or multiple methods of Kerberos security that the share should provide, and clients can mount the share with one of these methods. The `sec` option supports the following values:

- `sys`: no cryptographic protection (default)
- `krb5`: authentication only
- `krb5i`: authentication and integrity protection
- `krb5p`: authentication, integrity checking, and traffic encryption

Note that the more cryptographic functionality a method provides, the lower is the performance.

## 2.4. File permissions on exported file systems

File permissions on exported file systems determine access rights to files and directories for clients accessing them over NFS.

Once the NFS file system is mounted by a remote host, the only protection each shared file has is its file system permissions. If two users that share the same User ID (UID) value mount the same NFS file system on different client systems, they can modify each other’s files.

NFS treats the `root` user on the client as equivalent to the `root` user on the server. However, by default, the NFS server maps `root` to the `nobody` account when accessing an NFS share. The `root_squash` option controls this behavior.

**Additional resources**

- `exports(5)` man page

## 2.5. Services required on an NFS server

Red Hat Enterprise Linux (RHEL) uses a combination of a kernel module and user-space processes to provide NFS file shares:

**Table 2.1. Services required on an NFS server**

| Service name | NFS versions | Description
|

`nfsd`

|

3, 4

|

The NFS kernel module that services requests for shared NFS file systems.

|

`rpcbind`

|

3

|

This process accepts port reservations from local remote procedure call (RPC) services, makes them available or advertised, allowing corresponding remote RPC services to access them. The `rpcbind` service responds to requests and sets up connections to the specified RPC service.

|

`rpc.mountd`

|

3, 4

|

This service processes `MOUNT` requests from NFSv3 clients, and NFSv4 servers use internal functions of this service.

It checks that the requested NFS share is currently exported by the NFS server and that the client is allowed to access it.

|

`rpc.nfsd`

|

3, 4

|

This process advertises explicit NFS versions and protocols the server defines. It works with the kernel to meet the dynamic demands of NFS clients, such as providing server threads each time an NFS client connects.

The `nfs-server` service starts this process.

|

`lockd`

|

3

|

This kernel module implements the Network Lock Manager (NLM) protocol, which enables clients to lock files on the server. RHEL loads the module automatically when the NFS server runs.

|

`rpc.rquotad`

|

3, 4

|

This service provides user quota information for remote users.

|

`rpc.idmapd`

|

4

|

This process provides NFSv4 client and server upcalls, which map between NFSv4 names (strings in the form of *`user@domain`*) and local user and group IDs.

|

`gssproxy`

|

3, 4

|

This service handles `krb5` authentication on behalf of `rpc.nfsd`.

|

`nfsdcld`

|

4

|

This service provides a NFSv4 client tracking daemon that prevents the server from granting lock reclaims when other clients have taken conflicting locks during a network partition combined with a server reboot.

|

`rpc.statd`

|

3

|

This service provides notification to other NFSv3 clients when the local host reboots, and to the kernel when a remote NFSv3 host reboots.

**Additional resources**

- `rpcbind(8)`, `rpc.mountd(8)`, `rpc.nfsd(8)`, `rpc.statd(8)`, `rpc.rquotad(8)`, `rpc.idmapd(8)`, `nfsdcld(8)` man pages

## 2.6. The /etc/exports configuration file

The `/etc/exports` file controls which directories the server exports. Each line contains an export point, a whitespace-separated list of clients that are allowed to mount the directory, and options for each of the clients:

```
<directory> <host_or_network_1>(<options_1>) <host_or_network_n>(<options_n>)...
```

The following are the individual parts of an `/etc/exports` entry:

**<export>** The directory that is being exported. **<host_or_network>** The host or network to which the export is being shared. For example, you can specify a hostname, an IP address, or an IP network. **<options>** The options for the host or network.

Adding a space between a client and options, changes the behavior. For example, the following lines do not have the same meaning:

```
/projects client.example.com(rw)
/projects client.example.com (rw)
```

In the first line, the server allows only `client.example.com` to mount the `/projects` directory in read-write mode, and no other hosts can mount the share. However, due to the space between `client.example.com` and `(rw)` in the second line, the server exports the directory to `client.example.com` in read-only mode (default setting), but all other hosts can mount the share in read-write mode.

The NFS server uses the following default settings for each exported directory:

**Table 2.2. Default options of entries in /etc/exports**

| Default setting | Description
|

`ro`

|

Exports the directory in read-only mode.

|

`sync`

|

The NFS server does not reply to requests before changes made by previous requests are written to disk.

|

`wdelay`

|

The server delays writing to the disk if it suspects another write request is pending..

|

`root_squash`

|

Prevents that the `root` user on clients has `root` permissions on an exported directory. With `root_squash` enabled, the NFS server maps access from `root` to the user `nobody`.

## 2.7. Configuring an NFSv4-only server

If you do not have any NFSv3 clients in your network, you can configure the NFS server to support only NFSv4 or specific minor protocol versions of it. Using only NFSv4 on the server reduces the number of ports that are open to the network.

**Procedure**

1.

Install the `nfs-utils` package:

```
# **dnf install nfs-utils**
```

2.

Edit the `/etc/nfs.conf` file, and make the following changes:

1.

Disable the `vers3` parameter in the `[nfsd]` section to disable NFSv3:

```
[nfsd]
vers3=n
```

2.

Optional: If you require only specific NFSv4 minor versions, uncomment all `vers4.<minor_version>` parameters and set them accordingly, for example:

```
[nfsd]
vers3=n
# vers4=y
vers4.0=n
vers4.1=n
vers4.2=y
```

With this configuration, the server provides only NFS version 4.2.

Important

If you require only a specific NFSv4 minor version, set only the parameters for the minor versions. Do not uncomment the `vers4` parameter to avoid an unpredictable activation or deactivation of minor versions. By default, the `vers4` parameter enables or disables all NFSv4 minor versions. However, this behavior changes if you set `vers4` in conjunction with other `vers` parameters.

3.

Disable all NFSv3-related services:

```
# **systemctl mask --now rpc-statd.service rpcbind.service rpcbind.socket**
```

4.

Optional: Create a directory that you want to share, for example:

```
# **mkdir -p */nfs/projects/***
```

If you want to share an existing directory, skip this step.

5.

Set the permissions you require on the `/nfs/projects/` directory:

```
# **chmod 2770 /nfs/projects/**
# **chgrp users /nfs/projects/**
```

These commands set write permissions for the `users` group on the `/nfs/projects/` directory and ensure that the same group is automatically set on new entries created in this directory.

6.

Add an export point to the `/etc/exports` file for each directory that you want to share:

```
/nfs/projects/ 192.0.2.0/24(rw) 2001:db8::/32(rw)
```

This entry shares the `/nfs/projects/` directory to be accessible with read and write access to clients in the `192.0.2.0/24` and `2001:db8::/32` subnets.

7.

Open the relevant ports in `firewalld`:

```
# **firewall-cmd --permanent --add-service nfs**
# **firewall-cmd --reload**
```

8.

Enable and start the NFS server:

```
# **systemctl enable --now nfs-server**
```

**Verification**

-

On the server, verify that the server provides only the NFS versions that you have configured:

```
# **cat /proc/fs/nfsd/versions**
-3 +4 -4.0 -4.1 +4.2
```

-

On a client, perform the following steps:

1.

Install the `nfs-utils` package:

```
# **dnf install nfs-utils**
```

2.

Mount an exported NFS share:

```
# **mount *server.example.com:/nfs/projects/* */mnt/***
```

3.

As a user which is a member of the `users` group, create a file in `/mnt/`:

```
# **touch */mnt/file***
```

4.

List the directory to verify that the file was created:

```
# **ls -l */mnt/***
total 0
-rw-r--r--. 1 demo users 0 Jan 16 14:18 file
```

## 2.8. Configuring an NFSv3 server with optional NFSv4 support

In a network which still uses NFSv3 clients, configure the server to provide shares by using the NFSv3 protocol. If you also have newer clients in your network, you can, additionally, enable NFSv4. By default, Red Hat Enterprise Linux NFS clients use the latest NFS version that the server provides.

**Procedure**

1.

Install the `nfs-utils` package:

```
# **dnf install nfs-utils**
```

2.

Optional: By default, NFSv3 and NFSv4 are enabled. If you do not require NFSv4 or only specific minor versions, uncomment all `vers4.<minor_version>` parameters and set them accordingly:

```
[nfsd]
# vers3=y
# vers4=y
vers4.0=n
vers4.1=n
vers4.2=y
```

With this configuration, the server provides only the NFS version 3 and 4.2.

Important

If you require only a specific NFSv4 minor version, set only the parameters for the minor versions. Do not uncomment the `vers4` parameter to avoid an unpredictable activation or deactivation of minor versions. By default, the `vers4` parameter enables or disables all NFSv4 minor versions. However, this behavior changes if you set `vers4` in conjunction with other `vers` parameters.

3.

By default, NFSv3 RPC services use random ports. To enable a firewall configuration, configure fixed port numbers in the `/etc/nfs.conf` file:

1.

In the `[lockd]` section, set a fixed port number for the `nlockmgr` RPC service, for example:

```
[lockd]
port=*5555*
```

With this setting, the service automatically uses this port number for both the UDP and TCP protocol.

2.

In the `[statd]` section, set a fixed port number for the `rpc.statd` service, for example:

```
[statd]
port=*6666*
```

With this setting, the service automatically uses this port number for both the UDP and TCP protocol.

4.

Optional: Create a directory that you want to share, for example:

```
# **mkdir -p */nfs/projects/***
```

If you want to share an existing directory, skip this step.

5.

Set the permissions you require on the `/nfs/projects/` directory:

```
# **chmod 2770 /nfs/projects/**
# **chgrp users /nfs/projects/**
```

These commands set write permissions for the `users` group on the `/nfs/projects/` directory and ensure that the same group is automatically set on new entries created in this directory.

6.

Add an export point to the `/etc/exports` file for each directory that you want to share:

```
/nfs/projects/ 192.0.2.0/24(rw) 2001:db8::/32(rw)
```

This entry shares the `/nfs/projects/` directory to be accessible with read and write access to clients in the `192.0.2.0/24` and `2001:db8::/32` subnets.

7.

Open the relevant ports in `firewalld`:

```
# **firewall-cmd --permanent --add-service={nfs,rpc-bind,mountd}**
# **firewall-cmd --permanent --add-port={*5555*/tcp,*5555*/udp,*6666*/tcp,*6666*/udp}**
# **firewall-cmd --reload**
```

8.

Enable and start the NFS server:

```
# **systemctl enable --now rpc-statd nfs-server**
```

**Verification**

-

On the server, verify that the server provides only the NFS versions that you have configured:

```
# **cat /proc/fs/nfsd/versions**
+3 +4 -4.0 -4.1 +4.2
```

-

On a client, perform the following steps:

1.

Install the `nfs-utils` package:

```
# **dnf install nfs-utils**
```

2.

Mount an exported NFS share:

```
# **mount -o vers=<version> *server.example.com:/nfs/projects/* */mnt/***
```

3.

Verify that the share was mounted with the specified NFS version:

```
# **mount | grep "*/mnt*"**
server.example.com:/nfs/projects/ on /mnt type nfs (rw,relatime,**vers=3**,...
```

4.

As a user which is a member of the `users` group, create a file in `/mnt/`:

```
# **touch */mnt/file***
```

5.

List the directory to verify that the file was created:

```
# **ls -l */mnt/***
total 0
-rw-r--r--. 1 demo users 0 Jan 16 14:18 file
```

## 2.9. Enabling quota support on an NFS server

If you want to restrict the amount of data a user or a group can store, you can configure quotas on the file system. On an NFS server, the `rpc-rquotad` service ensures that the quota is also applied to users on NFS clients.

**Prerequisites**

- The NFS server is running and configured.
- Quotas have been configured on the [ext](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/limiting-storage-space-usage-on-ext4-with-quotas_managing-file-systems#doc-wrapper) or [XFS](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/assembly_limiting-storage-space-usage-on-xfs-with-quotas_managing-file-systems) file system.

**Procedure**

1.

Verify that quotas are enabled on the directories that you export:

-

For ext file system, enter:

```
# **quotaon -p */nfs/projects/***
group quota on /nfs/projects (/dev/sdb1) is on
user quota on /nfs/projects (/dev/sdb1) is on
project quota on /nfs/projects (/dev/sdb1) is off
```

-

For an XFS file system, enter:

```
# **findmnt */nfs/projects***
TARGET SOURCE FSTYPE OPTIONS
/nfs/projects /dev/sdb1 xfs rw,relatime,seclabel,attr2,inode64,logbufs=8,logbsize=32k,**usrquota,grpquota**
```

2.

Install the `quota-rpc` package:

```
# **dnf install rpc-quotad**
```

3.

Optional. By default, the quota RPC service runs on port 875. If you want to run the service on a different port, append `-p <port_number>` to the `RPCRQUOTADOPTS` variable in the `/etc/sysconfig/rpc-rquotad` file:

```
RPCRQUOTADOPTS="-p __<port_number>__"
```

4.

Optional: By default, remote hosts can only read quotas. To allow clients to set quotas, append the `-S` option to the `RPCRQUOTADOPTS` variable in the `/etc/sysconfig/rpc-rquotad` file:

```
RPCRQUOTADOPTS="-S"
```

5.

Open the port in `firewalld`:

```
# **firewall-cmd --permanent --add-port=*875*/udp**
# **firewall-cmd --reload**
```

6.

Enable and start the `rpc-quotad` service:

```
# **systemctl enable --now rpc-rquotad**
```

**Verification**

1.

On the client:

1.

Mount the exported share:

```
# **mount *server.example.com:/nfs/projects/ /mnt/***
```

2.

Display the quota. The command depends on the file system of the exported directory. For example:

-

To display the quota of a specific user on all mounted ext file systems, enter:

```
# **quota -u <user_name>**
Disk quotas for user demo (uid 1000):
Filesystem space quota limit grace files quota limit grace
server.example.com:/nfs/projects
0K 100M 200M 0 0 0
```

-

To display the user and group quota on an XFS file system, enter:

```
# **xfs_quota -x -c "report -h" */mnt/***
User quota on /nfs/projects (/dev/vdb1)
Blocks
User ID Used Soft Hard Warn/Grace
---------- ---------------------------------
root 0 0 0 00 [------]
demo 0 100M 200M 00 [------]
```

**Additional resources**

- `quota(1)` man page
- `xfs_quota(8)` man page

## 2.10. Enabling NFS over RDMA on an NFS server

Remote Direct Memory Access (RDMA) is a protocol that enables a client system to directly transfer data from the memory of a storage server into its own memory. This enhances storage throughput, decreases latency in data transfer between the server and client, and reduces CPU load on both ends. If both the NFS server and clients are connected over RDMA, clients can use NFSoRDMA to mount an exported directory.

**Prerequisites**

- The NFS service is running and configured
- An InfiniBand or RDMA over Converged Ethernet (RoCE) device is installed on the server.
- IP over InfiniBand (IPoIB) is configured on the server, and the InfiniBand device has an IP address assigned.

**Procedure**

1.

Install the `rdma-core` package:

```
# **dnf install rdma-core**
```

2.

If the package was already installed, verify that the `xprtrdma` and `svcrdma` modules in the `/etc/rdma/modules/rdma.conf` file are uncommented:

```
# NFS over RDMA client support
xprtrdma
# NFS over RDMA server support
svcrdma
```

3.

Optional. By default, NFS over RDMA uses port 20049. If you want to use a different port, set the `rdma-port` setting in the `[nfsd]` section of the `/etc/nfs.conf` file:

```
rdma-port=*<port>*
```

4.

Open the NFSoRDMA port in `firewalld`:

```
# **firewall-cmd --permanent --add-port={*20049*/tcp,*20049*/udp}**
# **firewall-cmd --reload**
```

Adjust the port numbers if you set a different port than 20049.

5.

Restart the `nfs-server` service:

```
# **systemctl restart nfs-server**
```

**Verification**

1.

On a client with InfiniBand hardware, perform the following steps:

1.

Install the following packages:

```
# **dnf install nfs-utils rdma-core**
```

2.

Mount an exported NFS share over RDMA:

```
# **mount -o rdma *server.example.com:/nfs/projects/ /mnt/***
```

If you set a port number other than the default (20049), pass `port=*<port_number>*` to the command:

```
# **mount -o rdma,port=<port_number> *server.example.com:/nfs/projects/ /mnt/***
```

3.

Verify that the share was mounted with the `rdma` option:

```
# **mount | grep "*/mnt*"**
server.example.com:/nfs/projects/ on /mnt type nfs (...,**proto=rdma**,...)
```

**Additional resources**

- [Configuring InfiniBand and RDMA networks](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_infiniband_and_rdma_networks)

## 2.11. Setting up an NFS server with Kerberos in a Red Hat Identity Management domain

If you use Red Hat Identity Management (IdM), you can join your NFS server to the IdM domain. This enables you to centrally manage users and groups and to use Kerberos for authentication, integrity protection, and traffic encryption.

**Prerequisites**

- The NFS server is [enrolled](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/installing_identity_management/assembly_installing-an-idm-client_installing-identity-management) in a Red Hat Identity Management (IdM) domain.
- The NFS server is running and configured.

**Procedure**

1.

Obtain a kerberos ticket as an IdM administrator:

```
# **kinit admin**
```

2.

Create a `nfs/<FQDN>` service principal:

```
# **ipa service-add *nfs/nfs_server.idm.example.com***
```

3.

Retrieve the `nfs` service principal from IdM, and store it in the `/etc/krb5.keytab` file:

```
# **ipa-getkeytab -s *idm_server.idm.example.com* -p *nfs/nfs_server.idm.example.com* -k /etc/krb5.keytab**
```

4.

Optional: Display the principals in the `/etc/krb5.keytab` file:

```
# **klist -k /etc/krb5.keytab**
Keytab name: FILE:/etc/krb5.keytab
KVNO Principal
---- --------------------------------------------------------------------------
1 nfs/nfs_server.idm.example.com@IDM.EXAMPLE.COM
1 nfs/nfs_server.idm.example.com@IDM.EXAMPLE.COM
1 nfs/nfs_server.idm.example.com@IDM.EXAMPLE.COM
1 nfs/nfs_server.idm.example.com@IDM.EXAMPLE.COM
7 host/nfs_server.idm.example.com@IDM.EXAMPLE.COM
7 host/nfs_server.idm.example.com@IDM.EXAMPLE.COM
7 host/nfs_server.idm.example.com@IDM.EXAMPLE.COM
7 host/nfs_server.idm.example.com@IDM.EXAMPLE.COM
```

By default, the IdM client adds the host principal to the `/etc/krb5.keytab` file when you join the host to the IdM domain. If the host principal is missing, use the `**ipa-getkeytab -s** *idm_server.idm.example.com* **-p** *host/nfs_server.idm.example.com* **-k /etc/krb5.keytab**` command to add it.

5.

Use the `ipa-client-automount` utility to configure mapping of IdM IDs:

```
# **ipa-client-automount**
Searching for IPA server...
IPA server: DNS discovery
Location: default
Continue to configure the system with these values? [no]: **yes**
Configured /etc/idmapd.conf
Restarting sssd, waiting for it to become available.
Started autofs
```

6.

Update your `/etc/exports` file, and add the Kerberos security method to the client options. For example:

```
/nfs/projects/ 192.0.2.0/24(rw,**sec=krb5i**)
```

If you want that your clients can select from multiple security methods, specify them separated by colons:

```
/nfs/projects/ 192.0.2.0/24(rw,**sec=krb5:krb5i:krb5p**)
```

7.

Reload the exported file systems:

```
# **exportfs -r**
```

# Legal Notice

Copyright © 2024 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.

###

- [Downloads](https://access.redhat.com/downloads/)
- [Subscriptions](https://access.redhat.com/management)
- [Support Cases](https://access.redhat.com/support)
- [Customer Service](https://access.redhat.com/support/customer-service)
- [Product Documentation](https://access.redhat.com/documentation)

### Help

- [Contact Customer Portal](https://access.redhat.com/support/contact/)
- [Customer Portal FAQ](https://access.redhat.com/articles/33844)
- [Log-in Assistance](https://access.redhat.com/help/login_assistance)

### Site Info

- [Trust Red Hat](https://www.redhat.com/en/trust)
- [Browser Support Policy](https://www.redhat.com/en/about/browser-support)
- [Accessibility](https://www.redhat.com/en/about/digital-accessibility)
- [Awards and Recognition](https://access.redhat.com/recognition/)
- [Colophon](https://access.redhat.com/help/colophon/)

### Related Sites

- [redhat.com](https://www.redhat.com/)
- [developers.redhat.com](http://developers.redhat.com/)
- [connect.redhat.com](https://connect.redhat.com/)
- [cloud.redhat.com](https://cloud.redhat.com/)

### Systems Status

-

### About

- [Red Hat Subscription Value](https://access.redhat.com/subscription-value)
- [About Red Hat](https://www.redhat.com/about/)
- [Red Hat Jobs](http://jobs.redhat.com)

### Red Hat legal and privacy links

- [About Red Hat](https://redhat.com/en/about/company)
- [Jobs](https://redhat.com/en/jobs)
- [Events](https://redhat.com/en/events)
- [Locations](https://redhat.com/en/about/office-locations)
- [Contact Red Hat](https://redhat.com/en/contact)
- [Red Hat Blog](https://redhat.com/en/blog)
- [Diversity, equity, and inclusion](https://redhat.com/en/about/our-culture/diversity-equity-inclusion)
- [Cool Stuff Store](https://coolstuff.redhat.com/)
- [Red Hat Summit](https://www.redhat.com/en/summit)

Copyright © 2024 Red Hat, Inc.

### Red Hat legal and privacy links

- [Privacy statement](https://redhat.com/en/about/privacy-policy)
- [Terms of use](https://redhat.com/en/about/terms-use)
- [All policies and guidelines](https://redhat.com/en/about/all-policies-guidelines)
- [Digital accessibility](https://redhat.com/en/about/digital-accessibility)
-
