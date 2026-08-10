Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Syntax

-

Description

-

Options

-

Required Privilege Level

-

Output Fields

-

Sample Output

-

Release Information

# show services local-policy-decision-function statistics

## Syntax

## Description

Display local-policy-decision-function (L-PDF) statistics.

## Options

| `interface interface-name` |

Display L-PDF statistics for the specified interface only.

| `subscriber subscriber-name` |

Display L-PDF statistics for the specified subscriber only.

## Required Privilege Level

view

## Output Fields

Table 1 lists the output fields for the `show services local-policy-decision-function statistics` command. Output fields are listed in the approximate order in which they appear.

Table 1: show services local-policy-decision-function statistics Output Fields
|

Field Name

|

Field Description

|

`Interface`

|

Interface name.

|

`service-set`

|

Service set name.

|

`service-set-interface`

|

Service set interface name.

|

`Application group`

|

Application group identifier.

|

`Application `

|

Application name.

|

`Packets in`

|

Number of ingress packets.

|

`Bytes in`

|

Number of ingress bytes.

|

`Packets out`

|

Number of egress packets.

|

`Bytes out`

|

Number of egress bytes.

## Sample Output

- show services local-policy-decision-function statistics interface
- show services local-policy-decision-function statistics subscriber

### show services local-policy-decision-function statistics interface

### show services local-policy-decision-function statistics subscriber

## Release Information

Command introduced in Junos OS Release 9.5.
