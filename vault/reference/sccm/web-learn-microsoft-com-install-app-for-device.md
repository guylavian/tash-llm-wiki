---
title: "Install applications for a device - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-install-app-for-device
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/install-app-for-device
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Install applications for a device - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/install-app-for-device (capture: 2024-02-29, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/install-app-for-device (Microsoft Learn — Configuration Manager documentation, fetched 2024-02-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/apps/deploy-use/install-app-for-device.md)

# Install applications for a device

- Article
- 10/04/2022
-

From the Configuration Manager console you can install applications to a device in real time. This feature can help reduce the need for separate collections for every application.

Note

Starting in version 2111, this behavior also supports application groups. When this article refers to an *application*, it also applies to app groups.

## Prerequisites

-

Enable the optional feature **Approve application requests for users per device**.

-

Deploy the application as *Available* to a device collection.

-

On the **Deployment Settings** page of the deployment wizard, select the following option: **An administrator must approve a request for this application on the device**.

Note

With these deployment settings, no policy is sent to the client. The app isn't shown as available in Software Center, and a user can't install the app with this deployment. After you use this action to install the app, the user can run it, and see its installation status in Software Center.

-

Your user account needs the following permissions:

-

**Application**: Read, Approve

-

**Collection**: Read, Read Resource, Modify Resource, View Collected File

For example, the **Application Administrator** built-in role has these permissions.

Tip

In a hierarchy, wait for application and deployment information to replicate to the primary site to which the target client is assigned.

## Process

1.

In the Configuration Manager console, go to the **Assets and Compliance** workspace, and select the **Devices** node. Select the target device, and then select the **Install application** action in the ribbon. Starting in version 2111, select the **Install Application Group** action for an app group.

2.

Select one or more applications from the list. The list only shows applications that you already deployed with the prerequisite settings.

This action triggers the installation of the selected pre-deployed applications on the device.

To see status of the approval request, in the **Software Library** workspace, expand **Application Management**, and select the **Application Requests** node.

Monitor the app installation the same as usual in the **Deployments** node of the **Monitoring** workspace.

## See also

Approve applications

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)

## Feedback

Coming soon: Throughout 2024 we will be phasing out GitHub Issues as the feedback mechanism for content and replacing it with a new feedback system. For more information see: [https://aka.ms/ContentUserFeedback](https://aka.ms/ContentUserFeedback).

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com//issues)
