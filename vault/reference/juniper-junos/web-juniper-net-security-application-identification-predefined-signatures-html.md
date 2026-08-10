---
title: "Install Application Signatures Package | Junos OS | Juniper Networks"
type: reference
domain: juniper-junos
slug: web-juniper-net-security-application-identification-predefined-signatures-html
tier: reference
source: https://www.juniper.net/documentation/us/en/software/junos/application-identification/topics/topic-map/security-application-identification-predefined-signatures.html
family: web-juniper-net
documentKind: "Web"
abstract: "Help us improve your experience. Let us know what you think. Do you have time for a two-minute survey? ON THIS PAGE - Understanding the Junos OS Application Package Installation - Download and Instal Junos OS Application Signature Package Manually - Configure Application Signatur"
---

# Install Application Signatures Package | Junos OS | Juniper Networks

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://www.juniper.net/documentation/us/en/software/junos/application-identification/topics/topic-map/security-application-identification-predefined-signatures.html (capture: 2026-07-22, via commoncrawl).
> Cite as `web:https://www.juniper.net/documentation/us/en/software/junos/application-identification/topics/topic-map/security-application-identification-predefined-signatures.html (Juniper Junos OS documentation, fetched 2026-07-22)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Help us improve your experience.

Let us know what you think.

Do you have time for a two-minute survey?

##### ON THIS PAGE

-

Understanding the Junos OS Application Package Installation

-

Download and Instal Junos OS Application Signature Package Manually

-

Configure Application Signature Package Download Options

-

Downloading Junos OS Application Signature Package from A Proxy Server

-

Download and Install Application Signature Package As Part of the IDP Security Package

-

Scheduling the Application Signature Package Updates As Part of the IDP Security Package

-

Example: Downloading and Installing the Application Identification Package in Chassis Cluster Mode

-

Verifying the Junos OS Application Identification Extracted Application Package

-

Uninstalling the Junos OS Application Identification Application Package

-

Application Signature Package Rollback

-

Grouping Newly Added Application Signatures

-

Application Signatures Package Installation Enhancements

-

Application Signatures Package Major and Minor Versions

-

License Requirements

# Install Application Signatures Package

A predefined application signature package is a dynamically loadable module that provides application classification functionality and associated protocol attributes. It is hosted on an external server and can be downloaded as a package and installed on the device. For more information, see the following topics:

## Understanding the Junos OS Application Package Installation

Juniper Networks regularly updates the predefined application signature package database and makes it available to subscribers on the Juniper Networks website. This package includes signature definitions of known application objects that can be used to identify applications for tracking, firewall policies, quality-of-service prioritization, and Intrusion Detection and Prevention (IDP). The database contains application objects such as FTP, DNS, Facebook, Kazaa, and many instant messenger programs.

You need to download and install the application signature package before configuring application services. Use one of the following options:

-

If you have IDP enabled and plan to use application identification, you can continue to run the IDP signature database download. See Downloading and Installing the Junos OS Application Signature Package As Part of the IDP Security Package.

If you have an IDP-enabled device and plan to use application identification, we recommend that you download only the IDP signature database. This will avoid having two versions of the application database, which could become out of sync.

-

If you do not have IDP enabled and plan to use application identification, download and install the application signature database. See Downloading and Installing the Junos OS Application Signature Package Manually or Example: Scheduling the Application Signature Package Updates.

Note:

When you upgrade or downgrade an application signature package, an error message is displayed if there is any mismatch of application IDs (unique ID number of an application signature) between proto bundles and these applications are configured in AppFW and AppQoS rules.

Example:

As a workaround, disable the AppFW and AppQoS rules before upgrading or downgrading an application signature package. You can reenable AppFW and AppQoS rules once the upgrade or downgrade procedure is complete.

Note:

On all security devices, J-Web pages for AppSecure Services are preliminary. We recommend using the CLI for configuration of AppSecure features.

### Upgrade to Next-Generation Application Identification

Security devices installed with Junos OS builds with legacy application identification include legacy application identification security packages. When you upgrade these devices with more recent releases, the next-generation application identification security package is installed along with the default protocol bundle. The device is automatically upgraded to next-generation application identification.

Note the following about next-generation application identification security package:

-

The next-generation application identification security package introduces incremental updates to the legacy application identification package. You are not required to remove or uninstall any existing applications.

-

Applications from earlier Junos OS versions may have new aliases in later versions. Existing configurations will still function, but logs and related information will reflect the updated names. Use the `show services application-identification application detail new-application-name` command to get the details of the applications.

-

When you upgrade Junos OS, you can include the `validate` or `no-validate` options with the `request system software add` command. Because the existing features, which are not part of next-generation application identification, are deprecated, incompatibility issues are not seen.

-

Next-generation application identification eliminates the generation of new nested applications and treats existing nested applications as normal applications. In addition, next-generation application identification does not support custom applications or custom application groups. Existing configurations involving any nested applications, custom applications, or custom application groups are ignored with warning messages.

### See Also

- Understanding the Junos OS Application Identification Database
- [Understanding the IDP Signature Database](https://www.juniper.net/documentation/en_US/junos/topics/topic-map/security-idp-signature-database.html)
- Downloading and Installing the Junos OS Application Signature Package Manually
- Downloading and Installing the Junos OS Application Signature Package As Part of the IDP Security Package
- Example: Scheduling the Application Signature Package Updates

## Download and Instal Junos OS Application Signature Package Manually

This example shows how to download the application signature package, create a policy, and identify it as the active policy.

Juniper Networks regularly updates the predefined application signature package database and makes it available on the Juniper Networks website. This package includes application objects that can be used in Intrusion Detection and Prevention (IDP), application firewall policy, and AppTrack to match traffic.

When you upgrade to Junos OS Release 21.1 and later from Junos OS Release 20.4 and earlier versions, we recommend you also update the application identification signature database.

To download an application signature package you must:

-

Ensure that your security device has a connection to the Internet to download security package updates.

-

DNS must be set up because you need to resolve the name of the update server.

-

Ensure that you have the required licenses. See Platform-Specific License Support[Juniper Licensing Guide](https://www.juniper.net/documentation/en_US/junos/information-products/pathway-pages/licensing/licensing.html). Refer to the product Data Sheets at [SRX Series Services Gateways](https://www.juniper.net/us/en/products-services/security/srx-series/) for details, or contact your Juniper Account Team or Juniper Partner.

Use the following steps to download and install the application signature package:

1.

Download the application package.

Download retrieves the application package from the Juniper Networks security website.

You can also download a specific version of the application package or download the application package from the specific location by using the following options:

-

To download a specific version of the application package:

-

To change the download URL for the application package from configuration mode:

If you change the download URL and you want to keep that change, make sure you commit the configuration.

2.

Check the download status.

You can also use the system log to view the result of the download.

3.

Install the application package.

The application package is installed in the application signature database on the device.

4.

Check the installation status of the application package.

The command output displays information about the downloaded and installed versions of the application package and protocol bundle.

-

To view the installation status:

-

To view the protocol bundle status:

It is possible that an application signature was removed from the newer version of an application signature database. If this signature is used in an existing application firewall policy on your device, the installation of the new database will fail. An installation status message identifies the signature that is no longer active. To update the database successfully, remove all references to the deleted signature from your existing policies and groups, and rerun the install command.

5. From operational mode, enter the `show services application-identification status` command to verify the status.

## Configure Application Signature Package Download Options

- Schedule Automatic Download
- Configure Download Options

### Schedule Automatic Download

1.

Specify the URL for the security package. The security package includes the detector and the latest attack objects and groups. The following statement specifies https://signatures.juniper.net/cgi-bin/index.cgi as the URL for downloading signature database updates:

2.

Specify the time and interval for download. The following statement sets the interval as 48 hours and the start time as 10 am on December 10:

3.

If you are done configuring the device, commit the configuration.

### Configure Download Options

You can also use the following options to setup application signature database download:

- routing-instance—Configure routing-instance that the device can use to download the application signature package. In some network setups, especially those with multiple virtual routing and forwarding (VRF) instances or segregated management networks, the default routing table may not have access to the internet or the Juniper signature servers. By specifying a routing instance, you ensure that the signature update process uses the correct path to reach the update server.
- source-address—Configure source IP address that the device can use when connecting to application signature servers to download the application signature package. Use this option in environments where a device has multiple interfaces or IP addresses. This option ensures that the correct source IP is used for outbound connections to fetch the signature package.
- ignore-server-validation—Disable server authentication if you want to skip server certification validation during the download. Validation is enabled by default. Use this option only in trusted environments or for testing purposes.
- proxy-profile—Use a specific proxy profile when downloading application identification updates. This is useful in environments where direct internet access is restricted and traffic must go through a proxy. See Download Application Signature Package from A Proxy Server.
- url—URL for application package download. Use this option to change the default download location of the application package.

### See Also

- Understanding the Junos OS Application Package Installation
- Downloading and Installing the Junos OS Application Signature Package Manually
- Verifying the Junos OS Application Identification Extracted Application Package

## Downloading Junos OS Application Signature Package from A Proxy Server

You can download and install the application signature package that is hosted on an external server on your firewall. When you download the signature package, the request is routed through the proxy host to the actual server hosting the signature package. The proxy host relays the response back from the actual host. The download retrieves the application package from the [Juniper Networks security website](https://www.juniper.net/us/en/threatlabs/application-signatures.html)..

Support for the proxy profile configuration is available for only HTTP connections.

To enable downloading signature package from the proxy server:

1.

Configure a profile with host and port details of the proxy server using the `set services proxy profile` command.

Example:

2.

Download the application package from the proxy host.

Example:

3.

Optionally configure proxy authentication within the proxy profile. By setting a username and password, you can ensure secure access to external feeds and services.

This step ensures secure, authenticated HTTPS communication through a proxy to prevent unverified data sources from interacting with protected network environments.

4.

From operational mode, enter the `show services application-identification status` command.

Example:

In the command output, you can find the proxy profile details in `Proxy Profile ` and `Proxy Address` fields.

5.

(Optional) You can disable the proxy server for downloading application signature package when not required using the following option:

Example:

## Download and Install Application Signature Package As Part of the IDP Security Package

You can download and install application signatures through intrusion detection and prevention (IDP) security package. In this case, both IDP signature pack and application signature pack are downloaded with a single command.

Use the following steps to diwnload and install application signature package:

1.

Download the signature database.

Note:

Downloading the database might take some time depending on the database size and the speed of your Internet connection.

2.

Check the security package download status.

3.

Install the attack database.

Note:

Installing the attack database might take some time depending on the security database size.

4.

Check the attack database install status. The command output displays information about the downloaded and installed versions of the attack database.

5.

Confirm your IDP security package version.

6.

Confirm your application identification package version.

### See Also

- [request security idp security-package install](https://www.juniper.net/documentation/en_US/junos/topics/reference/command-summary/request-security-idp-security-package-install.html)
- [request security idp security-package download](https://www.juniper.net/documentation/en_US/junos/topics/reference/command-summary/request-security-idp-security-package-download.html)
- [Updating the IDP Signature Database Overview](https://www.juniper.net/documentation/en_US/junos/topics/topic-map/security-idp-signature-database.html)
- [Understanding the IDP Signature Database](https://www.juniper.net/documentation/en_US/junos/topics/topic-map/security-idp-signature-database.html)

## Scheduling the Application Signature Package Updates As Part of the IDP Security Package

The configuration instructions in this example describe how to setup automatic updates of application identification signature package (part of IDP security package) at a specified date and time.

- Requirements
- Overview
- Configuration
- Verification

### Requirements

Before you begin:

-

Ensure that your security device has a connection to the Internet to download security package updates.

Note:

DNS must be set up because you need to resolve the name of the update server.

-

Ensure that you have installed the application identification feature license.

### Overview

In this example, you want to download the current version of the application signature package periodically. The download should start at 11:59 PM on December 10. To maintain the most current information, you want to update the package automatically every 2 days from your company’s intranet site.

### Configuration

#### Procedure

- GUI Quick Configuration
- Step-by-Step Procedure

##### GUI Quick Configuration

To set up the automatic download and periodic update with the J-Web interface:

###### Step-by-Step Procedure

1.

Enter `Configure>Security>IDP>Signature Updates` to display the Security IDP Signature Configuration page.

2.

Click `Download Settings` and modify the URL: https://signatures.juniper.net/cgi-bin/index.cgi

3.

Click the `Auto Download Settings` tab, and modify the following fields:

-

Interval: 48

-

Start Time: 2013-12-10.23:59:55

-

Enable Schedule Update: Select the check box.

4.

Click `Reset Setting` to clear the existing fields, enter the new values. Click `OK`.

5.

Click `Commit Options>Commit` to commit your changes.

6.

Click `Check Status` to monitor the progress of an active download or update, or to check the outcome of the latest update.

##### Step-by-Step Procedure

To use the CLI to automatically update the Junos OS application signature package:

1.

Specify the URL for the security package. The security package includes the detector and the latest attack objects and groups. The following statement specifies https://signatures.juniper.net/cgi-bin/index.cgi as the URL for downloading signature database updates:

2.

Specify the time and interval for download. The following statement sets the interval as 48 hours and the start time as 11:55 pm on December 10, 2013:

3.

Enable an automatic download and update of the security package.

4.

If you are done configuring the device, commit the configuration.

### Verification

Confirm that the application signature package is being updated properly.

#### Verifying application signature package

- Purpose
- Action
- Meaning

##### Purpose

Verify services application identification version

##### Action

From operational mode, enter the `show services application-identification version` command.

##### Meaning

The sample output shows that, the services application identification version is 1884.

### See Also

- Understanding the Junos OS Application Package Installation
- Downloading and Installing the Junos OS Application Signature Package Manually
- Verifying the Junos OS Application Identification Extracted Application Package

## Example: Downloading and Installing the Application Identification Package in Chassis Cluster Mode

This example shows how to download and install the application signature package database to a device operating in chassis cluster mode.

### Downloading and Installing the Application Identification Package

- Step-by-Step Procedure
- Step-by-Step Procedure

#### Step-by-Step Procedure

The following example requires you to navigate various levels in the configuration hierarchy. For instructions on how to do that, see CLI User Guide.

To download and install an application package:

1.

Download the application package on the primary node.

`{primary:node0}[edit]`

`user@host>` request services application-identification download

2.

Check the application package download status.

`{primary:node0}[edit]`

`user@host>` request services application-identification download status

On a successful download, the following message is displayed

The application package is installed in the application signature database on the primary node, and application identification files are synchronized on the primary and secondary nodes.

3.

Update the application package using `install` command.

`{primary:node0}[edit]`

`user@host>` request services application-identification install

4.

Check the application package update status. The command output displays information about the downloaded and installed versions of the application package.

`{primary:node0}[edit]`

`user@host>` request services application-identification install status

Note:

It is possible that an application signature is removed from the new version of an application signature database. If this signature is used in an existing application firewall policy on your device, the installation of the new database will fail. An installation status message identifies the signature that is no longer valid. To update the database successfully, remove all references to the deleted signature from your existing policies and groups, and rerun the install command.

Note:

While downloading the application signature package on the primary node, sometimes, due to unexpected failover, the primary node might not able to download the application signature package completely. As a workaround, you must delete the /var/db/appid/sec-download/.apppack_state and restart the device.

#### Step-by-Step Procedure

To uninstall an application package:

1.

Uninstall the application package using `uninstall` command.

`{primary:node0}[edit]`

`user@host>` request services application-identification uninstall

2.

Check the uninstall status of the application package.

`{primary:node0}[edit]`

`user@host>` request services application-identification uninstall status

3.

Check the uninstall status of protocol bundle:

- Requirements
- Overview

### Requirements

Before you begin:

-

Set the chassis cluster node ID and cluster ID. See Example: Setting the Node ID and Cluster ID for Security Devices in a Chassis Cluster .

-

Ensure that your security device has a connection to the Internet to download security package updates.

Note:

DNS must be set up because you need to resolve the name of the update server.

-

Ensure that you have installed application identification feature license.

### Overview

If you use application identification, you can download the predefined application signature package database. Juniper Networks regularly updates the database and makes it available on the Juniper Networks website. This package includes application objects that can be used to match traffic in IDP, application firewall policies, and application tracking. For more details, see Understanding the Junos OS Application Package Installation.

When you download the application identification security package on a device operating in chassis cluster mode, the security package is downloaded to the primary node and then synchronized to the secondary node.

### See Also

- Understanding the Junos OS Application Package Installation
- Verifying the Junos OS Application Identification Extracted Application Package

## Verifying the Junos OS Application Identification Extracted Application Package

- Purpose
- Action

### Purpose

After successful download and installation of the application package, use the following commands to view the predefined application signature package content.

### Action

-

View the current version of the application package:

-

View the current status of the application package:

### See Also

- Understanding the Junos OS Application Package Installation
- Downloading and Installing the Junos OS Application Signature Package Manually

## Uninstalling the Junos OS Application Identification Application Package

You can uninstall the predefined application package. The uninstall operation will fail if there are any active security policies referenced in the predefined application signatures in the Junos OS configuration

To uninstall application package:

1. Uninstall the application package:
2. Check the uninstall operation status of the application package. The command output displays information about the uninstall status of the application package and protocol bundle.

-

Check the uninstall status:

-

Check the uninstall status of protocol bundle:

The application package and protocol bundle are uninstalled on the device. To reinstall application identification, you need to download application package and reinstall it again.

### See Also

- request services application-identification uninstall
- request services application-identification uninstall status

## Application Signature Package Rollback

Starting in Junos OS Release 20.3R1, you can rollback the current version of application signature pack to the previous version by one of the following methods:

- Automatic Rollback
- Manual Rollback

### Automatic Rollback

In case of application signature package installation failure, the system automatically rolls back to the previous version of the application signature package that is currently installed on your security device.

When you download and install the application signature package on a device operating in chassis cluster mode, if the installation fails on a node, the system rolls back to the previous version of the application signature. The device displays a minor alarm on the same node where installation fails and rollback succeeds.

Example:

Check application signature package rollback status when installation failed and the rollback completes successfully.

### Manual Rollback

You can manually rollback the application signature package to the previous installed version using the following steps:

1.

Rollback the application signature package to the previous version.

2.

Check the rollback status.

Note the following for manual rollback of an application signature package:

-

Once you rollback application signature package version manually from version Y to version X, the scheduled auto-update of an application signature package is skipped until a new version Z, which is higher than the version Y, is available.

-

You can download and install application signatures through intrusion detection and prevention (IDP) security packages. In this case, if AppID installation fails during the IDP install, AppID rolls back to the previous version and IDP installation continues with the requested version. In such cases, IDP and AppID might have different versions.

-

Application signature package installation does not proceed if there is any corruption, deletion, or modification of downloaded signature package files. In such cases, the following message is displayed:

-

When your security device does not include any previous version application signature package and you attempt to rollback application signature package, the device displays the following error message:

## Grouping Newly Added Application Signatures

We’ve enhanced the application signature package by grouping all newly added application signatures under `junos:all-new-apps` group. When you download the application signature package on your security device, the entire predefined application group is downloaded and available for you to configure in security policy as shown in the below example:

We’ve also introduced a list of application tags in the application signature package. You can group similar applications on those predefined tags that are based on application attributes. By doing so, you can consistently reuse the application groups when you define security policies.

Example

In the above example, you configure tag-based application group with tags `remote-access` and `web` and another tag group with `social_networking`. All the applications which are having tags as either `web` or `remote-access` and `social_networking` will be added to the application group.

Grouping of similar applications based on tags help you to consistently reuse the application groups when defining security policies.

- Migration of New Applications to Normal Applications:
- Application Signatures Package Enhancements

### Migration of New Applications to Normal Applications:

The junos:all-new-apps group contains a set of all new applications in the installed application signature pack on your security device compared to previously installed signature pack. If you decide to install a newer version of the application signature package, that version will contain a new set of applications in the junos:all-new-apps group.

You can chose to migrate the new applications to normal applications in your existing application signature package. This migration will help you to consistently maintain rules in security policy which are created specific to the new applications whenever you upgrade to newer application signature versions in future.

You can use the following new commands to move the applications tagged as new applications to normal applications:

-

To migrate only specified new applications as normal application, use the following command:

-

To migrate all new applications as normal applications, use the following command:

After you run these commands, application will no longer be tagged as new and will not be part of the `junos:all-new-apps` group.

### Application Signatures Package Enhancements

We've introduced the following enhancements to the application signature package:

- Support for FTP data context propagation
- Skipping of deep packet inspection (DPI) for the sessions offloaded by advanced policy-based routing (APBR) on application system cache (ASC) hit. (When only APBR service is enabled.)
- Forceful installation of the application signature pack over the same version of signature pack. See request services application identification install ignore duplicate version check
- Display of the application signature pack release date in the CLI command output. See show services application-identification version
- Display of the list of deprecated application signatures available in the installed signature pack in the CLI command output. See show services application identification application obsolete applications

## Application Signatures Package Installation Enhancements

You can use the following enhanced application signature package installation options:

- Application Signature Package Installation Failure
- Auto Rollback Enhancement
- Application Signature Package Installation on a Chassis Cluster Setup

### Application Signature Package Installation Failure

During application signature package installation, if an error occurs, or the process unexpectedly crashes, the installation automatically stops and reverts to the previously installed version.

The system displays the following error messages when you try to check download status of the faulty application signature package:

- With specified the application signature package version:
- With out specified application signature package version:

The system displays following messages when you check application signature installation status:

-

When application package installation is completed and being validated for any defects:

-

When trying to install application signature package which is marked as faulty:

-

When the installed application signature package is detected as faulty:

You can see the details of the failed version using the following command:

For scheduled the automatic update of application signature package: While installation is in-progress, and if the installation package has any issues, the system rolls back the application signature package to the previous version. During the next auto update, the system does not continue with the problematic signature package for download and installation.

### Auto Rollback Enhancement

The auto rollback feature now enables the system to revert to a previously working version of the application signature package. Additionally, it retains the previously designated rollback version in the event of any issues during application signature package installation

For example, if your device currently has application signature package version Y, and you’ve set the rollback version as X, here’s what happens during an installation attempt:

- You try to install the new version Z.
- If any issues arise during installation or if version Z fails to install, the system automatically reverts back to the current version Y.
- The previously designated rollback version X remains unchanged.

In this way, the system ensures a smooth transition by reverting to a known working version if needed.

### Application Signature Package Installation on a Chassis Cluster Setup

When using a chassis cluster setup, the system first installs the application signature package on the primary node and checks for any issues or problems.

Application signature package installation starts immediately on the primary node. During installation, the secondary node waits for the primary node to complete the validation of the installation package. If the validation is successful, then the system proceeds to install the same package on the secondary node, otherwise, it skips the installation.

You can check the installation status using the following command:

If the installation fails on the primary node, then rollback happens only on the primary node. Similarly if the installation fails on the secondary node, then rollback is triggered on secondary node only.

When the installation fails, system displays following messages:

**Primary Node**

**Secondary Node**

When a node changes from primary state to the secondary state while installation is in-progress on the primary node, then the system displays the following message:

**Primary Node**

**Secondary Node**

If the primary system can not update the secondary node within time (approximately 35 minutes) due to unexpected issues, the installation process on the secondary system will be canceled.

Once the primary node completes the installation and validation, the system initiates the installation on the secondary node. In case change in the primary and secondary roles due to a failover, then the previous-secondary node (now primary) continues to install the signature package.

## Application Signatures Package Major and Minor Versions

We've enhanced application signature package installation with following features:

- Installation Status to the Signature Package Server
- Major and Minor Signature Package
- Downloading Minor-Only Signature Package
- Downgrading Application Signature Package Version
- Offline Application Identification (AppID) Update
- Syslog Message for Deprecated Applications
- List Deprecated Application Groups

### Installation Status to the Signature Package Server

Application signature engine sends the status to the signature package server for installation success or failure. During application signature package installation, if errors are found in the package, installation stops and reverts to the previous active version and status is sent to the server. If multiple devices report a faulty application signature package, the server analyzes this data, marks the package as invalid, and prevents future downloads.

Marking a signature package as invalid is available only for the major signature package.

The signature package marked as invalid will not be available for future downloads only by CLI. Download and installation by Security Director and offline downloads display error message informing that the requested application package is not available for download.

### Major and Minor Signature Package

Now we support two types of signature packages are available for the updates:

- Major updates include IDP signatures, IDP detector, and application identification protobundle.
- Minor updates include regular signature updates.

Let’s understand the difference in major and minor updates with an example:

- The signature package version with protocol bundle released has version 3585. This is a major update. All minor signature packages post 3585 contain this updated protocol bundle until we have next major signature package update.
- The next release of package includes IDP detector and has version 3598. This is again a major update. All minor signature packages post 3598 contain this updated detector until we have next major update.

If your firewall is having major signature pack version 3598 and if you attempt to download minor version such as 3588 using manual download method or automatic download, then the download fails with the following error message:

### Downloading Minor-Only Signature Package

You can download an application signature package that is marked as minor. The default behavior does not check for major or minor version.

To set automatic download of the minor signature package:

Specifying `minor-only` in the command downloads the minor version of the signature package.

To download minor signature package:

Specifying `minor-only` in the command downloads the minor version of the signature package.

Check the available signature package versions:

The command displays all the available versions of the application signature package.

Check the available signature package versions:

The command displays all the latest version of the major application signature package.

View the version of your signature package:

The command displays application signature package version installed on your device in ` Application package version` field.

Check the version of the signature package from the Juniper Networks security website.

The command displays the latest version of both major and minor application signature packages, which are available on Juniper Networks security website.

### Downgrading Application Signature Package Version

You can downgrade your application signature package version by specifying the signature package version. Use the following steps to downgrade:

1.

Check the available signature package versions using the `show services application-identification recent-appid-sigpack-versions` command.

2.

Run the command to download the required version:

### Offline Application Identification (AppID) Update

Offline Application Identification (AppID) Update and associated features significantly enhance the manageability and serviceability of network systems, particularly in environments with limited connectivity.

The offline AppID update feature allows you to update the signature package from a local tar file using the following CLI command:

When you enter this command, the system uncompresses the signature package and places the extracted files in the proper locations on the device.

Example:

1. Copy or download the offline application package from the URL: *https://support.juniper.net/support/downloads/?p=282*
2. Enter the command to extract signature package:
3. Check the status of offline download of signature package:

The system displays the following error message when the package path is not correct:

4. Use the `request services application-identification install` command to install the signature package on the device.

The operation concludes with a system log message indicating whether the update was successful or if it encountered any errors, providing immediate feedback for troubleshooting. Example of syslog messages:

- The `APPIDD_APPPACK_OFFLINE_DOWNLOAD_RESULT: AppID sigpack offline download : Complete` confirms a successful update.
- The `APPIDD_APPPACK_OFFLINE_DOWNLOAD_RESULT: AppID sigpack offline download : Failed with error (AppID offline download package </var/tmp/...> does not exist)` indicates a failure along with a specific error message

This feature is particularly useful in the environments with limited or no Internet connectivity, such as remote locations or secure facilities.

### Syslog Message for Deprecated Applications

You can now manage deprecated applications and application groups. After performing a signature pack update, a system log message lists deprecated applications, helping you identify and manage outdated applications that might impact your security policies.

When handling deprecated applications, the system log message `APPIDD_DEPRECATED_APPLIST: Obsolete apps: app1, app2, app3, app4...` lists outdated applications, enabling you to take appropriate actions.

### List Deprecated Application Groups

You can list all the deprecated application groups using the following command:

The command allows you to list deprecated application groups, ensuring these groups do not interfere with device configuration and preventing commit failures due to hidden deprecated groups.

You can use the following system log message to view deprecated application groups:

## License Requirements

A separate license key for Application Security is no longer required. Instead, you must use the appropriate JSE or JSB software license corresponding to your product and device. See Change History Table.

This license enables you to:

- Download and install AppID signature database updates
- Access AppSecure features such as AppFW, AppQoS, and AppTrack

This marks a change from the previous model, where a dedicated Application Security subscription license had to be purchased and installed separately on each device.

To understand more about Junos OS Software Licensing, see the [Juniper Licensing Guide](https://www.juniper.net/documentation/en_US/junos/information-products/pathway-pages/licensing/licensing.html).

Refer to the product Data Sheets at [SRX Series Services Gateways](https://www.juniper.net/us/en/products-services/security/srx-series/) for details, or contact your Juniper Account Team or Juniper Partner.

Refer [Feature Explorer](https://apps.juniper.net/feature-explorer/select-platform.html?typ=1&category=Security&pid=21904600&platform=SRX4600&swtab=Junos%20OS) for features supported on a product in a software release.

### See Also

- [Adding New Licenses (CLI Procedure)](https://www.juniper.net/documentation/en_US/release-independent/licensing/topics/topic-map/license-types.html)

### Related Documentation

- Application Identification on SRX Series Firewalls
- Custom Application Signatures for Application Identification
- Predefined and Custom Application Groups for Application Identification

## Change History Table

Feature support is determined by the platform and release you are using. Use [Feature Explorer](https://apps.juniper.net/feature-explorer/) to determine if a feature is supported on your platform.

ReleaseDescription25.4X300-D10No separate license is required for application signature package download and installation on SRX400 and SRX440. You must download and install application signature package version 3890 or later on these devices.25.2R1Application Security is part of Junos Software Enhanced (JSE) license package for SRX5400, SRX5600, SRX5800, vSRX, and cSRX.25.2R1Application Security is part of Junos Software Base (JSB) software license package for SRX4120 devices.24.4R1Application signature installation is enhanced with status reporting, version-specific downgrades, and support for major and minor signature packages24.4R1We support offline AppID update and system log message listing deprecated applications.24.4R1Application signature installation includes auto-rollback on errors or crashes, reverting to the last working version, and in chassis clusters, the package installs first on the primary node for validation.23.4R1Application Security is part of Junos Software Base (JSB) software license package for SRX1600, SRX2300, SRX4300 devices.21.1R1We’ve enhanced the application signature package by grouping all newly added application signatures under `junos:all-new-apps` group. 21.1R1We've introduced the enhancements to the application signature package that includes support for FTP data context propagation, skipping of deep packet inspection (DPI) for the sessions offloaded by APBR on application system cache (ASC) hit, forceful installation of the application signature pack over the same version of signature pack. 21.1R1We have enhanced CLI commands to display application signature pack release date and display the list of deprecated application signatures in the installed signature pack .20.4R1System log messages are updated to display the application signature package download and installation results. 20.4R1Starting in Junos OS Release 20.4R1, system log messages are updated to display the application signature package download and installation results. 20.3R1You can rollback the current version of application signature pack to the previous version. 20.2R1Application Security is part of Junos Software Base (JSB) software license package for SRX380, SRX4600 devices.18.1R1Prior to Junos OS Release 18.1R1, Application Security is part of Junos Software Enhanced (JSE) license package for SRX1500, SRX300, SRX320, SRX340, SRX345, SRX4100, and SRX4200.
