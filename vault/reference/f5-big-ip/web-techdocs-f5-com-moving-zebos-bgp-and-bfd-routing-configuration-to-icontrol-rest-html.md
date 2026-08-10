---
title: "Move ZebOS BGP and BFD routing configuration to iControl REST"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-moving-zebos-bgp-and-bfd-routing-configuration-to-icontrol-rest-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-icontrol-rest/moving-zebos-bgp-and-bfd-routing-configuration-to-icontrol-rest.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Move ZebOS BGP and BFD routing configuration to iControl REST Applies To: Show Versions BIG-IP LTM - 13.1.1, 13.1.0 Move ZebOS BGP and BFD routing configuration to iControl REST Before moving your configuration to iControl REST, be sure to create the VLANs an"
---

# Move ZebOS BGP and BFD routing configuration to iControl REST

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-icontrol-rest/moving-zebos-bgp-and-bfd-routing-configuration-to-icontrol-rest.html (capture: 2026-06-08, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-icontrol-rest/moving-zebos-bgp-and-bfd-routing-configuration-to-icontrol-rest.html (F5 BIG-IP TechDocs, fetched 2026-06-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Move ZebOS BGP and BFD routing configuration to iControl REST

## Applies To:

Show Versions

### BIG-IP LTM

- 13.1.1, 13.1.0

# Move ZebOS BGP and BFD routing configuration to iControl REST

Before moving your configuration to iControl REST, be sure to create the VLANs and Self-IP addresses you need to use.You have to create a new deployment because migration compatibility is not yet available.

1. Enable the sys db variable by adding a JSON object to the URI.For example, if you had two devices (10.144.130.174 and 10.144.128.231) you would enter this command into a terminal that can reach both devices:

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/sys/db/tmrouted.tmos.ro
uting/ -H "Content-Type: application/json" -X PUT -d
'{"value": "enable"}'
```

```
curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/sys/db/tmrouted.tmos.ro
uting/ -H "Content-Type: application/json" -X PUT -d
'{"value": "enable"}'
```

2. Remove existing routing protocols.For example:

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/route-domain/0/ -H
"Content-Type: application/json" -X PATCH -d
'{"routingProtocol": []}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/route-domain/0/ -H
"Content-Type: application/json" -X PATCH -d
'{"routingProtocol": []}'
```

3. Create the routing instance: name, specify the AS, redistribute connected, static, and kernel routes. For example:

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/routing/bgp -H
"Content-Type: application/json" -X POST -d '{"name":
"testBGP", "localAs": "111", "addressFamily": [
{"name": "ipv4", "redistribute": [ {"name":
"connected"}, {"name": "static"}, {"name":
"kernel"}]}, {"name": "ipv6", "redistribute": [
{"name": "connected"}, {"name": "static"}, {"name":
"kernel"}]}]}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/routing/bgp -H
"Content-Type: application/json" -X POST -d '{"name":
"testBGP", "localAs": "112", "addressFamily": [
{"name": "ipv4", "redistribute": [ {"name":
"connected"}, {"name": "static"}, {"name":
"kernel"}]}, {"name": "ipv6", "redistribute": [
{"name": "connected"}, {"name": "static"}, {"name":
"kernel"}]}]}'

```

4. To verify the routing instance: tmsh list net routing
5. Set the routers up as neighbors.For example:

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/routing/bgp/testBGP
/neighbor -H "Content-Type: application/json" -X POST
-d '{"name":"1.1.1.2", "remoteAs" : "112"}'
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/routing/bgp/testBGP
/neighbor -H "Content-Type: application/json" -X POST
-d '{"name":"1::2", "remoteAs" : "112"}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/routing/bgp/testBGP
/neighbor -H "Content-Type: application/json" -X POST
-d '{"name":"1.1.1.1", "remoteAs" : "111"}'
curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/routing/bgp/testBGP
/neighbor -H "Content-Type: application/json" -X POST
-d '{"name":"1::1", "remoteAs" : "111"}'
```

6. Create the routes.An example of static routes:

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/route -H "Content-
Type: application/json" -X POST -d
'{"name":"4.4.4.1/32", "blackhole": true}'
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/route -H "Content-
Type: application/json" -X POST -d '{"name":
"4::1/128", "blackhole": true}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/route -H "Content-
Type: application/json" -X POST -d
'{"name":"3.3.3.1/32", "blackhole": true}'
curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/route -H "Content-
Type: application/json" -X POST -d '{"name":
"3::1/128", "blackhole": true}'
```

An example of connected routes (self IP addresses):

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/self -H "Content-
Type: application/json" -X POST -d
'{"name":"4.4.4.2/32", "vlan": "testVlan",
"allowService": "none"}'
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/net/self -H "Content-
Type: application/json" -X POST -d
'{"name":"4::2/128", "vlan": "testVlan",
"allowService": "none"}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/self -H "Content-
Type: application/json" -X POST -d
'{"name":"3.3.3.2/32", "vlan": "testVlan",
"allowService": "none"}'
curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/net/self -H "Content-
Type: application/json" -X POST -d
'{"name":"3::2/128", "vlan": "testVlan",
"allowService": "none"}'
```

An example of kernel routes (virtual-addresses):

```
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/ltm/virtual-address -H
"Content-Type: application/json" -X POST -d '{"name":
"4.4.4.3", "routeAdvertisement": "always"}'
curl -k -u admin:admin
https://10.144.130.174/mgmt/tm/ltm/virtual-address -H
"Content-Type: application/json" -X POST -d '{"name":
"4::3", "routeAdvertisement": "always"}'

curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/ltm/virtual-address -H
"Content-Type: application/json" -X POST -d '{"name":
"3.3.3.3", "routeAdvertisement": "always"}'
curl -k -u admin:admin
https://10.144.128.231/mgmt/tm/ltm/virtual-address -H
"Content-Type: application/json" -X POST -d '{"name":
"3::3", "routeAdvertisement": "always"}'
```

7. To verify the routes have been exchanged: tmsh show net routing bgpIt can take about 10 seconds for the daemon to start up.
8. To modify the configuration:curl -k -u admin:admin https://10.144.130.174/mgmt/tm/net/routing/bgp/testBGP /neighbor -H "Content-Type: application/json" -X POST -d '{"name":"5.5.5.5", "remoteAs" : "535"}'

Configuring Dynamic Routing with iControl REST [Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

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
