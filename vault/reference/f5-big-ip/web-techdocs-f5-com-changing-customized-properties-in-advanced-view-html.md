---
title: "AskF5 | Manual Chapter: Changing Customized Properties in Advanced View"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-changing-customized-properties-in-advanced-view-html
tier: reference
source: https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-access-policy-manager-customization-14-0-0/changing-customized-properties-in-advanced-view.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Changing Customized Properties in Advanced View Applies To: Show Versions BIG-IP APM - 14.1.0, 14.0.0 Changing Customized Properties in Advanced View About Advanced Customization view Through the Advanced Customization view, you can directly edit PHP, CSS, Ja"
---

# AskF5 | Manual Chapter: Changing Customized Properties in Advanced View

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-access-policy-manager-customization-14-0-0/changing-customized-properties-in-advanced-view.html (capture: 2021-05-07, via wayback).
> Cite as `web:https://techdocs.f5.com/en-us/bigip-14-0-0/big-ip-access-policy-manager-customization-14-0-0/changing-customized-properties-in-advanced-view.html (F5 BIG-IP TechDocs, fetched 2021-05-07)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Changing Customized Properties in Advanced View

## Applies To:

Show Versions

### BIG-IP APM

- 14.1.0, 14.0.0

# Changing Customized Properties in Advanced View

## About Advanced Customization view

Through the Advanced Customization view, you can directly edit PHP, CSS, JavaScript, and HTML to control the display and function of web and client pages in Access Policy Manager. You can use the built-in editor to edit files, or you can copy and paste with an editing application of your choice.

### Editing files in Advanced View

Edit files in Advanced View to configure settings not easily set in General View.

1. On the Main tab, click AccessProfiles / PoliciesCustomizationAdvanced. The Customization tool appears in Advanced Customization view, displaying the Form Factor: Full/Mobile Browser settings in the left pane.
2. Select the resource type folder for Access Profiles or Webtops.
3. Navigate through the folder hierarchy to find the file you want to edit, and click it. The file appears in the built-in editor pane, with simple syntax highlighting.
4. Make the changes you require to the file. You can make changes in the editor screen, or you can edit in an external editor using copy and paste commands for your operating system.

- To save a draft of your changes without applying them, click the Save Draft button.
- To discard any changes saved with the Save Draft button, click Revert, and follow the instructions on the confirmation dialog box.

5. After you customize settings, click the Save icon at the top of the Customization tool.

#### Properties for access profiles in Advanced View

You can customize the following files for access profiles in Advanced View. | Files | Location | Description
| apm_edge.css | Customization SettingsAccess Profilesaccess_profileCommon | The CSS that controls the look and feel for BIG-IP®Edge Client® pages.
| header.inc | Customization SettingsAccess Profilesaccess_profileCommon | Specifies the page header content for access profile pages on all devices.
| apm_mobile_ppc.css | Customization SettingsAccess Profilesaccess_profileCommon | The CSS that controls the look and feel for pages on a PocketPC device.
| javascript_disabled.inc | Customization SettingsAccess Profilesaccess_profileCommon | The layout for the page that appears when JavaScript is disabled on the client.
| apm_mobile.css | Customization SettingsAccess Profilesaccess_profileCommon | The layout properties for access policy pages on any mobile device that is not a PocketPC.
| apm_full.css | Customization SettingsAccess Profilesaccess_profileCommon | The CSS and PHP code that controls the look and feel for pages on a web browser.
| footer.inc | Customization SettingsAccess Profilesaccess_profileCommon | The include that specifies the footer text line.
| apm.css | Customization SettingsAccess Profilesaccess_profileCommon | The PHP code that determines the CSS file that is used with a particular browser or device.
| access_notfound.inc | Customization SettingsAccess Profilesaccess_profileLogout | The HTML, JavaScript, and PHP code that presents a page when access is not granted.
| logout.inc | Customization SettingsAccess Profilesaccess_profileLogout | The HTML, JavaScript, and PHP code that presents a page when the user logs out. The file includes several options for different logout reasons.
| my.acl.inc | Customization SettingsAccess Profilesaccess_profileLogout | The HTML, JavaScript, and PHP code that presents a page when the access to a page is denied for one of several reasons, including by an ACL.
| http_401.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyLogon Pageslogon_page | The page that appears when and HTTP 401 error (unauthorized) occurs.
| logon.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyLogon Pageslogon_page | A PHP file that specifies the layout and items that appear on the logon page.
| decision_box.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyDecision Pagesdecision_box | Specifies the layout for the HTML that appears in a decision box.
| message_box.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyMessage Pagesmessage_box | Specifies the layout for the HTML that appears in a message box.
| access_notfound.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyEnding Pagesending | The HTML page that appears when access cannot be established.
| logout.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyEnding Pagesending | The HTML page that appears when session logout occurs for one of several reasons.
| my.acl.inc | Customization SettingsAccess Profilesaccess_profileAccess PolicyEnding Pagesending | The HTML page that appears when access is denied because of a login failure or ACL issue.
| Macro pages | Customization SettingsAccess Profilesaccess_profileMacrosmacro | Macros can include any of the logon page, decision page, and message page customization files as listed here.

#### Properties for webtops in Advanced View

You can customize the following files for webtops in Advanced View. | Files | Location | Description
| webtop_popup.css | Customization SettingsWebtopswebtop | The CSS that controls the look and feel for the webtop popup screen.
| desktopClass.js.inc | Customization SettingsWebtopswebtop | The JavaScript code that specifies how the webtop page is dynamically created.
| webtop_help.inc | Customization SettingsWebtopswebtop | The HTML code on the webtop page that provides the link to the webtop help page.
| hometab.inc | Customization SettingsWebtopswebtop | The JavaScript code that controls the look and feel for the Home tab.

#### Have a Question?

[Support and Sales >](https://www.f5.com/company/contact)

---

#### About F5

- [Corporate Information](https://f5.com/about-us)
- [Newsroom](https://f5.com/about-us/news)
- [Investor Relations](https://f5.com/about-us/investor-relations)
- [Careers](https://f5.com/careers)
- [About AskF5](https://support.f5.com/csp/about)

#### Education

- [Training](https://f5.com/education/training)
- [Certification](https://f5.com/education/certification)
- [F5 University](https://university.f5.com/)
- [Free Online Training](https://f5.com/education/training/free-courses)

#### F5 Sites

- [F5.com](https://f5.com/)
- [DevCentral](https://devcentral.f5.com/)
- [Support Portal](https://support.f5.com/csp/home)
- [Partner Central](https://partners.f5.com/)
- [F5 Labs](https://www.f5.com/labs)

#### Support Tasks

- [Read Support Policies](https://f5.com/support/support-policies)
- [Create Service Request](https://support.f5.com/csp/my-support/service-request)
- [Leave feedback [+]](https://support.f5.com/csp/siteFeedback)

©2020 F5, Inc. All rights reserved.

[Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [Trademarks](https://f5.com/about-us/policies/trademarks)
