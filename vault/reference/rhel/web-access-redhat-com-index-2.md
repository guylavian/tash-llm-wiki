---
title: "8.1 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-2
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.1_release_notes/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge 8.2. Notable changes to internationalization in RHEL 8 RHEL 8 introduces the following changes to internationalization compared to RHEL 7: - Support for the **Unicode 11** computing industry standard has been added. -"
---

# 8.1 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.1_release_notes/index (capture: 2023-12-03, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.1_release_notes/index (RHEL 8 documentation (html-single), fetched 2023-12-03)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

## 8.2. Notable changes to internationalization in RHEL 8

RHEL 8 introduces the following changes to internationalization compared to RHEL 7:

- Support for the **Unicode 11** computing industry standard has been added.
- Internationalization is distributed in multiple packages, which allows for smaller footprint installations. For more information, see [Using langpacks](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/assembly_using-langpacks_configuring-basic-system-settings).
- The `glibc` package updates for multiple locales are now synchronized with the Common Locale Data Repository (CLDR).

# Appendix A. List of tickets by component

| Component | Tickets
|

`NetworkManager-libreswan`

|

[BZ#1697329](https://bugzilla.redhat.com/show_bug.cgi?id=1697329)

|

`anaconda`

|

BZ#1628653, BZ#1673901, [BZ#1671047](https://bugzilla.redhat.com/show_bug.cgi?id=1671047), [BZ#1689909](https://bugzilla.redhat.com/show_bug.cgi?id=1689909), [BZ#1689194](https://bugzilla.redhat.com/show_bug.cgi?id=1689194), BZ#1584145, BZ#1637472, BZ#1696609, [BZ#1672405](https://bugzilla.redhat.com/show_bug.cgi?id=1672405), BZ#1687747, BZ#1745064, BZ#1659400, BZ#1655523

|

`audit`

|

[BZ#1730382](https://bugzilla.redhat.com/show_bug.cgi?id=1730382)

|

`authselect`

|

[BZ#1657295](https://bugzilla.redhat.com/show_bug.cgi?id=1657295)

|

`bcc`

|

[BZ#1667043](https://bugzilla.redhat.com/show_bug.cgi?id=1667043)

|

`binutils`

|

BZ#1618748, BZ#1644391, BZ#1525406, BZ#1659437

|

`bpftrace`

|

BZ#1687802

|

`chrony`

|

[BZ#1685469](https://bugzilla.redhat.com/show_bug.cgi?id=1685469)

|

`cloud-init`

|

BZ#1641190, BZ#1666961

|

`cockpit-appstream`

|

[BZ#1658847](https://bugzilla.redhat.com/show_bug.cgi?id=1658847)

|

`cockpit`

|

BZ#1631905, [BZ#1678956](https://bugzilla.redhat.com/show_bug.cgi?id=1678956), [BZ#1657752](https://bugzilla.redhat.com/show_bug.cgi?id=1657752), [BZ#1678473](https://bugzilla.redhat.com/show_bug.cgi?id=1678473), [BZ#1666722](https://bugzilla.redhat.com/show_bug.cgi?id=1666722)

|

`corosync`

|

BZ#1693491

|

`criu`

|

BZ#1689746

|

`crypto-policies`

|

[BZ#1678661](https://bugzilla.redhat.com/show_bug.cgi?id=1678661), [BZ#1660839](https://bugzilla.redhat.com/show_bug.cgi?id=1660839)

|

`cryptsetup`

|

[BZ#1676622](https://bugzilla.redhat.com/show_bug.cgi?id=1676622)

|

`distribution`

|

BZ#1685191, BZ#1657927

|

`dnf-plugins-core`

|

BZ#1722093

|

`dnsmasq`

|

BZ#1549507

|

`dyninst`

|

BZ#1648441

|

`elfutils`

|

BZ#1683705

|

`enscript`

|

[BZ#1664366](https://bugzilla.redhat.com/show_bug.cgi?id=1664366)

|

`fapolicyd`

|

BZ#1673323

|

`freeradius`

|

[BZ#1685546](https://bugzilla.redhat.com/show_bug.cgi?id=1685546)

|

`frr`

|

BZ#1657029

|

`gcc-toolset-9`

|

BZ#1685482

|

`gcc`

|

[BZ#1680182](https://bugzilla.redhat.com/show_bug.cgi?id=1680182)

|

`gdb`

|

BZ#1669953, BZ#1187581

|

`gdm`

|

[BZ#1678627](https://bugzilla.redhat.com/show_bug.cgi?id=1678627)

|

`glibc`

|

[BZ#1663035](https://bugzilla.redhat.com/show_bug.cgi?id=1663035), [BZ#1701605](https://bugzilla.redhat.com/show_bug.cgi?id=1701605), BZ#1651283, BZ#1577438

|

`gnome-shell-extensions`

|

[BZ#1717947](https://bugzilla.redhat.com/show_bug.cgi?id=1717947)

|

`gnome-shell`

|

[BZ#1704360](https://bugzilla.redhat.com/show_bug.cgi?id=1704360)

|

`gnome-software`

|

[BZ#1668760](https://bugzilla.redhat.com/show_bug.cgi?id=1668760)

|

`gnutls`

|

BZ#1628553

|

`grub2`

|

BZ#1583445, BZ#1723501

|

`initial-setup`

|

BZ#1676439

|

`ipa`

|

[BZ#1665051](https://bugzilla.redhat.com/show_bug.cgi?id=1665051), JIRA:RHELPLAN-15036, [BZ#1664719](https://bugzilla.redhat.com/show_bug.cgi?id=1664719), [BZ#1664718](https://bugzilla.redhat.com/show_bug.cgi?id=1664718), [BZ#1719767](https://bugzilla.redhat.com/show_bug.cgi?id=1719767)

|

`ipset`

|

[BZ#1683711](https://bugzilla.redhat.com/show_bug.cgi?id=1683711), [BZ#1683713](https://bugzilla.redhat.com/show_bug.cgi?id=1683713), BZ#1649090

|

`iptables`

|

[BZ#1658734](https://bugzilla.redhat.com/show_bug.cgi?id=1658734), BZ#1676968

|

`kernel-rt`

|

[BZ#1678887](https://bugzilla.redhat.com/show_bug.cgi?id=1678887)

|

`kernel`

|

BZ#1647723, BZ#1656787, BZ#1649087, BZ#1721386, BZ#1564427, BZ#1686755, BZ#1664969, BZ#1714111, BZ#1712272, BZ#1646810, BZ#1728519, BZ#1721961, BZ#1654962, BZ#1635295, BZ#1706541, BZ#1666538, BZ#1685894, BZ#1643980, BZ#1602962, BZ#1697310, BZ#1593711, BZ#1649647, BZ#1153521, BZ#1694705, BZ#1698297, BZ#1348508, BZ#1748451, BZ#1743456, BZ#1708456, BZ#1710480, BZ#1634343, BZ#1652222, BZ#1687459, BZ#1571628, BZ#1571534, BZ#1685552, BZ#1685427, BZ#1663281, BZ#1664359, BZ#1677215, BZ#1659399, BZ#1665717, BZ#1581898, BZ#1519039, BZ#1627455, BZ#1501618, BZ#1401552, BZ#1495358, BZ#1633143, BZ#1503672, BZ#1505999, BZ#1570255, BZ#1696451, BZ#1665295, BZ#1658840, BZ#1660627, BZ#1569610

|

`kexec-tools`

|

BZ#1662911, BZ#1750278, BZ#1520209, BZ#1710288

|

`keycloak-httpd-client-install`

|

BZ#1553890

|

`kmod-kvdo`

|

[BZ#1696492](https://bugzilla.redhat.com/show_bug.cgi?id=1696492), [BZ#1737639](https://bugzilla.redhat.com/show_bug.cgi?id=1737639)

|

`kpatch`

|

BZ#1763780

|

`libcacard`

|

BZ#1615840

|

`libdnf`

|

BZ#1697472

|

`libgnome-keyring`

|

BZ#1607766

|

`libselinux-python-2.8-module`

|

BZ#1666328

|

`libsemanage`

|

[BZ#1672638](https://bugzilla.redhat.com/show_bug.cgi?id=1672638)

|

`libssh`

|

BZ#1610883

|

`libstoragemgmt`

|

BZ#1626415

|

`libvirt`

|

BZ#1664592, BZ#1526548, BZ#1528684

|

`linuxptp`

|

BZ#1677217, BZ#1685467

|

`lorax`

|

[BZ#1663950](https://bugzilla.redhat.com/show_bug.cgi?id=1663950), [BZ#1709594](https://bugzilla.redhat.com/show_bug.cgi?id=1709594), [BZ#1689140](https://bugzilla.redhat.com/show_bug.cgi?id=1689140)

|

`lvm2`

|

BZ#1649086

|

`mariadb-10.3-module`

|

BZ#1657053

|

`mutter`

|

BZ#1737553

|

`nfs-utils`

|

BZ#1668026, BZ#1592011

|

`nginx`

|

[BZ#1668717](https://bugzilla.redhat.com/show_bug.cgi?id=1668717), BZ#1690292

|

`nmstate`

|

BZ#1674456

|

`nss`

|

[BZ#1724250](https://bugzilla.redhat.com/show_bug.cgi?id=1724250), BZ#1645153

|

`openmpi`

|

BZ#1717289

|

`openscap`

|

BZ#1642373, BZ#1618489, BZ#1646197, [BZ#1718826](https://bugzilla.redhat.com/show_bug.cgi?id=1718826), [BZ#1709429](https://bugzilla.redhat.com/show_bug.cgi?id=1709429)

|

`openssh`

|

[BZ#1683295](https://bugzilla.redhat.com/show_bug.cgi?id=1683295), BZ#1671262, BZ#1651763, [BZ#1744108](https://bugzilla.redhat.com/show_bug.cgi?id=1744108), [BZ#1691045](https://bugzilla.redhat.com/show_bug.cgi?id=1691045)

|

`openssl`

|

[BZ#1685470](https://bugzilla.redhat.com/show_bug.cgi?id=1685470), [BZ#1681178](https://bugzilla.redhat.com/show_bug.cgi?id=1681178), [BZ#1749068](https://bugzilla.redhat.com/show_bug.cgi?id=1749068)

|

`oscap-anaconda-addon`

|

[BZ#1674001](https://bugzilla.redhat.com/show_bug.cgi?id=1674001), BZ#1691305

|

`pacemaker`

|

[BZ#1715426](https://bugzilla.redhat.com/show_bug.cgi?id=1715426)

|

`pcp`

|

[BZ#1685302](https://bugzilla.redhat.com/show_bug.cgi?id=1685302)

|

`pcs`

|

BZ#1619620

|

`perl-IO-Socket-SSL`

|

BZ#1632600

|

`perl-Net-SSLeay`

|

BZ#1632597

|

`perl-Socket`

|

[BZ#1699793](https://bugzilla.redhat.com/show_bug.cgi?id=1699793)

|

`php-7.2-module`

|

[BZ#1670386](https://bugzilla.redhat.com/show_bug.cgi?id=1670386)

|

`php`

|

[BZ#1653109](https://bugzilla.redhat.com/show_bug.cgi?id=1653109)

|

`pki-core`

|

[BZ#1695302](https://bugzilla.redhat.com/show_bug.cgi?id=1695302), [BZ#1673296](https://bugzilla.redhat.com/show_bug.cgi?id=1673296), [BZ#1729215](https://bugzilla.redhat.com/show_bug.cgi?id=1729215)

|

`pykickstart`

|

BZ#1637872

|

`python-ply`

|

[BZ#1747490](https://bugzilla.redhat.com/show_bug.cgi?id=1747490)

|

`python-wheel`

|

BZ#1731526

|

`python3`

|

[BZ#1731424](https://bugzilla.redhat.com/show_bug.cgi?id=1731424)

|

`qemu-kvm`

|

[BZ#1619884](https://bugzilla.redhat.com/show_bug.cgi?id=1619884), [BZ#1689216](https://bugzilla.redhat.com/show_bug.cgi?id=1689216), BZ#1651474, [BZ#1740002](https://bugzilla.redhat.com/show_bug.cgi?id=1740002), [BZ#1719687](https://bugzilla.redhat.com/show_bug.cgi?id=1719687), BZ#1651994

|

`redhat-support-tool`

|

[BZ#1688274](https://bugzilla.redhat.com/show_bug.cgi?id=1688274)

|

`rhel-system-roles-sap`

|

BZ#1660832

|

`rhel-system-roles`

|

BZ#1691966

|

`rng-tools`

|

[BZ#1692435](https://bugzilla.redhat.com/show_bug.cgi?id=1692435)

|

`rpm`

|

[BZ#1688849](https://bugzilla.redhat.com/show_bug.cgi?id=1688849)

|

`rsyslog`

|

JIRA:RHELPLAN-10431, BZ#1659383, [BZ#1679512](https://bugzilla.redhat.com/show_bug.cgi?id=1679512), BZ#1614181

|

`rt-tests`

|

[BZ#1686494](https://bugzilla.redhat.com/show_bug.cgi?id=1686494), [BZ#1707505](https://bugzilla.redhat.com/show_bug.cgi?id=1707505), [BZ#1666351](https://bugzilla.redhat.com/show_bug.cgi?id=1666351)

|

`ruby-2.6-module`

|

BZ#1672575

|

`s390utils`

|

BZ#1750326

|

`samba`

|

BZ#1638001, JIRA:RHELPLAN-13195

|

`scap-security-guide`

|

[BZ#1741455](https://bugzilla.redhat.com/show_bug.cgi?id=1741455), [BZ#1754919](https://bugzilla.redhat.com/show_bug.cgi?id=1754919), [BZ#1750755](https://bugzilla.redhat.com/show_bug.cgi?id=1750755), [BZ#1718839](https://bugzilla.redhat.com/show_bug.cgi?id=1718839)

|

`scap-workbench`

|

BZ#1640715

|

`selinux-policy`

|

BZ#1673269, BZ#1671241, BZ#1683642, BZ#1641631, BZ#1746398, [BZ#1673107](https://bugzilla.redhat.com/show_bug.cgi?id=1673107), BZ#1684103, BZ#1673056

|

`setools`

|

[BZ#1672631](https://bugzilla.redhat.com/show_bug.cgi?id=1672631)

|

`setup`

|

[BZ#1663556](https://bugzilla.redhat.com/show_bug.cgi?id=1663556)

|

`squashfs-tools`

|

BZ#1716278

|

`sssd`

|

BZ#1448094, BZ#1081046, [BZ#1657665](https://bugzilla.redhat.com/show_bug.cgi?id=1657665), [BZ#1652562](https://bugzilla.redhat.com/show_bug.cgi?id=1652562), [BZ#1669407](https://bugzilla.redhat.com/show_bug.cgi?id=1669407), BZ#1447945, BZ#1382750, BZ#1754871

|

`subscription-manager`

|

[BZ#1674337](https://bugzilla.redhat.com/show_bug.cgi?id=1674337)

|

`systemd`

|

[BZ#1658691](https://bugzilla.redhat.com/show_bug.cgi?id=1658691), [BZ#1686892](https://bugzilla.redhat.com/show_bug.cgi?id=1686892), BZ#1640802

|

`systemtap`

|

[BZ#1675740](https://bugzilla.redhat.com/show_bug.cgi?id=1675740)

|

`tpm2-abrmd-selinux`

|

BZ#1642000

|

`tpm2-tools`

|

[BZ#1664498](https://bugzilla.redhat.com/show_bug.cgi?id=1664498)

|

`tuned`

|

[BZ#1685585](https://bugzilla.redhat.com/show_bug.cgi?id=1685585)

|

`udica`

|

[BZ#1763210](https://bugzilla.redhat.com/show_bug.cgi?id=1763210), BZ#1673643

|

`valgrind`

|

BZ#1683715

|

`vdo`

|

[BZ#1669534](https://bugzilla.redhat.com/show_bug.cgi?id=1669534)

|

`virt-manager`

|

BZ#1677019

|

`virtio-win`

|

[BZ#1223668](https://bugzilla.redhat.com/show_bug.cgi?id=1223668)

|

`xorg-x11-drv-qxl`

|

BZ#1642887

|

`xorg-x11-server`

|

BZ#1687489, BZ#1698565

|

other

|

BZ#1640697, BZ#1623712, BZ#1745507, BZ#1659609, BZ#1697896, [BZ#1732726](https://bugzilla.redhat.com/show_bug.cgi?id=1732726), JIRA:RHELPLAN-2542, JIRA:RHELPLAN-13066, JIRA:RHELPLAN-13074, BZ#1731502, BZ#1649493, [BZ#1718422](https://bugzilla.redhat.com/show_bug.cgi?id=1718422), JIRA:RHELPLAN-7109, JIRA:RHELPLAN-13068, JIRA:RHELPLAN-13960, JIRA:RHELPLAN-13649, JIRA:RHELPLAN-12811, [BZ#1766186](https://bugzilla.redhat.com/show_bug.cgi?id=1766186), BZ#1741531, [BZ#1721683](https://bugzilla.redhat.com/show_bug.cgi?id=1721683), BZ#1690207, JIRA:RHELPLAN-1212, BZ#1559616, [BZ#1699825](https://bugzilla.redhat.com/show_bug.cgi?id=1699825), JIRA:RHELPLAN-14047, [BZ#1769727](https://bugzilla.redhat.com/show_bug.cgi?id=1769727), BZ#1642765, JIRA:RHELPLAN-10304, BZ#1646541, BZ#1647725, [BZ#1686057](https://bugzilla.redhat.com/show_bug.cgi?id=1686057), [BZ#1748980](https://bugzilla.redhat.com/show_bug.cgi?id=1748980)

# Appendix B. Revision History

`0.4-0`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the module on Providing Feedback on RHEL Documentation.

`0.3-0`

Tue Nov 7 2023, Gabriela Fialová (gfialova@redhat.com)

- Fix broken links.

`0.2-9`

Fri Oct 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-16861 (Containers).

`0.2-8`

Thu Apr 27 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue JIRA:RHELPLAN-155168 (Identity Management).

`0.2-7`

Fri Apr 29 2022, Lenka Špačková (lspackova@redhat.com)

- Updated Deprecated functionality introduction.
- Fixed typo in BZ#1605216.
- Fixed broken links.

`0.2-6`

Thu Dec 23 2021, Lenka Špačková (lspackova@redhat.com)

- Added information about the Soft-RoCE driver, `rdma_rxe`, to Technology Previews BZ#1605216 and Deprecated Functionality BZ#1878207 (Kernel).

`0.2-5`

Thu Aug 19 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added the Package management with YUM/DNF to the Distribution chapter.

`0.2-4`

Fri May 21 2021, Lenka Špačková (lspackova@redhat.com)

- Updated information about OS conversion in Overview.

`0.2-3`

Tue Apr 06 2021, Lenka Špačková (lspackova@redhat.com)

- Improved the list of supported architectures.

`0.2-2`

Thu Feb 25 2021, Lenka Špačková (lspackova@redhat.com)

- Fixed CentOS Linux name.

`0.2-1`

Thu Feb 04 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added a known issue (Virtualization).

`0.2-0`

Thu Jan 28 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New Features chapter.
- Updated the Technology Previews chapter.

`0.1-9`

Thu Dec 10 2020, Lenka Špačková (lspackova@redhat.com)

- Added information about handling AD GPOs in SSSD to New features (Identity Management).

`0.1-8`

Tue Dec 01, 2020 Lucie Maňásková (lmanasko@redhat.com)

- Added a bug fix for issue with `fapolicyd` (Security).

`0.1-7`

Fri Oct 30 2020, Lenka Špačková (lspackova@redhat.com)

- Updated Application Streams description in the Repositories section.

`0.1-6`

Tue Sep 15 2020, Jaroslav Klech (jklech@redhat.com)

- Added a known issue to the kernel section.

`0.1-5`

Tue Apr 28 2020, Lenka Špačková (lspackova@redhat.com)

- Updated information about in-place upgrades in Overview.

`0.1-4`

Thu Apr 09 2020, Lenka Špačková (lspackova@redhat.com)

- Added two known issues (Security).
- Unified commands for installing modules.

`0.1-3`

Tue Mar 31 2020, Lenka Špačková (lspackova@redhat.com)

- Added a new feature related to `pcs`.

`0.1-2`

Fri Mar 27 2020, Lucie Maňásková (lmanasko@redhat.com)

- Moved an incorrectly placed Technology Preview description to the correct chapter.

`0.1-1`

Fri Mar 20 2020, Lenka Špačková (lspackova@redhat.com)

- Updated a command for installing the `jmc:rhel8` module.

`0.1-0`

Thu Mar 12 2020, Lenka Špačková (lspackova@redhat.com)

- Updated information on RHEL System Roles.

`0.0-9`

Fri Mar 06 2020, Jaroslav Klech (jklech@redhat.com)

- Provided Important Changes to External Kernel Parameters and New Drivers chapters.

`0.0-8`

Wed Feb 12 2020, Jaroslav Klech (jklech@redhat.com)

- Provided a complete kernel version to Architectures and New Features chapters.

`0.0-7`

Tue Feb 04 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.1.1 Release Notes.

`0.0-6`

Thu Jan 23 2020, Lucie Maňásková (lmanasko@redhat.com)

- Updated the Technology Previews section.

`0.0-5`

Fri Dec 20 2019, Lucie Maňásková (lmanasko@redhat.com)

- Added a note about `rhel-system-roles-sap` rebase to version 1.1.1 (System Roles).
- Added a note that `subscription-manager` now reports the role, usage, and add-on values (Subscription Management).
- Updated notes related to **Extended Berkeley Packet Filter (eBPF)** (Kernel).

`0.0-4`

Tue Dec 03 2019, Lucie Maňásková (lmanasko@redhat.com)

- Added a Known Issue related to `fadump` (Kernel).

`0.0-3`

Tue Nov 26 2019, Lucie Maňásková (lmanasko@redhat.com)

- Updated the Bug Fixes section.
- Updated the Technology Previews section.
- Added a Known Issue related to `irqpoll` (Kernel).

`0.0-2`

Thu Nov 14 2019, Lucie Maňásková (lmanasko@redhat.com)

- Added a note that TIPC now has full support.
- Added a note that `bcc-tool` is now supported on x86_64 architectures only.
- Updated Overview with information about live patching for kernel, `kpatch`.
- Updated the the Technology Previews section.

`0.0-1`

Tue Nov 05 2019, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.1 Release Notes.

`0.0-0`

Wed Jul 24 2019, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.1 Beta Release Notes.

# Legal Notice

Copyright © 2023 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.
