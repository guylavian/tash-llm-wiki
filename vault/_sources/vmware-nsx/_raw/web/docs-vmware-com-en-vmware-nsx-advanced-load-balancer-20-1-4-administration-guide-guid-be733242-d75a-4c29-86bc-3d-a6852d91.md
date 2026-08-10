This task helps you to configure the tenant settings using the NSX Advanced Load Balancer UI.

##

To configure the tenant settings using the NSX Advanced Load Balancer UI:

## Procedure

1. Navigate to Administration > Settings> Tenant Settings.
2. Click the Edit button.
3. Select Per Tenant IP route domain to configure the IP route domain per tenant, or select Share IP route Domain.
4. Select the context mode as applicable:

-

Service Engines are managed within the tenant context, not shared across tenants to enable the Tenant Context Mode.

-

Service Engines are managed within the provider context, shared across tenants to enable the Provider Context Mode.

5. Enable Read Access to Service Engines in the provider context, if required.
6. Click Save.

## Results

Note:

The configuration made via the UI will remain as the global configuration when creating a tenant. These values can be overridden for a specific tenant via the CLI or API.

**

#####

#####

:

#####

|

x

#####

" "?
