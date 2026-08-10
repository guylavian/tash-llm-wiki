Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Problem

-

Cause

-

Solution

# Troubleshoot jnpr.junos Import Errors

## Problem

### Description

Python generates an error message that the `jnpr.junos` module was not found. For example:

## Cause

The Juniper Networks Junos PyEZ Python library must be installed before importing the package and using it to perform operations on Junos devices.

## Solution

Install Junos PyEZ on the configuration management server and update any necessary environment variables. For installation instructions, see Install Junos PyEZ.

To verify that Junos PyEZ is successfully installed, start Python and import the `jnpr.junos` package.

If the `jnpr.junos` package is successfully imported and there is no error message, then Junos PyEZ is correctly installed.

### Related Documentation

- Install Junos PyEZ
- Junos PyEZ Modules Overview
