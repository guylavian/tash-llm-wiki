---
title: "9.1 Release Notes Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-28
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.1_release_notes/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge **Table 7.3. Available map types** | Map type | Available | hash | yes | array | yes | prog_array | yes | perf_event_array | yes | percpu_hash | yes | percpu_array | yes | stack_trace | yes | cgroup_array | yes | lru_"
---

# 9.1 Release Notes Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.1_release_notes/index (capture: 2024-04-26, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/9.1_release_notes/index (RHEL 9 documentation (html-single), fetched 2024-04-26)`. Prefer a vendor/RH ground-truth source for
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

no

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

# Chapter 8. Bug fixes

This part describes bugs fixed in Red Hat Enterprise Linux 9.1 that have a significant impact on users.

## 8.1. Installer and image creation

**The installer no longer installs earlier versions of packages**

Previously, the installer did not correctly load the DNF configuration file during the installation process. As a consequence, the installer sometimes installed earlier versions of select packages in the RPM transaction.

This bug has been fixed, and only the latest versions of packages are now installed from the installation repositories. In cases where it is impossible to install the latest versions of the packages, the installation fails as expected.

([BZ#2053710](https://bugzilla.redhat.com/show_bug.cgi?id=2053710))

**Anaconda installation is successful even if changing the network configuration in stage2**

Previously, when using the `rd.live.ram` boot argument, Anaconda did not unmount an NFS mount point that is used in `initramfs` to fetch the installation image into memory. As a consequence, the installation process could become unresponsive or fail with a timeout error if the network configuration was changed in stage2.

To fix this problem, the NFS mount point used to fetch the installation image into memory is unmounted in `initramfs` before switchroot. As a result, the installation process is completed without any interruption.

(BZ#2082132)

## 8.2. Subscription management

**`virt-who` now connects to ESX servers correctly when in FIPS mode**

Previously, when using the `virt-who` utility on a RHEL 9 system in FIPS mode, `virt-who` could not connect to ESX servers. As a consequence, `virt-who` did not report any ESX servers, even if configured for them, and logged the following error message:

```
ValueError: [digital envelope routines] unsupported
```

With this update, `virt-who` has been fixed to handle FIPS mode correctly, and the described problem no longer occurs.

([BZ#2054504](https://bugzilla.redhat.com/show_bug.cgi?id=2054504))

## 8.3. Software management

**DNF now correctly rolls back a transaction containing an item with the `Reason Change` Action type**

Previously, running the `dnf history rollback` command on a transaction containing an item with the `Reason Change` Action type failed. With this update, the issue has been fixed, and `dnf history rollback` now works as expected.

([BZ#2053014](https://bugzilla.redhat.com/show_bug.cgi?id=2053014))

## 8.4. Shells and command-line tools

**The `vi` command in ReaR no longer results in an infinite loop**

Previously, the ReaR rescue system did not contain the `vi` executable, only the `/bin/vi` script. As a consequence, the `/bin/vi` script caused an infinite loop when invoked. With this update, the ReaR rescue system contains the actual `vi` executable `/usr/libexec/vi`, and running the `vi` command no longer leads to an endless loop.

([BZ#2097437](https://bugzilla.redhat.com/show_bug.cgi?id=2097437))

**ReaR with the PXE output method no longer fails to store the output files in the rsync `OUTPUT_URL` location**

Previously, the handling of the `OUTPUT_URL` variable with the `OUTPUT=PXE` and `BACKUP=RSYNC` options was removed. As a consequence, when using an rsync location for `OUTPUT_URL`, ReaR failed to copy the `initrd` and kernel files to this location, although it uploaded them to the location specified by `BACKUP_URL`. With this update, the behavior from RHEL 8.4 and earlier releases is restored. ReaR creates the required files at the designated `OUTPUT_URL` destination using rsync.

([BZ#2115958](https://bugzilla.redhat.com/show_bug.cgi?id=2115958))

**ReaR no longer fails to display an error message if it does not update the UUID in `/etc/fstab`**

Previously, ReaR did not display an error message during recovery when it failed to update the universally unique identifier (UUID) in `/etc/fstab` to match the UUID of the newly created partition in case the UUIDs were different. This could have happened if the rescue image was out of sync with the backup. With this update, an error message occurs during recovery if the restored basic system files do not match the recreated system.

([BZ#2083272](https://bugzilla.redhat.com/show_bug.cgi?id=2083272))

**ReaR now supports restoring a system using NetBackup version 9**

Previously, restoring a system using the NetBackup (NBU) method with NetBackup version 9 or later failed due to missing libraries and other files. With this update, the `NBU_LD_LIBRARY_PATH` variable contains the required library paths and the rescue system now incorporates the required files, and ReaR can use the NetBackup method.

(BZ#2120736)

**ReaR no longer displays a false error message about missing symlink targets**

Previously, ReaR displayed incorrect error messages about missing symlink targets for the `build` and `source` symlinks under `/usr/lib/modules/` when creating the rescue image. This situation was harmless, and you could safely ignore the error message. With this update, ReaR does not report a false error message about missing symlink targets in this situation.

([BZ#2119501](https://bugzilla.redhat.com/show_bug.cgi?id=2119501))

**The `cmx` operation with no parameter no longer crashes the CIM Client**

The `cmx` operation calls a method and returns XML, a parameter specifies the name of the called method. Previously, the command line `sblim-wbemcli` Common Information Model (CIM) Client crashed when running the `cmx` operation without an additional parameter. With this update, the `cmx` operation requires the parameter that defines the name of the called method. Invoking the `cmx` operation without this parameter results in an error message, and the CIM Client no longer crashes.

([BZ#2083577](https://bugzilla.redhat.com/show_bug.cgi?id=2083577))

**`free` command uses a new calculation method for used memory**

Previously, the calculation of used memory in the `free` utility subtracted free space, cache space and buffer space from the total memory. Consequently, a discrepancy occurred when you compared the value of used memory with outcome of another tool because the `free` utility did not calculate shared memory. With this update, the `free` command uses a new calculation method that provides clear state of free memory and considers the unreclaimable cache. Used memory is now any memory that is not available, and includes also `tmpfs` objects that are in the virtual memory.

([BZ#2003033](https://bugzilla.redhat.com/show_bug.cgi?id=2003033))

## 8.5. Infrastructure services

**Unbound no longer validates SHA-1-based RSA signatures**

Previously, OpenSSL did not validate SHA-1-based RSA signatures in the DEFAULT system-wide cryptographic policy. As a consequence, when Unbound tried to validate such signatures, the error from OpenSSL caused the resolution to fail. With this update, Unbound disables validation support of all RSA/SHA1 (algorithm number 5) and RSASHA1-NSEC3-SHA1 (algorithm number 7) signatures, which resolves the query. Note that this makes the result insecure under all system-wide cryptographic policies.

([BZ#2071543](https://bugzilla.redhat.com/show_bug.cgi?id=2071543))

## 8.6. Security

**OpenSSH key generation uses FIPS-compatible interfaces**

The OpenSSL cryptographic library, which is used by OpenSSH, provides two interfaces: legacy and modern. Previously, OpenSSH used the legacy interface for key generation, which did not comply with Federal Information Processing Standards (FIPS) requirements. With this update, the `ssh-keygen` utility uses the FIPS-compliant API instead of the low-level FIPS-incompatible API. As a result, OpenSSH key generation is FIPS-compliant.

([BZ#2087121](https://bugzilla.redhat.com/show_bug.cgi?id=2087121))

**Cryptography not approved by FIPS no longer works in OpenSSL in FIPS mode**

Previously, cryptography that was not FIPS-approved worked in the OpenSSL toolkit regardless of system settings. Consequently, you could use cryptographic algorithms and ciphers that should be disabled when the system is running in FIPS mode, for example:

- TLS cipher suites using the RSA key exchange worked.
- RSA-based algorithms for public-key encryption and decryption worked despite using the PKCS #1 and SSLv23 paddings or using keys shorter than 2048 bits.

This update contains fixes ensuring that cryptography not approved by FIPS no longer works in OpenSSL in FIPS mode.

([BZ#2053289](https://bugzilla.redhat.com/show_bug.cgi?id=2053289))

**Specifying arbitrary curves removed from OpenSSL**

Previously, the checks of explicit curve parameters safety were incomplete. As a consequence, arbitrary elliptic curves with sufficiently large `p` values worked in RHEL. With this update, the checks now verify that the explicit curve parameters match one of the well-known supported curves. As a result, the option to specify arbitrary curves through the use of explicit curve parameters has been removed from OpenSSL. Parameter files, private keys, public keys, and certificates that specify arbitrary explicit curves no longer work in OpenSSL. Using explicit curve parameters to specify one of the well known and supported curves such as P-224, P-256, P-384, P-521, and `secp256k1` remains supported in non-FIPS mode.

(BZ#2066412)

**OpenSSL `req` uses AES-256-CBC for private keys encryption**

Previously, the OpenSSL `req` tool encrypted private key files by using the 3DES algorithm. Because the 3DES algorithm is insecure and disallowed in the current FIPS 140 standard for cryptographic modules, `req` now generates private key files encrypted using the AES-256-CBC algorithm instead. The overall PKCS#8 file format remains unchanged.

([BZ#2063947](https://bugzilla.redhat.com/show_bug.cgi?id=2063947))

**OpenSSL no longer fails to connect when FFDHE is used**

Previously, TLS connections that use the finite-field-based Diffie-Hellman ephemeral (FFDHE) key exchange mechanism sometimes failed when processing FFDHE key shares from a client. This was caused by overly restrictive checks in OpenSSL. As a consequence, the OpenSSL server aborted the connection with an `internal_error` alert. With this update, OpenSSL accepts smaller but still compliant client key shares. As a result, connections between OpenSSL and other implementations no longer randomly abort when using FFDHE key exchanges.

([BZ#2004915](https://bugzilla.redhat.com/show_bug.cgi?id=2004915))

**OpenSSL-based applications now work correctly with the Turkish locale**

Because the `OpenSSL` library uses case-insensitive string comparison functions, OpenSSL-based applications did not work correctly with the Turkish locale, and omitted checks caused applications using this locale to crash. This update provides a patch to use the Portable Operating System Interface (POSIX) locale for case-insensitive string comparison. As a result, OpenSSL-based applications such as curl work correctly with the Turkish locale.

([BZ#2071631](https://bugzilla.redhat.com/show_bug.cgi?id=2071631))

**Permissions for `insights-client` added to the SELinux policy**

The new `insights-client` service requires permissions which were not in the previous `selinux-policy` versions. As a consequence, some components of `insights-client` did not work correctly and reported access vector cache (AVC) error messages. This update adds new permissions to the SELinux policy. As a result, `insights-client` runs correctly without reporting AVC errors.

(BZ#2081425, BZ#2077377, BZ#2087765, [BZ#2107363](https://bugzilla.redhat.com/show_bug.cgi?id=2107363))

**SELinux `staff_u` users no longer can incorrectly switch to `unconfined_r`**

Previously, when the `secure_mode` boolean was enabled, `staff_u` users could switch to the `unconfined_r` role, which was not expected behavior. As a consequence, `staff_u` users could perform privileged operations affecting the security of the system. With this update, the SELinux policy has been fixed, and `staff_u` users no longer can incorrectly switch to `unconfined_r`.

([BZ#2076681](https://bugzilla.redhat.com/show_bug.cgi?id=2076681))

**OpenSCAP no longer produces incorrect errors when checking available memory**

Previously, when evaluating some XCCDF rules, OpenSCAP incorrectly showed the error message `Failed to check available memory` and produced invalid scan results. For example, this occurred for rules `accounts_user_dot_no_world_writable_programs`, `accounts_user_dot_group_ownership` and `accounts_users_home_files_permissions`. With this update, the bug in error handling is fixed and the error message appears only for real failures.

([BZ#2109485](https://bugzilla.redhat.com/show_bug.cgi?id=2109485))

**`fagenrules --load` now works correctly**

Previously, the `fapolicyd` service did not correctly handle the signal hang up (SIGHUP). Consequently, `fapolicyd` terminated after receiving SIGHUP, and the `fagenrules --load` command did not work correctly. This update contains a fix for the problem. As a result, `fagenrules --load` now works correctly, and rule updates no longer require manual restarts of `fapolicyd`.

([BZ#2070655](https://bugzilla.redhat.com/show_bug.cgi?id=2070655))

## 8.7. Networking

**An instance now retains the primary IP address even after starting the `nm-cloud-setup` service in Alibaba Cloud**

Previously, after launching an instance in the Alibaba Cloud, the `nm-cloud-setup` service configured the incorrect IP address as the primary IP address in case of multiple IPv4 addresses. Consequently, this affected the selection of the IPv4 source address for outgoing connections. With this update, after configuring secondary IP addresses manually, the `NetworkManager` package fetches the primary IP address from `primary-ip-address` metadata and configures both primary and secondary IP addresses correctly.

([BZ#2079849](https://bugzilla.redhat.com/show_bug.cgi?id=2079849))

**The `NetworkManager` utility enforces correct ordering of manually added IPv6 addresses**

In general, the ordering of IPv6 addresses affects the priority for source address selection. For example when you make an outgoing TCP connection. Previously, the relative priority of IPv6 addresses added through the `manual`, `dhcpv6`, and `autoconf6` methods was not correct. This update fixes the problem and the ordering priority now reflects this logic: `manual` > `dhcpv6` > `autoconf6`. Also, the order of addresses under the `ipv6.addresses` setting was reversed so that the address added first has the highest priority.

([BZ#2097293](https://bugzilla.redhat.com/show_bug.cgi?id=2097293))

## 8.8. Kernel

**Network socket tagging works again**

Certain legacy `cgroup` v1 controllers that have no `cgroup` v2 equivalent, such as `net_prio` or `net_cls`, previously interfered with the `cgroup` v2 socket tagging when they were mounted together with other `cgroup` v2 controllers in a mixed `cgroup` v1/v2 environment. As a consequence, a mixed `cgroup` v1/v2 environment using either the `net_prio` or `net_cls` v1 controller disabled proper network socket tagging with `cgroup` v2. This update eliminates this limitation, which makes it possible to use a mixed cgroup v1/v2 environment network socket tagging.

(BZ#2060150)

**The `kexec-tools` package now supports the default `crashkernel` memory reservation values**

The `kexec-tools` package now maintains the default `crashkernel` memory reservation values. The `kdump` service uses the default value to reserve the crash kernel memory for each kernel. This implementation also improves memory allocation for `kdump` when a system has less than 4 GB of available memory.

If the memory reserved by the default `crashkernel` value is not sufficient on your system, you can use the `kdumpctl estimate` command to get an estimated value without triggering a crash. The estimated `crashkernel=` value may not be accurate and can serve as a reference to set an appropriate `crashkernel=` value.

(BZ#1959203)

**Systems can successfully run dynamic LPAR operations**

Previously, users could not run dynamic logical partition (DLPAR) operations from the Hardware Management Console (HMC) if either of these conditions were met:

- The Secure Boot feature was enabled that implicitly enables kernel `lockdown` mechanism in integrity mode.
- The kernel `lockdown` mechanism was manually enabled in integrity or confidentiality mode.

In RHEL 9, kernel `lockdown` completely blocked Run Time Abstraction Services (RTAS) access to system memory accessible through the `/dev/mem` character device file. Several RTAS calls required write access to `/dev/mem` to function properly. Consequently, RTAS calls did not execute correctly and users would see the following error message:

```
HSCL2957 Either there is currently no RMC connection between the management console and the partition <LPAR name> or the partition does not support dynamic partitioning operations. Verify the network setup on the management console and the partition and ensure that any firewall authentication between the management console and the partition has occurred. Run the management console diagrmc command to identify problems that might be causing no RMC connection.
```

With this update, the problem has been fixed by providing a very narrow PowerPC-specific exception to `lockdown`. The exception permits RTAS to access the required `/dev/mem` areas. As a result, the problem no longer manifests in the described scenario.

(BZ#2046472)

**No kernel warnings after setting the ring buffer value from `rx` to `max`**

The kernel was producing a warning message `Missing unregister, handled but fix driver` when an internal function expecting a clean input was called with a reused, already initialized structure. With this update, the problem has been fixed by reinitializing the structure before registering it again.

(BZ#2054379)

## 8.9. Boot loader

**`grubby` now passes arguments to future kernels**

When installing a newer version of the kernel, the `grubby` tool did not pass the kernel command-line arguments from the previous kernel version. As a consequence, the GRUB boot loader ignored user settings. With this fix, the user settings now persist after installing the new kernel version.

([BZ#1978226](https://bugzilla.redhat.com/show_bug.cgi?id=1978226))

## 8.10. File systems and storage

**Journal entries no longer stop the journal writes**

Previously, in the VDO driver during device-mapper suspend operation and after resuming device operation, some journal blocks could still be marked as waiting for some metadata updates to be made before they could be reused, even though those updates had already been done. When enough journal entries were made for the journal to wrap around back to the same physical block, it was not available. Journal writes would stop, waiting for the block to become available, which never happened. Consequently, when some operations on a VDO device included a suspend or resume cycle, the device was in a frozen state after some journal updates. The journal updates before this device state were unpredictable because it was depended on previous allocation patterns within VDO, and the incoming write or discard patterns. With this update, after the suspend or resume cycle saving data to storage, the internal data structure state is reset and lockups no longer happened.

([BZ#2064802](https://bugzilla.redhat.com/show_bug.cgi?id=2064802))

**Adding a data device no longer triggers assertion failure**

Previously, when adding additional devices to the cache, Stratis did not use cache immediately after initialization. As a consequence, the `stratisd` service returned an assertion failure message whenever a user attempted to add additional data devices to a pool. With this fix, cache is now used immediately after initialization and no assertion failures occur.

([BZ#2007018](https://bugzilla.redhat.com/show_bug.cgi?id=2007018))

**Resolved errors when adding new data devices to the encrypted pool**

Previously, whenever the user initialized an encrypted pool with encrypted data devices, using a Clevis bind command on a tang server, specified with the `--trust-url` option, `stratisd` did not include the thumbprint part of the Clevis tang configuration in the internal data structures. Consequently, a failure occurred when attempting to add new data devices to the pool. With this update, the internal data structures of `stratisd` now include the thumbprint part of the Clevis tang configuration.

([BZ#2005110](https://bugzilla.redhat.com/show_bug.cgi?id=2005110))

**Connecting to NVMe namespaces from Broadcom initiators on AMD EPYC systems no longer require non-default IOMMU settings**

By default, the RHEL kernel enables the IOMMU on AMD-based platforms. Previously, the `lpfc` driver did not use the scatter-gather list accessor macros. Consequently, certain servers with AMD processors encountered NVMe I/O problems, such as I/Os failing due to transfer length mismatches.

With this update, you do not need to put IOMMU into passthrough mode with a kernel command-line option in order to connect to NVMe namespaces from Broadcom initiators.

(BZ#2073541)

## 8.11. High availability and clusters

**`pcs` now validates the value of `stonith-watchdog-timeout`**

Previously, it was possible to set the `stonith-watchdog-timeout` property to a value that is incompatible with SBD configuration. This could result in a fence loop, or could cause the cluster to consider a fencing action to be successful even if the action is not finished. With this fix, `pcs` validates the value of `stonith-watchdog-property` when you set it, to prevent incorrect configuration.

([BZ#2058246](https://bugzilla.redhat.com/show_bug.cgi?id=2058246))

**`pcs` now recognizes the `mode` option when creating a new Booth ticket**

Previously, when a user specified a `mode` option when adding a new Booth ticket, `pcs` reported the error `invalid booth ticket option 'mode'`. With this fix, you can now specify the `mode` option when creating a Booth ticket.

([BZ#2058243](https://bugzilla.redhat.com/show_bug.cgi?id=2058243))

**`pcs` now distinguishes between resources and stonith resources**

Previously, some `pcs` commands did not distinguish between resources and stonith resources. This allowed users to use `pcs resource` sub-commands for stonith resources, and to use `pcs stonith` sub-commands for resources that are not stonith resources. This could lead to user confusion or resource misconfiguration. With this update, `pcs` displays a warning when there is a resource type mismatch.

([BZ#1301204](https://bugzilla.redhat.com/show_bug.cgi?id=1301204))

## 8.12. Compilers and development tools

**`glibc` now restores errno after loading an NSS module**

Previously, the Name Service Switch (NSS) implementation in `glibc` set errno incorrectly during database enumeration using functions such as `getpwent()` if the last NSS module did not provide any data. As a result, applications using these enumeration functions incorrectly observed errors and failed. `glibc` now restores errno after loading an NSS module and, as a result, applications using these functions no longer fail.

([BZ#2063142](https://bugzilla.redhat.com/show_bug.cgi?id=2063142))

**The auditing interface now saves and restores the x8 register and the full width of the NEON registers for AArch64**

Previously, a bug in the implementation of the dynamic loader’s audit interface caused the `AArch64` saved register state to be incomplete compared to the procedure call standard. This bug has been fixed and the auditing interface now saves and restores the x8 register and the full width of the NEON registers for `AArch64`. Applications using the dynamic loader auditing interface can now inspect and influence the x8 register for `AArch64`. To use this new x8 register and have access to the full width of the NEON registers on `AArch64`, the audit modules must be recompiled to use the new version of the interface (LAV_CURRENT is 2).

([BZ#2003291](https://bugzilla.redhat.com/show_bug.cgi?id=2003291))

**POWER9-optimized strncpy function no longer gives incorrect results**

Previously, the POWER9 strncpy function did not use the correct register as the source of the NUL bytes for padding. Consequently, the output buffer contained uninitialized register content instead of the NUL padding. With this update, the strncpy function has been fixed, and the end of the output buffer is now correctly padded with NUL bytes.

([BZ#2091549](https://bugzilla.redhat.com/show_bug.cgi?id=2091549))

**Valgrind override of `glibc` `memmem` function installed on IBMz15 architecture**

Previously, a missing valgrind override of the `glibc` `memmem` function lead to false positive warnings of:

```
Conditional jump or move depends on uninitialised value(s)
```

This update includes a valgrind override of the `glibc` `memmem` function and, as a result, there are no longer false positive warnings when using the `memmem` function in programs running under valgrind on the IBMz15 architecture.

([BZ#1993976](https://bugzilla.redhat.com/show_bug.cgi?id=1993976))

## 8.13. Identity Management

**The `ipa user-del --preserve user_login` output no longer indicates that the user was deleted**

Previously, if you ran the `ipa user-del --preserve user_login` command to preserve a user account, the output incorrectly returned the message `Deleted user “user_login”`. With this update, the output now returns `Preserved user “user_login”`.

([BZ#2100227](https://bugzilla.redhat.com/show_bug.cgi?id=2100227))

**PKINIT user authentication now works correctly in the RHEL 9 Kerberos client - Heimdal KDC scenario**

Previously, the PKINIT authentication of an IdM user on a RHEL 9 Kerberos client against the Heimdal Kerberos Distribution Center (KDC) failed. This failure occurred because the Kerberos client did not support the `supportedCMSTypes` field required in the context of the deprecation of the SHA-1 algorithm in RHEL 9.

With this update, the RHEL 9 Kerberos client sends a list of signature algorithms including `sha512WithRSAEncryption`, and `sha256WithRSAEncryption` as `supportedCMSTypes` during PKINIT to Heimdal KDC. Heimdal KDC uses `sha512WithRSAEncryption` and, as a result, PKINIT authentication works correctly.

([BZ#2068935](https://bugzilla.redhat.com/show_bug.cgi?id=2068935))

**Handling unreadable objects in an LDAP group’s member list**

Before this update, SSSD inconsistently handled the unreadable objects in an LDAP group’s member list and this resulted in unreadable objects causing an error or in certain situations unreadable objects were ignored.

With this update, SSSD has a new option `ldap_ignore_unreadable_references` to modify this behavior. If the `ldap_ignore_unreadable_references` option is set to `false`, unreadable objects cause an error and if set to `true`, unreadable objects are ignored. The default is set to `false` and because of the original inconsistent behavior, after the update, some group lookups may fail. In this case, set `ldap_ignore_unreadable_references = True` in the corresponding `[domain/*name of the domain*]` section in the `/etc/sssd/sssd.conf` file.

This allows unreadable objects to be handled in a consistent manner and the behavior can be tuned using the new `ldap_ignore_unreadable_references` option.

([BZ#2069376](https://bugzilla.redhat.com/show_bug.cgi?id=2069376))

## 8.14. Desktop

**Subscription enrolling with Activation keys has been fixed**

Previously, you could not enroll your Red Hat subscription in **Settings** using Activation keys. **Settings** displayed the following error after pressing Register:

```
Failed to register system; Failed to RegisterWithActivationKeys: Unknown arguments: dict_keys(['enable_content'])
```

With this update, the problem has been fixed, and you can now enroll your subscription using Activation keys as expected in **Settings**.

([BZ#2100467](https://bugzilla.redhat.com/show_bug.cgi?id=2100467))

## 8.15. Graphics infrastructures

**X.org now enables the X11 SECURITY extension**

Previously, the X.org display server did not provide the X11 `SECURITY` extension. As a consequence, applications that used this extension terminated unexpectedly.

With this update, X.org enables the X11 `SECURITY` extension. As a result, applications that depend on the extension now work as expected.

(BZ#1894612)

**Matrox GPU with a VGA display now works as expected**

Prior to this release, your display showed no graphical output if you used the following system configuration:

- A GPU in the Matrox MGA G200 family
- A display connected over the VGA controller
- UEFI switched to legacy mode

As a consequence, you could not use or install RHEL on this configuration.

With this update, the `mgag200` driver has been significantly rewritten, and as a result, the graphics output now works as expected.

(BZ#2100898)

## 8.16. The web console

**Removing USB host devices using the web console now works as expected**

Previously, when you attached a USB device to a virtual machine (VM), the device number and bus number of the USB device changed after they were passed to the VM. As a consequence, using the web console to remove such devices failed due to the incorrect correlation of the device and bus numbers. With this update, the issue has been fixed and you can remove the USB host devices using the web console.

(JIRA:RHELPLAN-109067)

**Attaching multiple host devices using the web console now works as expected**

Previously, when you selected multiple devices to attach to a virtual machine (VM) using the web console, only a single device was attached and the rest were ignored. With this update, the issue has been fixed and you can now simultaneously attach multiple host devices using the web console.

(JIRA:RHELPLAN-115603)

## 8.17. Red Hat Enterprise Linux System Roles

**The `network` RHEL role manages `ansible_managed` parameter in the configuration files**

Previously, the Ansible role was unable to provide the correct `ansible_managed` header for the `network` role managed configuration files. As a consequence, system administrators were uncertain about which files were managed by Ansible. With this fix, the role managed files have a correct `ansible_managed` header, and system administrators can reliably tell about which files are managed Ansible.

([BZ#2065382](https://bugzilla.redhat.com/show_bug.cgi?id=2065382))

**Fixed a typo to support `active-backup` for the correct bonding mode**

Previously, there was a typo,`active_backup`, in supporting the InfiniBand port while specifying `active-backup` bonding mode. Due to this typo, the connection failed to support the correct bonding mode for the InfiniBand bonding port. This update fixes the typo by changing bonding mode to `active-backup`. The connection now successfully supports the InfiniBand bonding port.

([BZ#2065394](https://bugzilla.redhat.com/show_bug.cgi?id=2065394))

**The `IPRouteUtils.get_route_tables_mapping()` function now accepts any whitespace sequence**

Previously, a parser for the `iproute2` routing table database, such as `/etc/iproute2/rt_tables`, asserted that entries in the file were of the form `254 main` and only a single space character separated the numeric id and the name. Consequently, the parser failed to cache all the mappings between the route table name and table id.Therefore the user could not add a static route into the route table by defining the route table name. With this update, the parser accepts any whitespace sequence in between the table ID and table name. As a result, as the parser caches all the mapping between the route table name and table ID, users can add a static route into the route table by defining the route table name.

([BZ#2115886](https://bugzilla.redhat.com/show_bug.cgi?id=2115886))

**The `forward_port` parameter now accepts both the `string` and `dict` option**

Previously, in the `firewall` RHEL System role, the `forward_port` parameter only accepted the `string` option. However, the role documentation claimed that both `string` **and** `dict` options were supported. Consequently, the users reading and following the documentation were getting an error. This bug has been fixed by making `forward_port` accept both options. As a result, the users can safely follow the documentation to configure port forwarding.

([BZ#2100605](https://bugzilla.redhat.com/show_bug.cgi?id=2100605))

**Configuration by the `metrics` role now follows symbolic links correctly**

When the `mssql pcp` package is installed, the `mssql.conf` file is located in `/etc/pcp/mssql/` and is targeted by the symbolic link `/var/lib/pcp/pmdas/mssql/mssql.conf`. Previously, however, the `metrics` role overwrote the symbolic link instead of following it and configuring `mssql.conf`. Consequently, running the `metrics` role changed the symbolic link to a regular file and the configuration therefore only affected the `/var/lib/pcp/pmdas/mssql/mssql.conf` file. This resulted in a failed symbolic link, and the main configuration file `/etc/pcp/mssql/mssql.conf` was not affected by the configuration. The issue is now fixed and the `follow: yes` option to follow the symbolic link has been added to the `metrics` role. As a result, the `metrics` role preserves the symbolic links and correctly configures the main configuration file.

([BZ#2060523](https://bugzilla.redhat.com/show_bug.cgi?id=2060523))

**The `kernel_settings` `configobj` is available on managed hosts**

Previously, the `kernel_settings` role did not install the `python3-configobj` package on managed hosts. As a consequence, the role returned an error stating that the `configobj` Python module could not be found. With this fix, the role ensures that the `python3-configobj` package is present on managed hosts and the `kernel_settings` role works as expected.

([BZ#2060525](https://bugzilla.redhat.com/show_bug.cgi?id=2060525))

**The `mount_options` parameter for volumes is now valid for a volume**

Previously, the parameter was accidentally removed from the list of valid parameters for a volume. Consequently, users were unable to set the `mount_options` parameter for volumes. With this bug fix, the `mount_options` parameter has been added back to the list of valid parameters and the code has been refactored to catch the errors. As a result, the `storage` RHEL system role can set the `mount_options` parameter for volumes.

([BZ#2083376](https://bugzilla.redhat.com/show_bug.cgi?id=2083376))

**The `storage` RHEL System Role now correctly supports striped and raid0 levels for LVM volumes**

The `storage` RHEL System Role previously incorrectly reported RAID levels `striped` and `raid0` as not supported for LVM volumes. This is now fixed and the role can now correctly create LVM volumes of all RAID levels supported by LVM: `raid0`, `raid1`, `raid4`, `raid5`, `raid6`, `raid10`, `striped` and `mirror`.

([BZ#2083410](https://bugzilla.redhat.com/show_bug.cgi?id=2083410))

**The `metrics` RHEL System Role README and documentation now clearly specifies supported Redis and Grafana versions on specific versions of RHEL by the role**

Previously, when trying to use the `metrics` role with unsupported versions of Redis and Grafana on unsupported platforms, the role failed. This update clarifies the documentation about which versions of Redis and Grafana are supported on which versions of RHEL by the role. As a result, you can avoid trying to use unsupported versions of Redis and Grafana on unsupported platforms.

([BZ#2100286](https://bugzilla.redhat.com/show_bug.cgi?id=2100286))

**Minimal RSA key bit length option in the `ssh` and `sshd` RHEL System Roles**

Accidentally using short RSA keys might make the system more vulnerable to attacks. With this update, you can set RSA key minimal bit lengths for OpenSSH clients and servers by using the `RequiredRSASize` option in the `ssh` and `sshd` RHEL System Roles.

([BZ#2109998](https://bugzilla.redhat.com/show_bug.cgi?id=2109998))

**The `nbde_client` RHEL System Role now uses proper spacing when specifying extra Dracut command line-parameters**

The Dracut framework requires proper spacing when specifying additional parameters, such as kernel command-line parameters. If the parameters are not specified with proper spacing, Dracut might not append the specified extra parameters to the kernel command line. With this update, the `nbde_client` RHEL System Role uses proper spacing when creating add-on Dracut configuration files. As a result, the role correctly sets Dracut command-line parameters.

([BZ#2115156](https://bugzilla.redhat.com/show_bug.cgi?id=2115156))

**The `tlog` RHEL System Roles is now correctly overlaid by SSSD**

Previously, the `tlog` RHEL System Role relied on the System Security Services Daemon (SSSD) files provider and on enabled `authselect` option `with-files-domain` to set up correct `passwd` entries in the `nsswitch.conf` file. In RHEL 9.0, SSSD did not implicitly enable the files provider by default, and consequently the `tlog-rec-session` shell overlay by SSSD did not work. With this fix, the `tlog` role now updates the `nsswitch.conf` to ensure `tlog-rec-session` is correctly overlaid by SSSD.

([BZ#2071804](https://bugzilla.redhat.com/show_bug.cgi?id=2071804))

**The `metrics` RHEL System Role automatically restarts `pmie` and `pmlogger` services after an update to their configuration**

Previously, the `pmie` and `pmlogger` services did not restart after their configuration was changed and waited for handler execution. This caused errors with other `metrics` services, which required `pmie` and `pmlogger` configuration to match their runtime behavior. With this update, the role restarts `pmie` and `pmlogger` immediately after a configuration update, their configuration matches runtime behavior of dependent metrics services, and they work correctly.

([BZ#2100294](https://bugzilla.redhat.com/show_bug.cgi?id=2100294))

## 8.18. Virtualization

**Network traffic performance in virtual machines is no longer reduced when under heavy load**

Previously, RHEL virtual machines had, in some cases, decreased performance when handling high levels of network traffic. The underlying code has been fixed and network traffic performance now works as expected in the described circumstances.

([BZ#1945040](https://bugzilla.redhat.com/show_bug.cgi?id=1945040))

## 8.19. RHEL in cloud environments

**The SR-IOV functionality of a network adapter attached to a Hyper-V VM now works reliably**

Previously, when attaching a network adapter with single-root I/O virtualization (SR-IOV) enabled to a RHEL 9 virtual machine (VM) running on Microsoft Hyper-V hypervisor, the SR-IOV functionality in some cases did not work correctly. A bug in the Hyper-V specific memory-mapped I/O (MMIO) allocation code has been fixed and the SR-IOV functionality now works as expected on Hyper-V VMs.

(BZ#2030922)

**SR-IOV no longer performs suboptimally in ARM 64 RHEL 9 virtual machines on Azure**

Previously, SR-IOV networking devices had significantly lower throughout and higher latency than expected in ARM 64 RHEL 9 virtual machines (VMs) running on a Microsoft Azure platform. The problem has been fixed, and the affected VMs now perform as expected.

(BZ#2068432)

## 8.20. Containers

**`podman system connection add` and `podman image scp` no longer fail**

Podman uses SHA-1 hashes for the RSA key exchange. Previously, the regular SSH connection among machines using RSA keys worked, while the `podman system connection add` and `podman image scp` commands did not work using the same RSA keys, because the SHA-1 hashes were not accepted for key exchange on RHEL 9. With the update, the problem has been fixed.

(JIRA:RHELPLAN-121180)

**Container images signed with a Beta GPG key can now be pulled**

Previously, when you pulled RHEL Beta container images, Podman failed with the error message: `Error: Source image rejected: None of the signatures were accepted`. The images failed to be pulled due to current builds being configured to not trust the RHEL Beta GPG keys by default. With this update, the `/etc/containers/policy.json` file supports a new `keyPaths` field which accepts a list of files containing the trusted keys. Because of this, the container images signed with GA and Beta GPG keys are now accepted in the default configuration.

([BZ#2094015](https://bugzilla.redhat.com/show_bug.cgi?id=2094015))

**Podman no longer fails to pull a container "X509: certificate signed by unknown authority"**

Previously, if you had your own internal registry signed by our own CA certificate, then you had to import the certificate onto your host machine. Otherwise, an error occurs:

```
x509: certificate signed by unknown authority
```

With this update, the problem has been fixed.

([BZ#2027576](https://bugzilla.redhat.com/show_bug.cgi?id=2027576))

**DNF and YUM no longer fail because of non-matching repository IDs**

Previously, DNF and YUM repository IDs did not match the format that DNF or YUM expected. For example, if you ran the following example, the error occurred:

```
# podman run -ti ubi8-ubi
# dnf debuginfo-install dnsmasq
...
This system is not registered with an entitlement server. You can use subscription-manager to register.
```

With this update, the problem has been fixed. Suffix `--debug-rpms` was added to all debug repository names (for example `ubi-8-appstream-debug-rpms`), and also the suffix `-rpms` was added to all UBI repository names (for example `ubi-8-appstream-rpms`).

For more information, see [Universal Base Images (UBI): Images, repositories, packages, and source code](https://access.redhat.com/articles/4238681).

([BZ#2120378](https://bugzilla.redhat.com/show_bug.cgi?id=2120378))

# Chapter 9. Technology Previews

This part provides a list of all Technology Previews available in Red Hat Enterprise Linux 9.

For information on Red Hat scope of support for Technology Preview features, see [Technology Preview Features Support Scope](https://access.redhat.com/support/offerings/techpreview/).

## 9.1. Shells and command-line tools

**ReaR available on the 64-bit IBM Z architecture as a Technology Preview**

Basic Relax and Recover (ReaR) functionality is now available on the 64-bit IBM Z architecture as a Technology Preview. You can create a ReaR rescue image on IBM Z only in the z/VM environment. Backing up and recovering logical partitions (LPARs) has not been tested.

The only output method currently available is Initial Program Load (IPL). IPL produces a kernel and an initial ramdisk (initrd) that can be used with the `zIPL` bootloader.

Warning

Currently, the rescue process reformats all the DASDs (Direct Attached Storage Devices) connected to the system. Do not attempt a system recovery if there is any valuable data present on the system storage devices. This also includes the device prepared with the `zIPL` bootloader, ReaR kernel, and initrd that were used to boot into the rescue environment. Ensure to keep a copy.

For more information, see [Using a ReaR rescue image on the 64-bit IBM Z architecture](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/assembly_recovering-and-restoring-a-system_configuring-basic-system-settings#proc_using-a-rear-rescue-image-on-ibm-z-architecture_assembly_recovering-and-restoring-a-system).

(BZ#2046653)

**GIMP available as a Technology Preview in RHEL 9**

GNU Image Manipulation Program (GIMP) 2.99.8 is now available in RHEL 9 as a Technology Preview. The `gimp` package version 2.99.8 is a pre-release version with a set of improvements, but a limited set of features and no guarantee for stability. As soon as the official GIMP 3 is released, it will be introduced into RHEL 9 as an update of this pre-release version.

In RHEL 9, you can install `gimp` easily as an RPM package.

(BZ#2047161)

## 9.2. Security

**`gnutls` now uses KTLS as a Technology Preview**

The updated `gnutls` packages can use Kernel TLS (KTLS) for accelerating data transfer on encrypted channels as a Technology Preview. To enable KTLS, add the `tls.ko` kernel module using the `modprobe` command, and create a new configuration file `/etc/crypto-policies/local.d/gnutls-ktls.txt` for the system-wide cryptographic policies with the following content:

```
[global]
ktls = true
```

Note that the current version does not support updating traffic keys through TLS `KeyUpdate` messages, which impacts the security of AES-GCM ciphersuites. See the [RFC 7841 - TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446#section-5.5) document for more information.

(BZ#2042009)

## 9.3. Networking

**WireGuard VPN is available as a Technology Preview**

WireGuard, which Red Hat provides as an unsupported Technology Preview, is a high-performance VPN solution that runs in the Linux kernel. It uses modern cryptography and is easier to configure than other VPN solutions. Additionally, the small code-basis of WireGuard reduces the surface for attacks and, therefore, improves the security.

For further details, see [Setting up a WireGuard VPN](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/assembly_setting-up-a-wireguard-vpn_configuring-and-managing-networking).

(BZ#1613522)

**Configuring Multipath TCP using NetworkManager is available as a Technology Preview**

With this update, the NetworkManager utility provides you with the Multipath TCP (MPTCP) functionality. You can use `nmcli` commands to control MPTCP and make its settings persistent.

For more information, see [Understanding Multipath TCP: High availability for endpoints and the networking highway of the future](https://www.redhat.com/en/blog/understanding-multipath-tcp-networking-highway-future) and [RFC 8684: TCP Extensions for Multipath Operation with Multiple Addresses](https://www.rfc-editor.org/rfc/rfc8684).

([BZ#2029636](https://bugzilla.redhat.com/show_bug.cgi?id=2029636))

**KTLS available as a Technology Preview**

RHEL provides Kernel Transport Layer Security (KTLS) as a Technology Preview. KTLS handles TLS records using the symmetric encryption or decryption algorithms in the kernel for the AES-GCM cipher. KTLS also includes the interface for offloading TLS record encryption to Network Interface Controllers (NICs) that provides this functionality.

(BZ#1570255)

**The `systemd-resolved` service is available as a Technology Preview**

The `systemd-resolved` service provides name resolution to local applications. The service implements a caching and validating DNS stub resolver, a Link-Local Multicast Name Resolution (LLMNR), and Multicast DNS resolver and responder.

Note that `systemd-resolved` is an unsupported Technology Preview.

([BZ#2020529](https://bugzilla.redhat.com/show_bug.cgi?id=2020529))

## 9.4. Kernel

**The Intel data streaming accelerator driver for kernel is available as a Technology Preview**

The Intel data streaming accelerator driver (IDXD) for the kernel is currently available as a Technology Preview. It is an Intel CPU integrated accelerator and includes the shared work queue with process address space ID (pasid) submission and shared virtual memory (SVM).

([BZ#2030412](https://bugzilla.redhat.com/show_bug.cgi?id=2030412))

**SGX available as a Technology Preview**

**Software Guard Extensions** (SGX) is an Intel® technology for protecting software code and data from disclosure and modification. The RHEL kernel partially provides the SGX v1 and v1.5 functionality. The version 1 enables platforms using the **Flexible Launch Control** mechanism to use the SGX technology.

(BZ#1874182)

**The Soft-iWARP driver is available as a Technology Preview**

Soft-iWARP (siw) is a software, Internet Wide-area RDMA Protocol (iWARP), kernel driver for Linux. Soft-iWARP implements the iWARP protocol suite over the TCP/IP network stack. This protocol suite is fully implemented in software and does not require a specific Remote Direct Memory Access (RDMA) hardware. Soft-iWARP enables a system with a standard Ethernet adapter to connect to an iWARP adapter or to another system with already installed Soft-iWARP.

(BZ#2023416)

## 9.5. File systems and storage

**DAX is now available for ext4 and XFS as a Technology Preview**

In RHEL 9, the DAX file system is available as a Technology Preview. DAX provides means for an application to directly map persistent memory into its address space. To use DAX, a system must have some form of persistent memory available, usually in the form of one or more Non-Volatile Dual In-line Memory Modules (NVDIMMs), and a DAX compatible file system must be created on the NVDIMM(s). Also, the file system must be mounted with the `dax` mount option. Then, an `mmap` of a file on the dax-mounted file system results in a direct mapping of storage into the application’s address space.

(BZ#1995338)

**Stratis is available as a Technology Preview**

Stratis is a local storage manager. It provides managed file systems on top of pools of storage with additional features to the user:

- Manage snapshots and thin provisioning
- Automatically grow file system sizes as needed
- Maintain file systems

To administer Stratis storage, use the `stratis` utility, which communicates with the `stratisd` background service.

Stratis is provided as a Technology Preview.

For more information, see the Stratis documentation: [Setting up Stratis file systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/setting-up-stratis-file-systems_managing-file-systems).

([BZ#2041558](https://bugzilla.redhat.com/show_bug.cgi?id=2041558))

**NVMe-oF Discovery Service features available as a Technology Preview**

The NVMe-oF Discovery Service features, defined in the NVMexpress.org Technical Proposals (TP) 8013 and 8014, are available as a Technology Preview. To preview these features, use the `nvme-cli 2.0` package and attach the host to an NVMe-oF target device that implements TP-8013 or TP-8014. For more information about TP-8013 and TP-8014, see the NVM Express 2.0 Ratified TPs from the [https://nvmexpress.org/developers/nvme-specification/](https://nvmexpress.org/developers/nvme-specification/) website.

(BZ#2021672)

**`nvme-stas` package available as a Technology Preview**

The `nvme-stas` package, which is a Central Discovery Controller (CDC) client for Linux, is now available as a Technology Preview. It handles Asynchronous Event Notifications (AEN), Automated NVMe subsystem connection controls, Error handling and reporting, and Automatic (`zeroconf`) and Manual configuration.

This package consists of two daemons, Storage Appliance Finder (`stafd`) and Storage Appliance Connector (`stacd`).

(BZ#1893841)

## 9.6. Compilers and development tools

**`jmc-core` and `owasp-java-encoder` available as a Technology Preview**

RHEL 9 is distributed with the `jmc-core` and `owasp-java-encoder` packages as Technology Preview features.

`jmc-core` is a library providing core APIs for Java Development Kit (JDK) Mission Control, including libraries for parsing and writing JDK Flight Recording files, as well as libraries for Java Virtual Machine (JVM) discovery through Java Discovery Protocol (JDP).

The `owasp-java-encoder` package provides a collection of high-performance low-overhead contextual encoders for Java.

([BZ#1980981](https://bugzilla.redhat.com/show_bug.cgi?id=1980981))

## 9.7. Identity Management

**DNSSEC available as Technology Preview in IdM**

Identity Management (IdM) servers with integrated DNS now implement DNS Security Extensions (DNSSEC), a set of extensions to DNS that enhance security of the DNS protocol. DNS zones hosted on IdM servers can be automatically signed using DNSSEC. The cryptographic keys are automatically generated and rotated.

Users who decide to secure their DNS zones with DNSSEC are advised to read and follow these documents:

- [DNSSEC Operational Practices, Version 2](https://datatracker.ietf.org/doc/html/rfc6781)
- [Secure Domain Name System (DNS) Deployment Guide](http://dx.doi.org/10.6028/NIST.SP.800-81-2)
- [DNSSEC Key Rollover Timing Considerations](https://datatracker.ietf.org/doc/html/rfc7583)

Note that IdM servers with integrated DNS use DNSSEC to validate DNS answers obtained from other DNS servers. This might affect the availability of DNS zones that are not configured in accordance with recommended naming practices.

([BZ#2084180](https://bugzilla.redhat.com/show_bug.cgi?id=2084180))

**Identity Management JSON-RPC API available as Technology Preview**

An API is available for Identity Management (IdM). To view the API, IdM also provides an API browser as a Technology Preview.

Previously, the IdM API was enhanced to enable multiple versions of API commands. These enhancements could change the behavior of a command in an incompatible way. Users are now able to continue using existing tools and scripts even if the IdM API changes. This enables:

- Administrators to use previous or later versions of IdM on the server than on the managing client.
- Developers can use a specific version of an IdM call, even if the IdM version changes on the server.

In all cases, the communication with the server is possible, regardless if one side uses, for example, a newer version that introduces new options for a feature.

For details on using the API, see [Using the Identity Management API to Communicate with the IdM Server (TECHNOLOGY PREVIEW)](https://access.redhat.com/articles/2728021).

([BZ#2084166](https://bugzilla.redhat.com/show_bug.cgi?id=2084166))

**RHEL IdM allows delegating user authentication to external identity providers as a Technology Preview**

In RHEL IdM, you can now associate users with external identity providers (IdP) that support the OAuth 2 device authorization flow. When these users authenticate with the SSSD version available in RHEL 9.1, they receive RHEL IdM single sign-on capabilities with Kerberos tickets after performing authentication and authorization at the external IdP.

Notable features include:

- Adding, modifying, and deleting references to external IdPs with `ipa idp-*` commands
- Enabling IdP authentication for users with the `ipa user-mod --user-auth-type=idp` command

For additional information, see [Using external identity providers to authenticate to IdM](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_idm_users_groups_hosts_and_access_control_rules/assembly_using-external-identity-providers-to-authenticate-to-idm_managing-users-groups-hosts).

([BZ#2069202](https://bugzilla.redhat.com/show_bug.cgi?id=2069202))

**sssd-idp sub-package available as a Technology Preview**

The `sssd-idp` sub-package for SSSD contains the `oidc_child` and krb5 `idp` plugins, which are client-side components that perform OAuth2 authentication against Identity Management (IdM) servers. This feature is available only with IdM servers on RHEL 8.7 and higher, and RHEL 9.1 and higher.

([BZ#2065693](https://bugzilla.redhat.com/show_bug.cgi?id=2065693))

**SSSD internal krb5 idp plugin available as a Technology Preview**

The SSSD krb5 `idp` plugin allows you to authenticate against an external identity provider (IdP) using the OAuth2 protocol. This feature is available only with IdM servers on RHEL 8.7 and higher, and RHEL 9.1 and higher.

([BZ#2056482](https://bugzilla.redhat.com/show_bug.cgi?id=2056482))

**ACME available as a Technology Preview**

The Automated Certificate Management Environment (ACME) service is now available in Identity Management (IdM) as a Technology Preview. ACME is a protocol for automated identifier validation and certificate issuance. Its goal is to improve security by reducing certificate lifetimes and avoiding manual processes from certificate lifecycle management.

In RHEL, the ACME service uses the Red Hat Certificate System (RHCS) PKI ACME responder. The RHCS ACME subsystem is automatically deployed on every certificate authority (CA) server in the IdM deployment, but it does not service requests until the administrator enables it. RHCS uses the `acmeIPAServerCert` profile when issuing ACME certificates. The validity period of issued certificates is 90 days. Enabling or disabling the ACME service affects the entire IdM deployment.

Important

It is recommended to enable ACME only in an IdM deployment where all servers are running RHEL 8.4 or later. Earlier RHEL versions do not include the ACME service, which can cause problems in mixed-version deployments. For example, a CA server without ACME can cause client connections to fail, because it uses a different DNS Subject Alternative Name (SAN).

Warning

Currently, RHCS does not remove expired certificates. Because ACME certificates expire after 90 days, the expired certificates can accumulate and this can affect performance.

-

To enable ACME across the whole IdM deployment, use the `ipa-acme-manage enable` command:

```
# ipa-acme-manage enable
The ipa-acme-manage command was successful
```

-

To disable ACME across the whole IdM deployment, use the `ipa-acme-manage disable` command:

```
# ipa-acme-manage disable
The ipa-acme-manage command was successful
```

-

To check whether the ACME service is installed and if it is enabled or disabled, use the `ipa-acme-manage status` command:

```
# ipa-acme-manage status
ACME is enabled
The ipa-acme-manage command was successful
```

(BZ#2084181)

## 9.8. Desktop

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

(JIRA:RHELPLAN-27394)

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

(JIRA:RHELPLAN-27737)

## 9.9. The web console

**Stratis available as a Technology Preview in the RHEL web console**

With this update, the Red Hat Enterprise Linux web console provides the ability to manage Stratis storage as a Technology Preview.

To learn more about Stratis, see [What is Stratis](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_file_systems/setting-up-stratis-file-systems_managing-file-systems#the-purpose-and-features-of-stratis_setting-up-stratis-file-systems).

(JIRA:RHELPLAN-122345)

## 9.10. Virtualization

**RHEL VMs can now be deployed to VMware ESXi instances running on ARM64 processors**

As a Technology Preview, it is now possible to deploy RHEL virtual machines to VMware ESXi hypervisor instances running on 64-bit ARM-based processors.

(JIRA:RHELPLAN-95456)

**AMD SEV and SEV-ES for KVM virtual machines**

As a Technology Preview, RHEL 9 provides the Secure Encrypted Virtualization (SEV) feature for AMD EPYC host machines that use the KVM hypervisor. If enabled on a virtual machine (VM), SEV encrypts the VM’s memory to protect the VM from access by the host. This increases the security of the VM.

In addition, the enhanced Encrypted State version of SEV (SEV-ES) is also provided as Technology Preview. SEV-ES encrypts all CPU register contents when a VM stops running. This prevents the host from modifying the VM’s CPU registers or reading any information from them.

Note that SEV and SEV-ES work only on the 2nd generation of AMD EPYC CPUs (codenamed Rome) or later. Also note that RHEL 9 includes SEV and SEV-ES encryption, but not the SEV and SEV-ES security attestation.

(JIRA:RHELPLAN-65217)

**Virtualization is now available on ARM 64**

As a Technology Preview, it is now possible to create KVM virtual machines on systems using ARM 64 CPUs.

(JIRA:RHELPLAN-103993)

**`virtio-mem` is now available on AMD64, Intel 64, and ARM 64**

As a Technology Preview, RHEL 9 introduces the `virtio-mem` feature on AMD64, Intel 64, and ARM 64 systems. Using `virtio-mem` makes it possible to dynamically add or remove host memory in virtual machines (VMs).

To use `virtio-mem`, define `virtio-mem` memory devices in the XML configuration of a VM and use the `virsh update-memory-device` command to request memory device size changes while the VM is running. To see the current memory size exposed by such memory devices to a running VM, view the XML configuration of the VM.

([BZ#2014487](https://bugzilla.redhat.com/show_bug.cgi?id=2014487), [BZ#2044162](https://bugzilla.redhat.com/show_bug.cgi?id=2044162), [BZ#2044172](https://bugzilla.redhat.com/show_bug.cgi?id=2044172))

**Intel vGPU available as a Technology Preview**

As a Technology Preview, it is possible to divide a physical Intel GPU device into multiple virtual devices referred to as `mediated devices`. These mediated devices can then be assigned to multiple virtual machines (VMs) as virtual GPUs. As a result, these VMs share the performance of a single physical Intel GPU.

Note that this feature is deprecated and will be removed entirely in a future RHEL release.

(JIRA:RHELDOCS-17050)

**Creating nested virtual machines**

```
Nested KVM virtualization is provided as a Technology Preview for KVM virtual machines (VMs) running on Intel, AMD64, and IBM Z hosts with RHEL 9. With this feature, a RHEL 7, RHEL 8, or RHEL 9 VM that runs on a physical RHEL 9 host can act as a hypervisor, and host its own VMs.
```

(JIRA:RHELDOCS-17040)

## 9.11. RHEL in cloud environments

**RHEL confidential VMs are now available on Azure as a Technology Preview**

With the updated RHEL kernel, you can now create and run confidential virtual machines (VMs) on Microsoft Azure as a Technology Preview. However, it is not yet possible to encrypt RHEL confidential VM images during boot on Azure.

(JIRA:RHELPLAN-122321)

## 9.12. Containers

**The capability for multiple trusted GPG keys for signing images is available as a Technology Preview**

The `/etc/containers/policy.json` file supports a new `keyPaths` field which accepts a list of files containing the trusted keys. Because of this, the container images signed with GA and Beta GPG keys are now accepted in the default configuration.

For example:

```
"registry.redhat.io": [
{
"type": "signedBy",
"keyType": "GPGKeys",
"keyPaths": ["/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release", "/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-beta"]
}
]
```

(JIRA:RHELPLAN-129327)

**The sigstore signatures are now available as a Technology Preview**

Beginning with Podman 4.2, you can use the sigstore format of container image signatures. The sigstore signatures are stored in the container registry together with the container image without the need to have a separate signature server to store image signatures.

(JIRA:RHELPLAN-74672)

**The `podman-machine` command is unsupported**

The `podman-machine` command for managing virtual machines, is available only as a Technology Preview. Instead, run Podman directly from the command line.

(JIRA:RHELDOCS-16861)

# Chapter 10. Deprecated functionality

This part provides an overview of functionality that has been *deprecated* in Red Hat Enterprise Linux 9.

Deprecated functionality will likely not be supported in future major releases of this product and is not recommended for new deployments. For the most recent list of deprecated functionality within a particular major release, refer to the latest version of release documentation.

The support status of deprecated functionality remains unchanged within Red Hat Enterprise Linux 9. For information about the length of support, see [Red Hat Enterprise Linux Life Cycle](https://access.redhat.com/support/policy/updates/errata) and [Red Hat Enterprise Linux Application Streams Life Cycle](https://access.redhat.com/support/policy/updates/rhel-app-streams-life-cycle) .

Deprecated hardware components are not recommended for new deployments on the current or future major releases. Hardware driver updates are limited to security and critical fixes only. Red Hat recommends replacing this hardware as soon as reasonably feasible.

A package can be deprecated and not recommended for further use. Under certain circumstances, a package can be removed from a product. Product documentation then identifies more recent packages that offer functionality similar, identical, or more advanced to the one deprecated, and provides further recommendations.

For information regarding functionality that is present in RHEL 8 but has been *removed* in RHEL 9, see [Considerations in adopting RHEL 9](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/considerations_in_adopting_rhel_9/) .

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

(BZ#1899167)

## 10.2. Security

**SHA-1 is deprecated for cryptographic purposes**

The usage of the SHA-1 message digest for cryptographic purposes has been deprecated in RHEL 9. The digest produced by SHA-1 is not considered secure because of many documented successful attacks based on finding hash collisions. The RHEL core crypto components no longer create signatures using SHA-1 by default. Applications in RHEL 9 have been updated to avoid using SHA-1 in security-relevant use cases.

Among the exceptions, the HMAC-SHA1 message authentication code and the Universal Unique Identifier (UUID) values can still be created using SHA-1 because these use cases do not currently pose security risks. SHA-1 also can be used in limited cases connected with important interoperability and compatibility concerns, such as Kerberos and WPA-2. See the [List of RHEL applications using cryptography that is not compliant with FIPS 140-3](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/using-the-system-wide-cryptographic-policies_security-hardening#ref_list-of-rhel-applications-using-cryptography-that-is-not-compliant-with-fips-140-3_using-the-system-wide-cryptographic-policies) section in the [RHEL 9 Security hardening document](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/security_hardening/index) for more details.

If your scenario requires the use of SHA-1 for verifying existing or third-party cryptographic signatures, you can enable it by entering the following command:

```
# update-crypto-policies --set DEFAULT:SHA1
```

Alternatively, you can switch the system-wide crypto policies to the `LEGACY` policy. Note that `LEGACY` also enables many other algorithms that are not secure.

(JIRA:RHELPLAN-110763)

**SCP is deprecated in RHEL 9**

The secure copy protocol (SCP) is deprecated because it has known security vulnerabilities. The SCP API remains available for the RHEL 9 lifecycle but using it reduces system security.

- In the `scp` utility, SCP is replaced by the SSH File Transfer Protocol (SFTP) by default.
- The OpenSSH suite does not use SCP in RHEL 9.
- SCP is deprecated in the `libssh` library.

(JIRA:RHELPLAN-99136)

**Digest-MD5 in SASL is deprecated**

The Digest-MD5 authentication mechanism in the Simple Authentication Security Layer (SASL) framework is deprecated, and it might be removed from the `cyrus-sasl` packages in a future major release.

(BZ#1995600)

**OpenSSL deprecates MD2, MD4, MDC2, Whirlpool, RIPEMD160, Blowfish, CAST, DES, IDEA, RC2, RC4, RC5, SEED, and PBKDF1**

The OpenSSL project has deprecated a set of cryptographic algorithms because they are insecure, uncommonly used, or both. Red Hat also discourages the use of those algorithms, and RHEL 9 provides them for migrating encrypted data to use new algorithms. Users must not depend on those algorithms for the security of their systems.

The implementations of the following algorithms have been moved to the legacy provider in OpenSSL: MD2, MD4, MDC2, Whirlpool, RIPEMD160, Blowfish, CAST, DES, IDEA, RC2, RC4, RC5, SEED, and PBKDF1.

See the `/etc/pki/tls/openssl.cnf` configuration file for instructions on how to load the legacy provider and enable support for the deprecated algorithms.

([BZ#1975836](https://bugzilla.redhat.com/show_bug.cgi?id=1975836))

**`/etc/system-fips` is now deprecated**

Support for indicating FIPS mode through the `/etc/system-fips` file has been removed, and the file will not be included in future versions of RHEL. To install RHEL in FIPS mode, add the `fips=1` parameter to the kernel command line during the system installation. You can check whether RHEL operates in FIPS mode by using the `fips-mode-setup --check` command.

(JIRA:RHELPLAN-103232)

**`libcrypt.so.1` is now deprecated**

The `libcrypt.so.1` library is now deprecated, and it might be removed in a future version of RHEL.

([BZ#2034569](https://bugzilla.redhat.com/show_bug.cgi?id=2034569))

**`fapolicyd.rules` is deprecated**

The `/etc/fapolicyd/rules.d/` directory for files containing allow and deny execution rules replaces the `/etc/fapolicyd/fapolicyd.rules` file. The `fagenrules` script now merges all component rule files in this directory to the `/etc/fapolicyd/compiled.rules` file. Rules in `/etc/fapolicyd/fapolicyd.trust` are still processed by the `fapolicyd` framework but only for ensuring backward compatibility.

([BZ#2054740](https://bugzilla.redhat.com/show_bug.cgi?id=2054740))

## 10.3. Networking

**Network teams are deprecated in RHEL 9**

The `teamd` service and the `libteam` library are deprecated in Red Hat Enterprise Linux 9 and will be removed in the next major release. As a replacement, configure a bond instead of a network team.

Red Hat focuses its efforts on kernel-based bonding to avoid maintaining two features, bonds and teams, that have similar functions. The bonding code has a high customer adoption, is robust, and has an active community development. As a result, the bonding code receives enhancements and updates.

For details about how to migrate a team to a bond, see [Migrating a network team configuration to network bond](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/configuring-network-teaming_configuring-and-managing-networking#proc_migrating-a-network-team-configuration-to-network-bond_configuring-network-teaming).

(BZ#1935544)

**NetworkManager connection profiles in `ifcfg` format are deprecated**

In RHEL 9.0 and later, connection profiles in `ifcfg` format are deprecated. The next major RHEL release will remove the support for this format. However, in RHEL 9, NetworkManager still processes and updates existing profiles in this format if you modify them.

By default, NetworkManager now stores connection profiles in keyfile format in the `/etc/NetworkManager/system-connections/` directory. Unlike the `ifcfg` format, the keyfile format supports all connection settings that NetworkManager provides. For further details about the keyfile format and how to migrate profiles, see [NetworkManager connection profiles in keyfile format](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/assembly_networkmanager-connection-profiles-in-keyfile-format_configuring-and-managing-networking). (BZ#1894877)

**The `iptables` back end in `firewalld` is deprecated**

In RHEL 9, the `iptables` framework is deprecated. As a consequence, the `iptables` backend and the `direct interface` in `firewalld` are also deprecated. Instead of the `direct interface` you can use the native features in `firewalld` to configure the required rules.

([BZ#2089200](https://bugzilla.redhat.com/show_bug.cgi?id=2089200))

## 10.4. Kernel

**ATM encapsulation is deprecated in RHEL 9**

Asynchronous Transfer Mode (ATM) encapsulation enables Layer-2 (Point-to-Point Protocol, Ethernet) or Layer-3 (IP) connectivity for the ATM Adaptation Layer 5 (AAL-5). Red Hat has not been providing support for ATM NIC drivers since RHEL 7. The support for ATM implementation is being dropped in RHEL 9. These protocols are currently used only in chipsets, which support the ADSL technology and are being phased out by manufacturers. Therefore, ATM encapsulation is deprecated in Red Hat Enterprise Linux 9.

For more information, see [PPP Over AAL5](https://www.rfc-editor.org/rfc/rfc2364), [Multiprotocol Encapsulation over ATM Adaptation Layer 5](https://www.rfc-editor.org/rfc/rfc2684), and [Classical IP and ARP over ATM](https://www.rfc-editor.org/rfc/rfc1577).

([BZ#2058153](https://bugzilla.redhat.com/show_bug.cgi?id=2058153))

## 10.5. File systems and storage

**`lvm2-activation-generator` and its generated services removed in RHEL 9.0**

The `lvm2-activation-generator` program and its generated services `lvm2-activation`, `lvm2-activation-early`, and `lvm2-activation-net` are removed in RHEL 9.0. The `lvm.conf event_activation` setting, used to activate the services, is no longer functional. The only method for auto activating volume groups is event based activation.

([BZ#2038183](https://bugzilla.redhat.com/show_bug.cgi?id=2038183))

## 10.6. Dynamic programming languages, web and database servers

**`libdb` has been deprecated**

RHEL 8 and RHEL 9 currently provide Berkeley DB (`libdb`) version 5.3.28, which is distributed under the LGPLv2 license. The upstream Berkeley DB version 6 is available under the AGPLv3 license, which is more restrictive.

The `libdb` package is deprecated as of RHEL 9 and might not be available in future major RHEL releases.

In addition, cryptographic algorithms have been removed from `libdb` in RHEL 9 and multiple `libdb` dependencies have been removed from RHEL 9.

Users of `libdb` are advised to migrate to a different key-value database. For more information, see the Knowledgebase article [Available replacements for the deprecated Berkeley DB (libdb) in RHEL](https://access.redhat.com/articles/6464541).

(BZ#1927780, [BZ#1974657](https://bugzilla.redhat.com/show_bug.cgi?id=1974657), JIRA:RHELPLAN-80695)

## 10.7. Compilers and development tools

**Smaller size of keys than 2048 are deprecated by `openssl` 3.0**

Key sizes smaller than 2048 bits are deprecated by `openssl` 3.0 and no longer work in Go’s FIPS mode.

([BZ#2111072](https://bugzilla.redhat.com/show_bug.cgi?id=2111072))

**Some `PKCS1` v1.5 modes are now deprecated**

Some `PKCS1` v1.5 modes are not approved in `FIPS-140-3` for encryption and are disabled. They will no longer work in Go’s FIPS mode.

(BZ#2092016)

## 10.8. Identity Management

**`SHA-1` in OpenDNSSec is now deprecated**

OpenDNSSec supports exporting Digital Signatures and authentication records using the `SHA-1` algorithm. The use of the `SHA-1` algorithm is no longer supported. With the RHEL 9 release, `SHA-1` in OpenDNSSec is deprecated and it might be removed in a future minor release. Additionally, OpenDNSSec support is limited to its integration with Red Hat Identity Management. OpenDNSSec is not supported standalone.

([BZ#1979521](https://bugzilla.redhat.com/show_bug.cgi?id=1979521))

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

(JIRA:RHELPLAN-100639)

**`-h` and `-p` options were deprecated in OpenLDAP client utilities.**

The upstream OpenLDAP project has deprecated the `-h` and `-p` options in its utilities, and recommends using the `-H` option instead to specify the LDAP URI. As a consequence, RHEL 9 has deprecated these two options in all OpenLDAP client utilities. The `-h` and `-p` options will be removed from RHEL products in future releases.

(JIRA:RHELPLAN-137660)

**The SMB1 protocol is deprecated in Samba**

Starting with Samba 4.11, the insecure Server Message Block version 1 (SMB1) protocol is deprecated and will be removed in a future release.

To improve the security, by default, SMB1 is disabled in the Samba server and client utilities.

Jira:RHELDOCS-16612

## 10.9. Desktop

**GTK 2 is now deprecated**

The legacy GTK 2 toolkit and the following, related packages have been deprecated:

- `adwaita-gtk2-theme`
- `gnome-common`
- `gtk2`
- `gtk2-immodules`
- `hexchat`

Several other packages currently depend on GTK 2. These have been modified so that they no longer depend on the deprecated packages in a future major RHEL release.

If you maintain an application that uses GTK 2, Red Hat recommends that you port the application to GTK 4.

(JIRA:RHELPLAN-131882)

## 10.10. Graphics infrastructures

**X.org Server is now deprecated**

The **X.org** display server is deprecated, and will be removed in a future major RHEL release. The default desktop session is now the **Wayland** session in most cases.

The **X11** protocol remains fully supported using the **XWayland** back end. As a result, applications that require **X11** can run in the **Wayland** session.

Red Hat is working on resolving the remaining problems and gaps in the **Wayland** session. For the outstanding problems in **Wayland**, see the Known issues section.

You can switch your user session back to the **X.org** back end. For more information, see [Selecting GNOME environment and display protocol](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/getting_started_with_the_gnome_desktop_environment/assembly_overview-of-gnome-environments_getting-started-with-the-gnome-desktop-environment#selecting-gnome-environment-and-display-protocol_assembly_overview-of-gnome-environments).

(JIRA:RHELPLAN-121048)

**Motif has been deprecated**

The Motif widget toolkit has been deprecated in RHEL, because development in the upstream Motif community is inactive.

The following Motif packages have been deprecated, including their development and debugging variants:

- `motif`
- `openmotif`
- `openmotif21`
- `openmotif22`

Additionally, the `motif-static` package has been removed.

Red Hat recommends using the GTK toolkit as a replacement. GTK is more maintainable and provides new features compared to Motif.

(JIRA:RHELPLAN-98983)

## 10.11. Red Hat Enterprise Linux System Roles

**The `networking` System Role displays a deprecation warning when configuring teams on RHEL 9 nodes**

The network teaming capabilities have been deprecated in RHEL 9. As a result, using the `networking` RHEL System Role on an RHEL 8 controller to configure a network team on RHEL 9 nodes, shows a warning about its deprecation.

([BZ#1999770](https://bugzilla.redhat.com/show_bug.cgi?id=1999770))

## 10.12. Virtualization

**SecureBoot image verification using SHA1-based signatures is deprecated**

Performing SecureBoot image verification using SHA1-based signatures on UEFI (PE/COFF) executables has become deprecated. Instead, Red Hat recommends using signatures based on the SHA2 algorithm, or later.

(BZ#1935497)

**Limited support for virtual machine snapshots**

Creating snapshots of virtual machines (VMs) is currently only supported for VMs not using the UEFI firmware. In addition, during the snapshot operation, the QEMU monitor may become blocked, which negatively impacts the hypervisor performance for certain workloads.

Also note that the current mechanism of creating VM snapshots has been deprecated, and Red Hat does not recommend using VM snapshots in a production environment. However, a new VM snapshot mechanism is under development and is planned to be fully implemented in a future minor release of RHEL 9.

(JIRA:RHELPLAN-15509, BZ#1621944)

****virt-manager** has been deprecated**

The Virtual Machine Manager application, also known as **virt-manager**, has been deprecated. The RHEL web console, also known as **Cockpit**, is intended to become its replacement in a subsequent release. It is, therefore, recommended that you use the web console for managing virtualization in a GUI. Note, however, that some features available in **virt-manager** may not be yet available in the RHEL web console.

(JIRA:RHELPLAN-10304)

**`libvirtd` has become deprecated**

The monolithic `libvirt` daemon, `libvirtd`, has been deprecated in RHEL 9, and will be removed in a future major release of RHEL. Note that you can still use `libvirtd` for managing virtualization on your hypervisor, but Red Hat recommends switching to the newly introduced modular `libvirt` daemons. For instructions and details, see the [RHEL 9 Configuring and Managing Virtualization](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/optimizing-virtual-machine-performance-in-rhel_configuring-and-managing-virtualization#proc_enabling-modular-libvirt-daemons_assembly_optimizing-libvirt-daemons) document.

(JIRA:RHELPLAN-113995)

**The virtual floppy driver has become deprecated**

The `isa-fdc` driver, which controls virtual floppy disk devices, is now deprecated, and will become unsupported in a future release of RHEL. Therefore, to ensure forward compatibility with migrated virtual machines (VMs), Red Hat discourages using floppy disk devices in VMs hosted on RHEL 9.

([BZ#1965079](https://bugzilla.redhat.com/show_bug.cgi?id=1965079))

**qcow2-v2 image format is deprecated**

With RHEL 9, the qcow2-v2 format for virtual disk images has become deprecated, and will become unsupported in a future major release of RHEL. In addition, the RHEL 9 Image Builder cannot create disk images in the qcow2-v2 format.

Instead of qcow2-v2, Red Hat strongly recommends using qcow2-v3. To convert a qcow2-v2 image to a later format version, use the `qemu-img amend` command.

([BZ#1951814](https://bugzilla.redhat.com/show_bug.cgi?id=1951814))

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

([BZ#2060839](https://bugzilla.redhat.com/show_bug.cgi?id=2060839))

## 10.13. Containers

**Running RHEL 9 containers on a RHEL 7 host is not supported**

Running RHEL 9 containers on a RHEL 7 host is not supported. It might work, but it is not guaranteed.

For more information, see [Red Hat Enterprise Linux Container Compatibility Matrix](https://access.redhat.com/support/policy/rhel-container-compatibility).

(JIRA:RHELPLAN-100087)

**SHA1 hash algorithm within Podman has been deprecated**

The SHA1 algorithm used to generate the filename of the rootless network namespace is no longer supported in Podman. Therefore, rootless containers started before updating to Podman 4.1.1 or later have to be restarted if they are joined to a network (and not just using `slirp4netns`) to ensure they can connect to containers started after the upgrade.

(BZ#2069279)

**`rhel9/pause` has been deprecated**

The `rhel9/pause` container image has been deprecated.

([BZ#2106816](https://bugzilla.redhat.com/show_bug.cgi?id=2106816))

## 10.14. Deprecated packages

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
- python3-pytz
- xorg-x11-server-Xorg

# Chapter 11. Known issues

This part describes known issues in Red Hat Enterprise Linux 9.1.

## 11.1. Installer and image creation

**The `reboot --kexec` and `inst.kexec` commands do not provide a predictable system state**

Performing a RHEL installation with the `reboot --kexec` Kickstart command or the `inst.kexec` kernel boot parameters do not provide the same predictable system state as a full reboot. As a consequence, switching to the installed system without rebooting can produce unpredictable results.

Note that the `kexec` feature is deprecated and will be removed in a future release of Red Hat Enterprise Linux.

(BZ#1697896)

**`Local Media` installation source is not detected when booting the installation from a USB that is created using a third party tool**

When booting the RHEL installation from a USB that is created using a third party tool, the installer fails to detect the `Local Media` installation source (only *Red Hat CDN* is detected).

This issue occurs because the default boot option `int.stage2=` attempts to search for `iso9660` image format. However, a third party tool might create an ISO image with a different format.

As a workaround, use either of the following solution:

- When booting the installation, click the `Tab` key to edit the kernel command line, and change the boot option `inst.stage2=` to `inst.repo=`.
- To create a bootable USB device on Windows, use Fedora Media Writer.
- When using a third party tool like Rufus to create a bootable USB device, first regenerate the RHEL ISO image on a Linux system, and then use the third party tool to create a bootable USB device.

For more information on the steps involved in performing any of the specified workaround, see, [Installation media is not auto detected during the installation of RHEL 8.3](https://access.redhat.com/solutions/5751521).

(BZ#1877697)

**The `auth` and `authconfig` Kickstart commands require the AppStream repository**

The `authselect-compat` package is required by the `auth` and `authconfig` Kickstart commands during installation. Without this package, the installation fails if `auth` or `authconfig` are used. However, by design, the `authselect-compat` package is only available in the AppStream repository.

To work around this problem, verify that the BaseOS and AppStream repositories are available to the installer or use the `authselect` Kickstart command during installation.

(BZ#1640697)

**Driver disk menu fails to display user inputs on the console**

When you start RHEL installation using the `inst.dd` option on the Kernel command line with a driver disk, the console fails to display the user input. Consequently, it appears that the application does not respond to the user input and freezes, but displays the output which is confusing for users. However, this behavior does not affect the functionality, and user input gets registered after pressing `Enter`.

As a workaround, to see the expected results, ignore the absence of user inputs in the console and press `Enter` when you finish adding inputs.

(BZ#2109231)

**Unexpected SELinux policies on systems where Anaconda is running as an application**

When Anaconda is running as an application on an already installed system (for example to perform another installation to an image file using the `–image` anaconda option), the system is not prohibited to modify the SELinux types and attributes during installation. As a consequence, certain elements of SELinux policy might change on the system where Anaconda is running. To work around this problem, do not run Anaconda on the production system and execute it in a temporary virtual machine. So that the SELinux policy on a production system is not modified. Running anaconda as part of the system installation process such as installing from `boot.iso` or `dvd.iso` is not affected by this issue.

([BZ#2050140](https://bugzilla.redhat.com/show_bug.cgi?id=2050140))

**The USB CD-ROM drive is not available as an installation source in Anaconda**

Installation fails when the USB CD-ROM drive is the source for it and the Kickstart `ignoredisk --only-use=` command is specified. In this case, Anaconda cannot find and use this source disk.

To work around this problem, use the `harddrive --partition=sdX --dir=/` command to install from USB CD-ROM drive. As a result, the installation does not fail.

([BZ#1914955](https://bugzilla.redhat.com/show_bug.cgi?id=1914955))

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

([BZ#1929105](https://bugzilla.redhat.com/show_bug.cgi?id=1929105))

**Anaconda fails to verify existence of an administrator user account**

While installing RHEL using a graphical user interface, Anaconda fails to verify if the administrator account has been created. As a consequence, users might install a system without any administrator user account.

To work around this problem, ensure you configure an administrator user account or the root password is set and the root account is unlocked. As a result, users can perform administrative tasks on the installed system.

([BZ#2047713](https://bugzilla.redhat.com/show_bug.cgi?id=2047713))

**New XFS features prevent booting of PowerNV IBM POWER systems with firmware older than version 5.10**

PowerNV IBM POWER systems use a Linux kernel for firmware, and use Petitboot as a replacement for GRUB. This results in the firmware kernel mounting `/boot` and Petitboot reading the GRUB config and booting RHEL.

The RHEL 9 kernel introduces `bigtime=1` and `inobtcount=1` features to the XFS filesystem, which kernels with firmware older than version 5.10 do not understand.

To work around this problem, you can use another filesystem for `/boot`, for example ext4.

(BZ#1997832)

**Cannot install RHEL when PReP is not 4 or 8 MiB in size**

The RHEL installer cannot install the boot loader if the PowerPC Reference Platform (PReP) partition is of a different size than 4 MiB or 8 MiB on a disk that uses 4 kiB sectors. As a consequence, you cannot install RHEL on the disk.

To work around the problem, make sure that the PReP partition is exactly 4 MiB or 8 MiB in size, and that the size is not rounded to another value. As a result, the installer can now install RHEL on the disk.

(BZ#2026579)

**The installer displays an incorrect total disk space while custom partitioning with multipath devices**

The installer does not filter out individual paths of multipath devices while custom partitioning. This causes the installer to display individual paths to multipath devices and users can select individual paths to multipath devices for the created partitions. As a consequence, an incorrect sum of the total disk space is displayed. It is computed by adding the size of each individual path to the total disk space.

As a workaround, use only the multipath devices and not individual paths while custom partitioning, and ignore the incorrectly computed total disk space.

([BZ#2052938](https://bugzilla.redhat.com/show_bug.cgi?id=2052938))

**Installation fails with NVMe over Fibre Channel devices**

When installing RHEL, the installer shows and allows selecting Non-volatile Memory Express (NVMe) over Fibre Channel devices. Use of such devices during the installation process is not supported. As a result, the installation process might fail or the installed system might fail to boot correctly.

To work around this problem, do not use NVMe over Fibre Channel devices during interactive installation (text or graphical mode). When running a Kickstart installation, configure the system to ignore NVMe over Fibre Channel devices by using the `ignoredisk --drives=<IGNORE_DISKS>` Kickstart command, replacing `<IGNORE_DISKS>` with the NVMe over Fibre Channel devices. Alternatively, you can define the disks Kickstart uses during installation with `ignoredisk --only-use=<ONLY_USE_DISKS>`, replacing `<ONLY_USE_DISKS>` with supported devices.

Note

Installation fails for NVMe over Fibre Channel devices only. Locally attached NVMe devices work correctly.

For detailed information on the `ignoredisk` Kickstart command, see [Kickstart commands for handling storage](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/performing_an_advanced_rhel_9_installation/kickstart-commands-and-options-reference_installing-rhel-as-an-experienced-user#ignoredisk_kickstart-commands-for-handling-storage) in the Performing an advanced RHEL 9 installation guide.

([BZ#2107346](https://bugzilla.redhat.com/show_bug.cgi?id=2107346))

**RHEL for Edge installer image fails to create mount points when installing an rpm-ostree payload**

When deploying `rpm-ostree` payloads, used for example in a RHEL for Edge installer image, the installer does not properly create some mount points for custom partitions. As a consequence, the installation is aborted with the following error:

```
The command 'mount --bind /mnt/sysimage/data /mnt/sysroot/data' exited with the code 32.
```

To work around this issue:

- Use an automatic partitioning scheme and do not add any mount points manually.
- Manually assign mount points only inside `/var` directory. For example, `/var/*my-mount-point*`), and the following standard directories: `/`, `/boot`, `/var`.

As a result, the installation process finishes successfully.

([BZ#2125542](https://bugzilla.redhat.com/show_bug.cgi?id=2125542))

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

(BZ#2115783)

## 11.2. Subscription management

**The `subscription-manager` utility retains nonessential text in the terminal after completing a command**

Starting with RHEL 9.1, the `subscription-manager` utility displays progress information while processing an operation. For some languages (typically non-Latin), progress messages might not be cleared after the operation finishes. As a result, you might see parts of old progress messages in the terminal.

Note that this is not a functional failure for `subscription-manager`.

To work around this problem, perform either of the following steps:

- Include the `--no-progress-messages` option when running `subscription-manager`commands in the terminal
-

Configure `subscription-manager` to operate without displaying progress messages by entering the following command:

```
# subscription-manager config --rhsm.progress_messages=0
```

(BZ#2136694)

## 11.3. Software management

**The Installation process sometimes becomes unresponsive**

When you install RHEL, the installation process sometimes becomes unresponsive. The `/tmp/packaging.log` file displays the following message at the end:

```
10:20:56,416 DDEBUG dnf: RPM transaction over.
```

To workaround this problem, restart the installation process.

([BZ#2073510](https://bugzilla.redhat.com/show_bug.cgi?id=2073510))

**A security DNF upgrade fails for packages that change their architecture through the upgrade**

The patch for [BZ#2108969](https://bugzilla.redhat.com/show_bug.cgi?id=2108969), released with the [RHBA-2022:8295](https://access.redhat.com/errata/RHBA-2022:8295) advisory, introduced the following regression: The DNF upgrade using security filters fails for packages that change their architecture from or to `noarch` through the upgrade. Consequently, it can leave the system in a vulnerable state.

To work around this problem, perform the regular upgrade without security filters.

(BZ#2108969)

## 11.4. Shells and command-line tools

**Renaming network interfaces using `ifcfg` files fails**

On RHEL 9, the `initscripts` package is not installed by default. Consequently, renaming network interfaces using `ifcfg` files fails. To solve this problem, Red Hat recommends that you use `udev` rules or link files to rename interfaces. For further details, see [Consistent network interface device naming](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_networking/consistent-network-interface-device-naming_configuring-and-managing-networking) and the `systemd.link(5)` man page.

If you cannot use one of the recommended solutions, install the `initscripts` package.

(BZ#2018112)

**The `chkconfig` package is not installed by default in RHEL 9**

The `chkconfig` package, which updates and queries runlevel information for system services, is not installed by default in RHEL 9.

To manage services, use the `systemctl` commands or install the `chkconfig` package manually.

For more information about `systemd`, see [Managing systemd](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/managing-systemd_configuring-basic-system-settings). For instructions on how to use the `systemctl` utility, see [Managing system services with systemctl](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/managing-systemd_configuring-basic-system-settings#managing-system-services-with-systemctl_managing-systemd).

(BZ#2053598)

## 11.5. Infrastructure services

**Both `bind` and `unbound` disable validation of SHA-1-based signatures**

The `bind` and `unbound` components disable validation support of all RSA/SHA1 (algorithm number 5) and RSASHA1-NSEC3-SHA1 (algorithm number 7) signatures, and the SHA-1 usage for signatures is restricted in the DEFAULT system-wide cryptographic policy.

As a result, certain DNSSEC records signed with the SHA-1, RSA/SHA1, and RSASHA1-NSEC3-SHA1 digest algorithms fail to verify in Red Hat Enterprise Linux 9 and the affected domain names become vulnerable.

To work around this problem, upgrade to a different signature algorithm, such as RSA/SHA-256 or elliptic curve keys.

For more information and a list of top-level domains that are affected and vulnerable, see the [DNSSEC records signed with RSASHA1 fail to verify](https://access.redhat.com/solutions/6955455/) solution.

([BZ#2070495](https://bugzilla.redhat.com/show_bug.cgi?id=2070495))

**`named` fails to start if the same writable zone file is used in multiple zones**

BIND does not allow the same writable zone file in multiple zones. Consequently, if a configuration includes multiple zones which share a path to a file that can be modified by the `named` service, `named` fails to start. To work around this problem, use the `in-view` clause to share one zone between multiple views and make sure to use different paths for different zones. For example, include the view names in the path.

Note that writable zone files are typically used in zones with allowed dynamic updates, slave zones, or zones maintained by DNSSEC.

([BZ#1984982](https://bugzilla.redhat.com/show_bug.cgi?id=1984982))

**Setting the console `keymap` requires the `libxkbcommon` library on your minimal install**

In RHEL 9, certain `systemd` library dependencies have been converted from dynamic linking to dynamic loading, so that your system opens and uses the libraries at runtime when they are available. With this change, a functionality that depends on such libraries is not available unless you install the necessary library. This also affects setting the keyboard layout on systems with a minimal install. As a result, the `localectl --no-convert set-x11-keymap gb` command fails.

To work around this problem, install the `libxkbcommon` library:

```
# dnf install libxkbcommon
```

([BZ#2214130](https://bugzilla.redhat.com/show_bug.cgi?id=2214130))

## 11.6. Security

**`OpenSSL` does not detect if a PKCS #11 token supports the creation of raw RSA or RSA-PSS signatures**

The TLS 1.3 protocol requires support for RSA-PSS signatures. If a PKCS #11 token does not support raw RSA or RSA-PSS signatures, server applications that use the `OpenSSL` library fail to work with an `RSA` key if the key is held by the `PKCS #11` token. As a result, TLS communication fails in the described scenario.

To work around this problem, configure servers and clients to use TLS version 1.2 as the highest TLS protocol version available.

(BZ#1681178)

**`OpenSSL` incorrectly handles PKCS #11 tokens that does not support raw RSA or RSA-PSS signatures**

The `OpenSSL` library does not detect key-related capabilities of PKCS #11 tokens. Consequently, establishing a TLS connection fails when a signature is created with a token that does not support raw RSA or RSA-PSS signatures.

To work around the problem, add the following lines after the `.include` line at the end of the `crypto_policy` section in the `/etc/pki/tls/openssl.cnf` file:

```
SignatureAlgorithms = RSA+SHA256:RSA+SHA512:RSA+SHA384:ECDSA+SHA256:ECDSA+SHA512:ECDSA+SHA384
MaxProtocol = TLSv1.2
```

As a result, a TLS connection can be established in the described scenario.

(BZ#1685470)

**`scp` empties files copied to themselves when a specific syntax is used**

The `scp` utility changed from the Secure copy protocol (SCP) to the more secure SSH file transfer protocol (SFTP). Consequently, copying a file from a location to the same location erases the file content. The problem affects the following syntax:

`scp localhost:/myfile localhost:/myfile`

To work around this problem, do not copy files to a destination that is the same as the source location using this syntax.

The problem has been fixed for the following syntaxes:

- `scp /myfile localhost:/myfile`
- `scp localhost:~/myfile ~/myfile`

([BZ#2056884](https://bugzilla.redhat.com/show_bug.cgi?id=2056884))

**PSK ciphersuites do not work with the `FUTURE` crypto policy**

Pre-shared key (PSK) ciphersuites are not recognized as performing perfect forward secrecy (PFS) key exchange methods. As a consequence, the `ECDHE-PSK` and `DHE-PSK` ciphersuites do not work with OpenSSL configured to `SECLEVEL=3`, for example with the `FUTURE` crypto policy. As a workaround, you can set a less restrictive crypto policy or set a lower security level (`SECLEVEL`) for applications that use PSK ciphersuites.

([BZ#2060044](https://bugzilla.redhat.com/show_bug.cgi?id=2060044))

**GnuPG incorrectly allows using SHA-1 signatures even if disallowed by `crypto-policies`**

The GNU Privacy Guard (GnuPG) cryptographic software can create and verify signatures that use the SHA-1 algorithm regardless of the settings defined by the system-wide cryptographic policies. Consequently, you can use SHA-1 for cryptographic purposes in the `DEFAULT` cryptographic policy, which is not consistent with the system-wide deprecation of this insecure algorithm for signatures.

To work around this problem, do not use GnuPG options that involve SHA-1. As a result, you will prevent GnuPG from lowering the default system security by using the non-secure SHA-1 signatures.

([BZ#2070722](https://bugzilla.redhat.com/show_bug.cgi?id=2070722))

**`gpg-agent` does not work as an SSH agent in FIPS mode**

The `gpg-agent` tool creates MD5 fingerprints when adding keys to the `ssh-agent` program even though FIPS mode disables the MD5 digest. Consequently, the `ssh-add` utility fails to add the keys to the authentication agent.

To work around the problem, create the `~/.gnupg/sshcontrol` file without using the `gpg-agent --daemon --enable-ssh-support` command. For example, you can paste the output of the `gpg --list-keys` command in the `<FINGERPRINT> 0` format to `~/.gnupg/sshcontrol`. As a result, `gpg-agent` works as an SSH authentication agent.

([BZ#2073567](https://bugzilla.redhat.com/show_bug.cgi?id=2073567))

**Default SELinux policy allows unconfined executables to make their stack executable**

The default state of the `selinuxuser_execstack` boolean in the SELinux policy is on, which means that unconfined executables can make their stack executable. Executables should not use this option, and it might indicate poorly coded executables or a possible attack. However, due to compatibility with other tools, packages, and third-party products, Red Hat cannot change the value of the boolean in the default policy. If your scenario does not depend on such compatibility aspects, you can turn the boolean off in your local policy by entering the command `setsebool -P selinuxuser_execstack off`.

([BZ#2064274](https://bugzilla.redhat.com/show_bug.cgi?id=2064274))

**Remediating service-related rules during kickstart installations might fail**

During a kickstart installation, the OpenSCAP utility sometimes incorrectly shows that a service `enable` or `disable` state remediation is not needed. Consequently, OpenSCAP might set the services on the installed system to a non-compliant state. As a workaround, you can scan and remediate the system after the kickstart installation. This will fix the service-related issues.

([BZ#1834716](https://bugzilla.redhat.com/show_bug.cgi?id=1834716))

**Remediation of SCAP Audit rules fails incorrectly**

Bash remediation of some SCAP rules related to Audit configuration does not add the Audit key when remediating. This applies to the following rules:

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

In consequence, if the relevant Audit rule already exists but does not fully conform to the OVAL check, the remediation fixes the functional part of the Audit rule, that is, the path and access bits, but does not add the Audit key. Therefore, the resulting Audit rule works correctly, but the SCAP rule incorrectly reports FAIL. To work around this problem, add the correct keys to the Audit rules manually.

([BZ#2120978](https://bugzilla.redhat.com/show_bug.cgi?id=2120978))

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

([BZ#2038978](https://bugzilla.redhat.com/show_bug.cgi?id=2038978))

**Keylime might fail attestation of systems that access multiple IMA-measured files**

If a system that runs the Keylime agent accesses multiple files measured by the Integrity Measurement Architecture (IMA) in quick succession, the Keylime verifier might incorrectly process the IMA log additions. As a consequence, the running hash does not match the correct Platform Configuration Register (PCR) state, and the system fails attestation. There is currently no workaround.

([BZ#2138167](https://bugzilla.redhat.com/show_bug.cgi?id=2138167))

**Keylime measured boot policy generation script might cause a segmentation fault and core dump**

The `create_mb_refstate` script, which generates policies for measure boot attestation in Keylime, might incorrectly calculate the data length in the `DevicePath` field instead of using the value of the `LengthOfDevicePath` field when handling the output of the `tpm2_eventlog` tool depending on the input provided. As a consequence, the script tries to access invalid memory using the incorrectly calculated length, which results in a segmentation fault and core dump. The main functionality of Keylime is not affected by this problem, but you might be unable to generate a measured boot policy.

To work around this problem, do not use a measured boot policy or write the policy file manually from the data obtained using the `tpm2_eventlog` tool from the `tpm2-tools` package.

([BZ#2140670](https://bugzilla.redhat.com/show_bug.cgi?id=2140670))

**Some TPM certificates cause Keylime registrar to crash**

The `require_ek_cert` configuration option in `tenant.conf`, which should be enabled in production deployments, determines whether the Keylime tenant requires an endorsement key (EK) certificate from the Trusted Platform Module (TPM). When performing the initial identity quote with `require_ek_cert` enabled, Kelime attempts to verify whether the TPM device on the agent is genuine by comparing the EK certificate against the trusted certificates present in the Keylime TPM certificate store. However, some certificates in the store are malformed x509 certificates and cause the Keylime registrar to crash. There is currently no simple workaround to this problem, except for setting `require_ek_cert` to `false`, and defining a custom script in the `ek_check_script` option that will perform EK validation.

([BZ#2142009](https://bugzilla.redhat.com/show_bug.cgi?id=2142009))

## 11.7. Networking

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

([BZ#2151040](https://bugzilla.redhat.com/show_bug.cgi?id=2151040))

**Failure to update the session key causes the connection to break**

Kernel Transport Layer Security (kTLS) protocol does not support updating the session key, which is used by the symmetric cipher. Consequently, the user cannot update the key, which causes a connection break. To work around this problem, disable kTLS. As a result, with the workaround, it is possible to successfully update the session key.

(BZ#2013650)

**The `initscripts` package is not installed by default**

By default, the `initscripts` package is not installed. As a consequence, the `ifup` and `ifdown` utilities are not available. As an alternative, use the `nmcli connection up` and `nmcli connection down` commands to enable and disable connections. If the suggested alternative does not work for you, report the problem and install the `NetworkManager-initscripts-updown` package, which provides a NetworkManager solution for the `ifup` and `ifdown` utilities.

([BZ#2082303](https://bugzilla.redhat.com/show_bug.cgi?id=2082303))

## 11.8. Kernel

**The `mlx5` driver fails while using Mellanox `ConnectX-5` adapter**

In Ethernet switch device driver model (`switchdev`) mode, `mlx5` driver fails when configured with device managed flow steering (DMFS) parameter and `ConnectX-5` adapter supported hardware. As a consequence, you can see the following error message:

```
BUG: Bad page cache in process umount pfn:142b4b
```

To workaround this problem, you need to use the software managed flow steering (SMFS) parameter instead of DMFS.

(BZ#2180665)

**FADump enabled with Secure Boot might lead to GRUB Out of Memory (OOM)**

In the Secure Boot environment, GRUB and PowerVM together allocate a 512 MB memory region, known as the Real Mode Area (RMA), for boot memory. The region is divided among the boot components and, if any component exceeds its allocation, out-of-memory failures occur.

Generally, the default installed `initramfs` file system and the `vmlinux` symbol table are within the limits to avoid such failures. However, if Firmware Assisted Dump (FADump) is enabled in the system, the default `initramfs` size can increase and exceed 95 MB. As a consequence, every system reboot leads to a GRUB OOM state.

To avoid this issue, do not use Secure Boot and FADump together. For more information and methods on how to work around this issue, see [https://www.ibm.com/support/pages/node/6846531](https://www.ibm.com/support/pages/node/6846531).

(BZ#2149172)

**`weak-modules` from `kmod` fails to work with module inter-dependencies**

The `weak-modules` script provided by the `kmod` package determines which modules are kABI-compatible with installed kernels. However, while checking modules' kernel compatibility, `weak-modules` processes modules symbol dependencies from higher to lower release of the kernel for which they were built. As a consequence, modules with inter-dependencies built against different kernel releases might be interpreted as non-compatible, and therefore the `weak-modules` script fails to work in this scenario.

To work around the problem, build or put the extra modules against the latest stock kernel before you install the new kernel.

(BZ#2103605)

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

([BZ#2064708](https://bugzilla.redhat.com/show_bug.cgi?id=2064708))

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

(BZ#2017401)

**Allocating crash kernel memory fails at boot time**

On certain Ampere Altra systems, allocating the crash kernel memory for `kdump` usage fails during boot when the available memory is below 1 GB. Consequently, the `kdumpctl` command fails to start the `kdump` service.

To workaround this problem, do one of the following:

- Decrease the value of the `crashkernel` parameter by a minimum of 240 MB to fit the size requirement, for example `crashkernel=240M`.
- Use the `crashkernel=x,high` option to reserve crash kernel memory above 4 GB for `kdump`.

As a result, the crash kernel memory allocation for `kdump` does not fail on Ampere Altra systems.

([BZ#2065013](https://bugzilla.redhat.com/show_bug.cgi?id=2065013))

**The `Delay Accounting` functionality does not display the `SWAPIN` and `IO%` statistics columns by default**

The `Delayed Accounting` functionality, unlike early versions, is disabled by default. Consequently, the `iotop` application does not show the `SWAPIN` and `IO%` statistics columns and displays the following warning:

```
CONFIG_TASK_DELAY_ACCT not enabled in kernel, cannot determine SWAPIN and IO%
```

The `Delay Accounting` functionality, using the `taskstats` interface, provides the delay statistics for all tasks or threads that belong to a thread group. Delays in task execution occur when they wait for a kernel resource to become available, for example, a task waiting for a free CPU to run on. The statistics help in setting a task’s CPU priority, I/O priority, and `rss` limit values appropriately.

As a workaround, you can enable the `delayacct` boot option either at runtime or boot.

-

To enable `delayacct` at runtime, enter:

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

Edit the GRUB 2 configuration file to override the default parameters:

1. Append the `delayacct` option to the `/etc/default/grub` file’s `GRUB _CMDLINE_LINUX` entry.
2.

Run the `grub2-mkconfig` utility to regenerate the boot configuration:

```
# grub2-mkconfig -o /boot/grub2/grub.cfg
```

For more information, see [How do I permanently modify the kernel command line?](https://access.redhat.com/solutions/1136173).

3. Reboot the system for changes to take effect.

As a result, the `iotop` application displays the `SWAPIN` and `IO%` statistics columns.

(BZ#2132480)

**kTLS does not support offloading of TLS 1.3 to NICs**

Kernel Transport Layer Security (kTLS) does not support offloading of TLS 1.3 to NICs. Consequently, software encryption is used with TLS 1.3 even when the NICs support TLS offload. To work around this problem, disable TLS 1.3 if offload is required. As a result, you can offload only TLS 1.2. When TLS 1.3 is in use, there is lower performance, since TLS 1.3 cannot be offloaded.

(BZ#2000616)

**The `iwl7260-firmware` breaks Wi-Fi on Intel Wi-Fi 6 AX200, AX210, and Lenovo ThinkPad P1 Gen 4**

After updating the `iwl7260-firmware` or `iwl7260-wifi` driver to the version provided by RHEL 8.7 and/or RHEL 9.1 (and later), the hardware gets into an incorrect internal state. reports its state incorrectly. Consequently, Intel Wifi 6 cards may not work and display the error message:

```
kernel: iwlwifi 0000:09:00.0: Failed to start RT ucode: -110
kernel: iwlwifi 0000:09:00.0: WRT: Collecting data: ini trigger 13 fired (delay=0ms)
kernel: iwlwifi 0000:09:00.0: Failed to run INIT ucode: -110
```

An unconfirmed work around is to power off the system and back on again. Do not reboot.

(BZ#2129288)

**`dkms` provides an incorrect warning on program failure with correctly compiled drivers on 64-bit ARM CPUs**

The Dynamic Kernel Module Support (`dkms`) utility does not recognize that the kernel headers for 64-bit ARM CPUs work for both the kernels with 4 kilobytes and 64 kilobytes page sizes. As a result, when the kernel update is performed and the `kernel-64k-devel` package is not installed, `dkms` provides an incorrect warning on why the program failed on correctly compiled drivers. To work around this problem, install the `kernel-headers` package, which contains header files for both types of ARM CPU architectures and is not specific to `dkms` and its requirements.

(JIRA:RHEL-25967)

## 11.9. Boot loader

**The behavior of `grubby` diverges from its documentation**

When you add a new kernel using the `grubby` tool and do not specify any arguments, `grubby` passes the default arguments to the new entry. This behavior occurs even without passing the `--copy-default` argument. Using `--args` and `--copy-default` options ensures those arguments are appended to the default arguments as stated in the `grubby` documentation.

However, when you add additional arguments, such as `$tuned_params`, the `grubby` tool does not pass these arguments unless the `--copy-default` option is invoked.

In this situation, two workarounds are available:

-

Either set the `root=` argument and leave `--args` empty:

```
# grubby --add-kernel /boot/my_kernel --initrd /boot/my_initrd --args "root=/dev/mapper/rhel-root" --title "entry_with_root_set"
```

-

Or set the `root=` argument and the specified arguments, but not the default ones:

```
# grubby --add-kernel /boot/my_kernel --initrd /boot/my_initrd --args "root=/dev/mapper/rhel-root some_args and_some_more" --title "entry_with_root_set_and_other_args_too"
```

([BZ#2127453](https://bugzilla.redhat.com/show_bug.cgi?id=2127453))

## 11.10. File systems and storage

**RHEL instances on Azure fail to boot if provisioned by `cloud-init` and configured with an NFSv3 mount entry**

Currently, booting a RHEL virtual machine (VM) on the Microsoft Azure cloud platform fails if the VM was provisioned by the `cloud-init` tool and the guest operating system of the VM has an NFSv3 mount entry in the `/etc/fstab` file.

(BZ#2081114)

**Anaconda fails to login iSCSI server using the `no authentication` method after unsuccessful CHAP authentication attempt**

When you add iSCSI discs using CHAP authentication and the login attempt fails due to incorrect credentials, a relogin attempt to the discs with the `no authentication` method fails. To workaround this problem, close the current session and login using the `no authentication` method.

(BZ#1983602)

**Device Mapper Multipath is not supported with NVMe/TCP**

Using Device Mapper Multipath with the `nvme-tcp` driver can result in the Call Trace warnings and system instability. To work around this problem, NVMe/TCP users must enable native NVMe multipathing and not use the `device-mapper-multipath` tools with NVMe.

By default, Native NVMe multipathing is enabled in RHEL 9. For more information, see [Enabling multipathing on NVMe devices](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/managing_storage_devices/index#native-nvme-multipathing-and-dm-multipath_enabling-multipathing-on-nvme-devices).

(BZ#2033080)

**The `blk-availability` systemd service deactivates complex device stacks**

In `systemd`, the default block deactivation code does not always handle complex stacks of virtual block devices correctly. In some configurations, virtual devices might not be removed during the shutdown, which causes error messages to be logged. To work around this problem, deactivate complex block device stacks by executing the following command:

```
# systemctl enable --now blk-availability.service
```

As a result, complex virtual device stacks are correctly deactivated during shutdown and do not produce error messages.

(BZ#2011699)

**`supported_speeds sysfs` attribute reports incorrect speed values**

Previously, due to an incorrect definition in the `qla2xxx` driver, the `supported_speeds sysfs` attribute for the HBA reported 20 Gb/s speed instead of the expected 64 Gb/s speed. Consequently, if the HBA supported 64 Gb/s link speed, the `sysfs supported_speeds` value was incorrect, which affected the reported speed value.

But now the `supported_speeds` sysfs attribute for the HBA returns a 100 Gb/s speed instead of the intended 64 Gb/s, and 50 Gb/s speed instead of the intended 128 Gb/s speed. This only affects the reported speed value, and the actual link rates used on the Fibre connection are correct.

(BZ#2069758)

## 11.11. Dynamic programming languages, web and database servers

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

([BZ#1991500](https://bugzilla.redhat.com/show_bug.cgi?id=1991500))

## 11.12. Compilers and development tools

**Certain symbol-based probes do not work in `SystemTap` on the 64-bit ARM architecture**

Kernel configuration disables certain functionality needed for `SystemTap`. Consequently, some symbol-based probes do not work on the 64-bit ARM architecture. As a result, affected `SystemTap` scripts may not run or may not collect hits on desired probe points.

Note that this bug has been fixed for the remaining architectures with the release of the [RHBA-2022:5259](https://access.redhat.com/errata/RHBA-2022:5259) advisory.

(BZ#2083727)

## 11.13. Identity Management

**MIT Kerberos does not support ECC certificates for PKINIT**

MIT Kerberos does not implement the RFC5349 request for comments document, which describes the design of elliptic-curve cryptography (ECC) support in Public Key Cryptography for initial authentication (PKINIT). Consequently, the MIT `krb5-pkinit` package, used by RHEL, does not support ECC certificates. For more information, see [Elliptic Curve Cryptography (ECC) Support for Public Key Cryptography for Initial Authentication in Kerberos (PKINIT)](https://www.rfc-editor.org/rfc/rfc5349.html).

([BZ#2106043](https://bugzilla.redhat.com/show_bug.cgi?id=2106043))

**The DEFAULT:SHA1 sub-policy has to be set on RHEL 9 clients for PKINIT to work against AD KDCs**

The SHA-1 digest algorithm has been deprecated in RHEL 9, and CMS messages for Public Key Cryptography for initial authentication (PKINIT) are now signed with the stronger SHA-256 algorithm.

However, the Active Directory (AD) Kerberos Distribution Center (KDC) still uses the SHA-1 digest algorithm to sign CMS messages. As a result, RHEL 9 Kerberos clients fail to authenticate users by using PKINIT against an AD KDC.

To work around the problem, enable support for the SHA-1 algorithm on your RHEL 9 systems with the following command:

```
# update-crypto-policies --set DEFAULT:SHA1
```

([BZ#2060798](https://bugzilla.redhat.com/show_bug.cgi?id=2060798))

**The PKINIT authentication of a user fails if a RHEL 9 Kerberos agent communicates with a non-RHEL-9 and non-AD Kerberos agent**

If a RHEL 9 Kerberos agent, either a client or Kerberos Distribution Center (KDC), interacts with a non-RHEL-9 Kerberos agent that is not an Active Directory (AD) agent, the PKINIT authentication of the user fails. To work around the problem, perform one of the following actions:

-

Set the RHEL 9 agent’s crypto-policy to `DEFAULT:SHA1` to allow the verification of SHA-1 signatures:

```
# update-crypto-polices --set DEFAULT:SHA1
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

See also The DEFAULT:SHA1 sub-policy has to be set on RHEL 9 clients for PKINIT to work against AD KDCs.

([BZ#2077450](https://bugzilla.redhat.com/show_bug.cgi?id=2077450))

**FIPS support for AD trust requires the AD-SUPPORT crypto sub-policy**

Active Directory (AD) uses AES SHA-1 HMAC encryption types, which are not allowed in FIPS mode on RHEL 9 by default. If you want to use RHEL 9 IdM hosts with an AD trust, enable support for AES SHA-1 HMAC encryption types before installing IdM software.

Since FIPS compliance is a process that involves both technical and organizational agreements, consult your FIPS auditor before enabling the `AD-SUPPORT` sub-policy to allow technical measures to support AES SHA-1 HMAC encryption types, and then install RHEL IdM:

```
# update-crypto-policies --set FIPS:AD-SUPPORT
```

([BZ#2057471](https://bugzilla.redhat.com/show_bug.cgi?id=2057471))

**Heimdal client fails to authenticate a user using PKINIT against RHEL 9 KDC**

By default, a Heimdal Kerberos client initiates the PKINIT authentication of an IdM user by using Modular Exponential (MODP) Diffie-Hellman Group 2 for Internet Key Exchange (IKE). However, the MIT Kerberos Distribution Center (KDC) on RHEL 9 only supports MODP Group 14 and 16.

Consequently, the pre-autentication request fails with the `krb5_get_init_creds: PREAUTH_FAILED` error on the Heimdal client and `Key parameters not accepted` on the RHEL MIT KDC.

To work around this problem, ensure that the Heimdal client uses MODP Group 14. Set the `pkinit_dh_min_bits` parameter in the `libdefaults` section of the client configuration file to 1759:

```
[libdefaults]
pkinit_dh_min_bits = 1759
```

As a result, the Heimdal client completes the PKINIT pre-authentication against the RHEL MIT KDC.

([BZ#2106296](https://bugzilla.redhat.com/show_bug.cgi?id=2106296))

**IdM in FIPS mode does not support using the NTLMSSP protocol to establish a two-way cross-forest trust**

Establishing a two-way cross-forest trust between Active Directory (AD) and Identity Management (IdM) with FIPS mode enabled fails because the New Technology LAN Manager Security Support Provider (NTLMSSP) authentication is not FIPS-compliant. IdM in FIPS mode does not accept the RC4 NTLM hash that the AD domain controller uses when attempting to authenticate.

([BZ#2124243](https://bugzilla.redhat.com/show_bug.cgi?id=2124243))

**IdM to AD cross-realm TGS requests fail**

The Privilege Attribute Certificate (PAC) information in IdM Kerberos tickets is now signed with AES SHA-2 HMAC encryption, which is not supported by Active Directory (AD).

Consequently, IdM to AD cross-realm TGS requests, that is, two-way trust setups, are failing with the following error:

```
"Generic error (see e-text) while getting credentials for <service principal>"
```

([BZ#2060421](https://bugzilla.redhat.com/show_bug.cgi?id=2060421))

**IdM Vault encryption and decryption fails in FIPS mode**

The OpenSSL RSA-PKCS1v15 padding encryption is blocked if FIPS mode is enabled. Consequently, Identity Management (IdM) Vaults fail to work correctly as IdM is currently using the PKCS1v15 padding for wrapping the session key with the transport certificate.

([BZ#2089907](https://bugzilla.redhat.com/show_bug.cgi?id=2089907))

**Migrated IdM users might be unable to log in due to mismatching domain SIDs**

If you have used the `ipa migrate-ds` script to migrate users from one IdM deployment to another, those users might have problems using IdM services because their previously existing Security Identifiers (SIDs) do not have the domain SID of the current IdM environment. For example, those users can retrieve a Kerberos ticket with the `kinit` utility, but they cannot log in. To work around this problem, see the following Knowledgebase article: [Migrated IdM users unable to log in due to mismatching domain SIDs](https://access.redhat.com/solutions/6977704).

(JIRA:RHELPLAN-109613)

**Directory Server terminates unexpectedly when started in referral mode**

Due to a bug, global referral mode does not work in Directory Server. If you start the `ns-slapd` process with the `refer` option as the `dirsrv` user, Directory Server ignores the port settings and terminates unexpectedly. Trying to run the process as the `root` user changes SELinux labels and prevents the service from starting in future in normal mode. There are no workarounds available.

([BZ#2053204](https://bugzilla.redhat.com/show_bug.cgi?id=2053204))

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

([BZ#2063140](https://bugzilla.redhat.com/show_bug.cgi?id=2063140))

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

([BZ#2047175](https://bugzilla.redhat.com/show_bug.cgi?id=2047175))

**Potential risk when using the default value for `ldap_id_use_start_tls` option**

When using `ldap://` without TLS for identity lookups, it can pose a risk for an attack vector. Particularly a man-in-the-middle (MITM) attack which could allow an attacker to impersonate a user by altering, for example, the UID or GID of an object returned in an LDAP search.

Currently, the SSSD configuration option to enforce TLS, `ldap_id_use_start_tls`, defaults to `false`. Ensure that your setup operates in a trusted environment and decide if it is safe to use unencrypted communication for `id_provider = ldap`. Note `id_provider = ad` and `id_provider = ipa` are not affected as they use encrypted connections protected by SASL and GSSAPI.

If it is not safe to use unencrypted communication, enforce TLS by setting the `ldap_id_use_start_tls` option to `true` in the `/etc/sssd/sssd.conf` file. The default behavior is planned to be changed in a future release of RHEL.

(JIRA:RHELPLAN-155168)

## 11.14. Desktop

**Firefox add-ons are disabled after upgrading to RHEL 9**

If you upgrade from RHEL 8 to RHEL 9, all add-ons that you previously enabled in Firefox are disabled.

To work around the problem, manually reinstall or update the add-ons. As a result, the add-ons are enabled as expected.

([BZ#2013247](https://bugzilla.redhat.com/show_bug.cgi?id=2013247))

**User Creation screen is unresponsive**

When installing RHEL using a graphical user interface, the User Creation screen is unresponsive. As a consequence, creating users during installation is more difficult.

To work around this problem, use one of the following solutions to create users:

- Run the installation in VNC mode and resize the VNC window.
- Create users after completing the installation process.

([BZ#2122636](https://bugzilla.redhat.com/show_bug.cgi?id=2122636))

**VNC is not running after upgrading to RHEL 9**

After upgrading from RHEL 8 to RHEL 9, the VNC server fails to start, even if it was previously enabled.

To work around the problem, manually enable the `vncserver` service after the system upgrade:

```
# systemctl enable --now vncserver@:*port-number*
```

As a result, VNC is now enabled and starts after every system boot as expected.

([BZ#2060308](https://bugzilla.redhat.com/show_bug.cgi?id=2060308))

## 11.15. Graphics infrastructures

**Matrox G200e shows no output on a VGA display**

Your display might show no graphical output if you use the following system configuration:

- The Matrox G200e GPU
- A display connected over the VGA controller

As a consequence, you cannot use or install RHEL on this configuration.

To work around the problem, use the following procedure:

1. Boot the system to the boot loader menu.
2. Add the `module_blacklist=mgag200` option to the kernel command line.

As a result, RHEL boots and shows graphical output as expected, but the maximum resolution is limited to 1024x768 at the 16-bit color depth.

(BZ#1960467)

**X.org configuration utilities do not work under Wayland**

X.org utilities for manipulating the screen do not work in the Wayland session. Notably, the `xrandr` utility does not work under Wayland due to its different approach to handling, resolutions, rotations, and layout.

(JIRA:RHELPLAN-121049)

**NVIDIA drivers might revert to X.org**

Under certain conditions, the proprietary NVIDIA drivers disable the Wayland display protocol and revert to the X.org display server:

- If the version of the NVIDIA driver is lower than 470.
- If the system is a laptop that uses hybrid graphics.
- If you have not enabled the required NVIDIA driver options.

Additionally, Wayland is enabled but the desktop session uses X.org by default if the version of the NVIDIA driver is lower than 510.

(JIRA:RHELPLAN-119001)

**Night Light is not available on Wayland with NVIDIA**

When the proprietary NVIDIA drivers are enabled on your system, the **Night Light** feature of GNOME is not available in Wayland sessions. The NVIDIA drivers do not currently support **Night Light**.

(JIRA:RHELPLAN-119852)

## 11.16. The web console

**VNC console works incorrectly at certain resolutions**

When using the Virtual Network Computing (VNC) console under certain display resolutions, you might experience a mouse offset issue or you might see only a part of the interface. Consequently, using the VNC console might not be possible. To work around this issue, you can try expanding the size of the VNC console or use the Desktop Viewer in the Console tab to launch the remote viewer instead.

([BZ#2030836](https://bugzilla.redhat.com/show_bug.cgi?id=2030836))

## 11.17. Virtualization

**Installing a virtual machine over https or ssh in some cases fails**

Currently, the `virt-install` utility fails when attempting to install a guest operating system (OS) from an ISO source over a https or ssh connection - for example using `virt-install --cdrom https://example/path/to/image.iso`. Instead of creating a virtual machine (VM), the described operation terminates unexpectedly with an `internal error: process exited while connecting to monitor` message.

Similarly, using the RHEL 9 web console to install a guest OS fails and displays an `Unknown driver 'https'` error if you use an https or ssh URL, or the `Download OS` function.

To work around this problem, install `qemu-kvm-block-curl` and `qemu-kvm-block-ssh` on the host to enable https and ssh protocol support, respectively. Alternatively, use a different connection protocol or a different installation source.

([BZ#2014229](https://bugzilla.redhat.com/show_bug.cgi?id=2014229))

**Using NVIDIA drivers in virtual machines disables Wayland**

Currently, NVIDIA drivers are not compatible with the Wayland graphical session. As a consequence, RHEL guest operating systems that use NVIDIA drivers automatically disable Wayland and load an Xorg session instead. This primarily occurs in the following scenarios:

- When you pass through an NVIDIA GPU device to a RHEL virtual machine (VM)
- When you assign an NVIDIA vGPU mediated device to a RHEL VM

(JIRA:RHELPLAN-117234)

**The `Milan` VM CPU type is sometimes not available on AMD Milan systems**

On certain AMD Milan systems, the Enhanced REP MOVSB (`erms`) and Fast Short REP MOVSB (`fsrm`) feature flags are disabled in the BIOS by default. Consequently, the `Milan` CPU type might not be available on these systems. In addition, VM live migration between Milan hosts with different feature flag settings might fail. To work around these problems, manually turn on `erms` and `fsrm` in the BIOS of your host.

(BZ#2077767)

**Disabling AVX causes VMs to become unbootable**

On a host machine that uses a CPU with Advanced Vector Extensions (AVX) support, attempting to boot a VM with AVX explicitly disabled currently fails, and instead triggers a kernel panic in the VM.

(BZ#2005173)

**VNC is unable to connect to UEFI VMs after migration**

If you enable or disable a message queue while migrating a virtual machine (VM), the Virtual Network Computing (VNC) client will fail to connect to the VM after the migration is complete.

This problem affects only UEFI based VMs that use the Open Virtual Machine Firmware (OVMF).

(JIRA:RHELPLAN-135600)

**Failover virtio NICs are not assigned an IP address on Windows virtual machines**

Currently, when starting a Windows virtual machine (VM) with only a failover virtio NIC, the VM fails to assign an IP address to the NIC. Consequently, the NIC is unable to set up a network connection. Currently, there is no workaround.

([BZ#1969724](https://bugzilla.redhat.com/show_bug.cgi?id=1969724))

**Windows VM fails to get IP address after network interface reset**

Sometimes, Windows virtual machines fail to get an IP address after an automatic network interface reset. As a consequence, the VM fails to connect to the network. To work around this problem, disable and re-enable the network adapter driver in the Windows Device Manager.

([BZ#2084003](https://bugzilla.redhat.com/show_bug.cgi?id=2084003))

**Broadcom network adapters work incorrectly on Windows VMs after a live migration**

Currently, network adapters from the Broadcom family of devices, such as Broadcom, Qlogic, or Marvell, cannot be hot-unplugged during live migration of Windows virtual machines (VMs). As a consequence, the adapters work incorrectly after the migration is complete.

This problem affects only those adapters that are attached to Windows VMs using Single-root I/O virtualization (SR-IOV).

([BZ#2090712](https://bugzilla.redhat.com/show_bug.cgi?id=2090712), [BZ#2091528](https://bugzilla.redhat.com/show_bug.cgi?id=2091528), [BZ#2111319](https://bugzilla.redhat.com/show_bug.cgi?id=2111319))

**A `hostdev` interface with failover settings cannot be hot-plugged after being hot-unplugged**

After removing a `hostdev` network interface with failover configuration from a running virtual machine (VM), the interface currently cannot be re-attached to the same running VM.

([BZ#2052424](https://bugzilla.redhat.com/show_bug.cgi?id=2052424))

**Live post-copy migration of VMs with failover VFs fails**

Currently, attempting to post-copy migrate a running virtual machine (VM) fails if the VM uses a device with the virtual function (VF) failover capability enabled. To work around the problem, use the standard migration type, rather than post-copy migration.

([BZ#1817965](https://bugzilla.redhat.com/show_bug.cgi?id=1817965))

**Host network cannot ping VMs with VFs during live migration**

When live migrating a virtual machine (VM) with a configured virtual function (VF), such as a VMs that uses virtual SR-IOV software, the network of the VM is not visible to other devices and the VM cannot be reached by commands such as `ping`. After the migration is finished, however, the problem no longer occurs.

([BZ#1789206](https://bugzilla.redhat.com/show_bug.cgi?id=1789206))

**Using a large number of queues might cause Windows virtual machines to fail**

Windows virtual machines (VMs) might fail when the virtual Trusted Platform Module (vTPM) device is enabled and the *multi-queue virtio-net* feature is configured to use more than 250 queues.

This problem is caused by a limitation in the vTPM device. The vTPM device has a hardcoded limit on the maximum number of opened file descriptors. Since multiple file descriptors are opened for every new queue, the internal vTPM limit can be exceeded, causing the VM to fail.

To work around this problem, choose one of the following two options:

- Keep the vTPM device enabled, but use less than 250 queues.
- Disable the vTPM device to use more than 250 queues.

([BZ#2020146](https://bugzilla.redhat.com/show_bug.cgi?id=2020146))

**PCIe ATS devices do not work on Windows VMs**

When you configure a PCIe Address Translation Services (ATS) device in the XML configuration of virtual machine (VM) with a Windows guest operating system, the guest does not enable the ATS device after booting the VM. This is because Windows currently does not support ATS on `virtio` devices.

For more information, see the [Red Hat KnowledgeBase](https://access.redhat.com/solutions/7025324).

(BZ#2073872)

## 11.18. RHEL in cloud environments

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

(BZ#2059545)

**Customizing RHEL 9 guests on ESXi sometimes causes networking problems**

Currently, customizing a RHEL 9 guest operating system in the VMware ESXi hypervisor does not work correctly with NetworkManager key files. As a consequence, if the guest is using such a key file, it will have incorrect network settings, such as the IP address or the gateway.

For details and workaround instructions, see the [VMware Knowledge Base](https://kb.vmware.com/s/article/88199).

(BZ#2037657)

**Setting static IP in a RHEL virtual machine on a VMware host does not work**

Currently, when using RHEL as a guest operating system of a virtual machine (VM) on a VMware host, the DatasourceOVF function does not work correctly. As a consequence, if you use the `cloud-init` utility to set the VM’s network to static IP and then reboot the VM, the VM’s network will be changed to DHCP.

([BZ#1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862))

## 11.19. Supportability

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

(BZ#1869561)

## 11.20. Containers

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

(JIRA:RHELPLAN-96940)

# Appendix A. List of tickets by component

Bugzilla and JIRA IDs are listed in this document for reference. Bugzilla bugs that are publicly accessible include a link to the ticket.

| Component | Tickets
|

`389-ds-base`

|

[BZ#2052527](https://bugzilla.redhat.com/show_bug.cgi?id=2052527), [BZ#2057063](https://bugzilla.redhat.com/show_bug.cgi?id=2057063), [BZ#2057066](https://bugzilla.redhat.com/show_bug.cgi?id=2057066), [BZ#1872451](https://bugzilla.redhat.com/show_bug.cgi?id=1872451), [BZ#2053204](https://bugzilla.redhat.com/show_bug.cgi?id=2053204), [BZ#2063140](https://bugzilla.redhat.com/show_bug.cgi?id=2063140), [BZ#2047175](https://bugzilla.redhat.com/show_bug.cgi?id=2047175)

|

`NetworkManager`

|

BZ#2068525, [BZ#2059608](https://bugzilla.redhat.com/show_bug.cgi?id=2059608), [BZ#2030997](https://bugzilla.redhat.com/show_bug.cgi?id=2030997), [BZ#2079849](https://bugzilla.redhat.com/show_bug.cgi?id=2079849), [BZ#2097293](https://bugzilla.redhat.com/show_bug.cgi?id=2097293), [BZ#2029636](https://bugzilla.redhat.com/show_bug.cgi?id=2029636), BZ#1894877, [BZ#2151040](https://bugzilla.redhat.com/show_bug.cgi?id=2151040)

|

`anaconda`

|

BZ#2059414, [BZ#2053710](https://bugzilla.redhat.com/show_bug.cgi?id=2053710), BZ#2082132, [BZ#2050140](https://bugzilla.redhat.com/show_bug.cgi?id=2050140), BZ#1877697, [BZ#1914955](https://bugzilla.redhat.com/show_bug.cgi?id=1914955), [BZ#1929105](https://bugzilla.redhat.com/show_bug.cgi?id=1929105), BZ#1997832, [BZ#2052938](https://bugzilla.redhat.com/show_bug.cgi?id=2052938), [BZ#2107346](https://bugzilla.redhat.com/show_bug.cgi?id=2107346), [BZ#2125542](https://bugzilla.redhat.com/show_bug.cgi?id=2125542), BZ#2115783

|

`ansible-collection-microsoft-sql`

|

[BZ#2066337](https://bugzilla.redhat.com/show_bug.cgi?id=2066337)

|

`ansible-collection-redhat-rhel_mgmt`

|

[BZ#2112434](https://bugzilla.redhat.com/show_bug.cgi?id=2112434)

|

`ansible-freeipa`

|

[BZ#2076567](https://bugzilla.redhat.com/show_bug.cgi?id=2076567)

|

`bind`

|

[BZ#1984982](https://bugzilla.redhat.com/show_bug.cgi?id=1984982)

|

`catatonit`

|

BZ#2074193

|

`chrony`

|

[BZ#2047415](https://bugzilla.redhat.com/show_bug.cgi?id=2047415), [BZ#2051441](https://bugzilla.redhat.com/show_bug.cgi?id=2051441)

|

`clevis`

|

[BZ#2107078](https://bugzilla.redhat.com/show_bug.cgi?id=2107078)

|

`cloud-init`

|

[BZ#1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862)

|

`cockpit-appstream`

|

[BZ#2030836](https://bugzilla.redhat.com/show_bug.cgi?id=2030836)

|

`cockpit`

|

[BZ#2056786](https://bugzilla.redhat.com/show_bug.cgi?id=2056786)

|

`cronie`

|

[BZ#2090691](https://bugzilla.redhat.com/show_bug.cgi?id=2090691)

|

`crypto-policies`

|

[BZ#2102774](https://bugzilla.redhat.com/show_bug.cgi?id=2102774), [BZ#2070604](https://bugzilla.redhat.com/show_bug.cgi?id=2070604)

|

`cyrus-sasl`

|

BZ#1995600

|

`device-mapper-multipath`

|

[BZ#2084365](https://bugzilla.redhat.com/show_bug.cgi?id=2084365), BZ#2033080, BZ#2011699

|

`distribution`

|

BZ#2063773

|

`dnf-plugins-core`

|

BZ#2066646

|

`dnf`

|

[BZ#2053014](https://bugzilla.redhat.com/show_bug.cgi?id=2053014), [BZ#2073510](https://bugzilla.redhat.com/show_bug.cgi?id=2073510)

|

`dotnet7.0`

|

BZ#2112027

|

`dyninst`

|

[BZ#2057675](https://bugzilla.redhat.com/show_bug.cgi?id=2057675)

|

`edk2`

|

BZ#1935497

|

`elfutils`

|

[BZ#2088774](https://bugzilla.redhat.com/show_bug.cgi?id=2088774)

|

`fapolicyd`

|

[BZ#2100041](https://bugzilla.redhat.com/show_bug.cgi?id=2100041), [BZ#2054740](https://bugzilla.redhat.com/show_bug.cgi?id=2054740), [BZ#2070655](https://bugzilla.redhat.com/show_bug.cgi?id=2070655)

|

`firefox`

|

[BZ#2013247](https://bugzilla.redhat.com/show_bug.cgi?id=2013247)

|

`firewalld`

|

[BZ#2040689](https://bugzilla.redhat.com/show_bug.cgi?id=2040689), [BZ#2039542](https://bugzilla.redhat.com/show_bug.cgi?id=2039542)

|

`frr`

|

[BZ#2069563](https://bugzilla.redhat.com/show_bug.cgi?id=2069563)

|

`gcc-toolset-12-annobin`

|

BZ#2077438

|

`gcc-toolset-12-binutils`

|

BZ#2077445

|

`gcc-toolset-12-gcc`

|

BZ#2077465

|

`gcc-toolset-12-gdb`

|

BZ#2077494

|

`gcc`

|

[BZ#2063255](https://bugzilla.redhat.com/show_bug.cgi?id=2063255)

|

`gdb`

|

BZ#1870017

|

`gdm`

|

[BZ#2097308](https://bugzilla.redhat.com/show_bug.cgi?id=2097308)

|

`gimp`

|

BZ#2047161

|

`glibc`

|

[BZ#2033683](https://bugzilla.redhat.com/show_bug.cgi?id=2033683), [BZ#2096191](https://bugzilla.redhat.com/show_bug.cgi?id=2096191), [BZ#2063142](https://bugzilla.redhat.com/show_bug.cgi?id=2063142), BZ#2077838, [BZ#2085529](https://bugzilla.redhat.com/show_bug.cgi?id=2085529), [BZ#2003291](https://bugzilla.redhat.com/show_bug.cgi?id=2003291), [BZ#2091549](https://bugzilla.redhat.com/show_bug.cgi?id=2091549)

|

`gnome-settings-daemon`

|

[BZ#2100467](https://bugzilla.redhat.com/show_bug.cgi?id=2100467)

|

`gnupg2`

|

[BZ#2070722](https://bugzilla.redhat.com/show_bug.cgi?id=2070722), [BZ#2073567](https://bugzilla.redhat.com/show_bug.cgi?id=2073567)

|

`gnutls`

|

BZ#2042009

|

`golang`

|

BZ#2075169, [BZ#2111072](https://bugzilla.redhat.com/show_bug.cgi?id=2111072), BZ#2092016

|

`grub2`

|

BZ#2074761, BZ#2026579

|

`grubby`

|

[BZ#1978226](https://bugzilla.redhat.com/show_bug.cgi?id=1978226), [BZ#1969362](https://bugzilla.redhat.com/show_bug.cgi?id=1969362), [BZ#2127453](https://bugzilla.redhat.com/show_bug.cgi?id=2127453)

|

`httpd`

|

[BZ#2079939](https://bugzilla.redhat.com/show_bug.cgi?id=2079939), BZ#2065677

|

`ipa`

|

[BZ#747959](https://bugzilla.redhat.com/show_bug.cgi?id=747959), [BZ#2091988](https://bugzilla.redhat.com/show_bug.cgi?id=2091988), [BZ#2083218](https://bugzilla.redhat.com/show_bug.cgi?id=2083218), [BZ#2100227](https://bugzilla.redhat.com/show_bug.cgi?id=2100227), [BZ#2084180](https://bugzilla.redhat.com/show_bug.cgi?id=2084180), [BZ#2084166](https://bugzilla.redhat.com/show_bug.cgi?id=2084166), [BZ#2069202](https://bugzilla.redhat.com/show_bug.cgi?id=2069202), [BZ#2057471](https://bugzilla.redhat.com/show_bug.cgi?id=2057471), [BZ#2124243](https://bugzilla.redhat.com/show_bug.cgi?id=2124243), [BZ#2089907](https://bugzilla.redhat.com/show_bug.cgi?id=2089907)

|

`jmc-core`

|

[BZ#1980981](https://bugzilla.redhat.com/show_bug.cgi?id=1980981)

|

`kdump-anaconda-addon`

|

BZ#1959203, BZ#2017401

|

`kernel-rt`

|

BZ#2061574

|

`kernel`

|

JIRA:RHELPLAN-117713, BZ#2027894, BZ#2066451, BZ#2079368, BZ#2065226, BZ#2013413, BZ#2069045, BZ#2001936, BZ#2097188, BZ#2096127, BZ#2054379, BZ#2073541, BZ#2030922, [BZ#1945040](https://bugzilla.redhat.com/show_bug.cgi?id=1945040), BZ#2100898, BZ#2068432, BZ#2046472, BZ#1613522, BZ#1874182, BZ#1995338, BZ#1570255, BZ#2023416, BZ#2021672, BZ#2000616, BZ#2013650, BZ#2132480, BZ#2060150, BZ#2059545, BZ#2069758, BZ#1960467, BZ#2005173, BZ#2129288

|

`kexec-tools`

|

[BZ#2064708](https://bugzilla.redhat.com/show_bug.cgi?id=2064708), [BZ#2065013](https://bugzilla.redhat.com/show_bug.cgi?id=2065013)

|

`keylime`

|

[BZ#2138167](https://bugzilla.redhat.com/show_bug.cgi?id=2138167), [BZ#2140670](https://bugzilla.redhat.com/show_bug.cgi?id=2140670), [BZ#2142009](https://bugzilla.redhat.com/show_bug.cgi?id=2142009)

|

`kmod-kvdo`

|

[BZ#2064802](https://bugzilla.redhat.com/show_bug.cgi?id=2064802)

|

`kmod`

|

BZ#2103605

|

`krb5`

|

[BZ#2068935](https://bugzilla.redhat.com/show_bug.cgi?id=2068935), [BZ#2106043](https://bugzilla.redhat.com/show_bug.cgi?id=2106043), [BZ#2060798](https://bugzilla.redhat.com/show_bug.cgi?id=2060798), [BZ#2077450](https://bugzilla.redhat.com/show_bug.cgi?id=2077450), [BZ#2106296](https://bugzilla.redhat.com/show_bug.cgi?id=2106296), [BZ#2060421](https://bugzilla.redhat.com/show_bug.cgi?id=2060421)

|

`libdnf`

|

BZ#2108969

|

`libnvme`

|

BZ#2099619

|

`libsepol`

|

[BZ#2069718](https://bugzilla.redhat.com/show_bug.cgi?id=2069718), [BZ#2079276](https://bugzilla.redhat.com/show_bug.cgi?id=2079276)

|

`libvirt`

|

BZ#2064194, [BZ#2014487](https://bugzilla.redhat.com/show_bug.cgi?id=2014487)

|

`libvpd`

|

BZ#2051288

|

`libxcrypt`

|

[BZ#2034569](https://bugzilla.redhat.com/show_bug.cgi?id=2034569)

|

`llvm-toolset`

|

BZ#2061041

|

`lsvpd`

|

BZ#2051289

|

`lvm2`

|

[BZ#2038183](https://bugzilla.redhat.com/show_bug.cgi?id=2038183)

|

`maven`

|

BZ#2083112

|

`mysql`

|

[BZ#1991500](https://bugzilla.redhat.com/show_bug.cgi?id=1991500)

|

`nfs-utils`

|

BZ#2081114

|

`nmstate`

|

[BZ#2084474](https://bugzilla.redhat.com/show_bug.cgi?id=2084474), [BZ#2082043](https://bugzilla.redhat.com/show_bug.cgi?id=2082043)

|

`nodejs`

|

BZ#2083072

|

`nss`

|

[BZ#2091905](https://bugzilla.redhat.com/show_bug.cgi?id=2091905)

|

`nvme-cli`

|

[BZ#2090121](https://bugzilla.redhat.com/show_bug.cgi?id=2090121)

|

`nvme-stas`

|

BZ#1893841

|

`open-vm-tools`

|

BZ#2061193, BZ#2037657

|

`opencryptoki`

|

BZ#2044179

|

`openscap`

|

[BZ#2109485](https://bugzilla.redhat.com/show_bug.cgi?id=2109485)

|

`openssh`

|

[BZ#2066882](https://bugzilla.redhat.com/show_bug.cgi?id=2066882), [BZ#2087121](https://bugzilla.redhat.com/show_bug.cgi?id=2087121), [BZ#2056884](https://bugzilla.redhat.com/show_bug.cgi?id=2056884)

|

`openssl`

|

BZ#2060510, [BZ#2053289](https://bugzilla.redhat.com/show_bug.cgi?id=2053289), BZ#2066412, [BZ#2063947](https://bugzilla.redhat.com/show_bug.cgi?id=2063947), [BZ#2004915](https://bugzilla.redhat.com/show_bug.cgi?id=2004915), [BZ#2058663](https://bugzilla.redhat.com/show_bug.cgi?id=2058663), [BZ#1975836](https://bugzilla.redhat.com/show_bug.cgi?id=1975836), BZ#1681178, BZ#1685470, [BZ#2060044](https://bugzilla.redhat.com/show_bug.cgi?id=2060044), [BZ#2071631](https://bugzilla.redhat.com/show_bug.cgi?id=2071631)

|

`pacemaker`

|

[BZ#2121838](https://bugzilla.redhat.com/show_bug.cgi?id=2121838), [BZ#2072108](https://bugzilla.redhat.com/show_bug.cgi?id=2072108)

|

`pause-container`

|

[BZ#2106816](https://bugzilla.redhat.com/show_bug.cgi?id=2106816)

|

`pcre2`

|

[BZ#2086494](https://bugzilla.redhat.com/show_bug.cgi?id=2086494)

|

`pcs`

|

[BZ#2024522](https://bugzilla.redhat.com/show_bug.cgi?id=2024522), [BZ#2054671](https://bugzilla.redhat.com/show_bug.cgi?id=2054671), [BZ#2058251](https://bugzilla.redhat.com/show_bug.cgi?id=2058251), [BZ#2058252](https://bugzilla.redhat.com/show_bug.cgi?id=2058252), [BZ#2058246](https://bugzilla.redhat.com/show_bug.cgi?id=2058246), [BZ#2058243](https://bugzilla.redhat.com/show_bug.cgi?id=2058243), [BZ#1301204](https://bugzilla.redhat.com/show_bug.cgi?id=1301204)

|

`php`

|

BZ#2070040

|

`pki-core`

|

BZ#2084181

|

`podman`

|

[BZ#2097708](https://bugzilla.redhat.com/show_bug.cgi?id=2097708), [BZ#2027576](https://bugzilla.redhat.com/show_bug.cgi?id=2027576), BZ#2069279

|

`policycoreutils`

|

[BZ#2115242](https://bugzilla.redhat.com/show_bug.cgi?id=2115242)

|

`powerpc-utils`

|

BZ#1920964

|

`ppc64-diag`

|

BZ#2051286

|

`procps-ng`

|

[BZ#2052536](https://bugzilla.redhat.com/show_bug.cgi?id=2052536), [BZ#2003033](https://bugzilla.redhat.com/show_bug.cgi?id=2003033)

|

`pykickstart`

|

[BZ#2083269](https://bugzilla.redhat.com/show_bug.cgi?id=2083269)

|

`qemu-kvm`

|

BZ#2044218, [BZ#1965079](https://bugzilla.redhat.com/show_bug.cgi?id=1965079), [BZ#1951814](https://bugzilla.redhat.com/show_bug.cgi?id=1951814), [BZ#2060839](https://bugzilla.redhat.com/show_bug.cgi?id=2060839), [BZ#2014229](https://bugzilla.redhat.com/show_bug.cgi?id=2014229), [BZ#2052424](https://bugzilla.redhat.com/show_bug.cgi?id=2052424), [BZ#1817965](https://bugzilla.redhat.com/show_bug.cgi?id=1817965), [BZ#1789206](https://bugzilla.redhat.com/show_bug.cgi?id=1789206), [BZ#2090712](https://bugzilla.redhat.com/show_bug.cgi?id=2090712), [BZ#2020146](https://bugzilla.redhat.com/show_bug.cgi?id=2020146)

|

`rear`

|

[BZ#2111059](https://bugzilla.redhat.com/show_bug.cgi?id=2111059), [BZ#2097437](https://bugzilla.redhat.com/show_bug.cgi?id=2097437), [BZ#2115958](https://bugzilla.redhat.com/show_bug.cgi?id=2115958), [BZ#2083272](https://bugzilla.redhat.com/show_bug.cgi?id=2083272), BZ#2120736, [BZ#2119501](https://bugzilla.redhat.com/show_bug.cgi?id=2119501)

|

`resource-agents`

|

BZ#1826455

|

`rhel-system-roles`

|

[BZ#2072385](https://bugzilla.redhat.com/show_bug.cgi?id=2072385), [BZ#2086965](https://bugzilla.redhat.com/show_bug.cgi?id=2086965), [BZ#2065337](https://bugzilla.redhat.com/show_bug.cgi?id=2065337), [BZ#2079622](https://bugzilla.redhat.com/show_bug.cgi?id=2079622), [BZ#2043010](https://bugzilla.redhat.com/show_bug.cgi?id=2043010), [BZ#2065383](https://bugzilla.redhat.com/show_bug.cgi?id=2065383), [BZ#2112145](https://bugzilla.redhat.com/show_bug.cgi?id=2112145), [BZ#2052081](https://bugzilla.redhat.com/show_bug.cgi?id=2052081), [BZ#2052086](https://bugzilla.redhat.com/show_bug.cgi?id=2052086), [BZ#2065392](https://bugzilla.redhat.com/show_bug.cgi?id=2065392), [BZ#2072742](https://bugzilla.redhat.com/show_bug.cgi?id=2072742), [BZ#2072745](https://bugzilla.redhat.com/show_bug.cgi?id=2072745), [BZ#2072746](https://bugzilla.redhat.com/show_bug.cgi?id=2072746), [BZ#2075119](https://bugzilla.redhat.com/show_bug.cgi?id=2075119), [BZ#2078989](https://bugzilla.redhat.com/show_bug.cgi?id=2078989), [BZ#2079627](https://bugzilla.redhat.com/show_bug.cgi?id=2079627), [BZ#2093423](https://bugzilla.redhat.com/show_bug.cgi?id=2093423), [BZ#2100292](https://bugzilla.redhat.com/show_bug.cgi?id=2100292), [BZ#2100942](https://bugzilla.redhat.com/show_bug.cgi?id=2100942), [BZ#2115154](https://bugzilla.redhat.com/show_bug.cgi?id=2115154), [BZ#2115157](https://bugzilla.redhat.com/show_bug.cgi?id=2115157), [BZ#2115152](https://bugzilla.redhat.com/show_bug.cgi?id=2115152), [BZ#2051737](https://bugzilla.redhat.com/show_bug.cgi?id=2051737), [BZ#2065382](https://bugzilla.redhat.com/show_bug.cgi?id=2065382), [BZ#2065394](https://bugzilla.redhat.com/show_bug.cgi?id=2065394), [BZ#2115886](https://bugzilla.redhat.com/show_bug.cgi?id=2115886), [BZ#2100605](https://bugzilla.redhat.com/show_bug.cgi?id=2100605), [BZ#2060523](https://bugzilla.redhat.com/show_bug.cgi?id=2060523), [BZ#2060525](https://bugzilla.redhat.com/show_bug.cgi?id=2060525), [BZ#2065393](https://bugzilla.redhat.com/show_bug.cgi?id=2065393), BZ#2070462, [BZ#2083376](https://bugzilla.redhat.com/show_bug.cgi?id=2083376), [BZ#2083410](https://bugzilla.redhat.com/show_bug.cgi?id=2083410), [BZ#2100286](https://bugzilla.redhat.com/show_bug.cgi?id=2100286), [BZ#2109998](https://bugzilla.redhat.com/show_bug.cgi?id=2109998), [BZ#2115156](https://bugzilla.redhat.com/show_bug.cgi?id=2115156), [BZ#2071804](https://bugzilla.redhat.com/show_bug.cgi?id=2071804), [BZ#2100294](https://bugzilla.redhat.com/show_bug.cgi?id=2100294), [BZ#1999770](https://bugzilla.redhat.com/show_bug.cgi?id=1999770)

|

`rsyslog`

|

[BZ#2064318](https://bugzilla.redhat.com/show_bug.cgi?id=2064318)

|

`rust`

|

BZ#2075337

|

`s390utils`

|

BZ#1870699, BZ#1932480

|

`samba`

|

[BZ#2077487](https://bugzilla.redhat.com/show_bug.cgi?id=2077487), Jira:RHELDOCS-16612

|

`sblim-wbemcli`

|

[BZ#2083577](https://bugzilla.redhat.com/show_bug.cgi?id=2083577)

|

`scap-security-guide`

|

[BZ#2070563](https://bugzilla.redhat.com/show_bug.cgi?id=2070563), [BZ#2120978](https://bugzilla.redhat.com/show_bug.cgi?id=2120978), [BZ#2038978](https://bugzilla.redhat.com/show_bug.cgi?id=2038978)

|

`selinux-policy`

|

BZ#1965013, BZ#2081425, [BZ#2076681](https://bugzilla.redhat.com/show_bug.cgi?id=2076681), [BZ#2064274](https://bugzilla.redhat.com/show_bug.cgi?id=2064274)

|

`sos`

|

BZ#1869561

|

`sssd`

|

BZ#1978119, [BZ#2065693](https://bugzilla.redhat.com/show_bug.cgi?id=2065693), [BZ#2056482](https://bugzilla.redhat.com/show_bug.cgi?id=2056482)

|

`stalld`

|

[BZ#2107275](https://bugzilla.redhat.com/show_bug.cgi?id=2107275)

|

`stratisd`

|

[BZ#1990905](https://bugzilla.redhat.com/show_bug.cgi?id=1990905), [BZ#2040352](https://bugzilla.redhat.com/show_bug.cgi?id=2040352), [BZ#2039960](https://bugzilla.redhat.com/show_bug.cgi?id=2039960), [BZ#2007018](https://bugzilla.redhat.com/show_bug.cgi?id=2007018), [BZ#2005110](https://bugzilla.redhat.com/show_bug.cgi?id=2005110), [BZ#2041558](https://bugzilla.redhat.com/show_bug.cgi?id=2041558)

|

`subscription-manager`

|

[BZ#2092014](https://bugzilla.redhat.com/show_bug.cgi?id=2092014), BZ#2136694

|

`systemd`

|

BZ#2018112

|

`systemtap`

|

BZ#2083727

|

`tigervnc`

|

[BZ#2060308](https://bugzilla.redhat.com/show_bug.cgi?id=2060308)

|

`tpm2-tools`

|

BZ#2090748

|

`tuned`

|

[BZ#2093847](https://bugzilla.redhat.com/show_bug.cgi?id=2093847)

|

`ubi8-container`

|

[BZ#2120378](https://bugzilla.redhat.com/show_bug.cgi?id=2120378)

|

`udisks2`

|

BZ#1983602

|

`unbound`

|

[BZ#2087120](https://bugzilla.redhat.com/show_bug.cgi?id=2087120), [BZ#2071543](https://bugzilla.redhat.com/show_bug.cgi?id=2071543), [BZ#2070495](https://bugzilla.redhat.com/show_bug.cgi?id=2070495)

|

`valgrind`

|

[BZ#1993976](https://bugzilla.redhat.com/show_bug.cgi?id=1993976)

|

`virt-who`

|

[BZ#2054504](https://bugzilla.redhat.com/show_bug.cgi?id=2054504)

|

`virtio-win`

|

[BZ#1969724](https://bugzilla.redhat.com/show_bug.cgi?id=1969724), [BZ#2084003](https://bugzilla.redhat.com/show_bug.cgi?id=2084003)

|

`whois`

|

[BZ#2054043](https://bugzilla.redhat.com/show_bug.cgi?id=2054043)

|

`xmlstarlet`

|

BZ#2069689

|

`xorg-x11-server`

|

BZ#1894612

|

other

|

JIRA:RHELPLAN-92522, [BZ#2125549](https://bugzilla.redhat.com/show_bug.cgi?id=2125549), BZ#2128016, BZ#1937031, JIRA:RHELPLAN-121982, JIRA:RHELPLAN-95456, JIRA:RHELPLAN-122321, JIRA:RHELPLAN-118462, JIRA:RHELPLAN-101140, JIRA:RHELPLAN-132023, JIRA:RHELPLAN-123369, JIRA:RHELPLAN-117109, JIRA:RHELPLAN-130379, [BZ#2049492](https://bugzilla.redhat.com/show_bug.cgi?id=2049492), JIRA:RHELPLAN-130376, JIRA:RHELPLAN-122735, [BZ#2070793](https://bugzilla.redhat.com/show_bug.cgi?id=2070793), [BZ#2122716](https://bugzilla.redhat.com/show_bug.cgi?id=2122716), JIRA:RHELPLAN-123368, JIRA:RHELPLAN-135601, JIRA:RHELPLAN-135602, [BZ#2139877](https://bugzilla.redhat.com/show_bug.cgi?id=2139877), JIRA:RHELPLAN-122776, JIRA:RHELPLAN-121180, [BZ#2094015](https://bugzilla.redhat.com/show_bug.cgi?id=2094015), JIRA:RHELPLAN-109067, JIRA:RHELPLAN-115603, JIRA:RHELPLAN-65217, [BZ#2020529](https://bugzilla.redhat.com/show_bug.cgi?id=2020529), [BZ#2030412](https://bugzilla.redhat.com/show_bug.cgi?id=2030412), BZ#2046653, JIRA:RHELPLAN-103993, JIRA:RHELPLAN-122345, JIRA:RHELPLAN-129327, JIRA:RHELPLAN-74672, BZ#1927780, JIRA:RHELPLAN-110763, BZ#1935544, [BZ#2089200](https://bugzilla.redhat.com/show_bug.cgi?id=2089200), JIRA:RHELPLAN-15509, JIRA:RHELPLAN-99136, JIRA:RHELPLAN-103232, BZ#1899167, [BZ#1979521](https://bugzilla.redhat.com/show_bug.cgi?id=1979521), JIRA:RHELPLAN-100087, JIRA:RHELPLAN-100639, JIRA:RHELPLAN-10304, [BZ#2058153](https://bugzilla.redhat.com/show_bug.cgi?id=2058153), JIRA:RHELPLAN-113995, JIRA:RHELPLAN-121048, JIRA:RHELPLAN-98983, JIRA:RHELPLAN-131882, JIRA:RHELPLAN-137660, BZ#1640697, BZ#1697896, [BZ#2047713](https://bugzilla.redhat.com/show_bug.cgi?id=2047713), JIRA:RHELPLAN-96940, JIRA:RHELPLAN-117234, JIRA:RHELPLAN-119001, JIRA:RHELPLAN-119852, BZ#2077767, BZ#2053598, [BZ#2082303](https://bugzilla.redhat.com/show_bug.cgi?id=2082303), JIRA:RHELPLAN-121049, JIRA:RHELPLAN-109613, JIRA:RHELPLAN-135600, BZ#2149172

# Appendix B. Revision history

`0.1-28`

Thu Mar 14 2024, Gabriela Fialová (gfialova@redhat.com)

- Added a Known Issue JIRA:RHEL-25967 (Kernel)

`0.1-12`

Thu Feb 1 2024, Gabriela Fialová (gfialova@redhat.com)

- Added a KI BZ#1834716 (Security).

`0.1-11`

Mon Nov 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-17040 (Virtualization)

`0.1-10`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the module on Providing Feedback on RHEL Documentation.

`0.1-9`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-17050 (Virtualization).

`0.1-8`

Fri Oct 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-16861 (Containers).

`0.1-7`

September 25 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a KI BZ#2122636 (Desktop).

`0.1-6`

September 8 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Added a deprecated functionality release note JIRA:RHELDOCS-16612 (Samba).
- Updated the "Providing feedback on Red Hat documentation" to reflect RHEL in JIRA.

`0.1-5`

August 17 2023, Gabriela Fialová (gfialova@redhat.com)

- Added an Enh BZ#2136937 (Plumbers).

`0.1-4`

August 07 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a KI BZ#2214130 (CS).

`0.1-3`

August 02 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Updated a deprecated functionality release note BZ#1894877 (NetworkManager).

`0.1-2`

July 25 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Known Issue BZ#2109231 (Installer).

`0.1-1`

Thu Jun 15, 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a new feature BZ#2070725 (Boot loader).
- Other minor updates.

`0.1-0`

Wed May 17, 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the Deprecated packages section with life cycle information.

`0.0-9`

Thu Apr 27, 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue JIRA:RHELPLAN-155168 (Identity Management).

`0.0-8`

Tue Apr 25, 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a known issue BZ#2180665 (Kernel).

`0.0-7`

Mon Feb 20, 2023, Gabriela Fialová (gfialova@redhat.com)

- Added information about SAP environments to In-place upgrade from RHEL 8 to RHEL 9.

`0.0-6`

Thu Feb 16, 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated a known issue BZ#2132480 (Kernel).

`0.0-5`

Tue Feb 14, 2023, Gabriela Fialová (gfialova@redhat.com)

- Made a small formatting change in Important changes to external kernel parameters.

`0.0-4`

Tue Feb 14, 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Added an enhancement BZ#2144898 (Networking).

`0.0-3`

Wed Dec 07, 2022, Gabriela Fialová (gfialova@redhat.com)

- Moved the `nodejs:18` module stream BZ#2083072 from Technology Previews to fully supported features (Dynamic programming languages, web and database servers).

`0.0-2`

Wed Nov 16, 2022, Gabriela Fialová (gfialova@redhat.com)

- Release of the Red Hat Enterprise Linux 9.1 Release Notes.

`0.0-1`

Wed Sep 28, 2022, Gabriela Fialová (gfialova@redhat.com)

- Release of the Red Hat Enterprise Linux 9.1 Beta Release Notes.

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
