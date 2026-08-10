---
title: "file | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-file-edit-system-services-lpdf-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/file-edit-system-services-lpdf.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Syntax - Hierarchy Level - Description - Options - Required Privilege Level - Release Information file Syntax Hierarchy Level Description Specify a file to which"
---

# file | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/file-edit-system-services-lpdf.html (capture: 2026-06-10, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/appaware-services/topics/ref/statement/file-edit-system-services-lpdf.html (Juniper Junos OS documentation, fetched 2026-06-10)`. Prefer a vendor/RH ground-truth source for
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

# file

## Syntax

## Hierarchy Level

## Description

Specify a file to which statistics records are exported and the format that is exported.

## Options

`archive-sites [url]`—Use one or more of the specified destinations for archiving data.

`file-name`—Name of the file to receive the statistics data output.

`files file-number`—(Optional) Use the specified maximum number of accounting files.

-

**Range: **3 through 1000 files

-

**Default: **3 files

If you specify a maximum number of files, you also must specify a maximum file size with the `size` option.

`size bytes`—(Optional) Use the specified maximum size of each trace file, in kilobytes (KB), megabytes (MB), or gigabytes (GB).

-

**Syntax: **`xk` to specify KB, `xm` to specify MB, or `xg` to specify GB

-

**Range: **262144 through 1073741824 or the maximum file size supported on your system

If you specify a maximum file size, you also must specify a maximum number of trace files with the `files` option.

`transfer-interval minutes`—Use the specified frequency at which to transfer files to archive sites, in minutes.

## Required Privilege Level

interface—To view this statement in the configuration.

interface-control—To add this statement to the configuration.

## Release Information

Statement introduced in Junos OS Release 10.0.

### Related Documentation

- Configuring Statistics Profiles
