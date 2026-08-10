---
title: "Configuring and managing cloud-init for RHEL 9 Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-41
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_managing_cloud-init_for_rhel_9/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge The following list of modules is **not** supported by Red Hat: **Table 3.3. Modules not supported** | Module | apt_configure | apt_pipeline | byobu | chef | emit_upstart | grub_dpkg | ubuntu_init_switch 3.4. The defau"
---

# Configuring and managing cloud-init for RHEL 9 Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_managing_cloud-init_for_rhel_9/index (capture: 2024-05-22, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_and_managing_cloud-init_for_rhel_9/index (RHEL 9 documentation (html-single), fetched 2024-05-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

The following list of modules is **not** supported by Red Hat:

**Table 3.3. Modules not supported**

| Module
|

apt_configure

|

apt_pipeline

|

byobu

|

chef

|

emit_upstart

|

grub_dpkg

|

ubuntu_init_switch

## 3.4. The default cloud.cfg file

The `/etc/cloud/cloud.cfg` file lists the modules comprising the basic configuration for `cloud-init`.

The modules in the file are the default modules for `cloud-init`. You can configure the modules for your environment or remove modules you do not need. Modules that are included in `cloud.cfg` do not necessarily do anything by being listed in the file. You need to configure them individually if you want them to perform actions during one of the `cloud-init` phases.

The `cloud.cfg` file provides the chronology for running individual modules. You can add additional modules to `cloud.cfg` as long as Red Hat supports the modules you want to add.

The default contents of the file for Red Hat Enterprise Linux (RHEL) are as follows:

Note

- Modules run in the order given in `cloud.cfg`. You typically do not change this order.
- The `cloud.cfg` directives can be overridden by user data.
- When running `cloud-init` manually, you can override `cloud.cfg` with command line options.
- Each module includes its own configuration options, where you can add specific information.
- To ensure optimal functionality of the configuration, prefer using module names with underscores (`_`) rather than dashes (`-`).

```
users: 1
- default

disable_root: true 2
resize_rootfs_tmp: /dev
ssh_pwauth: false 3

mount_default_fields: [~, ~, 'auto', 'defaults,nofail,x-systemd.requires=cloud-init.service', '0', '2'] 4
ssh_deletekeys: true 5
ssh_genkeytypes: ['rsa', 'ecdsa', 'ed25519'] 6
syslog_fix_perms: ~ 7
disable_vmware_customization: false 8

cloud_init_modules: 9
- migrator
- seed_random
- bootcmd
- write_files
- growpart
- resizefs
- disk_setup
- mounts
- set_hostname
- update_hostname
- update_etc_hosts
- ca_certs
- rsyslog
- users_groups
- ssh

cloud_config_modules: 10
- ssh_import_id
- locale
- set_passwords
- rh_subscription
- spacewalk
- yum_add_repo
- ntp
- timezone
- disable_ec2_metadata
- runcmd

cloud_final_modules: 11
- package_update_upgrade_install
- write_files_deferred
- puppet
- chef
- ansible
- mcollective
- salt_minion
- reset_rmc
- rightscale_userdata
- scripts_vendor
- scripts_per_once
- scripts_per_boot
- scripts_per_instance
- scripts_user
- ssh_authkey_fingerprints
- keys_to_console
- install_hotplug
- phone_home
- final_message
- power_state_change

system_info:
default_user: 12
name: cloud-user
lock_passwd: true
gecos: Cloud User
groups: [adm, systemd-journal]
sudo: ["ALL=(ALL) NOPASSWD:ALL"]
shell: /bin/bash
distro: rhel 13
network:
renderers: ['sysconfig', 'eni', 'netplan', 'network-manager', 'networkd']
paths:
cloud_dir: /var/lib/cloud 14
templates_dir: /etc/cloud/templates 15
ssh_svcname: sshd 16

# vim:syntax=yaml
```

