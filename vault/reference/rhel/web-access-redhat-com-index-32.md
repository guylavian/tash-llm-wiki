---
title: "Accessing Identity Management services Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-32
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/accessing_identity_management_services/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge **Additional resources** - [Log Files](http://httpd.apache.org/docs/current/logs.html) in the Apache documentation 9.6. Certificate System log files in IdM The following table presents directories and files that the I"
---

# Accessing Identity Management services Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/accessing_identity_management_services/index (capture: 2024-04-25, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/accessing_identity_management_services/index (RHEL 9 documentation (html-single), fetched 2024-04-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

**Additional resources**

- [Log Files](http://httpd.apache.org/docs/current/logs.html) in the Apache documentation

## 9.6. Certificate System log files in IdM

The following table presents directories and files that the Identity Management (IdM) Certificate System uses to log information.

**Table 9.3. Certificate System log files**

| Directory or File | Description
|

`/var/log/pki/pki-ca-spawn.*time_of_installation*.log`

|

The installation log for the IdM certificate authority (CA).

|

`/var/log/pki/pki-kra-spawn.*time_of_installation*.log`

|

The installation log for the IdM Key Recovery Authority (KRA).

|

`/var/log/pki/pki-tomcat/`

|

The top level directory for PKI operation logs. Contains CA and KRA logs.

|

`/var/log/pki/pki-tomcat/ca/`

|

Directory with logs related to certificate operations. In IdM, these logs are used for service principals, hosts, and other entities which use certificates.

|

`/var/log/pki/pki-tomcat/kra`

|

Directory with logs related to KRA.

|

`/var/log/messages`

|

Includes certificate error messages among other system messages.

**Additional resources**

- [Configuring subsystem logs](https://access.redhat.com/documentation/en-us/red_hat_certificate_system/9/html/administration_guide/logs) in the Red Hat Certificate System *Administration Guide*

## 9.7. Kerberos log files in IdM

The following table presents directories and files that Kerberos uses to log information in Identity Management (IdM).

**Table 9.4. Kerberos Log Files**

| Directory or File | Description
|

`/var/log/krb5kdc.log`

|

The primary log file for the Kerberos KDC server.

|

`/var/log/kadmind.log`

|

The primary log file for the Kerberos administration server.

|

Locations for these files are configured in the `krb5.conf` file. They can be different on some systems.

## 9.8. DNS log files in IdM

The following table presents directories and files that DNS uses to log information in Identity Management (IdM).

**Table 9.5. DNS log files**

| Directory or File | Description
|

`/var/log/messages`

|

Includes DNS error messages and other system messages. DNS logging in this file is not enabled by default. To enable it, enter the `# /usr/sbin/rndc querylog` command. The command results in the following lines being added to `var/log/messages`:

`Jun 26 17:37:33 r8server named-pkcs11[1445]: received control channel command 'querylog'`

`Jun 26 17:37:33 r8server named-pkcs11[1445]: query logging is now on`

To disable logging, run the command again.

## 9.9. Custodia log files in IdM

The following table presents directories and files that Custodia uses to log information in Identity Management (IdM).

**Table 9.6. Custodia Log Files**

| Directory or File | Description
|

`/var/log/custodia/`

|

Log file directory for the Custodia service.

## 9.10. Additional resources

- [Viewing Log Files](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/assembly_troubleshooting-problems-using-log-files_configuring-basic-system-settings). You can use `journalctl` to view the logging output of `systemd` unit files.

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
