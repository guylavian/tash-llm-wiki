---
title: "8.2 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-4
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.2_release_notes/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge 6.2. Notable changes to internationalization in RHEL 8 RHEL 8 introduces the following changes to internationalization compared to RHEL 7: - Support for the **Unicode 11** computing industry standard has been added. -"
---

# 8.2 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.2_release_notes/index (capture: 2024-06-17, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.2_release_notes/index (RHEL 8 documentation (html-single), fetched 2024-06-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

## 6.2. Notable changes to internationalization in RHEL 8

RHEL 8 introduces the following changes to internationalization compared to RHEL 7:

- Support for the **Unicode 11** computing industry standard has been added.
- Internationalization is distributed in multiple packages, which allows for smaller footprint installations. For more information, see [Using langpacks](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/assembly_using-langpacks_configuring-basic-system-settings).
- The `glibc` package updates for multiple locales are now synchronized with the Common Locale Data Repository (CLDR).

# Appendix A. List of tickets by component

Bugzilla and JIRA IDs are listed in this document for reference. Bugzilla bugs that are publicly accessible include a link to the ticket.

| Component | Tickets
|

`389-ds-base`

|

[BZ#1715406](https://bugzilla.redhat.com/show_bug.cgi?id=1715406), [BZ#1748016](https://bugzilla.redhat.com/show_bug.cgi?id=1748016), [BZ#1790259](https://bugzilla.redhat.com/show_bug.cgi?id=1790259), [BZ#1748994](https://bugzilla.redhat.com/show_bug.cgi?id=1748994), [BZ#1739718](https://bugzilla.redhat.com/show_bug.cgi?id=1739718)

|

`NetworkManager`

|

BZ#1626348

|

`anaconda`

|

[BZ#1747382](https://bugzilla.redhat.com/show_bug.cgi?id=1747382), BZ#1637472, BZ#1748756, BZ#1649359, BZ#1715303, BZ#1696609, [BZ#1672405](https://bugzilla.redhat.com/show_bug.cgi?id=1672405), BZ#1687747, BZ#1745064, BZ#1659400, BZ#1821192, [BZ#1822880](https://bugzilla.redhat.com/show_bug.cgi?id=1822880), BZ#1823578, BZ#1748281, [BZ#1746391](https://bugzilla.redhat.com/show_bug.cgi?id=1746391)

|

`audit`

|

[BZ#1757986](https://bugzilla.redhat.com/show_bug.cgi?id=1757986)

|

`authselect`

|

[BZ#1657295](https://bugzilla.redhat.com/show_bug.cgi?id=1657295)

|

`bind`

|

BZ#1564443, [BZ#1664863](https://bugzilla.redhat.com/show_bug.cgi?id=1664863), [BZ#1704328](https://bugzilla.redhat.com/show_bug.cgi?id=1704328)

|

`binutils`

|

[BZ#1777002](https://bugzilla.redhat.com/show_bug.cgi?id=1777002), BZ#1618748

|

`buildah-container`

|

[BZ#1627898](https://bugzilla.redhat.com/show_bug.cgi?id=1627898)

|

`clevis`

|

[BZ#1766526](https://bugzilla.redhat.com/show_bug.cgi?id=1766526), BZ#1564559, BZ#1436780, [BZ#1784524](https://bugzilla.redhat.com/show_bug.cgi?id=1784524)

|

`cloud-init`

|

BZ#1641190, BZ#1666961

|

`cockpit-appstream`

|

[BZ#1676506](https://bugzilla.redhat.com/show_bug.cgi?id=1676506)

|

`cockpit`

|

[BZ#1678465](https://bugzilla.redhat.com/show_bug.cgi?id=1678465), [BZ#1754163](https://bugzilla.redhat.com/show_bug.cgi?id=1754163), [BZ#1666722](https://bugzilla.redhat.com/show_bug.cgi?id=1666722)

|

`container-tools-rhel8-module`

|

[BZ#1784267](https://bugzilla.redhat.com/show_bug.cgi?id=1784267)

|

`corosync-qdevice`

|

[BZ#1784200](https://bugzilla.redhat.com/show_bug.cgi?id=1784200)

|

`createrepo_c`

|

[BZ#1743186](https://bugzilla.redhat.com/show_bug.cgi?id=1743186)

|

`crypto-policies`

|

BZ#1690565, [BZ#1660839](https://bugzilla.redhat.com/show_bug.cgi?id=1660839)

|

`device-mapper-multipath`

|

BZ#1797660

|

`dhcp`

|

[BZ#1729211](https://bugzilla.redhat.com/show_bug.cgi?id=1729211)

|

`distribution`

|

BZ#1657927

|

`dnf`

|

[BZ#1676891](https://bugzilla.redhat.com/show_bug.cgi?id=1676891), [BZ#1754609](https://bugzilla.redhat.com/show_bug.cgi?id=1754609)

|

`dnsmasq`

|

[BZ#1700916](https://bugzilla.redhat.com/show_bug.cgi?id=1700916)

|

`edk2`

|

[BZ#1748180](https://bugzilla.redhat.com/show_bug.cgi?id=1748180)

|

`elfutils`

|

[BZ#1744992](https://bugzilla.redhat.com/show_bug.cgi?id=1744992)

|

`fapolicyd`

|

[BZ#1759895](https://bugzilla.redhat.com/show_bug.cgi?id=1759895)

|

`fence-agents`

|

BZ#1775847

|

`firewalld`

|

[BZ#1737045](https://bugzilla.redhat.com/show_bug.cgi?id=1737045), [BZ#1740670](https://bugzilla.redhat.com/show_bug.cgi?id=1740670), [BZ#1733066](https://bugzilla.redhat.com/show_bug.cgi?id=1733066)

|

`freeradius`

|

[BZ#1723362](https://bugzilla.redhat.com/show_bug.cgi?id=1723362)

|

`gcc-toolset-9`

|

[BZ#1774118](https://bugzilla.redhat.com/show_bug.cgi?id=1774118)

|

`gcc`

|

[BZ#1726641](https://bugzilla.redhat.com/show_bug.cgi?id=1726641), BZ#1698607, BZ#1747157

|

`gdb`

|

[BZ#1768593](https://bugzilla.redhat.com/show_bug.cgi?id=1768593)

|

`gdm`

|

BZ#1749960

|

`glibc`

|

[BZ#1410154](https://bugzilla.redhat.com/show_bug.cgi?id=1410154), [BZ#1764214](https://bugzilla.redhat.com/show_bug.cgi?id=1764214), [BZ#1749439](https://bugzilla.redhat.com/show_bug.cgi?id=1749439), [BZ#1764235](https://bugzilla.redhat.com/show_bug.cgi?id=1764235), [BZ#1746928](https://bugzilla.redhat.com/show_bug.cgi?id=1746928), [BZ#1777241](https://bugzilla.redhat.com/show_bug.cgi?id=1777241), [BZ#1361965](https://bugzilla.redhat.com/show_bug.cgi?id=1361965), [BZ#1747502](https://bugzilla.redhat.com/show_bug.cgi?id=1747502), [BZ#1764218](https://bugzilla.redhat.com/show_bug.cgi?id=1764218), [BZ#1764238](https://bugzilla.redhat.com/show_bug.cgi?id=1764238), [BZ#1746933](https://bugzilla.redhat.com/show_bug.cgi?id=1746933), [BZ#1747453](https://bugzilla.redhat.com/show_bug.cgi?id=1747453)

|

`gnome-shell-extensions`

|

[BZ#1717947](https://bugzilla.redhat.com/show_bug.cgi?id=1717947)

|

`gnome-shell`

|

[BZ#1724302](https://bugzilla.redhat.com/show_bug.cgi?id=1724302)

|

`gnome-software`

|

[BZ#1668760](https://bugzilla.redhat.com/show_bug.cgi?id=1668760)

|

`gnutls`

|

BZ#1628553, [BZ#1677754](https://bugzilla.redhat.com/show_bug.cgi?id=1677754)

|

`go-toolset`

|

BZ#1747150

|

`grafana-pcp`

|

BZ#1685315

|

`grafana`

|

[BZ#1725278](https://bugzilla.redhat.com/show_bug.cgi?id=1725278)

|

`graphviz`

|

[BZ#1704875](https://bugzilla.redhat.com/show_bug.cgi?id=1704875)

|

`grub2`

|

BZ#1583445, BZ#1723501

|

`httpd-2.4-module`

|

BZ#1747923

|

`httpd`

|

BZ#1633224

|

`initial-setup`

|

[BZ#1676439](https://bugzilla.redhat.com/show_bug.cgi?id=1676439)

|

`ipa`

|

[BZ#1665051](https://bugzilla.redhat.com/show_bug.cgi?id=1665051), [BZ#1816784](https://bugzilla.redhat.com/show_bug.cgi?id=1816784), [BZ#1719767](https://bugzilla.redhat.com/show_bug.cgi?id=1719767), [BZ#1777564](https://bugzilla.redhat.com/show_bug.cgi?id=1777564), [BZ#1664719](https://bugzilla.redhat.com/show_bug.cgi?id=1664719), [BZ#1664718](https://bugzilla.redhat.com/show_bug.cgi?id=1664718)

|

`ipcalc`

|

BZ#1638834

|

`java-11-openjdk`

|

[BZ#1746875](https://bugzilla.redhat.com/show_bug.cgi?id=1746875)

|

`kernel-rt`

|

BZ#1680161

|

`kernel`

|

BZ#1744397, BZ#1698297, BZ#1687094, BZ#1720227, BZ#1846345, BZ#1635295, BZ#1793389, BZ#1706541, BZ#1666538, BZ#1602962, BZ#1649647, BZ#1153521, BZ#1694705, BZ#1348508, BZ#1748451, BZ#1708456, BZ#1654962, BZ#1609288, BZ#1777283, BZ#1791664, BZ#1792125, BZ#1792691, BZ#1812666, BZ#1812577, BZ#1757933, BZ#1763661, BZ#1780432, BZ#1401552, BZ#1716002, BZ#1593711, BZ#1620349, BZ#1724969, BZ#1714330, BZ#1714486, BZ#1660368, BZ#1524687, BZ#1274406, BZ#1650518, BZ#1636572, BZ#1727369, BZ#1519039, BZ#1627455, BZ#1501618, BZ#1495358, BZ#1633143, BZ#1503672, BZ#1570255, BZ#1696451, BZ#1665295, BZ#1658840, BZ#1660627, BZ#1569610, BZ#1730502

|

`kexec-tools`

|

BZ#1750278, BZ#1690729

|

`kmod-kvdo`

|

[BZ#1737639](https://bugzilla.redhat.com/show_bug.cgi?id=1737639), BZ#1657301

|

`krb5`

|

BZ#1754690

|

`libbpf`

|

BZ#1759154

|

`libdnf`

|

BZ#1697472

|

`libgnome-keyring`

|

BZ#1607766

|

`libndp`

|

[BZ#1697595](https://bugzilla.redhat.com/show_bug.cgi?id=1697595)

|

`libpfm`

|

BZ#1731019

|

`libreswan`

|

[BZ#1777474](https://bugzilla.redhat.com/show_bug.cgi?id=1777474)

|

`libselinux-python-2.8-module`

|

BZ#1666328

|

`libvirt`

|

[BZ#1749672](https://bugzilla.redhat.com/show_bug.cgi?id=1749672), BZ#1664592, BZ#1528684

|

`llvm-toolset`

|

BZ#1747139

|

`lorax`

|

[BZ#1754711](https://bugzilla.redhat.com/show_bug.cgi?id=1754711)

|

`ltrace`

|

BZ#1655368

|

`lvm2`

|

BZ#1600174, BZ#1496229, [BZ#1768536](https://bugzilla.redhat.com/show_bug.cgi?id=1768536)

|

`make`

|

[BZ#1774790](https://bugzilla.redhat.com/show_bug.cgi?id=1774790)

|

`maven`

|

BZ#1783926

|

`mod_wsgi`

|

[BZ#1829692](https://bugzilla.redhat.com/show_bug.cgi?id=1829692), BZ#1779705

|

`mutter`

|

BZ#1737553

|

`nfs-utils`

|

[BZ#1719983](https://bugzilla.redhat.com/show_bug.cgi?id=1719983), BZ#1592011

|

`nftables`

|

[BZ#1778883](https://bugzilla.redhat.com/show_bug.cgi?id=1778883), BZ#1643192

|

`nginx`

|

[BZ#1668717](https://bugzilla.redhat.com/show_bug.cgi?id=1668717)

|

`nmstate`

|

BZ#1674456

|

`nss_nis`

|

[BZ#1803161](https://bugzilla.redhat.com/show_bug.cgi?id=1803161)

|

`nss`

|

[BZ#1724250](https://bugzilla.redhat.com/show_bug.cgi?id=1724250), [BZ#1817533](https://bugzilla.redhat.com/show_bug.cgi?id=1817533), BZ#1645153

|

`numactl`

|

[BZ#1730738](https://bugzilla.redhat.com/show_bug.cgi?id=1730738)

|

`opencv`

|

[BZ#1694647](https://bugzilla.redhat.com/show_bug.cgi?id=1694647)

|

`openscap`

|

BZ#1636431, BZ#1618489, BZ#1646197, [BZ#1803116](https://bugzilla.redhat.com/show_bug.cgi?id=1803116), [BZ#1795563](https://bugzilla.redhat.com/show_bug.cgi?id=1795563), [BZ#1824152](https://bugzilla.redhat.com/show_bug.cgi?id=1824152), BZ#1642373

|

`openssh`

|

[BZ#1744108](https://bugzilla.redhat.com/show_bug.cgi?id=1744108)

|

`openssl-pkcs11`

|

[BZ#1705505](https://bugzilla.redhat.com/show_bug.cgi?id=1705505), [BZ#1664807](https://bugzilla.redhat.com/show_bug.cgi?id=1664807), BZ#1745082

|

`openssl`

|

[BZ#1685470](https://bugzilla.redhat.com/show_bug.cgi?id=1685470), [BZ#1749068](https://bugzilla.redhat.com/show_bug.cgi?id=1749068)

|

`oscap-anaconda-addon`

|

BZ#1665082, [BZ#1674001](https://bugzilla.redhat.com/show_bug.cgi?id=1674001), BZ#1691305, [BZ#1787156](https://bugzilla.redhat.com/show_bug.cgi?id=1787156), BZ#1816199

|

`pacemaker`

|

[BZ#1712584](https://bugzilla.redhat.com/show_bug.cgi?id=1712584), BZ#1700104

|

`pam`

|

BZ#1252859, [BZ#1537242](https://bugzilla.redhat.com/show_bug.cgi?id=1537242)

|

`pcp`

|

[BZ#1723598](https://bugzilla.redhat.com/show_bug.cgi?id=1723598)

|

`pcs`

|

[BZ#1631519](https://bugzilla.redhat.com/show_bug.cgi?id=1631519), BZ#1631514, BZ#1676431, [BZ#1442116](https://bugzilla.redhat.com/show_bug.cgi?id=1442116), BZ#1619620

|

`perl-LDAP`

|

[BZ#1663063](https://bugzilla.redhat.com/show_bug.cgi?id=1663063)

|

`php-7.2-module`

|

[BZ#1670386](https://bugzilla.redhat.com/show_bug.cgi?id=1670386)

|

`php-pecl-xdebug`

|

BZ#1769857

|

`pki-core`

|

[BZ#1698084](https://bugzilla.redhat.com/show_bug.cgi?id=1698084), BZ#1303254

|

`podman`

|

[BZ#1804193](https://bugzilla.redhat.com/show_bug.cgi?id=1804193), BZ#1645280

|

`policycoreutils`

|

BZ#1563742, BZ#1417455

|

`postfix`

|

[BZ#1723950](https://bugzilla.redhat.com/show_bug.cgi?id=1723950), [BZ#1745321](https://bugzilla.redhat.com/show_bug.cgi?id=1745321)

|

`powertop`

|

BZ#1716721

|

`pykickstart`

|

BZ#1637872

|

`python-ply`

|

[BZ#1747490](https://bugzilla.redhat.com/show_bug.cgi?id=1747490)

|

`python38-3.8-module`

|

BZ#1747329

|

`qemu-kvm`

|

BZ#1651474, [BZ#1740002](https://bugzilla.redhat.com/show_bug.cgi?id=1740002), [BZ#1719687](https://bugzilla.redhat.com/show_bug.cgi?id=1719687), BZ#1651994, BZ#1741346

|

`rear`

|

[BZ#1729501](https://bugzilla.redhat.com/show_bug.cgi?id=1729501)

|

`redhat-release`

|

[BZ#1817591](https://bugzilla.redhat.com/show_bug.cgi?id=1817591)

|

`redhat-support-tool`

|

[BZ#1802026](https://bugzilla.redhat.com/show_bug.cgi?id=1802026)

|

`rhel-system-roles-sap`

|

BZ#1660832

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

JIRA:RHELPLAN-10431, BZ#1659383, [BZ#1679512](https://bugzilla.redhat.com/show_bug.cgi?id=1679512), BZ#1740683, [BZ#1676559](https://bugzilla.redhat.com/show_bug.cgi?id=1676559), [BZ#1692073](https://bugzilla.redhat.com/show_bug.cgi?id=1692073), [BZ#1692072](https://bugzilla.redhat.com/show_bug.cgi?id=1692072)

|

`rust-toolset`

|

BZ#1776847

|

`s390utils`

|

BZ#1750326

|

`samba`

|

[BZ#1754409](https://bugzilla.redhat.com/show_bug.cgi?id=1754409), JIRA:RHELPLAN-13195

|

`scap-security-guide`

|

[BZ#1755447](https://bugzilla.redhat.com/show_bug.cgi?id=1755447), [BZ#1754919](https://bugzilla.redhat.com/show_bug.cgi?id=1754919), [BZ#1750755](https://bugzilla.redhat.com/show_bug.cgi?id=1750755), [BZ#1755194](https://bugzilla.redhat.com/show_bug.cgi?id=1755194)

|

`scap-workbench`

|

BZ#1640715

|

`selinux-policy`

|

BZ#1641631, BZ#1746398, [BZ#1826788](https://bugzilla.redhat.com/show_bug.cgi?id=1826788), [BZ#1727887](https://bugzilla.redhat.com/show_bug.cgi?id=1727887), [BZ#1726166](https://bugzilla.redhat.com/show_bug.cgi?id=1726166), [BZ#1726246](https://bugzilla.redhat.com/show_bug.cgi?id=1726246)

|

`setools`

|

[BZ#1731519](https://bugzilla.redhat.com/show_bug.cgi?id=1731519)

|

`setroubleshoot-plugins`

|

BZ#1649842

|

`setup`

|

[BZ#1730396](https://bugzilla.redhat.com/show_bug.cgi?id=1730396), [BZ#1663556](https://bugzilla.redhat.com/show_bug.cgi?id=1663556)

|

`skopeo-container`

|

[BZ#1627900](https://bugzilla.redhat.com/show_bug.cgi?id=1627900)

|

`skopeo`

|

[BZ#1810053](https://bugzilla.redhat.com/show_bug.cgi?id=1810053)

|

`sscg`

|

[BZ#1717880](https://bugzilla.redhat.com/show_bug.cgi?id=1717880)

|

`sssd`

|

[BZ#1669407](https://bugzilla.redhat.com/show_bug.cgi?id=1669407), [BZ#1652562](https://bugzilla.redhat.com/show_bug.cgi?id=1652562), BZ#1447945, BZ#1754871

|

`subscription-manager`

|

[BZ#1674337](https://bugzilla.redhat.com/show_bug.cgi?id=1674337)

|

`sudo`

|

BZ#1786990, [BZ#1733961](https://bugzilla.redhat.com/show_bug.cgi?id=1733961)

|

`systemd`

|

[BZ#1686892](https://bugzilla.redhat.com/show_bug.cgi?id=1686892), BZ#1640802

|

`systemtap`

|

[BZ#1744989](https://bugzilla.redhat.com/show_bug.cgi?id=1744989)

|

`tpm2-tools`

|

BZ#1725714

|

`tuned`

|

[BZ#1738250](https://bugzilla.redhat.com/show_bug.cgi?id=1738250)

|

`udica`

|

[BZ#1763210](https://bugzilla.redhat.com/show_bug.cgi?id=1763210), [BZ#1732704](https://bugzilla.redhat.com/show_bug.cgi?id=1732704)

|

`vdo`

|

[BZ#1713749](https://bugzilla.redhat.com/show_bug.cgi?id=1713749)

|

`virt-manager`

|

BZ#1677019

|

`wayland`

|

[BZ#1673073](https://bugzilla.redhat.com/show_bug.cgi?id=1673073)

|

`whois`

|

BZ#1734183

|

`xorg-x11-drv-qxl`

|

BZ#1642887

|

`xorg-x11-server`

|

BZ#1698565

|

`zlib`

|

BZ#1659433, BZ#1666798

|

other

|

BZ#1640697, BZ#1659609, [BZ#1687900](https://bugzilla.redhat.com/show_bug.cgi?id=1687900), BZ#1697896, [BZ#1797409](https://bugzilla.redhat.com/show_bug.cgi?id=1797409), BZ#1790635, BZ#1823398, BZ#1745507, [BZ#1732726](https://bugzilla.redhat.com/show_bug.cgi?id=1732726), BZ#1757877, JIRA:RHELPLAN-25571, BZ#1777138, JIRA:RHELPLAN-27987, [BZ#1797671](https://bugzilla.redhat.com/show_bug.cgi?id=1797671), [BZ#1780124](https://bugzilla.redhat.com/show_bug.cgi?id=1780124), JIRA:RHELPLAN-2507, JIRA:RHELPLAN-37713, JIRA:RHELPLAN-37777, [BZ#1841170](https://bugzilla.redhat.com/show_bug.cgi?id=1841170), JIRA:RHELPLAN-13995, [BZ#1785248](https://bugzilla.redhat.com/show_bug.cgi?id=1785248), [BZ#1755347](https://bugzilla.redhat.com/show_bug.cgi?id=1755347), [BZ#1784455](https://bugzilla.redhat.com/show_bug.cgi?id=1784455), [BZ#1784456](https://bugzilla.redhat.com/show_bug.cgi?id=1784456), [BZ#1789401](https://bugzilla.redhat.com/show_bug.cgi?id=1789401), JIRA:RHELPLAN-41384, BZ#1690207, JIRA:RHELPLAN-1212, BZ#1559616, [BZ#1812552](https://bugzilla.redhat.com/show_bug.cgi?id=1812552), JIRA:RHELPLAN-14047, [BZ#1769727](https://bugzilla.redhat.com/show_bug.cgi?id=1769727), JIRA:RHELPLAN-27394, BZ#1642765, JIRA:RHELPLAN-10304, BZ#1646541, BZ#1647725, [BZ#1686057](https://bugzilla.redhat.com/show_bug.cgi?id=1686057), [BZ#1748980](https://bugzilla.redhat.com/show_bug.cgi?id=1748980), BZ#1827628

# Appendix B. Revision history

`0.3-7`

Thu May 9 2024, Brian Angelica (bangelic@redhat.com)

- Updated Tech Preview in BZ#1690207.

`0.3-6`

Thu May 9 2024, Gabriela Fialova (gfialova@redhat.com)

- Updated a known issue BZ#1730502 (Storage).

`0.3-5`

Thu Dec 7 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a deprecated functionality JIRA:RHELDOCS-16612 (Identity Management).

`0.3-4`

Fri Nov 10 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated the module on Providing Feedback on RHEL Documentation.

`0.3-3`

Tue Nov 7 2023, Gabriela Fialová (gfialova@redhat.com)

- Fix broken links.

`0.3-2`

Fri Oct 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a Tech Preview JIRA:RHELDOCS-16861 (Containers).

`0.3-1`

Thu Apr 27 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue JIRA:RHELPLAN-155168 (Identity Management).

`0.3-0`

Thu Apr 13 2023, Gabriela Fialová (gfialova@redhat.com)

- Updated BZ#1811997 with a link to the Rust Toolset splash page.

`0.2-9`

Wed Mar 1 2023, Lucie Vařáková (lvarakova@redhat.com)

- Added a bug fix BZ#2151696 (Identity Management).

`0.2-8`

Fri Apr 29 2022, Lenka Špačková (lspackova@redhat.com)

- Updated Deprecated functionality introduction.
- Fixed typo in BZ#1605216.
- Fixed broken links.

`0.2-7`

Thu Dec 23 2021, Lenka Špačková (lspackova@redhat.com)

- Added information about the Soft-RoCE driver, `rdma_rxe`, to Technology Previews BZ#1605216 and Deprecated Functionality BZ#1878207 (Kernel).

`0.2-6`

Tue Oct 05 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added deprecated functionality BZ#1999620 (Shells and command-line tools).

`0.2-5`

Thu Aug 19 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added the Package management with YUM/DNF to the Distribution chapter.

`0.2-4`

Fri Jul 9 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated JIRA:RHELPLAN-34199 (Security).

`0.2-3`

Wed Jun 23 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New features section (Installer).

`0.2-2`

Fri May 21 2021, Lenka Špačková (lspackova@redhat.com)

- Updated information about OS conversion in Overview.

`0.2-1`

Tue Apr 06 2021, Lenka Špačková (lspackova@redhat.com)

- Improved the list of supported architectures.

`0.2-0`

Thu Mar 11 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New features section (File systems and storage).

`0.1-9`

Thu Feb 25 2021, Lenka Špačková (lspackova@redhat.com)

- Fixed CentOS Linux name.

`0.1-8`

Wed Feb 10 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added a known issue (Virtualization).

`0.1-7`

Thu Jan 28 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated the Technology Previews chapter.

`0.1-6`

Thu Dec 10 2020, Lenka Špačková (lspackova@redhat.com)

- Added information about handling AD GPOs in SSSD to New features (Identity Management).

`0.1-5`

Tue Dec 01 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a bug fix for issue with fapolicyd (Security).
- Added a known issue (Installer).

`0.1-4`

Tue Nov 24 2020, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New features section (Networking).

`0.1-3`

Fri Oct 30 2020, Lenka Špačková (lspackova@redhat.com)

- Updated Application Streams description in the Repositories section.

`0.1-2`

Mon Oct 05 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a bug fix (Networking).

`0.1-1`

Tue Sep 29 2020, Lenka Špačková (lspackova@redhat.com)

- Updated the in-place upgrade path with the release of RHEL 7.9.

`0.1-0`

Thu Aug 27 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a bug fix (Kernel).

`0.0-9`

Mon Aug 10 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a known issue (Identity Management).

`0.0-8`

Tue Jul 21 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.2.1 Release Notes.

`0.0-7`

Thu Jul 16 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a Technology Preview (Networking).
- Updated the New features section.

`0.0-6`

Thu Jun 25 2020, Jaroslav Klech (jklech@redhat.com)

- Granulated the kernel parameters chapter.
- Added various improvements to the device drivers chapter.

`0.0-5`

Fri Jun 19 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added new known issues.
- Several updates to other release notes.

`0.0-4`

Thu Jun 04 2020, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New features section.
- Added a known issue (Containers).

`0.0-3`

Wed May 20 2020, Lenka Špačková (lspackova@redhat.com)

- Added a known issue (Dynamic programming languages, web and database servers).
- Added a bug fix (Compilers and development tools).
- Several updates to other release notes.

`0.0-2`

Tue Apr 28 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.2 Release Notes.

`0.0-1`

Mon Mar 09 2020, Jaroslav Klech (jklech@redhat.com)

- Provided Important Changes to External Kernel Parameters and New Drivers chapters.

`0.0-0`

Tue Jan 21 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.2 Beta Release Notes.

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
