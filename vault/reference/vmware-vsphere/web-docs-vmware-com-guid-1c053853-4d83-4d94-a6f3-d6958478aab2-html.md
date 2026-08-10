---
title: "Install TensorFlow"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-1c053853-4d83-4d94-a6f3-d6958478aab2-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/3.0/Example-Guide/GUID-1C053853-4D83-4D94-A6F3-D6958478AAB2.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "TensorFlow is the machine learning (ML) framework you use with Bitfusion. Install TensorFlow by using pip3, which is the package installer for Python 3. Procedure 1. If you install TensorFlow on Ubuntu 20.04, install additional Python resources. `sudo apt-get -y install python3-t"
---

# Install TensorFlow

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/3.0/Example-Guide/GUID-1C053853-4D83-4D94-A6F3-D6958478AAB2.html (capture: 2021-11-29, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/3.0/Example-Guide/GUID-1C053853-4D83-4D94-A6F3-D6958478AAB2.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-11-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

TensorFlow is the machine learning (ML) framework you use with Bitfusion.

##

Install TensorFlow by using pip3, which is the package installer for Python 3.

## Procedure

1. If you install TensorFlow on Ubuntu 20.04, install additional Python resources. `sudo apt-get -y install python3-testresources`
2. Install pip3 by running the command sequence for your Linux distribution and version.

- Ubuntu 20.04

```
sudo apt-get install -y python3-pip
```

- CentOS 8 and Red Hat Linux 8

```
sudo yum install -y python36-devel
sudo pip3 install -U pip setuptools
```

3. Install TensorFlow by using the pip3 install command.

```
sudo pip3 install tensorflow-gpu==2.4
```

## What to do next

You can run TensorFlow benchmarks to test your vSphere Bitfusion deployment's performance. See Install TensorFlow BenchMarks.

**

#####

#####

:

#####

|

x

#####

" "?
