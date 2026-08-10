---
title: "Configuring firewalls and packet filters Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-52
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge Chain priorities The priority parameter specifies the order in which packets traverse chains with the same hook value. You can set this parameter to an integer value or use a standard priority name. The following matr"
---

# Configuring firewalls and packet filters Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index (capture: 2024-04-25, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_firewalls_and_packet_filters/index (RHEL 9 documentation (html-single), fetched 2024-04-25)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

##### Chain priorities

The priority parameter specifies the order in which packets traverse chains with the same hook value. You can set this parameter to an integer value or use a standard priority name.

The following matrix is an overview of the standard priority names and their numeric values, and with which address families and hooks you can use them:

| Textual value | Numeric value | Address families | Hooks
|

`raw`

|

`-300`

|

`ip`, `ip6`, `inet`

|

all

|

`mangle`

|

`-150`

|

`ip`, `ip6`, `inet`

|

all

|

`dstnat`

|

`-100`

|

`ip`, `ip6`, `inet`

|

`prerouting`

|

`-300`

|

`bridge`

|

`prerouting`

|

`filter`

|

`0`

|

`ip`, `ip6`, `inet`, `arp`, `netdev`

|

all

|

`-200`

|

`bridge`

|

all

|

`security`

|

`50`

|

`ip`, `ip6`, `inet`

|

all

|

`srcnat`

|

`100`

|

`ip`, `ip6`, `inet`

|

`postrouting`

|

`300`

|

`bridge`

|

`postrouting`

|

`out`

|

`100`

|

`bridge`

|

`output`

##### Chain policies

The chain policy defines whether `nftables` should accept or drop packets if rules in this chain do not specify any action. You can set one of the following policies in a chain:

- `accept` (default)
- `drop`

### 2.3.3. Basics of nftables rules

Rules define actions to perform on packets that pass a chain that contains this rule. If the rule also contains matching expressions, `nftables` performs the actions only if all previous expressions apply.

If you want to add a rule to a chain, the format to use depends on your firewall script:

-

In scripts in native syntax, use:

```
table *<table_address_family>* *<table_name>* {
chain *<chain_name>* {
type *<type>* hook *<hook>* priority *<priority>* ; policy *<policy>* ;
***<rule>***
}
}
```

-

In shell scripts, use:

```
**nft add rule *<table_address_family>* *<table_name>* *<chain_name>* *<rule>***
```

This shell command appends the new rule at the end of the chain. If you prefer to add a rule at the beginning of the chain, use the `nft insert` command instead of `nft add`.

### 2.3.4. Managing tables, chains, and rules using nft commands

To manage an `nftables` firewall on the command line or in shell scripts, use the `nft` utility.

Important

The commands in this procedure do not represent a typical workflow and are not optimized. This procedure only demonstrates how to use `nft` commands to manage tables, chains, and rules in general.

**Procedure**

1.

Create a table named `nftables_svc` with the `inet` address family so that the table can process both IPv4 and IPv6 packets:

```
# **nft add table inet *nftables_svc***
```

2.

Add a base chain named `INPUT`, that processes incoming network traffic, to the `inet nftables_svc` table:

```
# **nft add chain inet *nftables_svc* *INPUT* { type *filter* hook *input* priority *filter* \; policy *accept* \; }**
```

