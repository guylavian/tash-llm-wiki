---
title: "Understanding Ansible for Junos OS | Ansible for Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-ansible-overview-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/concept/junos-ansible-overview.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Ansible for Junos OS Overview - Benefits of Ansible and Ansible for Junos OS - Additional Resources Understanding Ansible for Junos OS You can use Ansible to depl"
---

# Understanding Ansible for Junos OS | Ansible for Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/concept/junos-ansible-overview.html (capture: 2025-09-05, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/concept/junos-ansible-overview.html (Juniper Junos OS documentation, fetched 2025-09-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Ansible for Junos OS Overview

-

Benefits of Ansible and Ansible for Junos OS

-

Additional Resources

# Understanding Ansible for Junos OS

You can use Ansible to deploy and manage Junos devices.

## Ansible for Junos OS Overview

Ansible is an IT automation framework that is used for infrastructure configuration management. Ansible supports automating the network infrastructure in addition to the compute and cloud infrastructure, and Juniper Networks supports using Ansible to manage Junos devices. You can use Ansible to perform operational and configuration tasks on Junos devices, including retrieving information, managing the configuration, installing and upgrading Junos OS, and resetting, rebooting, or shutting down managed devices.

Ansible comes in several varieties. You can use the following applications to manage Junos devices:

-

Ansible Core—Free, open-source, base version of Ansible

-

Red Hat Ansible Tower—Commercial application that is a superset of Ansible Core with additional features such as a visual dashboard, role-based access control, job scheduling, and graphical inventory management

-

AWX—Open-source upstream project for Ansible Tower

Ansible uses a client-server architecture. You install the Ansible software on the control node, which is a Unix-like system that performs operations on one or more managed nodes. Ansible uses an agentless architecture and thus does not require installing any Ansible-specific software on the managed devices. Although Ansible typically requires Python on the managed nodes, it is not required to manage Junos devices. Instead, Ansible for Junos OS requires all tasks to run locally on the Ansible control node and uses the Junos XML API over NETCONF to interface with Junos devices.

Ansible typically uses a push model in which the server sends state information to the managed nodes on demand. Ansible modules are discrete units of code that perform the requested functions on a node. The managed node executes the job and returns the result to the server. In general, Ansible modules are idempotent such that executing the same playbook or operation multiple times yields the same result, because the modules only apply a change if it’s required.

Juniper Networks and Ansible provide modules that enable you to manage Junos devices. The Juniper Networks modules are distributed through collections. For more information about the available collections and modules, see Understanding the Ansible for Junos OS Collections and Modules.

Ansible is written in Python, but it uses simple YAML syntax to express automation jobs. Thus, Ansible users can get started quickly, because they do not require extensive knowledge of Python to use Ansible. Ansible also leverages the Jinja2 templating language to enable dynamic expressions and access to variables.

## Benefits of Ansible and Ansible for Junos OS

-

Use a simple, easy-to-learn syntax

-

Accelerate the time to deploy new network devices and applications

-

Provide an efficient and scalable solution for managing large numbers of devices

-

Increase operational efficiency by automating tasks and reducing the manual configuration and management of devices

-

Minimize risk and errors through standardization

-

Improve change management processes

-

Use an agentless architecture

## Additional Resources

This documentation assumes that the reader is familiar with the Ansible framework. Table 1 provides resources for using Ansible to manage Junos devices.

Table 1: Ansible for Junos OS Resources
|

Resource

|

Description

|

URL

|

Ansible for Junos OS documentation

|

Documentation detailing how to use Ansible to manage Junos devices.

|

[https://www.juniper.net/documentation/product/us/en/ansible-for-junos-os/](https://www.juniper.net/documentation/product/us/en/ansible-for-junos-os/)

|

Ansible for Junos OS modules overview

|

Documentation that outlines the different modules available for managing Junos devices.

|

Understanding the Ansible for Junos OS Collections and Modules

|

Ansible Galaxy

|

Ansible Galaxy website and Juniper Networks Ansible Galaxy content.

|

[https://galaxy.ansible.com](https://galaxy.ansible.com)

[https://galaxy.ansible.com/ui/namespaces/juniper/](https://galaxy.ansible.com/ui/namespaces/juniper/)

|

Ansible website and documentation

|

Official Ansible website and documentation.

|

[https://www.ansible.com](https://www.ansible.com)

[https://docs.ansible.com/](https://docs.ansible.com/)

|

GitHub repository

|

Public repository for the Ansible for Junos OS project. This repository includes the most current source code, installation instructions, and release note summaries for all releases.

|

[https://github.com/Juniper/ansible-junos-stdlib/](https://github.com/Juniper/ansible-junos-stdlib/)

|

Juniper Networks `juniper.device` collection

|

Download site and API reference documentation for the Juniper Networks `juniper.device` collection.

|

[https://galaxy.ansible.com/ui/repo/published/juniper/device/](https://galaxy.ansible.com/ui/repo/published/juniper/device/)

[https://ansible-juniper-collection.readthedocs.io/](https://ansible-juniper-collection.readthedocs.io/)

### Related Documentation

- Understanding the Ansible for Junos OS Collections and Modules
- Ansible for Junos OS Server Requirements
- Set up Ansible for Junos OS Managed Nodes
- Create and Execute Ansible Playbooks to Manage Junos Devices
