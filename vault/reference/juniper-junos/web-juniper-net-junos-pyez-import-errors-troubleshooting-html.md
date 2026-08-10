---
title: "Troubleshoot jnpr.junos Import Errors | Junos PyEZ | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-junos-pyez-import-errors-troubleshooting-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-import-errors-troubleshooting.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Problem - Cause - Solution Troubleshoot jnpr.junos Import Errors Problem Description Python generates an error message that the `jnpr.junos` module was not found."
---

# Troubleshoot jnpr.junos Import Errors | Junos PyEZ | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-import-errors-troubleshooting.html (capture: 2026-06-09, via wayback).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-import-errors-troubleshooting.html (Juniper Junos OS documentation, fetched 2026-06-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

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
