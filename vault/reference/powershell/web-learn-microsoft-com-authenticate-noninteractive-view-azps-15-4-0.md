---
title: "Sign in to Azure PowerShell non-interactively for automation scenarios | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-authenticate-noninteractive-view-azps-15-4-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/authenticate-noninteractive?view=azps-15.4.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.4.0/authenticate-noninteractive.md) --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to thi"
---

# Sign in to Azure PowerShell non-interactively for automation scenarios | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/authenticate-noninteractive?view=azps-15.4.0 (capture: 2026-04-11, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/authenticate-noninteractive?view=azps-15.4.0 (Microsoft Learn — PowerShell documentation, fetched 2026-04-11)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English [Edit](https://github.com/MicrosoftDocs/azure-docs-powershell/blob/main/docs-conceptual/azps-15.4.0/authenticate-noninteractive.md)

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Sign in to Azure PowerShell non-interactively for automation scenarios

A managed identity in Azure provides a secure and seamless way for applications, services, and automation tools to access Azure resources without storing credentials in code or configuration. Unlike service principals, which require manual credential management, Azure automatically handles managed identities and does not expose sensitive secrets. Using a managed identity is the best practice for writing secure automation scripts because it simplifies authentication and minimizes the risk of credential leaks. Managed identities also help automate management tasks securely without relying on user identities. Permissions for managed identities are managed through Microsoft Entra, ensuring they have only the necessary access to resources, enhancing both security and maintainability.

Important

