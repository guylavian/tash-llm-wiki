---
title: "Microsoft Store apps - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-manage-apps-from-the-windows-store-for-business-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/manage-apps-from-the-windows-store-for-business?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Microsoft Store apps - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/manage-apps-from-the-windows-store-for-business?redirectedfrom=MSDN (capture: 2024-05-21, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/manage-apps-from-the-windows-store-for-business?redirectedfrom=MSDN (Microsoft Learn — Configuration Manager documentation, fetched 2024-05-21)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/apps/deploy-use/manage-apps-from-the-windows-store-for-business.md)

#### Share via

---

# Manage apps from the Microsoft Store for Business and Education with Configuration Manager

- Article
- 04/11/2023
-

Important

Starting in November 2021, this feature of Configuration Manager is deprecated. For more information, see [Update to Intune integration with the Microsoft Store on Windows](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/update-to-endpoint-manager-integration-with-the-microsoft-store/bc-p/3592470).

The Microsoft Store for Business and Education is where you find and acquire Windows apps for your organization. When you connect the store to Configuration Manager, you then synchronize the list of apps you've acquired. View these apps in the Configuration Manager console, and deploy them like you deploy any other app.

## Online and offline apps

The Microsoft Store for Business and Education supports two types of app:

-

**Online**: This license type requires users and devices to connect to the store to get an app and its license. Devices running Windows 10 or later should be Microsoft Entra joined or Microsoft Entra hybrid joined. They can also be Microsoft Entra registered.

-

**Offline**: This type lets you cache apps and licenses to deploy directly within your on-premises network. Devices don't need to connect to the store or have a connection to the internet.

For more information, see the Microsoft Store for Business and Education overview.

### Summary of capabilities

Configuration Manager supports managing Microsoft Store for Business and Education apps on devices running Windows 10 or later with the Configuration Manager client. Configuration Manager offers the following capabilities for online and offline apps:

| Capability | Offline apps | Online apps
| Synchronize app data to Configuration Manager
(synchronization occurs every 24 hours) | Yes | Yes
| Create Configuration Manager applications from store apps | Yes | Yes
| Support for free apps from the store | Yes | Yes
| Support for paid apps from the store | No | YesNote 1
| Support required deployments to user or device collections | Yes | Yes
| Support available deployments to user or device collections | Yes | Yes
| Support line-of-business apps from the store | Yes | Yes
| Provision a store app for all users on a deviceNote 2 | Yes | Yes

#### Note 1: Online licensed apps version requirement

To deploy online licensed apps to Windows devices with the Configuration Manager client, they need to be running a supported version of Windows 10 or later.

#### Note 2: Provision Windows app packages for all users on a device

For more information, see Create Windows applications.

### Deploying online apps using the Microsoft Store for Business and Education to devices that run the Configuration Manager client

Before deploying Microsoft Store for Business and Education apps to devices that run the full Configuration Manager client, consider the following points:

-

For full functionality, devices need to be running a supported version of Windows 10 or later.

-

Register or join devices to the same Microsoft Entra tenant where you registered the Microsoft Store for Business and Education as a management tool.

-

When the local Administrator account signs in on the device, it can't access Microsoft Store for Business and Education apps.

-

Devices need a live internet connection to the Microsoft Store for Business and Education. For more information including proxy configuration, see Prerequisites.

## Set up synchronization

When you synchronize the list of Microsoft Store for Business and Education apps that your organization acquired, you see these apps in the Configuration Manager console.

Connect your Configuration Manager site to Microsoft Entra ID and the Microsoft Store for Business and Education. For more information and details of this process, see Configure Azure services. Create a connection to the **Microsoft Store for Business** service.

Make sure the service connection point and targeted devices can access the cloud service. For more information, see Prerequisites for Microsoft Store for Business and Education - Proxy configuration.

### Supplemental information and configuration

On the **App** page of the Azure Services Wizard, first configure the **Azure environment** and **Web app**. Then read the **More Information** section at the bottom of the page. This information includes the following other actions in the Microsoft Store for Business and Education portal:

-

Configure Configuration Manager as the store management tool. For more information, see Configure management provider.

-

Enable support for offline licensed apps. For more information, see Distribute offline apps.

-

Acquire at least one app. For more information, see Find and acquire apps.

On the **Configurations** page of the Azure Services Wizard, specify the following information:

-

**Path to Microsoft Store for Business app content storage**: Specify a shared network path, including a folder. For example, `\\server\share\folder`. When the site server syncs with the store, it caches content in this location. When you create an application in Configuration Manager, the site server copies the app content from this local cache to the site's content library.

-

**Selected languages**: Select the languages to sync from the store and display to users in Software Center. For example, if the user configures Windows for German, then Software Center shows German strings for the store app. This behavior requires that language to be synchronized, and to exist for the specific application.

-

**Default language**: If the user's language is unavailable, select a default language to use.

Note

Configuration Manager doesn't synchronize the app icon from the store. If you need an icon to display for this app in Software Center, manually add it in the app properties. For more information, see Manually specify application information.

## Create and deploy the app

After synchronization, create and deploy the Microsoft Store for Business and Education apps similar to any other Configuration Manager application.

1.

In the **Software Library** workspace of the Configuration Manager console, expand **Application Management**, then select the **License Information for Store Apps** node.

2.

Choose the app you want to deploy, then select **Create Application** in the ribbon.

The site creates a Configuration Manager application containing the Microsoft Store for Business and Education app.

Then deploy and monitor this application as you would any other Configuration Manager application. For more information, see the following articles:

- Deploy applications
- Monitor applications from the console

## Manage the app

In the **Software Library** workspace, expand **Application Management**, then select the **License Information for Store Apps** node.

For each store app you manage, view the following information about the app:

- App name
- App platform
- The number of licenses for the app that you own
- The number of available licenses

After deploying online apps, any updates to that app come directly from the Microsoft Store. Furthermore, Configuration Manager doesn't check version compliance of online apps, just that Windows reports the app as installed.

When deploying offline apps to Windows devices with the Configuration Manager client, don't allow users to update applications external to Configuration Manager deployments. Control of updates to offline apps is especially important in multi-user environments such as classrooms. One option to disable the Microsoft Store is by using group policy.

After the Microsoft Store for Business and Education administrator acquires an offline app, don't publish the app to users via the store. This configuration makes sure that users can't install or update online. Users only receive offline app updates via Configuration Manager.

## Next steps

Troubleshoot the Microsoft Store for Business and Education integration with Configuration Manager

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)

## Feedback

Coming soon: Throughout 2024 we will be phasing out GitHub Issues as the feedback mechanism for content and replacing it with a new feedback system. For more information see: [https://aka.ms/ContentUserFeedback](https://aka.ms/ContentUserFeedback).

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com//issues)
