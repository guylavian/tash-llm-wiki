---
title: "Troubleshoot Ansible Collection and Module Errors When Managing Junos Devices | Ansible for Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-ansible-playbook-troubleshooting-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-playbook-troubleshooting.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Problem - Cause - Solution Troubleshoot Ansible Collection and Module Errors When Managing Junos Devices Problem Description During execution of an Ansible playbo"
---

# Troubleshoot Ansible Collection and Module Errors When Managing Junos Devices | Ansible for Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-playbook-troubleshooting.html (capture: 2026-04-12, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-playbook-troubleshooting.html (Juniper Junos OS documentation, fetched 2026-04-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Problem

-

Cause

-

Solution

# Troubleshoot Ansible Collection and Module Errors When Managing Junos Devices

## Problem

### Description

During execution of an Ansible playbook, the control node generates an error that the `juniper.device` collection was not found, that no action was detected in the task, or that the module could not be resolved. For example:

or

## Cause

The Ansible control node cannot locate the `juniper.device` collection and associated modules.

## Solution

The `juniper.device` collection is hosted on the Ansible Galaxy website. In order to use the modules in the collection, you must install the collection on the Ansible control node and also reference it in your playbook.

To install the `juniper.device` collection on the Ansible control node, execute the `ansible-galaxy collection install` command, and specify `juniper.device`.

Note:

If you do not install the collection in the default location, you might need to define the path to it in your Ansible setup. For more information about installing collections and specifying the path, see the official [Ansible documentation](https://docs.ansible.com/).

To use the `juniper.device` collection modules, reference the fully qualified collection name when you execute a module. For example:

### Related Documentation

- Ansible for Junos OS Server Requirements
- Understanding the Ansible for Junos OS Collections and Modules
