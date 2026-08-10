---
title: "import diskshadow | Microsoft Learn"
type: reference
domain: windows-server
slug: web-learn-microsoft-com-import
tier: reference
source: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/import
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/import.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this p"
---

# import diskshadow | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/import (capture: 2026-04-22, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/import (Microsoft Learn — Windows Server documentation, fetched 2026-04-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/windows-commands/import.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# import (diskshadow)

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Azure Local 2311.2 and later](https://learn.microsoft.com/azure/azure-local/release-information-23h2)

Imports a transportable shadow copy from a loaded metadata file into the system.

>

[IMPORTANT] Before you can use this command, you must use the load metadata command to load a DiskShadow metadata file.

## Syntax

```
import

```

#### Remarks

- Transportable shadow copies aren't stored on the system immediately. Their details are stored in a Backup Components Document XML file, which DiskShadow automatically requests and saves in a .cab metadata file in the working directory. Use the set metadata command to change the path and name of this XML file.

## Examples

The following is a sample DiskShadow script that demonstrates the use of the **import** command:

```
#Sample DiskShadow script demonstrating IMPORT
SET CONTEXT PERSISTENT
SET CONTEXT TRANSPORTABLE
SET METADATA transHWshadow_p.cab
#P: is the volume supported by the Hardware Shadow Copy provider
ADD VOLUME P:
CREATE
END BACKUP
#The (transportable) shadow copy is not in the system yet.
#You can reset or exit now if you wish.

LOAD METADATA transHWshadow_p.cab
IMPORT
#The shadow copy will now be loaded into the system.

```

## Related links

-

Command-Line Syntax Key

-

diskshadow command

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2023-02-03
