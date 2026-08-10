### FortiGate-6000 Handbook

- What's New

- What's new for FortiGate-6000 6.4.2

- FortiGate-6000 overview

- Front panel interfaces
- FortiGate-6000 schematic
- Interface groups and changing data interface speeds
- FortiGate-6000F hardware generations

- Getting started with FortiGate-6000

- Confirming startup status
- Configuration synchronization

- Confirming that FortiGate-6000 components are synchronized
- Viewing more details about FortiGate-6000 synchronization
- Cluster status monitor

- FortiGate-6000 dashboard features
- Multi VDOM mode

- Multi VDOM mode and the Security Fabric
- Multi VDOM mode and HA
- Reverting to Multi VDOM mode

- Security Fabric and Split-Task VDOM mode

- Enabling Split-Task VDOM mode
- Split-Task VDOM mode limitations and notes
- Default Split-Task VDOM mode configuration
- Split-Task VDOM mode and HA

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- HA mode special management port numbers
- Connecting to individual FPC consoles
- Connecting to individual FPC CLIs
- Connecting to individual FPC CLIs of the secondary FortiGate-6000 in an HA configuration
- Performing other operations on individual FPCs

- Load balancing and flow rules

- Setting the load balancing method
- Flow rules for sessions that cannot be load balanced
- Determining the primary FPC
- SSL VPN load balancing
- FortiOS Carrier GTP load balancing

- Optimizing NPU GTP performance
- Enabling GTP load balancing

- ICMP load balancing
- Load balancing TCP, UDP, and ICMP sessions with fragmented packets
- Adding a flow rule to support DHCP relay
- Default configuration for traffic that cannot be load balanced
- Showing how the DP3 processor will load balance a session

- FortiGate-6000 IPsec VPN

- IPv4 and IPv6 IPsec VPN load balancing
- IPv6 IPsec VPN load balancing
- Configuring the FortiGate-6000 as a dialup IPsec VPN server

- FortiGate-6000 high availability

- Introduction to FortiGate-6000 FGCP HA
- Before you begin configuring HA
- Connect the HA1 and HA2 interfaces for HA heartbeat communication

- Default HA heartbeat VLAN triple-tagging
- HA heartbeat VLAN double-tagging

- Basic FortiGate-6000 HA configuration
- Confirming that the FortiGate-6000 HA cluster is synchronized

- Viewing more details about HA cluster synchronization

- Primary FortiGate-6000 selection with override disabled (default)
- Primary FortiGate-6000 selection with override enabled
- Failover protection

- Device failure
- Link failure
- FPC failure
- SSD failure
- Session failover
- Primary FortiGate-6000 recovery

- ** HA reserved management interfaces **
- Virtual clustering

- Limitations of FortiGate-6000 virtual clustering
- Virtual clustering VLAN/VDOM limitation
- Configuring virtual clustering

- HA cluster firmware upgrades
- Distributed clustering
- Modifying heartbeat timing
- Changing how long routes stay in a cluster unit routing table
- Session failover (session-pickup)
- FortiGate-6000 FGSP

- FGSP session synchronization options
- Example FortiGate-6000 FGSP configuration

- Inter-cluster session synchronization

- Example FortiGate-6000 inter-cluster session synchronization configuration

- Standalone configuration synchronization
- FortiGate-6000 VRRP HA

- Operating a FortiGate-6000

- FortiLink support
- ECMP support

- VDOM-based session tables
- IPv4 and IPv6 ECMP load balancing
- Enabling auxiliary session support

- ICAP support
- SSL mirroring support
- Using data interfaces for management traffic
- FortiGate-6000 management interface LAG and VLAN support
- Setting the MTU for a data interface
- More management connections than expected for one device
- More ARP queries than expected for one device - potential issue on large WiFi networks
- VLAN ID 1 is reserved
- Connecting to FPC CLIs using the console port
- Firmware upgrade basics
- Installing firmware on an individual FPC
- Installing firmware from the BIOS after a reboot
- Synchronizing the FPCs with the management board
- FPC failover in a standalone FortiGate-6000
- Troubleshooting an FPC failure
- Adjusting global DP3 timers
- Changing the FortiGate-6301F and 6501F log disk and RAID configuration
- Restarting the FortiGate-6000
- Packet sniffing for FPC and management board packets
- NMI switch and NMI reset commands
- Diagnose debug flow trace for FPC and management board activity

