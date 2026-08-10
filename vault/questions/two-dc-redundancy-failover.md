---
title: How do I create failover between two Active Directory servers?
type: question
question_tier: conceptual
domain: active-directory
slug: two-dc-redundancy-failover
summary: AD DS has no failover cluster or active/passive pair — redundancy is native. Promote a second replica DC into the same domain, make both DNS servers and global catalogs, hand clients both via DC Locator SRV records, and pre-designate a standby FSMO holder that is a direct replication partner of the current one.
sources:
  - kb:ad-ds-dc-locator
  - kb:ad-ds-planning-operations-master-role-placement
  - kb:ad-ds-active-directory-replication-concepts
  - kb:ad-ds-virtualized-domain-controller-deployment-and-configuration
  - kb:ad-ds-support-for-using-hyper-v-replica-for-virtualized-domain-controllers
provenance:
  extracted: 5
  inferred: 3
  ambiguous: 0
tags: [ha]
status: draft
updated: 2026-08-10
---

# How do I create failover between two Active Directory servers?

**There is nothing to "configure" — a second domain controller in the same domain IS the failover, because AD DS replication is multi-master and clients pick a DC themselves at every logon.**

## Body

### Don't cluster it
AD DS is not an active/passive service. Failover Clustering is the wrong tool here — the
corpus notes clusters as a distinct construct with its own limitations (e.g. "failover
clusters don't provide support for gMSAs",
`ad-ds-group-managed-service-accounts-overview.md:33`), and no AD DS deployment note
prescribes a cluster for the DC role itself (inferred, from absence).

### The four things that actually give you failover

1. **Promote a second replica DC** into the existing domain — see
   [[deploy-promote-domain-controllers]]. Both DCs then hold writable copies and replicate
   changes to each other.
2. **Make both DCs DNS servers**, and point each DC's client NIC at the *other* DC first,
   itself second (inferred — standard practice; the corpus documents that clients find DCs
   *through DNS SRV records* but does not prescribe the NIC ordering).
3. **Clients fail over on their own via DC Locator.** The client queries DNS for
   `_<service>._<protocol>.<DnsDomainName>` SRV records and then LDAP-pings the returned
   servers "to ensure their availability"
   (`ad-ds-dc-locator.md:29`, `:87-89`). Netlogon caches the chosen DC
   (`ad-ds-dc-locator.md:99`), and a client bound to a non-optimal-site DC "flushes the
   cache after 15 minutes" (`ad-ds-dc-locator.md:150`) — that cache is why a client can
   keep talking to a DC briefly after it dies. No load balancer or VIP is involved, and
   putting one in front of DCs is not how the locator is designed to work (inferred).
4. **Both DCs global catalog** — with all DCs as GCs the infrastructure-master placement
   problem disappears (`ad-ds-planning-operations-master-role-placement.md:63`).
   **Caveat:** do not co-locate the infrastructure master with a GC in a multi-domain
   forest — "the infrastructure master will not function"
   (`ad-ds-planning-operations-master-role-placement.md:65`). With a single domain this is
   moot (`:63`).

### The part that does NOT fail over automatically: FSMO
The five operations-master roles are single-master. Microsoft's guidance is to
pre-designate the standby:

> "You should also designate standby (alternate) operations masters for all operations
> master roles… domain controllers to which you could transfer the operations master roles
> in case the original role holders fail. Ensure that the standby operations masters are
> direct replication partners of the actual operations masters."
> — `ad-ds-planning-operations-master-role-placement.md:43`

Transfer is graceful; **seizing** is the one-way move you make when the holder is gone and
not coming back — see [[fsmo-transfer-vs-seize-dead-dc-twist]] and
[[fsmo-seize-after-primary-dc-loss]].

### If the two DCs are VMs
Hyper-V Replica for a virtualized DC is supported, and "when a Hyper-V replica failover
occurs (planned or unplanned), the virtualized DC" is protected by the VM-Generation-ID
safeguards
(`ad-ds-support-for-using-hyper-v-replica-for-virtualized-domain-controllers.md`,
`ad-ds-virtualized-domain-controller-deployment-and-configuration.md`). This is DR for a
single DC, **not** a substitute for a second live DC (inferred).

## Contradictions / caveats
- "Failover" in the asker's sense (a VIP, a cluster, an active/passive pair) does not
  exist for AD DS; answering the literal question without saying so would send someone
  down the Failover Clustering path.
- Two DCs is the minimum, not the target: with two, losing one leaves you with no
  redundancy during the rebuild, and a restored DC "must have connectivity to a writable
  domain controller"
  (`ad-ds-virtualized-domain-controller-deployment-and-configuration.md`).

## See also
- [[deploy-promote-domain-controllers]]
- [[fsmo-transfer-vs-seize-dead-dc-twist]]
- [[fsmo-seize-after-primary-dc-loss]]

## References

**RH / vendor ground-truth (`kb:`)**
- `kb:ad-ds-dc-locator` — DC Locator (SRV lookup, LDAP ping, Netlogon caching)
- `kb:ad-ds-planning-operations-master-role-placement` — Planning Operations Master Role Placement
- `kb:ad-ds-active-directory-replication-concepts` — Active Directory Replication Concepts
- `kb:ad-ds-virtualized-domain-controller-deployment-and-configuration` — Virtualized Domain Controller Deployment and Configuration
- `kb:ad-ds-support-for-using-hyper-v-replica-for-virtualized-domain-controllers` — Support for using Hyper-V Replica for virtualized domain controllers

**Wiki**
- [[deploy-promote-domain-controllers]] · [[fsmo-transfer-vs-seize-dead-dc-twist]] · [[fsmo-seize-after-primary-dc-loss]]

## Sources
<!-- crosslink:begin (generated by crosslink.py — do not edit) -->
- [[ad-ds-dc-locator|Locating Active Directory Domain Controllers in Windows and Windows Server]]
- [[ad-ds-planning-operations-master-role-placement|Planning Operations Master Role Placement]]
- [[ad-ds-active-directory-replication-concepts|Active Directory Replication Concepts]]
- [[ad-ds-virtualized-domain-controller-deployment-and-configuration|Virtualized Domain Controller Deployment and Configuration]]
- [[ad-ds-support-for-using-hyper-v-replica-for-virtualized-domain-controllers|Support for using Hyper-V Replica for virtualized domain controllers]]
<!-- crosslink:end -->
