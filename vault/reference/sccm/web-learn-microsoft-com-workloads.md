---
title: "Co-management workloads - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-workloads
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/comanage/workloads
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Co-management workloads - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/comanage/workloads (capture: 2025-03-13, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/comanage/workloads (Microsoft Learn — Configuration Manager documentation, fetched 2025-03-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/comanage/workloads.md)

---

#### Share via

---

# Co-management workloads

- Article
- 12/04/2024
-

You don't have to switch any of the workloads. When you're ready, you can switch them individually, several at once, or all at the same time. However, until you switch the workloads over to Intune, Configuration Manager continues to manage the workloads that you don't switch to Intune, along with all other features of Configuration Manager that co-management doesn't support.

If you switch a workload to Intune, but later change your mind, you can switch it back to Configuration Manager, although there might be an impact. For example, Windows and Office versions will remain at a later version if installed by Intune.

Co-management supports the following workloads:

-

Compliance policies

-

Windows Update policies

-

Resource access policies

-

Endpoint Protection

-

Device configuration

-

Office Click-to-Run apps

-

Client apps

## Compliance policies

Compliance policies define the rules and settings that a device must comply with to be considered compliant by Conditional Access policies. Also use compliance policies to monitor and remediate compliance issues with devices independently of Conditional Access. You can add evaluation of custom configuration baselines as a compliance policy assessment rule. For more information, see Include custom configuration baselines as part of compliance policy assessment.

For more information on the Intune feature, see Use compliance policies to set rules for devices you manage with Intune.

## Windows Update policies

Windows Update for Business policies let you configure deferral policies for Windows 10 or later feature updates or quality updates for Windows 10 or later devices managed directly by Windows Update for Business.

Note

To use Windows Autopatch with these devices, this workload needs to be managed by Intune. For more information, see Prerequisites for Windows Autopatch.

For more information on the Intune feature, see Manage Windows software updates in Intune.

## Resource access policies

Important

Starting in version 2203, these company resource access features of Configuration Manager and this co-management workload are no longer supported. For more information, see Frequently asked questions about resource access deprecation.

Resource access policies configure VPN, Wi-Fi, email, and certificate settings on devices.

For more information on the Intune feature, see Deploy resource access profiles.

Note

The resource access workload is also part of device configuration. These policies are managed by Intune when you switch the Device Configuration workload. Starting in version 2403, The resource access policies node is removed from console. Slider is mandated to Intune and upgrade is blocked if old policieis are still available.

## Endpoint Protection

The Endpoint Protection workload includes the Defender suite of protection features:

- Microsoft Defender Antivirus
- Microsoft Defender Application Guard
- Microsoft Defender SmartScreen
- Microsoft Defender for Endpoint (formally known as Windows Defender Advanced Threat Protection)
- Windows Defender Firewall
- Windows Encryption (also known as BitLocker)
- Windows Defender Exploit Guard
- Windows Defender Application Control
- Windows Defender Security Center

For more information on the Intune feature, see Windows 10 (and later) settings to protect devices using Intune.

Note

When you switch this workload, the Configuration Manager policies stay on the device until the Intune policies overwrite them. This behavior makes sure that the device still has protection policies during the transition.

The Endpoint Protection workload is also part of device configuration. The same behavior applies when you switch the Device Configuration workload.

When the Endpoint Protection workload resides with Intune, Windows Information Protection settings will apply from both Configuration Manager and Intune. Configuration Manager will continue to apply Windows Information Protection policy until the Device Configuration workload is moved to Intune.

The Microsoft Defender Antivirus settings that are part of the Device restrictions profile type for Intune Device configuration are not included in scope of the Endpoint protection slider. To manage Microsoft Defender Antivirus for co-managed devices with the endpoint protection slider enabled, use the new Antivirus policies in **Microsoft Intune admin center** > **Endpoint security** > **Antivirus**. The new policy type has new and improved options available, and support all of the same settings available in the Device restrictions profile.

The Windows Encryption feature includes BitLocker management. For more information on the behavior of this feature with co-management, see Deploy BitLocker management.

## Device configuration

The device configuration workload includes settings that you manage for devices in your organization. Switching this workload also moves the **Resource Access** and **Endpoint Protection** workloads.

You can still deploy settings from Configuration Manager to co-managed devices even though Intune is the device configuration authority. This exception might be used to configure settings that your organization requires but aren't yet available in Intune. Specify this exception on a Configuration Manager configuration baseline. Enable the option to **Always apply this baseline even for co-managed clients** when creating the baseline. You can change it later on the **General** tab of the properties of an existing baseline.

To use Windows Autopatch with these devices, this workload needs to be managed by Intune. For more information, see Prerequisites for Windows Autopatch.

For more information on the Intune feature, see Create a device profile in Microsoft Intune.

Note

A policy created from the settings catalog is controlled by the Device Configuration workload slider regardless of the contents of the policy.

When you switch the device configuration workload, it also includes policies for the Windows Information Protection feature. Only policies from Intune will apply once the Device Configuration workload is moved to Intune.

Note

In order to tattoo remove Endpoint protection settings, Device Configuration workload also needs to be switched.

## Office Click-to-Run apps

This workload manages Microsoft 365 Apps on co-managed devices.

-

After moving the workload, the app shows up in the **Company Portal** on the device

-

Office updates may take around 24 hours to show up on client unless the devices are restarted

-

There's a global condition that's added by default as a requirement to new Microsoft 365 applications. When you transition this workload, co-managed clients don't meet the requirement on the application. Then they don't install Microsoft 365 deployed via Configuration Manager. The global condition is named either:

- **Microsoft 365 apps managed by Microsoft Intune** (version 2111 or later)
- **Are Office 365 applications managed by Intune on the device** (version 2107 and earlier)

Updates can be managed using either of the following features:

- Use Update Channel and Target Version settings to update Microsoft 365 with Microsoft Intune Administrative Templates
- Manage Microsoft 365 Apps with Configuration Manager.

Note

To use Windows Autopatch with these devices, this workload needs to be managed by Intune. For more information, see Prerequisites for Windows Autopatch.

For more information on the Intune feature, see Add Microsoft 365 apps to Windows devices with Microsoft Intune.

## Client apps

Tip

This feature may appear in the list of features as **Mobile apps for co-managed devices**.

Use Intune to manage client apps and PowerShell scripts on co-managed Windows 10 or later devices. After you transition this workload, any available apps deployed from Intune are available in the Company Portal. Apps that you deploy from Configuration Manager are available in Software Center.

For more information on the Intune feature, see What is Microsoft Intune app management?

Note

In Windows 10 version 1903 and later, PowerShell scripts still run on co-managed devices even if you haven't switched the **Client Apps** workload to Intune.

When you enable Microsoft Connected Cache on your Configuration Manager distribution points, they can serve Microsoft Intune Win32 apps to co-managed clients. For more information, see Microsoft Connected Cache with Configuration Manager.

For example, if you wish to deploy the new Store applications (winget) via Microsoft Intune, you need to switch this workload.

## Diagram for app workloads

Tip

You can configure the Company Portal to also show Configuration Manager apps. If you change this app portal experience, it changes the behaviors described in the above diagram. For more information, see Use the Company Portal app on co-managed devices.

## Next steps

How to switch workloads

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)
