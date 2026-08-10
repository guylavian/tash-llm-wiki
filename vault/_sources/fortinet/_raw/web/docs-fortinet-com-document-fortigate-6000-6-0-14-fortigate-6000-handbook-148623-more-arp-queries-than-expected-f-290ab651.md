### FortiGate-6000 Handbook

- What's New

- What's new for FortiGate-6000 6.0.14
- What's new for FortiGate-6000 6.0.13
- What's new for FortiGate-6000 6.0.12
- What's new for FortiGate-6000 6.0.10
- What's new for FortiGate-6000 6.0.9
- What's new for FortiGate-6000 6.0.8
- What's new for FortiGate-6000 6.0.6
- What's new for FortiGate-6000 6.0.4

- FortiGate-6000 overview

- Front panel interfaces
- FortiGate-6000 schematic
- Interface groups and changing data interface speeds

- Getting started with FortiGate-6000

- Confirming startup status
- Restarting the FortiGate-6000
- Configuration synchronization

- Confirming that FortiGate-6000 components are synchronized
- Viewing more details about FortiGate-6000 synchronization

- FortiGate-6000 dashboard widgets
- Default VDOM configuration and configuring the management interfaces
- Using data interfaces for management traffic
- Setting the MTU for a data interface
- More management connections than expected for one device
- ** More ARP queries than expected for one device - potential issue on large WiFi networks **
- Connecting to FPC CLIs using the console port
- Failover in a standalone FortiGate-6000
- Troubleshooting an FPC failure
- Restarting the FortiGate-6000
- Changing the FortiGate-6301F and 6501F log disk and RAID configuration
- Packet sniffing for FPC and management board packets
- Diagnose debug flow trace for FPC and management board activity
- NMI switch and NMI reset commands
- Showing how the DP3 processor will load balance a session

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- HA mode special management port numbers
- Connecting to individual FPC consoles
- Connecting to individual FPC CLIs
- Connecting to individual FPC CLIs of the secondary FortiGate-6000 in an HA configuration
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

- ICMP load balancing
- Load balancing fragmented ICMP packets
- Adding flow rules to support DHCP relay
- Default configuration for traffic that cannot be load balanced

- FortiGate-6000 IPsec VPN

- IPv4 and IPv6 IPsec VPN load balancing
- IPv6 IPsec VPN load balancing
- Configuring the FortiGate-6000 as a dialup IPsec VPN server

- FortiGate-6000 high availability

- New HA features and changes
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
- Session failover
- Primary FortiGate-6000 recovery

- HA cluster firmware upgrades
- Distributed clustering
- Modifying heartbeat timing
- Changing how long routes stay in a cluster unit routing table
- Session failover (session-pickup)
- FortiGate-6000 FGSP

- FGSP session synchronization options
- Example FortiGate-6000 FGSP configuration

- Standalone configuration synchronization
- FortiGate-6000 VRRP HA

- FortiLink support
- ICAP support
- SSL mirroring support
- FortiGate-6000 v6.0.14 special features and limitations
- FortiGate-6000 v6.0.13 special features and limitations
- FortiGate-6000 v6.0.12 special features and limitations
- FortiGate-6000 v6.0.10 special features and limitations
- FortiGate-6000 v6.0.9 special features and limitations
- FortiGate-6000 v6.0.8 special features and limitations
- FortiGate-6000 v6.0.6 special features and limitations
- FortiGate-6000 v6.0.4 special features and limitations
- FortiGate-6000 config CLI commands
- FortiGate-6000 execute CLI commands
- Change log

6.0.14 ** 7.0.5 6.4.8 6.4.6 6.4.2 6.2.11 6.2.10 6.2.9 6.2.7 6.2.6 6.2.4 6.2.3 6.0.15 6.0.14 6.0.13 6.0.12 6.0.10 6.0.9 6.0.8 6.0.6 6.0.4 5.6.14 5.6.12 5.6.11 5.6.7 5.4.10

## More ARP queries than expected for one device - potential issue on large WiFi networks

The FortiGate-6000 sends more ARP queries than expected because each FPC builds its own ARP table to be able to communicate with devices in the same broadcast domain or layer 2 network. (This also may result in FPCs and the management board all having different ARP tables.) This behavior does not cause a problem with most layer 2 networks. However, because the ARP traffic for all of the FPCs comes from the same mac and IP address, on networks with broadcast filtering or ARP suppression, some of the FortiGate-6000 ARP queries and replies may be suppressed. If this happens, FPCs may not be able to build complete ARP tables. An FPC with an incomplete ARP table will not be able to forward sessions to some destinations that it should be able to reach, resulting in dropped sessions.

Broadcast filtering or ARP suppression is commonly used on large WiFi networks to control the amount of ARP traffic on the WiFi network. Dropped FortiGate-6000 sessions have been seen when a FortiGate-6000 is connected to the same broadcast domain as a large WiFi network with ARP suppression.

To resolve this dropped session issue, you can remove broadcast filtering or ARP suppression from the network. If this is not an option, Fortinet recommends that you install a layer 3 device to separate the FortiGate-6000 from the WiFi network broadcast domain. ARP traffic is reduced because the FPCs no longer need to add the addresses of all of the WiFi devices to their ARP tables since they are on a different broadcast domain. The FPCs just need to add the address of the layer 3 device.

## More ARP queries than expected for one device - potential issue on large WiFi networks

The FortiGate-6000 sends more ARP queries than expected because each FPC builds its own ARP table to be able to communicate with devices in the same broadcast domain or layer 2 network. (This also may result in FPCs and the management board all having different ARP tables.) This behavior does not cause a problem with most layer 2 networks. However, because the ARP traffic for all of the FPCs comes from the same mac and IP address, on networks with broadcast filtering or ARP suppression, some of the FortiGate-6000 ARP queries and replies may be suppressed. If this happens, FPCs may not be able to build complete ARP tables. An FPC with an incomplete ARP table will not be able to forward sessions to some destinations that it should be able to reach, resulting in dropped sessions.

Broadcast filtering or ARP suppression is commonly used on large WiFi networks to control the amount of ARP traffic on the WiFi network. Dropped FortiGate-6000 sessions have been seen when a FortiGate-6000 is connected to the same broadcast domain as a large WiFi network with ARP suppression.

To resolve this dropped session issue, you can remove broadcast filtering or ARP suppression from the network. If this is not an option, Fortinet recommends that you install a layer 3 device to separate the FortiGate-6000 from the WiFi network broadcast domain. ARP traffic is reduced because the FPCs no longer need to add the addresses of all of the WiFi devices to their ARP tables since they are on a different broadcast domain. The FPCs just need to add the address of the layer 3 device.

Fortinet [Fortinet.com](https://www.fortinet.com) [Fortinet Blog](https://www.fortinet.com/blog) [Customer & Technical Support](https://support.fortinet.com/welcome) [Fortinet Video Library](https://video.fortinet.com) [Training](https://training.fortinet.com/) FortiGuard [FortiGuard](https://www.fortiguard.com/) [Fortinet PSIRT Advisories](https://www.fortiguard.com/psirt) [FortiGuard Outbreak Alert](https://www.fortiguard.com/outbreak-alert) Communities [Knowledge Base](https://community.fortinet.com/t5/Knowledge-Base/ct-p/knowledgebase) [FortiAnswers](https://answers.fortinet.com) [Fortinet Developer Network](https://fndn.fortinet.net)

- [Legal](https://www.fortinet.com/corporate/about-us/legal.html)
- [Privacy](https://www.fortinet.com/corporate/about-us/privacy.html)
