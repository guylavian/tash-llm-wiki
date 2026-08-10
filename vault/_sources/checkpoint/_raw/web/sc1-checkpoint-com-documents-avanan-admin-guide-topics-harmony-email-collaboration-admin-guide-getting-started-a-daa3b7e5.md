

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Adding a New Domain to Microsoft 365

At times, organizations might add new domains to their Microsoft 365 account.

To provide continuous protection for the users in these domains using Avanan, these users must not have policies with protection mode for the first 48 hours after the transition.

To do that:

-

For all the existing policies (Threat Detection, DLP and Click-Time Protection) that are in protection mode, change the scope to exclude the users from the new domain.

-

For the users in the new domain, assign new policies with protection mode.

|

|

Note - After 48 hours from the transition, you can change the policy scope so that it protects all domains in the protection mode.

If you have any queries about how to apply these changes in the configuration, contact *[Avanan Support](https://www.avanan.com/#supportModal/)*.

14 April 2026 [© 2024 - 2026 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