To avoid that the shell interprets the semicolons as the end of the command, escape the semicolons using the `\` character.

3.

Add rules to the `INPUT` chain. For example, allow incoming TCP traffic on port 22 and 443, and, as the last rule of the `INPUT` chain, reject other incoming traffic with an Internet Control Message Protocol (ICMP) port unreachable message:

```
# **nft add rule inet *nftables_svc* *INPUT* tcp dport 22 accept**
# **nft add rule inet *nftables_svc* *INPUT* tcp dport 443 accept**
# **nft add rule inet *nftables_svc* *INPUT* reject with icmpx type port-unreachable**
```

If you enter the `nft add rule` commands as shown, `nft` adds the rules in the same order to the chain as you run the commands.

4.

Display the current rule set including handles:

```
# **nft -a list table inet *nftables_svc***
table inet *nftables_svc* { # handle *13*
chain *INPUT* { # handle *1*
type *filter* hook *input* priority *filter*; policy *accept*;
tcp dport 22 accept # handle *2*
tcp dport 443 accept # handle *3*
reject # handle *4*
}
}
```

5.

Insert a rule before the existing rule with handle 3. For example, to insert a rule that allows TCP traffic on port 636, enter:

```
# **nft insert rule inet *nftables_svc* *INPUT* position 3 tcp dport 636 accept**
```

6.

Append a rule after the existing rule with handle 3. For example, to insert a rule that allows TCP traffic on port 80, enter:

```
# **nft add rule inet *nftables_svc* *INPUT* position *3* tcp dport 80 accept**
```

7.

Display the rule set again with handles. Verify that the later added rules have been added to the specified positions:

```
# **nft -a list table inet *nftables_svc***
table inet *nftables_svc* { # handle *13*
chain *INPUT* { # handle *1*
type *filter* hook *input* priority *filter*; policy *accept*;
tcp dport 22 accept # handle *2*
tcp dport 636 accept # handle *5*
tcp dport 443 accept # handle *3*
tcp dport 80 accept # handle *6*
reject # handle *4*
}
}
```

8.

Remove the rule with handle 6:

```
# **nft delete rule inet *nftables_svc* *INPUT* handle 6**
```

To remove a rule, you must specify the handle.

9.

Display the rule set, and verify that the removed rule is no longer present:

```
# **nft -a list table inet *nftables_svc***
table inet *nftables_svc* { # handle *13*
chain *INPUT* { # handle *1*
type *filter* hook *input* priority *filter*; policy *accept*;
tcp dport 22 accept # handle *2*
tcp dport 636 accept # handle *5*
tcp dport 443 accept # handle *3*
reject # handle *4*
}
}
```

10.

Remove all remaining rules from the `INPUT` chain:

```
# **nft flush chain inet *nftables_svc* *INPUT***
```

11.

Display the rule set, and verify that the `INPUT` chain is empty:

```
# **nft list table inet *nftables_svc***
table inet *nftables_svc* {
chain INPUT {
type filter hook input priority filter; policy accept
}
}
```

12.

Delete the `INPUT` chain:

```
# **nft delete chain inet *nftables_svc* *INPUT***
```

You can also use this command to delete chains that still contain rules.

13.

Display the rule set, and verify that the `INPUT` chain has been deleted:

```
# **nft list table inet *nftables_svc***
table inet *nftables_svc* {
}
```

14.

Delete the `nftables_svc` table:

```
# **nft delete table inet *nftables_svc***
```

You can also use this command to delete tables that still contain chains.

Note

To delete the entire rule set, use the `nft flush ruleset` command instead of manually deleting all rules, chains, and tables in separate commands.

**Additional resources**

`nft(8)` man page

## 2.4. Configuring NAT using nftables

With `nftables`, you can configure the following network address translation (NAT) types:

- Masquerading
- Source NAT (SNAT)
- Destination NAT (DNAT)
- Redirect

Important

You can only use real interface names in `iifname` and `oifname` parameters, and alternative names (`altname`) are not supported.

### 2.4.1. NAT types

These are the different network address translation (NAT) types:

Masquerading and source NAT (SNAT)

Use one of these NAT types to change the source IP address of packets. For example, Internet Service Providers (ISPs) do not route private IP ranges, such as `10.0.0.0/8`. If you use private IP ranges in your network and users should be able to reach servers on the internet, map the source IP address of packets from these ranges to a public IP address.

Masquerading and SNAT are very similar to one another. The differences are:

- Masquerading automatically uses the IP address of the outgoing interface. Therefore, use masquerading if the outgoing interface uses a dynamic IP address.
- SNAT sets the source IP address of packets to a specified IP and does not dynamically look up the IP of the outgoing interface. Therefore, SNAT is faster than masquerading. Use SNAT if the outgoing interface uses a fixed IP address.

Destination NAT (DNAT) Use this NAT type to rewrite the destination address and port of incoming packets. For example, if your web server uses an IP address from a private IP range and is, therefore, not directly accessible from the internet, you can set a DNAT rule on the router to redirect incoming traffic to this server. Redirect This type is a special case of DNAT that redirects packets to the local machine depending on the chain hook. For example, if a service runs on a different port than its standard port, you can redirect incoming traffic from the standard port to this specific port.

### 2.4.2. Configuring masquerading using nftables

Masquerading enables a router to dynamically change the source IP of packets sent through an interface to the IP address of the interface. This means that if the interface gets a new IP assigned, `nftables` automatically uses the new IP when replacing the source IP.

Replace the source IP of packets leaving the host through the `ens3` interface to the IP set on `ens3`.

**Procedure**

1.

Create a table:

```
# **nft add table nat**
```

2.

Add the `prerouting` and `postrouting` chains to the table:

```
# **nft add chain nat postrouting { type nat hook postrouting priority 100 \; }**
```

Important

Even if you do not add a rule to the `prerouting` chain, the `nftables` framework requires this chain to match incoming packet replies.

Note that you must pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `postrouting` chain that matches outgoing packets on the `ens3` interface:

```
# **nft add rule nat postrouting oifname "*ens3*" masquerade**
```

### 2.4.3. Configuring source NAT using nftables

On a router, Source NAT (SNAT) enables you to change the IP of packets sent through an interface to a specific IP address. The router then replaces the source IP of outgoing packets.

**Procedure**

1.

Create a table:

```
# **nft add table nat**
```

2.

Add the `prerouting` and `postrouting` chains to the table:

```
# **nft add chain nat postrouting { type nat hook postrouting priority 100 \; }**
```

Important

Even if you do not add a rule to the `postrouting` chain, the `nftables` framework requires this chain to match outgoing packet replies.

Note that you must pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `postrouting` chain that replaces the source IP of outgoing packets through `ens3` with `192.0.2.1`:

```
# **nft add rule nat postrouting oifname "*ens3*" snat to *192.0.2.1***
```

**Additional resources**

- Forwarding incoming packets on a specific local port to a different host

### 2.4.4. Configuring destination NAT using nftables

Destination NAT (DNAT) enables you to redirect traffic on a router to a host that is not directly accessible from the internet.

For example, with DNAT the router redirects incoming traffic sent to port `80` and `443` to a web server with the IP address `192.0.2.1`.

**Procedure**

1.

Create a table:

```
# **nft add table nat**
```

2.

Add the `prerouting` and `postrouting` chains to the table:

```
# **nft -- add chain nat prerouting { type nat hook prerouting priority -100 \; }**
# **nft add chain nat postrouting { type nat hook postrouting priority 100 \; }**
```

Important

Even if you do not add a rule to the `postrouting` chain, the `nftables` framework requires this chain to match outgoing packet replies.

Note that you must pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `prerouting` chain that redirects incoming traffic to port `80` and `443` on the `ens3` interface of the router to the web server with the IP address `192.0.2.1`:

```
# **nft add rule nat prerouting iifname *ens3* tcp dport { 80, 443 } dnat to 192.0.2.1**
```

4.

Depending on your environment, add either a SNAT or masquerading rule to change the source address for packets returning from the web server to the sender:

1.

If the `ens3` interface uses a dynamic IP addresses, add a masquerading rule:

```
# **nft add rule nat postrouting oifname "ens3" masquerade**
```

2.

If the `ens3` interface uses a static IP address, add a SNAT rule. For example, if the `ens3` uses the `198.51.100.1` IP address:

```
# **nft add rule nat postrouting oifname "ens3" snat to 198.51.100.1**
```

5.

Enable packet forwarding:

```
# **echo "net.ipv4.ip_forward=1" > /etc/sysctl.d/95-IPv4-forwarding.conf**
# **sysctl -p /etc/sysctl.d/95-IPv4-forwarding.conf**
```

**Additional resources**

- NAT types

### 2.4.5. Configuring a redirect using nftables

The `redirect` feature is a special case of destination network address translation (DNAT) that redirects packets to the local machine depending on the chain hook.

For example, you can redirect incoming and forwarded traffic sent to port `22` of the local host to port `2222`.

**Procedure**

1.

Create a table:

```
# **nft add table nat**
```

2.

Add the `prerouting` chain to the table:

```
# **nft -- add chain nat prerouting { type nat hook prerouting priority -100 \; }**
```

Note that you must pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `prerouting` chain that redirects incoming traffic on port `22` to port `2222`:

```
# **nft add rule nat prerouting tcp dport 22 redirect to 2222**
```

**Additional resources**

- NAT types

### 2.4.6. Configuring flowtable by using nftables

The `nftables` utility uses the `netfilter` framework to provide network address translation (NAT) for network traffic and provides the fastpath feature-based `flowtable` mechanism to accelerate packet forwarding.

The flowtable mechanism has the following features:

- Uses connection tracking to bypass the classic packet forwarding path.
- Avoids revisiting the routing table by bypassing the classic packet processing.
- Works only with TCP and UDP protocols.
- Hardware independent software fast path.

**Procedure**

1.

Add an `example-table` table of `inet` family:

```
# **nft add table inet *<example-table>***
```

2.

Add an `example-flowtable` flowtable with `ingress` hook and `filter` as a priority type:

```
# **nft add flowtable inet *<example-table>* *<example-flowtable>* { hook ingress priority filter \; devices = { enp1s0, enp7s0 } \; }**
```

3.

Add an `example-forwardchain` flow to the flowtable from a packet processing table:

```
# **nft add chain inet *<example-table>* *<example-forwardchain>* { type filter hook forward priority filter \; }**
```

This command adds a flowtable of `filter` type with `forward` hook and `filter` priority.

4.

Add a rule with `established` connection tracking state to offload `example-flowtable` flow:

```
# **nft add rule inet *<example-table>* *<example-forwardchain>* ct state established flow add @*<example-flowtable>***
```

**Verification**

-

Verify the properties of `example-table`:

```
# **nft list table inet *<example-table>***
table inet example-table {
flowtable example-flowtable {
hook ingress priority filter
devices = { enp1s0, enp7s0 }
}

chain example-forwardchain {
type filter hook forward priority filter; policy accept;
ct state established flow add @example-flowtable
}
}
```

**Additional resources**

- `nft(8)` man page

## 2.5. Using sets in nftables commands

The `nftables` framework natively supports sets. You can use sets, for example, if a rule should match multiple IP addresses, port numbers, interfaces, or any other match criteria.

### 2.5.1. Using anonymous sets in nftables

An anonymous set contains comma-separated values enclosed in curly brackets, such as `{ 22, 80, 443 }`, that you use directly in a rule. You can use anonymous sets also for IP addresses and any other match criteria.

The drawback of anonymous sets is that if you want to change the set, you must replace the rule. For a dynamic solution, use named sets as described in Using named sets in nftables.

**Prerequisites**

- The `example_chain` chain and the `example_table` table in the `inet` family exists.

**Procedure**

1.

For example, to add a rule to `example_chain` in `example_table` that allows incoming traffic to port `22`, `80`, and `443`:

```
# **nft add rule *inet* *example_table* *example_chain* tcp dport { 22, 80, 443 } accept**
```

2.

Optional: Display all chains and their rules in `example_table`:

```
# **nft list table inet example_table**
table inet example_table {
chain example_chain {
type filter hook input priority filter; policy accept;
tcp dport { ssh, http, https } accept
}
}
```

### 2.5.2. Using named sets in nftables

The `nftables` framework supports mutable named sets. A named set is a list or range of elements that you can use in multiple rules within a table. Another benefit over anonymous sets is that you can update a named set without replacing the rules that use the set.

When you create a named set, you must specify the type of elements the set contains. You can set the following types:

- `ipv4_addr` for a set that contains IPv4 addresses or ranges, such as `192.0.2.1` or `192.0.2.0/24`.
- `ipv6_addr` for a set that contains IPv6 addresses or ranges, such as `2001:db8:1::1` or `2001:db8:1::1/64`.
- `ether_addr` for a set that contains a list of media access control (MAC) addresses, such as `52:54:00:6b:66:42`.
- `inet_proto` for a set that contains a list of internet protocol types, such as `tcp`.
- `inet_service` for a set that contains a list of internet services, such as `ssh`.
- `mark` for a set that contains a list of packet marks. Packet marks can be any positive 32-bit integer value (`0` to `2147483647`).

**Prerequisites**

- The `example_chain` chain and the `example_table` table exists.

**Procedure**

1.

Create an empty set. The following examples create a set for IPv4 addresses:

-

To create a set that can store multiple individual IPv4 addresses:

```
# **nft add set *inet* *example_table* *example_set* { type ipv4_addr \; }**
```

-

To create a set that can store IPv4 address ranges:

```
# **nft add set *inet* *example_table* *example_set* { type ipv4_addr \; flags interval \; }**
```

Important

To prevent the shell from interpreting the semicolons as the end of the command, you must escape the semicolons with a backslash.

2.

Optional: Create rules that use the set. For example, the following command adds a rule to the `example_chain` in the `example_table` that will drop all packets from IPv4 addresses in `example_set`.

```
# **nft add rule *inet* *example_table* *example_chain* ip saddr @*example_set* drop**
```

Because `example_set` is still empty, the rule has currently no effect.

3.

Add IPv4 addresses to `example_set`:

-

If you create a set that stores individual IPv4 addresses, enter:

```
# **nft add element *inet* *example_table* *example_set* { *192.0.2.1, 192.0.2.2* }**
```

-

If you create a set that stores IPv4 ranges, enter:

```
# **nft add element *inet* *example_table* *example_set* { *192.0.2.0-192.0.2.255* }**
```

When you specify an IP address range, you can alternatively use the Classless Inter-Domain Routing (CIDR) notation, such as `192.0.2.0/24` in the above example.

### 2.5.3. Additional resources

- The `Sets` section in the `nft(8)` man page

## 2.6. Using verdict maps in nftables commands

Verdict maps, which are also known as dictionaries, enable `nft` to perform an action based on packet information by mapping match criteria to an action.

### 2.6.1. Using anonymous maps in nftables

An anonymous map is a `{ *match_criteria* : *action* }` statement that you use directly in a rule. The statement can contain multiple comma-separated mappings.

The drawback of an anonymous map is that if you want to change the map, you must replace the rule. For a dynamic solution, use named maps as described in Using named maps in nftables.

For example, you can use an anonymous map to route both TCP and UDP packets of the IPv4 and IPv6 protocol to different chains to count incoming TCP and UDP packets separately.

**Procedure**

1.

Create a new table:

```
# **nft add table inet example_table**
```

2.

Create the `tcp_packets` chain in `example_table`:

```
# **nft add chain inet example_table tcp_packets**
```

3.

Add a rule to `tcp_packets` that counts the traffic in this chain:

```
# **nft add rule inet example_table tcp_packets counter**
```

4.

Create the `udp_packets` chain in `example_table`

```
# **nft add chain inet example_table udp_packets**
```

5.

Add a rule to `udp_packets` that counts the traffic in this chain:

```
# **nft add rule inet example_table udp_packets counter**
```

6.

Create a chain for incoming traffic. For example, to create a chain named `incoming_traffic` in `example_table` that filters incoming traffic:

```
# **nft add chain inet example_table incoming_traffic { type filter hook input priority 0 \; }**
```

7.

Add a rule with an anonymous map to `incoming_traffic`:

```
# **nft add rule inet example_table incoming_traffic ip protocol vmap { tcp : jump tcp_packets, udp : jump udp_packets }**
```

The anonymous map distinguishes the packets and sends them to the different counter chains based on their protocol.

8.

To list the traffic counters, display `example_table`:

```
# **nft list table inet example_table**
table inet example_table {
chain tcp_packets {
**counter packets 36379 bytes 2103816**
}

chain udp_packets {
**counter packets 10 bytes 1559**
}

chain incoming_traffic {
type filter hook input priority filter; policy accept;
ip protocol vmap { tcp : jump tcp_packets, udp : jump udp_packets }
}
}
```

The counters in the `tcp_packets` and `udp_packets` chain display both the number of received packets and bytes.

### 2.6.2. Using named maps in nftables

The `nftables` framework supports named maps. You can use these maps in multiple rules within a table. Another benefit over anonymous maps is that you can update a named map without replacing the rules that use it.

When you create a named map, you must specify the type of elements:

- `ipv4_addr` for a map whose match part contains an IPv4 address, such as `192.0.2.1`.
- `ipv6_addr` for a map whose match part contains an IPv6 address, such as `2001:db8:1::1`.
- `ether_addr` for a map whose match part contains a media access control (MAC) address, such as `52:54:00:6b:66:42`.
- `inet_proto` for a map whose match part contains an internet protocol type, such as `tcp`.
- `inet_service` for a map whose match part contains an internet services name port number, such as `ssh` or `22`.
- `mark` for a map whose match part contains a packet mark. A packet mark can be any positive 32-bit integer value (`0` to `2147483647`).
- `counter` for a map whose match part contains a counter value. The counter value can be any positive 64-bit integer value.
- `quota` for a map whose match part contains a quota value. The quota value can be any positive 64-bit integer value.

For example, you can allow or drop incoming packets based on their source IP address. Using a named map, you require only a single rule to configure this scenario while the IP addresses and actions are dynamically stored in the map.

**Procedure**

1.

Create a table. For example, to create a table named `example_table` that processes IPv4 packets:

```
# **nft add table ip *example_table***
```

2.

Create a chain. For example, to create a chain named `example_chain` in `example_table`:

```
# **nft add chain ip *example_table* *example_chain* { type filter hook *input* priority 0 \; }**
```

Important

To prevent the shell from interpreting the semicolons as the end of the command, you must escape the semicolons with a backslash.

3.

Create an empty map. For example, to create a map for IPv4 addresses:

```
# **nft add map ip *example_table* *example_map* { type ipv4_addr : verdict \; }**
```

4.

Create rules that use the map. For example, the following command adds a rule to `example_chain` in `example_table` that applies actions to IPv4 addresses which are both defined in `example_map`:

```
# **nft add rule *example_table* *example_chain* ip saddr vmap @*example_map***
```

5.

Add IPv4 addresses and corresponding actions to `example_map`:

```
# **nft add element ip *example_table* *example_map* { 192.0.2.1 : accept, 192.0.2.2 : drop }**
```

This example defines the mappings of IPv4 addresses to actions. In combination with the rule created above, the firewall accepts packet from `192.0.2.1` and drops packets from `192.0.2.2`.

6.

Optional: Enhance the map by adding another IP address and action statement:

```
# **nft add element ip *example_table* *example_map* { 192.0.2.3 : accept }**
```

7.

Optional: Remove an entry from the map:

```
# **nft delete element ip *example_table* *example_map* { 192.0.2.1 }**
```

8.

Optional: Display the rule set:

```
# **nft list ruleset**
table ip example_table {
map example_map {
type ipv4_addr : verdict
elements = { 192.0.2.2 : drop, 192.0.2.3 : accept }
}

chain example_chain {
type filter hook input priority filter; policy accept;
ip saddr vmap @example_map
}
}
```

### 2.6.3. Additional resources

- The `Maps` section in the `nft(8)` man page

## 2.7. Example: Protecting a LAN and DMZ using an nftables script

Use the `nftables` framework on a RHEL router to write and install a firewall script that protects the network clients in an internal LAN and a web server in a DMZ from unauthorized access from the internet and from other networks.

Important

This example is only for demonstration purposes and describes a scenario with specific requirements.

Firewall scripts highly depend on the network infrastructure and security requirements. Use this example to learn the concepts of `nftables` firewalls when you write scripts for your own environment.

### 2.7.1. Network conditions

The network in this example has the following conditions:

-

The router is connected to the following networks:

- The internet through interface `enp1s0`
- The internal LAN through interface `enp7s0`
- The DMZ through `enp8s0`

- The internet interface of the router has both a static IPv4 address (`203.0.113.1`) and IPv6 address (`2001:db8:a::1`) assigned.
- The clients in the internal LAN use only private IPv4 addresses from the range `10.0.0.0/24`. Consequently, traffic from the LAN to the internet requires source network address translation (SNAT).
- The administrator PCs in the internal LAN use the IP addresses `10.0.0.100` and `10.0.0.200`.
- The DMZ uses public IP addresses from the ranges `198.51.100.0/24` and `2001:db8:b::/56`.
- The web server in the DMZ uses the IP addresses `198.51.100.5` and `2001:db8:b::5`.
- The router acts as a caching DNS server for hosts in the LAN and DMZ.

### 2.7.2. Security requirements to the firewall script

The following are the requirements to the `nftables` firewall in the example network:

-

The router must be able to:

- Recursively resolve DNS queries.
- Perform all connections on the loopback interface.

-

Clients in the internal LAN must be able to:

- Query the caching DNS server running on the router.
- Access the HTTPS server in the DMZ.
- Access any HTTPS server on the internet.

- The PCs of the administrators must be able to access the router and every server in the DMZ using SSH.
-

The web server in the DMZ must be able to:

- Query the caching DNS server running on the router.
- Access HTTPS servers on the internet to download updates.

-

Hosts on the internet must be able to:

- Access the HTTPS servers in the DMZ.

-

Additionally, the following security requirements exists:

- Connection attempts that are not explicitly allowed should be dropped.
- Dropped packets should be logged.

### 2.7.3. Configuring logging of dropped packets to a file

By default, `systemd` logs kernel messages, such as for dropped packets, to the journal. Additionally, you can configure the `rsyslog` service to log such entries to a separate file. To ensure that the log file does not grow infinitely, configure a rotation policy.

**Prerequisites**

- The `rsyslog` package is installed.
- The `rsyslog` service is running.

**Procedure**

1.

Create the `/etc/rsyslog.d/nftables.conf` file with the following content:

```
:msg, startswith, "nft drop" -/var/log/nftables.log
& stop
```

Using this configuration, the `rsyslog` service logs dropped packets to the `/var/log/nftables.log` file instead of `/var/log/messages`.

2.

Restart the `rsyslog` service:

```
# **systemctl restart rsyslog**
```

3.

Create the `/etc/logrotate.d/nftables` file with the following content to rotate `/var/log/nftables.log` if the size exceeds 10 MB:

```
/var/log/nftables.log {
size +10M
maxage 30
sharedscripts
postrotate
/usr/bin/systemctl kill -s HUP rsyslog.service >/dev/null 2>&1 || true
endscript
}
```

The `maxage 30` setting defines that `logrotate` removes rotated logs older than 30 days during the next rotation operation.

**Additional resources**

- `rsyslog.conf(5)` man page
- `logrotate(8)` man page

### 2.7.4. Writing and activating the nftables script

This example is an `nftables` firewall script that runs on a RHEL router and protects the clients in an internal LAN and a web server in a DMZ. For details about the network and the requirements for the firewall used in the example, see Network conditions and Security requirements to the firewall script.

Warning

This `nftables` firewall script is only for demonstration purposes. Do not use it without adapting it to your environments and security requirements.

**Prerequisites**

- The network is configured as described in Network conditions.

**Procedure**

1.

Create the `/etc/nftables/firewall.nft` script with the following content:

```
# Remove all rules
flush ruleset