Starting in September 2025, Azure PowerShell will require multifactor authentication (MFA) when signing in with a Microsoft Entra ID user identity. This change enhances security but might affect automation workflows that rely on username and password authentication. For more information, see [**The impact of multifactor authentication on Azure PowerShell in automation scenarios**](https://aka.ms/azps-mfa).

## Prerequisites

- Install the latest version of the Az PowerShell module.

## Login with a managed identity

Managed identities are a special type of service principal that provide Azure services with an automatically managed identity. Using this type of identity doesn't require storing credentials in configuration or code to authenticate to any Azure service that supports managed identities.

There are two types of managed identities:

- System-assigned managed identity
- User-assigned managed identity

Managed identities provide a secure way to communicate with other Azure services without developers needing to manage credentials. They also help in mitigating the risk of credential leaks.

Here's how managed identities work in real-world scenarios:

- Azure automatically manages the creation and deletion of the credentials used by the managed identity.
- An Azure service enabled with a managed identity may securely access other services, such as Azure Key Vault, Azure SQL Database, Azure Blob Storage, etc., using Microsoft Entra tokens.
- This identity is managed directly within Azure without needing additional provisioning.

Managed identities simplify the security model by avoiding the need to store and manage credentials, and they play a crucial role in secure cloud operations by reducing the risk associated with handling secrets.

### System-assigned managed identity

Azure automatically creates a system-assigned managed identity for an Azure service instance (like an Azure VM, App Service, or Azure Functions). When the service instance is deleted, Azure automatically cleans up the credentials and the identity associated with the service.

The following example connects using a system-assigned managed identity of the host environment. If executed on a virtual machine with an assigned managed identity, it allows the code to sign in using the assigned identity.

```
Connect-AzAccount -Identity

```

### User-assigned managed identity

A user-assigned managed identity is an identity you create and manage in Microsoft Entra. It can be assigned to one or more Azure service instances. The lifecycle of a user-assigned managed identity is managed separately from the service instances to which it's assigned.

When using a user-assigned managed identity, you must specify the **AccountId** and **Identity** parameters, as shown in the following example.

```
Connect-AzAccount -Identity -AccountId <user-assigned-identity-clientId-or-resourceId>

```

The following commands connect using the managed identity of `myUserAssignedIdentity`. It adds the user-assigned identity to the virtual machine and then connects using the **ClientId** of the user-assigned identity.

```
$identity = Get-AzUserAssignedIdentity -ResourceGroupName myResourceGroup -Name myUserAssignedIdentity
Get-AzVM -ResourceGroupName contoso -Name testvm | Update-AzVM -IdentityType UserAssigned -IdentityId $identity.Id
Connect-AzAccount -Identity -AccountId $identity.ClientId # Run on the virtual machine

```

```
Account SubscriptionName TenantId Environment
------- ---------------- -------- -----------
00000000-0000-0000-0000-000000000000 My Subscription 00000000-0000-0000-0000-000000000000 AzureCloud

```

For more information, see Configure managed identities for Azure resources on an Azure VM.

## Login with a service principal

To sign in with a service principal, use the **ServicePrincipal** parameter of the `Connect-AzAccount` cmdlet. You'll also need the following information for the service principal:

- AppId
- Sign-in credentials or access to the certificate used to create the service principal
- Tenant ID

How you sign in with a service principal depends on whether it's configured for certificate-based or password-based authentication.

### Certificate-based authentication

To learn how to create a service principal for Azure PowerShell, see Create an Azure service principal with Azure PowerShell.

Certificate-based authentication requires Azure PowerShell to retrieve information from a local certificate store based on a certificate thumbprint.

```
Connect-AzAccount -ApplicationId $appId -Tenant $tenantId -CertificateThumbprint <thumbprint>

```

When using a service principal instead of a registered application, specify the **ServicePrincipal** parameter and provide the service principal's AppId as the value for the **ApplicationId** parameter.

```
Connect-AzAccount -ServicePrincipal -ApplicationId $servicePrincipalId -Tenant $tenantId -CertificateThumbprint <thumbprint>

```

In Windows PowerShell 5.1, the certificate store can be managed and inspected with the PKI module. For PowerShell 7.x and later, the process is different. The following scripts demonstrate how to import an existing certificate into the certificate store that's accessible by PowerShell.

#### Import a certificate in PowerShell 7.x and later

```
# Import a PFX
$storeName = [System.Security.Cryptography.X509Certificates.StoreName]::My
$storeLocation = [System.Security.Cryptography.X509Certificates.StoreLocation]::CurrentUser
$store = [System.Security.Cryptography.X509Certificates.X509Store]::new($storeName, $storeLocation)
$certPath = <path to certificate>
$credentials = Get-Credential -Message "Provide PFX private key password"
$flag = [System.Security.Cryptography.X509Certificates.X509KeyStorageFlags]::Exportable
$certificate = [System.Security.Cryptography.X509Certificates.X509Certificate2]::new($certPath, $credentials.Password, $flag)
$store.Open([System.Security.Cryptography.X509Certificates.OpenFlags]::ReadWrite)
$store.Add($Certificate)
$store.Close()

```

#### Import a certificate in Windows PowerShell 5.1

```
# Import a PFX
$credentials = Get-Credential -Message 'Provide PFX private key password'
Import-PfxCertificate -FilePath <path to certificate> -Password $credentials.Password -CertStoreLocation cert:\CurrentUser\My

```

### Password-based authentication

Create a service principal to use with the examples in this section. For more information on creating service principals, see Create an Azure service principal with Azure PowerShell.

```
$sp = New-AzADServicePrincipal -DisplayName ServicePrincipalName

```

Caution

The provided service principal secret is stored in the `AzureRmContext.json` file in your user profile (`$env:USERPROFILE\.Azure`). Ensure this directory has appropriate protections.

To get the service principal's credentials as an object, use the `Get-Credential` cmdlet. This cmdlet prompts for a username and password. Use the service principal's `AppId` for the username and convert its `secret` to plain text for the password.

```
# Retrieve the plain text password for use with Get-Credential in the next command.
$sp.PasswordCredentials.SecretText

$pscredential = Get-Credential -UserName $sp.AppId
Connect-AzAccount -ServicePrincipal -Credential $pscredential -Tenant $tenantId

```

For automation scenarios, you need to create credentials from a service principal's `AppId` and `SecretText`:

```
$SecureStringPwd = $sp.PasswordCredentials.SecretText | ConvertTo-SecureString -AsPlainText -Force
$pscredential = New-Object -TypeName System.Management.Automation.PSCredential -ArgumentList $sp.AppId, $SecureStringPwd
Connect-AzAccount -ServicePrincipal -Credential $pscredential -Tenant $tenantId

```

Use appropriate password storage practices when automating service principal connections.

## See also

- Create an Azure service principal with Azure PowerShell
- What are managed identities for Azure resources?
- Assign a managed identity access to a resource using PowerShell
- View the service principal of a managed identity using PowerShell
- Connect-AzAccount
- New-AzADServicePrincipal
- Get-Credential

---

## Additional resources

---

- Last updated on 2026-04-07
