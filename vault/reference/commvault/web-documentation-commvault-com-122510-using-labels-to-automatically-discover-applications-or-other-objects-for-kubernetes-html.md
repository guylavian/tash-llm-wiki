---
title: "Using Labels to Automatically Discover Applications or Other Objects for Kubernetes"
type: reference
domain: commvault
slug: web-documentation-commvault-com-122510-using-labels-to-automatically-discover-applications-or-other-objects-for-kubernetes-html
tier: reference
source: https://documentation.commvault.com/11.22/essential/122510_using_labels_to_automatically_discover_applications_or_other_objects_for_kubernetes.html
family: web-documentation-commvault-com
documentKind: "Web"
abstract: "Select checkboxes from the left navigation to add pages to your PDF Using Labels to Automatically Discover Applications or Other Objects for Kubernetes ** ** PDF this page PDF more pages **Updated Monday, March 22, 2021 On this page ** You can use labels to automatically discover"
---

# Using Labels to Automatically Discover Applications or Other Objects for Kubernetes

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://documentation.commvault.com/11.22/essential/122510_using_labels_to_automatically_discover_applications_or_other_objects_for_kubernetes.html (capture: 2021-08-05, via wayback).
> Cite as `web:https://documentation.commvault.com/11.22/essential/122510_using_labels_to_automatically_discover_applications_or_other_objects_for_kubernetes.html (Commvault product documentation, fetched 2021-08-05)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Select checkboxes from the left navigation to add pages to your PDF

# Using Labels to Automatically Discover Applications or Other Objects for Kubernetes

** **

PDF this page PDF more pages

**Updated Monday, March 22, 2021

## On this page **

You can use labels to automatically discover applications or other objects. Commvault searches for all API resources in a namespace, and includes the API resources in backups.

## Procedure

1.

From the navigation pane, go to Protect > Kubernetes.

The Clusters page appears.

2.

In the Name column, click the cluster.

The cluster page appears.

3.

Click an application group.

The application group properties page appears.

4.

Under Content, click Manage.

The Application group content dialog box appears.

5.

To define labels to automatically discover applications or other objects, perform the following steps:

1.

Click Add Label selector.

The Add Label selector page appears.

2.

In the Value box, type the label associated with a Kubernetes object.

Examples of apptype label

-

To discover all production applications that have the label `apptype=production` in the development namespace, enter the following:

```
apptype=production -n development
```

-

To discover all production applications from all namespaces that have the label `apptype=production`, enter the following:

```
apptype=production --all-namespaces
```

**

Note: You cannot use wildcards in labels.

3.

Click OK.

6.

Click OK.

## Creating your PDF

Your PDF is being created and will be ready soon.

We can send you a link when your PDF is ready to download.
