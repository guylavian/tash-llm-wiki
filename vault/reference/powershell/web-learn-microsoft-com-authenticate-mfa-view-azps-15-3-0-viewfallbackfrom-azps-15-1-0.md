---
title: "The impact of multifactor authentication on Azure PowerShell in automation scenarios | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-authenticate-mfa-view-azps-15-3-0-viewfallbackfrom-azps-15-1-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/authenticate-mfa?view=azps-15.3.0&viewFallbackFrom=azps-15.1.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/authenticate-mfa.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requ"
---

# The impact of multifactor authentication on Azure PowerShell in automation scenarios | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/authenticate-mfa?view=azps-15.3.0&viewFallbackFrom=azps-15.1.0 (capture: 2026-02-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/authenticate-mfa?view=azps-15.3.0&viewFallbackFrom=azps-15.1.0 (Microsoft Learn — PowerShell documentation, fetched 2026-02-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.3.0/authenticate-mfa.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# The impact of multifactor authentication on Azure PowerShell in automation scenarios

This article explores how multifactor authentication (MFA) affects automation tasks that use Microsoft Entra user identities and provides guidance on alternative approaches for uninterrupted automation.

Important

Action is required if you're using Microsoft Entra user identities for automation.

MFA requirements prevent you from using Microsoft Entra user identities for authentication in automation scenarios. Organizations must switch to authentication methods designed for automation, such as managed identities or service principals, which support non-interactive automation use cases.

## Limitations of user identities with MFA in automation

Note

You might encounter the error message: **Interactive authentication is needed** when using a user identity with automation.

-

**Interactive authentication**: MFA is triggered during interactive sign-ins when using a Microsoft Entra user identity. For automation scripts relying on a user identity, MFA disrupts the process because it requires extra verification steps. For example, authenticator app, phone call, etc., that you can't automate. This verification prevents automation from running unless authentication is handled in a non-interactive way, such as with a managed identity or service principal.

-

**Scripted login failures**: In automation scenarios like running Azure PowerShell scripts unattended, an MFA-enabled user identity causes the script to fail when trying to authenticate. Since MFA requires user interaction, it's incompatible with non-interactive scripts. This means you must switch to a managed identity or service principal, both of which use non-interactive authentication.

-

**Security considerations**: While MFA adds an extra layer of security, it can limit automation flexibility, especially in production environments where automation must run without manual intervention. Shifting to managed identities, service principals, or federated identities, which are designed for automation purposes and don't require MFA, is more practical and secure in such environments.

## Scenarios that require updates

The following list provides example scenarios where customers might use a Microsoft Entra user identity for automation with Azure PowerShell. This list isn't exhaustive of all scenarios.

Warning

Any automation scenario that uses a Microsoft Entra user identity requires updating.

-

**Personalized or specific permissions**: Automation tasks that require user-specific permissions, such as actions tied to an individual's role or specific Microsoft Entra ID attributes.

-

**OAuth 2.0 ROPC flow**: The OAuth 2.0 Resource Owner Password Credentials (ROPC) token grant flow is incompatible with MFA. Automation scenarios using ROPC for authentication fail when MFA is required, as MFA can't be completed in a non-interactive flow.

-

**Access to resources external to Azure**: Automation scenarios that require access to Microsoft 365 resources. For example, SharePoint, Exchange, or other cloud services tied to an individual user's Microsoft account.

-

**Service accounts synced from Active Directory to Microsoft Entra ID**: Organizations using service accounts synced from Active Directory (AD) to Microsoft Entra ID. It's important to note that these accounts are also subject to MFA requirements and trigger the same issues as other user identities.

-

**User context for auditing or compliance**: Cases where the actions needed to be auditable at an individual user level for compliance reasons.

-

**Simple configuration for small-scale or low-risk automation**: For small-scale or low-risk automation tasks. For example, a script that manages a few resources.

-

**User-driven automation in nonproduction environments**: If the automation is intended for personal or nonproduction environments where an individual user is responsible for a task.

-

**Automation within a user's own Azure subscription**: If a user needs to automate tasks in their own Azure subscription where the user already has sufficient permissions.

