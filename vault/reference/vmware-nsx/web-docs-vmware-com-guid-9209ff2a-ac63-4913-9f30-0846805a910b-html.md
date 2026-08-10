---
title: "Updating IP Information for an VMware NSX Advanced Load Balancer Controller Cluster"
type: reference
domain: vmware-nsx
slug: web-docs-vmware-com-guid-9209ff2a-ac63-4913-9f30-0846805a910b-html
tier: reference
source: https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-9209FF2A-AC63-4913-9F30-0846805A910B.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "To update NSX Advanced Load Balancer Controller IP information for a cluster follow the below: Note: Before executing change_ip.py, ensure all new IPs are reachable from one another over SSH ports (22 for regular, 5098 for containers). To update NSX Advanced Load Balancer Control"
---

# Updating IP Information for an VMware NSX Advanced Load Balancer Controller Cluster

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-9209FF2A-AC63-4913-9F30-0846805A910B.html (capture: 2022-05-16, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-NSX-Advanced-Load-Balancer/20.1.4/Administration_Guide/GUID-9209FF2A-AC63-4913-9F30-0846805A910B.html (VMware NSX documentation, fetched 2022-05-16)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

To update NSX Advanced Load Balancer Controller IP information for a cluster follow the below:

Note:

Before executing change_ip.py, ensure all new IPs are reachable from one another over SSH ports (22 for regular, 5098 for containers).

To update NSX Advanced Load Balancer Controller IP information for a cluster, use a command string such as the following:

`change_ip.py -i **ipaddr **-o ipaddr -o ipaddr`

This command is run on node 10.10.25.81, which is a member of a 3-node cluster that also contains nodes 10.10.25.82 and 10.10.25.83.

```
username@avi:~$ ∣ change_ip.py -i 10.10.25.81 -o 10.10.25.82 -o 10.10.25.83
```

The script can be run on any of the nodes in the cluster. The following example is run on node 10.10.25.82:

```
username@avi:~$ ∣ change_ip.py -i 10.10.25.82 -o 10.10.25.81 -o 10.10.25.83
```

Note:

After executing change_ip.py, in case of failure, use recover.py to convert nodes to single nodes and create the 3-node cluster again. This is documented in the [Recover a Non-Operational Controller Cluster](https://avinetworks.com/docs/20.1/recover-a-non-operational-controller-cluster/) article.

To verify all is well, go to the Controller nodes page and ensure all nodes are CLUSTER_ACTIVE.

**

#####

#####

:

#####

|

x

#####

" "?
