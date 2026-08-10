---
title: "Using a service principal | Microsoft Learn"
type: reference
domain: powershell
slug: web-learn-microsoft-com-signing-in-service-principal-view-azureadps-2-0
tier: reference
source: https://learn.microsoft.com/en-us/powershell/azure/active-directory/signing-in-service-principal?view=azureadps-2.0
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English Edit --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Using a Service Principal to connect to a directory in PowerSh"
---

# Using a service principal | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/powershell/azure/active-directory/signing-in-service-principal?view=azureadps-2.0 (capture: 2026-02-19, via commoncrawl).
> Cite as `web:https://learn.microsoft.com/en-us/powershell/azure/active-directory/signing-in-service-principal?view=azureadps-2.0 (Microsoft Learn — PowerShell documentation, fetched 2026-02-19)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English Edit

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Using a Service Principal to connect to a directory in PowerShell

This example describes how you can use a Service Principal to connect to your directory from within PowerShell. You would use this approach if you wanted to run an unattended script, as from Windows Scheduled tasks.

To enable this, we need to perform several steps.

## Sign in to Azure AD PowerShell with an admin account

First, you need to sign in into a PowerShell session using an admin account:

```
Connect-AzureAD

```

## Create a self signed certificate

We'll use a self signed certificate for this example, so let's create one. You'll want to replace the <password> string inthe below example with a password of your choice, this is the password that is used to create the certificate file.

```
$pwd = "<password>"
$notAfter = (Get-Date).AddMonths(6) # Valid for 6 months
$thumb = (New-SelfSignedCertificate -DnsName "drumkit.onmicrosoft.com" -CertStoreLocation "cert:\LocalMachine\My" -KeyExportPolicy Exportable -Provider "Microsoft Enhanced RSA and AES Cryptographic Provider" -NotAfter $notAfter).Thumbprint
$pwd = ConvertTo-SecureString -String $pwd -Force -AsPlainText
Export-PfxCertificate -cert "cert:\localmachine\my\$thumb" -FilePath c:\temp\examplecert.pfx -Password $pwd

```

## Load the certificate

Now that we have a certificate file, we'll need to load it so we can assign it to a new application we're creating:

```
$cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate("C:\temp\examplecert.pfx", $pwd)
$keyValue = [System.Convert]::ToBase64String($cert.GetRawCertData())

```

## Create the Azure Active Directory Application

Next step is to create a new application and assign the certificate we created as a key credential:

```
$application = New-AzureADApplication -DisplayName "test123" -IdentifierUris "https://test2177668"
New-AzureADApplicationKeyCredential -ObjectId $application.ObjectId -CustomKeyIdentifier "Test123" -Type AsymmetricX509Cert -Usage Verify -Value $keyValue -EndDate $notAfter

```

## Create the Service Principal and connect it to the Application

To use the application to sign in into your directory with PowerShell you'll need to create a new service principal for this application:

```
$sp=New-AzureADServicePrincipal -AppId $application.AppId

```

## Give the Service Principal Reader access to the current tenant (Get-AzureADDirectoryRole)

We now have the ability to set the exact access rights this service principal has in your directory. In this example, we'll assign the access rights of the Directory Readers role in Azure AD:

```
Add-AzureADDirectoryRoleMember -ObjectId (Get-AzureADDirectoryRole | where-object {$_.DisplayName -eq "Directory Readers"}).Objectid -RefObjectId $sp.ObjectId

```

This concludes the setup portion of the example.

## Signing in into your tenant

We can now sign in to the directory using the new service principal.

>

Note: if you;re running all these commands in one script, as you probably would do when trying this out, please remember that Azure AD requires some time to sync all the information you just entered through all of its components. In that case, add a Sleep cmdlet call here, this will make the script processing pause for 5 seconds:

```
Sleep -s 5

```

To sign in you will need to find the ObjectID of the tenant you want to sign in to:

```
$tenant=Get-AzureADTenantDetail

```

Now you can sign in into your directory Azure AD PowerShell with your Service Principal and Certificate

```
Connect-AzureAD -TenantId $tenant.ObjectId -ApplicationId $Application.AppId -CertificateThumbprint $thumb

```

---

## Feedback

Was this page helpful?

No

Need help with this topic?

Want to try using Ask Learn to clarify or guide you through this topic?

---

## Additional resources

---

- Last updated on 2022-05-31
