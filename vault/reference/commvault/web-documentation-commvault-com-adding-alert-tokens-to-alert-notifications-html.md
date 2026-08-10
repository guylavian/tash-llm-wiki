---
title: "Adding Alert Tokens to Alert Notifications"
type: reference
domain: commvault
slug: web-documentation-commvault-com-adding-alert-tokens-to-alert-notifications-html
tier: reference
source: https://documentation.commvault.com/11.16/adding_alert_tokens_to_alert_notifications.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "An alert token is a placeholder that can be added to an alert notification so that the notification message includes the data the token represents. For example, if <CLIENT LIST> is added to an alert notification, after the notification is generated, the message will include a lis"
---

# Adding Alert Tokens to Alert Notifications

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.16/adding_alert_tokens_to_alert_notifications.html (capture: 2024-06-13, via wayback).
> Cite as `web:https://documentation.commvault.com/11.16/adding_alert_tokens_to_alert_notifications.html (Commvault product documentation, fetched 2024-06-13)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

An alert token is a placeholder that can be added to an alert notification so that the notification message includes the data the token represents. For example, if <CLIENT LIST> is added to an alert notification, after the notification is generated, the message will include a list of clients.

The type of alert and the type of notification determine the tokens that are available. For more information, see Tokens by Alert Type and Notification Type.

#### Procedure

1.

From the CommCell Console ribbon, on the **Home** tab, click **Alerts**.

2.

In the **Alerts** dialog box, select the ***alert*** and click **Edit**.

3.

From the **Modify Alert Wizard** dialog box, select **Notification Type(s) Selection** in the left pane.

4.

From the token list, select the token you want to add to the alert notification, and then click **Add Token**.

For descriptions of the tokens, see Available Alert Tokens.

**Note:** For Workflow notifications, tokens can be selected from the list in the **Value** field of the workflow input parameter table displayed after a workflow is selected. You can select any of the available tokens for each input parameter.

5.

Repeat step 4 until all of the tokens are added.

6.

Click **Finish**.

- Procedure

Loading...
