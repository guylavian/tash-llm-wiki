Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/WindowsServerDocs/administration/server-core/server-core-roles-and-services.md)

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Roles, Role Services, and Features included in Windows Server - Server Core

- Applies to: ✅ [Windows Server 2025](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2022](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2019](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows Server 2016](https://learn.microsoft.com/windows-server/get-started/windows-server-release-info), ✅ [Windows 11](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client), ✅ [Windows 10](https://learn.microsoft.com/windows/release-health/supported-versions-windows-client)

This article describes the roles, role services, and features available in the Server Core installation option of Windows Server. This information can help you determine if the Server Core option suits your environment. Given the extensive list, you might want to search for a specific role or feature. If your search doesn't yield results, it means that particular role or feature isn't included in Server Core.

For example, if you search for **Remote Desktop Session Host**, you won't find it on this page. That's because the RD Session Host is **not** included in the Server Core image. Proceed to the following section to see what's included in Server Core builds.

- Roles
- Role services
- Features

The Server Core installation option includes the following server roles.

| Role | Name | Installed by default?
| Active Directory Certificate Services | AD-Certificate | N
| Active Directory Domain Services | AD-Domain-Services | N
| Active Directory Federation Services | ADFS-Federation | N
| Active Directory Lightweight Directory Services | ADLDS | N
| Active Directory Rights Management Services | ADRMS | N
| Device Health Attestation | DeviceHealthAttestationService | N
| DHCP Server | DHCP | N
| DNS Server | DNS | N
| File and Storage Services | FileAndStorage-Services | Y
| Host Guardian Service | HostGuardianServiceRole | N
| Hyper-V | Hyper-V | N
| Print and Document Services | Print-Services | N
| Remote Access | RemoteAccess | N
| Remote Desktop Services | Remote-Desktop-Services | N
| Volume Activation Services | VolumeActivation | N
| Web Server IIS | Web-Server | N
| Windows Server Essentials Experience | ServerEssentialsRole | N
| Windows Server Update Services | UpdateServices | N

## See also

- Roles, Role Services, and Features not in Windows Server - Server Core

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2025-03-12
