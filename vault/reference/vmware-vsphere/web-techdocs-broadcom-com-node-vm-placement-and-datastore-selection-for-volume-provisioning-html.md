---
title: "Node VM Placement and Datastore Selection for Volume Provisioning"
type: reference
domain: vmware-vsphere
slug: web-techdocs-broadcom-com-node-vm-placement-and-datastore-selection-for-volume-provisioning-html
tier: reference
source: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/using-vsphere-container-storage-plug-in/provisioning-block-volumes-with-vsphere-container-storage-plug-in/node-vm-placement-and-datastore-selection-for-volume-provisioning.html
family: web-techdocs-broadcom-com
documentKind: "Web"
abstract: "When a storage policy is not specified in the StorageClass, the vSphere Container Storage Plug-in looks for a shared, accessible datastore that can be accessed by all nodes in the Kubernetes cluster. Information on this page applies only to vSphere Container Storage Plug-in versi"
---

# Node VM Placement and Datastore Selection for Volume Provisioning

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/using-vsphere-container-storage-plug-in/using-vsphere-container-storage-plug-in-for-hci-mesh-deployment.html (capture: 2025-06-23, via wayback).
> Cite as `web:https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/container-storage-plugin/3-0/getting-started-with-vmware-vsphere-container-storage-plug-in-3-0/using-vsphere-container-storage-plug-in/using-vsphere-container-storage-plug-in-for-hci-mesh-deployment.html (Broadcom TechDocs — VMware vSphere, fetched 2025-06-23)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

vSphere Container Storage Plug-in version 3.1.0 and later supports vSAN HCI feature for block volumes on vSphere version 7.0 Update 3 and later. vSAN HCI provides compute resources and storage resources. The datastore can be shared across clusters in the same data center, and across clusters managed by remote vCenter instances. vSAN HCI does not support remote vSAN datastores on stretched clusters. For more information on sharing remote datastores with vSAN HCI, see *Sharing Remote Datastores* in the Administering VMware vSAN documentation.

## Considerations when Using vSAN HCI with vSphere Container Storage Plug-in

When you use vSAN HCI capabilities with vSphere Container Storage Plug-in, consider the following:

- If you have a SPBM policy that is compatible with all the vSAN datastores in a vSAN HCI deployment, you can use it in StorageClasses in the Kubernetes cluster. However, vSphere Container Storage Plug-in will select a local vSAN datastore or a remote vSAN datastore for volume placement. If there is a difference in data path performance between the two types of datastores, and if you want to offer two different SLAs for your applications, you can create two separate policies and storage classes.
- If you have two vSAN clusters and have mounted a remote vSAN datastore on one of the clusters, you can create two SPBM policies per cluster. One policy is assigned for the local vSAN datastore, and the other one is assigned for the remote vSAN datastore. Later, create two StorageClass objects in the Kubernetes cluster, one for each policy. This allows you to assign different SLAs for the two datastores. Use the following examples to create a SPBM policy for every vSAN cluster.

```

kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
name: block-volume-local-vsan-cluster
provisioner: csi.vsphere.vmware.com
parameters:
storagepolicyname: "local-vsan-cluster-policy"
```

```
kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
name: block-volume-remote-vsan-cluster
provisioner: csi.vsphere.vmware.com
parameters:
storagepolicyname: "remote-vsan-cluster-policy"
```

## Limitations

The following limitations apply when you use vSphere Container Storage Plug-in with vSAN HCI deployment.

- vSphere Container Storage Plug-in does not support RWX and File Volumes.
- All objects that comprise a VM must reside on the same datastore. For more information, see *Sharing Remote Datastores* in the Administering VMware vSAN documentation.
- vSphere Container Storage Plug-in version 3.1.0 does not support vSAN stretch in combination with vSAN HCI.

Using vSphere Container Storage Plug-in

---

Content feedback and comments
