---
title: "Ansible for Junos OS Server Requirements | Ansible for Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-ansible-server-installing-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-server-installing.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Prerequisite Software - Install the juniper.device Collection - Use the Ansible for Junos OS Docker Image Ansible for Junos OS Server Requirements Juniper Network"
---

# Ansible for Junos OS Server Requirements | Ansible for Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-server-installing.html (capture: 2026-05-08, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/task/junos-ansible-server-installing.html (Juniper Junos OS documentation, fetched 2026-05-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Prerequisite Software

-

Install the juniper.device Collection

-

Use the Ansible for Junos OS Docker Image

# Ansible for Junos OS Server Requirements

Juniper Networks supports using Ansible to manage Junos devices and provides Ansible modules that you can use to perform operational and configuration tasks on the devices. Ansible supports Ansible Content Collections, or collections, starting in Ansible 2.10. The Juniper Networks modules are distributed through the following Ansible collection, which is hosted on the [Ansible Galaxy](https://galaxy.ansible.com) website:

-

`[juniper.device](https://galaxy.ansible.com/ui/repo/published/juniper/device/)` collection

You install Ansible on a control node with a Unix-like operating system. You can install Ansible and the Juniper Networks collection:

-

Directly on the configuration management server

-

Within a Python virtual environment

-

As a Docker container

The Juniper Networks [juniper/pyez-ansible](https://hub.docker.com/r/juniper/pyez-ansible/tags/) Docker image is a lightweight, self-contained system that bundles Ansible, the Juniper Networks modules, and all dependencies into a single portable container. The Docker container enables you to quickly run Ansible in interactive mode or as an executable package on any platform that supports Docker.

To install Ansible and the `juniper.device` collection under the system-installed Python or in Python virtual environment on the control node, see the following sections:

-

Prerequisite Software

-

Install the juniper.device Collection

To use the Ansible for Junos OS Docker image, see the following section:

-

Use the Ansible for Junos OS Docker Image

## Prerequisite Software

Before you install the Juniper Networks `juniper.device` collection and begin using Ansible to manage Junos devices, you must install the following prerequisite software in your selected environment on the Ansible control node. You can install the software under the system-installed Python or in a Python virtual environment.

-

Python 3.10 or later

-

Ansible 2.17 or later

-

Junos PyEZ (`junos-eznc`) Release 2.7.3 or later.

For installation instructions and current information about Junos PyEZ, see:

-

[Junos PyEZ documentation](https://www.juniper.net/documentation/product/en_US/junos-pyez)

-

[Junos PyEZ GitHub repository](https://github.com/Juniper/py-junos-eznc)

-

`[jxmlease](https://pypi.org/project/jxmlease/)` Python module, version 1.0.1 or later

-

`[looseversion](https://pypi.org/project/looseversion/)` Python module, version 1.3.0 or later

-

`[xmltodict](https://pypi.org/project/xmltodict/)` Python module, version 0.13.0 or later

-

Junos Snapshot Administrator in Python (JSNAPy) Release 1.3.7 or later (required to use the `jsnapy` module).

For installation instructions and current information about JSNAPy, see:

-

[JSNAPy GitHub repository](https://github.com/Juniper/jsnapy#installation)

-

[Junos Snapshot Administrator in Python Documentation](https://www.juniper.net/documentation/en_US/junos-snapshot1.0/information-products/pathway-pages/product/1.0/index-python.html)

## Install the juniper.device Collection

On the Ansible control node, you can install the `juniper.device` collection from the [Ansible Galaxy](https://galaxy.ansible.com/) website. Install the collection in the same environment where you installed Ansible and the other prerequisite software.

To install the `juniper.device` collection:

Issue the `ansible-galaxy collection install` command and specify the `juniper.device` collection.

## Use the Ansible for Junos OS Docker Image

Docker is a software container platform that is used to package and run an application and its dependencies in an isolated container. Juniper Networks provides [Docker images](https://hub.docker.com/r/juniper/pyez-ansible/tags/), which are automatically built for every new release of the Juniper Networks modules. The Docker image includes Python 3, Ansible, Junos PyEZ, the `juniper.device` collection, and Junos Snapshot Administrator in Python along with any required dependencies. You can run the container in interactive mode or use the container as an executable to run your playbooks.

To use the Ansible for Junos OS Docker image on your Ansible control node:

1. Install Docker.

See the Docker website at [https://www.docker.com](https://www.docker.com) for instructions on installing and configuring Docker on your specific operating system.

2. Download the [juniper/pyez-ansible](https://hub.docker.com/r/juniper/pyez-ansible/tags/) Docker image from Docker Hub.

-

To download the latest image, issue the following command:

Note:

The latest Ansible for Junos OS Docker image is built using the most recently committed code in the [Juniper/ansible-junos-stdlib](https://github.com/Juniper/ansible-junos-stdlib) GitHub source repository, which is under active development and might not be stable.

-

To download a specific image, append the appropriate release tag to the image name, for example, v1.0.0-collections.

3. Run the container.

For instructions on running the container, see the official usage examples at [https://github.com/Juniper/ansible-junos-stdlib/blob/master/README.md#docker](https://github.com/Juniper/ansible-junos-stdlib/blob/master/README.md#docker).

### Related Documentation

- Set up Ansible for Junos OS Managed Nodes
- Understanding Ansible for Junos OS
- Understanding the Ansible for Junos OS Collections and Modules
