---
title: "8.6 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-red-20hat-20build-20of-20node-js-7
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.6_release_notes/red%20hat%20build%20of%20node.js
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Chapter 10. Known issues This part describes known issues in Red Hat Enterprise Linux 8.6. 10.1. Installer and image creation **Installation fails on IBM Power 10 systems with LPAR and secure boot enabled** RHEL insta"
---

# 8.6 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.6_release_notes/red%20hat%20build%20of%20node.js (capture: 2024-01-14, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.6_release_notes/red%20hat%20build%20of%20node.js (RHEL 8 documentation (html-single), fetched 2024-01-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

# Chapter 10. Known issues

This part describes known issues in Red Hat Enterprise Linux 8.6.

## 10.1. Installer and image creation

**Installation fails on IBM Power 10 systems with LPAR and secure boot enabled**

RHEL installer is not integrated with static key secure boot on IBM Power 10 systems. Consequently, when logical partition (LPAR) is enabled with the secure boot option, the installation fails with the error, `Unable to proceed with RHEL-x.x Installation`.

To work around this problem, install RHEL without enabling secure boot. After booting the system:

1. Copy the signed Kernel into the PReP partition using the `dd` command.
2. Restart the system and enable secure boot.

Once the firmware verifies the bootloader and the kernel, the system boots up successfully.

