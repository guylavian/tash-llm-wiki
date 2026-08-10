---
title: "Introduction to the Harmony Connect Agent"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-user-guide-htm
tier: reference
source: http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Connect-App-User-Guide/Topics-Harmony-Connect-App-UG/User-Guide.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Introduction to the Harmony Connect Agent The Check Point Harmony Connect Agent is a computer client that provides secure remote access to corporate network and int"
---

# Introduction to the Harmony Connect Agent

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Connect-App-User-Guide/Topics-Harmony-Connect-App-UG/User-Guide.htm (capture: 2024-08-03, via wayback).
> Cite as `web:http://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Connect-App-User-Guide/Topics-Harmony-Connect-App-UG/User-Guide.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2024-08-03)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Introduction to the Harmony Connect Agent

The Check Point Harmony Connect Agent is a computer client that provides secure remote access to corporate network and internet.

|

|

Note - Depending upon your System Administrator settings, the agent can provide secure internet access only, secure network access only, or both.

## Supported Operating Systems

The Harmony Connect Agent is supported on these operating systems:

-

Windows 10 and higher

-

macOS

-

Mojave 10.14

-

Catalina 10.15

-

Big Sur 11

-

Monterey 12

-

Ventura 13

## Installing the Harmony Connect Agent

To install the Harmony Connect Agent:

1.

Refer to the installation e-mail from your System Administrator for instructions to download and install the Harmony Connect Agent.

|

|

Notes:

-

The download link in the e-mail is valid for 5 days only. After 5 days, the download link expires. Contact your System Administrator to send a new a installation e-mail.

-

Starting from the Harmony Connect Agent version 1.5.7, depending on your system administrator settings, internet access on your computer might be blocked unless you complete the registration with the agent successfully.

When the installation is complete, the Harmony Connect Agent opens and the registration screen appears.

2.

In the field, enter your e-mail address, and click .

|

|

Note - If the agent gets your e-mail address from the domain, it shows the Identity Provider (IDP) screen directly.

3.

If your System Administrator has configured multiple IDPs, then the appears.

1.

From the list, select the IDP.

To know the relevant IDP to select, contact your System Administrator.

2.

Follow the instructions on the screen to complete the authentication.

After it successfully authenticates the user, the Harmony Connect Agent establishes a secure connection to the internet and network access, and shows the security state.

|

|

Note - If the Harmony Connect Agent authentication fails, contact your System Administrator.

## Security State

The Harmony Connect Agent security states:

|

Security State

|

Description

|

Corresponding Icon in the Notification Area

|

User Action

|

Your Internet Access is Secured

|

Secure internet access is active.

|

|

None

|

Your Network Access is Secured

|

Secure network access is active.

|

|

None

|

Connected & Secured

|

Secure internet and network access are active.

|

|

None

|

Security is Inactive

|

The Harmony Connect Agent's connection to the Check Point cloud An administrator approved Harmony Connect cloud location that processes the internet and corporate traffic. is manually disconnected (see Suspending the Harmony Connect Agent) or network issues caused the suspension of secure internet and network access.

|

|

Click . if you do not manually activate, the Harmony Connect Agent gets activated automatically after 4 hours.

If this does not occur, contact your System Administrator.

|

Could Not Connect to Check Point

|

URL is blocked.

|

|

Contact your System Administrator.

|

You Are at Your Corporate Office

|

Your computer is connected to the corporate network.

The Harmony Connect Agent is deactivated until your computer connects to a different network.

You are directed to your Identity Provider login page to enter your credentials.

|

|

None

|

Your Device Has Several Compliance Check Point Software Blade on a Management Server to view and apply the Security Best Practices to the managed Security Gateways. This Software Blade includes a library of Check Point-defined Security Best Practices to use as a baseline for good Security Gateway and Policy configuration. Issues

| Your computer is not compliant with the policy of your organization. Click . |

|

If the issue persists, contact your System Administrator.

|

|

Note - The (warning) icon in the notification area indicates that your computer is not compliant with your company security policy Collection of rules that control network traffic and enforce organization guidelines for data protection and access to resources with packet inspection..

Right-click the icon in the notification area to view the security state and access these functions:

- (Opens the agent)
-
-
-
-

(Suspends and closes the agent)

|

|

Note - The function does not appear if it is disabled by your System Administrator.

## Settings

Use the Settings screen to view agent information, collect logs, and perform an upgrade.

To access the screen:

-

Do one of these actions:

-

Open the Harmony Connect Agent and click .

-

In the notification area, right-click the Harmony Connect Agent icon, and click .

The screen shows this information:

|

Item

|

Description

|

Client ID

|

The ID of the Harmony Connect Agent installed on your computer.

|

Company ID

|

The ID of your company.

|

E-mail Address

|

Your e-mail address.

|

Assigned IP Address

|

The IP address assigned to the Harmony Connect Agent.

|

Connected Since

|

The date and time since the last connection.

|

Is Accelerated Connection?

|

Indicates whether your connection is accelerated.

|

|

Note - An accelerated connection avoids network disruptions when routing traffic over public internet.

The supported values are:

-
-

If the value is , contact your System Administrator to enable the connection over the UDP port 1194.

|

Network Driver Type

|

The network driver type.

Supported values are:

-
-

|

Collect Logs

|
|

|

Prerequisite - To collect the logs successfully, open the PowerShell terminal on the endpoint and run:

`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine`

We recommend that you create an `ExecutionPolicy` using a Global Policy Object (GPO) and run it on all the endpoints.

Indicates whether to collect logs for troubleshooting and diagnostics.

1.

Click .

The agent generates and stores the logs in the *C:\Users\<user-name>\AppData\Roaming\checkpoint-harmony-connect\CollectedLogs* directory.

2.

To access the logs, click .

|

Language

|

The default language for the agent. The agent gets the default language from your computer's operating system.

Supported languages are:

-

English

-

French

-

German

-

Italian

-

Japanese

-

Korean

-

Russian

-

Spanish

To change the language, click the list and select a language.

|

Enable Sound

|

Indicates whether to enable or disable sound for notifications.

|

Agent version

|

The version of the agent.

If the latest version of the agent is installed, shows. Otherwise, click to upgrade to the latest version.

## Upgrading the Harmony Connect Agent

The Harmony Connect Agent upgrades automatically when you log in to your computer or exit the agent.

You can also upgrade the agent manually.

To upgrade the Harmony Connect Agent manually:

1.

Do one of these actions:

-

Open the Harmony Connect Agent and click .

-

In the notification area, right-click the Harmony Connect Agent icon, and click .

2.

Scroll down to .

3.

If the latest version of the agent is installed, appears. Otherwise, click .

## Sharing Feedback

To share feedback on the Harmony Connect Agent with your System Administrator:

-

Do one of these actions:

-

Open the Harmony Connect Agent and click .

-

In the notification area, right-click the Harmony Connect Agent icon, and click .

Follow the instructions.

## Suspending the Harmony Connect Agent

You can temporarily suspend the Harmony Connect Agent. By default, the agent activates automatically after 4 hours.

|

|

Warning - If you suspend the agent, it disables the secure internet and network access, and leaves your computer open to potential cyberattacks.

To suspend the Harmony Connect Agent:

1.

Do one of these actions:

-

Open the Harmony Connect Agent and click .

-

In the notification area, right-click the Harmony Connect Agent icon, and click .

|

|

Note - For security reasons, if your System Administrator an emergency code , a pop up window prompts you to enter the emergency code to proceed. If you do not know the emergency code, contact your System Administrator.

The screen shows.

2.

Select a reason to suspend the connection.

3.

If required, enter the details in the field. Otherwise, proceed to the next step.

4.

Click .

5.

Click at the upper-right corner.

The screen shows .

## Activating the Harmony Connect Agent

To activate the Harmony Connect Agent:

-

Do one of these actions:

-

Open the Harmony Connect Agentand click .

-

In the notification area, right-click the Harmony Connect Agent icon, and click .

The screen shows .

## Uninstalling the Harmony Connect Agent

### Windows

Follow your computer’s procedure to uninstall the agent. For security reasons, if your System Administrator configured an emergency code, a pop up window prompts you to enter the emergency code to proceed. If you do not know the emergency code, contact your System Administrator.

### macOS

To uninstall the agent on a macOS device:

1.

Right-click the file and click .

2.

Open the folder.

3.

Double-click the shell script to run it or use the terminal to run it.

4.

At the prompt, enter the device password and click to proceed.

5.

If an emergency code is set, at the prompt, enter the emergency code and click .

The system starts to run the script. Wait until the following output is displayed that indicates that the agent is successfully uninstalled.

15 July 2024 [© 2021 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
