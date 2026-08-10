---
title: "9.2 Release Notes Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-29
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.2_release_notes/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge **Table 7.3. Available map types** | Map type | Available | hash | yes | array | yes | prog_array | yes | perf_event_array | yes | percpu_hash | yes | percpu_array | yes | stack_trace | yes | cgroup_array | yes | lru_"
---

# 9.2 Release Notes Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.2_release_notes/index (capture: 2023-12-05, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.2_release_notes/index (RHEL 9 documentation (html-single), fetched 2023-12-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

**Table 7.3. Available map types**

| Map type | Available
|

hash

|

yes

|

array

|

yes

|

prog_array

|

yes

|

perf_event_array

|

yes

|

percpu_hash

|

yes

|

percpu_array

|

yes

|

stack_trace

|

yes

|

cgroup_array

|

yes

|

lru_hash

|

yes

|

lru_percpu_hash

|

yes

|

lpm_trie

|

yes

|

array_of_maps

|

yes

|

hash_of_maps

|

yes

|

devmap

|

yes

|

sockmap

|

yes

|

cpumap

|

yes

|

xskmap

|

yes

|

sockhash

|

yes

|

cgroup_storage

|

yes

|

reuseport_sockarray

|

yes

|

percpu_cgroup_storage

|

yes

|

queue

|

yes

|

stack

|

yes

|

sk_storage

|

yes

|

devmap_hash

|

yes

|

struct_ops

|

yes

|

ringbuf

|

yes

|

inode_storage

|

yes

|

task_storage

|

yes

|

bloom_filter

|

yes

# Chapter 8. Bug fixes

This part describes bugs fixed in Red Hat Enterprise Linux 9.2 that have a significant impact on users.

## 8.1. Installer and image creation

**The installer now displays correct total disk space in Custom partitioning with multipath or DDF RAID devices**

Previously, when Custom partitioning was selected in Installer on a system with a multipath or DDF RAID device, the total disk space was not reported correctly and member disk devices were listed as available for partitioning.

With this update, the Custom partitioning in Installer reports correct value for total disk space and only allows to use the DDF RAID or multipath device as a whole.

