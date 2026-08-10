---
title: "Troubleshoot Ansible Errors When Configuring Junos Devices | Ansible for Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-ansible-configuration-errors-troubleshooting-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-configuration-errors-troubleshooting.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Troubleshoot Configuration Timeout Errors - Troubleshoot Configuration Lock Errors - Troubleshoot Configuration Load Errors - Troubleshoot Commit Errors Troublesh"
---

# Troubleshoot Ansible Errors When Configuring Junos Devices | Ansible for Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-configuration-errors-troubleshooting.html (capture: 2025-10-10, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-configuration-errors-troubleshooting.html (Juniper Junos OS documentation, fetched 2025-10-10)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Troubleshoot Configuration Timeout Errors

-

Troubleshoot Configuration Lock Errors

-

Troubleshoot Configuration Load Errors

-

Troubleshoot Commit Errors

# Troubleshoot Ansible Errors When Configuring Junos Devices

The following sections outline errors that you might encounter when using the `juniper.device.config` module to configure Junos devices. These sections also present potential causes and solutions for each error.

## Troubleshoot Configuration Timeout Errors

- Problem
- Cause
- Solution

### Problem

#### Description

The module generates a `TimeoutExpiredError` error message and fails to update the device configuration.

### Cause

The default time for a NETCONF RPC to time out is 30 seconds. Large configuration changes might exceed this value causing the operation to time out before the configuration can be uploaded and committed.

### Solution

To accommodate configuration changes that might require a commit time that is longer than the default RPC timeout interval, set the module’s `timeout` argument to an appropriate value and re-run the playbook.

## Troubleshoot Configuration Lock Errors

- Problem
- Cause
- Solution

### Problem

#### Description

The module generates an error message indicating that the configuration database cannot be locked. For example:

or

### Cause

A configuration lock error can occur for the following reasons:

-

Another user has an exclusive lock on the configuration.

-

Another user made changes to the configuration database but has not yet committed the changes.

-

The user executing the Ansible module does not have permissions to configure the device.

### Solution

The `LockError` message string usually indicates the root cause of the issue. If another user has modified or has an exclusive lock on the configuration, wait until the changes are committed or the lock is released, and execute the playbook again. If the cause is that the user does not have permissions to configure the device, either execute the playbook with a user who has the necessary permissions, or if appropriate, configure the Junos device to give the current user the necessary permissions to make the changes.

## Troubleshoot Configuration Load Errors

- Problem
- Cause
- Solution

### Problem

#### Description

The module generates a `ConfigLoadError` error message indicating that the configuration cannot be modified because permission is denied.

### Cause

The Ansible module generates this error message when the user executing the module has permission to modify the configuration but does not have permission to alter the requested section of the configuration.

### Solution

To solve this issue, either execute the playbook with a user who has the necessary permissions, or if appropriate, configure the Junos device to give the current user the necessary permissions to make the changes.

## Troubleshoot Commit Errors

- Problem
- Cause
- Solution

### Problem

#### Description

The module generates a `CommitError` error message indicating that the commit operation failed due to a configuration lock error.

### Cause

A configuration lock error can occur for the reasons described in Troubleshoot Configuration Lock Errors. However, a configuration lock failed message might be generated as part of a `CommitError` instead of a `LockError`. This situation can occur when a task requests a commit check and a commit operation, and the device initiates the commit operation before the commit check operation releases the configuration lock.

### Solution

To enable sufficient time for the device to complete the commit check operation and release the configuration lock before initiating the commit operation, set the module’s `check_commit_wait` parameter to an appropriate value and re-run the playbook. The `check_commit_wait` value is the number of seconds to wait between the commit check and commit operations.

The following sample task waits five seconds between the commit check and commit operations:

### Related Documentation

- Use Ansible to Configure Junos Devices
