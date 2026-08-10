---
title: "API Authentication and Authorization"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-api-authentication-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_API_Reference/Topics-Common-for-HEC/API-Authentication.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x API Authentication and Authorization Email Security provides authentication and authorization sequence using **Client ID** and a **Client Secret**. These are used t"
---

# API Authentication and Authorization

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_API_Reference/Topics-Common-for-HEC/API-Authentication.htm (capture: 2026-04-17, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration_API_Reference/Topics-Common-for-HEC/API-Authentication.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-04-17)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# API Authentication and Authorization

Email Security provides authentication and authorization sequence using **Client ID** and a **Client Secret**. These are used to obtain an API Access Token and sign all the requests sent to the API.

## Generating API Keys

For the procedure to generate the and , see *[Check Point Portal Administration Guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Infinity-Portal-Admin-Guide/Default.htm?cshid=ID006)*.

# Generating API Access Token

## URI - POST

To use this endpoint, send a POST request to retrieve the API Access Token: `/auth/external`

### Request

The request includes the and the in the body and the returned value is the API Access Token.

The API Access Token is used under the header of each of the API endpoints defined in this guide.

### Request sample (CURL format)

Copy

```
curl -d '{
            "clientId":"$CLIENT_ID",
            "accessKey":"$CLIENT_SECRET"
        }'
     -H "Content-Type: application/json"
     -X POST https://cloudinfra-gw.portal.checkpoint.com/auth/external
```

31 March 2026 [© 2022 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
