---
title: "traceoptions (Services Local Policy Decision Function) | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-traceoptions-edit-services-local-policy-decision-function-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/traceoptions-edit-services-local-policy-decision-function.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Hierarchy Level - Description - Options - Required Privilege Level - Release Information traceoptions (Services Local Policy Decision Function) Syntax Hi"
---

# traceoptions (Services Local Policy Decision Function) | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/traceoptions-edit-services-local-policy-decision-function.html (capture: 2026-07-11, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/traceoptions-edit-services-local-policy-decision-function.html (Juniper Junos OS documentation, fetched 2026-07-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Syntax

-

Hierarchy Level

-

Description

-

Options

-

Required Privilege Level

-

Release Information

# traceoptions (Services Local Policy Decision Function)

## Syntax

## Hierarchy Level

## Description

Configure local policy decision function (L-PDF) tracing options.

## Options

`file filename`—Use the specified file to receive the output of the tracing operation. Enclose the name within quotation marks. All files are placed in the directory /var/log.

`files number`—(Optional) Use the specified maximum number of trace files. When a trace file named `trace-file` reaches its maximum size, it is renamed `trace-file.0`, then `trace-file.1`, and so on, until the maximum number of trace files is reached. Then the oldest trace file is overwritten.

-

**Range: **2 through 1000 files

-

**Default: **2 files

If you specify a maximum number of files, you also must specify a maximum file size with the `size` option.

`flag`—Tracing operation to perform. To specify more than one flag, include multiple `flag` statements.

-

`all`—Everything

-

`configuration`—Configuration traces

-

`database`—Database traces

-

`general`—Miscellaneous traces

-

`gres`—Graceful Routing Engine switchover (GRES) traces

-

`ptsp-statistics`—PTSP statistics traces

-

`rtsock`—Routing socket traces

-

`statistics`—Statistics traces

-

`subscriber`—Subscriber traces

`no-remote-trace`—Disable remote tracing.

`size size`—(Optional) Use the specified maximum size of each trace file, in kilobytes (KB), megabytes (MB), or gigabytes (GB). When a trace file named `trace-file` reaches this size, it is renamed `trace-file.0`. When the `trace-file` again reaches its maximum size, `trace-file.0` is renamed `trace-file.1` and `trace-file` is renamed `trace-file.0`. This renaming scheme continues until the maximum number of trace files is reached. Then the oldest trace file is overwritten.

-

**Syntax: **`xk` to specify KB, `xm` to specify MB, or `xg` to specify GB

-

**Range: **10,240 through 1,073,741,824 or the maximum file size supported on your system

If you specify a maximum file size, you also must specify a maximum number of trace files with the `files` option.

## Required Privilege Level

routing and trace—To view this statement in the configuration.

routing-control and trace-control—To add this statement to the configuration.

## Release Information

Statement introduced in Junos OS Release 9.5.

### Related Documentation

- Tracing L-PDF Operations