[Bugzilla:2052938](https://bugzilla.redhat.com/show_bug.cgi?id=2052938)

**The installer now adds configuration options correctly into the yum repo files**

Previously, the installer did not add configuration options correctly into yum repo files while including and excluding packages from additional installation repositories. With this update, yum repo files are created correctly. As a result, using the `--excludepkgs=` or `--includepkgs=` options in the `repo` kickstart command now excludes or includes the specified packages during installation as expected.

[Bugzilla:2158210](https://bugzilla.redhat.com/show_bug.cgi?id=2158210)

**Using the `filename` DHCP option no longer blocks downloading the `kickstart` file for installation**

Previously, when building a path for getting the kickstart file from an NFS server, the installer did not consider the `filename` DHCP option. As a consequence, the installer did not download the kickstart file and was blocking the installation process. With this update, the `filename` DHCP option correctly constructs a path to the kickstart file. As a result, the kickstart file is downloaded properly, and the installation process starts correctly.

[Bugzilla:1991843](https://bugzilla.redhat.com/show_bug.cgi?id=1991843)

**The installer now creates a new GPT disk layout while custom partitioning**

Previously, the installer did not change the disk layout to GPT when `inst.gpt` was specified on the kernel command line, and the user removed all partitions from a disk with the MBR disk layout on the custom partitioning spoke. As a consequence, the MBR disk layout remained on the disk.

With this update, the installer creates a new GPT disk layout on the disk if `inst.gpt` is specified on the kernel command line, and all partitions are removed from a disk on the custom partitioning spoke.

Bugzilla:2127100

**Installer now lists all `PPC PreP Boot` or `BIOS Boot` partitions during custom partitioning**

Previously, when adding multiple `PPC PreP Boot` or `BIOS Boot` partitions during custom partitioning, the Custom Partitioning screen displayed only one partition of a related type. As a consequence, the Custom Partitioning screen did not reflect the real state of the intended partitioning layout, making the partitioning process difficult and non-transparent.

With this update, the Custom Partitioning screen correctly displays all `PPC PreP Boot` or `BIOS Boot` partitions in the partitions list. As a result, users can now better understand and manage the intended partitioning layout.

[Bugzilla:2093793](https://bugzilla.redhat.com/show_bug.cgi?id=2093793)

**Anaconda now validates LUKS passphrases for the FIPS requirements**

Previously, Anaconda did not check if the length of LUKS passphrases satisfies the FIPS requirements, while the underlying tools performed this check. As a consequence, installing in FIPS mode with a passphrase shorter than 8 characters caused the installer to terminate prematurely.

With this update, the installer has been improved to validate and enforce the minimum length for passphrase. As a result, the installer informs if the LUKS passphrase is too short for use in the FIPS mode and prevents the unexpected termination.

[Bugzilla:2163497](https://bugzilla.redhat.com/show_bug.cgi?id=2163497)

## 8.2. Subscription management

**Subscription manager no longer denies registration and fetching of Red Hat content**

Previously, `subscription-manager` operated in container mode when run under OpenShift Container Platform (OCP) because of improved container detection logic in RHEL 9. As a consequence, the system was unable to use the provided subscription credentials and therefore not fetching Red Hat content.

This update fixed the container detection logic so that `subscription-manager` running under OCP does not detect the system (that is the running pod) as a container. As a result, you can now use the provided subscription credentials or even register using your own credentials to fetch Red Hat content from an OpenShift container.

[Bugzilla:2108549](https://bugzilla.redhat.com/show_bug.cgi?id=2108549)

**`subscription-manager` no longer retains nonessential text in the terminal**

Starting with RHEL 9.1, `subscription-manager` displays progress information while processing any operation. Previously, for some languages, typically non-Latin, progress messages did not clean up after the operation finished. With this update, all the messages are cleaned up properly when the operation finishes.

If you have disabled the progress messages before, you can re-enable them by entering the following command:

```
# subscription-manager config --rhsm.progress_messages=1
```

Bugzilla:2136694

## 8.3. Software management

**RPM no longer hangs during a transaction involving the `fapolicyd` service restart**

Previously, if you tried to update a package that caused the `fapolicyd` service to be restarted, for example, `systemd`, the RPM transaction stopped responding because the `fapolicyd` plug-in failed to communicate with the `fapolicyd` daemon.

With this update, the `fapolicyd` plug-in now correctly communicates with the `fapolicyd` daemon. As a result, RPM no longer hangs during a transaction which involves the `fapolicyd` service restart.

[Bugzilla:2111251](https://bugzilla.redhat.com/show_bug.cgi?id=2111251)

**Reverting a DNF upgrade transaction is now possible for a package group or environment**

Previously, the `dnf history rollback` command failed when attempting to revert an upgrade transaction for a package group or an environment.

With this update, the issue has been fixed, and you can now revert the DNF upgrade transaction for a package group or environment.

[Bugzilla:2122626](https://bugzilla.redhat.com/show_bug.cgi?id=2122626)

**Security DNF upgrade is now possible for packages that change their architecture through the upgrade**

Patch for [BZ#2108969](https://bugzilla.redhat.com/show_bug.cgi?id=2108969) introduced with [RHBA-2022:8295](https://access.redhat.com/errata/RHBA-2022:8295) caused a regression where DNF upgrade using security filters skipped packages that changed their architecture from or to `noarch` through the upgrade. Consequently, the missing security upgrades for these packages could leave the system in a vulnerable state.

With this update, the issue has been fixed, and security DNF upgrade no longer skips packages that change architecture from or to `noarch`.

Bugzilla:2124480

**Qt message QM files with 3-letter names are now packaged when an RPM package is being built or rebuilt**

Previously, the `find-lang.sh` script could not find Qt message QM files (`.qm`) with names consisting of 3 characters. Consequently, these files were not added to an RPM package.

With this update, the issue has been fixed, and the 3-letter Qt message QM files can now be packaged when building or rebuilding an RPM.

[Bugzilla:2144005](https://bugzilla.redhat.com/show_bug.cgi?id=2144005)

## 8.4. Shells and command-line tools

**ReaR handles excluded DASDs on the IBM Z architecture correctly**

Previously on the IBM Z architecture, ReaR reformatted all connected Direct Access Storage Devices (DASD) during the recovery process, including those DASDs that users excluded from the saved layout and did not intend to restore their content. As a consequence, if you excluded some DASDs from the saved layout, their data were lost during system recovery. With this update, ReaR no longer formats excluded DASDs during system recovery, including the device from which the ReaR rescue system was booted (using the zIPL bootloader). You are also prompted to confirm the DASD formatting script before ReaR reformats DASDs. This ensures that the data on excluded DASDs survive a system recovery.

[Bugzilla:2172589](https://bugzilla.redhat.com/show_bug.cgi?id=2172589)

**ReaR no longer fails to restore non-LVM XFS filesystems**

Previously, when you used ReaR to restore a non-LVM XFS filesystems with certain settings and disk mapping, ReaR created the file system with the default settings instead of the specified settings. For example, if you had a file system with the `sunit` and `swidth` parameters set to non-zero values and you restored the file system using ReaR with disk mapping, the file system would be created with default `sunit` and `swidth` parameters ignoring the specified values. As a consequence, ReaR failed during mounting the filesystem with specific XFS options. With this update, ReaR correctly restores the file system with the specified settings.

[Bugzilla:2160748](https://bugzilla.redhat.com/show_bug.cgi?id=2160748)

**`wsmancli` handles HTTP 401 Unauthorized statuses correctly**

The `wsmancli` utility for managing systems using Web Services Management protocol now handles authentication to better conform to RFC 2616.

Previously, when connecting to a service that requires authentication, the `wsmancli` command returned the error message `Authentication failed, please retry` immediately after receiving an HTTP 401 Unauthorized response, for example, because of incomplete credentials. To proceed, `wsmancli` prompted you to provide both the username and the password, even in situations where you had already provided a part of your credentials.

With this update, `wsmancli` requires only credentials that were not previously provided. As a result, the first authentication attempt does not display any error message. An error message is displayed only after you provide the complete credentials and authentication fails.

[Bugzilla:2127416](https://bugzilla.redhat.com/show_bug.cgi?id=2127416)

## 8.5. Security

**USBGuard saves rules even if RuleFile is not defined**

Previously, if the `RuleFolder` configuration directive in USBGuard was set but `RuleFile` was not, the rule set could not be changed. With this update, you can now change the rule set even if RuleFolder is set but RuleFile is not. As a result, you can modify the permanent policy in USBGuard to permanently save newly added rules.

[Bugzilla:2155910](https://bugzilla.redhat.com/show_bug.cgi?id=2155910)

**`python-sqlalchemy` rebased to 1.4.45**

The `python-sqlalchemy` package has been rebased to version 1.4.45, which provides many bug fixes over version 1.4.37. Most notably, this version contains a fix for a critical memory bug in the cache key generation.

[Bugzilla:2152649](https://bugzilla.redhat.com/show_bug.cgi?id=2152649)

**`crypto-policies` now disable NSEC3DSA for BIND**

Previously, the system-wide cryptographic policies did not control the NSEC3DSA algorithm in the BIND configuration. Consequently, NSEC3DSA, which does not meet current security requirements, was not disabled on DNS servers. With this update, all cryptographic policies disable NSEC3DSA in the BIND configuration by default.

[Bugzilla:2152635](https://bugzilla.redhat.com/show_bug.cgi?id=2152635)

**OpenSSL in `SECLEVEL=3` now works with PSK cipher suites**

Previously, pre-shared key (PSK) cipher suites were not recognized as performing perfect forward secrecy (PFS) key exchange methods. As a consequence, the `ECDHE-PSK` and `DHE-PSK` cipher suites did not work with OpenSSL configured to `SECLEVEL=3`, for example, when the system-wide cryptographic policy was set to `FUTURE`. The new version of the `openssl` package fixes this problem.

[Bugzilla:2060044](https://bugzilla.redhat.com/show_bug.cgi?id=2060044)

**Clevis now correctly skips commented-out devices in `crypttab`**

Previously, Clevis tried to unlock commented-out devices in the `crypttab` file, causing the `clevis-luks-askpass` service to run even if the device was not valid. This caused unnecessary service runs and made it difficult to troubleshoot.

With this fix, Clevis ignores commented-out devices. Now, if an invalid device is commented out, Clevis does not attempt to unlock it, and `clevis-luks-askpass` finishes appropriately. This makes it easier to troubleshoot and reduces unnecessary service runs.

[Bugzilla:2159728](https://bugzilla.redhat.com/show_bug.cgi?id=2159728)

**Clevis no longer requests too much entropy from `pwmake`**

Previously, the `pwmake` password generation utility displayed unwanted warnings when Clevis used `pwmake` to create passwords for storing data in `LUKS` metadata, which caused Clevis to use lower entropy. With this update, Clevis is limited to 256 entropy bits provided to `pwmake`, which eliminates an unwanted warning and uses the correct amount of entropy.

[Bugzilla:2159735](https://bugzilla.redhat.com/show_bug.cgi?id=2159735)

**USBGuard no longer causes a confusing warning**

Previously, a race condition could happen in USBGuard when a parent process finished sooner than the first child process. As a consequence, `systemd` reported that a process was present with a wrongly identified parent PID (PPID). With this update, a parent process waits for the first child process to finish in working mode. As a result, `systemd` no longer reports such warnings.

[Bugzilla:2042345](https://bugzilla.redhat.com/show_bug.cgi?id=2042345)

**OOM killer no longer terminates `usbguard` prematurely**

Previously, the `usbguard.service` file did not contain a definition of the `OOMScoreAdjust` option for the `systemd` service. Consequently, when the system was low on resources, the `usbguard-daemon` process could be terminated before other unprivileged processes. With this update, `usbguard.service` file now includes `OOMScoreAdjust` setting, which prevents the Out-of-Memory (OOM) killer terminate the `usbguard-daemon` process prematurely.

[Bugzilla:2097419](https://bugzilla.redhat.com/show_bug.cgi?id=2097419)

**`logrotate` no longer incorrectly signals Rsyslog in log rotation**

Previously, the argument order was incorrectly set in the `logrotate` script, which caused a syntax error. This resulted in `logrotate` not correctly signaling Rsyslog during log rotation.

With this update, the order of the arguments in `logrotate` is fixed and `logrotate` signals Rsyslog correctly after log rotation even when the `POSIXLY_CORRECT` environment variable is set.

[Bugzilla:2124488](https://bugzilla.redhat.com/show_bug.cgi?id=2124488)

**`imklog` no longer calls `free()` on missing objects**

Previously, the `imklog` module called a `free()` function on an already freed object. Consequently, `imklog` could cause a segmentation fault. With this update, the object is no longer freed twice.

[Bugzilla:2157659](https://bugzilla.redhat.com/show_bug.cgi?id=2157659)

**`fagenrules --load` now works correctly**

Previously, the `fapolicyd` service did not correctly handle the signal hang up (SIGHUP). Consequently, `fapolicyd` terminated after receiving SIGHUP, and the `fagenrules --load` command did not work correctly. This update contains a fix for the problem. As a result, `fagenrules --load` now works correctly, and rule updates no longer require manual restarts of `fapolicyd`.

[Bugzilla:2070655](https://bugzilla.redhat.com/show_bug.cgi?id=2070655)

**Scans and remediations correctly ignore SCAP Audit rules Audit key**

Previously, Audit watch rules that were defined without an Audit key (`-k` or `-F` key) encountered the following problems:

- The rules were marked as non-compliant even if other parts of the rule were correct.
- Bash remediation fixed the path and permissions of the watch rule, but it did not add the Audit key correctly.
- Remediation sometimes did not fix the missing key, returning an `error` instead of a `fixed` value.

This affected the following rules:

- `audit_rules_login_events`
- `audit_rules_login_events_faillock`
- `audit_rules_login_events_lastlog`
- `audit_rules_login_events_tallylog`
- `audit_rules_usergroup_modification`
- `audit_rules_usergroup_modification_group`
- `audit_rules_usergroup_modification_gshadow`
- `audit_rules_usergroup_modification_opasswd`
- `audit_rules_usergroup_modification_passwd`
- `audit_rules_usergroup_modification_shadow`
- `audit_rules_time_watch_localtime`
- `audit_rules_mac_modification`
- `audit_rules_networkconfig_modification`
- `audit_rules_sysadmin_actions`
- `audit_rules_session_events`
- `audit_rules_sudoers`
- `audit_rules_sudoers_d`

With this update, the Audit key has been removed from checks and from Bash and Ansible remediations. As a result, inconsistencies caused by the key field during checking and remediating no longer occur, and auditors can choose these keys arbitrarily to make searching Audit logs easier.

[Bugzilla:2120978](https://bugzilla.redhat.com/show_bug.cgi?id=2120978)

**Keylime no longer fails attestation of systems that access multiple IMA-measured files**

Previously, if a system that runs the Keylime agent accessed multiple files measured by the Integrity Measurement Architecture (IMA) in quick succession, the Keylime verifier incorrectly processed the IMA log additions. As a consequence, the running hash did not match the correct Platform Configuration Register (PCR) state, and the system failed attestation. This update fixes the problem and systems that quickly access multiple measured files no longer fail attestation.

[Bugzilla:2138167](https://bugzilla.redhat.com/show_bug.cgi?id=2138167)

**Keylime policy generation script no longer causes a segmentation fault and core dump**

The `create_mb_refstate` script generates policies for measured boot attestation in Keylime. Previously, `create_mb_refstate` incorrectly calculated the data length in the `DevicePath` field. As a consequence, the script tried to access invalid memory using the incorrectly calculated length, which resulted in a segmentation fault and core dump.

This update, which has been published in advisory [RHBA-2022:105318-02](https://errata.devel.redhat.com/advisory/105318), prevents the segmentation fault when processing the measured boot event log. As a consequence, you can generate a measured boot policy.

[Bugzilla:2140670](https://bugzilla.redhat.com/show_bug.cgi?id=2140670)

**TPM certificates no longer cause Keylime registrar to crash**

Previously, some certificates in the Keylime TPM certificate store were malformed x509 certificates and caused the Keylime registrar to crash. This update fixes the problem, and Keylime registrar no longer crashes due to malformed ceritficates.

[Bugzilla:2142009](https://bugzilla.redhat.com/show_bug.cgi?id=2142009)

## 8.6. Networking

**NetworkManager now preserves IP addresses during reapply before acquiring a new DHCP lease**

Previously, after changing the connection settings and then using `nmcli device reapply` command, NetworkManager did not preserve the DHCP lease. Consequently, the IP address got removed temporarily. With this fix, NetworkManager preserves the DHCP lease and uses it until the lease expires or the client requests a new one. As a result, when the `nmcli device reapply` command restarts DHCP client, it does not temporarily remove the IP address.

[Bugzilla:2117352](https://bugzilla.redhat.com/show_bug.cgi?id=2117352)

**The `firewalld` service now triggers the `ipset` deprecation warning only when using direct rules**

Previously, the `firewalld` service used the deprecated `ipset` kernel module when it was not necessary. Consequently, RHEL logged the module’s deprecation warning which could be misleading because the `ipset` feature of `firewalld` is not deprecated. With this update, `firewalld` only uses the deprecated `ipset` module and logs the warning if the user explicitly uses `ipsets` with the `--direct` option.

[Bugzilla:2122678](https://bugzilla.redhat.com/show_bug.cgi?id=2122678)

**The `HNV` interface now displays the options after reboot**

Previously, the `nmcli` utility created a Hybrid Network Virtualization (HNV) bond by using NetworkManager API. Consequently, after a reboot, the HNV bond lost the primary port setting. With this fix, `nmcli` now uses `hcnmgr` to set bonding options for the primary port. The `hcnmgr` utility supports migration of live partitions with Single Root Input/Output Virtualization (SR-IOV) for hybrid networks. As a result, the HNV bond interface displays the `active slave/primary_reselect` option after reboot.

Bugzilla:2125152

## 8.7. Kernel

**FADump enabled with Secure Boot works correctly**

Previously, when Firmware Assisted Dump (FADump) was enabled in the Secure Boot environment and any of the booting components exceeded the allocated memory region, system reboots caused a GRUB Out of Memory (OOM) state. This update provides a fix in `kexec-tools` so that Secure Boot and FADump work together correctly.

Bugzilla:2139000

## 8.8. Boot loader

**`grubby` now passes arguments to a new kernel correctly**

When you add a new kernel using the `grubby` tool and do not specify any arguments, or leave the arguments blank, `grubby` will not pass any arguments to the new kernel and `root` will not be set. Using the `--args` and `--copy-default` options ensures new arguments are appended to the default arguments.

[Bugzilla:2127453](https://bugzilla.redhat.com/show_bug.cgi?id=2127453)

**RHEL installation now succeeds even when PReP is not 4 or 8 MiB in size**

Previously, the RHEL installer could not install the boot loader if the PowerPC Reference Platform (PReP) partition was of a different size than 4 MiB or 8 MiB on a disk that used 4 kiB sectors. As a consequence, you could not install RHEL on the disk.

With this release, the problem has been fixed. As a result, the installer can now install RHEL on the disk as expected.

Bugzilla:2026579

## 8.9. File systems and storage

**Installer creating LUKSv2 devices with sector size of 512 bytes**

Previously, the RHEL installer created LUKSv2 devices with 4096 bytes sectors if the disk had 4096 bytes physical sectors. With this update, installer now creates LUKSv2 devices with sector size of 512 bytes to offer better disk compatibility with different physical sector sizes used together in one LVM volume group even when the LVM physical volumes are encrypted.

[Bugzilla:2103800](https://bugzilla.redhat.com/show_bug.cgi?id=2103800)

**`supported_speeds sysfs` attribute reports correct speed values**

Previously, because of an incorrect definition in the `qla2xxx` driver, the `supported_speeds sysfs` attribute for the HBA reported 20 Gb/s speed instead of the expected 64 Gb/s speed. Consequently, if the HBA supported 64 Gb/s link speed, the `supported_speeds sysfs` value was incorrect, which affected the reported speed value.

With this update, the `supported_speeds sysfs` attribute for HBA reports the correct speed values, which are 16 Gb/s, 32 Gb/s, and 64 Gb/s. You can view the speed values by executing the `cat /sys/class/fc_host/host*/supported_speeds` command.

Bugzilla:2069758

**The `lpfc` driver is in a valid state during the `D_ID` port swap**

Previously, the SAN Boot host, after issuing the NetApp giveback operation, resulted in LVM hung task warnings and stalled I/O. This problem occurred even when alternate paths were available in a DM-Multipath environment due to the fiber channel `D_ID` port swap. As a consequence of the race condition, the `D_ID` port swap resulted in an inconsistent state in the `lpfc` driver, which prevented I/O from being issued.

With this fix, the `lpfc` driver now ensures a valid state when the `D_ID` port swap occurs. As a result, a fiber channel `D_ID` port swap does not cause hung I/O.

Bugzilla:2173947

## 8.10. High availability and clusters

**`pcs` no longer allows you to modify cluster properties that should not be changed**

Previously, the `pcs` command line interface allowed you to modify cluster properties that should not be changed or for which change does not take effect. With this fix, `pcs` no longer allows you to modify these cluster properties: `cluster-infrastructure`, `cluster-name`, `dc-version`, `have-watchdog`, and `last-lrm-refresh`.

[Bugzilla:1620043](https://bugzilla.redhat.com/show_bug.cgi?id=1620043)

**`pcs` now displays cluster properties that are not explicitly configured**

Previously, a `pcs` command to display the value of a specific cluster property did not list values that are not explicitly configured in the CIB. With this fix, if a cluster property is not set `pcs` displays the default value for the property.

[Bugzilla:1796827](https://bugzilla.redhat.com/show_bug.cgi?id=1796827)

**Cluster resources that call `crm_mon` now stop cleanly at shutdown**

Previously, the `crm_mon` utility returned a nonzero exit status while Pacemaker was in the process of shutting down. Resource agents that called `crm_mon` in their monitor action, such as `ocf:heartbeat:pqsql`, could incorrectly return a failure at cluster shutdown. With this fix, `crm_mon` returns success even if the cluster is in the process of shutting down. Resources that call `crm_mon` now stop cleanly at cluster shutdown.

[Bugzilla:2133546](https://bugzilla.redhat.com/show_bug.cgi?id=2133546)

**OCF resource agent metadata actions can now call `crm_node` without causing unexpected fencing**

As of RHEL 8.5, OCF resource agent metadata actions blocked the controller and `crm_node` queries performed controller requests. As a result, if an agent’s metadata action called `crm_node`, it blocked the controller for 30 seconds until the action timed out. This could cause other actions to fail and the node to be fenced.

With this fix, the controller now performs metadata actions asynchronously. An OCF resource agent metadata action can now call `crm_node` without issue.

[Bugzilla:2125344](https://bugzilla.redhat.com/show_bug.cgi?id=2125344)

**Pacemaker now rechecks resource assignments immediately when resource order changes**

As of RHEL 8.7, Pacemaker did not recheck resource assignments when the order of resources in the CIB changed with no changes to the resource definition. If configuration reordering would cause resources to move, that would not take place until the next natural transition, up to the value of `cluster-recheck-interval-property`. This could cause issues if resource stickiness is not configured for a resource.

With this change, Pacemaker rechecks resource assignments when the order of the resources in the CIB changes, as it did for earlier Pacemaker releases. The cluster now responds immediately to these changes, if needed.

[Bugzilla:2125337](https://bugzilla.redhat.com/show_bug.cgi?id=2125337)

**Enabling a single resource and monitoring operation no longer enables monitoring operations for all resources in a resource group**

Previously, after unmanaging all resources and monitoring operations in a resource group, managing one of the resources in that group along with its monitoring operation re-enabled the monitoring operations for all resources in the resource group. This could trigger unexpected cluster behavior.

With this fix, managing a resource and re-enabling its monitoring operation re-enables the monitoring operation for that resource only and not for the other resources in a resource group.

[Bugzilla:2092950](https://bugzilla.redhat.com/show_bug.cgi?id=2092950)

## 8.11. Compilers and development tools

**DNS lookup can now succeed even when some CNAME records are invalid**

Previously, the `glibc` DNS stub resolver treated CNAME records with owner names that are not host names as DNS packet errors. Consequently, the DNS query failed because of the DNS packet errors. With this update, the `glibc` stub resolver now skips invalid CNAME records and the corresponding alias information is not extracted. Therefore, DNS lookups can now succeed even if the server response includes a CNAME chain that contains a domain name that is not a host name.

[Bugzilla:2129005](https://bugzilla.redhat.com/show_bug.cgi?id=2129005)

**`golang` now supports 4096 bit keys in x509 FIPS mode**

Previously, `golang` did not support the 4096 bit keys in x509 FIPS mode. Consequently, when the user used 4096 bit keys the program crashed. With this update, `golang` now supports 4096 bit keys in x509 FIPS mode.

[Bugzilla:2133019](https://bugzilla.redhat.com/show_bug.cgi?id=2133019)

**You can install SciPy using `pip` on all architectures**

Previously, the `openblas-devel` package did not contain a pkg-config file for the OpenBLAS library. As a consequence, in certain scenarios, it was impossible to determine the compiler and linker flags using the `pkgconf` utility while compiling with OpenBLAS. For example, this caused a failure of the `pip install scipy` command on the 64-bit IBM Z and IBM Power Systems, Little Endian architectures.

This update adds the `openblas.pc` file to the `openblas-devel` package on all supported architectures. As a result, you can install the SciPy library using the `pip` package installer.

Note that in RHEL 9, it is recommended to build your applications against the `flexiblas-devel` package and link your projects to the FlexiBLAS wrapper library.

Bugzilla:2115737

**The `tzset` function in `glibc` now sets the daylight variable to a non-zero value if there is any DST rule in the TZ data**

Previously, the `tzset` function in `glibc` would set the daylight variable to 0 if the last DST transition in the time zone data file did not result in a clock change due to a simultaneous change in the standard time offset. Consequently, when applications use the daylight variable to check if DST was ever active, they do not get the right result and perform incorrect actions based on this information. To fix this, the `tzset` function now sets the daylight variable to a non-zero value if there is any DST rule in the time zone data, regardless of offset. As a result, applications now observe the presence of DST rules regardless of offset changes.

[Bugzilla:2155352](https://bugzilla.redhat.com/show_bug.cgi?id=2155352)

**OpenJDK RSAPSSSignature implementation now validates RSA keys before using them**

Previously, the RSAPSSSignature implementation in OpenJDK did not fully check if given RSA keys could be used by the SunRSASign provider before attempting to use them, which would result in errors when using custom security providers. The bug is now fixed and, as a result, the RSAPSSSignature implementation now validates RSA keys and allows other providers to handle these keys when it cannot.

[Bugzilla:2188023](https://bugzilla.redhat.com/show_bug.cgi?id=2188023)

**The OpenJDK XML signature provider is now functional in FIPS mode**

Previously, the OpenJDK XML signature provider was unable to operate in FIPS mode. As a result of enhancements to FIPS mode support the OpenJDK XML signature provider is now enabled in FIPS mode.

[Bugzilla:2186810](https://bugzilla.redhat.com/show_bug.cgi?id=2186810)

**OpenJDK in FIPS mode no longer experiences unexpected errors with certain PKCS#11 tokens**

Previously, some PKCS#11 tokens were not fully initialized before use by OpenJDK in FIPS mode resulting in unexpected errors. With this upgrade, these errors are now expected and handled by the FIPS support code.

[Bugzilla:2186806](https://bugzilla.redhat.com/show_bug.cgi?id=2186806)

## 8.12. Identity Management

**Authentication to external IdPs that require a client secret is now possible**

Previously, SSSD did not properly pass client secrets to external identity providers (IdPs). Consequently, authentication failed against external IdPs that you previously configured with the `ipa idp-add --secret` command to require a client secret. With this update, SSSD passes the client secret to the IdP and users can authenticate.

Jira:RHELPLAN-148303

**IdM now supports setting hostmasks for `sudo` rules using Ansible**

Previously, the `ipa sudorule-add-host` command allowed setting a hostmask to be used by the `sudo` rule, but this option was not present in the `ansible-freeipa` package. With this update, you can now use the `ansible-freeipa` `hostmask` variable to define a list of hostmasks to which a particular `sudo` rule, defined in Identity Management (IdM), applies.

As a result, you can now automate setting host masks for IdM `sudo` rules with Ansible.

[Bugzilla:2127913](https://bugzilla.redhat.com/show_bug.cgi?id=2127913)

**The `dscreate` utility now works correctly when it uses a custom path with the `db_dir` parameter**

Previously, an instance that used custom directory paths failed to start because the custom directories had a wrong SELinux label. As a consequence, SELinux denied access to these directories and the instance was not created. With this release, `dscreate` utility sets correct SELinux labels for the custom instance directories.

[Bugzilla:1924569](https://bugzilla.redhat.com/show_bug.cgi?id=1924569)

**A password change for the Directory Server replication manager account now works correctly**

Previously, after a password change, Directory Server did not properly update the password cache for the replication agreement. As a consequence, when you changed the password for the replication manager account, the replication failed. With this update, Directory Server updates the cache properly and, as a result, the replication works as expected.

[Bugzilla:1956987](https://bugzilla.redhat.com/show_bug.cgi?id=1956987)

**The IdM client installer no longer specifies the TLS CA configuration in the `ldap.conf` file**

Previously, the IdM client installer specified the TLS CA configuration in the `ldap.conf` file. With this update, OpenLDAP uses the default trust store and the IdM client installer does not set up the TLS CA configuration in the `ldap.conf` file.

[Bugzilla:2094673](https://bugzilla.redhat.com/show_bug.cgi?id=2094673)

## 8.13. Graphics infrastructures

**Matrox G200e now shows output on a VGA display**

Previously, your display might have shown no graphical output if you used the following system configuration:

- The Matrox G200e GPU
- A display connected over the VGA controller

As a consequence, you could not use or install RHEL on this configuration.

With this release, the problem has been fixed. As a result, RHEL boots and shows graphical output as expected.

Bugzilla:1960467

## 8.14. The web console

**The web console NBDE binding steps now work also on volume groups with a root file system**

In RHEL 9.2.0, due to a bug in the code for determining whether or not the user was adding a Tang key to the root file system, the binding process in the web console crashed when there was no file system on the LUKS container at all. Because the web console displayed the error message `TypeError: Qe(…​) is undefined` after you had clicked the `Trust key` button in the `Verify key` dialog, you had to perform all the required steps in the command-line interface in the described scenario.

With the release of the [RHBA-2023:4346](https://access.redhat.com/errata/RHBA-2023:4346) advisory, the web console correctly handles additions of Tang keys to root file systems. As a result, the web console finishes all binding steps required for the automated unlocking of LUKS-encrypted volumes using Network-Bound Disk Encryption (NBDE) in various scenarios.

[Bugzilla:2207498](https://bugzilla.redhat.com/show_bug.cgi?id=2207498)

## 8.15. Red Hat Enterprise Linux System Roles

**The `nbde_client` System Role now correctly handles different names of `clevis-luks-askpass`**

The `nbde_client` System Role has been updated to handle the systems on which the `clevis-luks-askpass` `systemd` unit has a different name. The role now correctly works with different names of `clevis-luks-askpass` on managed nodes, which requires unlocking also LUKS-encrypted volumes that mount late in the boot process.

[Bugzilla:2126959](https://bugzilla.redhat.com/show_bug.cgi?id=2126959)

**The `ha_cluster` System Role logs no longer display unencrypted passwords and secrets**

The `ha_cluster` System Role accepts parameters that can be passwords or other secrets. Previously, some of the tasks would log their inputs and outputs. As a result, the role logs could contain unencrypted passwords and other secrets.

With this update, the tasks have been changed to use the Ansible `no_log: true` directive and the task output is no longer displayed in the role logs. The `ha_cluster` System Role logs no longer contain passwords and other secrets. While this update protects secure information, the role logs now provide less information that you can use when debugging your configuration.

[Bugzilla:2143816](https://bugzilla.redhat.com/show_bug.cgi?id=2143816)

**Clusters configured with `ha_cluster` System Role to use SBD and not start on boot now work correctly**

Previously, if a user configured a cluster using the `ha_cluster` System Role to use SBD and not start on boot, then the SBD service was disabled and SBD did not start. With this fix, the SBD service is always enabled if a cluster is set to use SBD whether or not the cluster is configured to start on boot.

[Bugzilla:2153030](https://bugzilla.redhat.com/show_bug.cgi?id=2153030)

**Enabling implicit files provider to fix `cockpit-session-recording` SSSD configuration**

A disabled SSSD implicit files provider caused the `cockpit-session-recording` modules to create an invalid System Security Services Daemon (SSSD) configuration. This update unconditionally enables the files provider and as a result, the SSSD configuration created by `cockpit-session-recording` now works as expected.

[Bugzilla:2153043](https://bugzilla.redhat.com/show_bug.cgi?id=2153043)

**The `nbde_client_clevis` role no longer reports traceback to users**

Previously, the `nbde_client_clevis` role sometimes failed in exception, causing a traceback and reporting sensitive data, such as the `encryption_password` field, back to the user. With this update, the role no longer reports sensitive data, only the appropriate error messages.

Bugzilla:2162782

**Setting `stonith-watchdog-timeout` property with the `ha_cluster` System Role now works in a stopped cluster**

Previously, when you set the `stonith-watchdog-timeout` property with the `ha_cluster` System Role in a stopped cluster, the property reverted to its previous value and the role failed. With this fix, configuring the `stonith-watchdog-timeout` property by using the `ha_cluster` System Role works properly.

[Bugzilla:2167528](https://bugzilla.redhat.com/show_bug.cgi?id=2167528)

**Network traffic is now directed through the intended network interface when using `initscripts` with the `networking` RHEL System Role**

Previously, when using the `initscripts` provider, the routing configuration for network connections did not specify the output device that the traffic should go through. Consequently, the kernel could use a different output device than the user intended. Now, if the network interface name is specified in the playbook for the connection, it is used as the output device in the route configuration file. This aligns the behavior with NetworkManager, which configures the output device in routes when activating profiles on devices. As a result, the users can ensure that the traffic is directed through the intended network interface.

[Bugzilla:2168735](https://bugzilla.redhat.com/show_bug.cgi?id=2168735)

**The `selinux` role now manages policy modules idempotently**

Previously, the `selinux` role copied an existing module to the managed node every time, reporting a change even when the module was already present. With this update, the `selinux` role checks if the module has been installed on the managed node, and does not attempt to copy and install the module if it is already installed.

[Bugzilla:2160152](https://bugzilla.redhat.com/show_bug.cgi?id=2160152)

**The `rhc` system role no longer fails on the registered systems when `rhc_auth` contains activation keys**

Previously, a failure occurred when you executed playbook files on the registered systems with the activation key specified in the `rhc_auth` parameter. This issue has been resolved. It is now possible to execute playbook files on the already registered systems, even when activation keys are provided in the `rhc_auth` parameter.

[Bugzilla:2186218](https://bugzilla.redhat.com/show_bug.cgi?id=2186218)

## 8.16. Virtualization

**System time on nested VMs now works reliably**

Previously, system time on nested virtual machines (VMs) in some cases desynchronised from the Level 0 and level 1 hosts. This also sometimes caused the nested VM to become unresponsive or terminate unexpectedly.

With this update, the time handling code in the KVM host kernel code has been fixed, which prevents the described errors from occurring.

Bugzilla:2140899

**VMs on IBM Z no longer fail to start when using `memfd` memory backing**

Previously, on IBM Z hosts, virtual machines (VMs) failed to boot if they were configured to use the `memfd` type of hugepage memory backing, for example as follows:

```
<memoryBacking>
<hugepages/>
<source type='memfd'/>
</memoryBacking>
```

With this update, the underlying cause has been fixed, and the affected VMs now start correctly.

[Bugzilla:2116496](https://bugzilla.redhat.com/show_bug.cgi?id=2116496)

**VNC can now reliably connect to UEFI VMs after migration**

Previously, if you enabled or disabled a message queue while migrating a virtual machine (VM), the Virtual Network Computing (VNC) client failed to connect to the VM after the migration was complete.

This problem affected only UEFI-based VMs that used the Open Virtual Machine Firmware (OVMF).

The problem has been fixed, and the VNC client now reliably connects to UEFI VMs after the migration is complete.

Jira:RHELPLAN-135600

**The installer shows the expected system disk to install RHEL on VM**

Previously, when installing RHEL on a VM using `virtio-scsi` devices, it was possible that these devices did not appear in the installer because of a `device-mapper-multipath` bug. Consequently, during installation, if some devices had a serial set and some did not, the `multipath` command was claiming all the devices that had a serial. Due to this, the installer was unable to find the expected system disk to install RHEL in the VM.

With this update, `multipath` correctly sets the devices with no serial as having no World Wide Identifier (WWID) and ignores them. On installation, `multipath` only claims devices that `multipathd` uses to bind a multipath device, and the installer shows the expected system disk to install RHEL in the VM.

Bugzilla:1926147

# Chapter 9. Technology Previews

This part provides a list of all Technology Previews available in Red Hat Enterprise Linux 9.

For information on Red Hat scope of support for Technology Preview features, see [Technology Preview Features Support Scope](https://access.redhat.com/support/offerings/techpreview/).

## 9.1. Installer and image creation

**NVMe over Fibre Channel devices are now available in RHEL installer as a Technology Preview**

You can now add NVMe over Fibre Channel devices to your RHEL installation as a Technology Preview. In RHEL Installer, you can select these devices under the NVMe Fabrics Devices section while adding disks on the Installation Destination screen.

[Bugzilla:2107346](https://bugzilla.redhat.com/show_bug.cgi?id=2107346)

## 9.2. Shells and command-line tools

**GIMP available as a Technology Preview in RHEL 9**

GNU Image Manipulation Program (GIMP) 2.99.8 is now available in RHEL 9 as a Technology Preview. The `gimp` package version 2.99.8 is a pre-release version with a set of improvements, but a limited set of features and no guarantee for stability. As soon as the official GIMP 3 is released, it will be introduced into RHEL 9 as an update of this pre-release version.

In RHEL 9, you can install `gimp` easily as an RPM package.

Bugzilla:2047161

## 9.3. Infrastructure services

**Socket API for TuneD available as a Technology Preview**

The socket API for controlling TuneD through Unix domain socket is now available as a Technology Preview. The socket API maps one-to-one with the D-Bus API and provides an alternative communication method for cases where D-Bus is not available. By using the socket API, you can control the TuneD daemon to optimize the performance, and change the values of various tuning parameters. The socket API is disabled by default, you can enable it in the `tuned-main.conf` file.

[Bugzilla:2113900](https://bugzilla.redhat.com/show_bug.cgi?id=2113900)

## 9.4. Security

**`gnutls` now uses KTLS as a Technology Preview**

The updated `gnutls` packages can use Kernel TLS (KTLS) for accelerating data transfer on encrypted channels as a Technology Preview. To enable KTLS, add the `tls.ko` kernel module using the `modprobe` command, and create a new configuration file `/etc/crypto-policies/local.d/gnutls-ktls.txt` for the system-wide cryptographic policies with the following content:

```
[global]
ktls = true
```

Note that the current version does not support updating traffic keys through TLS `KeyUpdate` messages, which impacts the security of AES-GCM ciphersuites. See the [RFC 7841 - TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446#section-5.5) document for more information.

Bugzilla:2042009

## 9.5. Networking

**WireGuard VPN is available as a Technology Preview**

WireGuard, which Red Hat provides as an unsupported Technology Preview, is a high-performance VPN solution that runs in the Linux kernel. It uses modern cryptography and is easier to configure than other VPN solutions. Additionally, the small code-basis of WireGuard reduces the surface for attacks and, therefore, improves the security.

For further details, see [Setting up a WireGuard VPN](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/assembly_setting-up-a-wireguard-vpn_configuring-and-managing-networking).

Bugzilla:1613522

**KTLS available as a Technology Preview**

RHEL provides Kernel Transport Layer Security (KTLS) as a Technology Preview. KTLS handles TLS records using the symmetric encryption or decryption algorithms in the kernel for the AES-GCM cipher. KTLS also includes the interface for offloading TLS record encryption to Network Interface Controllers (NICs) that provides this functionality.

Bugzilla:1570255

**The `systemd-resolved` service is available as a Technology Preview**

The `systemd-resolved` service provides name resolution to local applications. The service implements a caching and validating DNS stub resolver, a Link-Local Multicast Name Resolution (LLMNR), and Multicast DNS resolver and responder.

Note that `systemd-resolved` is an unsupported Technology Preview.

[Bugzilla:2020529](https://bugzilla.redhat.com/show_bug.cgi?id=2020529)

## 9.6. Kernel

**SGX available as a Technology Preview**

**Software Guard Extensions** (SGX) is an Intel® technology for protecting software code and data from disclosure and modification. The RHEL kernel partially provides the SGX v1 and v1.5 functionality. The version 1 enables platforms using the **Flexible Launch Control** mechanism to use the SGX technology.

Bugzilla:1874182

**The Intel data streaming accelerator driver for kernel is available as a Technology Preview**

The Intel data streaming accelerator driver (IDXD) for the kernel is currently available as a Technology Preview. It is an Intel CPU integrated accelerator and includes the shared work queue with process address space ID (pasid) submission and shared virtual memory (SVM).

[Bugzilla:2030412](https://bugzilla.redhat.com/show_bug.cgi?id=2030412)

**The Soft-iWARP driver is available as a Technology Preview**

Soft-iWARP (siw) is a software, Internet Wide-area RDMA Protocol (iWARP), kernel driver for Linux. Soft-iWARP implements the iWARP protocol suite over the TCP/IP network stack. This protocol suite is fully implemented in software and does not require a specific Remote Direct Memory Access (RDMA) hardware. Soft-iWARP enables a system with a standard Ethernet adapter to connect to an iWARP adapter or to another system with already installed Soft-iWARP.

Bugzilla:2023416

**SGX available as a Technology Preview**

**Software Guard Extensions** (SGX) is an Intel® technology for protecting software code and data from disclosure and modification. The RHEL kernel partially provides the SGX v1 and v1.5 functionality. Version 1 enables platforms using the **Flexible Launch Control** mechanism to use the SGX technology. Version 2 adds **Enclave Dynamic Memory Management** (EDMM). Notable features include:

- Modifying EPCM permissions of regular enclave pages that belong to an initialized enclave.
- Dynamic addition of regular enclave pages to an initialized enclave.
- Expanding an initialized enclave to accommodate more threads.
- Removing regular and TCS pages from an initialized enclave.

Bugzilla:1660337

**`rvu_af`, `rvu_nicpf`, and `rvu_nicvf` available as Technology Preview**

The following kernel modules are available as Technology Preview for Marvell OCTEON TX2 Infrastructure Processor family:

- `rvu_nicpf` - Marvell OcteonTX2 NIC Physical Function driver
- `rvu_nicvf` - Marvell OcteonTX2 NIC Virtual Function driver
- `rvu_nicvf` - Marvell OcteonTX2 RVU Admin Function driver

Bugzilla:2040643

## 9.7. File systems and storage

**DAX is now available for ext4 and XFS as a Technology Preview**

In RHEL 9, the DAX file system is available as a Technology Preview. DAX provides means for an application to directly map persistent memory into its address space. To use DAX, a system must have some form of persistent memory available, usually in the form of one or more Non-Volatile Dual In-line Memory Modules (NVDIMMs), and a DAX compatible file system must be created on the NVDIMM(s). Also, the file system must be mounted with the `dax` mount option. Then, an `mmap` of a file on the dax-mounted file system results in a direct mapping of storage into the application’s address space.

Bugzilla:1995338

**Stratis is available as a Technology Preview**

Stratis is a local storage manager. It provides managed file systems on top of pools of storage with additional features to the user:

- Manage snapshots and thin provisioning
- Automatically grow file system sizes as needed
- Maintain file systems

To administer Stratis storage, use the `stratis` utility, which communicates with the `stratisd` background service.

Stratis is provided as a Technology Preview.

For more information, see the Stratis documentation: [Setting up Stratis file systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/setting-up-stratis-file-systems_managing-file-systems).

[Bugzilla:2041558](https://bugzilla.redhat.com/show_bug.cgi?id=2041558)

**NVMe-oF Discovery Service features available as a Technology Preview**

The NVMe-oF Discovery Service features, defined in the NVMexpress.org Technical Proposals (TP) 8013 and 8014, are available as a Technology Preview. To preview these features, use the `nvme-cli 2.0` package and attach the host to an NVMe-oF target device that implements TP-8013 or TP-8014. For more information about TP-8013 and TP-8014, see the NVM Express 2.0 Ratified TPs from the [https://nvmexpress.org/specifications/](https://nvmexpress.org/specifications/) website.

Bugzilla:2021672

**`nvme-stas` package available as a Technology Preview**

The `nvme-stas` package, which is a Central Discovery Controller (CDC) client for Linux, is now available as a Technology Preview. It handles Asynchronous Event Notifications (AEN), Automated NVMe subsystem connection controls, Error handling and reporting, and Automatic (`zeroconf`) and Manual configuration.

This package consists of two daemons, Storage Appliance Finder (`stafd`) and Storage Appliance Connector (`stacd`).

Bugzilla:1893841

**NVMe TP 8006 in-band authentication available as a Technology Preview**

Implementing Non-Volatile Memory Express (NVMe) TP 8006, which is an in-band authentication for NVMe over Fabrics (NVMe-oF) is now available as an unsupported Technology Preview. The NVMe Technical Proposal 8006 defines the `DH-HMAC-CHAP` in-band authentication protocol for NVMe-oF, which is provided with this enhancement.

For more information, see the `dhchap-secret` and `dhchap-ctrl-secret` option descriptions in the `nvme-connect(1)` man page.

Bugzilla:2027304

## 9.8. Compilers and development tools

**`jmc-core` and `owasp-java-encoder` available as a Technology Preview**

RHEL 9 is distributed with the `jmc-core` and `owasp-java-encoder` packages as Technology Preview features for the AMD and Intel 64-bit architectures.

`jmc-core` is a library providing core APIs for Java Development Kit (JDK) Mission Control, including libraries for parsing and writing JDK Flight Recording files, as well as libraries for Java Virtual Machine (JVM) discovery through Java Discovery Protocol (JDP).

The `owasp-java-encoder` package provides a collection of high-performance low-overhead contextual encoders for Java.

Note that since RHEL 9.2, `jmc-core` and `owasp-java-encoder` are available in the CodeReady Linux Builder (CRB) repository, which you must explicitly enable. See [How to enable and make use of content within CodeReady Linux Builder](https://access.redhat.com/articles/4348511) for more information.

[Bugzilla:1980981](https://bugzilla.redhat.com/show_bug.cgi?id=1980981)

## 9.9. Identity Management

**DNSSEC available as Technology Preview in IdM**

Identity Management (IdM) servers with integrated DNS now implement DNS Security Extensions (DNSSEC), a set of extensions to DNS that enhance security of the DNS protocol. DNS zones hosted on IdM servers can be automatically signed using DNSSEC. The cryptographic keys are automatically generated and rotated.

Users who decide to secure their DNS zones with DNSSEC are advised to read and follow these documents:

- [DNSSEC Operational Practices, Version 2](https://datatracker.ietf.org/doc/html/rfc6781)
- [Secure Domain Name System (DNS) Deployment Guide](http://dx.doi.org/10.6028/NIST.SP.800-81-2)
- [DNSSEC Key Rollover Timing Considerations](https://datatracker.ietf.org/doc/html/rfc7583)

Note that IdM servers with integrated DNS use DNSSEC to validate DNS answers obtained from other DNS servers. This might affect the availability of DNS zones that are not configured in accordance with recommended naming practices.

[Bugzilla:2084180](https://bugzilla.redhat.com/show_bug.cgi?id=2084180)

**Identity Management JSON-RPC API available as Technology Preview**

An API is available for Identity Management (IdM). To view the API, IdM also provides an API browser as a Technology Preview.

Previously, the IdM API was enhanced to enable multiple versions of API commands. These enhancements could change the behavior of a command in an incompatible way. Users are now able to continue using existing tools and scripts even if the IdM API changes. This enables:

- Administrators to use previous or later versions of IdM on the server than on the managing client.
- Developers can use a specific version of an IdM call, even if the IdM version changes on the server.

In all cases, the communication with the server is possible, regardless if one side uses, for example, a newer version that introduces new options for a feature.

For details on using the API, see [Using the Identity Management API to Communicate with the IdM Server (TECHNOLOGY PREVIEW)](https://access.redhat.com/articles/2728021).

[Bugzilla:2084166](https://bugzilla.redhat.com/show_bug.cgi?id=2084166)

**sssd-idp sub-package available as a Technology Preview**

The `sssd-idp` sub-package for SSSD contains the `oidc_child` and krb5 `idp` plugins, which are client-side components that perform OAuth2 authentication against Identity Management (IdM) servers. This feature is available only with IdM servers on RHEL 9.1 and later.

[Bugzilla:2065693](https://bugzilla.redhat.com/show_bug.cgi?id=2065693)

**SSSD internal krb5 idp plugin available as a Technology Preview**

The SSSD krb5 `idp` plugin allows you to authenticate against an external identity provider (IdP) using the OAuth2 protocol. This feature is available only with IdM servers on RHEL 9.1 and later.

[Bugzilla:2056482](https://bugzilla.redhat.com/show_bug.cgi?id=2056482)

**RHEL IdM allows delegating user authentication to external identity providers as a Technology Preview**

In RHEL IdM, you can now associate users with external identity providers (IdP) that support the OAuth 2 device authorization flow. When these users authenticate with the SSSD version available in RHEL 9.1 or later, they receive RHEL IdM single sign-on capabilities with Kerberos tickets after performing authentication and authorization at the external IdP.

Notable features include:

- Adding, modifying, and deleting references to external IdPs with `ipa idp-*` commands
- Enabling IdP authentication for users with the `ipa user-mod --user-auth-type=idp` command

For additional information, see [Using external identity providers to authenticate to IdM](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_idm_users_groups_hosts_and_access_control_rules/assembly_using-external-identity-providers-to-authenticate-to-idm_managing-users-groups-hosts).

[Bugzilla:2069202](https://bugzilla.redhat.com/show_bug.cgi?id=2069202)

## 9.10. Desktop

**GNOME for the 64-bit ARM architecture available as a Technology Preview**

The GNOME desktop environment is available for the 64-bit ARM architecture as a Technology Preview.

You can now connect to the desktop session on a 64-bit ARM server using VNC. As a result, you can manage the server using graphical applications.

A limited set of graphical applications is available on 64-bit ARM. For example:

- The Firefox web browser
- Red Hat Subscription Manager (`subscription-manager-cockpit`)
- Firewall Configuration (`firewall-config`)
- Disk Usage Analyzer (`baobab`)

Using Firefox, you can connect to the Cockpit service on the server.

Certain applications, such as LibreOffice, only provide a command-line interface, and their graphical interface is disabled.

Jira:RHELPLAN-27394

**GNOME for the IBM Z architecture available as a Technology Preview**

The GNOME desktop environment is available for the IBM Z architecture as a Technology Preview.

You can now connect to the desktop session on an IBM Z server using VNC. As a result, you can manage the server using graphical applications.

A limited set of graphical applications is available on IBM Z. For example:

- The Firefox web browser
- Red Hat Subscription Manager (`subscription-manager-cockpit`)
- Firewall Configuration (`firewall-config`)
- Disk Usage Analyzer (`baobab`)

Using Firefox, you can connect to the Cockpit service on the server.

Certain applications, such as LibreOffice, only provide a command-line interface, and their graphical interface is disabled.

Jira:RHELPLAN-27737

## 9.11. Graphics infrastructures

**Intel Arc A-Series graphics available as a Technology Preview**

Intel Arc A-Series graphics, also known as Alchemist or DG2, are now available as a Technology Preview.

To enable hardware acceleration with Intel Arc A-Series graphics, add the following option on the kernel command line:

```
i915.force_probe=*pci-id*
```

In this option, replace `*pci-id*` with either of the following:

- The PCI ID of your Intel GPU.
- The `*` character to enable the i915 driver with all alpha-quality hardware.

Bugzilla:2041690

## 9.12. The web console

**Stratis available as a Technology Preview in the RHEL web console**

With this update, the Red Hat Enterprise Linux web console provides the ability to manage Stratis storage as a Technology Preview.

To learn more about Stratis, see [What is Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/setting-up-stratis-file-systems_managing-file-systems#the-purpose-and-features-of-stratis_setting-up-stratis-file-systems).

Jira:RHELPLAN-122345

## 9.13. Virtualization

**Creating nested virtual machines**

Nested KVM virtualization is provided as a Technology Preview for KVM virtual machines (VMs) running on Intel, AMD64, and IBM Z hosts with RHEL 9. With this feature, a RHEL 7, RHEL 8, or RHEL 9 VM that runs on a physical RHEL 9 host can act as a hypervisor, and host its own VMs.

Jira:RHELDOCS-17040

**Intel SGX available for VMs as a Technology Preview**

As a Technology Preview, the Intel Software Guard Extensions (SGX) can now be configured for virtual machines (VMs) hosted on RHEL 9. SGX helps protect data integrity and confidentiality for specific processes on Intel hardware. After you set up SGX on your host, the feature is passed on to its VMs, so that the guest operating systems (OSs) can use it.

Note that for a guest OS to use SGX, you must first install SGX drivers for that specific OS. In addition, SGX on your host cannot memory-encrypt VMs.

Jira:RHELPLAN-69761

**AMD SEV and SEV-ES for KVM virtual machines**

As a Technology Preview, RHEL 9 provides the Secure Encrypted Virtualization (SEV) feature for AMD EPYC host machines that use the KVM hypervisor. If enabled on a virtual machine (VM), SEV encrypts the VM’s memory to protect the VM from access by the host. This increases the security of the VM.

In addition, the enhanced Encrypted State version of SEV (SEV-ES) is also provided as Technology Preview. SEV-ES encrypts all CPU register contents when a VM stops running. This prevents the host from modifying the VM’s CPU registers or reading any information from them.

Note that SEV and SEV-ES work only on the 2nd generation of AMD EPYC CPUs (codenamed Rome) or later. Also note that RHEL 9 includes SEV and SEV-ES encryption, but not the SEV and SEV-ES security attestation.

Jira:RHELPLAN-65217

**Virtualization is now available on ARM 64**

As a Technology Preview, it is now possible to create KVM virtual machines on systems using ARM 64 CPUs.

Jira:RHELPLAN-103993

**`virtio-mem` is now available on AMD64, Intel 64, and ARM 64**

As a Technology Preview, RHEL 9 introduces the `virtio-mem` feature on AMD64, Intel 64, and ARM 64 systems. Using `virtio-mem` makes it possible to dynamically add or remove host memory in virtual machines (VMs).

To use `virtio-mem`, define `virtio-mem` memory devices in the XML configuration of a VM and use the `virsh update-memory-device` command to request memory device size changes while the VM is running. To see the current memory size exposed by such memory devices to a running VM, view the XML configuration of the VM.

[Bugzilla:2014487](https://bugzilla.redhat.com/show_bug.cgi?id=2014487), [Bugzilla:2044172](https://bugzilla.redhat.com/show_bug.cgi?id=2044172), [Bugzilla:2044162](https://bugzilla.redhat.com/show_bug.cgi?id=2044162)

**Intel TDX in RHEL guests**

As a Technology Preview, the Intel Trust Domain Extension (TDX) feature can now be used in RHEL 9.2 guest operating systems. If the host system supports TDX, you can deploy hardware-isolated RHEL 9 virtual machines (VMs), called trust domains (TDs). Note, however, that TDX currently does not work with `kdump`, and enabling TDX will cause `kdump` to fail on the VM.

Bugzilla:1955275

**A unified kernel image of RHEL is now available as a Technology Preview**

As a Technology Preview, you can now obtain the RHEL kernel as a unified kernel image (UKI) for virtual machines (VMs). A unified kernel image combines the kernel, initramfs, and kernel command line into a single signed binary file.

UKIs can be used in virtualized and cloud environments, especially in confidential VMs where strong SecureBoot capabilities are required. The UKI is available as a `kernel-uki-virt` package in RHEL 9 repositories.

Currently, the RHEL UKI can only be used in a UEFI boot configuration.

Bugzilla:2142102

**Intel vGPU available as a Technology Preview**

As a Technology Preview, it is possible to divide a physical Intel GPU device into multiple virtual devices referred to as `mediated devices`. These mediated devices can then be assigned to multiple virtual machines (VMs) as virtual GPUs. As a result, these VMs share the performance of a single physical Intel GPU.

Note that this feature is deprecated and will be removed entirely in a future RHEL release.

Jira:RHELDOCS-17050

## 9.14. RHEL in cloud environments

**RHEL is now available on Azure confidential VMs as a Technology Preview**

With the updated RHEL kernel, you can now create and run RHEL confidential virtual machines (VMs) on Microsoft Azure as a Technology Preview. The newly added unified kernel image (UKI) now enables booting encrypted confidential VM images on Azure. The UKI is available as a `kernel-uki-virt` package in RHEL 9 repositories.

Currently, the RHEL UKI can only be used in a UEFI boot configuration.

Jira:RHELPLAN-139800

## 9.15. Containers

**Quadlet in Podman is now available as a Technology Preview**

Beginning with Podman v4.4, you can use Quadlet to automatically generate a `systemd` service file from the container description as a Technology Preview. The container description is in the `systemd` unit file format. The description focuses on the relevant container details and hides the technical complexity of running containers under `systemd`. The Quadlets are easier to write and maintain than the `systemd` unit files.

For more details, see the [upstream documentation](https://github.com/containers/quadlet) and [Make systemd better for Podman with Quadlet](https://www.redhat.com/sysadmin/quadlet-podman).

Jira:RHELPLAN-148394

**Clients for sigstore signatures with Fulcio and Rekor are now available as a Technology Preview**

With Fulcio and Rekor servers, you can now create signatures by using short-term certificates based on an OpenID Connect (OIDC) server authentication, instead of manually managing a private key. Clients for sigstore signatures with Fulcio and Rekor are now available as a Technology Preview. This added functionality is the client side support only, and does not include either the Fulcio or Rekor servers.

Add the `fulcio` section in the `policy.json` file. To sign container images, use the `podman push --sign-by-sigstore=file.yml` or `skopeo copy --sign-by-sigstore=*file.yml*` commands, where `*file.yml*` is the sigstore signing parameter file.

To verify signatures, add the `fulcio` section and the `rekorPublicKeyPath` or `rekorPublicKeyData` fields in the `policy.json` file. For more information, see `containers-policy.json` man page.

Jira:RHELPLAN-136611

**The `podman-machine` command is unsupported**

The `podman-machine` command for managing virtual machines, is available only as a Technology Preview. Instead, run Podman directly from the command line.

Jira:RHELDOCS-16861

# Chapter 10. Deprecated functionality

This part provides an overview of functionality that has been *deprecated* in Red Hat Enterprise Linux 9.

Deprecated functionality will likely not be supported in future major releases of this product and is not recommended for new deployments. For the most recent list of deprecated functionality within a particular major release, refer to the latest version of release documentation.

The support status of deprecated functionality remains unchanged within Red Hat Enterprise Linux 9. For information about the length of support, see [Red Hat Enterprise Linux Life Cycle](https://access.redhat.com/support/policy/updates/errata) and [Red Hat Enterprise Linux Application Streams Life Cycle](https://access.redhat.com/support/policy/updates/rhel-app-streams-life-cycle).

Deprecated hardware components are not recommended for new deployments on the current or future major releases. Hardware driver updates are limited to security and critical fixes only. Red Hat recommends replacing this hardware as soon as reasonably feasible.

A package can be deprecated and not recommended for further use. Under certain circumstances, a package can be removed from a product. Product documentation then identifies more recent packages that offer functionality similar, identical, or more advanced to the one deprecated, and provides further recommendations.

For information regarding functionality that is present in RHEL 8 but has been *removed* in RHEL 9, see [Considerations in adopting RHEL 9](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/considerations_in_adopting_rhel_9/).

## 10.1. Installer and image creation

**Deprecated Kickstart commands**

The following Kickstart commands have been deprecated:

- `timezone --ntpservers`
- `timezone --nontp`
- `logging --level`
- `%packages --excludeWeakdeps`
- `%packages --instLangs`
- `%anaconda`
- `pwpolicy`

Note that where only specific options are listed, the base command and its other options are still available and not deprecated. Using the deprecated commands in Kickstart files prints a warning in the logs. You can turn the deprecated command warnings into errors with the `inst.ksstrict` boot option.

Bugzilla:1899167

**User and Group customizations in the `edge-commit` and `edge-container` blueprints have been deprecated**

Specifying a user or group customization in the blueprints is deprecated for the `edge-commit` and `edge-container` image types, because the user customization disappears when you upgrade the image and do not specify the user in the blueprint again. Therefore, you should specify the users and groups directly in the blueprints for edge image types which are used to deploy an existing OSTree commit, such as `edge-raw-image`, `edge-installer`, and `edge-simplified-installer`.

Note that specifying a user or group customization in blueprints remains supported, but the support will be eventually removed.

[Bugzilla:2173928](https://bugzilla.redhat.com/show_bug.cgi?id=2173928)

## 10.2. Subscription management

**The `--token` option of the `subscription-manager` command is deprecated**

The `--token=<TOKEN>` option of the `subscription-manager register` command is an authentication method that helps register your system to Red Hat. This option depends on capabilities offered by the entitlement server. The default entitlement server, `subscription.rhsm.redhat.com`, is planning to turn off this capability. As a consequence, attempting to use `subscription-manager register --token=<TOKEN>` might fail with the following error message:

```
Token authentication not supported by the entitlement server
```

You can continue registering your system using other authorization methods, such as including paired options `--username / --password` and `--org / --activationkey` of the `subscription-manager register` command.

[Bugzilla:2163716](https://bugzilla.redhat.com/show_bug.cgi?id=2163716)

## 10.3. Shells and command-line tools

**The `dump` utility from the `dump` package has been deprecated**

The `dump` utility used for backup of file systems has been deprecated and will not be available in RHEL 9.

In RHEL 9, Red Hat recommends using the `tar`, `dd`, or `bacula`, backup utility, based on type of usage, which provides full and safe backups on ext2, ext3, and ext4 file systems.

Note that the `restore` utility from the `dump` package remains available and supported in RHEL 9 and is available as the `restore` package.

Bugzilla:1997366

**The SQLite database backend in Bacula has been deprecated**

The Bacula backup system supported multiple database backends: PostgreSQL, MySQL, and SQLite. The SQLite backend has been deprecated and will become unsupported in a later release of RHEL. As a replacement, migrate to one of the other backends (PostgreSQL or MySQL) and do not use the SQLite backend in new deployments.

[Bugzilla:2089395](https://bugzilla.redhat.com/show_bug.cgi?id=2089395)

## 10.4. Security

**SHA-1 is deprecated for cryptographic purposes**

The usage of the SHA-1 message digest for cryptographic purposes has been deprecated in RHEL 9. The digest produced by SHA-1 is not considered secure because of many documented successful attacks based on finding hash collisions. The RHEL core crypto components no longer create signatures using SHA-1 by default. Applications in RHEL 9 have been updated to avoid using SHA-1 in security-relevant use cases.

Among the exceptions, the HMAC-SHA1 message authentication code and the Universal Unique Identifier (UUID) values can still be created using SHA-1 because these use cases do not currently pose security risks. SHA-1 also can be used in limited cases connected with important interoperability and compatibility concerns, such as Kerberos and WPA-2. See the [List of RHEL applications using cryptography that is not compliant with FIPS 140-3](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/using-the-system-wide-cryptographic-policies_security-hardening#ref_list-of-rhel-applications-using-cryptography-that-is-not-compliant-with-fips-140-3_using-the-system-wide-cryptographic-policies) section in the [RHEL 9 Security hardening document](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/index) for more details.

If your scenario requires the use of SHA-1 for verifying existing or third-party cryptographic signatures, you can enable it by entering the following command:

```
# update-crypto-policies --set DEFAULT:SHA1
```

Alternatively, you can switch the system-wide crypto policies to the `LEGACY` policy. Note that `LEGACY` also enables many other algorithms that are not secure.

Jira:RHELPLAN-110763

**`fapolicyd.rules` is deprecated**

The `/etc/fapolicyd/rules.d/` directory for files containing allow and deny execution rules replaces the `/etc/fapolicyd/fapolicyd.rules` file. The `fagenrules` script now merges all component rule files in this directory to the `/etc/fapolicyd/compiled.rules` file. Rules in `/etc/fapolicyd/fapolicyd.trust` are still processed by the `fapolicyd` framework but only for ensuring backward compatibility.

[Bugzilla:2054740](https://bugzilla.redhat.com/show_bug.cgi?id=2054740)

**SCP is deprecated in RHEL 9**

The secure copy protocol (SCP) is deprecated because it has known security vulnerabilities. The SCP API remains available for the RHEL 9 lifecycle but using it reduces system security.

- In the `scp` utility, SCP is replaced by the SSH File Transfer Protocol (SFTP) by default.
- The OpenSSH suite does not use SCP in RHEL 9.
- SCP is deprecated in the `libssh` library.

Jira:RHELPLAN-99136

**Digest-MD5 in SASL is deprecated**

The Digest-MD5 authentication mechanism in the Simple Authentication Security Layer (SASL) framework is deprecated, and it might be removed from the `cyrus-sasl` packages in a future major release.

Bugzilla:1995600

**OpenSSL deprecates MD2, MD4, MDC2, Whirlpool, Blowfish, CAST, DES, IDEA, RC2, RC4, RC5, SEED, and PBKDF1**

The OpenSSL project has deprecated a set of cryptographic algorithms because they are insecure, uncommonly used, or both. Red Hat also discourages the use of those algorithms, and RHEL 9 provides them for migrating encrypted data to use new algorithms. Users must not depend on those algorithms for the security of their systems.

The implementations of the following algorithms have been moved to the legacy provider in OpenSSL: MD2, MD4, MDC2, Whirlpool, Blowfish, CAST, DES, IDEA, RC2, RC4, RC5, SEED, and PBKDF1.

See the `/etc/pki/tls/openssl.cnf` configuration file for instructions on how to load the legacy provider and enable support for the deprecated algorithms.

[Bugzilla:1975836](https://bugzilla.redhat.com/show_bug.cgi?id=1975836)

**`/etc/system-fips` is now deprecated**

Support for indicating FIPS mode through the `/etc/system-fips` file has been removed, and the file will not be included in future versions of RHEL. To install RHEL in FIPS mode, add the `fips=1` parameter to the kernel command line during the system installation. You can check whether RHEL operates in FIPS mode by using the `fips-mode-setup --check` command.

Jira:RHELPLAN-103232

**`libcrypt.so.1` is now deprecated**

The `libcrypt.so.1` library is now deprecated, and it might be removed in a future version of RHEL.

[Bugzilla:2034569](https://bugzilla.redhat.com/show_bug.cgi?id=2034569)

**OpenSSL requires padding for RSA encryption in FIPS mode**

OpenSSL no longer supports RSA encryption without padding in FIPS mode. RSA encryption without padding is uncommon and is rarely used. Note that key encapsulation with RSA (RSASVE) does not use padding but is still supported.

[Bugzilla:2168665](https://bugzilla.redhat.com/show_bug.cgi?id=2168665)

## 10.5. Networking

**Network teams are deprecated in RHEL 9**

The `teamd` service and the `libteam` library are deprecated in Red Hat Enterprise Linux 9 and will be removed in the next major release. As a replacement, configure a bond instead of a network team.

Red Hat focuses its efforts on kernel-based bonding to avoid maintaining two features, bonds and teams, that have similar functions. The bonding code has a high customer adoption, is robust, and has an active community development. As a result, the bonding code receives enhancements and updates.

For details about how to migrate a team to a bond, see [Migrating a network team configuration to network bond](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_migrating-a-network-team-configuration-to-network-bond_configuring-network-teaming).

Bugzilla:1935544

**NetworkManager connection profiles in `ifcfg` format are deprecated**

In RHEL 9.0 and later, connection profiles in `ifcfg` format are deprecated. The next major RHEL release will remove the support for this format. However, in RHEL 9, NetworkManager still processes and updates existing profiles in this format if you modify them.

By default, NetworkManager now stores connection profiles in keyfile format in the `/etc/NetworkManager/system-connections/` directory. Unlike the `ifcfg` format, the keyfile format supports all connection settings that NetworkManager provides. For further details about the keyfile format and how to migrate profiles, see [NetworkManager connection profiles in keyfile format](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/assembly_networkmanager-connection-profiles-in-keyfile-format_configuring-and-managing-networking).

Bugzilla:1894877

**The `iptables` back end in `firewalld` is deprecated**

In RHEL 9, the `iptables` framework is deprecated. As a consequence, the `iptables` backend and the `direct interface` in `firewalld` are also deprecated. Instead of the `direct interface` you can use the native features in `firewalld` to configure the required rules.

[Bugzilla:2089200](https://bugzilla.redhat.com/show_bug.cgi?id=2089200)

## 10.6. Kernel

**ATM encapsulation is deprecated in RHEL 9**

Asynchronous Transfer Mode (ATM) encapsulation enables Layer-2 (Point-to-Point Protocol, Ethernet) or Layer-3 (IP) connectivity for the ATM Adaptation Layer 5 (AAL-5). Red Hat has not been providing support for ATM NIC drivers since RHEL 7. The support for ATM implementation is being dropped in RHEL 9. These protocols are currently used only in chipsets, which support the ADSL technology and are being phased out by manufacturers. Therefore, ATM encapsulation is deprecated in Red Hat Enterprise Linux 9.

For more information, see [PPP Over AAL5](https://www.rfc-editor.org/rfc/rfc2364), [Multiprotocol Encapsulation over ATM Adaptation Layer 5](https://www.rfc-editor.org/rfc/rfc2684), and [Classical IP and ARP over ATM](https://www.rfc-editor.org/rfc/rfc1577).

[Bugzilla:2058153](https://bugzilla.redhat.com/show_bug.cgi?id=2058153)

**The `kexec_load` system call for `kexec-tools` has been deprecated**

The `kexec_load` system call, which loads the second kernel, will not be supported in future RHEL releases. The `kexec_file_load` system call replaces `kexec_load` and is now the default system call on all architectures.

Bugzilla:2113873

**Network teams are deprecated in RHEL 9**

The `teamd` service and the `libteam` library are deprecated in Red Hat Enterprise Linux 9 and will be removed in the next major release. As a replacement, configure a bond instead of a network team.

Red Hat focuses its efforts on kernel-based bonding to avoid maintaining two features, bonds and teams, that have similar functions. The bonding code has a high customer adoption, is robust, and has an active community development. As a result, the bonding code receives enhancements and updates.

For details about how to migrate a team to a bond, see [Migrating a network team configuration to network bond](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_migrating-a-network-team-configuration-to-network-bond_configuring-network-teaming).

Bugzilla:2013884

## 10.7. File systems and storage

**`lvm2-activation-generator` and its generated services removed in RHEL 9.0**

The `lvm2-activation-generator` program and its generated services `lvm2-activation`, `lvm2-activation-early`, and `lvm2-activation-net` are removed in RHEL 9.0. The `lvm.conf event_activation` setting, used to activate the services, is no longer functional. The only method for auto activating volume groups is event based activation.

[Bugzilla:2038183](https://bugzilla.redhat.com/show_bug.cgi?id=2038183)

## 10.8. Dynamic programming languages, web and database servers

**`libdb` has been deprecated**

RHEL 8 and RHEL 9 currently provide Berkeley DB (`libdb`) version 5.3.28, which is distributed under the LGPLv2 license. The upstream Berkeley DB version 6 is available under the AGPLv3 license, which is more restrictive.

The `libdb` package is deprecated as of RHEL 9 and might not be available in future major RHEL releases.

In addition, cryptographic algorithms have been removed from `libdb` in RHEL 9 and multiple `libdb` dependencies have been removed from RHEL 9.

Users of `libdb` are advised to migrate to a different key-value database. For more information, see the Knowledgebase article [Available replacements for the deprecated Berkeley DB (libdb) in RHEL](https://access.redhat.com/articles/6464541).

Bugzilla:1927780, Jira:RHELPLAN-80695, [Bugzilla:1974657](https://bugzilla.redhat.com/show_bug.cgi?id=1974657)

## 10.9. Compilers and development tools

**Smaller size of keys than 2048 are deprecated by `openssl` 3.0**

Key sizes smaller than 2048 bits are deprecated by `openssl` 3.0 and no longer work in Go’s FIPS mode.

[Bugzilla:2111072](https://bugzilla.redhat.com/show_bug.cgi?id=2111072)

**Some `PKCS1` v1.5 modes are now deprecated**

Some `PKCS1` v1.5 modes are not approved in `FIPS-140-3` for encryption and are disabled. They will no longer work in Go’s FIPS mode.

Bugzilla:2092016

## 10.10. Identity Management

**`SHA-1` in OpenDNSSec is now deprecated**

OpenDNSSec supports exporting Digital Signatures and authentication records using the `SHA-1` algorithm. The use of the `SHA-1` algorithm is no longer supported. With the RHEL 9 release, `SHA-1` in OpenDNSSec is deprecated and it might be removed in a future minor release. Additionally, OpenDNSSec support is limited to its integration with Red Hat Identity Management. OpenDNSSec is not supported standalone.

[Bugzilla:1979521](https://bugzilla.redhat.com/show_bug.cgi?id=1979521)

**The SSSD implicit files provider domain is disabled by default**

The SSSD implicit `files` provider domain, which retrieves user information from local files such as `/etc/shadow` and group information from `/etc/groups`, is now disabled by default.

To retrieve user and group information from local files with SSSD:

1.

Configure SSSD. Choose one of the following options:

1.

Explicitly configure a local domain with the `id_provider=files` option in the `sssd.conf` configuration file.

```
[domain/local]
id_provider=files
...
```

2.

Enable the `files` provider by setting `enable_files_domain=true` in the `sssd.conf` configuration file.

```
[sssd]
enable_files_domain = true
```

2.

Configure the name services switch.

```
# authselect enable-feature with-files-provider
```

Jira:RHELPLAN-100639

**`-h` and `-p` options were deprecated in OpenLDAP client utilities.**

The upstream OpenLDAP project has deprecated the `-h` and `-p` options in its utilities, and recommends using the `-H` option instead to specify the LDAP URI. As a consequence, RHEL 9 has deprecated these two options in all OpenLDAP client utilities. The `-h` and `-p` options will be removed from RHEL products in future releases.

Jira:RHELPLAN-137660

**The SSSD `files` provider has been deprecated**

The SSSD `files` provider has been deprecated in Red Hat Enterprise Linux (RHEL) 9. The `files` provider might be removed from a future release of RHEL.

Jira:RHELPLAN-139805

**The `nsslapd-idlistscanlimit` parameter is deprecated and its default value has been changed**

With the new filter reordering optimization, the `nsslapd-idlistscanlimit` attribute impact on search performance is more harmful than helpful. As a result, the attribute is deprecated. Additionally, the default value has been changed to `2147483646` (unlimited).

[Bugzilla:1952241](https://bugzilla.redhat.com/show_bug.cgi?id=1952241)

**The SMB1 protocol is deprecated in Samba**

Starting with Samba 4.11, the insecure Server Message Block version 1 (SMB1) protocol is deprecated and will be removed in a future release.

To improve the security, by default, SMB1 is disabled in the Samba server and client utilities.

Jira:RHELDOCS-16612

## 10.11. Desktop

**GTK 2 is now deprecated**

The legacy GTK 2 toolkit and the following, related packages have been deprecated:

- `adwaita-gtk2-theme`
- `gnome-common`
- `gtk2`
- `gtk2-immodules`
- `hexchat`

Several other packages currently depend on GTK 2. These have been modified so that they no longer depend on the deprecated packages in a future major RHEL release.

If you maintain an application that uses GTK 2, Red Hat recommends that you port the application to GTK 4.

Jira:RHELPLAN-131882

**LibreOffice is deprecated**

The LibreOffice RPM packages are now deprecated and will be removed in a future major RHEL release. LibreOffice continues to be fully supported through the entire life cycle of RHEL 7, 8, and 9.

As a replacement for the RPM packages, Red Hat recommends that you install LibreOffice from either of the following sources provided by The Document Foundation:

- The official Flatpak package in the Flathub repository: [https://flathub.org/apps/org.libreoffice.LibreOffice](https://flathub.org/apps/org.libreoffice.LibreOffice).
- The official RPM packages: [https://www.libreoffice.org/download/download-libreoffice/](https://www.libreoffice.org/download/download-libreoffice/).

Jira:RHELDOCS-16300

## 10.12. Graphics infrastructures

**Motif has been deprecated**

The Motif widget toolkit has been deprecated in RHEL, because development in the upstream Motif community is inactive.

The following Motif packages have been deprecated, including their development and debugging variants:

- `motif`
- `openmotif`
- `openmotif21`
- `openmotif22`

Additionally, the `motif-static` package has been removed.

Red Hat recommends using the GTK toolkit as a replacement. GTK is more maintainable and provides new features compared to Motif.

Jira:RHELPLAN-98983

## 10.13. Red Hat Enterprise Linux System Roles

**The `network` System Role displays a deprecation warning when configuring teams on RHEL 9 nodes**

The network teaming capabilities have been deprecated in RHEL 9. As a result, using the `network` RHEL System Role on a RHEL 8 control node to configure a network team on RHEL 9 nodes, shows a warning about the deprecation.

[Bugzilla:1999770](https://bugzilla.redhat.com/show_bug.cgi?id=1999770)

## 10.14. Virtualization

**SecureBoot image verification using SHA1-based signatures is deprecated**

Performing SecureBoot image verification using SHA1-based signatures on UEFI (PE/COFF) executables has become deprecated. Instead, Red Hat recommends using signatures based on the SHA2 algorithm, or later.

Bugzilla:1935497

**Limited support for virtual machine snapshots**

Creating snapshots of virtual machines (VMs) is currently only supported for VMs not using the UEFI firmware. In addition, during the snapshot operation, the QEMU monitor may become blocked, which negatively impacts the hypervisor performance for certain workloads.

Also note that the current mechanism of creating VM snapshots has been deprecated, and Red Hat does not recommend using VM snapshots in a production environment. However, a new VM snapshot mechanism is under development and is planned to be fully implemented in a future minor release of RHEL 9.

Jira:RHELPLAN-15509, Bugzilla:1621944

**The virtual floppy driver has become deprecated**

The `isa-fdc` driver, which controls virtual floppy disk devices, is now deprecated, and will become unsupported in a future release of RHEL. Therefore, to ensure forward compatibility with migrated virtual machines (VMs), Red Hat discourages using floppy disk devices in VMs hosted on RHEL 9.

[Bugzilla:1965079](https://bugzilla.redhat.com/show_bug.cgi?id=1965079)

**qcow2-v2 image format is deprecated**

With RHEL 9, the qcow2-v2 format for virtual disk images has become deprecated, and will become unsupported in a future major release of RHEL. In addition, the RHEL 9 Image Builder cannot create disk images in the qcow2-v2 format.

Instead of qcow2-v2, Red Hat strongly recommends using qcow2-v3. To convert a qcow2-v2 image to a later format version, use the `qemu-img amend` command.

[Bugzilla:1951814](https://bugzilla.redhat.com/show_bug.cgi?id=1951814)

****virt-manager** has been deprecated**

The Virtual Machine Manager application, also known as **virt-manager**, has been deprecated. The RHEL web console, also known as **Cockpit**, is intended to become its replacement in a subsequent release. It is, therefore, recommended that you use the web console for managing virtualization in a GUI. Note, however, that some features available in **virt-manager** may not be yet available in the RHEL web console.

Jira:RHELPLAN-10304

**`libvirtd` has become deprecated**

The monolithic `libvirt` daemon, `libvirtd`, has been deprecated in RHEL 9, and will be removed in a future major release of RHEL. Note that you can still use `libvirtd` for managing virtualization on your hypervisor, but Red Hat recommends switching to the newly introduced modular `libvirt` daemons. For instructions and details, see the [RHEL 9 Configuring and Managing Virtualization](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/optimizing-virtual-machine-performance-in-rhel_configuring-and-managing-virtualization#proc_enabling-modular-libvirt-daemons_assembly_optimizing-libvirt-daemons) document.

Jira:RHELPLAN-113995

**Legacy CPU models are now deprecated**

A significant number of CPU models have become deprecated and will become unsupported for use in virtual machines (VMs) in a future major release of RHEL. The deprecated models are as follows:

- For Intel: models prior to Intel Xeon 55xx and 75xx Processor families (also known as Nehalem)
- For AMD: models prior to AMD Opteron G4
- For IBM Z: models prior to IBM z14

To check whether your VM is using a deprecated CPU model, use the `virsh dominfo` utility, and look for a line similar to the following in the `Messages` section:

```
tainted: use of deprecated configuration settings
deprecated configuration: CPU model 'i486'
```

[Bugzilla:2060839](https://bugzilla.redhat.com/show_bug.cgi?id=2060839)

**RDMA-based live migration is deprecated**

With this update, migrating running virtual machines using Remote Direct Memory Access (RDMA) has become deprecated. As a result, it is still possible to use the `rdma://` migration URI to request migration over RDMA, but this feature will become unsupported in a future major release of RHEL.

Jira:RHELPLAN-153267

## 10.15. Containers

**Running RHEL 9 containers on a RHEL 7 host is not supported**

Running RHEL 9 containers on a RHEL 7 host is not supported. It might work, but it is not guaranteed.

For more information, see [Red Hat Enterprise Linux Container Compatibility Matrix](https://access.redhat.com/support/policy/rhel-container-compatibility).

Jira:RHELPLAN-100087

**SHA1 hash algorithm within Podman has been deprecated**

The SHA1 algorithm used to generate the filename of the rootless network namespace is no longer supported in Podman. Therefore, rootless containers started before updating to Podman 4.1.1 or later have to be restarted if they are joined to a network (and not just using `slirp4netns`) to ensure they can connect to containers started after the upgrade.

Bugzilla:2069279

**`rhel9/pause` has been deprecated**

The `rhel9/pause` container image has been deprecated.

[Bugzilla:2106816](https://bugzilla.redhat.com/show_bug.cgi?id=2106816)

**The CNI network stack has been deprecated**

The Container Network Interface (CNI) network stack will be deprecated in a future minor version. Previously, containers connected to the single Container Network Interface (CNI) plugin only via DNS. Podman v.4.0 introduced a new Netavark network stack. You can use the Netavark network stack with Podman and other Open Container Initiative (OCI) container management applications. The Netavark network stack for Podman is also compatible with advanced Docker functionalities. Containers in multiple networks can access containers on any of those networks.

For more information, see [Switching the network stack from CNI to Netavark](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/building_running_and_managing_containers/index#proc_switching-the-network-stack-from-cni-to-netavark_assembly_setting-container-network-modes).

Jira:RHELPLAN-147725

## 10.16. Deprecated packages

This section lists packages that have been deprecated and will probably not be included in a future major release of Red Hat Enterprise Linux.

For changes to packages between RHEL 8 and RHEL 9, see [Changes to packages](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/considerations_in_adopting_rhel_9/index#assembly_changes-to-packages_considerations-in-adopting-RHEL-9) in the *Considerations in adopting RHEL 9* document.

Important

The support status of deprecated packages remains unchanged within RHEL 9. For more information about the length of support, see [Red Hat Enterprise Linux Life Cycle](https://access.redhat.com/support/policy/updates/errata) and [Red Hat Enterprise Linux Application Streams Life Cycle](https://access.redhat.com/support/policy/updates/rhel-app-streams-life-cycle).

The following packages have been deprecated in RHEL 9:

- iptables-devel
- iptables-libs
- iptables-nft
- iptables-nft-services
- iptables-utils
- libdb
- mcpp
- mod_auth_mellon
- motif
- motif-devel
- python3-pytz
- xorg-x11-server-Xorg

# Chapter 11. Known issues

This part describes known issues in Red Hat Enterprise Linux 9.2.

## 11.1. Installer and image creation

**The `auth` and `authconfig` Kickstart commands require the AppStream repository**

The `authselect-compat` package is required by the `auth` and `authconfig` Kickstart commands during installation. Without this package, the installation fails if `auth` or `authconfig` are used. However, by design, the `authselect-compat` package is only available in the AppStream repository.

To work around this problem, verify that the BaseOS and AppStream repositories are available to the installer or use the `authselect` Kickstart command during installation.

Bugzilla:1640697

**The `reboot --kexec` and `inst.kexec` commands do not provide a predictable system state**

Performing a RHEL installation with the `reboot --kexec` Kickstart command or the `inst.kexec` kernel boot parameters do not provide the same predictable system state as a full reboot. As a consequence, switching to the installed system without rebooting can produce unpredictable results.

Note that the `kexec` feature is deprecated and will be removed in a future release of Red Hat Enterprise Linux.

Bugzilla:1697896

**Unexpected SELinux policies on systems where Anaconda is running as an application**

When Anaconda is running as an application on an already installed system (for example to perform another installation to an image file using the `–image` anaconda option), the system is not prohibited to modify the SELinux types and attributes during installation. As a consequence, certain elements of SELinux policy might change on the system where Anaconda is running. To work around this problem, do not run Anaconda on the production system and execute it in a temporary virtual machine. So that the SELinux policy on a production system is not modified. Running anaconda as part of the system installation process such as installing from `boot.iso` or `dvd.iso` is not affected by this issue.

[Bugzilla:2050140](https://bugzilla.redhat.com/show_bug.cgi?id=2050140)

**`Local Media` installation source is not detected when booting the installation from a USB that is created using a third party tool**

When booting the RHEL installation from a USB that is created using a third party tool, the installer fails to detect the `Local Media` installation source (only *Red Hat CDN* is detected).

This issue occurs because the default boot option `int.stage2=` attempts to search for `iso9660` image format. However, a third party tool might create an ISO image with a different format.

As a workaround, use either of the following solution:

- When booting the installation, click the `Tab` key to edit the kernel command line, and change the boot option `inst.stage2=` to `inst.repo=`.
- To create a bootable USB device on Windows, use Fedora Media Writer.
- When using a third party tool like Rufus to create a bootable USB device, first regenerate the RHEL ISO image on a Linux system, and then use the third party tool to create a bootable USB device.

For more information on the steps involved in performing any of the specified workaround, see, [Installation media is not auto detected during the installation of RHEL 8.3](https://access.redhat.com/solutions/5751521).

Bugzilla:1877697

**The USB CD-ROM drive is not available as an installation source in Anaconda**

Installation fails when the USB CD-ROM drive is the source for it and the Kickstart `ignoredisk --only-use=` command is specified. In this case, Anaconda cannot find and use this source disk.

To work around this problem, use the `harddrive --partition=sdX --dir=/` command to install from USB CD-ROM drive. As a result, the installation does not fail.

[Bugzilla:1914955](https://bugzilla.redhat.com/show_bug.cgi?id=1914955)

**Driver disk menu fails to display user inputs on the console**

When you start RHEL installation using the `inst.dd` option on the Kernel command line with a driver disk, the console fails to display the user input. Consequently, it appears that the application does not respond to the user input and freezes, but displays the output which is confusing for users. However, this behavior does not affect the functionality, and user input gets registered after pressing `Enter`.

As a workaround, to see the expected results, ignore the absence of user inputs in the console and press `Enter` when you finish adding inputs.

[Bugzilla:2109231](https://bugzilla.redhat.com/show_bug.cgi?id=2109231)

**Hard drive partitioned installations with iso9660 filesystem fails**

You cannot install RHEL on systems where the hard drive is partitioned with the `iso9660` filesystem. This is due to the updated installation code that is set to ignore any hard disk containing a `iso9660` file system partition. This happens even when RHEL is installed without using a DVD.

To workaround this problem, add the following script in the kickstart file to format the disc before the installation starts.

Note: Before performing the workaround, backup the data available on the disk. The `wipefs` command formats all the existing data from the disk.

```
%pre
wipefs -a */dev/sda*
%end
```

As a result, installations work as expected without any errors.

[Bugzilla:1929105](https://bugzilla.redhat.com/show_bug.cgi?id=1929105)

**Anaconda fails to verify existence of an administrator user account**

While installing RHEL using a graphical user interface, Anaconda fails to verify if the administrator account has been created. As a consequence, users might install a system without any administrator user account.

To work around this problem, ensure you configure an administrator user account or the root password is set and the root account is unlocked. As a result, users can perform administrative tasks on the installed system.

[Bugzilla:2047713](https://bugzilla.redhat.com/show_bug.cgi?id=2047713)

**New XFS features prevent booting of PowerNV IBM POWER systems with firmware older than version 5.10**

PowerNV IBM POWER systems use a Linux kernel for firmware, and use Petitboot as a replacement for GRUB. This results in the firmware kernel mounting `/boot` and Petitboot reading the GRUB config and booting RHEL.

The RHEL 9 kernel introduces `bigtime=1` and `inobtcount=1` features to the XFS filesystem, which kernels with firmware older than version 5.10 do not understand.

To work around this problem, you can use another filesystem for `/boot`, for example ext4.

Bugzilla:1997832

**RHEL for Edge installer image fails to create mount points when installing an rpm-ostree payload**

When deploying `rpm-ostree` payloads, used for example in a RHEL for Edge installer image, the installer does not properly create some mount points for custom partitions. As a consequence, the installation is aborted with the following error:

```
The command 'mount --bind /mnt/sysimage/data /mnt/sysroot/data' exited with the code 32.
```

To work around this issue:

- Use an automatic partitioning scheme and do not add any mount points manually.
- Manually assign mount points only inside `/var` directory. For example, `/var/*my-mount-point*`), and the following standard directories: `/`, `/boot`, `/var`.

As a result, the installation process finishes successfully.

[Bugzilla:2125542](https://bugzilla.redhat.com/show_bug.cgi?id=2125542)

**NetworkManager fails to start after the installation when connected to a network but without DHCP or a static IP address configured**

Starting with RHEL 9.0, Anaconda activates network devices automatically when there is no specific `ip=` or kickstart network configuration set. Anaconda creates a default persistent configuration file for each Ethernet device. The connection profile has the `ONBOOT` and `autoconnect` value set to `true`. As a consequence, during the start of the installed system, RHEL activates the network devices, and the `networkManager-wait-online` service fails.

As a workaround, do one of the following:

-

Delete all connections using the `nmcli` utility except one connection you want to use. For example:

1.

List all connection profiles:

```
# nmcli connection show
```

2.

Delete the connection profiles that you do not require:

```
# nmcli connection delete <connection_name>
```

Replace <connection_name> with the name of the connection you want to delete.

-

Disable the auto connect network feature in Anaconda if no specific `ip=` or kickstart network configuration is set.

1. In the Anaconda GUI, navigate to **Network & Host Name**.
2. Select a network device to disable.
3. Click **Configure**.
4. On the **General** tab, deselect the **Connect automatically with priority**
5. Click **Save**.

Bugzilla:2115783

**Unable to load an updated driver from the driver update disc in the installation environment**

A new version of a driver from the driver update disc might not load if the same driver from the installation initial ramdisk has already been loaded. As a consequence, an updated version of the driver cannot be applied to the installation environment.

As a workaround, use the `modprobe.blacklist=` kernel command line option together with the `inst.dd` option. For example, to ensure that an updated version of the `virtio_blk` driver from a driver update disc is loaded, use `modprobe.blacklist=virtio_blk` and then continue with the usual procedure to apply drivers from the driver update disk. As a result, the system can load an updated version of the driver and use it in the installation environment.

[Bugzilla:2164216](https://bugzilla.redhat.com/show_bug.cgi?id=2164216)

**Kickstart installations fail to configure the network connection**

Anaconda performs the kickstart network configuration only through the NetworkManager API. Anaconda processes the network configuration after the `%pre` kickstart section. As a consequence, some tasks from the kickstart `%pre` section are blocked. For example, downloading packages from the `%pre` section fails due to unavailability of the network configuration.

To work around this problem:

- Configure the network, for example using the `nmcli` tool, as a part of the `%pre` script.
- Use the installer boot options to configure the network for the `%pre` script.

As a result, it is possible to use the network for tasks in the `%pre` section and the kickstart installation process completes.

[Bugzilla:2173992](https://bugzilla.redhat.com/show_bug.cgi?id=2173992)

## 11.2. Software management

**The Installation process sometimes becomes unresponsive**

When you install RHEL, the installation process sometimes becomes unresponsive. The `/tmp/packaging.log` file displays the following message at the end:

```
10:20:56,416 DDEBUG dnf: RPM transaction over.
```

To workaround this problem, restart the installation process.

[Bugzilla:2073510](https://bugzilla.redhat.com/show_bug.cgi?id=2073510)

## 11.3. Shells and command-line tools

**Renaming network interfaces using `ifcfg` files fails**

On RHEL 9, the `initscripts` package is not installed by default. Consequently, renaming network interfaces using `ifcfg` files fails. To solve this problem, Red Hat recommends that you use `udev` rules or link files to rename interfaces. For further details, see [Consistent network interface device naming](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/consistent-network-interface-device-naming_configuring-and-managing-networking) and the `systemd.link(5)` man page.

If you cannot use one of the recommended solutions, install the `initscripts` package.

Bugzilla:2018112

**The `chkconfig` package is not installed by default in RHEL 9**

The `chkconfig` package, which updates and queries runlevel information for system services, is not installed by default in RHEL 9.

To manage services, use the `systemctl` commands or install the `chkconfig` package manually.

For more information about `systemd`, see [Managing systemd](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/managing-systemd_configuring-basic-system-settings). For instructions on how to use the `systemctl` utility, see [Managing system services with systemctl](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/managing-systemd_configuring-basic-system-settings#managing-system-services-with-systemctl_managing-systemd).

Bugzilla:2053598

**The Service Location Protocol (SLP) is vulnerable to an attack through UDP**

The OpenSLP provides a dynamic configuration mechanism for applications in local area networks, such as printers and file servers. However, SLP is vulnerable to a reflective denial of service amplification attack through UDP on systems connected to the internet. SLP allows an unauthenticated attacker to register new services without limits set by the SLP implementation. By using UDP and spoofing the source address, an attacker can request the service list, creating a Denial of Service on the spoofed address.

To prevent external attackers from accessing the SLP service, disable SLP on all systems running on untrusted networks, such as those directly connected to the internet. Alternatively, to work around this problem, configure firewalls to block or filter traffic on UDP and TCP port 427.

Bugzilla:2184570

## 11.4. Infrastructure services

**Both `bind` and `unbound` disable validation of SHA-1-based signatures**

The `bind` and `unbound` components disable validation support of all RSA/SHA1 (algorithm number 5) and RSASHA1-NSEC3-SHA1 (algorithm number 7) signatures, and the SHA-1 usage for signatures is restricted in the DEFAULT system-wide cryptographic policy.

As a result, certain DNSSEC records signed with the SHA-1, RSA/SHA1, and RSASHA1-NSEC3-SHA1 digest algorithms fail to verify in Red Hat Enterprise Linux 9 and the affected domain names become vulnerable.

To work around this problem, upgrade to a different signature algorithm, such as RSA/SHA-256 or elliptic curve keys.

For more information and a list of top-level domains that are affected and vulnerable, see the [DNSSEC records signed with RSASHA1 fail to verify](https://access.redhat.com/solutions/6955455/) solution.

[Bugzilla:2070495](https://bugzilla.redhat.com/show_bug.cgi?id=2070495)

**`named` fails to start if the same writable zone file is used in multiple zones**

BIND does not allow the same writable zone file in multiple zones. Consequently, if a configuration includes multiple zones which share a path to a file that can be modified by the `named` service, `named` fails to start. To work around this problem, use the `in-view` clause to share one zone between multiple views and make sure to use different paths for different zones. For example, include the view names in the path.

Note that writable zone files are typically used in zones with allowed dynamic updates, slave zones, or zones maintained by DNSSEC.

[Bugzilla:1984982](https://bugzilla.redhat.com/show_bug.cgi?id=1984982)

**`libotr` is not compliant with FIPS**

The `libotr` library and toolkit for off-the-record (OTR) messaging provides end-to-end encryption for instant messaging conversations. However, the `libotr` library does not conform to the Federal Information Processing Standards (FIPS) due to its use of the `gcry_pk_sign()` and `gcry_pk_verify()` functions. As a result, you cannot use the `libotr` library in FIPS mode.

[Bugzilla:2086562](https://bugzilla.redhat.com/show_bug.cgi?id=2086562)

**Setting the console `keymap` requires the `libxkbcommon` library on your minimal install**

In RHEL 9, certain `systemd` library dependencies have been converted from dynamic linking to dynamic loading, so that your system opens and uses the libraries at runtime when they are available. With this change, a functionality that depends on such libraries is not available unless you install the necessary library. This also affects setting the keyboard layout on systems with a minimal install. As a result, the `localectl --no-convert set-x11-keymap gb` command fails.

To work around this problem, install the `libxkbcommon` library:

```
# dnf install libxkbcommon
```

[Bugzilla:2214130](https://bugzilla.redhat.com/show_bug.cgi?id=2214130)

**The `%vmeff` metric from the `sysstat` package displays incorrect values**

The `sysstat` package provides the `%vmeff` metric to measure the page reclaim efficiency. The values of the `%vmeff` column returned by the `sar -B` command are incorrect because `sysstat` does not parse all relevant `/proc/vmstat` values provided by later kernel versions. To work around this problem, you can calculate the `%vmeff` value manually from the `/proc/vmstat` file. For details, see [Why the `sar(1)` tool reports `%vmeff` values beyond 100 % in RHEL 8 and RHEL 9?](https://access.redhat.com/solutions/7027076)

[Bugzilla:2230431](https://bugzilla.redhat.com/show_bug.cgi?id=2230431)

## 11.5. Security

**`tangd-keygen` does not handle non-default `umask` correctly**

The `tangd-keygen` script does not change file permissions for generated key files. Consequently, on systems with a default user file-creation mode mask (`umask`) that prevents reading keys to other users, the `tang-show-keys` command returns the error message `Internal Error 500` instead of displaying the keys.

To work around the problem, use the `chmod o+r *.jwk` command to change permissions on the files in the `/var/db/tang` directory.

[Bugzilla:2188743](https://bugzilla.redhat.com/show_bug.cgi?id=2188743)

**OpenSSL does not detect if a PKCS #11 token supports the creation of raw RSA or RSA-PSS signatures**

The TLS 1.3 protocol requires support for RSA-PSS signatures. If a PKCS #11 token does not support raw RSA or RSA-PSS signatures, server applications that use the OpenSSL library fail to work with an RSA key if the key is held by the PKCS #11 token. As a result, TLS communication fails in the described scenario.

To work around this problem, configure servers and clients to use TLS version 1.2 as the highest TLS protocol version available.

Bugzilla:1681178

**`OpenSSL` incorrectly handles PKCS #11 tokens that does not support raw RSA or RSA-PSS signatures**

The `OpenSSL` library does not detect key-related capabilities of PKCS #11 tokens. Consequently, establishing a TLS connection fails when a signature is created with a token that does not support raw RSA or RSA-PSS signatures.

To work around the problem, add the following lines after the `.include` line at the end of the `crypto_policy` section in the `/etc/pki/tls/openssl.cnf` file:

```
SignatureAlgorithms = RSA+SHA256:RSA+SHA512:RSA+SHA384:ECDSA+SHA256:ECDSA+SHA512:ECDSA+SHA384
MaxProtocol = TLSv1.2
```

As a result, a TLS connection can be established in the described scenario.

Bugzilla:1685470

**`scp` empties files copied to themselves when a specific syntax is used**

The `scp` utility changed from the Secure copy protocol (SCP) to the more secure SSH file transfer protocol (SFTP). Consequently, copying a file from a location to the same location erases the file content. The problem affects the following syntax:

`scp localhost:/myfile localhost:/myfile`

To work around this problem, do not copy files to a destination that is the same as the source location using this syntax.

The problem has been fixed for the following syntaxes:

- `scp /myfile localhost:/myfile`
- `scp localhost:~/myfile ~/myfile`

[Bugzilla:2056884](https://bugzilla.redhat.com/show_bug.cgi?id=2056884)

**The OSCAP Anaconda add-on does not fetch tailored profiles in the graphical installation**

The OSCAP Anaconda add-on does not provide an option to select or deselect tailoring of security profiles in the RHEL graphical installation. Starting from RHEL 8.8, the add-on does not take tailoring into account by default when installing from archives or RPM packages. Consequently, the installation displays the following error message instead of fetching an OSCAP tailored profile:

```
There was an unexpected problem with the supplied content.
```

To work around this problem, you must specify paths in the `%addon org_fedora_oscap` section of your Kickstart file, for example:

```
xccdf-path = /usr/share/xml/scap/sc_tailoring/ds-combined.xml
tailoring-path = /usr/share/xml/scap/sc_tailoring/tailoring-xccdf.xml
```

As a result, you can use the graphical installation for OSCAP tailored profiles only with the corresponding Kickstart specifications.

[Bugzilla:2165920](https://bugzilla.redhat.com/show_bug.cgi?id=2165920)

**Ansible remediations require additional collections**

With the replacement of Ansible Engine by the `ansible-core` package, the list of Ansible modules provided with the RHEL subscription is reduced. As a consequence, running remediations that use Ansible content included within the `scap-security-guide` package requires collections from the `rhc-worker-playbook` package.

For an Ansible remediation, perform the following steps:

1.

Install the required packages:

```
# dnf install -y ansible-core scap-security-guide rhc-worker-playbook
```

2.

Navigate to the `/usr/share/scap-security-guide/ansible` directory:

```
# cd /usr/share/scap-security-guide/ansible
```

3.

Run the relevant Ansible playbook using environment variables that define the path to the additional Ansible collections:

```
# ANSIBLE_COLLECTIONS_PATH=/usr/share/rhc-worker-playbook/ansible/collections/ansible_collections/ ansible-playbook -c local -i localhost, rhel9-playbook-*cis_server_l1*.yml
```

Replace `*cis_server_l1*` with the ID of the profile against which you want to remediate the system.

As a result, the Ansible content is processed correctly.

Note

Support of the collections provided in `rhc-worker-playbook` is limited to enabling the Ansible content sourced in `scap-security-guide`.

[Bugzilla:2105162](https://bugzilla.redhat.com/show_bug.cgi?id=2105162)

**`oscap-anaconda-addon` does not allow CIS hardening of systems with Network Servers package group**

When installing RHEL Network Servers with a CIS security profile (`cis`, `cis_server_l1`, `cis_workstation_l1`, or `cis_workstation_l2`) on systems with the Network Servers package group selected, `oscap-anaconda-addon` sends the error message `package tftp has been added to the list of excluded packages, but it can’t be removed from the current software selection without breaking the install`. To proceed with the installation, navigate back to Software Selection and uncheck the `Network Servers` additional software to allow the installation and hardening to finish. Then, install the required packages.

[Bugzilla:2172264](https://bugzilla.redhat.com/show_bug.cgi?id=2172264)

**Keylime does not accept concatenated PEM certificates**

When Keylime receives a certificate chain as multiple certificates in the PEM format concatenated in a single file, the `keylime-agent-rust` Keylime component does not correctly use all the provided certificates during signature verification, resulting in a TLS handshake failure. As a consequence, the client components (`keylime_verifier` and `keylime_tenant`) cannot connect to the Keylime agent. To work around this problem, use just one certificate instead of multiple certificates.

Jira:RHELPLAN-157225

**Keylime requires a specific file for `tls_dir = default`**

When the `tls_dir` variable is set to `default` in Keylime verifier or registrar configuration, Keylime checks for the presence of the `cacert.crt` file in the `/var/lib/keylime/cv_ca` directory. If the file is not present, the `keylime_verifier` or `keylime_registrar` service fails to start and records the following message in a log: `Exception: It appears that the verifier has not yet created a CA and certificates, please run the verifier first`. As a consequence, Keylime rejects custom certificate authority (CA) certificates that have a different file name even when they are placed in the `/var/lib/keylime/ca_cv` directory.

To work around this problem and use custom CA certificates, manually specify `tls_dir =/var/lib/keylime/ca_cv` instead of using `tls_dir = default`.

Jira:RHELPLAN-157337

**Default SELinux policy allows unconfined executables to make their stack executable**

The default state of the `selinuxuser_execstack` boolean in the SELinux policy is on, which means that unconfined executables can make their stack executable. Executables should not use this option, and it might indicate poorly coded executables or a possible attack. However, due to compatibility with other tools, packages, and third-party products, Red Hat cannot change the value of the boolean in the default policy. If your scenario does not depend on such compatibility aspects, you can turn the boolean off in your local policy by entering the command `setsebool -P selinuxuser_execstack off`.

[Bugzilla:2064274](https://bugzilla.redhat.com/show_bug.cgi?id=2064274)

**SSH timeout rules in STIG profiles configure incorrect options**

An update of OpenSSH affected the rules in the following Defense Information Systems Agency Security Technical Implementation Guide (DISA STIG) profiles:

- DISA STIG for RHEL 9 (`xccdf_org.ssgproject.content_profile_stig`)
- DISA STIG with GUI for RHEL 9 (`xccdf_org.ssgproject.content_profile_stig_gui`)

In each of these profiles, the following two rules are affected:

```
Title: Set SSH Client Alive Count Max to zero
CCE Identifier: CCE-90271-8
Rule ID: xccdf_org.ssgproject.content_rule_sshd_set_keepalive_0

Title: Set SSH Idle Timeout Interval
CCE Identifier: CCE-90811-1
Rule ID: xccdf_org.ssgproject.content_rule_sshd_set_idle_timeout
```

When applied to SSH servers, each of these rules configures an option (`ClientAliveCountMax` and `ClientAliveInterval`) that no longer behaves as previously. As a consequence, OpenSSH no longer disconnects idle SSH users when it reaches the timeout configured by these rules. As a workaround, these rules have been temporarily removed from the DISA STIG for RHEL 9 and DISA STIG with GUI for RHEL 9 profiles until a solution is developed.

[Bugzilla:2038978](https://bugzilla.redhat.com/show_bug.cgi?id=2038978)

**GnuPG incorrectly allows using SHA-1 signatures even if disallowed by `crypto-policies`**

The GNU Privacy Guard (GnuPG) cryptographic software can create and verify signatures that use the SHA-1 algorithm regardless of the settings defined by the system-wide cryptographic policies. Consequently, you can use SHA-1 for cryptographic purposes in the `DEFAULT` cryptographic policy, which is not consistent with the system-wide deprecation of this insecure algorithm for signatures.

To work around this problem, do not use GnuPG options that involve SHA-1. As a result, you will prevent GnuPG from lowering the default system security by using the non-secure SHA-1 signatures.

[Bugzilla:2070722](https://bugzilla.redhat.com/show_bug.cgi?id=2070722)

**`gpg-agent` does not work as an SSH agent in FIPS mode**

The `gpg-agent` tool creates MD5 fingerprints when adding keys to the `ssh-agent` program even though FIPS mode disables the MD5 digest. Consequently, the `ssh-add` utility fails to add the keys to the authentication agent.

To work around the problem, create the `~/.gnupg/sshcontrol` file without using the `gpg-agent --daemon --enable-ssh-support` command. For example, you can paste the output of the `gpg --list-keys` command in the `<FINGERPRINT> 0` format to `~/.gnupg/sshcontrol`. As a result, `gpg-agent` works as an SSH authentication agent.

[Bugzilla:2073567](https://bugzilla.redhat.com/show_bug.cgi?id=2073567)

**OpenSCAP memory-consumption problems**

On systems with limited memory, the OpenSCAP scanner might terminate prematurely or it might not generate the results files. To work around this problem, you can customize the scanning profile to deselect rules that involve recursion over the entire `/` file system:

- `rpm_verify_hashes`
- `rpm_verify_permissions`
- `rpm_verify_ownership`
- `file_permissions_unauthorized_world_writable`
- `no_files_unowned_by_user`
- `dir_perms_world_writable_system_owned`
- `file_permissions_unauthorized_suid`
- `file_permissions_unauthorized_sgid`
- `file_permissions_ungroupowned`
- `dir_perms_world_writable_sticky_bits`

For more details and more workarounds, see the related [Knowledgebase article](https://access.redhat.com/articles/6999111).

[Bugzilla:2161499](https://bugzilla.redhat.com/show_bug.cgi?id=2161499)

## 11.6. Networking

**The `nm-cloud-setup` service removes manually-configured secondary IP addresses from interfaces**

Based on the information received from the cloud environment, the `nm-cloud-setup` service configures network interfaces. Disable `nm-cloud-setup` to manually configure interfaces. However, in certain cases, other services on the host can configure interfaces as well. For example, these services could add secondary IP addresses. To avoid that `nm-cloud-setup` removes secondary IP addresses:

1.

Stop and disable the `nm-cloud-setup` service and timer:

```
# systemctl disable --now nm-cloud-setup.service nm-cloud-setup.timer
```

2.

Display the available connection profiles:

```
# nmcli connection show
```

3.

Reactive the affected connection profiles:

```
# nmcli connection up "<profile_name>"
```

As a result, the service no longer removes manually-configured secondary IP addresses from interfaces.

[Bugzilla:2151040](https://bugzilla.redhat.com/show_bug.cgi?id=2151040)

**Failure to update the session key causes the connection to break**

Kernel Transport Layer Security (kTLS) protocol does not support updating the session key, which is used by the symmetric cipher. Consequently, the user cannot update the key, which causes a connection break. To work around this problem, disable kTLS. As a result, with the workaround, it is possible to successfully update the session key.

Bugzilla:2013650

**The `initscripts` package is not installed by default**

By default, the `initscripts` package is not installed. As a consequence, the `ifup` and `ifdown` utilities are not available. As an alternative, use the `nmcli connection up` and `nmcli connection down` commands to enable and disable connections. If the suggested alternative does not work for you, report the problem and install the `NetworkManager-initscripts-updown` package, which provides a NetworkManager solution for the `ifup` and `ifdown` utilities.

[Bugzilla:2082303](https://bugzilla.redhat.com/show_bug.cgi?id=2082303)

## 11.7. Kernel

**The `kdump` mechanism in kernel causes `OOM` errors on the 64K kernel**

The 64K kernel page size on the 64-bit ARM architecture uses more memory than the 4KB kernel. Consequently, `kdump` causes a kernel panic and memory allocation fails with out of memory (OOM) errors. As a work around, manually configure the `crashkernel` value to 640 MB. For example, set the `crashkernel=` parameter as `crashkernel=2G- :640M`.

As a result, the `kdump` mechanism does not fail on the 64K kernel in the described scenario.

Bugzilla:2160676

**Customer applications with dependencies on kernel page size may need updating when moving from 4k to 64k page size kernel**

RHEL is compatible with both 4k and 64k page size kernels. Customer applications with dependencies on a 4k kernel page size may require updating when moving from 4k to 64k page size kernels. Known instances of this include `jemalloc` and dependent applications.

The `jemalloc` memory allocator library is sensitive to the page size used in the system’s runtime environment. The library can be built to be compatible with 4k and 64k page size kernels, for example, when configured with `--with-lg-page=16` or `env JEMALLOC_SYS_WITH_LG_PAGE=16` (for `jemallocator` Rust crate). Consequently, a mismatch can occur between the page size of the runtime environment and the page size that was present when compiling binaries that depend on `jemalloc`. As a result, using a `jemalloc`-based application triggers the following error:

```
<jemalloc>: Unsupported system page size
```

To avoid this problem, use one of the following approaches:

- Use the appropriate build configuration or environment options to create 4k and 64k page size compatible binaries.
- Build any userspace packages that use `jemalloc` after booting into the final 64k kernel and runtime environment.

For example, you can build the `fd-find` tool, which also uses `jemalloc`, with the `cargo` Rust package manager. In the final 64k environment, trigger a new build of all dependencies to resolve the mismatch in the page size by entering the `cargo` command:

```
# cargo install fd-find --force
```

Bugzilla:2167783

**The `kdump` service fails to build the `initrd` file on IBM Z systems**

On the 64-bit IBM Z systems, the `kdump` service fails to load the initial RAM disk (`initrd`) when `znet` related configuration information such as `s390-subchannels` reside in an inactive `NetworkManager` connection profile. Consequently, the `kdump` mechanism fails with the following error:

```
dracut: Failed to set up znet
kdump: mkdumprd: failed to make kdump initrd
```

As a workaround, use one of the following solutions:

-

Configure a network bond or bridge by re-using the connection profile that has the `znet` configuration information:

```
$ nmcli connection modify enc600 master bond0 slave-type bond
```

-

Copy the `znet` configuration information from the inactive connection profile to the active connection profile:

1.

Run the `nmcli` command to query the `NetworkManager` connection profiles:

```
# nmcli connection show

NAME UUID TYPE Device

bridge-br0 ed391a43-bdea-4170-b8a2 bridge br0
bridge-slave-enc600 caf7f770-1e55-4126-a2f4 ethernet enc600
enc600 bc293b8d-ef1e-45f6-bad1 ethernet --
```

2.

Update the active profile with configuration information from the inactive connection:

```
#!/bin/bash
inactive_connection=enc600
active_connection=bridge-slave-enc600
for name in nettype subchannels options; do
field=802-3-ethernet.s390-$name
val=$(nmcli --get-values "$field"connection show "$inactive_connection")
nmcli connection modify "$active_connection" "$field" $val"
done
```

3.

Restart the `kdump` service for changes to take effect:

```
# kdumpctl restart
```

[Bugzilla:2064708](https://bugzilla.redhat.com/show_bug.cgi?id=2064708)

**kTLS does not support offloading of TLS 1.3 to NICs**

Kernel Transport Layer Security (kTLS) does not support offloading of TLS 1.3 to NICs. Consequently, software encryption is used with TLS 1.3 even when the NICs support TLS offload. To work around this problem, disable TLS 1.3 if offload is required. As a result, you can offload only TLS 1.2. When TLS 1.3 is in use, there is lower performance, since TLS 1.3 cannot be offloaded.

Bugzilla:2000616

**The `Delay Accounting` functionality does not display the `SWAPIN` and `IO%` statistics columns by default**

The `Delayed Accounting` functionality, unlike early versions, is disabled by default. Consequently, the `iotop` application does not show the `SWAPIN` and `IO%` statistics columns and displays the following warning:

```
CONFIG_TASK_DELAY_ACCT not enabled in kernel, cannot determine SWAPIN and IO%
```

The `Delay Accounting` functionality, using the `taskstats` interface, provides the delay statistics for all tasks or threads that belong to a thread group. Delays in task execution occur when they wait for a kernel resource to become available, for example, a task waiting for a free CPU to run on. The statistics help in setting a task’s CPU priority, I/O priority, and `rss` limit values appropriately.

As a workaround, you can enable the `delayacct` boot option either at run time or boot.

-

To enable `delayacct` at run time, enter:

```
echo 1 > /proc/sys/kernel/task_delayacct
```

Note that this command enables the feature system wide, but only for the tasks that you start after running this command.

-

To enable `delayacct` permanently at boot, use one of the following procedures:

-

Edit the `/etc/sysctl.conf` file to override the default parameters:

1.

Add the following entry to the `/etc/sysctl.conf` file:

```
kernel.task_delayacct = 1
```

For more information, see [How to set sysctl variables on Red Hat Enterprise Linux](https://access.redhat.com/solutions/2587).

2. Reboot the system for changes to take effect.

-

Add the `delayacct` option to the kernel command line.

For more information, see [Configuring kernel command-line parameters](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_monitoring_and_updating_the_kernel/configuring-kernel-command-line-parameters_managing-monitoring-and-updating-the-kernel).

As a result, the `iotop` application displays the `SWAPIN` and `IO%` statistics columns.

Bugzilla:2132480

**The `kdump` mechanism fails to capture the `vmcore` file on LUKS-encrypted targets**

When running `kdump` on systems with Linux Unified Key Setup (LUKS) encrypted partitions, systems require a certain amount of available memory. When the available memory is less than the required amount of memory, the `systemd-cryptsetup` service fails to mount the partition. Consequently, the second kernel fails to capture the crash dump file (`vmcore`) on LUKS-encrypted targets.

With the `kdumpctl estimate` command, you can query the `Recommended crashkernel value`, which is the recommended memory size required for `kdump`.

To work around this problem, use following steps to configure the required memory for `kdump` on LUKS encrypted targets:

1.

Print the estimate `crashkernel` value:

```
# kdumpctl estimate
```

2.

Configure the amount of required memory by increasing the `crashkernel` value:

```
# grubby --args=crashkernel=652M --update-kernel=ALL
```

3.

Reboot the system for changes to take effect.

```
# reboot
```

As a result, `kdump` works correctly on systems with LUKS-encrypted partitions.

Bugzilla:2017401

**Allocating crash kernel memory fails at boot time**

On certain Ampere Altra systems, allocating the crash kernel memory for `kdump` usage fails during boot when the available memory is below 1 GB. Consequently, the `kdumpctl` command fails to start the `kdump` service.

To workaround this problem, do one of the following:

- Decrease the value of the `crashkernel` parameter by a minimum of 240 MB to fit the size requirement, for example `crashkernel=240M`.
- Use the `crashkernel=x,high` option to reserve crash kernel memory above 4 GB for `kdump`.

As a result, the crash kernel memory allocation for `kdump` does not fail on Ampere Altra systems.

[Bugzilla:2065013](https://bugzilla.redhat.com/show_bug.cgi?id=2065013)

**RHEL fails to recognize NVMe disks when VMD is enabled**

When you reset or reattach the driver, the Volume Management Device (VMD) domain currently does not soft-reset. Consequently, the hardware cannot properly detect and enumerate its devices. As a result, the operating system with VMD enabled does not recognize NVMe disks, especially when resetting a server or working with a VM machine.

Bugzilla:2128610

**The `iwl7260-firmware` breaks Wi-Fi on Intel Wi-Fi 6 AX200, AX210, and Lenovo ThinkPad P1 Gen 4**

After updating the `iwl7260-firmware` or `iwl7260-wifi` driver to the version provided by RHEL 9.1 and later, the hardware gets into an incorrect internal state. reports its state incorrectly. Consequently, Intel Wifi 6 cards may not work and display the error message:

```
kernel: iwlwifi 0000:09:00.0: Failed to start RT ucode: -110
kernel: iwlwifi 0000:09:00.0: WRT: Collecting data: ini trigger 13 fired (delay=0ms)
kernel: iwlwifi 0000:09:00.0: Failed to run INIT ucode: -110
```

An unconfirmed work around is to power off the system and back on again. Do not reboot.

Bugzilla:2129288

**`weak-modules` from `kmod` fails to work with module inter-dependencies**

The `weak-modules` script provided by the `kmod` package determines which modules are kABI-compatible with installed kernels. However, while checking modules' kernel compatibility, `weak-modules` processes modules symbol dependencies from higher to lower release of the kernel for which they were built. As a consequence, modules with inter-dependencies built against different kernel releases might be interpreted as non-compatible, and therefore the `weak-modules` script fails to work in this scenario.

To work around the problem, build or put the extra modules against the latest stock kernel before you install the new kernel.

Bugzilla:2103605

**The `mlx5` driver fails while using the Mellanox `ConnectX-5` adapter**

In Ethernet switch device driver model (`switchdev`) mode, the `mlx5` driver fails when configured with the device managed flow steering (DMFS) parameter and `ConnectX-5` adapter supported hardware. As a consequence, you can see the following error message:

```
BUG: Bad page cache in process umount pfn:142b4b
```

To work around this problem, use the software managed flow steering (SMFS) parameter instead of DMFS.

Bugzilla:2180665

**Hardware certification of the real-time kernel on systems with large core-counts might require passing the `skew-tick=1` boot parameter to avoid lock contentions**

Large or moderate sized systems with numerous sockets and large core-counts can experience latency spikes due to lock contentions on `xtime_lock`, which is used in the timekeeping system. As a consequence, latency spikes and delays in hardware certifications might occur on multiprocessing systems. As a workaround, you can offset the timer tick per CPU to start at a different time by adding the `skew_tick=1` boot parameter.

To avoid lock conflicts, enable `skew_tick=1`:

1.

Enable the `skew_tick=1` parameter with `grubby`.

```
# grubby --update-kernel=ALL --args="skew_tick=1"
```

2. Reboot for changes to take effect.
3. Verify the new settings by running the `cat /proc/cmdline` command.

Note that enabling `skew_tick=1` causes a significant increase in power consumption and, therefore, it must be enabled only if you are running latency sensitive real-time workloads.

Bugzilla:2214508

## 11.8. File systems and storage

**Anaconda fails to login iSCSI server using the `no authentication` method after unsuccessful CHAP authentication attempt**

When you add iSCSI discs using CHAP authentication and the login attempt fails due to incorrect credentials, a relogin attempt to the discs with the `no authentication` method fails. To workaround this problem, close the current session and login using the `no authentication` method.

Bugzilla:1983602

**Device Mapper Multipath is not supported with NVMe/TCP**

Using Device Mapper Multipath with the `nvme-tcp` driver can result in the Call Trace warnings and system instability. To work around this problem, NVMe/TCP users must enable native NVMe multipathing and not use the `device-mapper-multipath` tools with NVMe.

By default, Native NVMe multipathing is enabled in RHEL 9. For more information, see [Enabling multipathing on NVMe devices](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_storage_devices/index#native-nvme-multipathing-and-dm-multipath_enabling-multipathing-on-nvme-devices).

Bugzilla:2033080

**The `blk-availability` systemd service deactivates complex device stacks**

In `systemd`, the default block deactivation code does not always handle complex stacks of virtual block devices correctly. In some configurations, virtual devices might not be removed during the shutdown, which causes error messages to be logged. To work around this problem, deactivate complex block device stacks by executing the following command:

```
# systemctl enable --now blk-availability.service
```

As a result, complex virtual device stacks are correctly deactivated during shutdown and do not produce error messages.

Bugzilla:2011699

**Disabling quota accounting is no longer possible for an XFS filesystem mounted with quotas enabled**

As of RHEL 9.2, it is no longer possible to disable quota accounting on an XFS filesystem which has been mounted with quotas enabled.

To work around this issue, disable quota accounting by remounting the filesystem, with the quota option removed.

Bugzilla:2160619

**System fails to boot when adding an NVMe-FC device as a mount point in `/etc/fstab`**

The Non-volatile Memory Express over Fibre Channel (NVMe-FC) devices mounted through the `/etc/fstab` file fails to mount at boot and the system enters into emergency mode. This is due to a known bug in the `nvme-cli nvmf-autoconnect systemd` services.

Bugzilla:2168603

**udev rule change for NVMe devices**

There is a udev rule change for NVMe devices that adds `OPTIONS="string_escape=replace"` parameter. This leads to a disk by-id naming change for some vendors, if the serial number of your device has leading whitespace.

[Bugzilla:2185048](https://bugzilla.redhat.com/show_bug.cgi?id=2185048)

## 11.9. Dynamic programming languages, web and database servers

**`python3.11-lxml` does not provide the `lxml.isoschematron` submodule**

The `python3.11-lxml` package is distributed without the `lxml.isoschematron` submodule because it is not under an open source license. The submodule implements ISO Schematron support. As an alternative, pre-ISO-Schematron validation is available in the `lxml.etree.Schematron` class. The remaining content of the `python3.11-lxml` package is unaffected.

[Bugzilla:2157708](https://bugzilla.redhat.com/show_bug.cgi?id=2157708)

**The `--ssl-fips-mode` option in `MySQL` and `MariaDB` does not change FIPS mode**

The `--ssl-fips-mode` option in `MySQL` and `MariaDB` in RHEL works differently than in upstream.

In RHEL 9, if you use `--ssl-fips-mode` as an argument for the `mysqld` or `mariadbd` daemon, or if you use `ssl-fips-mode` in the `MySQL` or `MariaDB` server configuration files, `--ssl-fips-mode` does not change FIPS mode for these database servers.

Instead:

- If you set `--ssl-fips-mode` to `ON`, the `mysqld` or `mariadbd` server daemon does not start.
- If you set `--ssl-fips-mode` to `OFF` on a FIPS-enabled system, the `mysqld` or `mariadbd` server daemons still run in FIPS mode.

This is expected because FIPS mode should be enabled or disabled for the whole RHEL system, not for specific components.

Therefore, do not use the `--ssl-fips-mode` option in `MySQL` or `MariaDB` in RHEL. Instead, ensure FIPS mode is enabled on the whole RHEL system:

- Preferably, install RHEL with FIPS mode enabled. Enabling FIPS mode during the installation ensures that the system generates all keys with FIPS-approved algorithms and continuous monitoring tests in place. For information about installing RHEL in FIPS mode, see [Installing the system in FIPS mode](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/assembly_installing-the-system-in-fips-mode_security-hardening).
- Alternatively, you can switch FIPS mode for the entire RHEL system by following the procedure in [Switching the system to FIPS mode](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/using-the-system-wide-cryptographic-policies_security-hardening#switching-the-system-to-fips-mode_using-the-system-wide-cryptographic-policies).

[Bugzilla:1991500](https://bugzilla.redhat.com/show_bug.cgi?id=1991500)

## 11.10. Compilers and development tools

**Certain symbol-based probes do not work in `SystemTap` on the 64-bit ARM architecture**

Kernel configuration disables certain functionality needed for `SystemTap`. Consequently, some symbol-based probes do not work on the 64-bit ARM architecture. As a result, affected `SystemTap` scripts may not run or may not collect hits on desired probe points.

Note that this bug has been fixed for the remaining architectures with the release of the [RHBA-2022:5259](https://access.redhat.com/errata/RHBA-2022:5259) advisory.

Bugzilla:2083727

**GCC in GCC Toolset 12: CPU detection may fail on Intel Sapphire Rapids processors**

CPU detection on Intel Sapphire Rapids processors relies on the existence of the `AVX512_VP2INTERSECT` feature. This feature has been removed from the GCC Toolset 12 version of GCC and, as a consequence, CPU detection may fail on Intel Sapphire Rapids processors.

[Bugzilla:2141718](https://bugzilla.redhat.com/show_bug.cgi?id=2141718)

## 11.11. Identity Management

**Configuring a referral for a suffix fails in Directory Server**

If you set a back-end referral in Directory Server, setting the state of the backend using the `dsconf <instance_name> backend suffix set --state referral` command fails with the following error:

```
Error: 103 - 9 - 53 - Server is unwilling to perform - [] - need to set nsslapd-referral before moving to referral state
```

As a consequence, configuring a referral for suffixes fail. To work around the problem:

1.

Set the `nsslapd-referral` parameter manually:

```
# ldapmodify -D "cn=Directory Manager" -W -H ldap://server.example.com

dn: cn=dc\3Dexample\2Cdc\3Dcom,cn=mapping tree,cn=config
changetype: modify
add: nsslapd-referral
nsslapd-referral: ldap://remote_server:389/dc=example,dc=com
```

2.

Set the back-end state:

```
# dsconf <instance_name> backend suffix set --state referral
```

As a result, with the workaround, you can configure a referral for a suffix.

[Bugzilla:2063140](https://bugzilla.redhat.com/show_bug.cgi?id=2063140)

**The `dsconf` utility has no option to create fix-up tasks for the `entryUUID` plug-in**

The `dsconf` utility does not provide an option to create fix-up tasks for the `entryUUID` plug-in. As a result, administrators cannot not use `dsconf` to create a task to automatically add `entryUUID` attributes to existing entries. As a workaround, create a task manually:

```
# ldapadd -D "cn=Directory Manager" -W -H ldap://server.example.com -x

dn: cn=entryuuid_fixup_<time_stamp>,cn=entryuuid task,cn=tasks,cn=config
objectClass: top
objectClass: extensibleObject
basedn: <fixup base tree>
cn: entryuuid_fixup_<time_stamp>
filter: <filtered_entry>
```

After the task has been created, Directory Server fixes entries with missing or invalid `entryUUID` attributes.

[Bugzilla:2047175](https://bugzilla.redhat.com/show_bug.cgi?id=2047175)

**MIT Kerberos does not support ECC certificates for PKINIT**

MIT Kerberos does not implement the RFC5349 request for comments document, which describes the design of elliptic-curve cryptography (ECC) support in Public Key Cryptography for initial authentication (PKINIT). Consequently, the MIT `krb5-pkinit` package, used by RHEL, does not support ECC certificates. For more information, see [Elliptic Curve Cryptography (ECC) Support for Public Key Cryptography for Initial Authentication in Kerberos (PKINIT)](https://www.rfc-editor.org/rfc/rfc5349.html).

[Bugzilla:2106043](https://bugzilla.redhat.com/show_bug.cgi?id=2106043)

**The DEFAULT:SHA1 subpolicy has to be set on RHEL 9 clients for PKINIT to work against AD KDCs**

The SHA-1 digest algorithm has been deprecated in RHEL 9, and CMS messages for Public Key Cryptography for initial authentication (PKINIT) are now signed with the stronger SHA-256 algorithm.

However, the Active Directory (AD) Kerberos Distribution Center (KDC) still uses the SHA-1 digest algorithm to sign CMS messages. As a result, RHEL 9 Kerberos clients fail to authenticate users by using PKINIT against an AD KDC.

To work around the problem, enable support for the SHA-1 algorithm on your RHEL 9 systems with the following command:

```
# update-crypto-policies --set DEFAULT:SHA1
```

[Bugzilla:2060798](https://bugzilla.redhat.com/show_bug.cgi?id=2060798)

**The PKINIT authentication of a user fails if a RHEL 9 Kerberos agent communicates with a non-RHEL-9 and non-AD Kerberos agent**

If a RHEL 9 Kerberos agent, either a client or Kerberos Distribution Center (KDC), interacts with a non-RHEL-9 Kerberos agent that is not an Active Directory (AD) agent, the PKINIT authentication of the user fails. To work around the problem, perform one of the following actions:

-

Set the RHEL 9 agent’s crypto-policy to `DEFAULT:SHA1` to allow the verification of SHA-1 signatures:

```
# update-crypto-policies --set DEFAULT:SHA1
```

-

Update the non-RHEL-9 and non-AD agent to ensure it does not sign CMS data using the SHA-1 algorithm. For this, update your Kerberos client or KDC packages to the versions that use SHA-256 instead of SHA-1:

- CentOS 9 Stream: krb5-1.19.1-15
- RHEL 8.7: krb5-1.18.2-17
- RHEL 7.9: krb5-1.15.1-53
- Fedora Rawhide/36: krb5-1.19.2-7
- Fedora 35/34: krb5-1.19.2-3

As a result, the PKINIT authentication of the user works correctly.

Note that for other operating systems, it is the krb5-1.20 release that ensures that the agent signs CMS data with SHA-256 instead of SHA-1.

See also The DEFAULT:SHA1 subpolicy has to be set on RHEL 9 clients for PKINIT to work against AD KDCs.

[Bugzilla:2077450](https://bugzilla.redhat.com/show_bug.cgi?id=2077450)

**FIPS support for AD trust requires the AD-SUPPORT crypto subpolicy**

Active Directory (AD) uses AES SHA-1 HMAC encryption types, which are not allowed in FIPS mode on RHEL 9 by default. If you want to use RHEL 9 IdM hosts with an AD trust, enable support for AES SHA-1 HMAC encryption types before installing IdM software.

Since FIPS compliance is a process that involves both technical and organizational agreements, consult your FIPS auditor before enabling the `AD-SUPPORT` subpolicy to allow technical measures to support AES SHA-1 HMAC encryption types, and then install RHEL IdM:

```
# update-crypto-policies --set FIPS:AD-SUPPORT
```

[Bugzilla:2057471](https://bugzilla.redhat.com/show_bug.cgi?id=2057471)

**Heimdal client fails to authenticate a user using PKINIT against RHEL 9 KDC**

By default, a Heimdal Kerberos client initiates the PKINIT authentication of an IdM user by using Modular Exponential (MODP) Diffie-Hellman Group 2 for Internet Key Exchange (IKE). However, the MIT Kerberos Distribution Center (KDC) on RHEL 9 only supports MODP Group 14 and 16.

Consequently, the pre-autentication request fails with the `krb5_get_init_creds: PREAUTH_FAILED` error on the Heimdal client and `Key parameters not accepted` on the RHEL MIT KDC.

To work around this problem, ensure that the Heimdal client uses MODP Group 14. Set the `pkinit_dh_min_bits` parameter in the `libdefaults` section of the client configuration file to 1759:

```
[libdefaults]
pkinit_dh_min_bits = 1759
```

As a result, the Heimdal client completes the PKINIT pre-authentication against the RHEL MIT KDC.

[Bugzilla:2106296](https://bugzilla.redhat.com/show_bug.cgi?id=2106296)

**IdM in FIPS mode does not support using the NTLMSSP protocol to establish a two-way cross-forest trust**

Establishing a two-way cross-forest trust between Active Directory (AD) and Identity Management (IdM) with FIPS mode enabled fails because the New Technology LAN Manager Security Support Provider (NTLMSSP) authentication is not FIPS-compliant. IdM in FIPS mode does not accept the RC4 NTLM hash that the AD domain controller uses when attempting to authenticate.

[Bugzilla:2124243](https://bugzilla.redhat.com/show_bug.cgi?id=2124243)

**IdM to AD cross-realm TGS requests fail**

The Privilege Attribute Certificate (PAC) information in IdM Kerberos tickets is now signed with AES SHA-2 HMAC encryption, which is not supported by Active Directory (AD).

Consequently, IdM to AD cross-realm TGS requests, that is, two-way trust setups, are failing with the following error:

```
Generic error (see e-text) while getting credentials for <service principal>
```

[Bugzilla:2060421](https://bugzilla.redhat.com/show_bug.cgi?id=2060421)

**IdM Vault encryption and decryption fails in FIPS mode**

The OpenSSL RSA-PKCS1v15 padding encryption is blocked if FIPS mode is enabled. Consequently, Identity Management (IdM) Vaults fail to work correctly as IdM is currently using the PKCS1v15 padding for wrapping the session key with the transport certificate.

[Bugzilla:2089907](https://bugzilla.redhat.com/show_bug.cgi?id=2089907)

**Users without SIDs cannot log in to IdM after an upgrade**

After upgrading your IdM replica to RHEL 9.2, the IdM Kerberos Distribution Centre (KDC) might fail to issue ticket-granting tickets (TGTs) to users who do not have Security Identifiers (SIDs) assigned to their accounts. Consequently, the users cannot log in to their accounts.

To work around the problem, generate SIDs by running the following command as an IdM administrator on another IdM replica in the topology:

```
# ipa config-mod --enable-sid --add-sids
```

Afterward, if users still cannot log in, examine the Directory Server error log. You might have to adjust ID ranges to include user POSIX identities.

See the [When upgrading to RHEL9, IDM users are not able to login anymore](https://access.redhat.com/solutions/7014959) Knowledgebase solution for more information.

Jira:RHELPLAN-157939

**Migrated IdM users might be unable to log in due to mismatching domain SIDs**

If you have used the `ipa migrate-ds` script to migrate users from one IdM deployment to another, those users might have problems using IdM services because their previously existing Security Identifiers (SIDs) do not have the domain SID of the current IdM environment. For example, those users can retrieve a Kerberos ticket with the `kinit` utility, but they cannot log in. To work around this problem, see the following Knowledgebase article: [Migrated IdM users unable to log in due to mismatching domain SIDs](https://access.redhat.com/solutions/6977704).

Jira:RHELPLAN-109613

**MIT `krb5` user fails to obtain an AD TGT because of incompatible encryption types generating the user PAC**

In MIT `krb5 1.20` and later packages, a Privilege Attribute Certificate (PAC) is included in all Kerberos tickets by default. The MIT Kerberos Distribution Center (KDC) selects the strongest encryption type available to generate the KDC checksum in the PAC, which currently is the `AES HMAC-SHA2` encryption types defined in RFC8009. However, Active Directory (AD) does not support this RFC. Consequently, in an AD-MIT cross-realm setup, an MIT `krb5` user fails to obtain an AD ticket-granting ticket (TGT) because the cross-realm TGT generated by MIT KDC contains an incompatible KDC checksum type in the PAC.

To work around the problem, set the `disable_pac` parameter to `true` for the MIT realm in the `[realms]` section of the `/var/kerberos/krb5kdc/kdc.conf` configuration file. As a result, the MIT KDC generates tickets without PAC, which means that AD skips the failing checksum verification and an MIT `krb5` user can obtain an AD TGT.

[Bugzilla:2016312](https://bugzilla.redhat.com/show_bug.cgi?id=2016312)

**Potential risk when using the default value for `ldap_id_use_start_tls` option**

When using `ldap://` without TLS for identity lookups, it can pose a risk for an attack vector. Particularly a man-in-the-middle (MITM) attack which could allow an attacker to impersonate a user by altering, for example, the UID or GID of an object returned in an LDAP search.

Currently, the SSSD configuration option to enforce TLS, `ldap_id_use_start_tls`, defaults to `false`. Ensure that your setup operates in a trusted environment and decide if it is safe to use unencrypted communication for `id_provider = ldap`. Note `id_provider = ad` and `id_provider = ipa` are not affected as they use encrypted connections protected by SASL and GSSAPI.

If it is not safe to use unencrypted communication, enforce TLS by setting the `ldap_id_use_start_tls` option to `true` in the `/etc/sssd/sssd.conf` file. The default behavior is planned to be changed in a future release of RHEL.

Jira:RHELPLAN-155168

**Adding a RHEL 9 replica in FIPS mode to an IdM deployment in FIPS mode that was initialized with RHEL 8.6 or earlier fails**

The default RHEL 9 FIPS cryptographic policy aiming to comply with FIPS 140-3 does not allow the use of the AES HMAC-SHA1 encryption types' key derivation function as defined by RFC3961, section 5.1.

This constraint is a blocker when adding a RHEL 9 Identity Management (IdM) replica in FIPS mode to a RHEL 8 IdM environment in FIPS mode in which the first server was installed on a RHEL 8.6 system or earlier. This is because there are no common encryption types between RHEL 9 and the previous RHEL versions, which commonly use the AES HMAC-SHA1 encryption types but do not use the AES HMAC-SHA2 encryption types.

You can view the encryption type of your IdM master key by entering the following command on the server:

```
# kadmin.local getprinc K/M | grep -E '^Key:'
```

To work around the problem, enable the use of AES HMAC-SHA1 on the RHEL 9 replica:

```
update-crypto-policies --set FIPS:AD-SUPPORT
```

WARNING This workaround might violate FIPS compliance.

As a result, adding the RHEL 9 replica to the IdM deployment proceeds correctly.

Note that there is ongoing work to provide a procedure to generate missing AES HMAC-SHA2-encrypted Kerberos keys on RHEL 7 and RHEL 8 servers. This will achieve FIPS 140-3 compliance on the RHEL 9 replica. However, this process will not be fully automated, because the design of Kerberos key cryptography makes it impossible to convert existing keys to different encryption types. The only way is to ask users to renew their passwords.

[Bugzilla:2103327](https://bugzilla.redhat.com/show_bug.cgi?id=2103327)

**SSSD registers the DNS names properly**

Previously, if the DNS was set up incorrectly, SSSD always failed the first attempt to register the DNS name. To work around the problem, this update provides a new parameter `dns_resolver_use_search_list`. Set `dns_resolver_use_search_list = false` to avoid using the DNS search list.

Bugzilla:1608496

**Directory Server terminates unexpectedly when started in referral mode**

Due to a bug, global referral mode does not work in Directory Server. If you start the `ns-slapd` process with the `refer` option as the `dirsrv` user, Directory Server ignores the port settings and terminates unexpectedly. Trying to run the process as the `root` user changes SELinux labels and prevents the service from starting in future in normal mode. There are no workarounds available.

[Bugzilla:2053204](https://bugzilla.redhat.com/show_bug.cgi?id=2053204)

**Directory Server can import LDIF files only from `/var/lib/dirsrv/slapd-*instance_name*/ldif/`**

Since RHEL 8.3, Red Hat Directory Server (RHDS) uses its own private directories and the **PrivateTmp** systemd directive is enabled by default for the LDAP services. As a result, RHDS can only import LDIF files from the `/var/lib/dirsrv/slapd-*instance_name*/ldif/` directory. If the LDIF file is stored in a different directory, such as `/var/tmp`, `/tmp`, or `/root`, the import fails with an error similar to the following:

```
Could not open LDIF file "/tmp/example.ldif", errno 2 (No such file or directory)
```

To work around this problem, complete the following steps:

1.

Move the LDIF file to the `/var/lib/dirsrv/slapd-*instance_name*/ldif/` directory:

```
# **mv */tmp/*example.ldif* /var/lib/dirsrv/slapd-*instance_name__/ldif/**
```

2.

Set permissions that allow the `dirsrv` user to read the file:

```
# **chown dirsrv /var/lib/dirsrv/slapd-*instance_name*/ldif/*example.ldif***
```

3.

Restore the SELinux context:

```
# **restorecon -Rv /var/lib/dirsrv/slapd-*instance_name*/ldif/**
```

For more information, see the solution article [LDAP Service cannot access files under the host’s /tmp and /var/tmp directories](https://access.redhat.com/solutions/5707881).

[Bugzilla:2075525](https://bugzilla.redhat.com/show_bug.cgi?id=2075525)

**Installing a RHEL 7 IdM client with a RHEL 9.2+ IdM server in FIPS mode fails due to EMS enforcement**

The TLS `Extended Master Secret` (EMS) extension (RFC 7627) is now mandatory for TLS 1.2 connections on FIPS-enabled RHEL 9.2 and later systems. This is in accordance with FIPS-140-3 requirements. However, the `openssl` version available in RHEL 7.9 and lower does not support EMS. In consequence, installing a RHEL 7 Identity Management (IdM) client with a FIPS-enabled IdM server running on RHEL 9.2 and later fails.

If upgrading the host to RHEL 8 before installing an IdM client on it is not an option, work around the problem by removing the requirement for EMS usage on the RHEL 9 server by applying a NO-ENFORCE-EMS subpolicy on top of the FIPS crypto policy:

```
# update-crypto-policies --set FIPS:NO-ENFORCE-EMS
```

Note that this removal goes against the FIPS 140-3 requirements. As a result, you can establish and accept TLS 1.2 connections that do not use EMS, and the installation of a RHEL 7 IdM client succeeds.

[Bugzilla:2220915](https://bugzilla.redhat.com/show_bug.cgi?id=2220915)

## 11.12. Desktop

**Firefox add-ons are disabled after upgrading to RHEL 9**

If you upgrade from RHEL 8 to RHEL 9, all add-ons that you previously enabled in Firefox are disabled.

To work around the problem, manually reinstall or update the add-ons. As a result, the add-ons are enabled as expected.

[Bugzilla:2013247](https://bugzilla.redhat.com/show_bug.cgi?id=2013247)

**VNC is not running after upgrading to RHEL 9**

After upgrading from RHEL 8 to RHEL 9, the VNC server fails to start, even if it was previously enabled.

To work around the problem, manually enable the `vncserver` service after the system upgrade:

```
# systemctl enable --now vncserver@:*port-number*
```

As a result, VNC is now enabled and starts after every system boot as expected.

[Bugzilla:2060308](https://bugzilla.redhat.com/show_bug.cgi?id=2060308)

**User Creation screen is unresponsive**

When installing RHEL using a graphical user interface, the User Creation screen is unresponsive. As a consequence, creating users during installation is more difficult.

To work around this problem, use one of the following solutions to create users:

- Run the installation in VNC mode and resize the VNC window.
- Create users after completing the installation process.

[BZ#2122636](https://bugzilla.redhat.com/show_bug.cgi?id=2122636)

## 11.13. Graphics infrastructures

**NVIDIA drivers might revert to X.org**

Under certain conditions, the proprietary NVIDIA drivers disable the Wayland display protocol and revert to the X.org display server:

- If the version of the NVIDIA driver is lower than 470.
- If the system is a laptop that uses hybrid graphics.
- If you have not enabled the required NVIDIA driver options.

Additionally, Wayland is enabled but the desktop session uses X.org by default if the version of the NVIDIA driver is lower than 510.

Jira:RHELPLAN-119001

**Night Light is not available on Wayland with NVIDIA**

When the proprietary NVIDIA drivers are enabled on your system, the **Night Light** feature of GNOME is not available in Wayland sessions. The NVIDIA drivers do not currently support **Night Light**.

Jira:RHELPLAN-119852

**X.org configuration utilities do not work under Wayland**

X.org utilities for manipulating the screen do not work in the Wayland session. Notably, the `xrandr` utility does not work under Wayland due to its different approach to handling, resolutions, rotations, and layout.

Jira:RHELPLAN-121049

## 11.14. The web console

**VNC console works incorrectly at certain resolutions**

When using the Virtual Network Computing (VNC) console under certain display resolutions, you might experience a mouse offset issue or you might see only a part of the interface. Consequently, using the VNC console might not be possible. To work around this issue, you can try expanding the size of the VNC console or use the Desktop Viewer in the console tab to launch the remote viewer instead.

[Bugzilla:2030836](https://bugzilla.redhat.com/show_bug.cgi?id=2030836)

## 11.15. Red Hat Enterprise Linux System Roles

**The `metrics` System Role does not work with disabled fact gathering**

Ansible fact gathering might be disabled in your environment for performance or other reasons. In such configurations, it is not currently possible to use the `metrics` System Role. To work around this problem, enable fact caching, or do not use the `metrics` System Role if it is not possible to use fact gathering.

[Bugzilla:2078999](https://bugzilla.redhat.com/show_bug.cgi?id=2078999)

**If `firewalld.service` is masked, using the `firewall` RHEL System Role fails**

If `firewalld.service` is masked on a RHEL system, the `firewall` RHEL System Role fails. To work around this problem, unmask the `firewalld.service`:

```
systemctl unmask firewalld.service
```

[Bugzilla:2123859](https://bugzilla.redhat.com/show_bug.cgi?id=2123859)

**Unable to register systems with environment names**

The `rhc` system role fails to register the system when specifying environment names in `rhc_environment`. As a workaround, use environment IDs instead of environment names while registering.

[Bugzilla:2187539](https://bugzilla.redhat.com/show_bug.cgi?id=2187539)

## 11.16. Virtualization

**Installing a virtual machine over https or ssh in some cases fails**

Currently, the `virt-install` utility fails when attempting to install a guest operating system (OS) from an ISO source over a https or ssh connection - for example using `virt-install --cdrom https://example/path/to/image.iso`. Instead of creating a virtual machine (VM), the described operation terminates unexpectedly with an `internal error: process exited while connecting to monitor` message.

Similarly, using the RHEL 9 web console to install a guest OS fails and displays an `Unknown driver 'https'` error if you use an https or ssh URL, or the `Download OS` function.

To work around this problem, install `qemu-kvm-block-curl` and `qemu-kvm-block-ssh` on the host to enable https and ssh protocol support, respectively. Alternatively, use a different connection protocol or a different installation source.

[Bugzilla:2014229](https://bugzilla.redhat.com/show_bug.cgi?id=2014229)

**Using NVIDIA drivers in virtual machines disables Wayland**

Currently, NVIDIA drivers are not compatible with the Wayland graphical session. As a consequence, RHEL guest operating systems that use NVIDIA drivers automatically disable Wayland and load an Xorg session instead. This primarily occurs in the following scenarios:

- When you pass through an NVIDIA GPU device to a RHEL virtual machine (VM)
- When you assign an NVIDIA vGPU mediated device to a RHEL VM

Jira:RHELPLAN-117234

**The `Milan` VM CPU type is sometimes not available on AMD Milan systems**

On certain AMD Milan systems, the Enhanced REP MOVSB (`erms`) and Fast Short REP MOVSB (`fsrm`) feature flags are disabled in the BIOS by default. Consequently, the `Milan` CPU type might not be available on these systems. In addition, VM live migration between Milan hosts with different feature flag settings might fail. To work around these problems, manually turn on `erms` and `fsrm` in the BIOS of your host.

Bugzilla:2077767

**A `hostdev` interface with failover settings cannot be hot-plugged after being hot-unplugged**

After removing a `hostdev` network interface with failover configuration from a running virtual machine (VM), the interface currently cannot be re-attached to the same running VM.

[Bugzilla:2052424](https://bugzilla.redhat.com/show_bug.cgi?id=2052424)

**Live post-copy migration of VMs with failover VFs fails**

Currently, attempting to post-copy migrate a running virtual machine (VM) fails if the VM uses a device with the virtual function (VF) failover capability enabled. To work around the problem, use the standard migration type, rather than post-copy migration.

[Bugzilla:1817965](https://bugzilla.redhat.com/show_bug.cgi?id=1817965)

**Host network cannot ping VMs with VFs during live migration**

When live migrating a virtual machine (VM) with a configured virtual function (VF), such as a VMs that uses virtual SR-IOV software, the network of the VM is not visible to other devices and the VM cannot be reached by commands such as `ping`. After the migration is finished, however, the problem no longer occurs.

[Bugzilla:1789206](https://bugzilla.redhat.com/show_bug.cgi?id=1789206)

**Failover virtio NICs are not assigned an IP address on Windows virtual machines**

Currently, when starting a Windows virtual machine (VM) with only a failover virtio NIC, the VM fails to assign an IP address to the NIC. Consequently, the NIC is unable to set up a network connection. Currently, there is no workaround.

[Bugzilla:1969724](https://bugzilla.redhat.com/show_bug.cgi?id=1969724)

**Disabling AVX causes VMs to become unbootable**

On a host machine that uses a CPU with Advanced Vector Extensions (AVX) support, attempting to boot a VM with AVX explicitly disabled currently fails, and instead triggers a kernel panic in the VM.

Bugzilla:2005173

**Windows VM fails to get IP address after network interface reset**

Sometimes, Windows virtual machines fail to get an IP address after an automatic network interface reset. As a consequence, the VM fails to connect to the network. To work around this problem, disable and re-enable the network adapter driver in the Windows Device Manager.

[Bugzilla:2084003](https://bugzilla.redhat.com/show_bug.cgi?id=2084003)

**Broadcom network adapters work incorrectly on Windows VMs after a live migration**

Currently, network adapters from the Broadcom family of devices, such as Broadcom, Qlogic, or Marvell, cannot be hot-unplugged during live migration of Windows virtual machines (VMs). As a consequence, the adapters work incorrectly after the migration is complete.

This problem affects only those adapters that are attached to Windows VMs using Single-root I/O virtualization (SR-IOV).

[Bugzilla:2090712](https://bugzilla.redhat.com/show_bug.cgi?id=2090712), [Bugzilla:2091528](https://bugzilla.redhat.com/show_bug.cgi?id=2091528), [Bugzilla:2111319](https://bugzilla.redhat.com/show_bug.cgi?id=2111319)

**Windows Server 2016 VMs sometimes stops working after hot-plugging a vCPU**

Currently, assigning a vCPU to a running virtual machine (VM) with a Windows Server 2016 guest operating system might cause a variety of problems, such as the VM terminating unexpectedly, becoming unresponsive, or rebooting.

[Bugzilla:1915715](https://bugzilla.redhat.com/show_bug.cgi?id=1915715)

**Using a large number of queues might cause Windows virtual machines to fail**

Windows virtual machines (VMs) might fail when the virtual Trusted Platform Module (vTPM) device is enabled and the *multi-queue virtio-net* feature is configured to use more than 250 queues.

This problem is caused by a limitation in the vTPM device. The vTPM device has a hardcoded limit on the maximum number of opened file descriptors. Since multiple file descriptors are opened for every new queue, the internal vTPM limit can be exceeded, causing the VM to fail.

To work around this problem, choose one of the following two options:

- Keep the vTPM device enabled, but use less than 250 queues.
- Disable the vTPM device to use more than 250 queues.

[Bugzilla:2020146](https://bugzilla.redhat.com/show_bug.cgi?id=2020146)

**Redundant error messages on VMs with NVIDIA passthrough devices**

When using an Intel host machine with a RHEL 9.2 operating system, virtual machines (VMs) with a passed through NVDIA GPU device frequently log the following error message:

```
Spurious APIC interrupt (vector 0xFF) on CPU#2, should never happen.
```

However, this error message does not impact the functionality of the VM and can be ignored. For details, see the [Red Hat KnoweldgeBase](https://access.redhat.com/solutions/7002765).

Bugzilla:2149989

**Some Windows guests fail to boot after a v2v conversion on hosts with AMD EPYC CPUs**

After using the `virt-v2v` utility to convert a virtual machine (VM) that uses Windows 11 or a Windows Server 2022 as the guest OS, the VM currently fails to boot. This occurs on hosts that use AMD EPYC series CPUs.

Bugzilla:2168082

**Restarting the OVS service on a host might block network connectivity on its running VMs**

When the Open vSwitch (OVS) service restarts or crashes on a host, virtual machines (VMs) that are running on this host cannot recover the state of the networking device. As a consequence, VMs might be completely unable to receive packets.

This problem only affects systems that use the packed virtqueue format in their `virtio` networking stack.

To work around this problem, use the `packed=off` parameter in the `virtio` networking device definition to disable packed virtqueue. With packed virtqueue disabled, the state of the networking device can, in some situations, be recovered from RAM.

[Bugzilla:1947422](https://bugzilla.redhat.com/show_bug.cgi?id=1947422)

**The Nvidia GPU driver stops working after the VM shutdown**

The RHEL kernel has adopted an upstream Linux change that aligns device power transitions delays more closely to those required by the PCIe specification. As a consequence, due to the audio function of the GPU, some Nvidia GPUs might stop working after the shutdown of a VM.

To work around the problem, unassign the audio function of the GPU from the VM. In addition, due to the DMA isolation requirements for device assignment (that is, IOMMU grouping), bind the audio function to the `vfio-pci` driver, which allows the GPU function to continue to be assigned and function normally.

Bugzilla:2178956

**`nodedev-dumpxml` does not list attributes correctly for certain mediated devices**

Currently, the `nodedev-dumpxml` does not list attributes correctly for mediated devices that were created using the `nodedev-create` command. To work around this problem, use the `nodedev-define` and `nodedev-start` commands instead.

[Bugzilla:2143158](https://bugzilla.redhat.com/show_bug.cgi?id=2143158)

**Recovering an interrupted post-copy VM migration might fail**

If a post-copy migration of a virtual machine (VM) is interrupted and then immediately resumed on the same incoming port, the migration might fail with the following error: `Address already in use`

To work around this problem, wait at least 10 seconds before resuming the post-copy migration or switch to another port for migration recovery.

[Bugzilla:2178376](https://bugzilla.redhat.com/show_bug.cgi?id=2178376)

**`virtiofs` devices cannot be attached after restarting `virtqemud` or `libvirtd`**

Currently, restarting the `virtqemud` or `libvirtd` services prevents `virtiofs` storage devices from being attached to virtual machines on your host.

[Bugzilla:2078693](https://bugzilla.redhat.com/show_bug.cgi?id=2078693)

**`virsh blkiotune --weight` command fails to set the correct cgroup I/O controller value**

Currently, using the `virsh blkiotune --weight` command to set the VM weight does not work as expected. The command fails to set the correct `io.bfq.weight` value in the cgroup I/O controller interface file. There is no workaround at this time.

Jira:RHELPLAN-83423

**Hotplugging a Watchdog card to a virtual machine fails**

Currently, if there are no PCI slots available, adding a Watchdog card to a running virtual machine (VM) fails with the following error:

```
Failed to configure watchdog
ERROR Error attempting device hotplug: internal error: No more available PCI slots
```

To work around this problem, shut down the VM before adding the Watchdog card.

[Bugzilla:2173584](https://bugzilla.redhat.com/show_bug.cgi?id=2173584)

**NUMA node mapping not working correctly on AMD EPYC CPUs**

QEMU does not handle NUMA node mapping on AMD EPYC CPUs correctly. As a result, the performance of virtual machines (VMs) with these CPUs might be negatively impacted if using a NUMA node configuration. In addition, the VMs display a warning similar to the following during boot.

```
sched: CPU #4's llc-sibling CPU #3 is not on the same node! [node: 1 != 0]. Ignoring dependency.
WARNING: CPU: 4 PID: 0 at arch/x86/kernel/smpboot.c:415 topology_sane.isra.0+0x6b/0x80
```

To work around this issue, do not use AMD EPYC CPUs for NUMA node configurations.

[Bugzilla:2176010](https://bugzilla.redhat.com/show_bug.cgi?id=2176010)

**NFS failure during VM migration causes migration failure and source VM coredump**

Currently, if the NFS service or server is shut down during virtual machine (VM) migration, the source VM’s QEMU is unable to reconnect to the NFS server when it starts running again. As a result, the migration fails and a coredump is initiated on the source VM. Currently, there is no workaround available.

[Bugzilla:2058982](https://bugzilla.redhat.com/show_bug.cgi?id=2058982)

**PCIe ATS devices do not work on Windows VMs**

When you configure a PCIe Address Translation Services (ATS) device in the XML configuration of virtual machine (VM) with a Windows guest operating system, the guest does not enable the ATS device after booting the VM. This is because Windows currently does not support ATS on `virtio` devices.

[Bugzilla:2073872](https://bugzilla.redhat.com/show_bug.cgi?id=2073872)

## 11.17. RHEL in cloud environments

**Cloning or restoring RHEL 9 virtual machines that use LVM on Nutanix AHV causes non-root partitions to disappear**

When running a RHEL 9 guest operating system on a virtual machine (VM) hosted on the Nutanix AHV hypervisor, restoring the VM from a snapshot or cloning the VM currently causes non-root partitions in the VM to disappear if the guest is using Logical Volume Management (LVM). As a consequence, the following problems occur:

- After restoring the VM from a snapshot, the VM cannot boot, and instead enters emergency mode.
- A VM created by cloning cannot boot, and instead enters emergency mode.

To work around these problems, do the following in emergency mode of the VM:

1. Remove the LVM system devices file: `rm /etc/lvm/devices/system.devices`
2. Recreate LVM device settings: `vgimportdevices -a`
3. Reboot the VM

This makes it possible for the cloned or restored VM to boot up correctly.

Alternatively, to prevent the issue from occurring, do the following before cloning a VM or creating a VM snapshot:

1. Uncomment the `use_devicesfile = 0` line in the `/etc/lvm/lvm.conf` file
2. Reboot the VM

Bugzilla:2059545

**Customizing RHEL 9 guests on ESXi sometimes causes networking problems**

Currently, customizing a RHEL 9 guest operating system in the VMware ESXi hypervisor does not work correctly with NetworkManager key files. As a consequence, if the guest is using such a key file, it will have incorrect network settings, such as the IP address or the gateway.

For details and workaround instructions, see the [VMware Knowledge Base](https://kb.vmware.com/s/article/88199).

Bugzilla:2037657

**RHEL instances on Azure fail to boot if provisioned by `cloud-init` and configured with an NFSv3 mount entry**

Currently, booting a RHEL virtual machine (VM) on the Microsoft Azure cloud platform fails if the VM was provisioned by the `cloud-init` tool and the guest operating system of the VM has an NFSv3 mount entry in the `/etc/fstab` file.

Bugzilla:2081114

**Setting static IP in a RHEL virtual machine on a VMware host does not work**

Currently, when using RHEL as a guest operating system of a virtual machine (VM) on a VMware host, the DatasourceOVF function does not work correctly. As a consequence, if you use the `cloud-init` utility to set the VM’s network to static IP and then reboot the VM, the VM’s network will be changed to DHCP.

To work around this issue, see the [VNware knowledgebase](https://kb.vmware.com/s/article/71264).

[Bugzilla:1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862)

## 11.18. Supportability

**Timeout when running `sos report` on IBM Power Systems, Little Endian**

When running the `sos report` command on IBM Power Systems, Little Endian with hundreds or thousands of CPUs, the processor plugin reaches its default timeout of 300 seconds when collecting huge content of the `/sys/devices/system/cpu` directory. As a workaround, increase the plugin’s timeout accordingly:

- For one-time setting, run:

```
# sos report -k processor.timeout=1800
```

- For a permanent change, edit the `[plugin_options]` section of the `/etc/sos/sos.conf` file:

```
[plugin_options]
# Specify any plugin options and their values here. These options take the form
# plugin_name.option_name = value
#rpm.rpmva = off
processor.timeout = 1800
```

The example value is set to 1800. The particular timeout value highly depends on a specific system. To set the plugin’s timeout appropriately, you can first estimate the time needed to collect the one plugin with no timeout by running the following command:

```
# time sos report -o processor -k processor.timeout=0 --batch --build
```

Bugzilla:1869561

## 11.19. Containers

**Running systemd within an older container image does not work**

Running systemd within an older container image, for example, `centos:7`, does not work:

```
$ podman run --rm -ti centos:7 /usr/lib/systemd/systemd
Storing signatures
Failed to mount cgroup at /sys/fs/cgroup/systemd: Operation not permitted
[!!!!!!] Failed to mount API filesystems, freezing.
```

To work around this problem, use the following commands:

```
# mkdir /sys/fs/cgroup/systemd
# mount none -t cgroup -o none,name=systemd /sys/fs/cgroup/systemd
# podman run --runtime /usr/bin/crun --annotation=run.oci.systemd.force_cgroup_v1=/sys/fs/cgroup --rm -ti centos:7 /usr/lib/systemd/systemd
```

Jira:RHELPLAN-96940

# Appendix A. List of tickets by component

Bugzilla and JIRA tickets are listed in this document for reference. The links lead to the release notes in this document that describe the tickets.

| Component | Tickets
|

`389-ds-base`

|

Bugzilla:2096795, Bugzilla:1859271, Bugzilla:2057070, Bugzilla:2093981, Bugzilla:1132524, Bugzilla:2136610, Bugzilla:2142639, Bugzilla:1878808, Bugzilla:1924569, Bugzilla:1956987, Bugzilla:1952241, Bugzilla:2063140, Bugzilla:2047175, Bugzilla:2053204

|

`Doc-administration-guide`

|

Bugzilla:2075525

|

`NetworkManager`

|

Bugzilla:2134897, Bugzilla:2081302, Bugzilla:2019306, Bugzilla:2128809, Bugzilla:2110307, Bugzilla:2117352, Bugzilla:2029636, Bugzilla:2073512, Bugzilla:2128216, Bugzilla:1894877, Bugzilla:2151040

|

`aardvark-dns`

|

Jira:RHELPLAN-138024

|

`anaconda`

|

Bugzilla:2052938, Bugzilla:2158210, Bugzilla:1991843, Bugzilla:2127100, Bugzilla:2093793, Bugzilla:2107346, Bugzilla:2050140, Bugzilla:1877697, Bugzilla:1914955, Bugzilla:1929105, Bugzilla:1997832, Bugzilla:2125542, Bugzilla:2115783, Bugzilla:2164216, Bugzilla:2163497

|

`ansible-collection-microsoft-sql`

|

Bugzilla:2151282, Bugzilla:2151283, Bugzilla:2151284, Bugzilla:2153428, Bugzilla:2163709

|

`ansible-freeipa`

|

Bugzilla:2127913

|

`bacula`

|

Bugzilla:2089395

|

`bind`

|

Bugzilla:1984982

|

`chrony`

|

Bugzilla:2133754

|

`clevis`

|

Bugzilla:2126533, Bugzilla:2159728, Bugzilla:2159735

|

`cloud-init`

|

Bugzilla:1750862

|

`cockpit`

|

Bugzilla:2207498

|

`cockpit-appstream`

|

Bugzilla:2030836

|

`cockpit-machines`

|

Bugzilla:2173584

|

`conntrack-tools`

|

Bugzilla:2132398

|

`crash`

|

Bugzilla:2119685

|

`crypto-policies`

|

Bugzilla:2152635

|

`cyrus-sasl`

|

Bugzilla:1995600

|

`device-mapper-multipath`

|

Bugzilla:2033080, Bugzilla:2011699, Bugzilla:1926147

|

`dnf`

|

Bugzilla:2131288, Bugzilla:2121662, Bugzilla:2122626, Bugzilla:2073510

|

`dnf-plugins-core`

|

Bugzilla:2139326

|

`edk2`

|

Bugzilla:1935497

|

`fapolicyd`

|

Jira:RHEL-192, Bugzilla:2054740, Bugzilla:2070655

|

`firefox`

|

Bugzilla:2013247

|

`firewalld`

|

Bugzilla:2125371, Bugzilla:2077512, Bugzilla:2122678

|

`frr`

|

Bugzilla:2129731, Bugzilla:2129743

|

`gcc`

|

Bugzilla:2110583, Bugzilla:2117632, Bugzilla:2141718

|

`gdm`

|

Bugzilla:2131203

|

`gimp`

|

Bugzilla:2047161

|

`git`

|

Bugzilla:2139379

|

`git-lfs`

|

Bugzilla:2139383

|

`glibc`

|

Bugzilla:2129005, Bugzilla:2155352

|

`gnome-shell-extensions`

|

Bugzilla:2154358, Bugzilla:2160553

|

`gnupg2`

|

Bugzilla:2070722, Bugzilla:2073567

|

`gnutls`

|

Bugzilla:2084161, Bugzilla:2042009

|

`golang`

|

Bugzilla:2133019, Bugzilla:2175173, Bugzilla:2111072, Bugzilla:2092016

|

`grafana`

|

Bugzilla:2116847

|

`grafana-pcp`

|

Bugzilla:2116848

|

`grub2`

|

Bugzilla:2026579

|

`grubby`

|

Bugzilla:2127453

|

`gssproxy`

|

Bugzilla:2184333

|

`ipa`

|

Bugzilla:2143224, Bugzilla:2162677, Bugzilla:2084180, Bugzilla:2084166, Bugzilla:2069202, Bugzilla:2094673, Bugzilla:2057471, Bugzilla:2124243, Bugzilla:2089907

|

`iproute`

|

Bugzilla:2155604

|

`java-1.8.0-openjdk`

|

Bugzilla:2188023

|

`java-17-openjdk`

|

Bugzilla:2186803, Bugzilla:2186810, Bugzilla:2186806

|

`jmc`

|

Bugzilla:2122401

|

`jmc-core`

|

Bugzilla:1980981

|

`kdump-anaconda-addon`

|

Bugzilla:2017401

|

`kernel`

|

Bugzilla:2153073, Bugzilla:2143850, Bugzilla:1871126, Bugzilla:1871143, Bugzilla:2075216, Bugzilla:2100606, Bugzilla:2104468, Bugzilla:2111048, Bugzilla:2150284, Bugzilla:2066372, Bugzilla:2107347, Bugzilla:2140899, Bugzilla:2069758, Bugzilla:1613522, Bugzilla:1874182, Bugzilla:1995338, Bugzilla:1570255, Bugzilla:2023416, Bugzilla:2021672, Bugzilla:2027304, Bugzilla:1660337, Bugzilla:1955275, Bugzilla:2142102, Bugzilla:2041690, Bugzilla:2040643, Bugzilla:2167783, Bugzilla:2000616, Bugzilla:2013650, Bugzilla:2132480, Bugzilla:2059545, Bugzilla:1960467, Bugzilla:2005173, Bugzilla:2128610, Bugzilla:2129288, Bugzilla:2013884, Bugzilla:2149989, Bugzilla:2168603, Bugzilla:2173947, Bugzilla:2178956, Bugzilla:2180665

|

`kexec-tools`

|

Bugzilla:2085347, Bugzilla:2076416, Bugzilla:2160676, Bugzilla:2080110, Bugzilla:2139000, Bugzilla:2113873, Bugzilla:2064708, Bugzilla:2065013

|

`keylime`

|

Bugzilla:2150830, Bugzilla:2138167, Bugzilla:2140670, Bugzilla:2142009

|

`kmod`

|

Bugzilla:2103605

|

`krb5`

|

Bugzilla:2068535, Bugzilla:2106043, Bugzilla:2060798, Bugzilla:2077450, Bugzilla:2106296, Bugzilla:2060421, Bugzilla:2016312, Bugzilla:2103327

|

`libdnf`

|

Bugzilla:2124480

|

`libnvme`

|

Bugzilla:2139752

|

`libotr`

|

Bugzilla:2086562

|

`libreswan`

|

Bugzilla:2128669

|

`libsepol`

|

Bugzilla:2145224

|

`libssh`

|

Bugzilla:2026449, Bugzilla:2068475

|

`libvirt`

|

Bugzilla:2014487, Bugzilla:2143158, Bugzilla:2078693

|

`libxcrypt`

|

Bugzilla:2034569

|

`llvm-toolset`

|

Bugzilla:2118567

|

`lvm2`

|

Bugzilla:1878893, Bugzilla:2038183

|

`mod_security`

|

Bugzilla:2143211

|

`mysql`

|

Bugzilla:1991500

|

`nfs-utils`

|

Bugzilla:2143747, Bugzilla:2081114

|

`nginx`

|

Bugzilla:2096174

|

`nmstate`

|

Bugzilla:2095207, Bugzilla:2120473, Bugzilla:2044150, Bugzilla:2058292, Bugzilla:2130240, Bugzilla:2162401

|

`nodejs`

|

Bugzilla:2178088

|

`nss`

|

Bugzilla:2091905

|

`nvme-cli`

|

Bugzilla:2139753

|

`nvme-stas`

|

Bugzilla:1893841

|

`open-vm-tools`

|

Bugzilla:2037657

|

`openblas`

|

Bugzilla:2112099, Bugzilla:2115737

|

`opencryptoki`

|

Bugzilla:2110314

|

`openscap`

|

Bugzilla:2159286, Bugzilla:2161499

|

`openslp`

|

Bugzilla:2184570

|

`openssh`

|

Bugzilla:2056884

|

`openssl`

|

Bugzilla:2129063, Bugzilla:2188046, Bugzilla:2060044, Bugzilla:1975836, Bugzilla:2168665, Bugzilla:1681178, Bugzilla:1685470

|

`openssl-ibmca`

|

Bugzilla:2110378

|

`osbuild-composer`

|

Bugzilla:2173928

|

`oscap-anaconda-addon`

|

Bugzilla:2165920, Bugzilla:2172264

|

`pacemaker`

|

Bugzilla:2133546, Bugzilla:2125344, Bugzilla:2125337

|

`pam`

|

Bugzilla:2126640

|

`passt`

|

Bugzilla:2131015

|

`pause-container`

|

Bugzilla:2106816

|

`pcp`

|

Bugzilla:2117074

|

`pcs`

|

Bugzilla:2116295, Bugzilla:2112270, Bugzilla:1620043, Bugzilla:1796827, Bugzilla:2092950

|

`pki-core`

|

Bugzilla:1849834, Bugzilla:1883477

|

`podman`

|

Jira:RHELPLAN-136602, Jira:RHELPLAN-136607, Bugzilla:2119200, Jira:RHELPLAN-136611, Bugzilla:2069279

|

`postgresql`

|

Bugzilla:2128410

|

`powerpc-utils`

|

Bugzilla:2125152

|

`powertop`

|

Bugzilla:2044132

|

`python-blivet`

|

Bugzilla:2103800

|

`python-sqlalchemy`

|

Bugzilla:2152649

|

`python3.11`

|

Bugzilla:2127923

|

`python3.11-lxml`

|

Bugzilla:2157708

|

`qemu-kvm`

|

Bugzilla:2116496, Bugzilla:1965079, Bugzilla:1951814, Bugzilla:2060839, Bugzilla:2014229, Bugzilla:2052424, Bugzilla:1817965, Bugzilla:1789206, Bugzilla:2090712, Bugzilla:1915715, Bugzilla:2020146, Bugzilla:1947422, Bugzilla:2178376, Bugzilla:2176010, Bugzilla:2058982

|

`realtime-tests`

|

Bugzilla:2041637

|

`rear`

|

Bugzilla:2172589, Bugzilla:2160748

|

`restore`

|

Bugzilla:1997366

|

`rhel-system-roles`

|

Bugzilla:2131293, Bugzilla:2133858, Bugzilla:2078999, Bugzilla:2119102, Bugzilla:2128843, Bugzilla:2130010, Bugzilla:2130329, Bugzilla:2130344, Bugzilla:2130357, Bugzilla:2133528, Bugzilla:2133930, Bugzilla:2134202, Bugzilla:2137663, Bugzilla:2140795, Bugzilla:2141330, Bugzilla:2143768, Bugzilla:2165175, Bugzilla:2140804, Bugzilla:2126959, Bugzilla:2143816, Bugzilla:2153030, Bugzilla:2153043, Bugzilla:2162782, Bugzilla:2167528, Bugzilla:2168735, Bugzilla:2160152, Bugzilla:1999770, Bugzilla:2123859, Bugzilla:2187539, Bugzilla:2186218

|

`rpm`

|

Bugzilla:2150804, Bugzilla:2111251, Bugzilla:2144005

|

`rsyslog`

|

Bugzilla:2124849, Bugzilla:2127404, Bugzilla:2124488, Bugzilla:2157659

|

`rteval`

|

Bugzilla:2081325

|

`rust`

|

Bugzilla:2123900

|

`s390utils`

|

Bugzilla:2044204, Bugzilla:1932480

|

`samba`

|

Bugzilla:2131993, Jira:RHELDOCS-16612

|

`scap-security-guide`

|

Bugzilla:2158405, Bugzilla:2122325, Bugzilla:2169414, Bugzilla:2105162, Bugzilla:2120978, Bugzilla:2038978

|

`selinux-policy`

|

Bugzilla:2151841, Bugzilla:1972222, Bugzilla:2064274

|

`sos`

|

Bugzilla:2164987, Bugzilla:2134906, Bugzilla:1869561

|

`sssd`

|

Bugzilla:1507035, Bugzilla:2087247, Bugzilla:1766490, Bugzilla:2065693, Bugzilla:2056482, Bugzilla:1608496

|

`stratisd`

|

Bugzilla:2039957, Bugzilla:2039955, Bugzilla:2041558

|

`subscription-manager`

|

Bugzilla:2108549, Bugzilla:2163716, Bugzilla:2136694

|

`swig`

|

Bugzilla:2139101

|

`synce4l`

|

Bugzilla:2143264

|

`systemd`

|

Bugzilla:2217931, Bugzilla:2018112

|

`systemtap`

|

Bugzilla:2083727

|

`tang`

|

Bugzilla:2095474, Bugzilla:2188743

|

`tigervnc`

|

Bugzilla:2060308

|

`tomcat`

|

Bugzilla:2160511

|

`toolbox`

|

Bugzilla:2163752

|

`tuna`

|

Bugzilla:2122781, Bugzilla:2121517, Bugzilla:2062865

|

`tuned`

|

Bugzilla:2133815, Bugzilla:2113900

|

`tzdata`

|

Bugzilla:2157982

|

`udisks2`

|

Bugzilla:1983602

|

`unbound`

|

Bugzilla:2070495

|

`usbguard`

|

Bugzilla:2155910, Bugzilla:2042345, Bugzilla:2097419

|

`virt-v2v`

|

Bugzilla:2168082

|

`virtio-win`

|

Bugzilla:1969724, Bugzilla:2084003

|

`vsftpd`

|

Bugzilla:2018284

|

`wsmancli`

|

Bugzilla:2127416

|

`xdp-tools`

|

Bugzilla:2160066

|

other

|

Bugzilla:2177782, Jira:RHELPLAN-137505, Jira:RHELPLAN-139125, Bugzilla:2046653, Jira:RHELPLAN-133650, Jira:RHELPLAN-139430, Jira:RHELPLAN-137416, Jira:RHELPLAN-137411, Jira:RHELPLAN-137406, Jira:RHELPLAN-137403, Jira:RHELPLAN-159146, Jira:RHELPLAN-139448, Jira:RHELPLAN-151481, Jira:RHELPLAN-150266, Jira:RHELPLAN-147982, Jira:RHELPLAN-147428, Jira:RHELPLAN-139659, Jira:RHELPLAN-149091, Jira:RHELPLAN-139655, Jira:RHELPLAN-139424, Jira:RHELPLAN-136489, Jira:RHELPLAN-59528, Bugzilla:2209419, Bugzilla:2190123, Jira:RHELPLAN-135600, Jira:RHELPLAN-148303, Bugzilla:2020529, Bugzilla:2030412, Jira:RHELPLAN-103993, Jira:RHELPLAN-122345, Jira:RHELPLAN-27394, Jira:RHELPLAN-27737, Jira:RHELPLAN-148394, Bugzilla:1927780, Jira:RHELPLAN-110763, Bugzilla:1935544, Bugzilla:2089200, Jira:RHELPLAN-15509, Jira:RHELPLAN-99136, Jira:RHELPLAN-103232, Bugzilla:1899167, Bugzilla:1979521, Jira:RHELPLAN-100087, Jira:RHELPLAN-100639, Bugzilla:2058153, Jira:RHELPLAN-113995, Jira:RHELPLAN-98983, Jira:RHELPLAN-131882, Jira:RHELPLAN-137660, Jira:RHELPLAN-139805, Jira:RHELPLAN-147725, Jira:RHELPLAN-153267, Jira:RHELDOCS-16300, Jira:RHELPLAN-157225, Jira:RHELPLAN-157337, Bugzilla:1640697, Bugzilla:1697896, Bugzilla:2047713, Jira:RHELPLAN-96940, Jira:RHELPLAN-117234, Jira:RHELPLAN-119001, Jira:RHELPLAN-119852, Bugzilla:2077767, Bugzilla:2053598, Bugzilla:2082303, Jira:RHELPLAN-121049, Jira:RHELPLAN-157939, Jira:RHELPLAN-109613, Bugzilla:2160619, Bugzilla:2173992, Bugzilla:2185048, Jira:RHELPLAN-83423

# Appendix B. Revision history

`0.2-7`

Mon Nov 20 2023, Gabriela Fialová (gfialova@redhat.com)

- Added an Enhancement BZ#2165827 (IdM).

`0.2-6`

Mon Nov 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-17040 (Virtualization)

`0.2-5`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the module on Providing Feedback on RHEL Documentation.

`0.2-4`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-17050 (Virtualization).

`0.2-3`

Thu Nov 2 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated doc text in BZ#2125371 (Networking).

`0.2-2`

Fri Oct 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-16861 (Containers).

`0.2-1`

September 25 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue BZ#2122636 (Desktop).

`0.2-0`

September 13 2023, Lenka Špačková (lspackova@redhat.com)

- Fixed command formatting in BZ#2220915.

`0.1-9`

September 8 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Added a deprecated functionality release note JIRA:RHELDOCS-16612 (Samba).
- Updated the Providing feedback on Red Hat documentation section.

`0.1-8`

September 5 2023, Gabriela Fialová (gfialova@redhat.com)

- Added an enhancement BZ#2075017 (idm_ds).

`0.1-7`

August 31 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue BZ#2230431 (plumbers).

`0.1-6`

August 29 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue BZ#2220915 (IdM).

`0.1-5`

August 25 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a known issue BZ#2214508 (Kernel).

`0.1.4`

August 17 2023, Gabriela Fialová (gfialova@redhat.com)

- Add an enhancement BZ#2136937 (Plumbers).

`0.1.3`

August 14 2023, Lenka Špačková (lspackova@redhat.com)

- Fixed a typo in BZ#2128410.

`0.1.2`

August 09 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated a Security Bug Fix BZ#2155910 (CS).

`0.1.1`

August 07 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated a deprecated functionality release note BZ#2214130 (CS).

`0.1.0`

August 03 2023, Lenka Špačková (lspackova@redhat.com)

- Fixed formatting in BZ#2142639 and BZ#2119102.
- Improved abstract.

`0.0.9`

August 02 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Updated a deprecated functionality release note BZ#1894877 (NetworkManager).

`0.0.8`

Aug 1 2023, Mirek Jahoda (mjahoda@redhat.com)

- Replaced the web console known issue with NBDE by a bug fix BZ#2207498 (RHEL web console).

`0.0.7`

July 27 2023, Gabriela Fialová (gfialova@redhat.com)

- Amended 3 enhancements in kernel and 1 in compilers and dev tools as per DDF feedback.

`0.0.6`

July 25 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Known Issue BZ#2109231 (Installer).

`0.0.5`

June 22 2023, Gabriela Fialová (gfialova@redhat.com)

- Added an Enhancement BZ#2087247 (IdM).

`0.0.4`

June 8 2023, Gabriela Fialová (gfialova@redhat.com)

- Added an Enhancement BZ#2190123 (kernel).

`0.0.3`

June 6 2023, Gabriela Fialová (gfialova@redhat.com)

- Added RHELPLAN-159146 (IdM).

`0.0.2`

June 5 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a KI BZ#2176010 (virt).

`0.0.1`

May 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Release of the Red Hat Enterprise Linux 9.2 Release Notes.

`0.0.0`

March 29 2023, Gabriela Fialová (gfialova@redhat.com)

- Release of the Red Hat Enterprise Linux 9.2 Beta Release Notes.

# Legal Notice

Copyright © 2023 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.
