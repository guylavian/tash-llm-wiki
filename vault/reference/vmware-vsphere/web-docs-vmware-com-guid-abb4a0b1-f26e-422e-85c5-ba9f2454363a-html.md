---
title: "Install NVIDIA CUDA on Ubuntu"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-abb4a0b1-f26e-422e-85c5-ba9f2454363a-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Example-Guide/GUID-ABB4A0B1-F26E-422E-85C5-BA9F2454363A.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can install CUDA on Ubuntu Linux. Verify you have installed vSphere Bitfusion client on the Ubuntu operating system. Procedure 1. Navigate to a directory on the virtual machine in which to download the NVIDIA CUDA distribution. ``` cd <download_directory> ``` 2. Download and"
---

# Install NVIDIA CUDA on Ubuntu

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Example-Guide/GUID-ABB4A0B1-F26E-422E-85C5-BA9F2454363A.html (capture: 2021-12-04, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Bitfusion/2.5/Example-Guide/GUID-ABB4A0B1-F26E-422E-85C5-BA9F2454363A.html (VMware vSphere documentation (docs.vmware.com), fetched 2021-12-04)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can install CUDA on Ubuntu Linux.

##

Verify you have installed vSphere Bitfusion client on the Ubuntu operating system.

## Procedure

1. Navigate to a directory on the virtual machine in which to download the NVIDIA CUDA distribution.

```
cd <download_directory>
```

2. Download and move the cuda-ubuntu2004.pin file.

```
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/cuda-ubuntu2004.pin
sudo mv cuda-ubuntu2004.pin /etc/apt/preferences.d/cuda-repository-pin-600
```

3. Download the NVIDIA CUDA distribution for Ubuntu 20.04 by using the wget command.

```
wget <https://developer.download.nvidia.com/compute/cuda/11.0.3/local_installers/cuda-repo-ubuntu2004-11-0-local_11.0.3-450.51.06-1_amd64.deb>
```

4. Install the CUDA 11 package for Ubuntu 20.04 by using the dpkg -i command.

```
sudo dpkg -i cuda-repo-ubuntu2004-11-0-local_11.0.3-450.51.06-1_amd64.deb
```

5. Install the keys to authenticate the software package by using the apt-key command. The apt-key command manages the list of keys used by apt to authenticate packages. Packages which have been authenticated using these keys are considered to be trusted.

```
sudo apt-key add /var/cuda-repo-ubuntu2004-11-0-local/7fa2af80.pub
```

6. Update and install the CUDA software package.

```
sudo apt-get update
sudo apt-get install cuda
```

7. **(Optional) ** To confirm your GPU partition size or verify the resources available on your vSphere Bitfusion deployment, run the NVIDIA System Management Interface (nvidia-smi) monitoring application .

```
bitfusion run -n 1 nvidia-smi
```

8. Navigate to the directory that contains the CUDA Matrix Multiplication (matrixMul ) sample files.

```
cd /usr/local/cuda/samples/0_Simple/matrixMul
```

9. Run the make and bitfusion run commands against the matrixMul sample file.

```
sudo make
bitfusion run -n 1 ./matrixMul
```

## What to do next

Install and configure NVIDIA cuDNN. See Install NVIDIA cuDNN.

**

#####

#####

:

#####

|

x

#####

" "?
