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

- ** Adding a flow rule to support DHCP relay **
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
- Distributed clustering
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

5.6.14 ** 7.0.12 7.0.10 7.0.5 6.4.14 6.4.13 6.4.12 6.4.10 6.4.8 6.4.6 6.4.2 6.2.15 6.2.13 6.2.12 6.2.11 6.2.10 6.2.9 6.2.7 6.2.6 6.2.4 6.2.3 6.0.17 6.0.16 6.0.15 6.0.14 6.0.13 6.0.12 6.0.10 6.0.9 6.0.8 6.0.6 6.0.4 5.6.14 5.6.12 5.6.11 5.6.7 5.4.10

## Adding a flow rule to support DHCP relay

The FortiGate-6000 default flow rules may not handle DHCP relay traffic correctly.

The default configuration includes the following flow rules for DHCP traffic:

config load-balance flow-rule

edit 7

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 67-67

set dst-l4port 68-68

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 server to client"

next

edit 8

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 68-68

set dst-l4port 67-67

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 client to server"

end

These flow rules handle traffic when the DHCP client sends requests to a DHCP server using port 68 and the DHCP server responds using port 67. However, if DHCP relay is involved, requests from the DHCP relay to the DHCP server and replies from the DHCP server to the DHCP relay both use port 67. If this DHCP relay traffic passes through the FortiGate-6000 you must add a flow rule similar to the following to support port 67 DHCP traffic in both directions:

config load-balance flow-rule

edit 8

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 67-67

set dst-l4port 67-67

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 relay"

next

Previous Next

## Adding a flow rule to support DHCP relay

The FortiGate-6000 default flow rules may not handle DHCP relay traffic correctly.

The default configuration includes the following flow rules for DHCP traffic:

config load-balance flow-rule

edit 7

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 67-67

set dst-l4port 68-68

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 server to client"

next

edit 8

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 68-68

set dst-l4port 67-67

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 client to server"

end

These flow rules handle traffic when the DHCP client sends requests to a DHCP server using port 68 and the DHCP server responds using port 67. However, if DHCP relay is involved, requests from the DHCP relay to the DHCP server and replies from the DHCP server to the DHCP relay both use port 67. If this DHCP relay traffic passes through the FortiGate-6000 you must add a flow rule similar to the following to support port 67 DHCP traffic in both directions:

config load-balance flow-rule

edit 8

set status enable

set vlan 0

set ether-type ipv4

set src-addr-ipv4 0.0.0.0 0.0.0.0

set dst-addr-ipv4 0.0.0.0 0.0.0.0

set protocol udp

set src-l4port 67-67

set dst-l4port 67-67

set action forward

set forward-slot master

set priority 5

set comment "dhcpv4 relay"

next

Previous Next Fortinet [Fortinet.com](https://www.fortinet.com) [Fortinet Blog](https://www.fortinet.com/blog) [Customer & Technical Support](https://support.fortinet.com/welcome) [Fortinet Video Library](https://video.fortinet.com) [Training](https://training.fortinet.com/) FortiGuard [FortiGuard](https://www.fortiguard.com/) [Fortinet PSIRT Advisories](https://www.fortiguard.com/psirt) [FortiGuard Outbreak Alert](https://www.fortiguard.com/outbreak-alert) Communities [Knowledge Base](https://community.fortinet.com/t5/Knowledge-Base/ct-p/knowledgebase) [Fortinet Developer Network](https://fndn.fortinet.net)

- [Legal](https://www.fortinet.com/corporate/about-us/legal.html)
- [Privacy](https://www.fortinet.com/corporate/about-us/privacy.html)
