---
title: "Configure Network Settings for Multi-Tenant CommCell Environment"
type: reference
domain: commvault
slug: web-documentation-commvault-com-101939-configure-network-settings-for-multi-tenant-commcell-environment-html
tier: reference
source: https://documentation.commvault.com/11.24/essential/101939_configure_network_settings_for_multi_tenant_commcell_environment.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Configure Network Settings for Multi-Tenant CommCell Environment ** ** PDF this page PDF more pages **Updated Tuesday, November 26, 2019 On this page ** In a multi-tenanted Commvault environment, tenants often re"
---

# Configure Network Settings for Multi-Tenant CommCell Environment

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.24/essential/101939_configure_network_settings_for_multi_tenant_commcell_environment.html (capture: 2022-12-09, via wayback).
> Cite as `web:https://documentation.commvault.com/11.24/essential/101939_configure_network_settings_for_multi_tenant_commcell_environment.html (Commvault product documentation, fetched 2022-12-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Configure Network Settings for Multi-Tenant CommCell Environment

** **

PDF this page PDF more pages

**Updated Tuesday, November 26, 2019

## On this page **

In a multi-tenanted Commvault environment, tenants often reside in separate networks with one or many firewalls between the clients and the Commvault software.

To permit a secure connection to the shared multi-tenant Commvault platform, a Commvault proxy computer is installed within the service provider's network to direct traffic over accepted ports and protocols.

## Before You Begin

Complete the Solution Setup Wizard on the Command Center. The setup wizard creates a placeholder client for the proxy.

## Procedure

1.

Follow the instructions in Setting Up Network Gateway Connections Using a Predefined Network Topology.

The placeholder client is now configured.

2.

Install the following Commvault software on the proxy by using any of the methods listed in the Installation Methods.

-

File System Agent

-

Web Console

-

CommCell Console

Important:

-

During the installation, you must specify a local HTTP or HTTPS port number that the CommServe computer can use to open tunnel connections towards the proxy. For firewall instructions during the installation, see Setting Up Direct Connections from the CommServe Computer to the Client.

-

Write down the Tomcat port, because you will use it when you complete the configuration to use the Web Console through the proxy.

-

Write down the IIS port number, because you will use it when you publish the CommCell Console URL.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
