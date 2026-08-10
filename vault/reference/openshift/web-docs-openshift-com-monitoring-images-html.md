---
title: "Monitoring Images | Cluster Administration | OpenShift Container Platform 3.10"
type: reference
domain: openshift
slug: web-docs-openshift-com-monitoring-images-html
tier: reference
source: https://docs.openshift.com/container-platform/3.10/admin_guide/monitoring_images.html
family: web-docs-openshift-com
documentKind: "Web"
abstract: "You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-pla"
---

# Monitoring Images | Cluster Administration | OpenShift Container Platform 3.10

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.openshift.com/container-platform/3.10/admin_guide/monitoring_images.html (capture: 2021-10-25, via wayback).
> Cite as `web:https://docs.openshift.com/container-platform/3.10/admin_guide/monitoring_images.html (OpenShift Container Platform documentation, fetched 2021-10-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html) You are viewing documentation for a release that is no longer supported. The latest supported version of version 3 is [[3.11]](https://docs.openshift.com/container-platform/3.11/welcome/index.html). For the most recent version 4, see [[4]](https://docs.openshift.com/container-platform/latest/welcome/index.html)

- Overview
- Viewing Images Statistics
- Viewing ImageStreams Statistics
- Pruning Images

## Overview

You can monitor images and nodes in your instance using the CLI.

## Viewing Images Statistics

You can display usage statistics about all of the images that OpenShift Container Platform manages. In other words, all the images pushed to the internal registry either directly or through a build.

To view the usage statistics:

```
$ oc adm top images
NAME IMAGESTREAMTAG PARENTS USAGE METADATA STORAGE
sha256:80c985739a78b openshift/python (3.5) yes 303.12MiB
sha256:64461b5111fc7 openshift/ruby (2.2) yes 234.33MiB
sha256:0e19a0290ddc1 test/ruby-ex (latest) sha256:64461b5111fc71ec Deployment: ruby-ex-1/test yes 150.65MiB
sha256:a968c61adad58 test/django-ex (latest) sha256:80c985739a78b760 Deployment: django-ex-1/test yes 186.07MiB
```

The command displays the following information:

-

Image ID

-

Project, name, and tag of the accompanying `**ImageStreamTag**`

-

Potential parents of the image, listed by their IDs

-

Information about where the image is used

-

Flag informing whether the image contains proper Docker metadata information

-

Size of the image

## Viewing ImageStreams Statistics

You can display usage statistics about `**ImageStreams**`.

To view the usage statistics:

```
$ oc adm top imagestreams
NAME STORAGE IMAGES LAYERS
openshift/python 1.21GiB 4 36
openshift/ruby 717.76MiB 3 27
test/ruby-ex 150.65MiB 1 10
test/django-ex 186.07MiB 1 10
```

The command displays the following information:

-

Project and name of the `**ImageStream**`

-

Size of the entire `**ImageStream**` stored in the internal Red Hat Container Registry

-

Number of images this particular `**ImageStream**` is pointing to

-

Number of layers `**ImageStream**` consists of

## Pruning Images

The information returned from the previous commands is helpful when performing image pruning.