Switching to a managed identity or service principal is required for automation scenarios due to mandatory MFA enforcement for Microsoft Entra user identities.

## How to begin

To migrate your Azure PowerShell scripts from using `Connect-AzAccount` with a Microsoft Entra ID human user account and password, follow these steps:

1.

Determine which workload identity is best for you.

- Service principal
- Managed identity
- Federated identity

2.

Obtain the needed permissions to create a new workload identity, or contact your Azure administrator for assistance.

3.

Create the workload identity.

4.

Assign roles to the new identity. For more information on Azure role assignments, see Steps to assign an Azure role. To assign roles using Azure PowerShell, see Assign Azure roles using Azure PowerShell.

5.

Update your Azure PowerShell scripts to sign in with a service principal or managed identity.

### Service principal key concepts

- A nonhuman identity that can access multiple Azure resources. A service principal is used by many Azure resources and isn't tied to a single Azure resource.
- You can alter properties and credentials of a service principal as needed.
- Ideal for applications that need to access multiple Azure resources across different subscriptions.
- Considered more flexible than managed identities but less secure.
- Often referred to as an "application object" in an Azure tenant or Microsoft Entra ID directory.

To learn more about service principals, see:

- Apps & service principals in Microsoft Entra ID
- Securing service principals in Microsoft Entra ID

To learn how to log into Azure using Azure PowerShell and a service principal, see Sign into Azure with a service principal using Azure PowerShell

### Managed identity key concepts

- Tied to a specific Azure resource allowing that single resource to access other Azure applications.
- Credentials aren't visible to you. Azure handles secrets, credentials, certificates, and keys.
- Ideal for Azure resources that need to access other Azure resources within a single subscription.
- Considered less flexible than service principals but more secure.
- There are two types of managed identities:

- **System assigned**: This type is a 1:1 (one to one) access link between two Azure resources.
- **User assigned**: This type has a 1:M (one to many) relationship where the managed identity can access multiple Azure resources.

To learn more about managed identities, see Managed identities for Azure resources.

To learn how to log into Azure using Azure PowerShell and a managed identity, see Sign into Azure with a managed identity using Azure PowerShell

### Federated identity key concepts

- A federated identity allows service principals (app registrations) and user-assigned managed identities to trust tokens from an external identity provider (IdP), such as GitHub or Google.
- Once the trust relationship is created, your external software workload exchanges trusted tokens from the external IdP for access tokens from the Microsoft identity platform.
- Your software workload uses that access token to access the Microsoft Entra protected resources to which the workload is granted access.
- Federated identities are often the best solution for the following scenarios:

- Workload running on any Kubernetes cluster
- GitHub Actions
- Workload running on Azure compute platforms using application identities
- Google Cloud
- Amazon Web Services (AWS)
- Workload running in compute platforms outside of Azure

To learn more about federated identities, see:

- What is workload identity federation?
- Migrate to Microsoft Entra multifactor authentication with federations

## Learn more about multifactor authentication

The Microsoft Entra ID documentation site offers more detail on MFA.

- Plan for mandatory Microsoft Entra multifactor authentication (MFA)
- How to use the MFA Server Migration Utility to migrate to Microsoft Entra multifactor authentication
- Deployment considerations for Microsoft Entra multifactor authentication
- Migrate from MFA Server to Microsoft Entra multifactor authentication

## See also

- Workload identities, other machine identities, and human identities.
- [Reducing personal access token (PAT) usage across Azure DevOps](https://devblogs.microsoft.com/devops/reducing-pat-usage-across-azure-devops/)
- [Improve security posture in Azure service connections with AzurePipelinesCredential](https://devblogs.microsoft.com/azure-sdk/improve-security-posture-in-azure-service-connections-with-azurepipelinescredential/)

Collaborate with us on GitHub The source for this content can be found on GitHub, where you can also create and review issues and pull requests. For more information, see [our contributor guide](https://learn.microsoft.com/powershell/azure/azps-docs-style-guide).

Azure PowerShell

Open a documentation issue [Provide product feedback](https://github.com/Azure/azure-powershell/issues/new/choose)

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2026-02-03
