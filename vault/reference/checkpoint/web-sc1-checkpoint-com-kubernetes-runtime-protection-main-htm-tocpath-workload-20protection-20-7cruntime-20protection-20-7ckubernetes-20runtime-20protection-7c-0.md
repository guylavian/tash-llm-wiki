---
title: "Kubernetes Runtime Protection"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-kubernetes-runtime-protection-main-htm-tocpath-workload-20protection-20-7cruntime-20protection-20-7ckubernetes-20runtime-20protection-7c-0
tier: reference
source: https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Workload-Protection/Kubernetes-Containers/Kubernetes-Runtime-Protection-main.htm?tocpath=Workload%20Protection%20%7CRuntime%20Protection%20%7CKubernetes%20Runtime%20Protection%7C_____0
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Kubernetes Runtime Protection Kubernetes Kubernetes, often abbreviated as “K8s”, orchestrates containerized applications to run on a cluster of hosts. Runtime Prote"
---

# Kubernetes Runtime Protection

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Workload-Protection/Kubernetes-Containers/Kubernetes-Runtime-Protection-main.htm?tocpath=Workload%20Protection%20%7CRuntime%20Protection%20%7CKubernetes%20Runtime%20Protection%7C_____0 (capture: 2026-03-13, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Workload-Protection/Kubernetes-Containers/Kubernetes-Runtime-Protection-main.htm?tocpath=Workload%20Protection%20%7CRuntime%20Protection%20%7CKubernetes%20Runtime%20Protection%7C_____0 (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Kubernetes Runtime Protection

Kubernetes Kubernetes, often abbreviated as “K8s”, orchestrates containerized applications to run on a cluster of hosts. Runtime Protection allows CloudGuard to monitor containers in real time and prevent runtime threats that can compromise the user's live environment. The Runtime Protection mechanism combines several engines that monitor kernel system calls, file access, and network activity, and protects against possible security threats.

## Prerequisites

Your Kubernetes cluster must already be onboarded to CloudGuard. See Onboarding Kubernetes Clusters for details on how to do this.

Runtime Protection Daemon requires the installation of Linux kernel headers on each node before the deployment.

To install the kernel headers, use the commands below:

|

Operating System

|

Supported Version

|

Command

|

Ubuntu / Debian

|

|

`apt-get install -y linux-headers-$(uname -r)`

|

CentOS / RHEL

|

|

`yum -y install kernel-devel-$(uname -r)`

|

-

Amazon Linux

-

Google COS

-

AWS Amazon® Web Services. Public cloud platform that offers global compute, storage, database, application and other cloud services. Bottlerocket (Signature, Profiling)

-

RHCOS (OpenShift)

-

AKS Ubuntu

|

Linux kernel v4.14 and higher

|

*No installation required*

|

-

AWS Bottlerocket (File Reputation)

|

Linux kernel v1.11.1 and lower

|

*No installation required*

For Kubernetes Runtime Protection minimum requirements, see Supported Versions.

## How it Works

### Architecture

### Resources

Runtime Protection includes these resources:

-

- A single-replica Deployment responsible to retrieve CloudGuard configuration and policies and keep them on the cluster.

-

- A DaemonSet running the Runtime Protection engines that interact with the underlying node to monitor the container activity.

-

- Kubernetes custom resources (CR) for Runtime Protection policies. The CRD is managed by the Runtime Protection Policy agent. The CR is only accessible to the Runtime Protection Policy agent (`modify` and `read` permissions) and the Runtime Protection Daemon agents (`read` permissions). Access to the CR, which include `read` permissions like `get` and `list`, should be restricted because it contains the cluster security configuration.

-

**Inventory Agent** - A single-replica Deployment responsible to report inventory information on the cluster resources to CloudGuard.

### Pod Groups

Runtime Protection refers to all pods of the same owner as members of a **Pod Group**. The Pod Group is the basic entity to which the Runtime Policy applies. The relationship between dependent resources appears in the *ownerReferences* property of all workload resources. A Pod without an owner is called an **Independent Pod**. An Independent Pod is considered its own Pod Group. In general, each entity in an environment can be considered a member of the Pod Group represented by the highest root entity above it.

All Runtime Protection rules, exclusions, and profiles that are managed on the Pod Group apply to all the pods in the group. For example, a new rule created in the context of a deployment Pod Group applies to all pods within this deployment.

Independent pods that you explicitly provision differ from the pods that a Kubernetes controller creates as part of the life cycle of another (parent) resource (a Pod Group).

Independent Pod Groups are:

-

Kubernetes Deployments

-

Kubernetes DaemonSets DaemonSet ensures a copy of a Pod is running across a set of nodes in a cluster. Used to deploy system daemons such as log collectors and monitoring agents that typically must run on every Node.

-

Kubernetes ReplicaSets A ReplicaSet (aims to) maintain a set of replica Pods running at any given time., unless it is a dependent resource

-

Kubernetes Pods, unless it is a dependent resource

|

|

Note - Pods derived from other controllers, such as Jobs, are considered independent.

### Signatures, File Reputation, and Profiling

Kubernetes Runtime Protection has three primary engines:

-

**Signatures** (Limited General Availability) - Compares the observed behavior of a workload with known signatures that potentially show malicious behavior. For example, the execution of processes related to crypto-mining software.

-

**File Reputation** (Limited General Availability) - Detects in real time malicious access to executable files with Check Point Reputation Service.

-

**Profiling** (Public Preview) - Detects anomalies in behavior compared to a baseline profile created during a profiling phase.

Signatures and File Reputation are enabled by default for all Pod Groups.

Signatures

The Signatures engine monitors the workloads' system calls and compares them to a predefined set of signatures corresponding to potentially malicious behavior. It also prevents possible threats and when it finds a malicious signature, it kills the main process of the container. The Check Point research team dynamically updates the signatures in CloudGuard to address emerging threats and vulnerabilities.

Examples signatures:

-

Modification of `/etc/passwd` file

-

Execution of a crypto miner binary

|

|

Note - For testing, it is possible to create a simulated signature event. For this, create an executable file named `eicar` and run the shell command:

`<path to eicar file> --cptest`

File Reputation

The File Reputation engine monitors real-time executables that run on the workload. With Check Point ThreatCloud solution, the engine detects and prevents the execution of malicious files.

|

|

Note - For testing, it is possible to create a simulated file reputation event. For this, execute the commands below with a Bash shell (for example, BusyBox) in one of the pods:

Copy

```
echo -n 'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*' > eicar
chmod +x eicar
./eicar
```

After successful simulation, the prompt shows syntax error messages, for example:

|

`./eicar: line 1: syntax error near unexpected token `P^'`

`./eicar: line 1: syntax error: unexpected word (expecting ")")`

Profiling

The Profiling engine works in two phases:

1.

Profile Learning

2.

Profile Enforcement

During the first phase, the Profiling engine learns the behavior patterns of the workloads that run in a given cluster and builds their profile. The profile (allowlist) is a policy that describes what this workload **can** do: which processes it **can** run and which domains it **can** access. When the learning is complete, the second phase begins. CloudGuard can detect violations and trigger alerts when one of the containers in a Pod Group performs an operation or accesses a network not observed during the profiling phase.

#### Profile Learning

For each node, the CloudGuard agent monitors the system calls that containers make in the node. When a new Pod Group is deployed in a cluster, CloudGuard monitors all the processes and network activity on all the Pod Groups until the profiling period ends. By default, the profiling period is 24 hours. It starts from the moment when the CloudGuard agent discovers a new Pod Group deployment or when Runtime Protection is enabled for existing Pod Groups. At the end of the period, the agent creates a security profile (baseline) of the Pod Group.

To see the learned profile:

1.

Open a container with enabled Runtime Protection (see Enabling Runtime Protection on a Cluster).

2.

In the tab, expand the group.

3.

Find the deployment that contains *runtime-policy* in its name and click it.

4.

The tab contains the profile details in the and sections. Each process and network learned at this stage has the tag in its line.

-

- CloudGuard designates each allowed process with a combination of the process path and the path of the Parent process (the one that initiated it). At the policy enforcement stage, CloudGuard does not allow a process if a different Parent process initiates it.

-

- A combination of the allowed network domain and the parent process.

|

|

Notes:

-

Profiling can fail if the number of observed behavior events, processes, or hosts is above 100. In this case, CloudGuard cannot enforce protection and allows all activity (all processes or all networks) on the Pod Group.

-

Profiling includes network activity on domains only. IP addresses are not supported.

During the learning process, the Runtime Protection tab shows the current profiling status:

|

Status

|

Description

|

Profiling Period

|

|

CloudGuard is learning the workload behavior. indicates when the learning is completed.

|

Not finished

|

|

CloudGuard is creating the profile based on the collected data.

|

On hold

|

|

CloudGuard finished the profiling period and enforced the profile but detected no startup event. The profile can advance to the status again when CloudGuard detects a startup process.

|

On hold

|

|

CloudGuard has a full profile of the Pod group.

|

Finished

|

|

Runtime Protection is disabled.

|

Not started

The profile contains information on the workload life cycle from its deployment to the stage of stable running. If CloudGuard starts the profile learning after the workload has been deployed, its startup information is missing from the profile, and CloudGuard cannot complete it during the profiling period. The profiling status appears as . To consider a profile complete, two conditions are necessary:

-

CloudGuard detects a pod The smallest and simplest Kubernetes object. A pod represents a set of running containers on your cluster. A pod is typically set up to run a single primary container. It can also run optional sidecar containers that add supplementary features like logging. Pods are commonly managed by a Deployment. startup event

-

The profile period is completed.

A profile is enforced and can become once the startup event is detected. Until the profile is complete, CloudGuard cannot enforce Runtime Protection.

To complete the profiling process, select one of two options below:

-

Wait until the workload life cycle spawns a new pod naturally.

-

Delete the pod.

|

|

Important - If you decide to delete a pod, do it with caution. This may have undesirable side effects on specific workloads, although it triggers the creation of a new pod.

#### Profile Enforcement

When the profile is complete, the agent stops to collect events and starts to enforce protection. When one of the containers in the Pod Group does an operation not observed during the profiling phase, the engine detects a violation and triggers an alert.

CloudGuard associates a Pod Group profile with a version and identifies it as the combination of all the containers' images. When it detects a container update with a new image version (for example, with the same image but a new image tag), it resets the profile, and a new learning period begins. User-defined settings, such as signature exclusions, stay intact.

More Links

-

Kubernetes Runtime Protection Rules and Exclusions

-

Kubernetes Runtime Protection Troubleshooting

-

[AWS Bottlerocket](https://aws.amazon.com/bottlerocket/)

14 September 2025 [© 2019 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
