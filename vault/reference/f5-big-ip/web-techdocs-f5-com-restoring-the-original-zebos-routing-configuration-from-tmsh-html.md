---
title: "Restore the original ZebOS routing configuration from tmsh"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-restoring-the-original-zebos-routing-configuration-from-tmsh-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/restoring-the-original-zebos-routing-configuration-from-tmsh.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Restore the original ZebOS routing configuration from tmsh Applies To: Show Versions BIG-IP LTM - 13.1.1, 13.1.0 Restore the original ZebOS routing configuration from tmsh The routing config sync status is in the prompt. If you encounter a config sync failure"
---

# Restore the original ZebOS routing configuration from tmsh

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/restoring-the-original-zebos-routing-configuration-from-tmsh.html (capture: 2026-05-08, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-13-1-0/big-ip-dynamic-routing-with-tmsh-and-icontrol-rest/configuring-dynamic-routing-with-tmsh/restoring-the-original-zebos-routing-configuration-from-tmsh.html (F5 BIG-IP TechDocs, fetched 2026-05-08)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Restore the original ZebOS routing configuration from tmsh

## Applies To:

Show Versions

### BIG-IP LTM

- 13.1.1, 13.1.0

# Restore the original ZebOS routing configuration from tmsh

The routing config sync status is in the prompt. If you encounter a config sync failure that you are not able to fix, or if you need to return to your original ZebOS BGP routing configuration, you can restore the ZebOS configuration with the backed up file. Restoring a UCS should fully restore the ZebOS configuration. Note that restoring a UCS will interrupt routing. For more information on restoring using UCS, see [K13132](https://support.f5.com/csp/article/K13132).

1. To delete the router you configured in tmsh, type the command:tmsh delete net routing all route-domain <route-domain ID>Do this for every route-domain with a routing configuration. You are required to specify the route-domain.
2. To disable the db variable: tmsh modify sys db tmrouted.tmos.routing value disable
3. To verify that the router is deleted: tmsh list net routing
4. To re-enable the routing protocol: tmsh modify net route-domain 0 routing-protocol add { BGP }You also have to specify any additional protocols you were using in your previous configuration. For example: OSPF, PIM, RIP, and so on.
5. To restore the backed up configuration: # mv /config/zebos/rd0/<filename> /config/zebos/rd0/ZebOS.confFor example: # mv /config/zebos/rd0/ZebOS.conf.Apr-20-2017-15:59:07 /config/zebos/rd0/ZebOS.conf
6. To restart tmrouted: bigstart restart tmroutedRestarting tmrouted is required to restore the ZebOS configuration after you move the backup file to ZebOS.conf.
7. To check to see if the configuration was restored: imish -e 'show running-config'
8. To verify the device is still in an established state with the neighbor: imish -e 'show bgp neighbor'
9. To see the routes in the routing table: tmsh show net routeYour configuration should now be back in ZebOS.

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
