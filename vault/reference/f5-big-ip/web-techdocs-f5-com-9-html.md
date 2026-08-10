---
title: "Protecting Sensitive Data with Data Guard"
type: reference
domain: f5-big-ip
slug: web-techdocs-f5-com-9-html
tier: reference
source: https://techdocs.f5.com/content/kb/en-us/products/big-ip_asm/manuals/product/asm-implementations-11-5-0/9.html
family: web-techdocs-f5-com
documentKind: "Web"
abstract: "**Manual Chapter** : Protecting Sensitive Data with Data Guard Applies To: Show Versions BIG-IP ASM - 11.5.10, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1 About protecting sensitive data with Data Guard In some web applications, a response may contain s"
---

# Protecting Sensitive Data with Data Guard

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://techdocs.f5.com/content/kb/en-us/products/big-ip_asm/manuals/product/asm-implementations-11-5-0/9.html (capture: 2026-07-12, via commoncrawl).
> Cite as `web:https://techdocs.f5.com/content/kb/en-us/products/big-ip_asm/manuals/product/asm-implementations-11-5-0/9.html (F5 BIG-IP TechDocs, fetched 2026-07-12)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

**Manual Chapter** : Protecting Sensitive Data with Data Guard

## Applies To:

Show Versions

### BIG-IP ASM

- 11.5.10, 11.5.9, 11.5.8, 11.5.7, 11.5.6, 11.5.5, 11.5.4, 11.5.3, 11.5.2, 11.5.1

## About protecting sensitive data with Data Guard

In some web applications, a response may contain sensitive user information, such as credit card numbers or social security numbers (U.S. only). The Data Guard feature can prevent responses from exposing sensitive information by masking the data (this is also known as response scrubbing).

Note: When you mask the data, the system replaces the sensitive data with asterisks (****). F5 Networks recommends that you enable this setting especially when the security policy enforcement mode is transparent. Otherwise, when the system returns a response, sensitive data could be exposed to the client.

Using Data Guard, you can configure custom patterns using PCRE regular expressions to protect other forms of sensitive information, and indicate exception patterns not to consider sensitive. You can also specify which URLs you want the system to examine for sensitive data.

The system can examine the content of responses for specific types of files that you do not want to be returned to users, such as ELF binary files or Microsoft Word documents. File content checking causes the system to examine responses for the file content types you select, and to block sensitive file content (depending on the blocking modes), but it does not mask the sensitive file content.

## Response headers that Data Guard inspects

Data Guard examines responses that have the following content-type headers:

- "text/..."
- "application/x-shockwave-flash"
- "application/sgml"
- "application/x-javascript"
- "application/xml"
- "application/x-asp"
- "application/x-aspx"
- "application/xhtml+xml"

You can configure one additional user-defined response content-type using the system variable user_defined_accum_type. If response logging is enabled, these responses can also be logged.

## Protecting sensitive data

You can configure the system to protect sensitive data. If a web server response contains a credit card number, U.S. Social Security number, or pattern that matches a pattern, then the system responds based on the enforcement mode setting.

1. On the Main tab, click Security > Application Security > Data Guard. The Data Guard screen opens.
2. In the Current edited policy list near the top of the screen, verify that the edited security policy is the one you want to work on.
3. Select the Data Guard check box.
4. If you want the system to consider credit card numbers as sensitive data, select the Credit Card Numbers check box.
5. If you want the system to consider U.S. social security numbers (in the form nnn-nn-nnnn, where n is an integer) as sensitive data, select the U.S. Social Security Numbers check box.
6. To specify additional sensitive data patterns that occur in the application:

1. Select the Custom Patterns check box.
2. In the New Pattern field, type a PCRE regular expression to specify the sensitive data pattern, then click Add. For example, 999-[/d][/d]-[/d][/d][/d][/d]. Tip: You can validate the regular expression using the tool at Security > Options > Application Security > RegExp Validator.
3. Add as many custom patterns as needed for the application.

7. To specify data patterns not to consider sensitive:

1. Select the Exception Patterns check box.
2. In the New Pattern field, type a PCRE regular expression to specify the sensitive data pattern, then click Add.
3. Add as many custom patterns as needed for the application.

8. If, in responses (when not blocked), you want the system to replace the sensitive data with asterisks (****), select the Mask Data check box. This setting is not relevant if blocking is enabled for the violation, because the system blocks responses containing sensitive data.
9. To review responses for specific file content (for example, to determine whether someone is trying to download a sensitive type of document):

1. For the File Content Detection setting, select the Check File Content check box. The screen displays a list of available file types.
2. Move the file types you want the system to consider sensitive from the Available list into the Members list.

10. To specify which URLs to examine for sensitive data, use the Enforcement Mode setting:

- To inspect all URLs, use the default value of Ignore URLs in list, and do not add any URLs to the list.
- To inspect all but a few specific URLs, use the default value of Ignore URLs in list, and add the exceptions to the list.
- To inspect only specific URLs, select Enforce URLs in list, and add the URLs to check to the list.

When adding URLs, you can type either explicit (/index.html) or wildcard (*xyz.html) URLs.

When the system detects sensitive information in a response, it generates the Data Guard: Information leakage detected violation (if the violation is set to alarm or block). If the security policy enforcement mode is set to blocking and the violation is set to block, the system does not send the response to the client.

[Contact Support](https://www.f5.com/company/contact/regional-offices#product-support)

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

©2023 F5 Networks, Inc. All rights reserved.

[Trademarks](https://f5.com/about-us/policies/trademarks) [Policies](https://f5.com/about-us/policies) [Privacy](https://f5.com/about-us/policies/privacy-policy) [California Privacy](https://www.f5.com/company/policies/F5-California-privacy-summary) [Do Not Sell My Personal Information](https://www.f5.com/company/policies/privacy-notice#no-sell)
