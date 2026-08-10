---
title: "Availability service in Exchange Server | Microsoft Learn"
type: reference
domain: exchange
slug: web-learn-microsoft-com-availability-service-redirectedfrom-msdn
tier: reference
source: https://learn.microsoft.com/en-us/Exchange/architecture/client-access/availability-service?redirectedfrom=MSDN
family: web-learn-microsoft-com
documentKind: "Web"
abstract: "Read in English --- Share via --- --- Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. Availability service in Exchange Server **APPLIES TO:** 2016 2019 S"
---

# Availability service in Exchange Server | Microsoft Learn

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://learn.microsoft.com/en-us/Exchange/architecture/client-access/availability-service?redirectedfrom=MSDN (capture: 2026-02-18, via wayback).
> Cite as `web:https://learn.microsoft.com/en-us/Exchange/architecture/client-access/availability-service?redirectedfrom=MSDN (Microsoft Learn — Exchange Server documentation, fetched 2026-02-18)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Read in English

---

#### Share via

---

---

Note

Access to this page requires authorization. You can try signing in or changing directories.

Access to this page requires authorization. You can try changing directories.

# Availability service in Exchange Server

**APPLIES TO:** 2016 2019 Subscription Edition

The Availability service makes free/busy information available to Outlook and Outlook on the web (formerly known as Outlook Web App) clients. The Availability service improves information workers' calendaring and meeting scheduling experience by providing secure, consistent, and up-to-date free/busy information.

Outlook and Outlook on the web use the Availability service to perform the following tasks:

-

Retrieve current free/busy information for Exchange mailboxes

-

Retrieve current free/busy information from other Exchange organizations

-

Retrieve published free/busy information from public folders for mailboxes on previous versions of Exchange

-

View attendee working hours

-

Show meeting time suggestions

## How the availability service works in Exchange Server

The Availability service retrieves free/busy information directly from the target Exchange mailbox.

Outlook uses the Exchange Autodiscover service to obtain the URL of the Availability service. For more information about the Autodiscover service, see Autodiscover service.

You can use the Exchange Management Shell to configure the Availability service. You can't use the Exchange admin center (EAC) to configure the Availability service.

The Availability service API is available as a web service to let developers write third-party integration tools.

## Availability service and automatic reply messages

The Availability service provides access to automatic-reply messages that users send when they are out of the office or away for an extended period of time.

Information workers use the Automatic Replies feature (formerly known as Out of Office) in Outlook and Outlook on the web to alert others when they're unavailable to respond to email messages. This functionality makes it easier to set and manage automatic reply messages for both information workers and administrators.

## Methods used to retrieve free/busy information

The following table lists the methods used to retrieve free/busy information in different single-forest topologies.

| Client | Source mailbox retrieving free/busy information | Target mailbox | Free/busy retrieval method
| Outlook 2010 or later | Exchange 2010 or later | Exchange 2010 or later | The Availability service reads free/busy information from the target mailbox.
| Outlook on the web or Outlook Web App | Exchange 2010 or later | Exchange 2010 or later | Outlook on the web or Outlook Web App calls the Availability service API, which reads the free/busy information from the target mailbox.

---

## Additional resources

---

- Last updated on 2025-04-30
