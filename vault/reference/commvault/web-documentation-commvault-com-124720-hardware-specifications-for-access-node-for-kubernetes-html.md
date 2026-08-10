---
title: "Hardware Specifications for the Access Node for Kubernetes"
type: reference
domain: commvault
slug: web-documentation-commvault-com-124720-hardware-specifications-for-access-node-for-kubernetes-html
tier: reference
source: https://documentation.commvault.com/11.21/essential/124720_hardware_specifications_for_access_node_for_kubernetes.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Hardware Specifications for the Access Node for Kubernetes ** ** PDF this page PDF more pages **Updated Wednesday, November 04, 2020 On this page ** You must have at least one access node for Kubernetes. For fast"
---

# Hardware Specifications for the Access Node for Kubernetes

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.21/essential/124720_hardware_specifications_for_access_node_for_kubernetes.html (capture: 2021-01-26, via wayback).
> Cite as `web:https://documentation.commvault.com/11.21/essential/124720_hardware_specifications_for_access_node_for_kubernetes.html (Commvault product documentation, fetched 2021-01-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Hardware Specifications for the Access Node for Kubernetes

** **

PDF this page PDF more pages

**Updated Wednesday, November 04, 2020

## On this page **

You must have at least one access node for Kubernetes. For faster backups and restores, you can add more access nodes.

The hardware specifications for access nodes are as follows:

-

2 x vCPUs

-

4 GB RAM

-

100 MB of local disk space for the Commvault software

-

1GbE network interface for backup data

## Supported Operating Systems

-

Linux

-

Red Hat Linux 7.x, 8.x.

Commvault supports all 7.x and 8.x GA releases, see [Red Hat Enterprise Linux Release Dates](https://access.redhat.com/articles/3078).

-

CentOS 7.x, 8.x

Commvault supports all actively supported CentOS releases, see the [CentOS Manual](https://wiki.centos.org/Manuals/ReleaseNotes).

-

Windows

-

Microsoft Windows Server 2019 Editions

-

Microsoft Windows Server 2016 Editions

## Automatic Load Balancing Across Access Nodes

To manage your growing Kubernetes data, Commvault does not recommend increasing the hardware specifications of your access node. Instead, you can add additional access nodes (with identical hardware specifications) to your Kubernetes hypervisor. The Commvault software performs automatic load balancing across the access nodes.

## Network Port Requirements

Kubernetes protection will be coordinated and performed by the Commvault access nodes. In environments where a firewall exists between your access nodes and the Kubernetes cluster, the following ports are required to be open:

-

TCP: API_server_port_number incoming to your Kubernetes master server from the access nodes.

**

Note: The default port of kube-apiserver is 6443. To validate your cluster, run the following command on your API server:`grep server /etc/kubernetes/admin.conf`

No other ports are required.

## Firewall Considerations

The Commvault software requires a Layer 3 network connection between the access node and the Kubernetes API server endpoint on port 443 (or equivalent TLS-SSL port in the /etc/kubernetes/admin.conf file on the admin server).

## External Connectivity

-

Access to Docker Hub (https://hub.docker.com) from the Kubernetes cluster, to download the following docker image: https://hub.docker.com/_/debian.

**

Note: Commvault downloads and uses the debian:stretch-slim image to create a temporary container during backups.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