# Table for both IPv4 and IPv6 rules
table inet nftables_svc {

# Define variables for the interface name
define INET_DEV = enp1s0
define LAN_DEV = enp7s0
define DMZ_DEV = enp8s0

# Set with the IPv4 addresses of admin PCs
set admin_pc_ipv4 {
type ipv4_addr
elements = { 10.0.0.100, 10.0.0.200 }
}

# Chain for incoming trafic. Default policy: drop
chain INPUT {
type filter hook input priority filter
policy drop

# Accept packets in established and related state, drop invalid packets
ct state vmap { established:accept, related:accept, invalid:drop }

# Accept incoming traffic on loopback interface
iifname lo accept

# Allow request from LAN and DMZ to local DNS server
iifname { $LAN_DEV, $DMZ_DEV } meta l4proto { tcp, udp } th dport 53 accept

# Allow admins PCs to access the router using SSH
iifname $LAN_DEV ip saddr @admin_pc_ipv4 tcp dport 22 accept

# Last action: Log blocked packets
# (packets that were not accepted in previous rules in this chain)
log prefix "nft drop IN : "
}

# Chain for outgoing traffic. Default policy: drop
chain OUTPUT {
type filter hook output priority filter
policy drop

# Accept packets in established and related state, drop invalid packets
ct state vmap { established:accept, related:accept, invalid:drop }

# Accept outgoing traffic on loopback interface
oifname lo accept

# Allow local DNS server to recursively resolve queries
oifname $INET_DEV meta l4proto { tcp, udp } th dport 53 accept

# Last action: Log blocked packets
log prefix "nft drop OUT: "
}

# Chain for forwarding traffic. Default policy: drop
chain FORWARD {
type filter hook forward priority filter
policy drop

# Accept packets in established and related state, drop invalid packets
ct state vmap { established:accept, related:accept, invalid:drop }

# IPv4 access from LAN and internet to the HTTPS server in the DMZ
iifname { $LAN_DEV, $INET_DEV } oifname $DMZ_DEV ip daddr 198.51.100.5 tcp dport 443 accept

# IPv6 access from internet to the HTTPS server in the DMZ
iifname $INET_DEV oifname $DMZ_DEV ip6 daddr 2001:db8:b::5 tcp dport 443 accept

# Access from LAN and DMZ to HTTPS servers on the internet
iifname { $LAN_DEV, $DMZ_DEV } oifname $INET_DEV tcp dport 443 accept

# Last action: Log blocked packets
log prefix "nft drop FWD: "
}

# Postrouting chain to handle SNAT
chain postrouting {
type nat hook postrouting priority srcnat; policy accept;

# SNAT for IPv4 traffic from LAN to internet
iifname $LAN_DEV oifname $INET_DEV snat ip to 203.0.113.1
}
}
```

2.

Include the `/etc/nftables/firewall.nft` script in the `/etc/sysconfig/nftables.conf` file:

```
include "/etc/nftables/firewall.nft"
```

3.

Enable IPv4 forwarding:

```
# **echo "net.ipv4.ip_forward=1" > /etc/sysctl.d/95-IPv4-forwarding.conf**
# **sysctl -p /etc/sysctl.d/95-IPv4-forwarding.conf**
```

4.

Enable and start the `nftables` service:

```
# **systemctl enable --now nftables**
```

**Verification**

1.

Optional: Verify the `nftables` rule set:

```
# **nft list ruleset**
...
```

2.

Try to perform an access that the firewall prevents. For example, try to access the router using SSH from the DMZ:

```
# **ssh router.example.com**
ssh: connect to host *router.example.com* port *22*: Network is unreachable
```

3.

Depending on your logging settings, search:

-

The `systemd` journal for the blocked packets:

```
# **journalctl -k -g "nft drop"**
*Oct 14 17:27:18 router kernel: nft drop IN : IN=enp8s0 OUT= MAC=... SRC=198.51.100.5 DST=198.51.100.1 ... PROTO=TCP SPT=40464 DPT=22 ... SYN ...*
```

-

The `/var/log/nftables.log` file for the blocked packets:

```
*Oct 14 17:27:18 router kernel: nft drop IN : IN=enp8s0 OUT= MAC=... SRC=198.51.100.5 DST=198.51.100.1 ... PROTO=TCP SPT=40464 DPT=22 ... SYN ...*
```

## 2.8. Configuring port forwarding using nftables

Port forwarding enables administrators to forward packets sent to a specific destination port to a different local or remote port.

For example, if your web server does not have a public IP address, you can set a port forwarding rule on your firewall that forwards incoming packets on port `80` and `443` on the firewall to the web server. With this firewall rule, users on the internet can access the web server using the IP or host name of the firewall.

### 2.8.1. Forwarding incoming packets to a different local port

You can use `nftables` to forward packets. For example, you can forward incoming IPv4 packets on port `8022` to port `22` on the local system.

**Procedure**

1.

Create a table named `nat` with the `ip` address family:

```
# **nft add table ip *nat***
```

2.

Add the `prerouting` and `postrouting` chains to the table:

```
# **nft -- add chain ip nat prerouting { type nat hook prerouting priority -100 \; }**
```

Note

Pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `prerouting` chain that redirects incoming packets on port `8022` to the local port `22`:

```
# **nft add rule ip nat prerouting tcp dport 8022 redirect to :22**
```

### 2.8.2. Forwarding incoming packets on a specific local port to a different host

You can use a destination network address translation (DNAT) rule to forward incoming packets on a local port to a remote host. This enables users on the internet to access a service that runs on a host with a private IP address.

For example, you can forward incoming IPv4 packets on the local port `443` to the same port number on the remote system with the `192.0.2.1` IP address.

**Prerequisites**

- You are logged in as the `root` user on the system that should forward the packets.

**Procedure**

1.

Create a table named `nat` with the `ip` address family:

```
# **nft add table ip *nat***
```

2.

Add the `prerouting` and `postrouting` chains to the table:

```
# **nft -- add chain ip nat prerouting { type nat hook prerouting priority -100 \; }**
# **nft add chain ip nat postrouting { type nat hook postrouting priority 100 \; }**
```

Note

Pass the `--` option to the `nft` command to prevent the shell from interpreting the negative priority value as an option of the `nft` command.

3.

Add a rule to the `prerouting` chain that redirects incoming packets on port `443` to the same port on `192.0.2.1`:

```
# **nft add rule ip nat prerouting tcp dport 443 dnat to 192.0.2.1**
```

4.

Add a rule to the `postrouting` chain to masquerade outgoing traffic:

```
# **nft add rule ip nat postrouting daddr 192.0.2.1 masquerade**
```

5.

Enable packet forwarding:

```
# **echo "net.ipv4.ip_forward=1" > /etc/sysctl.d/95-IPv4-forwarding.conf**
# **sysctl -p /etc/sysctl.d/95-IPv4-forwarding.conf**
```

## 2.9. Using nftables to limit the amount of connections

You can use `nftables` to limit the number of connections or to block IP addresses that attempt to establish a given amount of connections to prevent them from using too many system resources.

### 2.9.1. Limiting the number of connections using nftables

The `ct count` parameter of the `nft` utility enables administrators to limit the number of connections.

**Prerequisites**

- The base `example_chain` in `example_table` exists.

**Procedure**

1.

Create a dynamic set for IPv4 addresses:

```
# **nft add set inet example_table example_meter { type ipv4_addr\; flags dynamic \;}**
```

2.

Add a rule that allows only two simultaneous connections to the SSH port (22) from an IPv4 address and rejects all further connections from the same IP:

```
# **nft add rule ip *example_table* *example_chain* tcp dport ssh meter *example_meter* { ip saddr ct count over 2 } counter reject**
```

3.

Optional: Display the set created in the previous step:

```
# **nft list set inet *example_table* *example_meter***
table inet *example_table* {
meter *example_meter* {
type ipv4_addr
size 65535
elements = { **192.0.2.1** ct count over 2 , **192.0.2.2** ct count over 2 }
}
}
```

The `elements` entry displays addresses that currently match the rule. In this example, `elements` lists IP addresses that have active connections to the SSH port. Note that the output does not display the number of active connections or if connections were rejected.

### 2.9.2. Blocking IP addresses that attempt more than ten new incoming TCP connections within one minute

You can temporarily block hosts that are establishing more than ten IPv4 TCP connections within one minute.

**Procedure**

1.

Create the `filter` table with the `ip` address family:

```
# **nft add table ip *filter***
```

2.

Add the `input` chain to the `filter` table:

```
# **nft add chain ip *filter* *input* { type filter hook input priority 0 \; }**
```

3.

Add a set named `denylist` to the `filter` table:

```
# **nft add set ip *filter* *denylist* { type ipv4_addr \; flags dynamic, timeout \; timeout *5m* \; }**
```

This command creates a dynamic set for IPv4 addresses. The `timeout 5m` parameter defines that `nftables` automatically removes entries after five minutes to prevent that the set fills up with stale entries.

4.

Add a rule that automatically adds the source IP address of hosts that attempt to establish more than ten new TCP connections within one minute to the `denylist` set:

```
# **nft add rule ip *filter* *input* ip protocol tcp ct state new, untracked add *@denylist* { ip saddr limit rate over *10/minute* } drop**
```

**Additional resources**

- Using named sets in nftables

## 2.10. Debugging nftables rules

The `nftables` framework provides different options for administrators to debug rules and if packets match them.

### 2.10.1. Creating a rule with a counter

To identify if a rule is matched, you can use a counter.

- For more information about a procedure that adds a counter to an existing rule, see Adding a counter to an existing rule.

**Prerequisites**

- The chain to which you want to add the rule exists.

**Procedure**

1.

Add a new rule with the `counter` parameter to the chain. The following example adds a rule with a counter that allows TCP traffic on port 22 and counts the packets and traffic that match this rule:

```
# **nft add rule *inet* *example_table* *example_chain* *tcp* dport *22* counter *accept***
```

2.

To display the counter values:

```
# **nft list ruleset**
table inet example_table {
chain example_chain {
type filter hook input priority filter; policy accept;
tcp dport ssh **counter packets *6872* bytes *105448565*** accept
}
}
```

### 2.10.2. Adding a counter to an existing rule

To identify if a rule is matched, you can use a counter.

- For more information about a procedure that adds a new rule with a counter, see Creating a rule with the counter.

**Prerequisites**

- The rule to which you want to add the counter exists.

**Procedure**

1.

Display the rules in the chain including their handles:

```
# **nft --handle list chain *inet* *example_table* *example_chain***
table inet *example_table* {
chain *example_chain* { # handle 1
type filter hook input priority filter; policy accept;
tcp dport ssh accept # **handle 4**
}
}
```

2.

Add the counter by replacing the rule but with the `counter` parameter. The following example replaces the rule displayed in the previous step and adds a counter:

```
# **nft replace rule *inet* *example_table* *example_chain* handle *4* *tcp* dport *22* counter *accept***
```

3.

To display the counter values:

```
# **nft list ruleset**
table *inet* *example_table* {
chain *example_chain* {
type filter hook input priority filter; policy accept;
tcp dport ssh **counter packets *6872* bytes *105448565*** accept
}
}
```

### 2.10.3. Monitoring packets that match an existing rule

The tracing feature in `nftables` in combination with the `nft monitor` command enables administrators to display packets that match a rule. You can enable tracing for a rule an use it to monitoring packets that match this rule.

**Prerequisites**

- The rule to which you want to add the counter exists.

**Procedure**

1.

Display the rules in the chain including their handles:

```
# **nft --handle list chain *inet* *example_table* *example_chain***
table inet example_table {
chain example_chain { # handle 1
type filter hook input priority filter; policy accept;
tcp dport ssh accept # **handle 4**
}
}
```

2.

Add the tracing feature by replacing the rule but with the `meta nftrace set 1` parameters. The following example replaces the rule displayed in the previous step and enables tracing:

```
# **nft replace rule *inet* *example_table* *example_chain* handle *4* *tcp* dport *22* meta nftrace set 1 *accept***
```

3.

Use the `nft monitor` command to display the tracing. The following example filters the output of the command to display only entries that contain `inet example_table example_chain`:

```
# **nft monitor | grep "inet example_table example_chain"**
trace id 3c5eb15e inet example_table example_chain packet: iif "enp1s0" ether saddr 52:54:00:17:ff:e4 ether daddr 52:54:00:72:2f:6e ip saddr 192.0.2.1 ip daddr 192.0.2.2 ip dscp cs0 ip ecn not-ect ip ttl 64 ip id 49710 ip protocol tcp ip length 60 tcp sport 56728 tcp dport ssh tcp flags == syn tcp window 64240
trace id 3c5eb15e inet example_table example_chain rule tcp dport ssh nftrace set 1 accept (verdict accept)
...
```

Warning

Depending on the number of rules with tracing enabled and the amount of matching traffic, the `nft monitor` command can display a lot of output. Use `grep` or other utilities to filter the output.

## 2.11. Backing up and restoring the nftables rule set

You can backup `nftables` rules to a file and later restoring them. Also, administrators can use a file with the rules to, for example, transfer the rules to a different server.

### 2.11.1. Backing up the nftables rule set to a file

You can use the `nft` utility to back up the `nftables` rule set to a file.

**Procedure**

-

To backup `nftables` rules:

-

In a format produced by `nft list ruleset` format:

```
# **nft list ruleset > *file*.nft**
```

-

In JSON format:

```
# **nft -j list ruleset > *file*.json**
```

### 2.11.2. Restoring the nftables rule set from a file

You can restore the `nftables` rule set from a file.

**Procedure**

-

To restore `nftables` rules:

-

If the file to restore is in the format produced by `nft list ruleset` or contains `nft` commands directly:

```
# **nft -f *file*.nft**
```

-

If the file to restore is in JSON format:

```
# **nft -j -f *file*.json**
```

## 2.12. Additional resources

- [Using nftables in Red Hat Enterprise Linux 8](https://www.redhat.com/en/blog/using-nftables-red-hat-enterprise-linux-8)
- [What comes after iptables? Its successor, of course: nftables](https://developers.redhat.com/blog/2016/10/28/what-comes-after-iptables-its-successor-of-course-nftables/)
- [Firewalld: The Future is nftables](https://developers.redhat.com/blog/2018/08/10/firewalld-the-future-is-nftables/)

# Chapter 3. Using xdp-filter for high-performance traffic filtering to prevent DDoS attacks

Compared to packet filters, such as `nftables`, Express Data Path (XDP) processes and drops network packets right at the network interface. Therefore, XDP determines the next step for the package before it reaches a firewall or other applications. As a result, XDP filters require less resources and can process network packets at a much higher rate than conventional packet filters to defend against distributed denial of service (DDoS) attacks. For example, during testing, Red Hat dropped 26 million network packets per second on a single core, which is significantly higher than the drop rate of `nftables` on the same hardware.

The `xdp-filter` utility allows or drops incoming network packets using XDP. You can create rules to filter traffic to or from specific:

- IP addresses
- MAC addresses
- Ports

Note that, even if `xdp-filter` has a significantly higher packet-processing rate, it does not have the same capabilities as, for example, `nftables`. Consider `xdp-filter` a conceptual utility to demonstrate packet filtering using XDP. Additionally, you can use the code of the utility for a better understanding of how to write your own XDP applications.

Important

On other architectures than AMD and Intel 64-bit, the `xdp-filter` utility is provided as a Technology Preview only. Technology Preview features are not supported with Red Hat production Service Level Agreements (SLAs), might not be functionally complete, and Red Hat does not recommend using them for production. These previews provide early access to upcoming product features, enabling customers to test functionality and provide feedback during the development process.

See [Technology Preview Features Support Scope](https://access.redhat.com/support/offerings/techpreview) on the Red Hat Customer Portal for information about the support scope for Technology Preview features.

## 3.1. Dropping network packets that match an xdp-filter rule

You can use `xdp-filter` to drop network packets:

- To a specific destination port
- From a specific IP address
- From a specific MAC address

The `allow` policy of `xdp-filter` defines that all traffic is allowed and the filter drops only network packets that match a particular rule. For example, use this method if you know the source IP addresses of packets you want to drop.

**Prerequisites**

- The `xdp-tools` package is installed.
- A network driver that supports XDP programs.

**Procedure**

1.

Load `xdp-filter` to process incoming packets on a certain interface, such as `enp1s0`:

```
# **xdp-filter load *enp1s0***
```

By default, `xdp-filter` uses the `allow` policy, and the utility drops only traffic that matches any rule.

Optionally, use the `-f *feature*` option to enable only particular features, such as `tcp`, `ipv4`, or `ethernet`. Loading only the required features instead of all of them increases the speed of packet processing. To enable multiple features, separate them with a comma.

If the command fails with an error, the network driver does not support XDP programs.

2.

Add rules to drop packets that match them. For example:

-

To drop incoming packets to port `22`, enter:

```
# **xdp-filter port *22***
```

This command adds a rule that matches TCP and UDP traffic. To match only a particular protocol, use the `-p *protocol*` option.

-

To drop incoming packets from `192.0.2.1`, enter:

```
# **xdp-filter ip *192.0.2.1* -m *src***
```

Note that `xdp-filter` does not support IP ranges.

-

To drop incoming packets from MAC address `00:53:00:AA:07:BE`, enter:

```
# **xdp-filter ether *00:53:00:AA:07:BE* -m *src***
```

**Verification**

-

Use the following command to display statistics about dropped and allowed packets:

```
# **xdp-filter status**
```

**Additional resources**

- `xdp-filter(8)` man page
- If you are a developer and interested in the code of `xdp-filter`, download and install the corresponding source RPM (SRPM) from the Red Hat Customer Portal.

## 3.2. Dropping all network packets except the ones that match an xdp-filter rule

You can use `xdp-filter` to allow only network packets:

- From and to a specific destination port
- From and to a specific IP address
- From and to specific MAC address

To do so, use the `deny` policy of `xdp-filter` which defines that the filter drops all network packets except the ones that match a particular rule. For example, use this method if you do not know the source IP addresses of packets you want to drop.

Warning

If you set the default policy to `deny` when you load `xdp-filter` on an interface, the kernel immediately drops all packets from this interface until you create rules that allow certain traffic. To avoid being locked out from the system, enter the commands locally or connect through a different network interface to the host.

**Prerequisites**

- The `xdp-tools` package is installed.
- You are logged in to the host either locally or using a network interface for which you do not plan to filter the traffic.
- A network driver that supports XDP programs.

**Procedure**

1.

Load `xdp-filter` to process packets on a certain interface, such as `enp1s0`:

```
# **xdp-filter load *enp1s0* -p deny**
```

Optionally, use the `-f *feature*` option to enable only particular features, such as `tcp`, `ipv4`, or `ethernet`. Loading only the required features instead of all of them increases the speed of packet processing. To enable multiple features, separate them with a comma.

If the command fails with an error, the network driver does not support XDP programs.

2.

Add rules to allow packets that match them. For example:

-

To allow packets to port `22`, enter:

```
# **xdp-filter port *22***
```

This command adds a rule that matches TCP and UDP traffic. To match only a particular protocol, pass the `-p *protocol*` option to the command.

-

To allow packets to `192.0.2.1`, enter:

```
# **xdp-filter ip *192.0.2.1***
```

Note that `xdp-filter` does not support IP ranges.

-

To allow packets to MAC address `00:53:00:AA:07:BE`, enter:

```
# **xdp-filter ether *00:53:00:AA:07:BE***
```

Important

The `xdp-filter` utility does not support stateful packet inspection. This requires that you either do not set a mode using the `-m *mode*` option or you add explicit rules to allow incoming traffic that the machine receives in reply to outgoing traffic.

**Verification**

-

Use the following command to display statistics about dropped and allowed packets:

```
# **xdp-filter status**
```

**Additional resources**

- `xdp-filter(8)` man page.
- If you are a developer and you are interested in the code of `xdp-filter`, download and install the corresponding source RPM (SRPM) from the Red Hat Customer Portal.

# Legal Notice

Copyright © 2024 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.

###

- [Downloads](https://access.redhat.com/downloads/)
- [Subscriptions](https://access.redhat.com/management)
- [Support Cases](https://access.redhat.com/support)
- [Customer Service](https://access.redhat.com/support/customer-service)
- [Product Documentation](https://access.redhat.com/documentation)

### Help

- [Contact Customer Portal](https://access.redhat.com/support/contact/)
- [Customer Portal FAQ](https://access.redhat.com/articles/33844)
- [Log-in Assistance](https://access.redhat.com/help/login_assistance)

### Site Info

- [Trust Red Hat](https://www.redhat.com/en/trust)
- [Browser Support Policy](https://www.redhat.com/en/about/browser-support)
- [Accessibility](https://www.redhat.com/en/about/digital-accessibility)
- [Awards and Recognition](https://access.redhat.com/recognition/)
- [Colophon](https://access.redhat.com/help/colophon/)

### Related Sites

- [redhat.com](https://www.redhat.com/)
- [developers.redhat.com](http://developers.redhat.com/)
- [connect.redhat.com](https://connect.redhat.com/)
- [cloud.redhat.com](https://cloud.redhat.com/)

### Systems Status

-

### About

- [Red Hat Subscription Value](https://access.redhat.com/subscription-value)
- [About Red Hat](https://www.redhat.com/about/)
- [Red Hat Jobs](http://jobs.redhat.com)

### Red Hat legal and privacy links

- [About Red Hat](https://redhat.com/en/about/company)
- [Jobs](https://redhat.com/en/jobs)
- [Events](https://redhat.com/en/events)
- [Locations](https://redhat.com/en/about/office-locations)
- [Contact Red Hat](https://redhat.com/en/contact)
- [Red Hat Blog](https://redhat.com/en/blog)
- [Diversity, equity, and inclusion](https://redhat.com/en/about/our-culture/diversity-equity-inclusion)
- [Cool Stuff Store](https://coolstuff.redhat.com/)
- [Red Hat Summit](https://www.redhat.com/en/summit)

Copyright © 2024 Red Hat, Inc.

### Red Hat legal and privacy links

- [Privacy statement](https://redhat.com/en/about/privacy-policy)
- [Terms of use](https://redhat.com/en/about/terms-use)
- [All policies and guidelines](https://redhat.com/en/about/all-policies-guidelines)
- [Digital accessibility](https://redhat.com/en/about/digital-accessibility)
-