1 Specifies the default user for the system. Refer to [Users and Groups](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#users-and-groups) for more information. 2 Enables or disables root login. Refer to [Authorized Keys](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#authorized-keys) for more information. 3 Specifies whether `ssh` is configured to accept password authentication. Refer to [Set Passwords](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#set-passwords) for more information. 4 Configures mount points; must be a list containing six values. Refer to [Mounts](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#mounts) for more information. 5 Specifies whether to remove default host SSH keys. Refer to [Host Keys](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#host-keys) for more information. 6 Specifies key types to generate. Refer to [Host Keys](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#host-keys) for more information. Note that for RHEL 8.4 and earlier, the default value of this line is `~`. 7 `cloud-init` runs at multiple stages of boot. Set this option so that `cloud-init` can log all stages to its log file. Find more information about this option in the `cloud-config.txt` file in the `usr/share/doc/cloud-init/examples` directory. 8 Enables or disables VMware vSphere customization 9 The modules in this section are services that run when the `cloud-init` service starts, early in the boot process. 10 These modules run during `cloud-init` configuration, after initial boot. 11 These modules run in the final phase of `cloud-init`, after the configuration finishes. 12 Specifies details about the default user. Refer to [Users and Groups](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#users-and-groups) for more information. 13 Specifies the distribution 14 Specifies the main directory that contains `cloud-init`-specific subdirectories. Refer to [Directory layout](https://cloudinit.readthedocs.io/en/latest/development/dir_layout.html) for more information. 15 Specifies where templates reside 16 The name of the SSH service

**Additional resources**

- [Modules](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#modules)

## 3.5. The cloud.cfg.d directory

`cloud-init` acts upon directives that you provide and configure. Typically, those directives are included in the `cloud.cfg.d` directory.

Note

While you can configure modules by adding user data directives within the `cloud.cfg` file, as a best practice consider leaving `cloud.cfg` unmodified. Add your directives to the `/etc/cloud/cloud.cfg.d` directory. Adding directives to this directory can make future modifications and upgrades easier.

There are multiple ways to add directives. You can include directives in a file named `*.cfg`, which includes the heading `#cloud-config`. Typically, the directory would contain multiple `*cfg` files. There are other options for adding directives, for example, you can add a user data script. Refer to [User-Data Formats](https://cloudinit.readthedocs.io/en/latest/topics/format.html) for more information.

**Additional resources**

- [Cloud config examples](https://cloudinit.readthedocs.io/en/latest/topics/examples.html#cloud-config-examples)

## 3.6. The default 05_logging.cfg file

The `05_logging.cfg` file sets logging information for `cloud-init`. The `/etc/cloud/cloud.cfg.d` directory includes this file, along with other `cloud-init` directives that you add.

`cloud-init` uses the logging configuration in `05_logging.cfg` by default. The default contents of the file for Red Hat Enterprise Linux (RHEL) are as follows:

```
## This yaml formatted config file handles setting
## logger information. The values that are necessary to be set
## are seen at the bottom. The top '_log' are only used to remove
## redundancy in a syslog and fallback-to-file case.
##
## The 'log_cfgs' entry defines a list of logger configs
## Each entry in the list is tried, and the first one that
## works is used. If a log_cfg list entry is an array, it will
## be joined with '\n'.
_log:
- &log_base |
[loggers]
keys=root,cloudinit

[handlers]
keys=consoleHandler,cloudLogHandler

[formatters]
keys=simpleFormatter,arg0Formatter

[logger_root]
level=DEBUG
handlers=consoleHandler,cloudLogHandler

[logger_cloudinit]
level=DEBUG
qualname=cloudinit
handlers=
propagate=1

[handler_consoleHandler]
class=StreamHandler
level=WARNING
formatter=arg0Formatter
args=(sys.stderr,)

[formatter_arg0Formatter]
format=%(asctime)s - %(filename)s[%(levelname)s]: %(message)s

[formatter_simpleFormatter]
format=[CLOUDINIT] %(filename)s[%(levelname)s]: %(message)s
- &log_file |
[handler_cloudLogHandler]
class=FileHandler
level=DEBUG
formatter=arg0Formatter
args=('/var/log/cloud-init.log',)
- &log_syslog |
[handler_cloudLogHandler]
class=handlers.SysLogHandler
level=DEBUG
formatter=simpleFormatter
args=("/dev/log", handlers.SysLogHandler.LOG_USER)

log_cfgs:
# Array entries in this list will be joined into a string
# that defines the configuration.
#
# If you want logs to go to syslog, uncomment the following line.
# - [ *log_base, *log_syslog ]
#
# The default behavior is to just log to a file.
# This mechanism that does not depend on a system service to operate.
- [ *log_base, *log_file ]
# A file path can also be used.
# - /etc/log.conf

# This tells cloud-init to redirect its stdout and stderr to
# 'tee -a /var/log/cloud-init-output.log' so the user can see output
# there without needing to look on the console.
output: {all: '| tee -a /var/log/cloud-init-output.log'}
```

**Additional resources**

- [Logging](https://cloudinit.readthedocs.io/en/latest/development/logging.html)

## 3.7. The cloud-init /var/lib/cloud directory layout

When `cloud-init` first runs, it creates a directory layout that includes information about your instance and `cloud-init` configuration.

The directory can include optional directories, such as `/scripts/vendor`.

The following is a sample directory layout for `cloud-init`:

```
/var/lib/cloud/
- data/
- instance-id
- previous-instance-id
- previous-datasource
- previous-hostname
- result.json
- set-hostname
- status.json
- handlers/
- instance
- boot-finished
- cloud-config.txt
- datasource
- handlers/
- obj.pkl
- scripts/
- sem/
- user-data.txt
- user-data.txt.i
- vendor-data.txt
- vendor-data.txt.i
- instances/
f111ee00-0a4a-4eea-9c17-3fa164739c55/
- boot-finished
- cloud-config.txt
- datasource
- handlers/
- obj.pkl
- scripts/
- sem/
- user-data.txt
- user-data.txt.i
- vendor-data.txt
- vendor-data.txt.i
- scripts/
- per-boot/
- per-instance/
- per-once/
- vendor/
- seed/
- sem/
- config_scripts_per_once.once
```

**Additional resources**

- [Directory layout](https://cloudinit.readthedocs.io/en/latest/development/dir_layout.html)

# Chapter 4. Configuring cloud-init

By using `cloud-init`, you can perform a variety of configuration tasks.

Your `cloud-init` configuration can require that you add directives to the `cloud.cfg` file and the `cloud.cfg.d` directory. Alternatively, your specific data source might require that you add directives to files, such as a user data file and a metadata file. A data source might require that you upload your directives to an HTTP server. Check the requirements of your data source and add directives accordingly.

## 4.1. Creating a virtual machine that includes cloud-init for a NoCloud datasource

To create a new virtual machine (VM) that includes `cloud-init`, create a `meta-data` file and a `user-data` file.

- The `meta-data` file includes instance details.
- The `user-data` file includes information to create a user and grant access.

Include these files in a new ISO image, and attach the ISO file to a new VM created from a KVM Guest Image. In this scenario, the datasource is NoCloud.

**Procedure**

1.

Create a directory named `cloudinitiso` and set is as your working directory:

```
$ **mkdir cloudinitiso**
$ **cd cloudinitiso**
```

2.

Create the `meta-data` file and add the following information:

```
instance-id: citest
local-hostname: citest-1
```

3.

Create the `user-data` file and add the following information:

```
#cloud-config
password: cilogon
chpasswd: {expire: False}
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AAA...fhHQ== sample@redhat.com
```

Note

The last line of the `user-data` file references an SSH public key. Find your SSH public keys in `~/.ssh/id_rsa.pub`. When trying this sample procedure, modify the line to include one of your public keys.

4.

Use the `genisoimage` command to create an ISO image that includes `user-data` and `meta-data`:

```
# **genisoimage -output ciiso.iso -volid cidata -joliet -rock user-data meta-data**

I: -input-charset not specified, using utf-8 (detected in locale settings)
Total translation table size: 0
Total rockridge attributes bytes: 331
Total directory bytes: 0
Path table size(bytes): 10
Max brk space used 0
183 extents written (0 MB)
```

5. Download a KVM Guest Image from the Red Hat Customer Portal to the `/var/lib/libvirt/images` directory.
6.

Create a new VM from the KVM Guest Image using the `virt-install` utility and attach the downloaded image to the existing image:

```
# **virt-install \**
**--memory 4096 \**
**--vcpus 4 \**
**--name mytestcivm \**
**--disk /var/lib/libvirt/images/rhel-8.1-x86_64-kvm.qcow2,device=disk,bus=virtio,format=qcow2 \**
**--disk /home/sample/cloudinitiso/ciiso.iso,device=cdrom \**
**--os-type Linux \**
**--os-variant rhel9.0 \**
**--virt-type kvm \**
**--graphics none \**
**--import**
```

7.

Log on to your image with username `cloud-user` and password `cilogon`:

```
citest-1 login: cloud-user
Password:
[cloud-user@citest-1 ~]$
```

**Verification**

-

Check the `cloud-init` status to confirm that the utility has completed its defined tasks:

```
[cloud-user@citest-1 instance]$ **cloud-init status**
status: done
```

-

The `cloud-init` utility creates the `cloud-init` directory layout under `/var/lib/cloud` when it runs, and it updates or changes certain directory contents based upon the directives you have specified.

For example, you can confirm that the datasource is `NoCloud` by checking the datasource file.

```
$ **cd /var/lib/cloud/instance**
$ **cat datasource**
DataSourceNoCloud: DataSourceNoCloud [seed=/dev/sr0][dsmode=net]
```

-

`cloud-init` copies user-data into `/var/lib/cloud/instance/user-data.txt`:

```
$ **cat user-data.txt**
#cloud-config
password: cilogon
chpasswd: {expire: False}
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AAA...fhHQ== sample@redhat.com
```

Note

For OpenStack, the [Creating and managing instances](https://access.redhat.com/documentation/en-us/red_hat_openstack_platform/17.0/html/creating_and_managing_instances/index) includes information for configuring an instance using `cloud-init`. See [Creating a customized instance](https://access.redhat.com/documentation/en-us/red_hat_openstack_platform/17.0/html/creating_and_managing_instances/assembly_creating-a-customized-instance_instances) for specific procedures.

**Additional resources**

- [Upstream documentation for the NoCloud data source](https://cloudinit.readthedocs.io/en/22.4.2/topics/datasources/nocloud.html)

## 4.2. Expiring a cloud user password with cloud-init

To force `cloud-user` to change the `cloud-user` password at the first login, you can set their password as expired.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Change the line `chpasswd: {expire: False}` to `chpasswd: {expire: True}`:

```
#cloud-config
password: mypassword
chpasswd: {expire: True}
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AAA...SDvz user1@yourdomain.com
- ssh-rsa AAB...QTuo user2@yourdomain.com
```

This works to expire the password because `password` and `chpasswd` operate on the default user unless you indicate otherwise.

Note

This is a global setting. When you set `chpasswd` to `True`, all users you create need to change their passwords when they log in.

## 4.3. Changing a default user name with cloud-init

You can change the default user name to something other than `cloud-user`.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Add the line `user: <username>`, replacing <username> with the new default user name:

```
#cloud-config
user: username
password: mypassword
chpasswd: {expire: False}
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AAA...SDvz user1@yourdomain.com
- ssh-rsa AAB...QTuo user2@yourdomain.com
```

## 4.4. Setting a root password with cloud-init

To set the root password, create a user list.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Create a user list in the `chpasswd` section of the file:

Note

White space is significant. Do not include white space before or after the colon in your user list. If you include white space, the password is set with a space in it.

```
#cloud-config
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AAA...SDvz user1@yourdomain.com
- ssh-rsa AAB...QTuo user2@yourdomain.com
chpasswd:
list: |
root:myrootpassword
cloud-user:mypassword
expire: False
```

Note

If you use this method to set the user password, you must set *all passwords* in this section.

## 4.5. Managing Red Hat subscriptions with cloud-init

You can use the `rh_subscription` directive to register your system. For each subscription, you need to edit user data.

**Example 1**

-

You can use the `auto-attach` and `service-level` options:

Under `rh_subscription`, add your `username` and `password`, set `auto-attach` to `True`, and set `service-level` to `self-support`.

```
rh_subscription:
username: sample@redhat.com
password: 'mypassword'
auto-attach: True
service-level: self-support
```

Note

The `service-level` option requires that you use the `auto-attach` option.

**Example 2**

-

You can use the `activation-key` and `org` options:

Under `rh_subscription`, add your `activation key` and `org` number and set `auto-attach` to `True`.

```
rh_subscription:
activation-key: example_key
org: 12345
auto-attach: True
```

**Example 3**

-

You can add a subscription pool:

Under `rh_subscription`, add your `username`, `password`, and pool number.

```
rh_subscription:
username: sample@redhat.com
password: 'password'
add-pool: XYZ01234567
```

Note

This sample is the equivalent of the `subscription-manager attach --pool=XYZ01234567` command.

**Example 4**

-

You can set a server host name in the `/etc/rhsm/rhsm.conf` file:

Under `rh_subscription`, add your `username`, `password`, `server-hostname`, and set `auto-attach` to `True`.

```
rh_subscription:
username: sample@redhat.com
password: 'password'
server-hostname: test.example.com
auto-attach: True
```

## 4.6. Adding users and user options with cloud-init

You create and describe users in a `users` section. You can modify the section to add more users to your initial system configuration, and you can set additional user options.

If you add the `users` section, you must also set the default user options in this section.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Add or modify the `users` section to add users.

- If you want `cloud-user` to be the default user created along with the other users you specify, ensure that you add `default` as the first entry in the section. If it is not the first entry, `cloud-user` is not created.
-

By default, users are labeled as `unconfined_u` if there is not an `selinux-user` value.

```
#cloud-config
users:
- default
- name: user2
gecos: User N. Ame
selinux-user: staff_u
groups: users,wheel
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AA..vz user@domain.com
chpasswd:
list: |
root:password
cloud-user:mypassword
user2:mypassword2
expire: False
```

Note

- The example places the user `user2` into two groups, `users` and `wheel`.

## 4.7. Running first boot commands with cloud-init

You can use the `runcmd` and `bootcmd` sections to execute commands during startup and initialization.

The `bootcmd` section executes early in the initialization process and by default runs on every boot. The `runcmd` section executes near the end of the process and is only executed during the first boot and initialization.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Add the sections for `bootcmd` and `runcmd`; include commands you want `cloud-init` to execute.

```
#cloud-config
users:
- default
- name: user2
gecos: User N. Ame
groups: users
chpasswd:
list: |
root:password
fedora:myfedpassword
user2:mypassword2
expire: False
bootcmd:
- echo New MOTD >> /etc/motd
runcmd:
- echo New MOTD2 >> /etc/motd
```

## 4.8. Adding additional sudoers with cloud-init

You can configure a user as a sudoer by adding a `sudo` and `groups` entry to the `users` section.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2. Add a `sudo` entry and specify the user access. For example, `sudo: ALL=(ALL) NOPASSWD:ALL` allows a user unrestricted user access.
3.

Add a `groups` entry and specify the groups that include the user:

```
#cloud-config
users:
- default
- name: user2
gecos: User D. Two
sudo: ["ALL=(ALL) NOPASSWD:ALL"]
groups: wheel,adm,systemd-journal
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AA...vz user@domain.com
chpasswd:
list: |
root:password
cloud-user:mypassword
user2:mypassword2
expire: False
```

## 4.9. Setting up a static networking configuration with cloud-init

You can set up network configuration with `cloud-init` by adding a `network-interfaces` section to the metadata.

Red Hat Enterprise Linux provides its default networking service through `NetworkManager`, a dynamic network control and configuration daemon that keeps network devices and connections up and active when they are available.

Your datasource might provide a network configuration. For details, see the `cloud-init` section [Network Configuration Sources](https://cloudinit.readthedocs.io/en/latest/topics/network-config.html#network-configuration-sources).

If you do not specify network configuration for `cloud-init` and have not disabled network configuration, `cloud-init` tries to determine if any attached devices have a connection. If it finds a connected device, it generates a network configuration that issues a DHCP request on the interface. Refer to the `cloud-init` documentation section [Fallback Network Configuration](https://cloudinit.readthedocs.io/en/latest/topics/network-config.html#fallback-network-configuration) for more information.

**Procedure**

The following example adds a static networking configuration.

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Add a `network-interfaces` section.

```
network:
version: 1
config:
- type: physical
name: eth0
subnets:
- type: static
address: 192.0.2.1/24
gateway: 192.0.2.254
```

Note

You can disable a network configuration by adding the following information to your metadata.

```
network:
config: disabled
```

**Additional resources**

- [Network Configuration](https://cloudinit.readthedocs.io/en/latest/topics/network-config.html)
- [NoCloud](https://cloudinit.readthedocs.io/en/latest/reference/datasources/nocloud.html)

## 4.10. Configuring only a root user with cloud-init

You can configure your user data so that you have a root user and no other users.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Create an entry for the user `root` in the `users` section.

The simple example that follows includes a `users` section with only the `name` option.

```
users:
- name: root
chpasswd:
list: |
root:password
expire: False
```

3.

Optionally, set up SSH keys for the root user.

```
users:
- name: root
ssh_pwauth: True
ssh_authorized_keys:
- ssh-rsa AA..vz user@domain.com
```

## 4.11. Setting up storage with container-storage-setup in cloud-init

You can set up storage by referencing the `container-storage-setup` utility within the `write_files` module.

**Procedure**

1.

Depending on the requirements of your datasource, edit the `user-data` file or add the following directive to the `cloud.cfg.d` directory:

Note

All user directives include `#cloud-config` at the top of the file so that `cloud-init` recognizes the file as containing user directives. When you include directives in the `cloud.cfg.d` directory, name the file `*.cfg`, and always include `#cloud-config` at the top of the file.

2.

Add or modify the `write_files` module to include the path to the `container-storage-setup` utility.

The following example sets the size of the root logical volume to 6 GB rather than the default 3 GB.

```
write_files:
- path: /etc/sysconfig/docker-storage-setup
permissions: 0644
owner: root
content: |
ROOT_SIZE=6G
```

Note

Prior to RHEL 7.4, **container-storage-setup** was called **docker-storage-setup**. If you are using OverlayFS for storage, as of RHEL 7.4 you can now use that type of file system with SELinux in enforcing mode.

## 4.12. Changing the system locale with cloud-init

You can configure the system location with the `locale` module.

**Procedure**

1. Depending on the requirements of your datasource, edit the `meta-data` file. You can also add the following directive to the `cloud.cfg` file or the `cloud.cfg.d` directory:
2. Add the `locale` directive, specifying the location. The following sample sets the `locale` to `ja_JP` (Japan) with `UTF-8` encoding.

```
#cloud-config
locale: ja_JP.UTF-8
```

**Additional resources**

- [Set system locale](https://cloudinit.readthedocs.io/en/latest/topics/modules.html#locale)

## 4.13. cloud-init and shell scripts

You can add list values or string values to `bootcmd` or `runcmd`. You can also provide a shell script within userdata.

- If you use a list value for `bootcmd` or `runcmd`, each list item runs in turn using `execve`.
- If you use a string value, then the entire string runs as a shell script.
- If you want to use `cloud-init` to run a shell script, you can provide a shell script (complete with shebang (#!) ) instead of providing `cloud-init` with a `.yaml` file.

Refer to [Run commands on first boot](http://cloudinit.readthedocs.org/en/latest/topics/examples.html#run-commands-on-first-boot) for examples of how to put shell scripts in `bootcmd` and `runcmd`.

## 4.14. Preventing cloud-init from updating config files

When you create or restore an instance from a backup image, the instance ID changes. With the change in the instance ID, the `cloud-init` utility updates configuration files. However, you can ensure that `cloud-init` does not update certain configuration files when you create or restore from backup.

**Procedure**

1.

Edit the `/etc/cloud/cloud.cfg` file, for example:

```
# **vi /etc/cloud/cloud.cfg**
```

2.

Comment out or remove the configuration that you do not want `cloud-init` to update when you restore your instance. For example, to avoid updating the SSH key file, remove `-ssh` from the `cloud_init_modules` section.

```
cloud_init_modules:
- disk_setup
- migrator
- bootcmd
- write-files
- growpart
- resizefs
- set_hostname
- update_hostname
- update_etc_hosts
- rsyslog
- users-groups
# - ssh
```

**Verification**

-

To check the configuration files updated by `cloud-init`, examine the `/var/log/cloud/cloud-init.log` file. Updated files are logged during instance startup with messages beginning with `Writing to`. For example:

```
2019-09-03 00:16:07,XXX - util.py[DEBUG]: Writing to /root/.ssh/authorized_keys - wb: [XXX] 554 bytes
2019-09-03 00:16:08,XXX - util.py[DEBUG]: Writing to /etc/ssh/sshd_config - wb: [XXX] 3905 bytes
```

## 4.15. Modifying a VM created from a KVM Guest Image after cloud-init has run

You can modify your `cloud-init` configuration before rerunning the `cloud-init` utility. When you launch a VM with the `cloud-init` package installed and enabled, `cloud-init` runs in its default state on the initial boot of the VM.

**Procedure**

1. Log in to your VM.
2. Add or change directives, for example, modify the `cloud.cfg` file in the `/etc/cloud` directory or add directives to the `/etc/cloud/cloud.cfg.d` directory.
3.

Run the `cloud-init clean` command to clean directories so that `cloud-init` can rerun. You can also run the following commands as root to clean the VM:

```
**rm -Rf /var/lib/cloud/instances/**
**rm -Rf /var/lib/cloud/instance**
**rm -Rf /var/lib/cloud/data/**
```

Note

You can save the cleaned image as a new image and use that image for multiple VMs. The new VMs will use updated `cloud-init` configuration to run `cloud-init`.

4.

Rerun `cloud-init` or reboot the VM.

`cloud-init` reruns, implementing the configuration changes you made.

## 4.16. Modifying a VM for a specific datasource after cloud-init has run

You can modify your `cloud-init` configuration before rerunning `cloud-init`. This procedure uses OpenStack as an example datasource. Note that the exact steps you need to perform vary based on your datasource.

**Procedure**

1. Create and launch an instance for the OpenStack Platform. For information about creating instances for OpenStack, see [Creating an instance](https://access.redhat.com/documentation/en-us/red_hat_openstack_platform/17.0/html/creating_and_managing_instances/assembly_creating-an-instance_osp). In this example, the virtual machine (VM) includes `cloud-init`, which runs upon boot of the VM.
2. Add or change directives. For example, modify the `user-data.file` file that is stored on the OpenStack HTTP server.
3.

Clean the virtual machine. Run the following commands as root.

```
# **rm -rf /etc/resolv.conf /run/cloud-init**
# **userdel -rf cloud-user**
# **hostnamectl set-hostname localhost.localdomain**
# **rm /etc/NetworkManager/conf.d/99-cloud-init.conf**
```

Note

You can save the cleaned image as a new image and use that image for multiple virtual machines. The new virtual machines run `cloud-init`, using your updated `cloud-init` configuration.

4.

Rerun `cloud-init` or reboot the virtual machine.

`Cloud-init` reruns, implementing the configuration changes you made.

## 4.17. Troubleshooting cloud-init

After running the `cloud-init` utility, you can troubleshoot the instance by examining the configuration and log files. After identifying the issue, rerun `cloud-init` on your instance. You can run `cloud-init` from the command line. For details, run the `cloud-init --help` command.

**Procedure**

1.

Review the `cloud-init` configuration files:

1. Examine the `/etc/cloud/cloud.cfg` configuration file. Check which modules are included under `cloud_init_modules`, `cloud_config_modules`, and `cloud_final_modules`.
2. Check directives (`*.cfg` files) in the `/etc/cloud/cloud.cfg.d` directory.

2.

Review the `/var/log/cloud-init.log` and `/var/log/cloud-init-output.log` files for details on a specific issue. For example, if the root partition was not automatically extended, check log messages for the `growpart` utility. If the file system was not extended, check log messages for `resizefs`. For example:

```
# **grep resizefs /var/log/cloud-init.log**
```

Note

`growpart` does not support LVM. If your root partition is based in LVM, the root partition is not automatically extended upon first boot.

3.

Rerun `cloud-init` commands as root:

1.

Rerun `cloud-init` with only the init modules:

```
# **/usr/bin/cloud-init -d init**
```

2.

Rerun `cloud-init` with all modules in the configuration:

```
# **/usr/bin/cloud-init -d modules**
```

3.

Delete the `cloud-init` cache and force `cloud-init` to run after boot:

```
# **rm -rf /var/lib/cloud/ && /usr/bin/cloud-init -d init**
```

4.

Clean directories and simulate a clean instance:

```
# **rm -rf /var/lib/cloud/instances/**
# **rm -rf /var/lib/cloud/instance**
# **rm -rf /var/lib/cloud/data/**
# **reboot**
```

5.

Rerun the `cloud-init` utility:

```
# **cloud-init init --local**
# **cloud-init init**
```

**Additional resources**

- [The cloud-init cli commands](https://cloudinit.readthedocs.io/en/latest/reference/cli.html)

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
