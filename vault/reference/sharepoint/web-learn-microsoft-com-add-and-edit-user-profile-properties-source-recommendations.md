---
title: "Add and edit user profile properties in SharePoint - SharePoint in Microsoft 365 | Microsoft Learn"
type: reference
domain: sharepoint
slug: web-learn-microsoft-com-add-and-edit-user-profile-properties-source-recommendations
tier: reference
source: http://learn.microsoft.com/en-us/sharepoint/add-and-edit-user-profile-properties?source=recommendations
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Skip to main content This browser is no longer supported. Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support. [Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer"
---

# Add and edit user profile properties in SharePoint - SharePoint in Microsoft 365 | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from http://learn.microsoft.com/en-us/sharepoint/add-and-edit-user-profile-properties?source=recommendations (capture: 2023-05-29, via wayback).
> Cite as `web:http://learn.microsoft.com/en-us/sharepoint/add-and-edit-user-profile-properties?source=recommendations (Microsoft Learn — SharePoint Server documentation, fetched 2023-05-29)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/OfficeDocs-SharePoint/blob/public/SharePoint/SharePointOnline/add-and-edit-user-profile-properties.md)

# Add and edit user profile properties in SharePoint

- Article
- 02/21/2023
-

If your organization uses the cloud identity model, your user accounts are stored in Azure AD and you can manage most user profile info in the Microsoft 365 admin center. For info, see Edit or change a user in Microsoft 365. You can also manage user profiles (including adding user pictures and defining user managers) in the Azure AD admin center. For info, see Add or change profile information for a user in Azure Active Directory. If you need to create custom user profile properties, such as languages spoken, emergency contact info, or sales account, you can use user properties in SharePoint. Note that these properties are NOT synced back to Azure AD.

## Add a property for a user profile

1. Go to [**More features** in the new SharePoint admin center](https://go.microsoft.com/fwlink/?linkid=2185077), and sign in with an account that has admin permissions for your organization.

Note

If you have Office 365 operated by 21Vianet (China), [sign in to the Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=850627), then browse to the SharePoint admin center and open the More features page.

1.

Under **User profiles**, select **Open**.

2.

Under **People**, select **Manage User Properties**.

3.

Select **New Property**.

4.

In the **Name** box, enter a unique name for the property.

5.

In the **Display Name** box, enter the profile property name that will be displayed to all users. (This name doesn't have to be unique.)

6.

In the **Type** list, select the data type for the property.

Note

If you select **string (Multi Value)**, the property will be permanently set as a multi-valued property. You cannot change this setting after you select **OK**. You can only delete the property and add it again as a new single-value property.

7.

If you selected binary, HTML, or string, use the **Length** box to enter the maximum number of characters allowed for property values.

8.

If you selected string and want to associate the profile property with a managed metadata term set, select **Configure a Term Set to be used for this property**. Then select a term set from the list.

9.

Make sure **Default User Profile Subtype** is selected so the default user profile subtype is associated with this user profile property.

10.

In the **Description** box, enter the instructions or information that is displayed to users about this profile property.

11.

In the **Policy Settings** section, select the policy setting and default privacy setting that you want for this property. Select the **User can override** box to enable users to override these settings.

12.

If you want users to be able to change this profile information for themselves, select **Allow users to edit values for this property**.

13.

In the **Display Settings** section, specify whether and how the property will be viewed by users.

14.

In the **Search Settings** section, select **Alias** if the property is the equivalent of a user's name. For example, you might do this if you create a property for a "Stage name" and want searches for all documents by John Kane to return the same results as searches for the user's real name. Select the **Indexed** if you want searches to return all the user profiles matching that property. For example, if you have a property for "University," a search for that value would return all alumni from that university.

Note

The **Alias** check box is available only if you set the **Default Privacy Setting** > **Everyone**.

15.

Select **OK**.

## Edit or delete a property you added

1. Go to [**More features** in the new SharePoint admin center](https://go.microsoft.com/fwlink/?linkid=2185077), and sign in with an account that has admin permissions for your organization.

Note

If you have Office 365 operated by 21Vianet (China), [sign in to the Microsoft 365 admin center](https://go.microsoft.com/fwlink/p/?linkid=850627), then browse to the SharePoint admin center and open the More features page.

1.

Select **User profiles**, and then select **Open**. Under **People**, choose **Manage User Properties**.

2.

In the **Property Name** column, select the profile property that you want to change, and then select **Edit** or **Delete**.

3.

Edit the elements you want to change.

Note

Some elements of profile properties, such as the **Type** element, are unavailable because they can't be edited. To define these elements, create a new property. The exception is the Source Data Connection property. It's predefined in SharePoint and can't be changed.

4.

When you're done, select **OK**.

## Synchronize custom properties

Custom properties from Active Directory or Azure AD are not synchronized with SharePoint. For info about bulk updating custom user profile properties by using PowerShell, see Call the import API from PowerShell.

## Need more help?

If you have technical questions about this topic, you may find it helpful to post them on the [SharePoint discussion forum](https://social.technet.microsoft.com/Forums/sharepoint/home?forum=onlineservicessharepoint). It's a great resource for finding others who have worked with similar issues or who have encountered the same situation.

## Feedback

Submit and view feedback for

[This product](https://feedbackportal.microsoft.com/feedback/forum/06735c62-321c-ec11-b6e7-0022481f8472) This page [View all page feedback](https://github.com/MicrosoftDocs/OfficeDocs-SharePoint/issues)

---

## Additional resources