- FortiGate-6000 v6.4.2 special features and limitations
- FortiGate-6000 config CLI commands
- FortiGate-6000 execute CLI commands
- Change log

6.4.2 ** 6.4.6 6.4.2 6.2.7 6.2.6 6.2.4 6.2.3 6.0.13 6.0.12 6.0.10 6.0.9 6.0.8 6.0.6 6.0.4 5.6.14 5.6.12 5.6.11 5.6.7 5.4.10

## HA reserved management interfaces

You can edit an HA cluster and configure one or more of the interfaces in the `mgmt-vdom` VDOM (mgmt1, mgmt2, and mgmt3) to be HA reserved management interfaces. You can then log into each FortiGate-6000 in the cluster and configure its reserved management interfaces with IP addresses and other custom interface settings as required. You can also configure routing for each reserved management interface. The result is that each FortiGate-6000 in the cluster has its own management interface or interfaces and each of these interfaces has its own IP address that is not synchronized to the other FortiGate-6000 in the cluster.

To configure an HA reserved management interface from the GUI, go to **System > HA** and enable **Management Interface Reservation**. Select one or more interfaces to be HA reserved management interfaces. Optionally configure routing for each reserved management interface. This routing configuration is not synchronized and can be configured separately for each FortiGate-6000 in the cluster.

To configure an HA reserved management interface from the CLI:

config system ha

set mode a-p

set ha-mgmt-status enable

set ha-direct enable

config ha-mgmt-interfaces

edit 0

set interface <interface>

set dst <destination-ip>

set gateway <gateway-ip>

set gateway6 <gateway-ipv6-ip>

end

end

Enabling `ha-direct` from the CLI is required if you plan to use the HA reserved management interface for SNMP, remote logging, or communicating with FortiSandbox. Enabling `ha-direct` is also required for some types of remote authentication, but is not required for RADIUS remote authentication.

`<interface>` can be `mgmt1`, `mgmt2`, or `mgmt3`. You can only select an interface if it has not been used in another configuration.

For more information, see [Out-of-band management](https://docs.fortinet.com/document/fortigate/6.0.0/handbook/234765/out-of-band-management).

HA reserved management interfaces

## HA reserved management interfaces

You can edit an HA cluster and configure one or more of the interfaces in the `mgmt-vdom` VDOM (mgmt1, mgmt2, and mgmt3) to be HA reserved management interfaces. You can then log into each FortiGate-6000 in the cluster and configure its reserved management interfaces with IP addresses and other custom interface settings as required. You can also configure routing for each reserved management interface. The result is that each FortiGate-6000 in the cluster has its own management interface or interfaces and each of these interfaces has its own IP address that is not synchronized to the other FortiGate-6000 in the cluster.

To configure an HA reserved management interface from the GUI, go to **System > HA** and enable **Management Interface Reservation**. Select one or more interfaces to be HA reserved management interfaces. Optionally configure routing for each reserved management interface. This routing configuration is not synchronized and can be configured separately for each FortiGate-6000 in the cluster.

To configure an HA reserved management interface from the CLI:

config system ha

set mode a-p

set ha-mgmt-status enable

set ha-direct enable

config ha-mgmt-interfaces

edit 0

set interface <interface>

set dst <destination-ip>

set gateway <gateway-ip>

set gateway6 <gateway-ipv6-ip>

end

end

Enabling `ha-direct` from the CLI is required if you plan to use the HA reserved management interface for SNMP, remote logging, or communicating with FortiSandbox. Enabling `ha-direct` is also required for some types of remote authentication, but is not required for RADIUS remote authentication.

`<interface>` can be `mgmt1`, `mgmt2`, or `mgmt3`. You can only select an interface if it has not been used in another configuration.

For more information, see [Out-of-band management](https://docs.fortinet.com/document/fortigate/6.0.0/handbook/234765/out-of-band-management).
