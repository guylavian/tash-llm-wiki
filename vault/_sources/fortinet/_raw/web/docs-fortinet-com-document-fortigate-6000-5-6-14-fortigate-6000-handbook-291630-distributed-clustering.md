### FortiGate-6000 Handbook

- What's new for FortiGate-6000 5.6.14
- What's new for FortiGate-6000 5.6.12
- What's new for FortiGate-6000 5.6.11
- What's new for FortiGate-6000 5.6.7
- What's new for FortiGate-6000 5.6.6
- FortiGate-6000 overview

- Front panel interfaces
- FortiGate-6000 schematic
- Interface groups and changing data interface speeds

- Getting started with FortiGate-6000

- Confirming startup status
- Configuration synchronization
- FortiGate-6000 dashboard widgets
- Default VDOM configuration and configuring the management interfaces
- Using data interfaces for management traffic
- Setting the MTU for a data interface
- Connecting to FPC CLIs using the console port
- Failover in a standalone FortiGate-6000
- Restarting the FortiGate-6000
- Changing the FortiGate-6301F and 6501F log disk and RAID configuration
- Packet sniffing for FPC and management board packets
- NMI switch and NMI reset commands

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- HA mode special management port numbers
- Connecting to individual FPC consoles
- Connecting to individual FPC CLIs
- Performing other operations on individual FPCs

- Firmware upgrades

- Firmware upgrade basics
- Installing firmware on an individual FPC
- Installing firmware from the BIOS after a reboot
- Synchronizing the FPCs with the management board

- Load balancing and flow rules

- Setting the load balancing method
- Flow rules for sessions that cannot be load balanced
- Determining the primary FPC
- SSL VPN load balancing
- FortiOS Carrier GTP load balancing

- Optimizing NPU GTP performance
- Enabling GTP load balancing

- Adding a flow rule to support DHCP relay
- Default configuration for traffic that cannot be load balanced

- FortiGate-6000 IPsec VPN

- IPsec VPN load balancing
- Adding source and destination subnets to IPsec VPN phase 2 configurations
- Configuring the FortiGate-6000 as a dialup IPsec VPN server

- FortiGate-6000 high availability

- Failover protection

- Device failure
- FPC failure
- Link failure
- Session failover
- Primary FortiGate-6000 recovery

- Before you begin configuring HA
- Connect the HA1 and HA2 interfaces for HA heartbeat communication
- Basic FortiGate-6000 HA configuration
- Verifying that the cluster is synchronized
- Firmware upgrades
- ** Distributed clustering **
- Modifying heartbeat timing
- Session failover (session-pickup)
- FortiGate-6000 support for VRRP

- ICAP support
- SSL mirroring support
- FortiGate-6000 v5.6.14 special features and limitations
- FortiGate-6000 v5.6.12 special features and limitations
- FortiGate-6000 v5.6.11 special features and limitations
- FortiGate-6000 v5.6.7 special features and limitations
- FortiGate-6000 v5.6.6 special features and limitations
- FortiGate-6000 config CLI commands
- FortiGate-6000 execute CLI commands
- Change log

Home FortiGate-6000 5.6.14 FortiGate-6000 Handbook

# Distributed clustering

5.6.14 ** 7.0.15 7.0.14 7.0.13 7.0.12 7.0.10 7.0.5 6.4.15 6.4.14 6.4.13 6.4.12 6.4.10 6.4.8 6.4.6 6.4.2 6.2.16 6.2.16 6.2.15 6.2.13 6.2.12 6.2.11 6.2.10 6.2.9 6.2.7 6.2.6 6.2.4 6.2.3 6.0.18 6.0.17 6.0.16 6.0.15 6.0.14 6.0.13 6.0.12 6.0.10 6.0.9 6.0.8 6.0.6 6.0.4 5.6.14 5.6.12 5.6.11 5.6.7 5.4.10

## Distributed clustering

FortiGate-6000 HA supports separating the FortiGate-6000s in an HA cluster to different physical locations. Distributed FortiGate-6000 HA clustering (or geographically distributed FortiGate-6000 HA or geo clustering) can involve two FortiGate-6000s in different rooms in the same building, different buildings in the same location, or even different geographical sites such as different cities, countries, or continents.