For more information, see [https://www.ibm.com/support/pages/node/6528884](https://www.ibm.com/support/pages/node/6528884)

(BZ#2025814)

**Unexpected SELinux policies on systems where Anaconda is running as an application**

When Anaconda is running as an application on an already installed system (for example to perform another installation to an image file using the `–image` anaconda option), the system is not prohibited to modify the SELinux types and attributes during installation. As a consequence, certain elements of SELinux policy might change on the system where Anaconda is running. To work around this problem, do not run Anaconda on the production system and execute it in a temporary virtual machine. So that the SELinux policy on a production system is not modified. Running anaconda as part of the system installation process such as installing from `boot.iso` or `dvd.iso` is not affected by this issue.

([BZ#2050140](https://bugzilla.redhat.com/show_bug.cgi?id=2050140))

**The `auth` and `authconfig` Kickstart commands require the AppStream repository**

The `authselect-compat` package is required by the `auth` and `authconfig` Kickstart commands during installation. Without this package, the installation fails if `auth` or `authconfig` are used. However, by design, the `authselect-compat` package is only available in the AppStream repository.

To work around this problem, verify that the BaseOS and AppStream repositories are available to the installer or use the `authselect` Kickstart command during installation.

(BZ#1640697)

**The `reboot --kexec` and `inst.kexec` commands do not provide a predictable system state**

Performing a RHEL installation with the `reboot --kexec` Kickstart command or the `inst.kexec` kernel boot parameters do not provide the same predictable system state as a full reboot. As a consequence, switching to the installed system without rebooting can produce unpredictable results.

Note that the `kexec` feature is deprecated and will be removed in a future release of Red Hat Enterprise Linux.

(BZ#1697896)

**The USB CD-ROM drive is not available as an installation source in Anaconda**

Installation fails when the USB CD-ROM drive is the source for it and the Kickstart `ignoredisk --only-use=` command is specified. In this case, Anaconda cannot find and use this source disk.

To work around this problem, use the `harddrive --partition=sdX --dir=/` command to install from USB CD-ROM drive. As a result, the installation does not fail.

([BZ#1914955](https://bugzilla.redhat.com/show_bug.cgi?id=1914955))

**Network access is not enabled by default in the installation program**

Several installation features require network access, for example, registration of a system using the Content Delivery Network (CDN), NTP server support, and network installation sources. However, network access is not enabled by default, and as a result, these features cannot be used until network access is enabled.

To work around this problem, add `ip=dhcp` to boot options to enable network access when the installation starts. Optionally, passing a Kickstart file or a repository located on the network using boot options also resolves the problem. As a result, the network-based installation features can be used.

(BZ#1757877)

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

**IBM Power systems with `HASH MMU` mode fail to boot with memory allocation failures**

IBM Power Systems with `HASH memory allocation unit (MMU)` mode support `kdump` up to a maximum of 192 cores. Consequently, the system fails to boot with memory allocation failures if `kdump` is enabled on more than 192 cores. This limitation is due to RMA memory allocations during early boot in `HASH MMU` mode. To work around this problem, use the `Radix MMU` mode with `fadump` enabled instead of using `kdump`.

(BZ#2028361)

## 10.2. Subscription management

**`syspurpose addons` have no effect on the `subscription-manager attach --auto` output.**

In Red Hat Enterprise Linux 8, four attributes of the `syspurpose` command-line tool have been added: `role`,`usage`, `service_level_agreement` and `addons`. Currently, only `role`, `usage` and `service_level_agreement` affect the output of running the `subscription-manager attach --auto` command. Users who attempt to set values to the `addons` argument will not observe any effect on the subscriptions that are auto-attached.

([BZ#1687900](https://bugzilla.redhat.com/show_bug.cgi?id=1687900))

## 10.3. Software management

**`cr_compress_file_with_stat()` can cause a memory leak**

The `createrepo_c` C library has the API `cr_compress_file_with_stat()` function. This function is declared with `char **dst` as a second parameter. Depending on its other parameters, `cr_compress_file_with_stat()` either uses `dst` as an input parameter, or uses it to return an allocated string. This unpredictable behavior can cause a memory leak, because it does not inform the user when to free `dst` contents.

To work around this problem, a new API `cr_compress_file_with_stat_v2` function has been added, which uses the `dst` parameter only as an input. It is declared as `char *dst`. This prevents memory leak.

Note that the `cr_compress_file_with_stat_v2` function is temporary and will be present only in RHEL 8. Later, `cr_compress_file_with_stat()` will be fixed instead.

(BZ#1973588)

**YUM transactions reported as successful when a scriptlet fails**

Since RPM version 4.6, post-install scriptlets are allowed to fail without being fatal to the transaction. This behavior propagates up to YUM as well. This results in scriptlets which might occasionally fail while the overall package transaction reports as successful.

There is no workaround available at the moment.

Note that this is expected behavior that remains consistent between RPM and YUM. Any issues in scriptlets should be addressed at the package level.

([BZ#1986657](https://bugzilla.redhat.com/show_bug.cgi?id=1986657))

**A security DNF upgrade can skip obsoleted packages**

The patch for [BZ#2095764](https://bugzilla.redhat.com/show_bug.cgi?id=2095764), released with the [RHBA-2022:5816](https://access.redhat.com/errata/RHBA-2022:5816) advisory, introduced the following regression: The DNF upgrade using security filters, such as the `--security` option, can skip upgrading obsoleted packages. This issue happens specifically when an installed package is obsoleted by a different available package, and an advisory exists for the available package.

Consequently, `dnf` leaves the obsoleted package in the system, and the security upgrade is not fully performed, potentially leaving the system in a vulnerable state.

To work around this problem, perform the full upgrade without security filters, or, first, verify that there are no obsoleted packages involved in the upgrade process.

([BZ#2095764](https://bugzilla.redhat.com/show_bug.cgi?id=2095764))

## 10.4. Shells and command-line tools

**`coreutils` might report misleading EPERM error codes**

GNU Core Utilities (`coreutils`) started using the `statx()` system call. If a `seccomp` filter returns an EPERM error code for unknown system calls, `coreutils` might consequently report misleading EPERM error codes because EPERM can not be distinguished from the actual *Operation not permitted* error returned by a working `statx()` syscall.

To work around this problem, update the `seccomp` filter to either permit the `statx()` syscall, or to return an ENOSYS error code for syscalls it does not know.

([BZ#2030661](https://bugzilla.redhat.com/show_bug.cgi?id=2030661))

## 10.5. Infrastructure services

**Postfix TLS fingerprint algorithm in the FIPS mode needs to be changed to SHA-256**

By default in RHEL 8, `postfix` uses MD5 fingerprints with the TLS for backward compatibility. But in the FIPS mode, the MD5 hashing function is not available, which may cause TLS to incorrectly function in the default postfix configuration. To workaround this problem, the hashing function needs to be changed to SHA-256 in the postfix configuration file.

For more details, see the related Knowledgebase article [Fix postfix TLS in the FIPS mode by switching to SHA-256 instead of MD5](https://access.redhat.com/articles/5824391).

([BZ#1711885](https://bugzilla.redhat.com/show_bug.cgi?id=1711885))

**The `brltty` package is not multilib compatible**

It is not possible to have both 32-bit and 64-bit versions of the `brltty` package installed. You can either install the 32-bit (`brltty.i686`) or the 64-bit (`brltty.x86_64`) version of the package. The 64-bit version is recommended.

([BZ#2008197](https://bugzilla.redhat.com/show_bug.cgi?id=2008197))

## 10.6. Security

**File permissions of `/etc/passwd-` are not aligned with the CIS RHEL 8 Benchmark 1.0.0**

Because of an issue with the CIS Benchmark, the remediation of the SCAP rule that ensures permissions on the `/etc/passwd-` backup file configures permissions to `0644`. However, the `CIS Red Hat Enterprise Linux 8 Benchmark 1.0.0` requires file permissions `0600` for that file. As a consequence, the file permissions of `/etc/passwd-` are not aligned with the benchmark after remediation.

([BZ#1858866](https://bugzilla.redhat.com/show_bug.cgi?id=1858866))

**`libselinux-python` is available only through its module**

The `libselinux-python` package contains only Python 2 bindings for developing SELinux applications and it is used for backward compatibility. For this reason, `libselinux-python` is no longer available in the default RHEL 8 repositories through the `yum install libselinux-python` command.

To work around this problem, enable both the `libselinux-python` and `python27` modules, and install the `libselinux-python` package and its dependencies with the following commands:

```
# yum module enable libselinux-python
# yum install libselinux-python
```

Alternatively, install `libselinux-python` using its install profile with a single command:

```
# yum module install libselinux-python:2.8/common
```

As a result, you can install `libselinux-python` using the respective module.

(BZ#1666328)

**`udica` processes UBI 8 containers only when started with `--env container=podman`**

The Red Hat Universal Base Image 8 (UBI 8) containers set the `container` environment variable to the `oci` value instead of the `podman` value. This prevents the `udica` tool from analyzing a container JavaScript Object Notation (JSON) file.

To work around this problem, start a UBI 8 container using a `podman` command with the `--env container=podman` parameter. As a result, `udica` can generate an SELinux policy for a UBI 8 container only when you use the described workaround.

([BZ#1763210](https://bugzilla.redhat.com/show_bug.cgi?id=1763210))

**`SELINUX=disabled` in `/etc/selinux/config` does not work properly**

Disabling SELinux using the `SELINUX=disabled` option in the `/etc/selinux/config` results in a process in which the kernel boots with SELinux enabled and switches to disabled mode later in the boot process. This might cause memory leaks.

To work around this problem, disable SELinux by adding the `selinux=0` parameter to the kernel command line as described in the [Changing SELinux modes at boot time](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_selinux/changing-selinux-states-and-modes_using-selinux#changing-selinux-modes-at-boot-time_changing-selinux-states-and-modes) section of the [Using SELinux](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_selinux/) title if your scenario really requires to completely disable SELinux.

(JIRA:RHELPLAN-34199)

**`sshd -T` provides inaccurate information about Ciphers, MACs and KeX algorithms**

The output of the `sshd -T` command does not contain the system-wide crypto policy configuration or other options that could come from an environment file in `/etc/sysconfig/sshd` and that are applied as arguments on the `sshd` command. This occurs because the upstream OpenSSH project did not support the Include directive to support Red-Hat-provided cryptographic defaults in RHEL 8. Crypto policies are applied as command-line arguments to the `sshd` executable in the `sshd.service` unit during the service’s start by using an `EnvironmentFile`. To work around the problem, use the `source` command with the environment file and pass the crypto policy as an argument to the `sshd` command, as in `sshd -T $CRYPTO_POLICY`. For additional information, see [Ciphers, MACs or KeX algorithms differ from `sshd -T` to what is provided by current crypto policy level](https://access.redhat.com/solutions/6711911). As a result, the output from `sshd -T` matches the currently configured crypto policy.

(BZ#2044354)

**OpenSSL in FIPS mode accepts only specific D-H parameters**

In FIPS mode, TLS clients that use OpenSSL return a `bad dh value` error and abort TLS connections to servers that use manually generated parameters. This is because OpenSSL, when configured to work in compliance with FIPS 140-2, works only with Diffie-Hellman parameters compliant to NIST SP 800-56A rev3 Appendix D (groups 14, 15, 16, 17, and 18 defined in RFC 3526 and with groups defined in RFC 7919). Also, servers that use OpenSSL ignore all other parameters and instead select known parameters of similar size. To work around this problem, use only the compliant groups.

(BZ#1810911)

**`crypto-policies` incorrectly allow Camellia ciphers**

The RHEL 8 system-wide cryptographic policies should disable Camellia ciphers in all policy levels, as stated in the product documentation. However, the Kerberos protocol enables the ciphers by default.

To work around the problem, apply the `NO-CAMELLIA` subpolicy:

```
# update-crypto-policies --set DEFAULT:NO-CAMELLIA
```

In the previous command, replace `DEFAULT` with the cryptographic level name if you have switched from `DEFAULT` previously.

As a result, Camellia ciphers are correctly disallowed across all applications that use system-wide crypto policies only when you disable them through the workaround.

([BZ#1919155](https://bugzilla.redhat.com/show_bug.cgi?id=1919155))

**Smart-card provisioning process through OpenSC `pkcs15-init` does not work properly**

The `file_caching` option is enabled in the default OpenSC configuration, and the file caching functionality does not handle some commands from the `pkcs15-init` tool properly. Consequently, the smart-card provisioning process through OpenSC fails.

To work around the problem, add the following snippet to the `/etc/opensc.conf` file:

```
app pkcs15-init {
framework pkcs15 {
use_file_caching = false;
}
}
```

The smart-card provisioning through `pkcs15-init` only works if you apply the previously described workaround.

([BZ#1947025](https://bugzilla.redhat.com/show_bug.cgi?id=1947025))

**Connections to servers with SHA-1 signatures do not work with GnuTLS**

SHA-1 signatures in certificates are rejected by the GnuTLS secure communications library as insecure. Consequently, applications that use GnuTLS as a TLS backend cannot establish a TLS connection to peers that offer such certificates. This behavior is inconsistent with other system cryptographic libraries.

To work around this problem, upgrade the server to use certificates signed with SHA-256 or stronger hash, or switch to the LEGACY policy.

(BZ#1628553)

**IKE over TCP connections do not work on custom TCP ports**

The `tcp-remoteport` Libreswan configuration option does not work properly. Consequently, an IKE over TCP connection cannot be established when a scenario requires specifying a non-default TCP port.

([BZ#1989050](https://bugzilla.redhat.com/show_bug.cgi?id=1989050))

**Remediating service-related rules during kickstart installations might fail**

During a kickstart installation, the OpenSCAP utility sometimes incorrectly shows that a service `enable` or `disable` state remediation is not needed. Consequently, OpenSCAP might set the services on the installed system to a non-compliant state. As a workaround, you can scan and remediate the system after the kickstart installation. This will fix the service-related issues.

([BZ#1834716](https://bugzilla.redhat.com/show_bug.cgi?id=1834716))

**RHV hypervisor may not work correctly when hardening the system during installation**

When installing Red Hat Virtualization Hypervisor (RHV-H) and applying the Red Hat Enterprise Linux 8 STIG profile, OSCAP Anaconda Add-on may harden the system as RHEL instead of RVH-H and remove essential packages for RHV-H. Consequently, the RHV hypervisor may not work. To work around the problem, install the RHV-H system without applying any profile hardening, and after the installation is complete, apply the profile by using OpenSCAP. As a result, the RHV hypervisor works correctly.

([BZ#2075508](https://bugzilla.redhat.com/show_bug.cgi?id=2075508))

**Red Hat provides the CVE OVAL reports in compressed format**

Red Hat provides CVE OVAL feeds in the `bzip2-compressed` format, and they are no longer available in the XML file format. The location of feeds for RHEL 8 has been updated accordingly to reflect this change. Because referencing compressed content is not standardized, third-party SCAP scanners can have problems with scanning rules that use the feed.

([BZ#2028428](https://bugzilla.redhat.com/show_bug.cgi?id=2028428))

**Certain sets of interdependent rules in SSG can fail**

Remediation of `SCAP Security Guide` (SSG) rules in a benchmark can fail due to undefined ordering of rules and their dependencies. If two or more rules need to be executed in a particular order, for example, when one rule installs a component and another rule configures the same component, they can run in the wrong order and remediation reports an error. To work around this problem, run the remediation twice, and the second run fixes the dependent rules.

([BZ#1750755](https://bugzilla.redhat.com/show_bug.cgi?id=1750755))

**`Server with GUI` and `Workstation` installations are not possible with CIS Server profiles**

The CIS Server Level 1 and Level 2 security profiles are not compatible with the `Server with GUI` and `Workstation` software selections. As a consequence, a RHEL 8 installation with the `Server with GUI` software selection and CIS Server profiles is not possible. An attempted installation using the CIS Server Level 1 or Level 2 profiles and either of these software selections will generate the error message:

```
package xorg-x11-server-common has been added to the list of excluded packages, but it can't be removed from the current software selection without breaking the installation.
```

If you need to align systems with the `Server with GUI` or `Workstation` software selections according to CIS benchmarks, use the CIS Workstation Level 1 or Level 2 profiles instead.

([BZ#1843932](https://bugzilla.redhat.com/show_bug.cgi?id=1843932))

**Kickstart uses `org_fedora_oscap` instead of `com_redhat_oscap` in RHEL 8**

The Kickstart references the Open Security Content Automation Protocol (OSCAP) Anaconda add-on as `org_fedora_oscap` instead of `com_redhat_oscap`, which might cause confusion. This is necessary for backwards compatibility backward compatibility with Red Hat Enterprise Linux 7.

(BZ#1665082)

**SSH timeout rules in STIG profiles configure incorrect options**

An update of OpenSSH affected the rules in the following Defense Information Systems Agency Security Technical Implementation Guide (DISA STIG) profiles:

- DISA STIG for RHEL 8 (`xccdf_org.ssgproject.content_profile_stig`)
- DISA STIG with GUI for RHEL 8 (`xccdf_org.ssgproject.content_profile_stig_gui`)

In each of these profiles, the following two rules are affected:

```
Title: Set SSH Client Alive Count Max to zero
CCE Identifier: CCE-83405-1
Rule ID: xccdf_org.ssgproject.content_rule_sshd_set_keepalive_0
STIG ID: RHEL-08-010200

Title: Set SSH Idle Timeout Interval
CCE Identifier: CCE-80906-1
Rule ID: xccdf_org.ssgproject.content_rule_sshd_set_idle_timeout
STIG ID: RHEL-08-010201
```

When applied to SSH servers, each of these rules configures an option (`ClientAliveCountMax` and `ClientAliveInterval`) that no longer behaves as previously. As a consequence, OpenSSH no longer disconnects idle SSH users when it reaches the timeout configured by these rules. As a workaround, these rules have been temporarily removed from the DISA STIG for RHEL 8 and DISA STIG with GUI for RHEL 8 profiles until a solution is developed.

([BZ#2038977](https://bugzilla.redhat.com/show_bug.cgi?id=2038977))

**Certain `rsyslog` priority strings do not work correctly**

Support for the **GnuTLS** priority string for `imtcp` that allows fine-grained control over encryption is not complete. Consequently, the following priority strings do not work properly in `rsyslog`:

```
NONE:+VERS-ALL:-VERS-TLS1.3:+MAC-ALL:+DHE-RSA:+AES-256-GCM:+SIGN-RSA-SHA384:+COMP-ALL:+GROUP-ALL
```

To work around this problem, use only correctly working priority strings:

```
NONE:+VERS-ALL:-VERS-TLS1.3:+MAC-ALL:+ECDHE-RSA:+AES-128-CBC:+SIGN-RSA-SHA1:+COMP-ALL:+GROUP-ALL
```

As a result, current configurations must be limited to the strings that work correctly.

([BZ#1679512](https://bugzilla.redhat.com/show_bug.cgi?id=1679512))

**Negative effects of the default logging setup on performance**

The default logging environment setup might consume 4 GB of memory or even more and adjustments of rate-limit values are complex when `systemd-journald` is running with `rsyslog`.

See the [Negative effects of the RHEL default logging setup on performance and their mitigations](https://access.redhat.com/articles/4095141) Knowledgebase article for more information.

(JIRA:RHELPLAN-10431)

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

(BZ#2114981)

## 10.7. Networking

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

([BZ#2132754](https://bugzilla.redhat.com/show_bug.cgi?id=2132754))

**The primary IP address of an instance changes after starting the nm-cloud-setup service in Alibaba Cloud**

After launching an instance in the Alibaba Cloud, the `nm-cloud-setup` service assigns the primary IP address to an instance. However, if you assign multiple secondary IP addresses to an instance and start the `nm-cloud-setup` service, the former primary IP address gets replaced by one of the already assigned secondary IP addresses. The returned list of metadata verifies the same. To work around the problem, configure secondary IP addresses manually to avoid that the primary IP address changes. As a result, an instance retains both IP addresses and the primary IP address does not change.

([BZ#2079849](https://bugzilla.redhat.com/show_bug.cgi?id=2079849))

**NetworkManager does not support activating bond and team ports in a specific order**

NetworkManager activates interfaces alphabetically by interface names. However, if an interface appears later during the boot, for example, because the kernel needs more time to discover it, NetworkManager activates this interface later. NetworkManager does not support setting a priority on bond and team ports. Consequently, the order in which NetworkManager activates ports of these devices is not always predictable. To work around this problem, write a dispatcher script.

For an example of such a script, see the corresponding [comment](https://bugzilla.redhat.com/show_bug.cgi?id=1920398#c34) in the ticket.

([BZ#1920398](https://bugzilla.redhat.com/show_bug.cgi?id=1920398))

**Systems with the `IPv6_rpfilter` option enabled experience low network throughput**

Systems with the `IPv6_rpfilter` option enabled in the `firewalld.conf` file currently experience suboptimal performance and low network throughput in high traffic scenarios, such as 100-Gbps links. To work around the problem, disable the `IPv6_rpfilter` option. To do so, add the following line in the `/etc/firewalld/firewalld.conf` file.

```
IPv6_rpfilter=no
```

As a result, the system performs better, but also has reduced security.

([BZ#1871860](https://bugzilla.redhat.com/show_bug.cgi?id=1871860))

**RoCE interfaces lose their IP settings due to an unexpected change of the network interface name**

The RDMA over Converged Ethernet (RoCE) interfaces lose their IP settings due to an unexpected change of the network interface name if both conditions are met:

- User upgrades from a RHEL 8.6 system or earlier.
- The RoCE card is enumerated by UID.

To workaround this problem:

1.

Create the `/etc/systemd/network/98-rhel87-s390x.link` file with the following content:

```
[Match]
Architecture=s390x
KernelCommandLine=!net.naming-scheme=rhel-8.7

[Link]
NamePolicy=kernel database slot path
AlternativeNamesPolicy=database slot path
MACAddressPolicy=persistent
```

2. Reboot the system for the changes to take effect.
3. Upgrade to RHEL 8.7 or newer.

Note that RoCE interfaces that are enumerated by function ID (FID) and are non-unique, will still use unpredictable interface names unless you set the `net.naming-scheme=rhel-8.7` kernel parameter. In this case, the RoCE interfaces will switch to predictable names with the "ens" prefix.

([BZ#2169382](https://bugzilla.redhat.com/show_bug.cgi?id=2169382))

## 10.8. Kernel

**Using `net_prio` or `net_cls` controllers in v1 mode deactivates some controllers of the `cgroup-v2` hierarchy**

In `cgroup-v2` environments, using either `net_prio` or `net_cls` controllers in v1 mode disables the hierarchical tracking of socket data. As a result, the `cgroup-v2` hierarchy for socket data tracking controllers is not active, and the `dmesg` command reports the following message:

```
cgroup: cgroup: disabling cgroup2 socket matching due to net_prio or net_cls activation
```

(BZ#2046396)

**Anaconda in some cases fails after entering the passphrase for encrypted devices**

If `kdump` is disabled when preparing an installation and the user selects encrypted disk partitioning, the Anaconda installer fails with a traceback after entering the passphrase for the encrypted device.

To work around this problem, do one of the following:

- Create the encrypted disk partitioning before disabling `kdump`.
- Keep `kdump` enabled during the installation and disable it after the installation process is complete.

([BZ#2086100](https://bugzilla.redhat.com/show_bug.cgi?id=2086100))

**Reloading an identical crash extension may cause segmentation faults**

When you load a copy of an already loaded crash extension file, it might trigger a segmentation fault. Currently, the crash utility detects if an original file has been loaded. Consequently, due to two identical files co-existing in the crash utility, a namespace collision occurs, which triggers the crash utility to cause a segmentation fault.

You can work around the problem by loading the crash extension file only once. As a result, segmentation faults no longer occur in the described scenario.

([BZ#1906482](https://bugzilla.redhat.com/show_bug.cgi?id=1906482))

**vmcore capture fails after memory hot-plug or unplug operation**

After performing the memory hot-plug or hot-unplug operation, the event comes after updating the device tree which contains memory layout information. Thereby the `makedumpfile` utility tries to access a non-existent physical address. The problem appears if all of the following conditions meet:

- A little-endian variant of IBM Power System runs RHEL 8.
- The `kdump` or `fadump` service is enabled on the system.

Consequently, the capture kernel fails to save `vmcore` if a kernel crash is triggered after the memory hot-plug or hot-unplug operation.

To work around this problem, restart the `kdump` service after hot-plug or hot-unplug:

```
# systemctl restart kdump.service
```

As a result, `vmcore` is successfully saved in the described scenario.

(BZ#1793389)

**Debug kernel fails to boot in crash capture environment on RHEL 8**

Due to the memory-intensive nature of the debug kernel, a problem occurs when the debug kernel is in use and a kernel panic is triggered. As a consequence, the debug kernel is not able to boot as the capture kernel and a stack trace is generated instead. To work around this problem, increase the crash kernel memory as required. As a result, the debug kernel boots successfully in the crash capture environment.

(BZ#1659609)

**Allocating crash kernel memory fails at boot time**

On some Ampere Altra systems, allocating the crash kernel memory during boot fails when the 32-bit region is disabled in BIOS settings. Consequently, the `kdump` service fails to start. This is caused by memory fragmentation in the region below 4 GB with no fragment being large enough to contain the crash kernel memory.

To work around this problem, enable the 32-bit memory region in BIOS as follows:

1. Open the BIOS settings on your system.
2. Open the **Chipset** menu.
3. Under **Memory Configuration**, enable the `Slave 32-bit` option.

As a result, crash kernel memory allocation within the 32-bit region succeeds and the `kdump` service works as expected.

(BZ#1940674)

**The kernel ACPI driver reports it has no access to a PCIe ECAM memory region**

The Advanced Configuration and Power Interface (ACPI) table provided by firmware does not define a memory region on the PCI bus in the Current Resource Settings (_CRS) method for the PCI bus device. Consequently, the following warning message occurs during the system boot:

```
[ 2.817152] acpi PNP0A08:00: [Firmware Bug]: ECAM area [mem 0x30000000-0x31ffffff] not reserved in ACPI namespace
[ 2.827911] acpi PNP0A08:00: ECAM at [mem 0x30000000-0x31ffffff] for [bus 00-1f]
```

However, the kernel is still able to access the `0x30000000-0x31ffffff` memory region, and can assign that memory region to the PCI Enhanced Configuration Access Mechanism (ECAM) properly. You can verify that PCI ECAM works correctly by accessing the PCIe configuration space over the 256 byte offset with the following output:

```
03:00.0 Non-Volatile memory controller: Sandisk Corp WD Black 2018/PC SN720 NVMe SSD (prog-if 02 [NVM Express])
...
Capabilities: [900 v1] L1 PM Substates
L1SubCap: PCI-PM_L1.2- PCI-PM_L1.1- ASPM_L1.2+ ASPM_L1.1- L1_PM_Substates+
PortCommonModeRestoreTime=255us PortTPowerOnTime=10us
L1SubCtl1: PCI-PM_L1.2- PCI-PM_L1.1- ASPM_L1.2- ASPM_L1.1-
T_CommonMode=0us LTR1.2_Threshold=0ns
L1SubCtl2: T_PwrOn=10us
```

As a result, you can ignore the warning message.

For more information about the problem, see the ["Firmware Bug: ECAM area `mem 0x30000000-0x31ffffff` not reserved in ACPI namespace" appears during system boot](https://access.redhat.com/solutions/5428671) solution.

(BZ#1868526)

**The `tuned-adm profile powersave` command causes the system to become unresponsive**

Executing the `tuned-adm profile powersave` command leads to an unresponsive state of the Penguin Valkyrie 2000 2-socket systems with the older Thunderx (CN88xx) processors. Consequently, reboot the system to resume working. To work around this problem, avoid using the `powersave` profile if your system matches the mentioned specifications.

(BZ#1609288)

**The HP NMI watchdog does not always generate a crash dump**

In certain cases, the `hpwdt` driver for the HP NMI watchdog is not able to claim a non-maskable interrupt (NMI) generated by the HPE watchdog timer because the NMI was instead consumed by the `perfmon` driver.

The missing NMI is initiated by one of two conditions:

1. The **Generate NMI** button on the Integrated Lights-Out (iLO) server management software. This button is triggered by a user.
2. The `hpwdt` watchdog. The expiration by default sends an NMI to the server.

Both sequences typically occur when the system is unresponsive. Under normal circumstances, the NMI handler for both these situations calls the `kernel panic()` function and if configured, the `kdump` service generates a `vmcore` file.

Because of the missing NMI, however, `kernel panic()` is not called and `vmcore` is not collected.

In the first case (1.), if the system was unresponsive, it remains so. To work around this scenario, use the virtual **Power** button to reset or power cycle the server.

In the second case (2.), the missing NMI is followed 9 seconds later by a reset from the Automated System Recovery (ASR).

The HPE Gen9 Server line experiences this problem in single-digit percentages. The Gen10 at an even smaller frequency.

(BZ#1602962)

**Using `irqpoll` causes `vmcore` generation failure**

Due to an existing problem with the `nvme` driver on the 64-bit ARM architecture that run on the Amazon Web Services Graviton 1 processor, causes `vmcore` generation to fail when you provide the `irqpoll` kernel command line parameter to the first kernel. Consequently, no `vmcore` file is dumped in the `/var/crash/` directory upon a kernel crash. To work around this problem:

1.

Append `irqpoll` to `KDUMP_COMMANDLINE_REMOVE` variable in the `/etc/sysconfig/kdump` file.

```
# KDUMP_COMMANDLINE_REMOVE="hugepages hugepagesz slub_debug quiet log_buf_len swiotlb"
```

2.

Remove `irqpoll` from `KDUMP_COMMANDLINE_APPEND` variable in the `/etc/sysconfig/kdump` file.

```
# KDUMP_COMMANDLINE_APPEND="irqpoll nr_cpus=1 reset_devices cgroup_disable=memory udev.children-max=2 panic=10 swiotlb=noforce novmcoredd"
```

3.

Restart the `kdump` service:

```
# systemctl restart kdump
```

As a result, the first kernel boots correctly and the `vmcore` file is expected to be captured upon the kernel crash.

Note that the Amazon Web Services Graviton 2 and Amazon Web Services Graviton 3 processors do not require you to manually remove the `irqpoll` parameter in the `/etc/sysconfig/kdump` file.

The `kdump` service can use a significant amount of crash kernel memory to dump the `vmcore` file. Ensure that the capture kernel has sufficient memory available for the `kdump` service.

For related information on this Known Issue, see the [The irqpoll kernel command line parameter might cause vmcore generation failure](https://access.redhat.com/articles/6562431) article.

(BZ#1654962)

**Connections fail when attaching a virtual function to virtual machine**

Pensando network cards that use the `ionic` device driver silently accept VLAN tag configuration requests and attempt configuring network connections while attaching network virtual functions (`VF`) to a virtual machine (`VM`). Such network connections fail as this feature is not yet supported by the card’s firmware.

(BZ#1930576)

**The OPEN MPI library may trigger run-time failures with default PML**

In OPEN Message Passing Interface (OPEN MPI) implementation 4.0.x series, Unified Communication X (UCX) is the default point-to-point communicator (PML). The later versions of OPEN MPI 4.0.x series deprecated `openib` Byte Transfer Layer (BTL).

However, OPEN MPI, when run over a **homogeneous** cluster (same hardware and software configuration), UCX still uses `openib` BTL for MPI one-sided operations. As a consequence, this may trigger execution errors. To work around this problem:

- Run the `mpirun` command using following parameters:

```
-mca btl openib -mca pml ucx -x UCX_NET_DEVICES=mlx5_ib0
```

where,

- The `-mca btl openib` parameter disables `openib` BTL
- The `-mca pml ucx` parameter configures OPEN MPI to use `ucx` PML.
- The `x UCX_NET_DEVICES=` parameter restricts UCX to use the specified devices

The OPEN MPI, when run over a **heterogeneous** cluster (different hardware and software configuration), it uses UCX as the default PML. As a consequence, this may cause the OPEN MPI jobs to run with erratic performance, unresponsive behavior, or crash failures. To work around this problem, set the UCX priority as:

- Run the `mpirun` command using following parameters:

```
-mca pml_ucx_priority 5
```

As a result, the OPEN MPI library is able to choose an alternative available transport layer over UCX.

(BZ#1866402)

**The Solarflare fails to create maximum number of virtual functions (VFs)**

The Solarflare NICs fail to create a maximum number of VFs due to insufficient resources. You can check the maximum number of VFs that a PCIe device can create in the `/sys/bus/pci/devices/PCI_ID/sriov_totalvfs` file. To workaround this problem, you can either adjust the number of VFs or the VF MSI interrupt value to a lower value, either from `Solarflare Boot Manager` on startup, or using Solarflare `sfboot` utility. The default VF MSI interrupt value is `8`.

- To adjust the VF MSI interrupt value using `sfboot`:

```
# sfboot vf-msix-limit=2
```

Note

Adjusting VF MSI interrupt value affects the VF performance.

For more information about parameters to be adjusted accordingly, see the `Solarflare Server Adapter user guide`.

(BZ#1971506)

**Memory allocation for `kdump` fails on the 64-bit ARM architectures**

On certain 64-bit ARM based systems, the firmware uses the non-contiguous memory allocation method, which reserves memory randomly at different scattered locations. Consequently, due to the unavailability of consecutive blocks of memory, the crash kernel cannot reserve memory space for the `kdump` mechanism.

To work around this problem, install the kernel version provided by RHEL 8.8 and later. The latest version of RHEL supports the `fallback` dump capture mechanism that helps to find a suitable memory region in the described scenario.

([BZ#2214235](https://bugzilla.redhat.com/show_bug.cgi?id=2214235))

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

(BZ#2214508)

## 10.9. File systems and storage

**Limitations of LVM `writecache`**

The `writecache` LVM caching method has the following limitations, which are not present in the `cache` method:

- You cannot name a `writecache` logical volume when using `pvmove` commands.
- You cannot use logical volumes with `writecache` in combination with thin pools or VDO.

The following limitation also applies to the `cache` method:

- You cannot resize a logical volume while `cache` or `writecache` is attached to it.

(JIRA:RHELPLAN-27987, [BZ#1798631](https://bugzilla.redhat.com/show_bug.cgi?id=1798631), BZ#1808012)

**XFS quota warnings are triggered too often**

Using the quota timer results in quota warnings triggering too often, which causes soft quotas to be enforced faster than they should. To work around this problem, do not use soft quotas, which will prevent triggering warnings. As a result, the amount of warning messages will not enforce soft quota limit anymore, respecting the configured timeout.

(BZ#2059262)

**LVM `mirror` devices that store a LUKS volume sometimes become unresponsive**

Mirrored LVM devices with a segment type of `mirror` that store a LUKS volume might become unresponsive under certain conditions. The unresponsive devices reject all I/O operations.

To work around the issue, Red Hat recommends that you use LVM RAID 1 devices with a segment type of `raid1` instead of `mirror` if you need to stack LUKS volumes on top of resilient software-defined storage.

The `raid1` segment type is the default RAID configuration type and replaces `mirror` as the recommended solution.

To convert `mirror` devices to `raid`, see [Converting a mirrored LVM device to a RAID1 logical volume](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_and_managing_logical_volumes/configuring-raid-logical-volumes_configuring-and-managing-logical-volumes#converting-a-mirrored-lvm-device-to-a-raid1-logical-volume_configuring-raid-logical-volumes).

(BZ#1730502)

**The `/boot` file system cannot be placed on LVM**

You cannot place the `/boot` file system on an LVM logical volume. This limitation exists for the following reasons:

- On EFI systems, the *EFI System Partition* conventionally serves as the `/boot` file system. The uEFI standard requires a specific GPT partition type and a specific file system type for this partition.
- RHEL 8 uses the *Boot Loader Specification* (BLS) for system boot entries. This specification requires that the `/boot` file system is readable by the platform firmware. On EFI systems, the platform firmware can read only the `/boot` configuration defined by the uEFI standard.
- The support for LVM logical volumes in the GRUB 2 boot loader is incomplete. Red Hat does not plan to improve the support because the number of use cases for the feature is decreasing due to standards such as uEFI and BLS.

Red Hat does not plan to support `/boot` on LVM. Instead, Red Hat provides tools for managing system snapshots and rollback that do not need the `/boot` file system to be placed on an LVM logical volume.

(BZ#1496229)

**LVM no longer allows creating volume groups with mixed block sizes**

LVM utilities such as `vgcreate` or `vgextend` no longer allow you to create volume groups (VGs) where the physical volumes (PVs) have different logical block sizes. LVM has adopted this change because file systems fail to mount if you extend the underlying logical volume (LV) with a PV of a different block size.

To re-enable creating VGs with mixed block sizes, set the `allow_mixed_block_sizes=1` option in the `lvm.conf` file.

([BZ#1768536](https://bugzilla.redhat.com/show_bug.cgi?id=1768536))

**Using Device mapper multipath with the NVMe/TCP driver causes system instability**

DM multipath is not supported with the NVMe/TCP driver. Using it causes sleeping functions in the kernel to be called in an atomic context, which then results in system instability.

To workaround the problem, enable native NVMe multipath. Do not use DM multipath tools. For RHEL 8, add the option `nvme_core.multipath=Y` to the kernel command line.

(BZ#2022359)

**The `blk-availability systemd` service deactivates complex device stacks**

In `systemd`, the default block deactivation code does not always handle complex stacks of virtual block devices correctly. In some configurations, virtual devices might not be removed during the shutdown, which causes error messages to be logged. To work around this problem, deactivate complex block device stacks by executing the following command:

```
# systemctl enable --now blk-availability.service
```

As a result, complex virtual device stacks are correctly deactivated during shutdown and do not produce error messages.

(BZ#2011699)

## 10.10. Dynamic programming languages, web and database servers

**`getpwnam()` might fail when called by a 32-bit application**

When a user of NIS uses a 32-bit application that calls the `getpwnam()` function, the call fails if the `nss_nis.i686` package is missing. To work around this problem, manually install the missing package by using the `yum install nss_nis.i686` command.

([BZ#1803161](https://bugzilla.redhat.com/show_bug.cgi?id=1803161))

**`MariaDB 10.5` does not warn about dropping a non-existent table when the `OQGraph` plug-in is enabled**

When the `OQGraph` storage engine plug-in is loaded to the `MariaDB 10.5` server, `MariaDB` does not warn about dropping a non-existent table. In particular, when the user attempts to drop a non-existent table using the `DROP TABLE` or `DROP TABLE IF EXISTS` SQL commands, `MariaDB` neither returns an error message nor logs a warning.

Note that the `OQGraph` plug-in is provided by the `mariadb-oqgraph-engine` package, which is not installed by default.

([BZ#1944653](https://bugzilla.redhat.com/show_bug.cgi?id=1944653))

**PAM plug-in version 1.0 does not work in `MariaDB`**

`MariaDB 10.3` provides the Pluggable Authentication Modules (PAM) plug-in version 1.0. `MariaDB 10.5` provides the plug-in versions 1.0 and 2.0, version 2.0 is the default.

The `MariaDB` PAM plug-in version 1.0 does not work in RHEL 8. To work around this problem, use the PAM plug-in version 2.0 provided by the `mariadb:10.5` module stream.

([BZ#1942330](https://bugzilla.redhat.com/show_bug.cgi?id=1942330))

**Symbol conflicts between OpenLDAP libraries might cause crashes in `httpd`**

When both the `libldap` and `libldap_r` libraries provided by OpenLDAP are loaded and used within a single process, symbol conflicts between these libraries might occur. Consequently, Apache `httpd` child processes using the PHP `ldap` extension might terminate unexpectedly if the `mod_security` or `mod_auth_openidc` modules are also loaded by the `httpd` configuration.

Since the RHEL 8.3 update to the Apache Portable Runtime (APR) library, you can work around the problem by setting the `APR_DEEPBIND` environment variable, which enables the use of the `RTLD_DEEPBIND` dynamic linker option when loading `httpd` modules. When the `APR_DEEPBIND` environment variable is enabled, crashes no longer occur in `httpd` configurations that load conflicting libraries.

(BZ#1819607)

## 10.11. Identity Management

**Windows Server 2008 R2 and earlier no longer supported**

In RHEL 8.4 and later, Identity Management (IdM) does not support establishing trust to Active Directory with Active Directory domain controllers running Windows Server 2008 R2 or earlier versions. RHEL IdM now requires SMB encryption when establishing the trust relationship, which is only available with Windows Server 2012 or later.

([BZ#1971061](https://bugzilla.redhat.com/show_bug.cgi?id=1971061))

**Using the `cert-fix` utility with the `--agent-uid pkidbuser` option breaks Certificate System**

Using the `cert-fix` utility with the `--agent-uid pkidbuser` option corrupts the LDAP configuration of Certificate System. As a consequence, Certificate System might become unstable and manual steps are required to recover the system.

([BZ#1729215](https://bugzilla.redhat.com/show_bug.cgi?id=1729215))

**The `/var/log/lastlog` sparse file on IdM hosts can cause performance problems**

During the IdM installation, a range of 200,000 UIDs from a total of 10,000 possible ranges is randomly selected and assigned. Selecting a random range in this way significantly reduces the probability of conflicting IDs in case you decide to merge two separate IdM domains in the future.

However, having high UIDs can create problems with the `/var/log/lastlog` file. For example, if a user with the UID of 1280000008 logs in to an IdM client, the local `/var/log/lastlog` file size increases to almost 400 GB. Although the actual file is sparse and does not use all that space, certain applications are not designed to identify sparse files by default and may require a specific option to handle them. For example, if the setup is complex and a backup and copy application does not handle sparse files correctly, the file is copied as if its size was 400 GB. This behavior can cause performance problems.

To work around this problem:

- In case of a standard package, refer to its documentation to identify the option that handles sparse files.
- In case of a custom application, ensure that it is able to manage sparse files such as `/var/log/lastlog` correctly.

(JIRA:RHELPLAN-59111)

**FIPS mode does not support using a shared secret to establish a cross-forest trust**

Establishing a cross-forest trust using a shared secret fails in FIPS mode because NTLMSSP authentication is not FIPS-compliant. To work around this problem, authenticate with an Active Directory (AD) administrative account when establishing a trust between an IdM domain with FIPS mode enabled and an AD domain.

([BZ#1924707](https://bugzilla.redhat.com/show_bug.cgi?id=1924707))

**FreeRADIUS server fails to run in FIPS mode**

By default, in FIPS mode, OpenSSL disables the use of the MD5 digest algorithm. As the RADIUS protocol requires MD5 to encrypt a secret between the RADIUS client and the RADIUS server, this causes the FreeRADIUS server to fail in FIPS mode.

To work around this problem, follow these steps:

**Procedure**

1.

Create the environment variable, `RADIUS_MD5_FIPS_OVERRIDE` for the `radiusd` service:

```
systemctl edit radiusd

[Service]
Environment=RADIUS_MD5_FIPS_OVERRIDE=1
```

2.

To apply the change, reload the `systemd` configuration and start the `radiusd` service:

```
# systemctl daemon-reload
# systemctl start radiusd
```

3.

To run FreeRADIUS in debug mode:

```
# RADIUS_MD5_FIPS_OVERRIDE=1 radiusd -X
```

Note that though FreeRADIUS can run in FIPS mode, this does not mean that it is FIPS compliant as it uses weak ciphers and functions when in FIPS mode.

For more information on configuring FreeRADIUS authentication in FIPS mode, see [How to configure FreeRADIUS authentication in FIPS mode](https://access.redhat.com/solutions/4650511).

([BZ#1958979](https://bugzilla.redhat.com/show_bug.cgi?id=1958979))

**Actions required when running Samba as a print server and updating from RHEL 8.4 and earlier**

With this update, the `samba` package no longer creates the `/var/spool/samba/` directory. If you use Samba as a print server and use `/var/spool/samba/` in the `[printers]` share to spool print jobs, SELinux prevents Samba users from creating files in this directory. Consequently, print jobs fail and the `auditd` service logs a `denied` message in `/var/log/audit/audit.log`. To avoid this problem after updating your system from 8.4 and earlier:

1. Search the `[printers]` share in the `/etc/samba/smb.conf` file.
2. If the share definition contains `path = /var/spool/samba/`, update the setting and set the `path` parameter to `/var/tmp/`.
3.

Restart the `smbd` service:

```
# systemctl restart smbd
```

If you newly installed Samba on RHEL 8.5 or later, no action is required. The default `/etc/samba/smb.conf` file provided by the `samba-common` package in this case already uses the `/var/tmp/` directory to spool print jobs.

(BZ#2009213)

**Downgrading `authselect` after the rebase to version 1.2.2 breaks system authentication**

The `authselect` package has been rebased to the latest upstream version `1.2.2`. Downgrading `authselect` is not supported and breaks system authentication for all users, including `root`.

If you downgraded the `authselect` package to `1.2.1` or earlier, perform the following steps to work around this problem:

1. At the GRUB boot screen, select `Red Hat Enterprise Linux` with the version of the kernel that you want to boot and press `e` to edit the entry.
2. Type `single` as a separate word at the end of the line that starts with `linux` and press `Ctrl+X` to start the boot process.
3. Upon booting in single-user mode, enter the root password.
4.

Restore authselect configuration using the following command:

```
# authselect select sssd --force
```

([BZ#1892761](https://bugzilla.redhat.com/show_bug.cgi?id=1892761))

**The `default` keyword for enabled ciphers in the NSS does not work in conjunction with other ciphers**

In Directory Server you can use the `default` keyword to refer to the default ciphers enabled in the network security services (NSS). However, if you want to enable the default ciphers and additional ones using the command line or web console, Directory Server fails to resolve the `default` keyword. As a consequence, the server enables only the additionally specified ciphers and logs the following error:

```
Security Initialization - SSL alert: Failed to set SSL cipher preference information: invalid ciphers <default,+__cipher_name__>: format is +cipher1,-cipher2... (Netscape Portable Runtime error 0 - no error)
```

As a workaround, specify all ciphers that are enabled by default in NSS including the ones you want to additionally enable.

([BZ#1817505](https://bugzilla.redhat.com/show_bug.cgi?id=1817505))

**Potential risk when using the default value for `ldap_id_use_start_tls` option**

When using `ldap://` without TLS for identity lookups, it can pose a risk for an attack vector. Particularly a man-in-the-middle (MITM) attack which could allow an attacker to impersonate a user by altering, for example, the UID or GID of an object returned in an LDAP search.

Currently, the SSSD configuration option to enforce TLS, `ldap_id_use_start_tls`, defaults to `false`. Ensure that your setup operates in a trusted environment and decide if it is safe to use unencrypted communication for `id_provider = ldap`. Note `id_provider = ad` and `id_provider = ipa` are not affected as they use encrypted connections protected by SASL and GSSAPI.

If it is not safe to use unencrypted communication, enforce TLS by setting the `ldap_id_use_start_tls` option to `true` in the `/etc/sssd/sssd.conf` file. The default behavior is planned to be changed in a future release of RHEL.

(JIRA:RHELPLAN-155168)

## 10.12. Desktop

**Disabling `flatpak` repositories from Software Repositories is not possible**

Currently, it is not possible to disable or remove `flatpak` repositories in the Software Repositories tool in the GNOME Software utility.

([BZ#1668760](https://bugzilla.redhat.com/show_bug.cgi?id=1668760))

**Generation 2 RHEL 8 virtual machines sometimes fail to boot on Hyper-V Server 2016 hosts**

When using RHEL 8 as the guest operating system on a virtual machine (VM) running on a Microsoft Hyper-V Server 2016 host, the VM in some cases fails to boot and returns to the GRUB boot menu. In addition, the following error is logged in the Hyper-V event log:

```
The guest operating system reported that it failed with the following error code: 0x1E
```

This error occurs due to a UEFI firmware bug on the Hyper-V host. To work around this problem, use Hyper-V Server 2019 or later as the host.

(BZ#1583445)

**Drag-and-drop does not work between desktop and applications**

Due to a bug in the `gnome-shell-extensions` package, the drag-and-drop functionality does not currently work between desktop and applications. Support for this feature will be added back in a future release.

([BZ#1717947](https://bugzilla.redhat.com/show_bug.cgi?id=1717947))

## 10.13. Graphics infrastructures

**`radeon` fails to reset hardware correctly**

The `radeon` kernel driver currently does not reset hardware in the kexec context correctly. Instead, `radeon` falls over, which causes the rest of the **kdump** service to fail.

To work around this problem, disable `radeon` in **kdump** by adding the following line to the `/etc/kdump.conf` file:

```
dracut_args --omit-drivers "radeon"
force_rebuild 1
```

Restart the machine and **kdump**. After starting **kdump**, the `force_rebuild 1` line may be removed from the configuration file.

Note that in this scenario, no graphics will be available during **kdump**, but **kdump** will work successfully.

(BZ#1694705)

**Multiple HDR displays on a single MST topology may not power on**

On systems using NVIDIA Turing GPUs with the `nouveau` driver, using a `DisplayPort` hub (such as a laptop dock) with multiple monitors which support HDR plugged into it may result in failure to turn on. This is due to the system erroneously thinking there is not enough bandwidth on the hub to support all of the displays.

(BZ#1812577)

**GUI in ESXi might crash due to low video memory**

The graphical user interface (GUI) on RHEL virtual machines (VMs) in the VMware ESXi 7.0.1 hypervisor with vCenter Server 7.0.1 requires a certain amount of video memory. If you connect multiple consoles or high-resolution monitors to the VM, the GUI requires at least 16 MB of video memory. If you start the GUI with less video memory, the GUI might terminate unexpectedly.

To work around the problem, configure the hypervisor to assign at least 16 MB of video memory to the VM. As a result, the GUI on the VM no longer crashes.

If you encounter this issue, Red Hat recommends that you report it to VMware.

See also the following VMware article: [VMs with high resolution VM console may experience a crash on ESXi 7.0.1 (83194)](https://kb.vmware.com/s/article/83194).

(BZ#1910358)

**VNC Viewer displays wrong colors with the 16-bit color depth on IBM Z**

The VNC Viewer application displays wrong colors when you connect to a VNC session on an IBM Z server with the 16-bit color depth.

To work around the problem, set the 24-bit color depth on the VNC server. With the `Xvnc` server, replace the `-depth 16` option with `-depth 24` in the `Xvnc` configuration.

As a result, VNC clients display the correct colors but use more network bandwidth with the server.

([BZ#1886147](https://bugzilla.redhat.com/show_bug.cgi?id=1886147))

**Unable to run graphical applications using `sudo` command**

When trying to run graphical applications as a user with elevated privileges, the application fails to open with an error message. The failure happens because `Xwayland` is restricted by the `Xauthority` file to use regular user credentials for authentication.

To work around this problem, use the `sudo -E` command to run graphical applications as a `root` user.

([BZ#1673073](https://bugzilla.redhat.com/show_bug.cgi?id=1673073))

**Hardware acceleration is not supported on ARM**

Built-in graphics drivers do not support hardware acceleration or the Vulkan API on the 64-bit ARM architecture.

To enable hardware acceleration or Vulkan on ARM, install the proprietary Nvidia driver.

(JIRA:RHELPLAN-57914)

## 10.14. The web console

**Removing USB host devices using the web console does not work as expected**

When you attach a USB device to a virtual machine (VM), the device number and bus number of the USB device might change after they are passed to the VM. As a consequence, using the web console to remove such devices fails due to the incorrect correlation of the device and bus numbers. To workaround this problem, remove the `<hostdev>` part of the USB device, from the VM’s XML configuration.

(JIRA:RHELPLAN-109067)

**Attaching multiple host devices using the web console does not work**

When you select multiple devices to attach to a virtual machine (VM) using the web console, only a single device is attached and the rest are ignored. To work around this problem, attach only one device at a time.

(JIRA:RHELPLAN-115603)

## 10.15. Red Hat Enterprise Linux System Roles

**Unable to manage `localhost` by using the `localhost` hostname in the playbook or inventory**

With the inclusion of the `ansible-core 2.12` package in RHEL, if you are running Ansible on the same host you manage your nodes, you cannot do it by using the `localhost` hostname in your playbook or inventory. This happens because `ansible-core 2.12` uses the `python38` module, and many of the libraries are missing, for example, `blivet` for the `storage` role, `gobject` for the `network` role. To workaround this problem, if you are already using the `localhost` hostname in your playbook or inventory, you can add a connection, by using `ansible_connection=local`, or by creating an inventory file that lists `localhost` with the `ansible_connection=local` option. With that, you are able to manage resources on `localhost`. For more details, see the article [RHEL System Roles playbooks fail when run on localhost](https://access.redhat.com/solutions/6726561).

([BZ#2041997](https://bugzilla.redhat.com/show_bug.cgi?id=2041997))

## 10.16. Virtualization

**Network traffic performance in virtual machines might be reduced**

In some cases, RHEL 8.6 guest virtual machines (VMs) have somewhat decreased performance when handling high levels of network traffic.

(BZ#2069047)

**Using a large number of queues might cause Windows virtual machines to fail**

Windows virtual machines (VMs) might fail when the virtual Trusted Platform Module (vTPM) device is enabled and the *multi-queue virtio-net* feature is configured to use more than 250 queues.

This problem is caused by a limitation in the vTPM device. The vTPM device has a hardcoded limit on the maximum number of opened file descriptors. Since multiple file descriptors are opened for every new queue, the internal vTPM limit can be exceeded, causing the VM to fail.

To work around this problem, choose one of the following two options:

- Keep the vTPM device enabled, but use less than 250 queues.
- Disable the vTPM device to use more than 250 queues.

([BZ#2020133](https://bugzilla.redhat.com/show_bug.cgi?id=2020133))

**Live post-copy migration of VMs with failover VFs does not work**

Currently, attempting to post-copy migrate a running virtual machine (VM) fails if the VM uses a device with the virtual function (VF) failover capability enabled. To work around the problem, use the standard migration type, rather than post-copy migration.

(BZ#2054656)

**Live migrating VMs to a RHEL 8.6 Intel host from an earlier minor version of RHEL 8 does not work**

Because the Intel Transactional Synchronization Extensions (TSX) feature has become deprecated, RHEL 8.6 hosts on Intel hardware no longer use the `hle` and `rtm` CPU flags. As a consequence, live migrating a virtual machine (VM) to a RHEL 8.6 host fails if the source host uses RHEL 8.5 or an earlier minor version of RHEL 8.

For more information on TSX deprecation, see the [Red Hat KnowledgeBase](https://access.redhat.com/solutions/6281961).

(BZ#2134184)

**The `Milan` VM CPU type is sometimes not available on AMD Milan systems**

On certain AMD Milan systems, the Enhanced REP MOVSB (`erms`) and Fast Short REP MOVSB (`fsrm`) feature flags are disabled in the BIOS by default. Consequently, the 'Milan' CPU type might not be available on these systems. In addition, VM live migration between Milan hosts with different feature flag settings might fail. To work around these problems, manually turn on `erms` and `fsrm` in the BIOS of your host.

(BZ#2077770)

**Attaching LUN devices to virtual machines using virtio-blk does not work**

The q35 machine type does not support transitional virtio 1.0 devices, and RHEL 8 therefore lacks support for features that were deprecated in virtio 1.0. In particular, it is not possible on a RHEL 8 host to send SCSI commands from virtio-blk devices. As a consequence, attaching a physical disk as a LUN device to a virtual machine fails when using the virtio-blk controller.

Note that physical disks can still be passed through to the guest operating system, but they should be configured with the `device='disk'` option rather than `device='lun'`.

(BZ#1777138)

**Virtual machines with `iommu_platform=on` fail to start on IBM POWER**

RHEL 8 currently does not support the `iommu_platform=on` parameter for virtual machines (VMs) on IBM POWER system. As a consequence, starting a VM with this parameter on IBM POWER hardware results in the VM becoming unresponsive during the boot process.

([BZ#1910848](https://bugzilla.redhat.com/show_bug.cgi?id=1910848))

**IBM POWER hosts may crash when using the `ibmvfc` driver**

When running RHEL 8 on a PowerVM logical partition (LPAR), a variety of errors may currently occur due to problems with the `ibmvfc` driver. As a consequence, the host’s kernel may panic under certain circumstances, such as:

- Using the Live Partition Mobility (LPM) feature
- Resetting a host adapter
- Using SCSI error handling (SCSI EH) functions

(BZ#1961722)

**Using `perf kvm record` on IBM POWER Systems can cause the VM to crash**

When using a RHEL 8 host on the little-endian variant of IBM POWER hardware, using the `perf kvm record` command to collect trace event samples for a KVM virtual machine (VM) in some cases results in the VM becoming unresponsive. This situation occurs when:

- The `perf` utility is used by an unprivileged user, and the `-p` option is used to identify the VM - for example `perf kvm record -e trace_cycles -p 12345`.
- The VM was started using the `virsh` shell.

To work around this problem, use the `perf kvm` utility with the `-i` option to monitor VMs that were created using the `virsh` shell. For example:

```
# perf kvm record -e trace_imc/trace_cycles/ -p <guest pid> -i
```

Note that when using the `-i` option, child tasks do not inherit counters, and threads will therefore not be monitored.

(BZ#1924016)

**Windows Server 2016 virtual machines with Hyper-V enabled fail to boot when using certain CPU models**

Currently, it is not possible to boot a virtual machine (VM) that uses Windows Server 2016 as the guest operating system, has the Hyper-V role enabled, and uses one of the following CPU models:

- **EPYC-IBPB**
- **EPYC**

To work around this problem, use the **EPYC-v3** CPU model, or manually enable the **xsaves** CPU flag for the VM.

(BZ#1942888)

**Migrating a POWER9 guest from a RHEL 7-ALT host to RHEL 8 fails**

Currently, migrating a POWER9 virtual machine from a RHEL 7-ALT host system to RHEL 8 becomes unresponsive with a `Migration status: active` status.

To work around this problem, disable Transparent Huge Pages (THP) on the RHEL 7-ALT host, which enables the migration to complete successfully.

(BZ#1741436)

**Using `virt-customize` sometimes causes `guestfs-firstboot` to fail**

After modifying a virtual machine (VM) disk image using the `virt-customize` utility, the `guestfs-firstboot` service in some cases fails due to incorrect SELinux permissions. This causes a variety of problems during VM startup, such as failing user creation or system registration.

To avoid this problem, add the `--selinux-relabel` option to the `virt-customize` command.

([BZ#1554735](https://bugzilla.redhat.com/show_bug.cgi?id=1554735))

**Deleting a forward interface from a macvtap virtual network resets all connection counts of this network**

Currently, deleting a forward interface from a `macvtap` virtual network with multiple forward interfaces also resets the connection status of the other forward interfaces of the network. As a consequence, the connection information in the live network XML is incorrect. Note, however, that this does not affect the functionality of the virtual network. To work around the issue, restart the `libvirtd` service on your host.

([BZ#1332758](https://bugzilla.redhat.com/show_bug.cgi?id=1332758))

**Virtual machines with SLOF fail to boot in netcat interfaces**

When using a netcat (`nc`) interface to access the console of a virtual machine (VM) that is currently waiting at the Slimline Open Firmware (SLOF) prompt, the user input is ignored and VM stays unresponsive. To work around this problem, use the `nc -C` option when connecting to the VM, or use a telnet interface instead.

(BZ#1974622)

**Attaching mediated devices to virtual machines in `virt-manager` in some cases fails**

The `virt-manager` application is currently able to detect mediated devices, but cannot recognize whether the device is active. As a consequence, attempting to attach an inactive mediated device to a running virtual machine (VM) using `virt-manager` fails. Similarly, attempting to create a new VM that uses an inactive mediated device fails with a `device not found` error.

To work around this issue, use the `virsh nodedev-start` or `mdevctl start` commands to activate the mediated device before using it in `virt-manager`.

([BZ#2026985](https://bugzilla.redhat.com/show_bug.cgi?id=2026985))

**RHEL 9 virtual machines fail to boot in POWER8 compatibility mode**

Currently, booting a virtual machine (VM) that runs RHEL 9 as its guest operating system fails if the VM also uses CPU configuration similar to the following:

```
<cpu mode="host-model">
<model>power8</model>
</cpu>
```

To work around this problem, do not use POWER8 compatibility mode in RHEL 9 VMs.

In addition, note that running RHEL 9 VMs is not possible on POWER8 hosts.

([BZ#2035158](https://bugzilla.redhat.com/show_bug.cgi?id=2035158))

**Virtual machines sometimes fail to start when using many virtio-blk disks**

Adding a large number of virtio-blk devices to a virtual machine (VM) may exhaust the number of interrupt vectors available in the platform. If this occurs, the VM’s guest OS fails to boot, and displays a `dracut-initqueue[392]: Warning: Could not boot` error.

([BZ#1719687](https://bugzilla.redhat.com/show_bug.cgi?id=1719687))

**Windows Server 2022 guests in some cases boot very slowly on AMD Milan**

Virtual machines (VMs) that use the Windows Server 2022 guest operating system and the `qemu64` CPU model currently take a very long time to boot on hosts with an AMD EPYC 7003 series processor (also known as `AMD Milan`).

To work work around the problem, do not use `qemu64` as the CPU model, because it is an unsupported setting for VMs in RHEL 8. For example, use the `host-model` CPU instead.

([BZ#2012373](https://bugzilla.redhat.com/show_bug.cgi?id=2012373))

**SMT CPU topology is not detected by VMs when using host passthrough mode on AMD EPYC**

When a virtual machine (VM) boots with the CPU host passthrough mode on an AMD EPYC host, the `TOPOEXT` CPU feature flag is not present. Consequently, the VM is not able to detect a virtual CPU topology with multiple threads per core. To work around this problem, boot the VM with the EPYC CPU model instead of host passthrough.

([BZ#1740002](https://bugzilla.redhat.com/show_bug.cgi?id=1740002))

## 10.17. RHEL in cloud environments

**SR-IOV performs suboptimally in ARM 64 RHEL 8 virtual machines on Azure**

Currently, SR-IOV networking devices have significantly lower throughout and higher latency than expected in ARM 64 RHEL 8 virtual machines (VMs) running on a Microsoft Azure platform.

(BZ#2068429)

**Setting static IP in a RHEL 8 virtual machine on a VMware host does not work**

Currently, when using RHEL 8 as a guest operating system of a virtual machine (VM) on a VMware host, the DatasourceOVF function does not work correctly. As a consequence, if you use the `cloud-init` utility to set the VM’s network to static IP and then reboot the VM, the VM’s network will be changed to DHCP.

([BZ#1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862))

**kdump sometimes does not start on Azure and Hyper-V**

On RHEL 8 guest operating systems hosted on the Microsoft Azure or Hyper-V hypervisors, starting the `kdump` kernel in some cases fails when post-exec notifiers are enabled.

To work around this problem, disable crash kexec post notifiers:

```
# echo N > /sys/module/kernel/parameters/crash_kexec_post_notifiers
```

(BZ#1865745)

**The SCSI host address sometimes changes when booting a Hyper-V VM with multiple guest disks**

Currently, when booting a RHEL 8 virtual machine (VM) on the Hyper-V hypervisor, the host portion of the *Host, Bus, Target, Lun* (HBTL) SCSI address in some cases changes. As a consequence, automated tasks set up with the HBTL SCSI identification or device node in the VM do not work consistently. This occurs if the VM has more than one disk or if the disks have different sizes.

To work around the problem, modify your kickstart files, using one of the following methods:

**Method 1: Use persistent identifiers for SCSI devices.**

You can use for example the following powershell script to determine the specific device identifiers:

```
# Output what the /dev/disk/by-id/<value> for the specified hyper-v virtual disk.
# Takes a single parameter which is the virtual disk file.
# Note: kickstart syntax works with and without the /dev/ prefix.
param (
[Parameter(Mandatory=$true)][string]$virtualdisk
)

$what = Get-VHD -Path $virtualdisk
$part = $what.DiskIdentifier.ToLower().split('-')

$p = $part[0]
$s0 = $p[6] + $p[7] + $p[4] + $p[5] + $p[2] + $p[3] + $p[0] + $p[1]

$p = $part[1]
$s1 = $p[2] + $p[3] + $p[0] + $p[1]

[string]::format("/dev/disk/by-id/wwn-0x60022480{0}{1}{2}", $s0, $s1, $part[4])
```

You can use this script on the hyper-v host, for example as follows:

```
PS C:\Users\Public\Documents\Hyper-V\Virtual hard disks> .\by-id.ps1 .\Testing_8\disk_3_8.vhdx
/dev/disk/by-id/wwn-0x60022480e00bc367d7fd902e8bf0d3b4
PS C:\Users\Public\Documents\Hyper-V\Virtual hard disks> .\by-id.ps1 .\Testing_8\disk_3_9.vhdx
/dev/disk/by-id/wwn-0x600224807270e09717645b1890f8a9a2
```

Afterwards, the disk values can be used in the kickstart file, for example as follows:

```
part / --fstype=xfs --grow --asprimary --size=8192 --ondisk=/dev/disk/by-id/wwn-0x600224807270e09717645b1890f8a9a2
part /home --fstype="xfs" --grow --ondisk=/dev/disk/by-id/wwn-0x60022480e00bc367d7fd902e8bf0d3b4
```

As these values are specific for each virtual disk, the configuration needs to be done for each VM instance. It may, therefore, be useful to use the `%include` syntax to place the disk information into a separate file.

**Method 2: Set up device selection by size.**

A kickstart file that configures disk selection based on size must include lines similar to the following:

```
...

# Disk partitioning information is supplied in a file to kick start
%include /tmp/disks

...

# Partition information is created during install using the %pre section
%pre --interpreter /bin/bash --log /tmp/ks_pre.log

# Dump whole SCSI/IDE disks out sorted from smallest to largest ouputting
# just the name
disks=(`lsblk -n -o NAME -l -b -x SIZE -d -I 8,3`) || exit 1

# We are assuming we have 3 disks which will be used
# and we will create some variables to represent
d0=${disks[0]}
d1=${disks[1]}
d2=${disks[2]}

echo "part /home --fstype="xfs" --ondisk=$d2 --grow" >> /tmp/disks
echo "part swap --fstype="swap" --ondisk=$d0 --size=4096" >> /tmp/disks
echo "part / --fstype="xfs" --ondisk=$d1 --grow" >> /tmp/disks
echo "part /boot --fstype="xfs" --ondisk=$d1 --size=1024" >> /tmp/disks

%end
```

(BZ#1906870)

**Starting a RHEL 8 virtual machine on AWS using `cloud-init` takes longer than expected**

Currently, initializing an EC2 instance of RHEL 8 using the `cloud-init` service on Amazon Web Services (AWS) takes an excessive amount of time. To avoid this problem, remove the `/etc/resolv.conf` file from the image you are using for VM creation before uploading the image to AWS.

(BZ#1862930)

## 10.18. Supportability

**The `getattachment` command fails to download multiple attachments**

The `getattachment` command is able to download only a single attachment, but fails to download multiple attachments.

As a workaround, you can download multiple attachments one by one by passing the case number and UUID for each attachment in the `getattachment` command.

([BZ#2064575](https://bugzilla.redhat.com/show_bug.cgi?id=2064575))

**`redhat-support-tool` does not work with the `FUTURE` crypto policy**

Because a cryptographic key used by a certificate on the Customer Portal API does not meet the requirements by the `FUTURE` system-wide cryptographic policy, the `redhat-support-tool` utility does not work with this policy level at the moment.

To work around this problem, use the `DEFAULT` crypto policy while connecting to the Customer Portal API.

([BZ#1802026](https://bugzilla.redhat.com/show_bug.cgi?id=1802026))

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

(BZ#2011413)

## 10.19. Containers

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

**Container images signed with a Beta GPG key can not be pulled**

Currently, when you try to pull RHEL Beta container images, `podman` exits with the error message: `Error: Source image rejected: None of the signatures were accepted`. The images fail to be pulled due to current builds being configured to not trust the RHEL Beta GPG keys by default.

As a workaround, ensure that the Red Hat Beta GPG key is stored on your local system and update the existing trust scope with the `podman image trust set` command for the appropriate beta namespace.

If you do not have the Beta GPG key stored locally, you can pull it by running the following command:

```
sudo wget -O /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-beta https://www.redhat.com/security/data/f21541eb.txt
```

To add the Beta GPG key as trusted to your namespace, use one of the following commands:

```
$ sudo podman image trust set -f /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-beta registry.access.redhat.com/*namespace*
```

and

```
$ sudo podman image trust set -f /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-beta registry.redhat.io/*namespace*
```

Replace *namespace* with *ubi9-beta* or *rhel9-beta*.

([BZ#2020301](https://bugzilla.redhat.com/show_bug.cgi?id=2020301))

# Chapter 11. Internationalization

## 11.1. Red Hat Enterprise Linux 8 international languages

Red Hat Enterprise Linux 8 supports the installation of multiple languages and the changing of languages based on your requirements.

- East Asian Languages - Japanese, Korean, Simplified Chinese, and Traditional Chinese.
- European Languages - English, German, Spanish, French, Italian, Portuguese, and Russian.

The following table lists the fonts and input methods provided for various major languages.

| Language | Default Font (Font Package) | Input Methods
|

English

|

dejavu-sans-fonts

|
|

French

|

dejavu-sans-fonts

|
|

German

|

dejavu-sans-fonts

|
|

Italian

|

dejavu-sans-fonts

|
|

Russian

|

dejavu-sans-fonts

|
|

Spanish

|

dejavu-sans-fonts

|
|

Portuguese

|

dejavu-sans-fonts

|
|

Simplified Chinese

|

google-noto-sans-cjk-ttc-fonts, google-noto-serif-cjk-ttc-fonts

|

ibus-libpinyin, libpinyin

|

Traditional Chinese

|

google-noto-sans-cjk-ttc-fonts, google-noto-serif-cjk-ttc-fonts

|

ibus-libzhuyin, libzhuyin

|

Japanese

|

google-noto-sans-cjk-ttc-fonts, google-noto-serif-cjk-ttc-fonts

|

ibus-kkc, libkkc

|

Korean

|

google-noto-sans-cjk-ttc-fonts, google-noto-serif-cjk-ttc-fonts

|

ibus-hangul, libhangul

## 11.2. Notable changes to internationalization in RHEL 8

RHEL 8 introduces the following changes to internationalization compared to RHEL 7:

- Support for the **Unicode 11** computing industry standard has been added.
- Internationalization is distributed in multiple packages, which allows for smaller footprint installations. For more information, see [Using langpacks](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/assembly_using-langpacks_configuring-basic-system-settings).
- A number of `glibc` locales have been synchronized with Unicode Common Locale Data Repository (CLDR).

# Appendix A. List of tickets by component

Bugzilla and JIRA IDs are listed in this document for reference. Bugzilla bugs that are publicly accessible include a link to the ticket.

| Component | Tickets
|

`389-ds-base`

|

[BZ#2033398](https://bugzilla.redhat.com/show_bug.cgi?id=2033398), [BZ#2016014](https://bugzilla.redhat.com/show_bug.cgi?id=2016014), [BZ#1817505](https://bugzilla.redhat.com/show_bug.cgi?id=1817505), [BZ#1780842](https://bugzilla.redhat.com/show_bug.cgi?id=1780842)

|

`NetworkManager`

|

[BZ#1996617](https://bugzilla.redhat.com/show_bug.cgi?id=1996617), [BZ#2001563](https://bugzilla.redhat.com/show_bug.cgi?id=2001563), [BZ#2079849](https://bugzilla.redhat.com/show_bug.cgi?id=2079849), [BZ#1920398](https://bugzilla.redhat.com/show_bug.cgi?id=1920398)

|

`SLOF`

|

[BZ#1910848](https://bugzilla.redhat.com/show_bug.cgi?id=1910848)

|

`accel-config`

|

BZ#1843266

|

`anaconda`

|

[BZ#1990145](https://bugzilla.redhat.com/show_bug.cgi?id=1990145), [BZ#2050140](https://bugzilla.redhat.com/show_bug.cgi?id=2050140), [BZ#1914955](https://bugzilla.redhat.com/show_bug.cgi?id=1914955), [BZ#1929105](https://bugzilla.redhat.com/show_bug.cgi?id=1929105)

|

`ansible-collection-microsoft-sql`

|

[BZ#2038256](https://bugzilla.redhat.com/show_bug.cgi?id=2038256), [BZ#2057651](https://bugzilla.redhat.com/show_bug.cgi?id=2057651)

|

`apr`

|

BZ#1819607

|

`audit`

|

[BZ#1906065](https://bugzilla.redhat.com/show_bug.cgi?id=1906065), [BZ#1939406](https://bugzilla.redhat.com/show_bug.cgi?id=1939406), [BZ#1921658](https://bugzilla.redhat.com/show_bug.cgi?id=1921658), BZ#1927884

|

`authselect`

|

[BZ#1892761](https://bugzilla.redhat.com/show_bug.cgi?id=1892761)

|

`bind9.16`

|

BZ#1873486

|

`bind`

|

[BZ#2013993](https://bugzilla.redhat.com/show_bug.cgi?id=2013993)

|

`brltty`

|

[BZ#2008197](https://bugzilla.redhat.com/show_bug.cgi?id=2008197)

|

`certmonger`

|

[BZ#1577570](https://bugzilla.redhat.com/show_bug.cgi?id=1577570)

|

`clevis`

|

[BZ#1949289](https://bugzilla.redhat.com/show_bug.cgi?id=1949289), BZ#2018292

|

`cloud-init`

|

BZ#2023940, BZ#2026587, [BZ#1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862)

|

`cockpit`

|

[BZ#1666722](https://bugzilla.redhat.com/show_bug.cgi?id=1666722)

|

`coreutils`

|

[BZ#2030661](https://bugzilla.redhat.com/show_bug.cgi?id=2030661)

|

`corosync-qdevice`

|

[BZ#1784200](https://bugzilla.redhat.com/show_bug.cgi?id=1784200)

|

`crash`

|

[BZ#1906482](https://bugzilla.redhat.com/show_bug.cgi?id=1906482)

|

`createrepo_c`

|

[BZ#1992209](https://bugzilla.redhat.com/show_bug.cgi?id=1992209), BZ#1973588

|

`crypto-policies`

|

BZ#2020295, [BZ#2023734](https://bugzilla.redhat.com/show_bug.cgi?id=2023734), [BZ#2023744](https://bugzilla.redhat.com/show_bug.cgi?id=2023744), [BZ#1919155](https://bugzilla.redhat.com/show_bug.cgi?id=1919155), [BZ#1660839](https://bugzilla.redhat.com/show_bug.cgi?id=1660839)

|

`cups-container`

|

BZ#1913715

|

`cups`

|

[BZ#2032965](https://bugzilla.redhat.com/show_bug.cgi?id=2032965)

|

`device-mapper-multipath`

|

[BZ#2008101](https://bugzilla.redhat.com/show_bug.cgi?id=2008101), BZ#2009624, BZ#2011699

|

`distribution`

|

BZ#1657927

|

`dmidecode`

|

BZ#2027665

|

`dnf-plugins-core`

|

[BZ#1868047](https://bugzilla.redhat.com/show_bug.cgi?id=1868047)

|

`dnf`

|

[BZ#1986657](https://bugzilla.redhat.com/show_bug.cgi?id=1986657)

|

`ec2-images`

|

BZ#1862930

|

`edk2`

|

BZ#1741615, BZ#1935497

|

`fapolicyd`

|

[BZ#1939379](https://bugzilla.redhat.com/show_bug.cgi?id=1939379), [BZ#2054741](https://bugzilla.redhat.com/show_bug.cgi?id=2054741)

|

`fence-agents`

|

[BZ#1977588](https://bugzilla.redhat.com/show_bug.cgi?id=1977588), BZ#1775847

|

`fido-device-onboard`

|

BZ#1989930

|

`firewalld`

|

BZ#1980206, [BZ#1871860](https://bugzilla.redhat.com/show_bug.cgi?id=1871860)

|

`freeradius`

|

[BZ#2030173](https://bugzilla.redhat.com/show_bug.cgi?id=2030173), [BZ#1958979](https://bugzilla.redhat.com/show_bug.cgi?id=1958979)

|

`galera`

|

[BZ#2042306](https://bugzilla.redhat.com/show_bug.cgi?id=2042306)

|

`gcc`

|

[BZ#1996862](https://bugzilla.redhat.com/show_bug.cgi?id=1996862)

|

`gdb`

|

BZ#2012818, BZ#1853140

|

`glibc`

|

[BZ#1934162](https://bugzilla.redhat.com/show_bug.cgi?id=1934162), [BZ#2007327](https://bugzilla.redhat.com/show_bug.cgi?id=2007327), [BZ#2023420](https://bugzilla.redhat.com/show_bug.cgi?id=2023420), BZ#1929928, [BZ#2000374](https://bugzilla.redhat.com/show_bug.cgi?id=2000374)

|

`gnome-shell-extensions`

|

[BZ#1751336](https://bugzilla.redhat.com/show_bug.cgi?id=1751336), [BZ#1717947](https://bugzilla.redhat.com/show_bug.cgi?id=1717947)

|

`gnome-software`

|

[BZ#1668760](https://bugzilla.redhat.com/show_bug.cgi?id=1668760)

|

`gnutls`

|

BZ#1628553

|

`golang`

|

BZ#2014088

|

`grafana-pcp`

|

[BZ#1993149](https://bugzilla.redhat.com/show_bug.cgi?id=1993149)

|

`grafana`

|

[BZ#1993214](https://bugzilla.redhat.com/show_bug.cgi?id=1993214)

|

`grub2`

|

BZ#1583445

|

`hostapd`

|

BZ#2016946

|

`initscripts`

|

[BZ#1875485](https://bugzilla.redhat.com/show_bug.cgi?id=1875485)

|

`ipa`

|

[BZ#1731484](https://bugzilla.redhat.com/show_bug.cgi?id=1731484), [BZ#1924707](https://bugzilla.redhat.com/show_bug.cgi?id=1924707), [BZ#1664719](https://bugzilla.redhat.com/show_bug.cgi?id=1664719), [BZ#1664718](https://bugzilla.redhat.com/show_bug.cgi?id=1664718)

|

`js-d3-flame-graph`

|

[BZ#1993194](https://bugzilla.redhat.com/show_bug.cgi?id=1993194)

|

`kdump-anaconda-addon`

|

[BZ#2086100](https://bugzilla.redhat.com/show_bug.cgi?id=2086100)

|

`kernel`

|

BZ#1953926, BZ#2068429, BZ#1910885, BZ#2040171, BZ#2022903, BZ#2036863, BZ#1979382, BZ#1949614, BZ#1983635, BZ#1964761, BZ#2069047, BZ#2054656, BZ#1868526, BZ#1694705, BZ#1730502, BZ#1609288, BZ#1602962, BZ#1865745, BZ#1906870, BZ#1924016, BZ#1942888, BZ#1812577, BZ#1910358, BZ#1930576, BZ#2046396, BZ#1793389, BZ#1654962, BZ#1940674, BZ#1971506, BZ#2022359, BZ#2059262, BZ#1605216, BZ#1519039, BZ#1627455, BZ#1501618, BZ#1633143, BZ#1814836, BZ#1696451, BZ#1348508, BZ#1837187, BZ#1904496, BZ#1660337, BZ#1905243, BZ#1878207, BZ#1665295, BZ#1871863, BZ#1569610, BZ#1794513

|

`kexec-tools`

|

BZ#2004000

|

`krb5`

|

[BZ#1877991](https://bugzilla.redhat.com/show_bug.cgi?id=1877991)

|

`libcap`

|

[BZ#1950187](https://bugzilla.redhat.com/show_bug.cgi?id=1950187), [BZ#2032813](https://bugzilla.redhat.com/show_bug.cgi?id=2032813)

|

`libffi`

|

[BZ#1875340](https://bugzilla.redhat.com/show_bug.cgi?id=1875340)

|

`libgnome-keyring`

|

BZ#1607766

|

`libguestfs`

|

[BZ#1554735](https://bugzilla.redhat.com/show_bug.cgi?id=1554735)

|

`libreswan`

|

BZ#2017352, [BZ#1989050](https://bugzilla.redhat.com/show_bug.cgi?id=1989050)

|

`libseccomp`

|

[BZ#2019893](https://bugzilla.redhat.com/show_bug.cgi?id=2019893)

|

`libselinux-python-2.8-module`

|

BZ#1666328

|

`libssh`

|

[BZ#1896651](https://bugzilla.redhat.com/show_bug.cgi?id=1896651)

|

`libvirt`

|

BZ#2014369, BZ#1664592, [BZ#1332758](https://bugzilla.redhat.com/show_bug.cgi?id=1332758), BZ#1528684

|

`llvm-toolset`

|

BZ#2001133

|

`log4j-2-module`

|

BZ#1937468

|

`lsvpd`

|

BZ#1993557

|

`lvm2`

|

BZ#1496229, [BZ#1768536](https://bugzilla.redhat.com/show_bug.cgi?id=1768536)

|

`make`

|

[BZ#2004246](https://bugzilla.redhat.com/show_bug.cgi?id=2004246)

|

`mariadb`

|

[BZ#1944653](https://bugzilla.redhat.com/show_bug.cgi?id=1944653), [BZ#1942330](https://bugzilla.redhat.com/show_bug.cgi?id=1942330)

|

`mesa`

|

[BZ#1886147](https://bugzilla.redhat.com/show_bug.cgi?id=1886147)

|

`net-snmp`

|

[BZ#1908331](https://bugzilla.redhat.com/show_bug.cgi?id=1908331)

|

`nfs-utils`

|

BZ#1592011

|

`nftables`

|

[BZ#2047821](https://bugzilla.redhat.com/show_bug.cgi?id=2047821)

|

`nginx-1.20-module`

|

[BZ#1991787](https://bugzilla.redhat.com/show_bug.cgi?id=1991787)

|

`nispor`

|

BZ#1848817

|

`nmstate`

|

[BZ#2003976](https://bugzilla.redhat.com/show_bug.cgi?id=2003976), [BZ#2004006](https://bugzilla.redhat.com/show_bug.cgi?id=2004006)

|

`nss_nis`

|

[BZ#1803161](https://bugzilla.redhat.com/show_bug.cgi?id=1803161)

|

`nss`

|

[BZ#1817533](https://bugzilla.redhat.com/show_bug.cgi?id=1817533), BZ#1645153

|

`opencryptoki`

|

BZ#1984993

|

`opencv`

|

[BZ#2007780](https://bugzilla.redhat.com/show_bug.cgi?id=2007780), [BZ#1886310](https://bugzilla.redhat.com/show_bug.cgi?id=1886310)

|

`openmpi`

|

BZ#1866402

|

`opensc`

|

[BZ#1947025](https://bugzilla.redhat.com/show_bug.cgi?id=1947025)

|

`openscap`

|

[BZ#1970529](https://bugzilla.redhat.com/show_bug.cgi?id=1970529), [BZ#2041781](https://bugzilla.redhat.com/show_bug.cgi?id=2041781)

|

`openssh`

|

BZ#1926103, [BZ#2015828](https://bugzilla.redhat.com/show_bug.cgi?id=2015828), BZ#2044354

|

`openssl`

|

BZ#1810911

|

`osbuild-composer`

|

[BZ#1951936](https://bugzilla.redhat.com/show_bug.cgi?id=1951936), [BZ#2056451](https://bugzilla.redhat.com/show_bug.cgi?id=2056451)

|

`oscap-anaconda-addon`

|

[BZ#1834716](https://bugzilla.redhat.com/show_bug.cgi?id=1834716), [BZ#2075508](https://bugzilla.redhat.com/show_bug.cgi?id=2075508), [BZ#1843932](https://bugzilla.redhat.com/show_bug.cgi?id=1843932), BZ#1665082

|

`pacemaker`

|

[BZ#1082146](https://bugzilla.redhat.com/show_bug.cgi?id=1082146), BZ#1470834, [BZ#1376538](https://bugzilla.redhat.com/show_bug.cgi?id=1376538)

|

`pcp`

|

[BZ#1991763](https://bugzilla.redhat.com/show_bug.cgi?id=1991763), BZ#1629455

|

`pcs`

|

BZ#1990784, [BZ#1936833](https://bugzilla.redhat.com/show_bug.cgi?id=1936833), BZ#1619620, BZ#1847102, BZ#1851335

|

`pcsc-lite`

|

[BZ#1928154](https://bugzilla.redhat.com/show_bug.cgi?id=1928154), [BZ#2014641](https://bugzilla.redhat.com/show_bug.cgi?id=2014641)

|

`perl`

|

[BZ#2021471](https://bugzilla.redhat.com/show_bug.cgi?id=2021471)

|

`php`

|

BZ#1978356

|

`pki-core`

|

[BZ#1729215](https://bugzilla.redhat.com/show_bug.cgi?id=1729215), BZ#1628987

|

`pmdk-1_fileformat_v6-module`

|

BZ#2009889

|

`podman`

|

JIRA:RHELPLAN-92741, JIRA:RHELPLAN-108830, JIRA:RHELPLAN-77238

|

`policycoreutils`

|

[BZ#1731501](https://bugzilla.redhat.com/show_bug.cgi?id=1731501)

|

`postfix`

|

[BZ#1711885](https://bugzilla.redhat.com/show_bug.cgi?id=1711885)

|

`powerpc-utils`

|

BZ#2028690, BZ#2022225

|

`pykickstart`

|

BZ#1637872

|

`qemu-kvm`

|

[BZ#1982993](https://bugzilla.redhat.com/show_bug.cgi?id=1982993), [BZ#2004416](https://bugzilla.redhat.com/show_bug.cgi?id=2004416), BZ#1662007, [BZ#2020133](https://bugzilla.redhat.com/show_bug.cgi?id=2020133), [BZ#2012373](https://bugzilla.redhat.com/show_bug.cgi?id=2012373), [BZ#1740002](https://bugzilla.redhat.com/show_bug.cgi?id=1740002), [BZ#1719687](https://bugzilla.redhat.com/show_bug.cgi?id=1719687), BZ#1651994

|

`rear`

|

BZ#2048454, [BZ#2049091](https://bugzilla.redhat.com/show_bug.cgi?id=2049091), [BZ#2035939](https://bugzilla.redhat.com/show_bug.cgi?id=2035939), BZ#1868421, [BZ#2083301](https://bugzilla.redhat.com/show_bug.cgi?id=2083301)

|

`redhat-support-tool`

|

[BZ#2018194](https://bugzilla.redhat.com/show_bug.cgi?id=2018194), [BZ#2018195](https://bugzilla.redhat.com/show_bug.cgi?id=2018195), BZ#1767195, [BZ#2064575](https://bugzilla.redhat.com/show_bug.cgi?id=2064575), [BZ#1802026](https://bugzilla.redhat.com/show_bug.cgi?id=1802026)

|

`restore`

|

BZ#1997366

|

`rhel-system-roles`

|

[BZ#1967321](https://bugzilla.redhat.com/show_bug.cgi?id=1967321), [BZ#2040038](https://bugzilla.redhat.com/show_bug.cgi?id=2040038), [BZ#2041627](https://bugzilla.redhat.com/show_bug.cgi?id=2041627), [BZ#2034908](https://bugzilla.redhat.com/show_bug.cgi?id=2034908), [BZ#1979714](https://bugzilla.redhat.com/show_bug.cgi?id=1979714), [BZ#2005727](https://bugzilla.redhat.com/show_bug.cgi?id=2005727), [BZ#2006231](https://bugzilla.redhat.com/show_bug.cgi?id=2006231), [BZ#2021678](https://bugzilla.redhat.com/show_bug.cgi?id=2021678), [BZ#2021683](https://bugzilla.redhat.com/show_bug.cgi?id=2021683), [BZ#2047504](https://bugzilla.redhat.com/show_bug.cgi?id=2047504), [BZ#2040812](https://bugzilla.redhat.com/show_bug.cgi?id=2040812), [BZ#2064388](https://bugzilla.redhat.com/show_bug.cgi?id=2064388), [BZ#2058655](https://bugzilla.redhat.com/show_bug.cgi?id=2058655), [BZ#2058772](https://bugzilla.redhat.com/show_bug.cgi?id=2058772), [BZ#2029605](https://bugzilla.redhat.com/show_bug.cgi?id=2029605), [BZ#2057172](https://bugzilla.redhat.com/show_bug.cgi?id=2057172), [BZ#2049747](https://bugzilla.redhat.com/show_bug.cgi?id=2049747), BZ#1854988, [BZ#1893743](https://bugzilla.redhat.com/show_bug.cgi?id=1893743), [BZ#1993379](https://bugzilla.redhat.com/show_bug.cgi?id=1993379), [BZ#1993311](https://bugzilla.redhat.com/show_bug.cgi?id=1993311), [BZ#2021661](https://bugzilla.redhat.com/show_bug.cgi?id=2021661), [BZ#2016514](https://bugzilla.redhat.com/show_bug.cgi?id=2016514), [BZ#1985022](https://bugzilla.redhat.com/show_bug.cgi?id=1985022), [BZ#2016511](https://bugzilla.redhat.com/show_bug.cgi?id=2016511), [BZ#2010327](https://bugzilla.redhat.com/show_bug.cgi?id=2010327), [BZ#2012316](https://bugzilla.redhat.com/show_bug.cgi?id=2012316), [BZ#2031521](https://bugzilla.redhat.com/show_bug.cgi?id=2031521), [BZ#2054364](https://bugzilla.redhat.com/show_bug.cgi?id=2054364), [BZ#2054363](https://bugzilla.redhat.com/show_bug.cgi?id=2054363), [BZ#2008931](https://bugzilla.redhat.com/show_bug.cgi?id=2008931), BZ#1695634, [BZ#1897565](https://bugzilla.redhat.com/show_bug.cgi?id=1897565), [BZ#2054365](https://bugzilla.redhat.com/show_bug.cgi?id=2054365), [BZ#1932678](https://bugzilla.redhat.com/show_bug.cgi?id=1932678), [BZ#2057656](https://bugzilla.redhat.com/show_bug.cgi?id=2057656), [BZ#2022458](https://bugzilla.redhat.com/show_bug.cgi?id=2022458), [BZ#2057645](https://bugzilla.redhat.com/show_bug.cgi?id=2057645), [BZ#2057661](https://bugzilla.redhat.com/show_bug.cgi?id=2057661), [BZ#2021685](https://bugzilla.redhat.com/show_bug.cgi?id=2021685), [BZ#2006081](https://bugzilla.redhat.com/show_bug.cgi?id=2006081)

|

`rig`

|

BZ#1888705

|

`rpm-ostree`

|

[BZ#2032594](https://bugzilla.redhat.com/show_bug.cgi?id=2032594)

|

`rpm`

|

[BZ#1940895](https://bugzilla.redhat.com/show_bug.cgi?id=1940895), [BZ#1688849](https://bugzilla.redhat.com/show_bug.cgi?id=1688849)

|

`rsyslog`

|

[BZ#1947907](https://bugzilla.redhat.com/show_bug.cgi?id=1947907), [BZ#1679512](https://bugzilla.redhat.com/show_bug.cgi?id=1679512), JIRA:RHELPLAN-10431

|

`rteval`

|

[BZ#2012285](https://bugzilla.redhat.com/show_bug.cgi?id=2012285)

|

`rust-toolset`

|

BZ#2002883

|

`samba`

|

[BZ#2013596](https://bugzilla.redhat.com/show_bug.cgi?id=2013596), BZ#2009213, JIRA:RHELPLAN-13195, Jira:RHELDOCS-16612

|

`scap-security-guide`

|

[BZ#1983061](https://bugzilla.redhat.com/show_bug.cgi?id=1983061), [BZ#2053587](https://bugzilla.redhat.com/show_bug.cgi?id=2053587), [BZ#2023569](https://bugzilla.redhat.com/show_bug.cgi?id=2023569), BZ#1990736, [BZ#2002850](https://bugzilla.redhat.com/show_bug.cgi?id=2002850), [BZ#2000264](https://bugzilla.redhat.com/show_bug.cgi?id=2000264), [BZ#2058033](https://bugzilla.redhat.com/show_bug.cgi?id=2058033), [BZ#2030966](https://bugzilla.redhat.com/show_bug.cgi?id=2030966), [BZ#1884687](https://bugzilla.redhat.com/show_bug.cgi?id=1884687), [BZ#1993826](https://bugzilla.redhat.com/show_bug.cgi?id=1993826), [BZ#1956972](https://bugzilla.redhat.com/show_bug.cgi?id=1956972), [BZ#2014485](https://bugzilla.redhat.com/show_bug.cgi?id=2014485), [BZ#2021802](https://bugzilla.redhat.com/show_bug.cgi?id=2021802), [BZ#2028428](https://bugzilla.redhat.com/show_bug.cgi?id=2028428), [BZ#1858866](https://bugzilla.redhat.com/show_bug.cgi?id=1858866), [BZ#1750755](https://bugzilla.redhat.com/show_bug.cgi?id=1750755), [BZ#2038977](https://bugzilla.redhat.com/show_bug.cgi?id=2038977)

|

`scap-workbench`

|

[BZ#2051890](https://bugzilla.redhat.com/show_bug.cgi?id=2051890)

|

`selinux-policy`

|

[BZ#1860443](https://bugzilla.redhat.com/show_bug.cgi?id=1860443), BZ#1461914

|

`sos`

|

BZ#1873185, BZ#2011413

|

`spice`

|

BZ#1849563

|

`sssd`

|

[BZ#2015070](https://bugzilla.redhat.com/show_bug.cgi?id=2015070), [BZ#1947671](https://bugzilla.redhat.com/show_bug.cgi?id=1947671)

|

`strace`

|

[BZ#2038992](https://bugzilla.redhat.com/show_bug.cgi?id=2038992)

|

`subscription-manager`

|

[BZ#2000883](https://bugzilla.redhat.com/show_bug.cgi?id=2000883), [BZ#2049441](https://bugzilla.redhat.com/show_bug.cgi?id=2049441)

|

`texinfo`

|

[BZ#2022201](https://bugzilla.redhat.com/show_bug.cgi?id=2022201)

|

`udica`

|

[BZ#1763210](https://bugzilla.redhat.com/show_bug.cgi?id=1763210)

|

`usbguard`

|

[BZ#2000000](https://bugzilla.redhat.com/show_bug.cgi?id=2000000), [BZ#1963271](https://bugzilla.redhat.com/show_bug.cgi?id=1963271)

|

`vdo`

|

[BZ#1949163](https://bugzilla.redhat.com/show_bug.cgi?id=1949163)

|

`virt-manager`

|

BZ#1995125, [BZ#2026985](https://bugzilla.redhat.com/show_bug.cgi?id=2026985)

|

`wayland`

|

[BZ#1673073](https://bugzilla.redhat.com/show_bug.cgi?id=1673073)

|

`xfsdump`

|

BZ#2020494

|

`xorg-x11-server`

|

BZ#1698565

|

other

|

[BZ#1839151](https://bugzilla.redhat.com/show_bug.cgi?id=1839151), [BZ#1780124](https://bugzilla.redhat.com/show_bug.cgi?id=1780124), BZ#2089409, JIRA:RHELPLAN-100359, JIRA:RHELPLAN-103147, JIRA:RHELPLAN-103146, JIRA:RHELPLAN-79161, [BZ#2046325](https://bugzilla.redhat.com/show_bug.cgi?id=2046325), JIRA:RHELPLAN-108438, JIRA:RHELPLAN-100175, [BZ#2083036](https://bugzilla.redhat.com/show_bug.cgi?id=2083036), JIRA:RHELPLAN-102505, [BZ#2062117](https://bugzilla.redhat.com/show_bug.cgi?id=2062117), JIRA:RHELPLAN-75169, JIRA:RHELPLAN-100174, JIRA:RHELPLAN-101137, JIRA:RHELPLAN-57941, JIRA:RHELPLAN-101133, JIRA:RHELPLAN-101138, JIRA:RHELPLAN-95126, JIRA:RHELPLAN-103855, JIRA:RHELPLAN-103579, BZ#2025814, BZ#2077770, BZ#1777138, BZ#1640697, BZ#1697896, [BZ#1971061](https://bugzilla.redhat.com/show_bug.cgi?id=1971061), BZ#1959020, BZ#1961722, BZ#1659609, [BZ#1687900](https://bugzilla.redhat.com/show_bug.cgi?id=1687900), BZ#1757877, BZ#1741436, JIRA:RHELPLAN-59111, JIRA:RHELPLAN-27987, JIRA:RHELPLAN-34199, JIRA:RHELPLAN-57914, JIRA:RHELPLAN-96940, BZ#1974622, [BZ#2020301](https://bugzilla.redhat.com/show_bug.cgi?id=2020301), BZ#2028361, [BZ#2041997](https://bugzilla.redhat.com/show_bug.cgi?id=2041997), [BZ#2035158](https://bugzilla.redhat.com/show_bug.cgi?id=2035158), JIRA:RHELPLAN-109067, JIRA:RHELPLAN-115603, BZ#1690207, JIRA:RHELPLAN-1212, BZ#1559616, [BZ#1889737](https://bugzilla.redhat.com/show_bug.cgi?id=1889737), JIRA:RHELPLAN-14047, [BZ#1769727](https://bugzilla.redhat.com/show_bug.cgi?id=1769727), JIRA:RHELPLAN-27394, JIRA:RHELPLAN-27737, [BZ#1906489](https://bugzilla.redhat.com/show_bug.cgi?id=1906489), JIRA:RHELPLAN-100039, BZ#1642765, JIRA:RHELPLAN-10304, BZ#1646541, BZ#1647725, [BZ#1932222](https://bugzilla.redhat.com/show_bug.cgi?id=1932222), [BZ#1686057](https://bugzilla.redhat.com/show_bug.cgi?id=1686057), [BZ#1748980](https://bugzilla.redhat.com/show_bug.cgi?id=1748980), JIRA:RHELPLAN-71200, BZ#1827628, JIRA:RHELPLAN-45858, [BZ#1871025](https://bugzilla.redhat.com/show_bug.cgi?id=1871025), [BZ#1871953](https://bugzilla.redhat.com/show_bug.cgi?id=1871953), BZ#1874892, BZ#1916296, JIRA:RHELPLAN-100400, [BZ#1926114](https://bugzilla.redhat.com/show_bug.cgi?id=1926114), BZ#1904251, [BZ#2011208](https://bugzilla.redhat.com/show_bug.cgi?id=2011208), JIRA:RHELPLAN-59825, [BZ#1920624](https://bugzilla.redhat.com/show_bug.cgi?id=1920624), JIRA:RHELPLAN-70700, [BZ#1929173](https://bugzilla.redhat.com/show_bug.cgi?id=1929173), JIRA:RHELPLAN-85066, [BZ#2006665](https://bugzilla.redhat.com/show_bug.cgi?id=2006665), JIRA:RHELPLAN-98983, BZ#2009113, [BZ#1958250](https://bugzilla.redhat.com/show_bug.cgi?id=1958250), [BZ#2038929](https://bugzilla.redhat.com/show_bug.cgi?id=2038929), [BZ#2029338](https://bugzilla.redhat.com/show_bug.cgi?id=2029338), [BZ#2061288](https://bugzilla.redhat.com/show_bug.cgi?id=2061288), [BZ#2060759](https://bugzilla.redhat.com/show_bug.cgi?id=2060759), BZ#2055826, [BZ#2059626](https://bugzilla.redhat.com/show_bug.cgi?id=2059626)

# Appendix B. Revision history

`0.2-7`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the module on Providing Feedback on RHEL Documentation.

`0.2-6`

Fri Oct 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-16861 (Containers).

`0.2-5`

Fri September 8 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a deprecated functionality release note JIRA:RHELDOCS-16612 (Samba).
- Updated the Providing feedback on Red Hat documentation section.

`0.2-4`

Tue September 05 2023, Jaroslav Klech (jklech@redhat.com)

- Fixed an ordered list for known issue BZ#2169382 (Networking).

`0.2-3`

Thu August 24 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a known issue BZ#2214508 (Kernel).

`0.2-2`

Fri August 4 2023, Lenka Špačková (lspackova@redhat.com)

- Fixed section for BZ#2225332.

`0.2-1`

Tue August 1 2023, Lenka Špačková (lspackova@redhat.com)

- Added deprecated functionality BZ#2225332.
- Improved abstract.

`0.2-0`

Tue Aug 01 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added deprecated functionality JIRA:RHELPLAN-147538 (The web console).

`0.1-9`

Thu Jun 29 2023, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Added a Technology Preview BZ#1570255 (Kernel).

`0.1-8`

Fri Jun 16 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a known issue BZ#2214235 (Kernel).

`0.1-7`

Wed May 10 2023, Jaroslav Klech (jklech@redhat.com)

- Added a known issue BZ#2169382 (Networking).

`0.1-6`

Thu Apr 27 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue JIRA:RHELPLAN-155168 (Identity Management).

`0.1-5`

Thu Apr 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Fixed 2 broken links in DFs and KIs.

`0.1-4`

Thu Mar 2 2023, Lucie Vařáková (lvarakova@redhat.com)

- Updated a new feature BZ#2089409 (Kernel).

`0.1-4`

Tue Jan 24 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a known issue BZ#2115791 (RHEL in cloud environments).

`0.1-3`

Thu Dec 08 2022, Marc Muehlfeld (mmuehlfeld@redhat.com)

- Added a known issue BZ#2132754 (Networking).

`0.1-2`

Tue Nov 08 2022, Lucie Vařáková (lvarakova@redhat.com)

- Added new features JIRA:RHELPLAN-137623 and BZ#2130912 (Containers).
- Added a Technology Preview JIRA:RHELPLAN-137622 (Containers).
- Added a known issue BZ#2134184 (Virtualization).

`0.1-1`

Wed Sep 07 2022, Lucie Vařáková (lvarakova@redhat.com)

- Added bug fix BZ#2096256 (Networking).
- Other minor updates.

`0.1-0`

Fri Aug 19 2022, Lucie Vařáková (lvarakova@redhat.com)

- Added bug fix BZ#2108316 (Identity Management).

`0.0-9`

Fri Aug 05 2022, Lucie Vařáková (lvarakova@redhat.com)

- Added known issue BZ#2114981 (Security).

`0.0-8`

Wed Aug 03 2022, Lenka Špačková (lspackova@redhat.com)

- Added known issue BZ#2095764 (Software management).

`0.0-7`

Fri Jul 22 2022, Lucie Vařáková (lvarakova@redhat.com)

- Added bug fix BZ#2020494 (File systems and storage).
- Added known issue BZ#2054656 (Virtualization).
- Other minor updates.

`0.0-6`

Mon Jul 11 2022, Lenka Špačková (lspackova@redhat.com)

- Added bug fix BZ#2056451 (Installer and image creation).
- Added bug fix BZ#2051890 (Security).
- Other minor updates.

`0.0-5`

Jun 08 2022, Lucie Vařáková (lmanasko@redhat.com)

- Added new feature BZ#2089409 (Kernel).

`0.0-4`

May 31 2022, Lucie Vařáková (lmanasko@redhat.com)

- Added known issues BZ#2075508 (Security) and BZ#2077770 (Virtualization).
- Added Technology Previews BZ#1989930 (RHEL for Edge) and JIRA:RHELPLAN-108438 (The web console).
- Added information about the in-place upgrade from RHEL 8 to RHEL 9 to the In-place upgrade and OS conversion section.
- Other minor updates.

`0.0-3`

May 18 2022, Lucie Maňásková (lmanasko@redhat.com)

- Added new feature BZ#2049441 (The web console).
- Added known issues BZ#2086100 (Kernel) and BZ#2020133 (Virtualization).
- Other small updates.

`0.0-2`

May 16 2022, Lucie Maňásková (lmanasko@redhat.com)

- Added bug fix BZ#2014369 (Virtualization).
- Added known issue BZ#1554735 (Virtualization).
- Other small updates.

`0.0-1`

May 11 2022, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.6 Release Notes.

`0.0-0`

Mar 30 2022, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.6 Beta Release Notes.

# Legal Notice

Copyright © 2023 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.
