---
title: "Check for running executable files - Configuration Manager | Microsoft Learn"
type: reference
domain: sccm
slug: web-learn-microsoft-com-check-for-running-executable-files
tier: reference
source: https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/check-for-running-executable-files
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Check for running executable files - Configuration Manager | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/check-for-running-executable-files (capture: 2024-07-18, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/mem/configmgr/apps/deploy-use/check-for-running-executable-files (Microsoft Learn — Configuration Manager documentation, fetched 2024-07-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/memdocs/blob/main/memdocs/configmgr/apps/deploy-use/check-for-running-executable-files.md)

---

#### Share via

---

# Check for running executable files

- Article
- 10/04/2022
-

*Applies to: Configuration Manager (current branch)*

Configure an application deployment to check if certain executable files are running on the client. Use this option to check for processes that might disrupt the installation of the application. If one of these executable files is running, the client blocks the installation of the deployment type. The user must close the running executable file before the client can install the deployment type. For deployments with a purpose of required, the client can automatically close the running executable file.

1.

Open the **Properties** for the deployment type.

2.

Switch to the **Install Behavior** tab, and select **Add**.

3.

In the **Add Executable File** window, enter the name of the target executable file. Optionally, enter a friendly name for the application to help you identify it in the list.

4.

Select **OK** to save and close the deployment type properties window.

5.

When you deploy the application, select the option to **Automatically close any running executables you specified on the install behavior tab of the deployment type properties dialog box**. This option is on the **Deployment Settings** tab of the deployment properties.

Note

If you configure an application to check for running executable files, and include it in the Install Application task sequence step, the task sequence will fail to install it. If you don't configure this task sequence step to continue on error, then the entire task sequence fails.

## Client behaviors and user notifications

After clients receive the deployment, the following behavior applies:

-

If you deployed the application as **Available**, and a user tries to install it, the client prompts the user to close the specified running executable files before proceeding with the installation.

-

If you deployed the application as **Required**, and specified to **Automatically close any running executables you specified on the install behavior tab of the deployment type properties dialog box**, then the client displays a notification. It informs the user that the specified executable files are automatically closed when the application installation deadline is reached. If the user tries to install the application before the deadline, the deployment will fail. It notifies the user that the installation couldn't complete because the specified executables are running.

-

Schedule these dialogs in the **Computer Agent** group of client settings. For more information, see Computer agent.

-

If you don't want the user to see these messages, select the option to **Hide in Software Center and all notifications** on the **User Experience** tab of the deployment's properties. For more information, see User Experience settings.

-

If you deployed the application as **Required**, and didn't specify to **Automatically close any running executables you specified on the install behavior tab of the deployment type properties dialog box**, then the installation of the app fails if one or more of the specified applications are running.

## Next steps

-

Plan for user notifications when you deploy applications

-

Create deployment types for an application

-

Deploy applications

---

## Feedback

Was this page helpful?

[Provide product feedback](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472)

## Feedback

Coming soon: Throughout 2024 we will be phasing out GitHub Issues as the feedback mechanism for content and replacing it with a new feedback system. For more information see: [https://aka.ms/ContentUserFeedback](https://aka.ms/ContentUserFeedback).

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/4669adfc-ee1b-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com//issues)
