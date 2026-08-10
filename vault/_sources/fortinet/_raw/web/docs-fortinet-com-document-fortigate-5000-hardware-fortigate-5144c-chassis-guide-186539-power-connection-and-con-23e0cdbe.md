# Power connection and configuration

# Power connection and configuration

The FortiGate-5144C chassis is designed to be installed in a Telecom data center or similar location that has available -48VDC power fed from a listed circuit breaker (also called battery power or main DC power). Fortinet expects that most FortiGate-5144C customers will be installing their chassis in a location that is already equipped with a -48VDC power system fed from a listed circuit breaker that provides power to existing networking or Telecom equipment. The FortiGate-5144C chassis is designed to be connected directly to this DC power system.

The FortiGate-5144C is rated at 48VDC 156A with 4x feeds up to 39A/feed. For each feed, the provision can be with one main breaker rated for 156A or more or four breakers rated at 40A. With a 20% margin, the main breaker should be rated for 187A. The four breakers for each feed should be rated for at least 46.8A. For full redundancy, a second set of identical breakers are needed for the second feed.

| |

The current rating is reduced to 138A if no RTM slots are used.

If DC power is not available you can use the FortiGate-5053B power converter shelf to convert AC to DC to supply DC power to the FortiGate-5144C chassis.

Fortinet supplies eight 4-ft. power cables with 8 AWG stranded wires and double-hole lugs: Black for -48VDC and red for RTN. These cables should only be used to connect the FortiGate-5144C PEMs to a FortiGate-5053B power convertor shelf if purchased with your FortiGate-5144C chassis. The double-hole lugs to be connected to the FortiGate-5144C PEMs should be covered with the supplied clear PEM terminal protection covers before energizing the power system. If the power cable length needs to be significantly longer than 4 ft., higher gauge wires should be considered.

If you are connecting your chassis to a local DC power source, use cables that meet your local wiring codes. To connect the wires to the FortiGate-5144C PEMs use 5/8-inch double-hole lugs with suitable for the DC cables used, such as Thomas & Betts PN 54850BE.

Green 8 AWG wires are recommended for ground connections (not supplied with the chassis).

## FortiGate-5144C chassis power level requirements

This section provides some basic guidelines for determining the power requirements of your FortiGate-5144C chassis. Actual requirements may vary depending on your installation requirements. Contact Fortinet Support if you need more information.

The base FortiGate-5144C chassis (empty, with four fan trays, one shelf manager, and four PEMs installed and operating with the fans running at full speed) requires a maximum of 1000 W. Each chassis slot can supply up to 400 W. You can use these numbers to estimate the power requirement for a chassis configuration.

###### Example: power for a chassis with 5 boards

For example, the power requirement for a FortiGate-5144C chassis with FortiGate-5000 series boards in five slots would be:

1000W + (400W * 5) = 3000W

###### Example: power for a fully-loaded chassis (14 boards)

The power requirement for a fully loaded FortiGate-5144C chassis with boards in all 14 slots would be:

1000W + (400W * 14) = 6600W

## Connecting the FortiGate-5144C chassis to DC power and ground

The chassis includes two redundant power feeds (Feed A and Feed B) which provide power to all chassis slots and components. Each power feed includes two power entry modules (PEMs).

To power the chassis you need to connect the PEMs in Feed A to a -48VDC/-60VDC power source. For redundant power you can also connect the PEMs in Feed B to a -48VDC/-60VDC power source.

| | Each PEM includes a Reverse Voltage LED that lights if you have reversed the polarity when connecting power.

###### FortiGate-5144C power Feeds, PEMs, and ground connector

Each PEM includes two input feeds (feed 1 and feed 2). Each of these input feeds includes two -48VDC/-60 VDC connectors (labeled -) and two return connectors (labeled +). Each input feed is a separate power channel that includes its own 30A fuse. Each power channel provides power to a different set of chassis components. All terminals of each input feed should be connected to a single -48VDC power source with a listed circuit breaker.

###### Power segmentation for Feed A and Feed B

