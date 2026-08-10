---
title: "Troubleshoot Connection and Certificate Errors on Puppet Clients | Puppet for Junos OS current | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-puppet-connection-errors-troubleshooting-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-puppet/junos-puppet/topics/task/junos-puppet-connection-errors-troubleshooting.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Puppet Client Request Certificate Error - Puppet Client No Certificate Found Error Troubleshoot Connection and Certificate Errors on Puppet Clients The following"
---

# Troubleshoot Connection and Certificate Errors on Puppet Clients | Puppet for Junos OS current | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-puppet/junos-puppet/topics/task/junos-puppet-connection-errors-troubleshooting.html (capture: 2022-06-26, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-puppet/junos-puppet/topics/task/junos-puppet-connection-errors-troubleshooting.html (Juniper Junos OS documentation, fetched 2022-06-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Puppet Client Request Certificate Error

-

Puppet Client No Certificate Found Error

# Troubleshoot Connection and Certificate Errors on Puppet Clients

The following sections outline errors that you might encounter on Puppet clients running Junos OS. These sections also present potential causes and solutions for each error.

## Puppet Client Request Certificate Error

- Problem
- Cause
- Solution

### Problem

#### Description

The Puppet client generates an error that it cannot request a certificate from the Puppet master.

### Cause

The Puppet master might not be running an instance of the puppet master process.

On the Puppet master, review the list of active processes to determine whether the puppet master process is running. The output should include the `puppet` process if it is already running.

Alternatively, on the Puppet client, telnet to the Puppet master on port 8140. If the puppet master process is not running, the connection fails.

### Solution

If the Puppet master is not running an instance of the puppet master process, start the process by issuing the `puppet master` command with any required options. Then verify that the process is running.

## Puppet Client No Certificate Found Error

- Problem
- Cause
- Solution

### Problem

#### Description

The Puppet client generates a `no certificate found` error and fails to download the catalog from the Puppet master.

### Cause

The error might indicate that the certificate for the Puppet client is not signed.

### Solution

On the Puppet master, sign outstanding client certificate requests using the `puppet cert sign` command. For example:

See the official Puppet documentation for detailed information about Puppet commands.
