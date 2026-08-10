---
title: "Building Dependency Trees | Cluster Administration | OpenShift Container Platform 3.10"
type: reference
domain: openshift
slug: web-docs-openshift-com-building-dependency-trees-html
tier: reference
source: https://docs.openshift.com/container-platform/3.10/admin_guide/building_dependency_trees.html
family: web-docs-openshift-com
documentKind: "Web"
abstract: "You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-pla"
---

# Building Dependency Trees | Cluster Administration | OpenShift Container Platform 3.10

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.openshift.com/container-platform/3.10/admin_guide/building_dependency_trees.html (capture: 2021-10-21, via wayback).
> Cite as `web:https://docs.openshift.com/container-platform/3.10/admin_guide/building_dependency_trees.html (OpenShift Container Platform documentation, fetched 2021-10-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html) You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html)

- Overview
- Usage

## Overview

OpenShift Container Platform uses image change triggers in a `BuildConfig` to detect when an image stream tag has been updated. You can use the `oc adm build-chain` command to build a dependency tree that identifies which images would be affected by updating an image in a specified image stream.

The `build-chain` tool can determine which builds to trigger; it analyzes the output of those builds to determine if they will in turn update another image stream tag. If they do, the tool continues to follow the dependency tree. Lastly, it outputs a graph specifying the image stream tags that would be impacted by an update to the top-level tag. The default output syntax for this tool is set to a human-readable format; the DOT format is also supported.

## Usage

The following table describes common `build-chain` usage and general syntax:

Table 1. Common `build-chain` Operations
| Description | Syntax
|

Build the dependency tree for the **latest** tag in `<image-stream>`.

|

```
$ oc adm build-chain <image-stream>
```

|

Build the dependency tree for the **v2** tag in DOT format, and visualize it using the DOT utility.

|

```
$ oc adm build-chain <image-stream>:v2 \
-o dot \
| dot -T svg -o deps.svg
```

|

Build the dependency tree across all projects for the specified image stream tag found the **test** project.

|

```
$ oc adm build-chain <image-stream>:v1 \
-n test --all
```

| ** |

You may need to install the **graphviz** package to use the `dot` command.
