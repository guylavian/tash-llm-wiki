### FortiGate-6000 Release Notes

- FortiGate-6000 and FortiGate-7000 6.0.6 release notes

- Supported models

- What’s new

- Security Fabric dashboard widget improvements
- Standalone configuration synchronization
- FortiLink support
- In-band management support
- HA route-ttl option available
- Enhanced MAC (EMAC) VLAN support
- New command to temporarily select the primary (master) FPC or FPM
- Changes to FortiGate-7000 license handling
- FortiGate-6000 FN-TRAN-SFP+GC transceiver support
- FortiGate-6000 IPsec VPN load balancing support
- FortiGate-7000 IPsec VPN load balancing changes
- New execute factoryreset3 command
- New FortiGate-6000 data interface maximum MTU
- FortiGate-6000 real servers maximum value increase
- Fragmented ICMP packet handling improvements
- New command to rollback firmware
- New command to display the process name associated with a process ID
- Changes in how to manage individual components in HA mode
- Changes to checking configuration synchronization

- Special notices

- Resolving HA cluster chassis ID conflicts
- Default Security Fabric configuration
- Adding a flow rule to support DHCP relay
- Limitations of installing FortiGate-6000 firmware from the BIOS after a reboot
- Limitations of installing FortiGate-7000 firmware from the BIOS after a reboot
- Installing firmware on an individual FortiGate-6000 FPC
- Installing firmware on an individual FortiGate-7000 FPM
- SD-WAN is not supported
- IPsec VPN features that are not supported
- Quarantine to disk not supported
- Local out traffic is not sent to IPsec VPN interfaces
- Special configuration required for SSL VPN
- Example FortiGate-6000 HA heartbeat switch configuration
- Example FortiGate-7000 HA heartbeat switch configuration
- Default FortiGate-6000 and 7000 configuration for traffic that cannot be load balanced

- Managing individual FortiGate-6000 management boards and FPCs

- Special management port numbers
- HA mode special management port numbers
- Connecting to individual FPC consoles
- Connecting to individual FPC CLIs
- Performing other operations on individual FPCs

- Managing individual FortiGate-7000 FIMs and FPMs

- Special management port numbers
- ** HA mode special management port numbers **
- Managing individual FIMs and FPMs from the CLI
- Connecting to individual FIM and FPM CLIs of the secondary FortiGate-7000 in an HA configuration

- Upgrade information

- HA graceful upgrade to FortiOS 6.0.6
- Other supported upgrade paths
- Manually deleting IPsec VPN load balancing flow rules
- About FortiGate-6000 firmware upgrades
- About FortiGate-7000 firmware upgrades

- Product integration and support

- FortiGate-6000 6.0.6 special features and limitations
- FortiGate-7000 6.0.6 special features and limitations
- Maximum values

- Resolved issues
- Known issues
- Change log

6.0.6 ** 6.4.2 6.2.7 6.2.6 6.2.4 6.2.3 6.0.12 6.0.10 6.0.9 6.0.8 6.0.6 6.0.4 5.6.12 5.6.11 5.6.7 5.6.6 5.4.10 5.4.9

## HA mode special management port numbers

In HA mode, you use the same special port numbers to connect to FIMs and FPMs in chassis 1 (chassis ID = 1) and different special port numbers to connect to FIMs and FPMs in chassis 2 (chassis ID = 2):

###### FortiGate-7000 HA special management port numbers

| Chassis and Slot Number | Slot Address | HTTP (80) | HTTPS (443) | Telnet (23) | SSH (22) | SNMP (161)
| Ch1 slot 3 | FPM03 | 8005 | 44303 | 2303 | 2203 | 16103
| Ch1 slot 1 | FIM01 | 8003 | 44301 | 2301 | 2201 | 16101
| Ch1 slot 2 | FIM02 | 8002 | 44302 | 2302 | 2202 | 16102
| Ch1 slot 4 | FPM04 | 8004 | 44304 | 2304 | 2204 | 16104
| Ch2 slot 3 | FPM03 | 8005 | 44323 | 2323 | 2223 | 16123
| Ch2 slot 1 | FIM01 | 8003 | 44321 | 2321 | 2221 | 16121
| Ch2 slot 2 | FIM02 | 8002 | 44322 | 2322 | 2222 | 16122
| Ch2 slot 4 | FPM04 | 8004 | 44324 | 2324 | 2224 | 16124 HA mode special management port numbers FortiGate-7000 HA special management port numbers

## HA mode special management port numbers

In HA mode, you use the same special port numbers to connect to FIMs and FPMs in chassis 1 (chassis ID = 1) and different special port numbers to connect to FIMs and FPMs in chassis 2 (chassis ID = 2):

###### FortiGate-7000 HA special management port numbers

| Chassis and Slot Number | Slot Address | HTTP (80) | HTTPS (443) | Telnet (23) | SSH (22) | SNMP (161)
| Ch1 slot 3 | FPM03 | 8005 | 44303 | 2303 | 2203 | 16103
| Ch1 slot 1 | FIM01 | 8003 | 44301 | 2301 | 2201 | 16101
| Ch1 slot 2 | FIM02 | 8002 | 44302 | 2302 | 2202 | 16102
| Ch1 slot 4 | FPM04 | 8004 | 44304 | 2304 | 2204 | 16104
| Ch2 slot 3 | FPM03 | 8005 | 44323 | 2323 | 2223 | 16123
| Ch2 slot 1 | FIM01 | 8003 | 44321 | 2321 | 2221 | 16121
| Ch2 slot 2 | FIM02 | 8002 | 44322 | 2322 | 2222 | 16122
| Ch2 slot 4 | FPM04 | 8004 | 44324 | 2324 | 2224 | 16124
