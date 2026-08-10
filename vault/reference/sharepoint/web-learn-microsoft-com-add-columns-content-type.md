---
title: "Add columns to a content type - SharePoint in Microsoft 365 | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-add-columns-content-type
tier: reference
source: https://learn.microsoft.com/en-us/SharePoint/add-columns-content-type
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Add columns to a content type - SharePoint in Microsoft 365 | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/SharePoint/add-columns-content-type (capture: 2023-12-02, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/SharePoint/add-columns-content-type (Microsoft Learn — SharePoint Server documentation, fetched 2023-12-02)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/OfficeDocs-SharePoint/blob/public/SharePoint/SharePointOnline/add-columns-content-type.md)

# Add columns to a content type

- Article
- 02/21/2023
-

The columns for a content type represent metadata. To add a metadata element, add a new column.

For example, your organization might want to track specific metadata for purchase orders, such as account number, project number, and project manager. If you add columns for this information to the purchase order content type, SharePoint prompts users to provide the information when they save their work. In addition, if you add the content type to a list or library, you can define a view to display the columns.

You can customize content types by adding columns of the types you need. You can also change the order of columns and specify if they are required fields.

## Add a column to a content type

To add a column to a content type, follow these steps:

1.

Go to [Content type gallery in the SharePoint admin center](https://go.microsoft.com/fwlink/?linkid=2185074), and sign in with an account that has admin permissions for your organization. The Content type gallery page isn't available if you have the global reader role.

2.

Under the **Site content type** column, select the name of the site content type to which you want to add a column.

3.

Under **Site columns**, from the **Add site column** dropdown, select **Add from existing site columns**. The **Add from existing site columns** panel appears.

4.

In the **Select site columns from existing category** section, select **Add** or **Remove** to add or remove columns from the choices that appear. You can choose a category to narrow the list of available columns.

5.

In the **Update List and Site Content Types** section, decide whether you want to update all site and content types that inherit from this content type with the settings on this page.

6.

Select **Save**.

## Change column order

To change column order for a content type, follow these steps.

**To change column order on a content type**

1.

Go to [Content type gallery in the SharePoint admin center](https://go.microsoft.com/fwlink/?linkid=2185074), and sign in with an account that has admin permissions for your organization. The Content type gallery page isn't available if you have the global reader role.

2.

Under the **Site content type** column, select the name of the site content type to which you want to change a column's order. That site content type page appears.

3.

Under **Site columns**, in the **Name** column, select the column that you want to change its order.

4.

Select the vertical ellipsis to the right of the site column name you selected, and from the dropdown, select **Reorder site columns** and then select from the following four choices:

-

**Move to top**

-

**Move up**

-

**Move down**

-

**Move to bottom**

## Make a column required, optional, or hidden

To make a column required, optional, or hidden, follow these steps.

**To make a column required, optional, or hidden**

1.

Go to [Content type gallery in the SharePoint admin center](https://go.microsoft.com/fwlink/?linkid=2185074), and sign in with an account that has admin permissions for your organization. The Content type gallery page isn't available if you have the global reader role.

2.

Under the **Site content type** column, select the name of the site content type that you want to change a site content type by adding a column. That site content type page appears.

3.

Under **Site columns**, in the **Name** column, select the name of the column that you want to make optional, required, or hidden.

4.

Select **Edit site column settings**. The **Edit site column settings** panel appears.

5.

In the **Show or hide site column** section, do one of the following:

-

To show or hide this column in lists, check or clear **Show this column in lists**, respectively.

-

To make it optional for users to specify information for a column, select **Optional (may contain information)**.

-

To require users to specify information for a column, select **Required (must contain information)**.

6.

Under **Update sites and lists**, if you want to update all site and list content types that inherit from this content type with the settings on this page, check the box.

7.

Select **Save**.

Note

When you update the column name of an existing site column that is part of a published content type from the content type hub, ensure that the language of the target site and the language of the browser are the same for the latest site column name to appear correctly after the sync completes.

## Related topics

Remove columns from a content type

[Add columns to a content type](https://support.microsoft.com/office/1806e29e-8bcd-4058-b0e7-3aac40a3ae9a)

[Add a content type to a list or library](https://support.microsoft.com/office/917366ae-f7a2-47ad-87a5-9689a1884e60)

[Create, change, or delete a view of a list or library](https://support.microsoft.com/office/27ae65b8-bc5b-4949-b29b-4ee87144a9c9)

## Feedback

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/06735c62-321c-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com/MicrosoftDocs/OfficeDocs-SharePoint/issues)

---

## Additional resources
