---
title: "Simulate application deployments - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-simulate-application-deployments
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/simulate-application-deployments
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Simulate application deployments - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/simulate-application-deployments (capture: 2022-10-07, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/simulate-application-deployments (Microsoft Learn — Configuration Manager documentation, fetched 2022-10-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English Feedback [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/apps/deploy-use/simulate-application-deployments.md)

# Simulate application deployments with Configuration Manager

- Article
- 10/04/2022
- 2 minutes to read
-

*Applies to: Configuration Manager (current branch)*

You can use simulated deployments to test an application deployment without installing or uninstalling the application. A simulated deployment evaluates the detection method, requirements, and dependencies for a deployment type. It reports the results in the **Deployments** node of the **Monitoring** workspace. Use the procedure in this topic to simulate an application deployment in Configuration Manager.

Note

You cannot use simulated deployments for collections of mobile devices.

You cannot deploy an application with a deployment purpose of **Uninstall** if a simulated deployment of the same application is active.

## Configure a simulated application deployment

1.

In the Configuration Manager console, select one of the following:

- A collection of users.
- A collection of devices.
- A Configuration Manager application.

2.

On the **Home** tab, in the **Deployment** group, choose **Simulate Deployment**.

3.

In the Simulate Application Deployment Wizard, set the following details for your simulated deployment:

-

**Application**. Choose **Browse**, and then select the application you want to create a simulated deployment for.

-

**Collection**. Choose **Browse**, and then select the collection that you want to use for the simulated deployment.

-

**Action**. From the drop-down list, select whether you want to simulate the installation or the uninstallation of the selected application.

-

**Deploy automatically with or without user login**. If this option is checked, the clients evaluate the simulated deployment whether or not the clients are logged in.

4.

Click **Next**, review the information on the **Summary** page, and then finish the wizard to create the simulated application deployment.

5.

Simulated applications appear in the **Deployments** node of the **Monitoring** workspace, with a purpose of **Simulate**. For more information about how to monitor application deployments, see Monitor applications from the Configuration Manager console.

## Feedback

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com/MicrosoftDocs/memdocs/issues)
