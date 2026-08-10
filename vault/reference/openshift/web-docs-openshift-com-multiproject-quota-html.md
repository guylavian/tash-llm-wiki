---
title: "Setting Multi-Project Quotas | Cluster Administration | OpenShift Container Platform 3.10"
type: reference
domain: openshift
slug: web-docs-openshift-com-multiproject-quota-html
tier: reference
source: https://docs.openshift.com/container-platform/3.10/admin_guide/multiproject_quota.html
family: web-docs-openshift-com
documentKind: "Web"
abstract: "You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-pla"
---

# Setting Multi-Project Quotas | Cluster Administration | OpenShift Container Platform 3.10

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.openshift.com/container-platform/3.10/admin_guide/multiproject_quota.html (capture: 2021-02-26, via wayback).
> Cite as `web:https://docs.openshift.com/container-platform/3.10/admin_guide/multiproject_quota.html (OpenShift Container Platform documentation, fetched 2021-02-26)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html) You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html)

- Overview
- Selecting Projects
- Viewing Applicable `**ClusterResourceQuotas**`
- Selection Granularity

## Overview

A multi-project quota, defined by a `**ClusterResourceQuota**` object, allows quotas to be shared across multiple projects. Resources used in each selected project will be aggregated and that aggregate will be used to limit resources across all the selected projects.

## Selecting Projects

You can select projects based on annotation selection, label selection, or both. For example, to select projects based on annotations, run the following command:

```
$ oc create clusterquota for-user \
--project-annotation-selector openshift.io/requester=<user-name> \
--hard pods=10 \
--hard secrets=20
```

It creates the following `ClusterResourceQuota` object:

```
apiVersion: v1
kind: ClusterResourceQuota
metadata:
name: for-user
spec:
quota: ****(1)**
hard:
pods: "10"
secrets: "20"
selector:
annotations: ****(2)**
openshift.io/requester: <user-name>
labels: null ****(3)**
status:
namespaces: ****(4)**
- namespace: ns-one
status:
hard:
pods: "10"
secrets: "20"
used:
pods: "1"
secrets: "9"
total: ****(5)**
hard:
pods: "10"
secrets: "20"
used:
pods: "1"
secrets: "9"
```

| ****1** | The `**ResourceQuotaSpec**` object that will be enforced over the selected projects.
| ****2** | A simple key/value selector for annotations.
| ****3** | A label selector that can be used to select projects.
| ****4** | A per-namespace map that describes current quota usage in each selected project.
| ****5** | The aggregate usage across all selected projects.

This multi-project quota document controls all projects requested by **<user-name>** using the default project request endpoint. You are limited to 10 pods and 20 secrets.

Similarly, to select projects based on labels, run this command:

```
$ oc create clusterresourcequota for-name \ ****(1)**
--project-label-selector=name=frontend \ ****(2)**
--hard=pods=10 --hard=secrets=20
```

| ****1** | Both `clusterresourcequota` and `clusterquota` are aliases of the same command. `for-name` is the name of the `clusterresourcequota` object.
| ****2** | To select projects by label, provide a key-value pair by using the format `--project-label-selector=key=value`.

It creates the following `ClusterResourceQuota` object definition:

```
apiVersion: v1
kind: ClusterResourceQuota
metadata:
creationTimestamp: null
name: for-name
spec:
quota:
hard:
pods: "10"
secrets: "20"
selector:
annotations: null
labels:
matchLabels:
name: frontend
```

## Viewing Applicable `**ClusterResourceQuotas**`

A project administrator is not allowed to create or modify the multi-project quota that limits his or her project, but the administrator is allowed to view the multi-project quota documents that are applied to his or her project. The project administrator can do this via the `**AppliedClusterResourceQuota**` resource.

```
$ oc describe AppliedClusterResourceQuota
```

produces:

```
Name: for-user
Namespace: <none>
Created: 19 hours ago
Labels: <none>
Annotations: <none>
Label Selector: <null>
AnnotationSelector: map[openshift.io/requester:<user-name>]
Resource Used Hard
-------- ---- ----
pods 1 10
secrets 9 20
```

## Selection Granularity

Because of the locking consideration when claiming quota allocations, the number of active projects selected by a multi-project quota is an important consideration. Selecting more than 100 projects under a single multi-project quota may have detrimental effects on API server responsiveness in those projects.
