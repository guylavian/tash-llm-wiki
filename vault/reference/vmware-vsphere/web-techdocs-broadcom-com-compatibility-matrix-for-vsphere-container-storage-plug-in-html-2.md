---
title: "Compatibility Matrices for vSphere Container Storage Plug-in"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-compatibility-matrix-for-vsphere-container-storage-plug-in-html-2
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/vsphere-container-storage-plug-in-concepts/compatibility-matrix-for-vsphere-container-storage-plug-in.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "Each version of vSphere Container Storage Plug-in must be compatible with an appropriate vSphere version. In addition, vSphere Container Storage Plug-in has the minimum and maximum Kubernetes version requirement. vSphere Versions Compatible with vSphere Container Storage Plug-in"
---

# Compatibility Matrices for vSphere Container Storage Plug-in

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/vsphere-container-storage-plug-in-concepts/compatibility-matrix-for-vsphere-container-storage-plug-in.html (capture: 2025-07-19, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/vsphere-container-storage-plug-in-concepts/compatibility-matrix-for-vsphere-container-storage-plug-in.html (Broadcom TechDocs — VMware vSphere, fetched 2025-07-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Each version of vSphere Container Storage Plug-in must be compatible with an appropriate vSphere version. In addition, vSphere Container Storage Plug-in has the minimum and maximum Kubernetes version requirement.

## vSphere Versions Compatible with vSphere Container Storage Plug-in

As a general rule, when you upgrade your vSphere environment, upgrade vSphere Container Storage Plug-in to a minimum recommended version.In addition, availability of specific Kubernetes functionality that vSphere Container Storage Plug-in supports might require a combination of specific vSphere and vSphere Container Storage Plug-in versions. Make sure that you follow these requirements. See Supported Kubernetes Functionality.
| vSphere version | Minimum recommended version of vSphere Container Storage Plug-in
| 9.0 | 3.4.0
| 8.0 Update 3 | 3.3.0
| 8.0 Update 2 | 3.0.0
| 8.0 Update 1 | 2.7.1
| 8.0 | 2.7
| 7.0 Update 3 | 2.4
| 7.0 Update 2 | 2.2
| 7.0 P05 | 2.6
| 7.0 P04 | 2.5
| 7.0 P03 | 2.3 When you use vSphere Container Storage Plug-in with vSphere, the following considerations apply:

- Make sure that your vCenter and ESX versions match. If you have a newer vCenter version, but older ESX hosts, new features added in the latest vCenter do not work until you upgrade all ESX hosts to the newer version.
- For bug fixes and performance improvements, you can deploy the latest patch version of vSphere Container Storage Plug-in without upgrading vSphere. The driver is backward compatible with older vSphere releases.

## Kubernetes Versions Compatible with vSphere Container Storage Plug-in

VMware supports vSphere Container Storage Plug-in versions until they reach their End Of Life (EOL) dates. To take advantage of critical bug fixes, make sure to upgrade to the latest patch release available for each minor version of vSphere Container Storage Plug-in.
| vSphere Container Storage Plug-in | Minimum Kubernetes Release | Maximum Kubernetes Release | EOL Date
| 3.5.0 | 1.31 | 1.33 | March 2027
| 3.4.0 | 1.30 | 1.32 | March 2027
| 3.3.1 | 1.27 | 1.31 | September 2026
| 3.3.0 | 1.28 | 1.30 | September 2026
| 3.2.0 | 1.27 | 1.29 | March 2026
| 3.1.2 | 1.26 | 1.28 | September 2025
| 3.1.1 | 1.26 | 1.28 | September 2025
| 3.1.0 | 1.26 | 1.28 | September 2025
| 3.0.3 | 1.24 | 1.27 | March 2025
| 3.0.2 | 1.24 | 1.27 | March 2025
| 3.0.1 | 1.24 | 1.27 | March 2025
| 3.0.0 | 1.24 | 1.27 | March 2025 vSphere Container Storage Plug-in Concepts

## Supported Kubernetes Functionality

Level of support that vSphere Container Storage Plug-in provides to Kubernetes features depends on the vSphere version. VMware fully supports features listed as GA. In addition, VMware provides support to GA (Kubernetes Beta) features that have been declared as GA with vSphere Container Storage Plug-in, but are still at a Beta stage with Kubernetes. Note that because feature details might change after they transition to the GA status with Kubernetes, you might need to perform additional configuration steps during the vSphere Container Storage Plug-in upgrade. For information about Kubernetes feature stages, see [https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/#using-a-feature](https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates/#using-a-feature). Some features might be supported only at Alpha or Beta level. Alpha and Beta features do not receive sufficient testing and are not recommended for production use. VMware Support team does not support issues reported for these features. Upgrades from Alpha to Beta and from Beta to GA are not supported, because each subsequent release might introduce incompatible changes. Alpha and Beta features are not documented in the Getting Started with VMware vSphere Container Storage Plug-in documentation. For information about Alpha and Beta features, see [https://github.com/kubernetes-sigs/vsphere-csi-driver/tree/master/docs/book/features](https://github.com/kubernetes-sigs/vsphere-csi-driver/tree/master/docs/book/features).
| Feature | Support Status | Minimum Required vSphere Container Storage Plug-in Version | vSphere 7.0 and Later | vSphere 6.7 Update 3
| Deploy Workloads on a Preferential Datastore in a Topology-Aware Environment | GA | 2.6.1 | Yes | Yes
| Topology-Aware Volume Provisioning (ReadWriteOnce access) | GA | 2.4.1 | Yes | Yes The following requirements must be met:

- Minimum vSphere version is 6.7 P06.
- Minimum vSphere Container Storage Plug-in version is 2.4.1.

| Topology-Aware Volume Provisioning (ReadWriteMany access) | GA | 3.2.0 | Yes Minimum vSphere version is 7.0 Update 3. | No
| WaitForFirstConsumer binding mode | GA | 2.4.0 | Yes | Yes
| vsphere-csi-controller multi replica feature | GA | 2.4.0 | Yes | Yes
| Thick volume provisioning | GA | 3.0 | Minimum vSphere version is 8.0 Update 1. | No
| Enable vSphere Container Storage Plug-in with Windows nodes | GA | 3.0 | Yes | No
| Enhanced object health in vSphere Client for vSAN datastores | GA | 2.0.0 | Yes | Yes
| Dynamic block PV support (ReadWriteOnce access) | GA | 2.0.0 | Yes | Yes
| Dynamic Virtual Volume (vVols) PV support | GA | 2.0.0 | Yes | Yes
| Static PV provisioning | GA | 2.0.0 | Yes | Yes
| Kubernetes multi-node control plane support | GA | 2.0.0 | Yes | Yes
| Offline volume expansion (block volume only) | GA (Kubernetes Beta. Minimum required Kubernetes version is 1.16.) |

- 2.0.0 with minimum vSphere 7.0
- 2.4.1 with minimum vSphere 6.7 Update 3 P06

| Yes Minimum vSphere Container Storage Plug-in version is 2.0.0. | Yes The following requirements must be met:

- Minimum vSphere version is 6.7 Update 3 P06*.
- Minimum vSphere Container Storage Plug-in version is 2.4.1.

| Encryption support via VMcrypt (block volume only) | GA | 2.0.0 | Yes | No
| Dynamic file PV support (ReadWriteMany access mode) through vSAN File Services on vSAN datastores | GA | 2.0.0 | Yes | No
| In-tree vSphere volume migration to CSI | GA (Kubernetes Beta) | 2.2.4 | Yes Minimum required vSphere version is 7.0 Update 2. | Yes For versions 2.3.2 and later, minimum required vSphere version is 6.7 Update 3 P06*.
| Online volume expansion support (block volume only) | GA (Kubernetes Beta. Minimum required Kubernetes version is 1.16.) | 2.2.0 | Yes Minimum required vSphere version is 7.0 Update 2. | No
| XFS file system support | GA | 3.0 | Yes | Yes
| Raw block volume support | GA | 3.0 | Yes | Yes
| Volume snapshot support (ReadWriteOnce access) | GA | 2.5.0 | Yes Minimum required vSphere version is 7.0 Update 3 | No
| Persistent volume support on vSAN stretched clusters (ReadWriteOnce access) | GA | 2.4.0 | Yes Minimum required vSphere version is 7.0 Update 3d | No
| Persistent volume support on vSAN stretched clusters (ReadWriteMany access) | GA | 2.7.0 | Yes Minimum required vSphere version is 7.0 Update 3 | No
| Deploying vSphere Container Storage Plug-in with Multiple vCenter Instances | GA | 3.0.0 | Yes | Yes

## Upgrading vSphere Container Storage Plug-in

- You can upgrade vSphere Container Storage Plug-in from any lower version to a higher version.
- vSphere Container Storage Plug-in is backward and forward compatible to vSphere releases.
- Features added in the latest vSphere releases do not work on the older vSphere Container Storage Plug-in.
- For more information about upgrading vSphere Container Storage Plug-in, see Upgrading vSphere Container Storage Plug-in.

---

Content feedback and comments
