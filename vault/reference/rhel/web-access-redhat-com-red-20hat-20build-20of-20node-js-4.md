---
title: "8.3 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-red-20hat-20build-20of-20node-js-4
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.3_release_notes/red%20hat%20build%20of%20node.js
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Chapter 6. Internationalization 6.1. Red Hat Enterprise Linux 8 international languages Red Hat Enterprise Linux 8 supports the installation of multiple languages and the changing of languages based on your requiremen"
---

# 8.3 Release Notes Red Hat Enterprise Linux 8 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.3_release_notes/red%20hat%20build%20of%20node.js (capture: 2023-08-18, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html-single/8.3_release_notes/red%20hat%20build%20of%20node.js (RHEL 8 documentation (html-single), fetched 2023-08-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

# Chapter 6. Internationalization

## 6.1. Red Hat Enterprise Linux 8 international languages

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

## 6.2. Notable changes to internationalization in RHEL 8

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

[BZ#1816862](https://bugzilla.redhat.com/show_bug.cgi?id=1816862), [BZ#1638875](https://bugzilla.redhat.com/show_bug.cgi?id=1638875), BZ#1728943

|

`NetworkManager`

|

[BZ#1814746](https://bugzilla.redhat.com/show_bug.cgi?id=1814746), BZ#1626348

|

`anaconda`

|

BZ#1665428, [BZ#1775975](https://bugzilla.redhat.com/show_bug.cgi?id=1775975), BZ#1630299, BZ#1823578, [BZ#1672405](https://bugzilla.redhat.com/show_bug.cgi?id=1672405), BZ#1644662, BZ#1745064, BZ#1821192, [BZ#1822880](https://bugzilla.redhat.com/show_bug.cgi?id=1822880), [BZ#1862116](https://bugzilla.redhat.com/show_bug.cgi?id=1862116), BZ#1890261, BZ#1891827, [BZ#1691319](https://bugzilla.redhat.com/show_bug.cgi?id=1691319), [BZ#1931069](https://bugzilla.redhat.com/show_bug.cgi?id=1931069)

|

`apr`

|

BZ#1819607

|

`authselect`

|

BZ#1654018

|

`bcc`

|

BZ#1837906

|

`bind`

|

BZ#1818785

|

`buildah-container`

|

[BZ#1627898](https://bugzilla.redhat.com/show_bug.cgi?id=1627898)

|

`buildah`

|

[BZ#1806044](https://bugzilla.redhat.com/show_bug.cgi?id=1806044)

|

`clevis`

|

[BZ#1716040](https://bugzilla.redhat.com/show_bug.cgi?id=1716040), [BZ#1818780](https://bugzilla.redhat.com/show_bug.cgi?id=1818780), BZ#1436735, BZ#1819767

|

`cloud-init`

|

[BZ#1750862](https://bugzilla.redhat.com/show_bug.cgi?id=1750862)

|

`cloud-utils-growpart`

|

[BZ#1846246](https://bugzilla.redhat.com/show_bug.cgi?id=1846246)

|

`cockpit-session-recording`

|

[BZ#1826516](https://bugzilla.redhat.com/show_bug.cgi?id=1826516)

|

`cockpit`

|

[BZ#1710731](https://bugzilla.redhat.com/show_bug.cgi?id=1710731), [BZ#1666722](https://bugzilla.redhat.com/show_bug.cgi?id=1666722)

|

`corosync-qdevice`

|

[BZ#1784200](https://bugzilla.redhat.com/show_bug.cgi?id=1784200)

|

`crun`

|

BZ#1841438

|

`crypto-policies`

|

[BZ#1832743](https://bugzilla.redhat.com/show_bug.cgi?id=1832743), [BZ#1660839](https://bugzilla.redhat.com/show_bug.cgi?id=1660839)

|

`cyrus-sasl`

|

[BZ#1817054](https://bugzilla.redhat.com/show_bug.cgi?id=1817054)

|

`distribution`

|

BZ#1815402, BZ#1657927

|

`dnf`

|

[BZ#1793298](https://bugzilla.redhat.com/show_bug.cgi?id=1793298), [BZ#1832869](https://bugzilla.redhat.com/show_bug.cgi?id=1832869), [BZ#1842285](https://bugzilla.redhat.com/show_bug.cgi?id=1842285)

|

`elfutils`

|

[BZ#1804321](https://bugzilla.redhat.com/show_bug.cgi?id=1804321)

|

`fapolicyd`

|

[BZ#1897090](https://bugzilla.redhat.com/show_bug.cgi?id=1897090), [BZ#1817413](https://bugzilla.redhat.com/show_bug.cgi?id=1817413), [BZ#1714529](https://bugzilla.redhat.com/show_bug.cgi?id=1714529)

|

`fence-agents`

|

[BZ#1830776](https://bugzilla.redhat.com/show_bug.cgi?id=1830776), BZ#1775847

|

`firewalld`

|

[BZ#1790948](https://bugzilla.redhat.com/show_bug.cgi?id=1790948), [BZ#1682913](https://bugzilla.redhat.com/show_bug.cgi?id=1682913), [BZ#1809225](https://bugzilla.redhat.com/show_bug.cgi?id=1809225), [BZ#1817205](https://bugzilla.redhat.com/show_bug.cgi?id=1817205), [BZ#1809636](https://bugzilla.redhat.com/show_bug.cgi?id=1809636)

|

`freeradius`

|

[BZ#1672285](https://bugzilla.redhat.com/show_bug.cgi?id=1672285), [BZ#1859527](https://bugzilla.redhat.com/show_bug.cgi?id=1859527), [BZ#1723362](https://bugzilla.redhat.com/show_bug.cgi?id=1723362)

|

`gcc-toolset-10-gdb`

|

[BZ#1838777](https://bugzilla.redhat.com/show_bug.cgi?id=1838777)

|

`gcc`

|

BZ#1784758

|

`gdb`

|

BZ#1659535

|

`git`

|

[BZ#1825114](https://bugzilla.redhat.com/show_bug.cgi?id=1825114)

|

`glibc`

|

[BZ#1812756](https://bugzilla.redhat.com/show_bug.cgi?id=1812756), BZ#1743445, BZ#1783303, BZ#1642150, [BZ#1810146](https://bugzilla.redhat.com/show_bug.cgi?id=1810146), [BZ#1748197](https://bugzilla.redhat.com/show_bug.cgi?id=1748197), [BZ#1774115](https://bugzilla.redhat.com/show_bug.cgi?id=1774115), [BZ#1807824](https://bugzilla.redhat.com/show_bug.cgi?id=1807824), [BZ#1757354](https://bugzilla.redhat.com/show_bug.cgi?id=1757354), [BZ#1836867](https://bugzilla.redhat.com/show_bug.cgi?id=1836867), BZ#1780204, BZ#1821531, BZ#1784525

|

`gnome-session`

|

BZ#1739556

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

[BZ#1677754](https://bugzilla.redhat.com/show_bug.cgi?id=1677754), [BZ#1789392](https://bugzilla.redhat.com/show_bug.cgi?id=1789392), [BZ#1849079](https://bugzilla.redhat.com/show_bug.cgi?id=1849079), BZ#1855803

|

`go-toolset`

|

BZ#1820596

|

`gpgme`

|

[BZ#1829822](https://bugzilla.redhat.com/show_bug.cgi?id=1829822)

|

`grafana-container`

|

[BZ#1823834](https://bugzilla.redhat.com/show_bug.cgi?id=1823834)

|

`grafana-pcp`

|

[BZ#1807099](https://bugzilla.redhat.com/show_bug.cgi?id=1807099)

|

`grafana`

|

[BZ#1807323](https://bugzilla.redhat.com/show_bug.cgi?id=1807323)

|

`grub2`

|

BZ#1583445

|

`httpd`

|

[BZ#1209162](https://bugzilla.redhat.com/show_bug.cgi?id=1209162)

|

`initial-setup`

|

[BZ#1676439](https://bugzilla.redhat.com/show_bug.cgi?id=1676439)

|

`ipa-healthcheck`

|

[BZ#1852244](https://bugzilla.redhat.com/show_bug.cgi?id=1852244)

|

`ipa`

|

[BZ#1816784](https://bugzilla.redhat.com/show_bug.cgi?id=1816784), [BZ#1810154](https://bugzilla.redhat.com/show_bug.cgi?id=1810154), BZ#913799, [BZ#1651577](https://bugzilla.redhat.com/show_bug.cgi?id=1651577), BZ#1851139, [BZ#1664719](https://bugzilla.redhat.com/show_bug.cgi?id=1664719), [BZ#1664718](https://bugzilla.redhat.com/show_bug.cgi?id=1664718)

|

`iperf3`

|

BZ#1665142, [BZ#1700497](https://bugzilla.redhat.com/show_bug.cgi?id=1700497)

|

`jss`

|

[BZ#1821851](https://bugzilla.redhat.com/show_bug.cgi?id=1821851)

|

`kernel-rt`

|

BZ#1818138

|

`kernel`

|

BZ#1758323, BZ#1812666, BZ#1793389, BZ#1694705, BZ#1748451, BZ#1654962, BZ#1792125, BZ#1708456, BZ#1812577, BZ#1757933, BZ#1847837, BZ#1791664, BZ#1666538, BZ#1602962, BZ#1609288, BZ#1730502, BZ#1806882, BZ#1660290, BZ#1846838, BZ#1865745, BZ#1868526, BZ#1884857, BZ#1854037, BZ#1876527, BZ#1876519, [BZ#1823764](https://bugzilla.redhat.com/show_bug.cgi?id=1823764), BZ#1822085, BZ#1735611, BZ#1281843, BZ#1828642, BZ#1825414, BZ#1761928, BZ#1791041, BZ#1796565, BZ#1834769, BZ#1785660, BZ#1683394, BZ#1817752, BZ#1782831, BZ#1821646, BZ#1519039, BZ#1627455, BZ#1501618, BZ#1495358, BZ#1633143, BZ#1503672, BZ#1570255, BZ#1696451, BZ#1348508, [BZ#1778762](https://bugzilla.redhat.com/show_bug.cgi?id=1778762), BZ#1839311, BZ#1783396, BZ#1665295, BZ#1658840, BZ#1660627, BZ#1569610

|

`krb5`

|

BZ#1791062, [BZ#1784655](https://bugzilla.redhat.com/show_bug.cgi?id=1784655), [BZ#1820311](https://bugzilla.redhat.com/show_bug.cgi?id=1820311), BZ#1802334, [BZ#1877991](https://bugzilla.redhat.com/show_bug.cgi?id=1877991)

|

`libbpf`

|

BZ#1759154

|

`libcap`

|

BZ#1487388

|

`libdb`

|

[BZ#1670768](https://bugzilla.redhat.com/show_bug.cgi?id=1670768)

|

`libffi`

|

[BZ#1723951](https://bugzilla.redhat.com/show_bug.cgi?id=1723951)

|

`libgnome-keyring`

|

BZ#1607766

|

`libkcapi`

|

BZ#1683123

|

`libmaxminddb`

|

BZ#1642001

|

`libpcap`

|

[BZ#1806422](https://bugzilla.redhat.com/show_bug.cgi?id=1806422)

|

`libreswan`

|

[BZ#1544463](https://bugzilla.redhat.com/show_bug.cgi?id=1544463), [BZ#1820206](https://bugzilla.redhat.com/show_bug.cgi?id=1820206)

|

`libseccomp`

|

[BZ#1770693](https://bugzilla.redhat.com/show_bug.cgi?id=1770693)

|

`libselinux-python-2.8-module`

|

BZ#1666328

|

`libssh`

|

[BZ#1804797](https://bugzilla.redhat.com/show_bug.cgi?id=1804797)

|

`libvirt`

|

BZ#1664592, BZ#1528684

|

`lldb`

|

BZ#1841073

|

`llvm-toolset`

|

BZ#1820587

|

`llvm`

|

BZ#1820319

|

`lshw`

|

[BZ#1794049](https://bugzilla.redhat.com/show_bug.cgi?id=1794049)

|

`lvm2`

|

BZ#1496229, [BZ#1768536](https://bugzilla.redhat.com/show_bug.cgi?id=1768536), BZ#1598199, BZ#1541165, JIRA:RHELPLAN-39320

|

`mariadb`

|

[BZ#1942330](https://bugzilla.redhat.com/show_bug.cgi?id=1942330)

|

`memcached`

|

[BZ#1809536](https://bugzilla.redhat.com/show_bug.cgi?id=1809536)

|

`mesa`

|

[BZ#1886147](https://bugzilla.redhat.com/show_bug.cgi?id=1886147)

|

`microdnf`

|

[BZ#1781126](https://bugzilla.redhat.com/show_bug.cgi?id=1781126)

|

`mod_http2`

|

[BZ#1814236](https://bugzilla.redhat.com/show_bug.cgi?id=1814236)

|

`nfs-utils`

|

[BZ#1817756](https://bugzilla.redhat.com/show_bug.cgi?id=1817756), BZ#1592011

|

`nginx`

|

[BZ#1668717](https://bugzilla.redhat.com/show_bug.cgi?id=1668717), [BZ#1826632](https://bugzilla.redhat.com/show_bug.cgi?id=1826632)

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

[BZ#1817533](https://bugzilla.redhat.com/show_bug.cgi?id=1817533), BZ#1645153

|

`opencryptoki`

|

BZ#1780293

|

`openmpi`

|

BZ#1866402

|

`opensc`

|

[BZ#1810660](https://bugzilla.redhat.com/show_bug.cgi?id=1810660)

|

`openscap`

|

[BZ#1803116](https://bugzilla.redhat.com/show_bug.cgi?id=1803116), [BZ#1870087](https://bugzilla.redhat.com/show_bug.cgi?id=1870087), [BZ#1795563](https://bugzilla.redhat.com/show_bug.cgi?id=1795563), [BZ#1824152](https://bugzilla.redhat.com/show_bug.cgi?id=1824152), [BZ#1829761](https://bugzilla.redhat.com/show_bug.cgi?id=1829761)

|

`openssh`

|

[BZ#1744108](https://bugzilla.redhat.com/show_bug.cgi?id=1744108)

|

`openssl`

|

BZ#1685470, BZ#1810911

|

`oscap-anaconda-addon`

|

BZ#1816199, BZ#1665082, [BZ#1674001](https://bugzilla.redhat.com/show_bug.cgi?id=1674001), BZ#1691305, [BZ#1787156](https://bugzilla.redhat.com/show_bug.cgi?id=1787156), [BZ#1843932](https://bugzilla.redhat.com/show_bug.cgi?id=1843932), [BZ#1834716](https://bugzilla.redhat.com/show_bug.cgi?id=1834716)

|

`pacemaker`

|

[BZ#1828488](https://bugzilla.redhat.com/show_bug.cgi?id=1828488), [BZ#1784601](https://bugzilla.redhat.com/show_bug.cgi?id=1784601), BZ#1837747, [BZ#1718324](https://bugzilla.redhat.com/show_bug.cgi?id=1718324)

|

`papi`

|

BZ#1807346, [BZ#1664056](https://bugzilla.redhat.com/show_bug.cgi?id=1664056), BZ#1726070

|

`pcp-container`

|

BZ#1497296

|

`pcp`

|

[BZ#1792971](https://bugzilla.redhat.com/show_bug.cgi?id=1792971)

|

`pcs`

|

BZ#1817547, [BZ#1684676](https://bugzilla.redhat.com/show_bug.cgi?id=1684676), [BZ#1839637](https://bugzilla.redhat.com/show_bug.cgi?id=1839637), BZ#1619620

|

`perl-5.30-module`

|

[BZ#1713592](https://bugzilla.redhat.com/show_bug.cgi?id=1713592)

|

`perl-IO-Socket-SSL`

|

[BZ#1824222](https://bugzilla.redhat.com/show_bug.cgi?id=1824222)

|

`perl-libwww-perl`

|

[BZ#1781177](https://bugzilla.redhat.com/show_bug.cgi?id=1781177)

|

`php`

|

[BZ#1797661](https://bugzilla.redhat.com/show_bug.cgi?id=1797661)

|

`pki-core`

|

[BZ#1729215](https://bugzilla.redhat.com/show_bug.cgi?id=1729215), [BZ#1868233](https://bugzilla.redhat.com/show_bug.cgi?id=1868233), BZ#1770322, [BZ#1824948](https://bugzilla.redhat.com/show_bug.cgi?id=1824948)

|

`podman`

|

[BZ#1804193](https://bugzilla.redhat.com/show_bug.cgi?id=1804193), [BZ#1881894](https://bugzilla.redhat.com/show_bug.cgi?id=1881894), [BZ#1627899](https://bugzilla.redhat.com/show_bug.cgi?id=1627899)

|

`powertop`

|

BZ#1783110

|

`pykickstart`

|

BZ#1637872

|

`python38`

|

[BZ#1847416](https://bugzilla.redhat.com/show_bug.cgi?id=1847416)

|

`qemu-kvm`

|

[BZ#1719687](https://bugzilla.redhat.com/show_bug.cgi?id=1719687), [BZ#1860743](https://bugzilla.redhat.com/show_bug.cgi?id=1860743), JIRA:RHELPLAN-45901, BZ#1651994

|

`rear`

|

[BZ#1843809](https://bugzilla.redhat.com/show_bug.cgi?id=1843809), [BZ#1729502](https://bugzilla.redhat.com/show_bug.cgi?id=1729502), BZ#1743303

|

`redhat-support-tool`

|

[BZ#1802026](https://bugzilla.redhat.com/show_bug.cgi?id=1802026)

|

`resource-agents`

|

BZ#1814896

|

`rhel-system-roles-sap`

|

[BZ#1844190](https://bugzilla.redhat.com/show_bug.cgi?id=1844190), BZ#1660832

|

`rhel-system-roles`

|

[BZ#1889468](https://bugzilla.redhat.com/show_bug.cgi?id=1889468), [BZ#1822158](https://bugzilla.redhat.com/show_bug.cgi?id=1822158), [BZ#1677739](https://bugzilla.redhat.com/show_bug.cgi?id=1677739)

|

`rpm`

|

[BZ#1688849](https://bugzilla.redhat.com/show_bug.cgi?id=1688849)

|

`rsyslog`

|

BZ#1659383, JIRA:RHELPLAN-10431, [BZ#1679512](https://bugzilla.redhat.com/show_bug.cgi?id=1679512), [BZ#1713427](https://bugzilla.redhat.com/show_bug.cgi?id=1713427)

|

`ruby-2.7-module`

|

BZ#1817135

|

`ruby`

|

[BZ#1846113](https://bugzilla.redhat.com/show_bug.cgi?id=1846113)

|

`rust-toolset`

|

BZ#1820593

|

`samba`

|

[BZ#1817557](https://bugzilla.redhat.com/show_bug.cgi?id=1817557), JIRA:RHELPLAN-13195

|

`scap-security-guide`

|

[BZ#1843913](https://bugzilla.redhat.com/show_bug.cgi?id=1843913), [BZ#1858866](https://bugzilla.redhat.com/show_bug.cgi?id=1858866), [BZ#1750755](https://bugzilla.redhat.com/show_bug.cgi?id=1750755), [BZ#1760734](https://bugzilla.redhat.com/show_bug.cgi?id=1760734), [BZ#1832760](https://bugzilla.redhat.com/show_bug.cgi?id=1832760), [BZ#1815007](https://bugzilla.redhat.com/show_bug.cgi?id=1815007)

|

`scap-workbench`

|

BZ#1640715

|

`selinux-policy`

|

[BZ#1826788](https://bugzilla.redhat.com/show_bug.cgi?id=1826788), BZ#1746398, [BZ#1776873](https://bugzilla.redhat.com/show_bug.cgi?id=1776873), [BZ#1772852](https://bugzilla.redhat.com/show_bug.cgi?id=1772852), BZ#1641631, [BZ#1860443](https://bugzilla.redhat.com/show_bug.cgi?id=1860443)

|

`setools`

|

[BZ#1820079](https://bugzilla.redhat.com/show_bug.cgi?id=1820079)

|

`skopeo-container`

|

[BZ#1627900](https://bugzilla.redhat.com/show_bug.cgi?id=1627900)

|

`smartmontools`

|

[BZ#1671154](https://bugzilla.redhat.com/show_bug.cgi?id=1671154)

|

`spice`

|

BZ#1849563

|

`squid`

|

BZ#1829467

|

`sssd`

|

[BZ#1827615](https://bugzilla.redhat.com/show_bug.cgi?id=1827615), [BZ#1793727](https://bugzilla.redhat.com/show_bug.cgi?id=1793727)

|

`stratis-cli`

|

[BZ#1734496](https://bugzilla.redhat.com/show_bug.cgi?id=1734496)

|

`stunnel`

|

[BZ#1808365](https://bugzilla.redhat.com/show_bug.cgi?id=1808365)

|

`subscription-manager`

|

[BZ#1674337](https://bugzilla.redhat.com/show_bug.cgi?id=1674337)

|

`sudo`

|

BZ#1786990

|

`systemtap`

|

[BZ#1804319](https://bugzilla.redhat.com/show_bug.cgi?id=1804319)

|

`tang`

|

[BZ#1716039](https://bugzilla.redhat.com/show_bug.cgi?id=1716039)

|

`tcpdump`

|

[BZ#1804063](https://bugzilla.redhat.com/show_bug.cgi?id=1804063)

|

`tigervnc`

|

[BZ#1806992](https://bugzilla.redhat.com/show_bug.cgi?id=1806992)

|

`tpm2-tools`

|

BZ#1789682

|

`tuned`

|

[BZ#1792264](https://bugzilla.redhat.com/show_bug.cgi?id=1792264), [BZ#1840689](https://bugzilla.redhat.com/show_bug.cgi?id=1840689), BZ#1746957

|

`udica`

|

[BZ#1763210](https://bugzilla.redhat.com/show_bug.cgi?id=1763210)

|

`usbguard`

|

[BZ#1738590](https://bugzilla.redhat.com/show_bug.cgi?id=1738590), [BZ#1667395](https://bugzilla.redhat.com/show_bug.cgi?id=1667395), [BZ#1683567](https://bugzilla.redhat.com/show_bug.cgi?id=1683567)

|

`valgrind`

|

[BZ#1804324](https://bugzilla.redhat.com/show_bug.cgi?id=1804324)

|

`wayland`

|

[BZ#1673073](https://bugzilla.redhat.com/show_bug.cgi?id=1673073)

|

`xdp-tools`

|

[BZ#1880268](https://bugzilla.redhat.com/show_bug.cgi?id=1880268), BZ#1820670

|

`xorg-x11-drv-qxl`

|

BZ#1642887

|

`xorg-x11-server`

|

BZ#1698565

|

`yum`

|

[BZ#1788154](https://bugzilla.redhat.com/show_bug.cgi?id=1788154)

|

other

|

JIRA:RHELPLAN-45950, JIRA:RHELPLAN-57572, BZ#1640697, BZ#1659609, [BZ#1687900](https://bugzilla.redhat.com/show_bug.cgi?id=1687900), BZ#1697896, BZ#1790635, BZ#1823398, BZ#1757877, JIRA:RHELPLAN-25571, BZ#1777138, JIRA:RHELPLAN-27987, JIRA:RHELPLAN-28940, JIRA:RHELPLAN-34199, JIRA:RHELPLAN-57914, [BZ#1897383](https://bugzilla.redhat.com/show_bug.cgi?id=1897383), [BZ#1900019](https://bugzilla.redhat.com/show_bug.cgi?id=1900019), [BZ#1839151](https://bugzilla.redhat.com/show_bug.cgi?id=1839151), [BZ#1780124](https://bugzilla.redhat.com/show_bug.cgi?id=1780124), JIRA:RHELPLAN-42395, [BZ#1889736](https://bugzilla.redhat.com/show_bug.cgi?id=1889736), BZ#1842656, JIRA:RHELPLAN-45959, JIRA:RHELPLAN-45958, JIRA:RHELPLAN-45957, JIRA:RHELPLAN-45956, JIRA:RHELPLAN-45952, JIRA:RHELPLAN-45945, JIRA:RHELPLAN-45939, JIRA:RHELPLAN-45937, JIRA:RHELPLAN-45936, JIRA:RHELPLAN-45930, JIRA:RHELPLAN-45926, JIRA:RHELPLAN-45922, JIRA:RHELPLAN-45920, JIRA:RHELPLAN-45918, JIRA:RHELPLAN-45916, JIRA:RHELPLAN-45915, JIRA:RHELPLAN-45911, JIRA:RHELPLAN-45910, JIRA:RHELPLAN-45909, JIRA:RHELPLAN-45908, JIRA:RHELPLAN-45906, JIRA:RHELPLAN-45904, JIRA:RHELPLAN-45900, JIRA:RHELPLAN-45899, JIRA:RHELPLAN-45884, JIRA:RHELPLAN-37573, JIRA:RHELPLAN-37570, JIRA:RHELPLAN-49954, JIRA:RHELPLAN-50002, JIRA:RHELPLAN-43531, JIRA:RHELPLAN-48838, [BZ#1873567](https://bugzilla.redhat.com/show_bug.cgi?id=1873567), [BZ#1866695](https://bugzilla.redhat.com/show_bug.cgi?id=1866695), JIRA:RHELPLAN-14068, JIRA:RHELPLAN-7788, JIRA:RHELPLAN-40469, JIRA:RHELPLAN-42617, JIRA:RHELPLAN-30878, JIRA:RHELPLAN-37517, JIRA:RHELPLAN-55009, JIRA:RHELPLAN-42396, BZ#1836211, JIRA:RHELPLAN-57564, JIRA:RHELPLAN-57567, [BZ#1890499](https://bugzilla.redhat.com/show_bug.cgi?id=1890499), JIRA:RHELPLAN-40234, JIRA:RHELPLAN-56676, JIRA:RHELPLAN-14754, JIRA:RHELPLAN-51289, [BZ#1893174](https://bugzilla.redhat.com/show_bug.cgi?id=1893174), BZ#1690207, JIRA:RHELPLAN-1212, BZ#1559616, [BZ#1889737](https://bugzilla.redhat.com/show_bug.cgi?id=1889737), [BZ#1812552](https://bugzilla.redhat.com/show_bug.cgi?id=1812552), JIRA:RHELPLAN-14047, [BZ#1769727](https://bugzilla.redhat.com/show_bug.cgi?id=1769727), JIRA:RHELPLAN-27394, JIRA:RHELPLAN-27737, JIRA:RHELPLAN-41549, BZ#1642765, JIRA:RHELPLAN-10304, BZ#1646541, BZ#1647725, [BZ#1686057](https://bugzilla.redhat.com/show_bug.cgi?id=1686057), [BZ#1748980](https://bugzilla.redhat.com/show_bug.cgi?id=1748980), BZ#1827628, [BZ#1871025](https://bugzilla.redhat.com/show_bug.cgi?id=1871025), [BZ#1871953](https://bugzilla.redhat.com/show_bug.cgi?id=1871953), BZ#1874892, [BZ#1893767](https://bugzilla.redhat.com/show_bug.cgi?id=1893767), JIRA:RHELPLAN-60226

# Appendix B. Revision history

`0.3-5`

Thu Apr 27 2023, Gabriela Fialová (gfialova@redhat.com)

- Added a known issue JIRA:RHELPLAN-155168 (Identity Management).

`0.3-4`

Fri Apr 29 2022, Lenka Špačková (lspackova@redhat.com)

- Updated Deprecated functionality introduction.
- Fixed typo in BZ#1605216.
- Fixed broken links.

`0.3-3`

Tue Apr 05 2022, Jaroslav Klech (jklech@redhat.com)

- Added a bug fix BZ#1666538 (Kernel).

`0.3-2`

Thu Mar 17 2022, Jaroslav Klech (jklech@redhat.com)

- Added a known issue (Kernel).

`0.3-1`

Fri Feb 04 2022, Lucie Maňásková (lmanasko@redhat.com)

- Added deprecated functionality BZ#1794513 (Filesystems and storage).

`0.3-0`

Thu Dec 23 2021, Lenka Špačková (lspackova@redhat.com)

- Added information about the Soft-RoCE driver, `rdma_rxe`, to Technology Previews BZ#1605216 and Deprecated Functionality BZ#1878207 (Kernel).

`0.2-9`

Thu Oct 07 2021, Lenka Špačková (lspackova@redhat.com)

- Updated the known issue BZ#1942330 (Dynamic programming languages, web and database servers).

`0.2-8`

Tue Oct 05 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added a deprecated functionality BZ#1999620 (Shells and command-line tools).

`0.2-7`

Thu Aug 19 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added the Package management with YUM/DNF to the Distribution chapter.
- Updated the text of BZ#1708456 (Krenel).

`0.2-6`

Fri Jul 9 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated text for JIRA:RHELPLAN-34199(Security).

`0.2-5`

Wed Jun 23 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added information about removal of AlternateTab in BZ#1922488 (Desktop).

`0.2-4`

Fri May 21 2021, Lenka Špačková (lspackova@redhat.com)

- Updated information about OS conversion in Overview.

`0.2-3`

Thu May 20 2021, Lenka Špačková (lspackova@redhat.com)

- Added a workaround to the known issue BZ#1942330 (Dynamic programming languages, web and database servers).

`0.2-2`

Fri May 14 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added a new feature BZ#1944677 about .NET 5 support (Compilers and development tools).
- Added a new feature xfer:BZ-1959289[BZ#1959289] (RHEL System Roles).
- Updated information about the `xdp-tools` package in BZ#1820670 (Networking) and in BZ#1780124 (Kernel).

`0.2-1`

Mon Apr 19 2021, Lenka Špačková (lspackova@redhat.com)

- Added a known issue BZ#1942330 (Dynamic programming languages, web and database servers).

`0.2-0`

Tue Apr 13 2021, Lenka Špačková (lspackova@redhat.com)

- Added a known issue (Installer and image creation).

`0.1-9`

Tue Apr 06 2021, Lenka Špačková (lspackova@redhat.com)

- Improved the list of supported architectures.

`0.1-8`

Wed Mar 31 2021, Lenka Špačková (lspackova@redhat.com)

- Updated information about OS conversions with the availability of the supported `Convert2RHEL` utility.

`0.1-7`

Mon Mar 29 2021, Lucie Maňásková (lmanasko@redhat.com)

- Updated the New features section (Kernel).

`0.1-6`

Thu Feb 25 2021, Lenka Špačková (lspackova@redhat.com)

- Fixed CentOS Linux name.

`0-1-5`

Tue Feb 23 2021, Lucie Maňásková (lmanasko@redhat.com)

- Add a known issues (Identity Management).
- Add a note about the `podman` utility rebase to the RHEL 8.3.1 section.

`0-1-4`

Thu Feb 18 2021, Jaroslav Klech (jklech@redhat.com)

- Adds a known issue (Kernel).
- Fix links for an enhancement (Kernel).

`0-1-3`

Tue Feb 16 2021, Lenka Špačková (lspackova@redhat.com)

- Release of the Red Hat Enterprise Linux 8.3.1 Release Notes.
- Update in-place upgrade section in Overview with the release of the [RHBA-2021:0569](https://access.redhat.com/errata/RHBA-2021:0569) advisory.

`0-1-2`

Fri Feb 12 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added two known issues (Security, Installer).

`0-1-1`

Wed Feb 10 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added a known issue (Virtualization).

`0-1-0`

Wed Feb 03 2021, Lenka Špačková (lspackova@redhat.com)

- Added a note about the consolidation of network configuration in the kernel command line under the `ip` parameter (Networking).
- Added `mercurial` to deprecated packages.
- Added a known issue related to Witherspoon hosts (Virtualization).

`0-0-9`

Fri Jan 29 2021, Lucie Maňásková (lmanasko@redhat.com)

- Added new bug fix description (Security).
- Added a note about deprecation of the `mailman` package (Software management).
- Updated the New features section (Security, Identity Management).
- Added Technology Preview note about the `systemd-resolved` service.
- Other minor updates.

`0.0-8`

Mon Dec 14 2020, Lucie Maňásková (lmanasko@redhat.com)

- Updated the Known issues section and the Bug fixes section.

`0.0-7`

Fri Nov 27 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added a bug fix for issue with `fapolicyd` (Security).
- More updates to the Bug Fixes section.
- Added a note about deprecation of the Podman varlink-based REST API V1 (Containers).
- Updated the New features section.
- Added new Known issue about replicating blueprints from the `lorax-composer` back end to the new `osbuild-composer` back end (Image Builder).

`0.0-6`

Fri Nov 20 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added an OpenSCAP bug fix description (Security).
- Updated the New features section (Software management).

`0.0-5`

Wed Nov 18 2020, Lenka Špačková (lspackova@redhat.com)

- Added information about conversion from Oracle Linux or CentOS Linux to RHEL (Overview).

`0.0-4`

Thu Nov 12 2020, Lenka Špačková (lspackova@redhat.com)

- Added information about `Node.js 14.15.0` released with the [RHEA-2020:5101](https://access.redhat.com/errata/RHEA-2020:5101) advisory.

`0.0-3`

Wed Nov 11 2020, Lucie Maňásková (lmanasko@redhat.com)

- Added description about Omni-Path Architecture (OPA) host software support to New features.

`0.0-2`

Mon Nov 09 2020, Lenka Špačková (lspackova@redhat.com)

- Added Intel Tiger Lake graphics as a Technology Preview (Graphics infrastructures).

`0.0-1`

Wed Nov 04 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.3 Release Notes.

`0.0-0`

Tue Jul 28 2020, Lucie Maňásková (lmanasko@redhat.com)

- Release of the Red Hat Enterprise Linux 8.3 Beta Release Notes.

# Legal Notice

Copyright © 2023 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.
