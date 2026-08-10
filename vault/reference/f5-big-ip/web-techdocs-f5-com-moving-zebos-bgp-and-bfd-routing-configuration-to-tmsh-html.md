---
title: "Move ZebOS BGP and BFD routing configuration to tmsh"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-moving-zebos-bgp-and-bfd-routing-configuration-to-tmsh-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/moving-zebos-bgp-and-bfd-routing-configuration-to-tmsh.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Move ZebOS BGP and BFD routing configuration to tmsh Applies To: Show Versions BIG-IP LTM - 13.1.1, 13.1.0 Move ZebOS BGP and BFD routing configuration to tmsh The same commands used in ZebOS imish for BGP and BFD can be used in tmsh with a few exceptions, as"
---

# Move ZebOS BGP and BFD routing configuration to tmsh

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/moving-zebos-bgp-and-bfd-routing-configuration-to-tmsh.html (capture: 2026-05-20, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/moving-zebos-bgp-and-bfd-routing-configuration-to-tmsh.html (F5 BIG-IP TechDocs, fetched 2026-05-20)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Move ZebOS BGP and BFD routing configuration to tmsh

## Applies To:

Show Versions

### BIG-IP LTM

- 13.1.1, 13.1.0

# Move ZebOS BGP and BFD routing configuration to tmsh

The same commands used in ZebOS imish for BGP and BFD can be used in tmsh with a few exceptions, as noted in the HTML files located in the downloads section on [support.f5.com](https://support.f5.com/). You will have to create a new deployment because migration compatibility is not yet available.Currently BGP and BFD are the only supported protocols available for configuration in tmsh.

1. To view the routing table:tmsh show net routeYou can see what routes the device is dynamically learning from its neighbors. Those routes will have an origin of dynamic.
2. To view the current configuration in ZebOS: imish -e 'show run'
3. To remove all running routing protocols in tmsh: tmsh modify net route-domain 0 routing-protocol replace-all-with { }You should run this command in case there are multiple routers across multiple-route-domains. If you have multiple route-domains with routers configured, use the command zebos check -r <rd num> for every route-domain with a router.Now you should be able to see that no routing daemons are active if you use the command zebos check.
4. Before you recreate the router you had in ZebOS, activate the sys db variable by typing the command:tmsh modify sys db tmrouted.tmos.routing value enableOnce you have done this, do not enable any routing protocol in the user interface screen NetworkRoute Domains, or you will see an error message.Once you create a routing instance (BGP or BFD) the system backs upthe routing file in the corresponding route-domain. For example, it is backed up to zebos/rd0/ZebOS.conf.<timestamp> for route-domain 0.
5. Now you can recreate the router. For example:tmsh create net routing bgp testBGP local-as 111 neighbor add { 1.1.1.2 { remote-as 112} 1::2 { remote-as 112 } } address-family { ipv4 ipv6 { redistribute add { connected kernel static } } }It can take about 10 seconds for the daemon to start up.
6. To view the configuration in ZebOS:imish -e 'show run'To view the configuration in tmsh, type:tmsh list net routing
7. To ensure that the routes made their way into ZebOS:imish -e 'show ip route'
8. To verify that you are once again in an established state with the neighbor:tmsh show net routing
9. Once you create the router, the old configuration is backed up automatically. To ensure that the old configuration is backed up, type the command cat /zebos/rd<x>/ZebOS.conf.<timestamp> where "x" represents the route-domain.
10. Save your configuration: tmsh save sys config

Here is an example of a router and its configuration in tmsh:

```
net routing bgp testBGP {
address-family {
ipv4 {
redistribute {
kernel { }
static { }
}
}
ipv6 {
redistribute {
connected { }
}
}
}
graceful-restart {
graceful-reset enabled
restart-time 101
stalepath-time 44
}
local-as 123
neighbor {
5:6:7::8 {
address-family {
ipv4 {
activate disabled
}
ipv6 { }
}
remote-as 114
}
1.2.3.4 {
address-family {
ipv4 { }
ipv6 {
activate disabled
}
}
remote-as 113
}
}
profile bgp
route-domain 0
}
```

Here is the above router's ZebOS equivalent :

```

!
service password-encryption
!
bgp extended-asn-cap
!
router bgp 123
bgp graceful-restart restart-time 101
bgp graceful-restart stalepath-time 44
bgp graceful-restart graceful-reset
redistribute kernel
redistribute static
neighbor 1.2.3.4 remote-as 113
neighbor 5:6:7::8 remote-as 114
no neighbor 5:6:7::8 activate
no neighbor 5:6:7::8 capability graceful-restart
!
address-family ipv6
redistribute connected
no neighbor 1.2.3.4 activate
no neighbor 1.2.3.4 capability graceful-restart
neighbor 5:6:7::8 activate
exit-address-family
!
line con 0
login
line vty 0 39
login
!
end
```

Configuring Dynamic Routing with tmsh [Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

#### Have a Question?

[Support and Sales >](https://www.f5.com/company/contact)

---

#### About F5

- [Corporate Information](https://f5.com/about-us)
- [Newsroom](https://f5.com/about-us/news)
- [Investor Relations](https://f5.com/about-us/investor-relations)
- [Careers](https://f5.com/careers)
- [About AskF5](https://support.f5.com/csp/about)

#### Education

- [Training](https://f5.com/education/training)
- [Certification](https://f5.com/education/certification)
- [F5 University](https://university.f5.com/)
- [Free Online Training](https://f5.com/education/training/free-courses)

#### F5 Sites

- [F5.com](https://f5.com/)
- [DevCentral](https://devcentral.f5.com/)
- [Support Portal](https://support.f5.com/csp/home)
- [Partner Central](https://partners.f5.com/)
- [F5 Labs](https://www.f5.com/labs)

#### Support Tasks

- [Read Support Policies](https://f5.com/support/support-policies)
- [Create Service Request](https://support.f5.com/csp/my-support/service-request)
- [Leave feedback [+]](https://support.f5.com/csp/siteFeedback)

©2023 F5, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
