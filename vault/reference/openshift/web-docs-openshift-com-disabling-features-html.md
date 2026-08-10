---
title: "Disabling Features using Feature Gates | Cluster Administration | OpenShift Container Platform 3.10"
type: reference
domain: openshift
slug: web-docs-openshift-com-disabling-features-html
tier: reference
source: https://docs.openshift.com/container-platform/3.10/admin_guide/disabling_features.html
family: web-docs-openshift-com
documentKind: "Web"
abstract: "You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-pla"
---

# Disabling Features using Feature Gates | Cluster Administration | OpenShift Container Platform 3.10

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.openshift.com/container-platform/3.10/admin_guide/disabling_features.html (capture: 2021-10-25, via wayback).
> Cite as `web:https://docs.openshift.com/container-platform/3.10/admin_guide/disabling_features.html (OpenShift Container Platform documentation, fetched 2021-10-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html) You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html)

- Disabling Features for a Cluster
- Disabling Features for a Node

- List of Feature Gates

As an administrator, you can turn off specific features to specific nodes or to the entire platform using *feature gates*.

For example, you can turn off new features for production clusters while leaving the features on for test clusters where you can fully test them.

If you disable a feature that appears in the web console, you might see that feature, but no objects are listed. For example, if you disable builds, you can see the **Builds** tab in the web console, but there are no builds present.

If you attempt to use commands associated with a disabled feature, such as `oc start-build`, OpenShift Container Platform displays an error.

| ** |

If you disable a feature that any application in the cluster relies on, the application might not function properly, depending upon the feature disabled and how the application uses that feature.

Feature gates use a `key=value` pair in the master configuration file (***/etc/origin/master/master-config.yaml***) and the and node configuration files that describe the feature you want to block.

To modify the node configuration files, update the node configuration maps as needed. Do not manually edit the `node-config.yaml` file.

For example, the following code turns off the Huge Pages feature:

```
kubernetesMasterConfig:
apiServerArguments:
feature-gates:
- HugePages=false ****(1)**
...
controllerArguments:
feature-gates:
- HugePages=false ****(1)**
```

| ****1** | A key/value pair that turns off a feature:

-

`true` enables the specified feature

-

`false` disables the specified feature

## Disabling Features for a Cluster

To turn off a feature for the entire cluster, edit the master configuration file, by default ***/etc/origin/master/master-config.yaml***:

1.

For the feature you want to turn off, enter: `<feature_name>=false` under `apiServerArguments` and `controllerArguments`.

For example:

```
kubernetesMasterConfig:
apiServerArguments:
feature-gates:
- HugePages=false
controllerArguments:
feature-gates:
- HugePages=false
```

2.

Restart the OpenShift Container Platform master service to apply the changes.

```
# master-restart api
# master-restart controllers
```

To re-enable a disabled feature, edit the master configuration files to remove the `<feature_name>=false` and restart the master services.

## Disabling Features for a Node

To turn off a feature for the node host, edit the appropriate node configuration map:

To modify the node configuration files: update the node configuration maps as needed. Do not manually edit the `node-config.yaml` file.

1.

For the feature you want to turn off, enter: `<feature_name>=false` under `kubeletArguments`.

For example:

```
kubeletArguments:
feature-gates:
- HugePages=false
```

2.

Restart the OpenShift Container Platform service for the changes to take effect:

```
# systemctl restart atomic-openshift-node.service
```

To re-enable a disabled feature, edit the node configuration files to remove the `<feature_name>=false` and restart the node services.

To modify the node configuration files, update the node configuration maps as needed. Do not manually edit the `node-config.yaml` file.

### List of Feature Gates

Use the following list to determine the name of the feature you want to disable:

| Feature gate | Description
|

**Accelerators**

|

Enables [Nvidia GPU](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) support when using Docker.

|

**AdvancedAuditing**

|

Enables Advanced Audit.

|

**APIListChunking**

|

Enables the API clients to retrieve LIST or GET resources from API server in chunks.

|

**APIResponseCompression**

|

Enables the compression of API responses for LIST or GET requests.

|

**AppArmor**

|

Enables AppArmor-based mandatory access control on Linux nodes when using Docker. For more information, see the [Kubernetes AppArmor documentation](https://kubernetes.io/docs/tutorials/clusters/apparmor/).

|

**BlockVolume**

|

Enables the definition and consumption of raw block devices in pods. For more information, see the [Kubernetes Raw Block Volume Support](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#raw-block-volume-support).

|

**CPUManager**

|

Enables container-level CPU affinity support. For more information, see Using CPU Manager.

|

**CRIContainerLogRotation**

|

Enables container log rotation for the CRI container runtime.

|

**CSIPersistentVolume**

|

Enables discovering and mounting volumes provisioned through a CSI (Container Storage Interface) compatible volume plugin. For more information, see the [CSI Volume Plugins in Kubernetes Design Documentation](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/storage/container-storage-interface.md).

|

**CustomPodDNS**

|

Enables customizing the DNS settings for a pod using the **dnsConfig** property.

|

**CustomResourceSubresources**

|

Enables **/status** and **/scale** subresources on resources created from CustomResourceDefinition. See Extending the Kubernetes API with Custom Resources.

|

**CustomResourceValidation**

|

Enables schema-based validation on resources created from a custom resource definition. For more information, see Extending the Kubernetes API with Custom Resources.

|

**DebugContainers**

|

Enables running a debugging container in a pod namespace to troubleshoot a running Pod.

|

**DevicePlugins**

|

Enables device plug-in-based resource provisioning on nodes.

|

**DynamicKubeletConfig**

|

Enables the dynamic configuration in a cluster.

|

**DynamicVolumeProvisioning(deprecated)**

|

Enables the dynamic provisioning of persistent volumes to pods.

|

**EnableEquivalenceClassCache**

|

Enables the scheduler to cache equivalence of nodes when scheduling Pods.

|

**ExperimentalCriticalPodAnnotation**

|

Enables annotating specific pods as critical so that their scheduling is guaranteed.

|

**ExperimentalHostUserNamespaceDefaultingGate**

|

Enables the disabling of user namespaces. This is for containers that are using other host projects, host mounts, or containers that are privileged or using specific non-project capabilities, such as MKNODE, SYS_MODULE, and so forth. This should only be enabled if user project remapping is enabled in the Docker daemon.

|

**GCERegionalPersistentDisk**

|

Enables the GCE Persistent Disk feature.

|

**HugePages**

|

Enables the allocation and consumption of pre-allocated huge pages.

|

**HyperVContainer**

|

Enables Hyper-V isolation for Windows containers.

|

**Intializers**

|

Enables the dynamic admission control as an extension to the built-in admission controllers.

|

**LocalStorageCapacityIsolation**

|

Enables the consumption of local ephemeral storage and the `sizeLimit` property of an **emptyDir** volume.

|

**MountContainers**

|

Enables using utility containers on the host as the volume mount.

|

**MountPropagation**

|

Enables sharing a volume mounted by one container to other containers or pods.

|

**PersistentLocalVolumes**

|

Enables the usage of local volume pods. Pod affinity has to be specified if requesting a local volume.

|

**PodPriority**

|

Enables the descheduling and preemption of pods based on their priorities.

|

**ReadOnlyAPIDataVolumes**

|

Set secrets, ConfigMap, DownwardAPI, and projected volumes to be mounted in read-only mode.

|

**ResourceLimitsPriorityFunction**

|

Enables a scheduler priority function that assigns a lowest possible score of `1` to a node that satisfies at least one of the input pod CPU and memory limits. The intent is to break ties between nodes with same scores.

|

**RotateKubeletClientCertificate**

|

Enables the rotation of the client TLS certificate on the cluster.

|

**RotateKubeletServerCertificate**

|

Enables the rotation of the server TLS certificate on the cluster.

|

**RunAsGroup**

|

Enables control over the primary group ID set on the init processes of containers.

|

**ScheduleDaemonSetPods**

|

Enables DaemonSet pods to be scheduled by the default scheduler instead of the DaemonSet controller.

|

**ServiceNodeExclusion**

|

Enables the exclusion of nodes from load balancers created by a cloud provider.

|

**StorageObjectInUseProtection**

|

Enables postponing the deletion of persistent volume or persistent volume claim objects if they are still being used.

|

**StreamingProxyRedirects**

|

Instructs the API server to intercept and follow redirects from the backend kubelet for streaming requests.

|

**SupportIPVSProxyMode**

|

Enables providing in-cluster service load balancing using IP virtual servers.

|

**SupportPodPidsLimit**

|

Enables support for limiting the number of processes (PIDs) running in a pod.

|

**TaintBasedEvictions**

|

Enables evicting pods from nodes based on taints on nodes and tolerations on pods.

|

**TaintNodesByCondition**

|

Enables automatic tainting nodes based on node conditions.

|

**TokenRequest**

|

Enables the TokenRequest endpoint on service account resources.

|

**VolumeScheduling**

|

Enables volume-topology-aware scheduling and make the persistent volume claim (PVC) binding aware of scheduling decisions. It also enables the usage of local volumes types when used together with the **PersistentLocalVolumes** feature gate.