| PEM | Input Feed | Channel | Physical Component | Logical Slot
| PEM 1/3 | 1 | 1 | Slot 1, Slot 2 | Slot 13, Slot 11
| 2 | Slot 3, Slot 4 | Slot 9, Slot 7
| 2 | 3 | Slot 5, Slot 6 | Slot 5, Slot 3
| 4 | Slot 7, Fan Tray 1, Fan Tray 2, Shelf Manager 1 | Slot 1
| PEM 2/4 | 1 | 1 | Slot 8, Slot 9 | Slot 2, Slot 4
| 2 | Slot 10, Slot 11 | Slot 6, Slot 8
| 2 | 3 | Slot 13, Slot 14 | Slot 12, Slot 14
| 4 | Slot 12, Fan Tray 3, Fan Tray 4, Shelf Manager 2 | Slot 10

To connect the FortiGate-5144C PEMs to DC power you must use power connectors and wires that comply with the local electrical wiring code and the requirements of the facility in which you are installing the FortiGate-5144C chassis.

The PEMs are hot-swappable, which means if both power feeds are connected you can remove and replace a defective PEM while the chassis is operating. It is not necessary to notify the software or reset the system power to remove a PEM. You can add, remove, or replace a second PEM without interrupting FortiGate-5144C operation.

### Crimping guidelines

To connect the PEMs to data center power you should use 8 AWG or larger wires depending on the wire length and the power requirements of your chassis. The ends of these wires must be fitted with 5/8-inch double-hole lugs suitable the DC cables used, such as Thomas & Betts PN 54850BE. Use the following information to crimp and prepare these wires.

| | Do not crimp energized wires.

Follow these crimping guidelines:

- Strip the insulation from cable. Be careful not to nick cable strands which may later result in stands breaking
- Cable end should be clean: wire brush or clean with emery cloth if necessary. Insert cable into connector until it stops. The insertion length must approximate the stripped length of cable
- Insert connector in die and compress between the markings beginning near the tongue of the connector. Using the wrong installing die may result in a defective connection.
- After crimping, remove all sharp edges, flash or burrs.

## Connecting FortiGate-5144C power feeds to DC power

The following procedure describes how to connect the PEMs in a FortiGate-5144C power feed to DC power. Repeat this procedure to connect each power feed.

| | Eight DC cables are required for the PEMs in a feed (and all terminals of e ach polarity should be used). The supplied clear terminal protection covers must be installed on all PEMs before they are energized.

###### Connecting Feed A PEM1 and PEM2 or Feed B PEM3 and PEM4 to DC power

###### FortiGate-5144C PEM LEDs

| LED | State | Description
| ACTIVE | Solid Green | Normal operation.
| OOS (Out of Service) | Off | Normal Operation.
| Solid Red | Out of Service.
| H/S (Hot Swap) | Off | Normal operation.
| Blinking Blue | The PEM is shutting down in preparation for being removed from the chassis.
| Blue | The PEM can be removed from the chassis.
| REV. VOLT FEED 1 REV. VOLT FEED 2 (Reverse Voltage for feed 1 and feed 2) | Off | Normal operation
| Solid Red | Feed input voltage polarity reversed.
| FUSE MONITOR CH1 to CH8 (Fuses for power channels 1 to 8) | Off | Normal operation.
| Red | One or both fuses blown or absent.

You need the following equipment to connect the primary FortiGate-5144C PEMs to DC power:

- An electrostatic discharge (ESD) preventive wrist strap with connection cord.
- Four black 8 AWG stranded wires labeled -48V with attached 5/8-inch listed closed loop double-hole lugs suitable for the DC cables used, such as Thomas & Betts PN 54850BE.
- Four red 8 AWG stranded wires labeled RTN with attached 5/8-inch listed closed loop double-hole lugs suitable for he DC cables used, such as Thomas & Betts PN 54850BE.

###### To connect the PEMs in a power feed to DC power

1. Attach the ESD wrist strap to your wrist and to an ESD socket or to a bare metal surface on the chassis or frame.
2. Make sure that the PEMs and power cords are not energized.
3. Remove the PEM terminal covers.
4. Remove the first set of nuts and lock washers from the connectors on each PEM.
5. Connect black -48V power wires from the DC power source to the connectors on the PEMs labeled - using double-hole lugs. Install each double-hole lug vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
6. Connect red RTN power wires from your location’s RTN terminal to the connectors on the PEMs labeled + using double-hole lugs. Install each double-hole lug vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
7. Install previously removed nuts and washers to secure the connectors.
8. Make sure the power wires are secured using tie wraps if required.
9. If required, label the black wires -48V.
10. If required, label the red wires RTN.
11. Install the PEM terminal covers.

