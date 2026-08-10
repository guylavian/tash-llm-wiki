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

# show services application-identification application-system-cache

## Syntax

## Description

Display the database of cached values stored by the application identification (APPID) system.

Note:

The `show services application-identification application-system-cache` command gives the information only when the application identifier (AI) is matched with the signature.

## Options

| `interface interface-name` |

Display the specified services interfaces to query.

## Required Privilege Level

view

## Output Fields

Table 1 lists the output fields for the `show services application-identification application-system-cache` command. Output fields are listed in the approximate order in which they appear.

Table 1: show services application-identification application-system-cache Output Fields
|

Field Name

|

Field Description

|

Level of Output

|

`IP address`

|

IP address.

|

All levels

|

`Port`

|

Port number.

|

All levels

|

`Protocol`

|

Protocol name.

|

All levels

|

`Application`

|

Application number.

|

All levels

|

`CPU`

|

CPU number

|

All levels

## Sample Output

### show services application-identification application-system-cache

## Release Information

Command introduced in Junos OS Release 9.5.

`interface` option added in Junos OS Release 10.1.
