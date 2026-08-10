---
title: "Run Azure PowerShell in a Docker container | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-azureps-in-docker-view-azps-15-6-0-viewfallbackfrom-azps-16-0-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/azureps-in-docker?view=azps-15.6.0&viewFallbackFrom=azps-16.0.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.6.0/azureps-in-docker.md) --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authoriz"
---

# Run Azure PowerShell in a Docker container | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/azureps-in-docker?view=azps-15.6.0&viewFallbackFrom=azps-16.0.0 (capture: 2026-07-13, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/azureps-in-docker?view=azps-15.6.0&viewFallbackFrom=azps-16.0.0 (Microsoft Learn — PowerShell documentation, fetched 2026-07-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.6.0/azureps-in-docker.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Run Azure PowerShell in a Docker container

We publish Docker images with Azure PowerShell preinstalled. You can use Docker to run a standalone Linux container with Azure PowerShell preinstalled. This article shows you how to use Azure PowerShell in a Docker container.

## Finding available images

The released images require Docker 17.05 or newer. You must be able to run Docker without `sudo` or local administrative rights. Follow Docker's official [instructions](https://docs.docker.com/engine/installation/) to install Docker.

The release containers derive from the official distribution image, install dependencies, and install the Azure PowerShell module.

The latest container image contains the latest version of PowerShell and the latest Azure PowerShell modules supported with the Az PowerShell module.

You can find a complete list of Azure PowerShell Docker images on our [Docker image](https://aka.ms/azps-docker-images) page.

Important

These images are built from official operating system (OS) images provided by the OS distributor. These images might not have the latest security updates. Microsoft recommends that you update the OS packages to the latest version to ensure the latest security updates are applied.

## Using Azure PowerShell in a container

The following steps outline the Docker commands necessary to download the image and start an interactive PowerShell session.

- amd64
- arm64

1.

Download the latest azure-powershell image.

```
docker pull mcr.microsoft.com/azure-powershell:azurelinux-3.0

```

2.

Run the azure-powershell container in interactive mode:

```
docker run -it mcr.microsoft.com/azure-powershell:azurelinux-3.0 pwsh

```

For Windows Docker hosts, you must enable Docker file sharing to allow local drives on Windows to be shared with Linux containers. For more information, see [Get started with Docker for Windows](https://docs.docker.com/docker-for-windows/#file-sharing).

### Remove the image when no longer needed

The following command deletes the Docker container when you no longer need it.

- amd64
- arm64

```
docker rmi mcr.microsoft.com/azure-powershell:azurelinux-3.0

```

## Next steps

To learn more about the Azure PowerShell modules and their features, see Get Started with Azure PowerShell.

---

## Additional resources

---

- Last updated on 2026-06-02