## Connecting the FortiGate-5144C chassis to ground

The FortiGate-5144C chassis includes a ground terminal on the rear the bottom of the FortiGate-5144C back panel. The ground terminal provides two connectors to be used with a double-holed lug such as Thomas & Betts PN 54850BE. This connector must be connected to a local ground connection.

You need the following equipment to connect the FortiGate-5144C chassis to ground:

- An electrostatic discharge (ESD) preventive wrist strap with connection cord.
- One green 8 AWG stranded wire with listed closed loop double-hole lug suitable for minimum 8 AWG copper wire, such as Thomas & Betts PN 54850BE.

###### Connecting a FortiGate-5144C chassis to ground

###### To connect the FortiGate-5144C chassis to ground

1. Attach the ESD wrist strap to your wrist and to an ESD socket or to a bare metal surface on the chassis or frame.
2. Make sure that the chassis and ground wire are not energized.
3. Connect the green ground wire from the local ground to the ground connector on the FortiGate-5144C chassis.
4. Secure the ground wire to the chassis.
5. Optionally label the wire GND.

## FortiGate-5053B power supply shelf and PSU-5000B power supplies

If DC power is not available at your location, you can use the FortiGate-5053B 1U 19-inch rack mount power supply shelf with PSU-5000B hot swappable power supplies to convert AC power to DC power. These components are not supplied with the FortiGate-5144C chassis and must be purchased separately.

###### FortiGate-5053B power supply shelf with four PSU-5000B power supplies

In addition to adding multiple FortiGate-5053B power supply shelves for additional power, you can also pair a FortiGate-5053B with a FortiGate-5053B-LC power supply shelf. The LC unit can also include up to four PSU but does not include an edge controller. Instead, both FortiGate-5053B power supply shelves are managed by one edge controller.

###### FortiGate-5053B and 5053B-LC power supply shelves

You can install multiple power supply shelves and multiple power supplies to provide additional power and for redundancy.

For more information about the FortiGate-5053B power supply shelf see the *FortiGate-5053B Power Supply Shelf Guide*.

As already stated, Fortinet supplies eight 4-ft. power cables with 8 AWG stranded wires and double-hole lugs: Black for -48VDC and red for RTN. These cables should be used to connect the FortiGate-5144C PEMs to a FortiGate-5053B power supply shelf. If the power cable length needs to be significantly longer than 4 ft., higher gauge wires should be used.

The FortiGate-5053B power supply shelf can include up to four PSU-5000B power supplies. The power supply shelf can be connected to high line AC input (186-240VAC) or low line AC input (100-185VAC).

- When connected to high-line AC input, a single power supply can provide 2725W of DC power and a fully populated FortiGate-5053B power supply shelf can provide up to 10.9KW of DC power and 8175W of DC power with 3+1 redundancy with an output voltage of 54 VDC.
- When connected to low-line AC input a single power supply can provide 1200W of DC power and a fully populated FortiGate-5053B power supply shelf can provide up to 4800W of DC power and 3600W of DC power with 3+1 redundancy with an output voltage of 54 VDC.

When connected to low-line AC power a minimum of 6 PSU-5000B power supplies are required to power a fully loaded FortiGate-5144C chassis (that can require up to 6600W). Fortinet recommends the following low-line AC power configurations to provide power to a FortiGate-5144C chassis:

- Two FortiGate-5053B power supply shelves with a total of 8 PSU-5000Bs. One power supply shelf connects to chassis power Feed A and the other to Feed B providing 6+2 redundancy.
- A FortiGate-5053B and a FortiGate-5053B-L with a total of 8 PSU-5000Bs. One power supply shelf connects to chassis Feed A and the other to Feed B providing 6+2 redundancy.
- Two sets of a FortiGate-5053B and a FortiGate-5053B-L power supply shelves with a total 16 PSU-5000Bs powered from 2 different AC power feeds and connected to both Feed A and Feed B to provide added redundancy.

### Power requirement guidelines

