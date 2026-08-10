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

# show services application-identification counter

## Syntax

## Description

Display application identification (APPID) counter statistics.

## Options

| `interface interface-name` |

Display the specified services interfaces to query.

## Required Privilege Level

view

## Output Fields

Table 1 lists the output fields for the `show services application-identification counter` command. Output fields are listed in the approximate order in which they appear.

Table 1: show services application-identification counter Output Fields
|

Field Name

|

Field Description

|

`pic`

|

PIC number.

|

`Total sessions`

|

Total number of sessions.

|

`Total identified sessions`

|

Total number of identified sessions.

|

`Total unidentified sessions`

|

Total number of unidentified sessions.

|

`Total identified-by-address sessions`

|

Number of sessions identified by address.

|

`Total unidentified-by-address sessions`

|

Number of sessions not identified by address.

|

`Total identified-by-port sessions`

|

Number of sessions identified by port.

|

`Total unidentified-by-port sessions`

|

Number of sessions not identified by port.

|

`Total identified-by-icmp sessions`

|

Number of sessions identified by ICMP.

|

`Total unidentified-by-icmp sessions`

|

Number of sessions not identified by ICMP.

|

`Total identified-by-ip-protocol sessions`

|

Number of sessions identified by IP protocol.

|

`Total unidentified-by-ip-protocol sessions`

|

Number of sessions not identified by IP protocol.

|

`Total identified-by-signature sessions`

|

Number of sessions identified by signature.

|

`Total unidentified-by-signature sessions`

|

Number of sessions not identified by signature.

|

`Total unspecified encrypted sessions`

|

Number of encrypted sessions not specified by normal processes.

|

`Total encrypted P2P sessions`

|

Number of encrypted point-to-point sessions.

|

`Total application system cache hits`

|

Number of sessions found in the application system cache.

|

`Total application system cache misses`

|

Number of sessions not found in the application system cache.

|

`Total identified-by-protocol sessions`

|

Number of sessions identified by protocol.

|

`Total unidentified-by-protocol sessions`

|

Number of sessions not identified by protocol.

## Sample Output

- show services application-identification counter
- show services application-identification counter

### show services application-identification counter

### show services application-identification counter

## Release Information

Command introduced in Junos OS Release 9.5.

`interface` option added in Junos OS Release 10.1.
