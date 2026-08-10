---
title: "Supported Configurations for Kubernetes"
type: reference
domain: commvault
slug: web-documentation-commvault-com-123637-supported-configurations-for-kubernetes-html
tier: reference
source: https://documentation.commvault.com/11.22/essential/123637_supported_configurations_for_kubernetes.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Supported Configurations for Kubernetes ** ** PDF this page PDF more pages **Updated Tuesday, July 20, 2021 On this page ** Verify that your environment meets the system requirements for Kubernetes. General Requi"
---

# Supported Configurations for Kubernetes

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.22/essential/123637_supported_configurations_for_kubernetes.html (capture: 2021-08-05, via wayback).
> Cite as `web:https://documentation.commvault.com/11.22/essential/123637_supported_configurations_for_kubernetes.html (Commvault product documentation, fetched 2021-08-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Supported Configurations for Kubernetes

** **

PDF this page PDF more pages

**Updated Tuesday, July 20, 2021

## On this page **

Verify that your environment meets the system requirements for Kubernetes.

## General Requirements

Your Kubernetes environment must include the following:

-

At least one Linux or Windows host that can communicate with the Kubernetes cluster. The host must have the Virtual Server Agent (VSA) package installed. This computer is referred to as an access node. See Hardware Specifications for the Access Node for Kubernetes.

A single access node can communicate with multiple Kubernetes endpoints.

-

A Kubernetes cluster that has access to the kube-apiserver endpoint (for example, https://kube-apiserver`:`kube-apiserver_port_number). The default API port is 443.

-

One of the following, for authentication:

-

A Kubernetes service account with cluster-wide privilege. See Getting Started with Kubernetes.

## Supported Kubernetes Distributions

All [CNCF-certified](https://landscape.cncf.io/category=certified-kubernetes-distribution,certified-kubernetes-hosted&format=card-mode&grouping=category) Kubernetes distributions. Kubernetes revision versions 1.19.x-1.14.x.

The following distributions are validated by Commvault:

-

Red Hat OpenShift Container Platform (RHOCP) version 4.6-4.2, 3.11-3.9.

**

Note: No CSI integration for OpenShift 3.x. Point-in-time snapshots are not supported. Protection from live volumes only.

-

[Google Anthos 1.7, 1.6, 1.5, and 1.4](https://cloud.google.com/anthos/docs/version-and-upgrade-support) (for GKE, AKS, EKS, and Red Hat OKE managed clusters)

-

[Azure Kubernetes Service](https://azure.microsoft.com/en-au/services/kubernetes-service/) (AKS)

-

[Amazon Elastic Kubernetes Service](https://aws.amazon.com/eks/) (EKS)

-

[Google Kubernetes Engine](https://cloud.google.com/kubernetes-engine/) (GKE)

For Docker Enterprise Edition (EE), all worker nodes must be either in mixed mode (recommended) or Kubernetes mode. For more information, go to the [Docker blog](https://www.docker.com/blog/integrating-kubernetes-docker-enterprise-edition-2-0-top-10-questions-docker-virtual-event/) site.

## Supported Cloud Native Storage

Containers must reside on storage that has a registered Cloud Storage Interface (CSI) v1.2, 1.1, 1.0, or 0.3 driver with snapshot support.

Containers must have a registered StorageClass and the access mode set to Read Write Once (RWO).

**

Note: You must install the CSI driver that is relevant to your storage provider, and configure a Kubernetes storage class to utilize the CSI driver.

For a list of supported CSI drivers, see [Kubernetes production CSI drivers list](https://kubernetes-csi.github.io/docs/drivers.html).

The following CSI drivers are validated by Commvault:

|

CSI plugin

|

CSI driver

|

Snapshot verified

|

Hedvig

For Hedvig, you must shut down the application to perform an in-place volume level restore.

|

io.hedvig.csi (v1.0.3)

|

Yes

|

AWS Elastic Block Storage

|

ebs.csi.aws.com

|

Yes

|

Azure Disk

For more information about the Azure Disk CSI driver, go to the GitHub documentation sites for [ReadMe](https://github.com/kubernetes-sigs/azuredisk-csi-driver/blob/master/README.md) and [E2E usage example](https://github.com/kubernetes-sigs/azuredisk-csi-driver/blob/master/deploy/example/e2e_usage.md).

|

disk.csi.azure.com

|

Yes

|

Ceph RBD

|

rbd.csi.ceph.com

|

Yes

|

GCE Persistent Disk

|

pd.csi.storage.gke.io

|

Yes

|

HPE

|

csi.hpe.com

|

Yes

|

NetApp

|

csi.trident.netapp.io

|

Yes

|

vSphere

|

csi.vsphere.vmware.com

|

Not available

## Resource Limits for Commvault Temporary Pods

Commvault spawns temporary pods during backup and recovery operations. Commvault deploys one pod per persistent volume for backup, within the namespace of the volume being protected. The temporary pods are deployed with the following deployment limits:

The temporary pods request compute resources of cpu:250m and memory:64Mi, with a limit of cpu:500m and memory:128Mi.

### YAML Snippet of Commvault Pods

```
resources:
limits:
cpu: 500m
memory: 128Mi
requests:
cpu: 250m
memory: 64Mi
```

**

Important: Commvault currently does not support customization of pod resource limits.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