This section provides some basic guidelines for determining the power requirements of your FortiGate-5144C chassis. Using these power requirements you can decide how many power supplies and power supply shelves you need. Actual requirements may vary depending on your installation requirements. Contact Fortinet Support if you need more information.

The base FortiGate-5144C chassis (empty, with four fans, one shelf manager, two shelf alarm modules and two PEMs installed and operating with the fans running at full speed) requires a maximum of 1000 W. Each chassis slot can supply up to 400 W. You can use these numbers to estimate the power requirement for a chassis configuration.

#### Example: power for a chassis with 5 boards

For example, the power requirement for a FortiGate-5144C chassis with FortiGate-5000 series boards in five slots would be:

1000W + (400W * 5) = 3000W

If you are using high-line AC power, one PSU-5000B produces 2725W. Powering a chassis with 5 boards would require one FortiGate-5053B power supply shelf connected to power feed A (PEM 1 and PEM 2). The power supply shelf would include two PSU-5000B units and produce a total of 5450W. You can add one more power supply for redundancy. If you want completely redundant power for the chassis you can connect a second FortiGate-5053B unit to power feed B (PEM 3 and PEM 4) and include two or three power supplies.

If you are using low-line AC power, one PSU-5000B produces 1200W. Powering a chassis with 5 boards would require one FortiGate-5053B power supply shelf connected to power feed A (PEM 1 and PEM 2). The power supply shelf would include three PSU-5000B units and produce a total of 8175W. You can add a fourth power supply for redundancy. If you want completely redundant power for the chassis you can connect a second FortiGate-5053B unit to power feed B (PEM 3 and PEM 4) and include three or four power supplies.

#### Example: power for a fully-loaded chassis (14 boards)

The power requirement for a fully loaded FortiGate-5144C chassis with boards in all 14 slots would be:

1000W + (400W * 14) = 6600W

If you are using high-line AC power, one PSU-5000B produces 2725W. Powering a chassis with 14 boards would require one FortiGate-5053B power supply shelf connected to power feed A (PEM 1 and PEM 2). The power supply shelf would include three PSU-5000B units and produce a total of 8175W. You can add a fourth power supply for redundancy. If you want completely redundant power for the chassis you can connect a second FortiGate-5053B unit to power feed B (PEM 3 and PEM 4) and include three or four power supplies.

A FortiGate-5053B with four low-line AC power PSU-5000Bs would produce a total of 4800W which is not enough power for a fully-loaded chassis. As described above you would require at least two low-line power supply shelves and 8 power supplies.

### Connecting a FortiGate-5144C chassis to the FortiGate-5053B power supply shelf

To use a FortiGate-5053B power supply shelf with the FortiGate-5144C chassis you need to make DC power connections between the primary FortiGate-5144C PEMs and the FortiGate-5053B power supply shelf. You also need to the connect the FortiGate-5144C chassis and the FortiGate-5053B power supply shelf to ground.

#### Connecting a FortiGate-5144C chassis to a single FortiGate-5053B power supply shelf

The following procedure describes how to connect power to the primary FortiGate-5144C PEMs using the FortiGate-5053B power supply shelf. You can repeat this procedure to connect the backup PEMs to a second FortiGate-5053B power supply shelf.

You need the following equipment:

- An electrostatic discharge (ESD) preventive wrist strap with connection cord.
- Four black 8 AWG stranded wires labeled -48V with attached Listed closed loop double-hole lugs suitable for minimum 8 AWG copper wire (supplied by Fortinet), such as Thomas & Betts PN 54850BE.
- Four red 8 AWG stranded wires labeled RTN with attached Listed closed loop double-hole lugs suitable for minimum 8 AWG copper wire, such as Thomas & Betts PN 54850BE.
- A FortiGate-5053B power supply shelf containing the required number of PSU-5000B power supplies and mounted in a rack near the FortiGate-5144C chassis.

###### To connect the FortiGate-5144C chassis to a FortiGate-5053B power supply shelf

| | The FortiGate-5053B power converter shelf should not be connected to AC power until specified in the following procedure.

