---
title: "Replace the Certificate for vCenter Cloud Gateway"
type: reference
domain: vmware-vsphere
slug: web-docs-vmware-com-guid-bcf6fcfd-965c-4b18-b8b3-f5ab2f687d3a-html
tier: reference
source: https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-BCF6FCFD-965C-4B18-B8B3-F5AB2F687D3A.html
family: web-docs-vmware-com
documentKind: "Web"
abstract: "You can replace the certificate for vCenter Cloud Gateway when the certificate expires or when you want to use a certificate from another certificate provider. Important: If you have configured Hybrid Linked Mode on the vCenter Cloud Gateway, do not use this procedure to replace"
---

# Replace the Certificate for vCenter Cloud Gateway

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-BCF6FCFD-965C-4B18-B8B3-F5AB2F687D3A.html (capture: 2022-01-27, via wayback).
> Cite as `web:https://docs.vmware.com/en/VMware-vSphere-Advantage/services/vsphere-advantage-using-and-managing/GUID-BCF6FCFD-965C-4B18-B8B3-F5AB2F687D3A.html (VMware vSphere documentation (docs.vmware.com), fetched 2022-01-27)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

You can replace the certificate for vCenter Cloud Gateway when the certificate expires or when you want to use a certificate from another certificate provider.

##

Important: If you have configured Hybrid Linked Mode on the vCenter Cloud Gateway, do not use this procedure to replace the certificate. Use the process in [Replace the Certificate for the Cloud Gateway Appliance with Hybrid Linked Mode Enabled](https://docs.vmware.com/en/VMware-Cloud/services/gateway-appliance/GUID-4658830D-F63C-43D3-958C-ED6CFB9AF152.html) instead.

## Procedure

1. Connect to vCenter Cloud Gateway using SSH.
2. If you are using vSphere Advantage, choose whether to use a self-signed certificate or one signed by a Certificate Authority (CA).
| Option | Description
| Generate a self-signed certificate | At the command line, type openssl req -x509 -newkey rsa:4096 -keyout server.pem -out cert.pem -days 365 -nodes to generate the certificate.
| Use a CA-signed certificate |

1. Generate a Certificate Signing Request (CSR) by typing openssl req -new -newkey rsa:2048 -nodes -out server.csr -keyout server.pem at the command line.
2. Provide the CSR to your CA according to their request process.
3. When you receive the certificate from your CA, place it in a location you can access from the vCenter Cloud Gateway.

3. If you are using vSphere Advantage, use a CA-signed certificate. If it is not a well-known CA, ensure that the following parameters for the root CA are set as follows:

```
X509v3 extensions:
X509v3 Basic Constraints: critical
CA:TRUE
X509v3 Key Usage: critical
Digital Signature, Key Encipherment, Certificate Sign, CRL Sign
```

4. Use a CA-signed certificate. If it is not a well-known CA, ensure that the following parameters for the root CA are set as follows:

```
X509v3 extensions:
X509v3 Basic Constraints: critical
CA:TRUE
X509v3 Key Usage: critical
Digital Signature, Key Encipherment, Certificate Sign, CRL Sign
```

5. Append the cert.pem file that you generated or received from your CA to the server.pem file by typing cat cert.pem >> server.pem.
6. Backup the old certificate by typing cp /etc/applmgmt/appliance/server.pem /etc/applmgmt/appliance/server.pem.bk.
7. Replace the old certificate with the server.pem file that you created in Step 5 by typing mv server.pem /etc/applmgmt/appliance/.
8. Type systemctl restart gps_envoy.service to restart the envoy service.
9. If Cloud Foundation registration is enabled, type systemctl restart aap_envoy.service to restart the Atlas Agent Platform envoy service.

**

#####

#####

:

#####

|

x

#####

" "?
