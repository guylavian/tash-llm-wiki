---
title: "Overview"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-8bba3fd3-6f82-4071-8a17-927c8c00fcb7-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-8BBA3FD3-6F82-4071-8A17-927C8C00FCB7.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "AKO is an operator which works as an ingress controller and performs NSX Advanced Load Balancer specific functions in an OpenShift/Kubernetes environment with the NSX Advanced Load Balancer Controller. It runs as a pod in the cluster and translates the required OpenShift/Kubernet"
---

# Overview

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-8BBA3FD3-6F82-4071-8A17-927C8C00FCB7.html (capture: 2024-12-18, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/1.11/Avi-Kubernetes-Operator-Guide/GUID-8BBA3FD3-6F82-4071-8A17-927C8C00FCB7.html (VMware NSX documentation, fetched 2024-12-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

AKO is an operator which works as an ingress controller and performs NSX Advanced Load Balancer specific functions in an OpenShift/Kubernetes environment with the NSX Advanced Load Balancer Controller. It runs as a pod in the cluster and translates the required OpenShift/Kubernetes objects to NSX Advanced Load Balancer objects and automates the implementation of ingresses/routes/services on the Service Engines (SE) through the NSX Advanced Load Balancer Controller .

The following illustration outlines the components of the Avi Kubernetes integration.

## NSX Advanced Load Balancer Controller

The NSX Advanced Load Balancer Controller provides the central control, management, and observability functions in the NSX Advanced Load Balancer architecture. It manages the lifecycle of the Service Engines, their configurations, and provides centralized analytics and observability.

## NSX Advanced Load Balancer Service Engines (cluster-external)

The NSX Advanced Load Balancer Service Engines are the data-plane engines that implement the virtual services for Kubernetes ingresses. These SEs handle all the data plane responsibilities in the platform.

**

#####

#####

:

#####

|

x

#####

" "?