1. Attach the ESD wrist strap to your wrist and to an ESD socket or to a bare metal surface on the chassis or frame.
2. Make sure that the PEMs, power supply shelf and DC power cable are not energized.
3. Remove the first set of nuts and lock washers from both connectors on the back of the FortiGate-5053B power supply shelf.
4. Connect four black -48V power wires to the connectors labeled NEG on the back of the FortiGate-5053B power supply shelf using the double-hole lug. Install each double-hole lug either horizontally or vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
5. Connect four red RTN power wires to the connectors labeled POS on the back of the FortiGate-5053B power supply shelf using the double-hole lug. Install each double-hole lug either horizontally or vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
6. Install previously removed nuts and washers to secure the connectors.
7. Cover the connectors with the connector covers on the back of the power supply shelf.
8. Select remove the first set of nuts and lock washers from the primary PEM connectors.
9. Connect the four black -48V power wires from the power supply shelf to the connectors on the primary FortiGate-5144C PEMs labeled - using the double-hole lug. Install each double-hole lug vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
10. Connect four red RTN power wires from the power supply shelf to the connectors on the primary FortiGate-5144C PEMs labeled + using the double-hole lug. Install each double-hole lug vertically. Do not apply torque of more than 3.8 Nm (33.62 lbf.in).
11.

Install previously removed nuts and washers to secure the connectors.

| | Eight DC cables are required for the primary PEMs (and all terminals of each polarity should be used). The lugs that connect to the FortiGate-5144C PEMs connect to one wire. The lugs that connect to the FortiGate-5053B power supply shelf connect to 2 wires allowing you to connect two wires to each FortiGate-5053B connector. If for any reason any of the PEM terminals are not used the unused terminals need to be covered with insulated material (or wrapped with electrical tape) as the exposed terminals are a shock hazard.
12. Make sure the power wires are secured to the chassis using tie wraps if required.
13. If required, label the black wires -48V.
14. If required, label the red wires RTN.
15. Install the PEM terminal covers.
16. Connect the FortiGate-5053B power supply shelf to AC power.

Only connect the power supplies that are installed in the FortiGate-5053B to AC power. For example, if your FortiGate-5053 includes two power supplies, the power supplies will be installed in slots 1 and 2. In this case you should only connect AC connectors 1 and 2 to AC power. If your power supply shelf contains four power supplies, connect all four AC in connectors to AC power.

###### Connecting Feed A PEM1 and PEM2 or Feed B PEM3 and PEM4 a FortiGate-5053B

### Connecting the FortiGate-5053B power supply shelf to ground

The FortiGate-5053B power supply shelf includes a ground terminal on the center of the back panel. The ground terminal provides two connectors to be used with a double-holed lug such as Thomas & Betts PN 54850BE. This connector must be connected to ground.

You need the following equipment to connect the FortiGate-5053B unit to ground:

- An electrostatic discharge (ESD) preventive wrist strap with connection cord.
- One green 8 AWG stranded wire with listed closed loop double-hole lug suitable for minimum 8 AWG copper wire, such as Thomas & Betts PN 54850BE.

###### Connecting a FortiGate-5053B power supply shelf to ground

###### To connect the FortiGate-5053B power supply shelf to ground

1. Attach the ESD wrist strap to your wrist and to an ESD socket or to a bare metal surface on the chassis or frame.
2. Make sure that the shelf and ground wire are not energized.
3. Connect the green ground wire from the site ground terminal to the ground connector on the power supply shelf.
4. Secure the ground wire as required.
5. Optionally label the wire GND.

## Turning on FortiGate-5144C chassis power

If you are using a power supply shelf, connect the power supply shelf to AC power and verify that it is operating correctly.

If you are using local DC power, turn on the power to the chassis according to the requirements of your local DC power system.

Once the FortiGate-5144C chassis is connected to DC power the chassis powers up. If the chassis is operating correctly, the LEDs on the connected PEM(s) and fans should be lit. As well, the LEDs on the FortiGate-5144C shelf manager and shelf alarm modules should be lit.

When the chassis first starts up you should also hear the cooling fans operating.

In addition, if any FortiGate-5000 series boards have been installed in the chassis they should power on and their front panel LEDs should indicate that they are starting up and operating normally.

Previous Next © 2025 [Fortinet, Inc.](https://fortinet.com) [Privacy Policy](https://www.fortinet.com/corporate/about-us/privacy) [Legal](https://www.fortinet.com/corporate/about-us/legal)