Just like any FortiGate-6000 HA configuration, distributed FortiGate-6000 HA requires heartbeat communication between the FortiGate-6000s over the HA1 and HA2 interfaces. In a distributed FortiGate-6000 HA configuration this heartbeat communication can take place over the internet or over other transmission methods including satellite linkups.

Most Data Center Interconnect (DCI) or MPLS-based solutions that support layer 2 extensions and VLAN tags between the remote data centers should also support HA heartbeat communication between the FortiGates in the distributed locations. Using VLANs and switches in promiscuous mode to pass all traffic between the locations can also be helpful.

You cannot change HA heartbeat IP addresses, so the heartbeat interfaces have to be able to communication over the same subnet.

###### Example FortiGate-6000 distributed clustering configuration

Because of the possible distance between sites, it may take a relatively long time for heartbeat packets to be transmitted between the FortiGate-6000s. This could lead to a split brain scenario. To avoid a split brain scenario you can modify heartbeat timing so that the cluster expects extra time between heartbeat packets. As a general rule, set the heartbeat failover time (`hb-interval`) to be longer than the max latency or round trip time (RTT). You could also increase the `hb-lost-threshold` to tolerate losing heartbeat packets if the network connection is less reliable.

In addition you could use different link paths for heartbeat packets to optimize HA heartbeat communication. You could also configure QoS on the links used for HA heartbeat traffic to make sure heartbeat communication has the highest priority.

For information about changing the heartbeat interval and other heartbeat timing related settings, see Modifying heartbeat timing on page 1.

Previous Next © 2024 [Fortinet, Inc.](https://fortinet.com) [Privacy Policy](https://www.fortinet.com/corporate/about-us/privacy) [Legal](https://www.fortinet.com/corporate/about-us/legal)

## Distributed clustering

FortiGate-6000 HA supports separating the FortiGate-6000s in an HA cluster to different physical locations. Distributed FortiGate-6000 HA clustering (or geographically distributed FortiGate-6000 HA or geo clustering) can involve two FortiGate-6000s in different rooms in the same building, different buildings in the same location, or even different geographical sites such as different cities, countries, or continents.

Just like any FortiGate-6000 HA configuration, distributed FortiGate-6000 HA requires heartbeat communication between the FortiGate-6000s over the HA1 and HA2 interfaces. In a distributed FortiGate-6000 HA configuration this heartbeat communication can take place over the internet or over other transmission methods including satellite linkups.

Most Data Center Interconnect (DCI) or MPLS-based solutions that support layer 2 extensions and VLAN tags between the remote data centers should also support HA heartbeat communication between the FortiGates in the distributed locations. Using VLANs and switches in promiscuous mode to pass all traffic between the locations can also be helpful.

You cannot change HA heartbeat IP addresses, so the heartbeat interfaces have to be able to communication over the same subnet.

###### Example FortiGate-6000 distributed clustering configuration

Because of the possible distance between sites, it may take a relatively long time for heartbeat packets to be transmitted between the FortiGate-6000s. This could lead to a split brain scenario. To avoid a split brain scenario you can modify heartbeat timing so that the cluster expects extra time between heartbeat packets. As a general rule, set the heartbeat failover time (`hb-interval`) to be longer than the max latency or round trip time (RTT). You could also increase the `hb-lost-threshold` to tolerate losing heartbeat packets if the network connection is less reliable.

In addition you could use different link paths for heartbeat packets to optimize HA heartbeat communication. You could also configure QoS on the links used for HA heartbeat traffic to make sure heartbeat communication has the highest priority.

For information about changing the heartbeat interval and other heartbeat timing related settings, see Modifying heartbeat timing on page 1.

Previous Next © 2024 [Fortinet, Inc.](https://fortinet.com) [Privacy Policy](https://www.fortinet.com/corporate/about-us/privacy) [Legal](https://www.fortinet.com/corporate/about-us/legal)
