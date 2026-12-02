---
name: messaging
description: Use UniTouch Messaging to list authorized CPaaS SMS and email apps and approved notification templates, prepare single-recipient drafts for review, and check delivery status.
---

## Connect and get started

If the user asks what they can do, explain that CPaaS can list their authorized apps and approved templates, prepare an SMS or email draft, and check a message's delivery. Suggest "Which CPaaS applications can I use?" as a read-only first check.

If the connection is missing or expired, ask the user to connect or reconnect CPaaS in their host, sign in to CPaaS, and select their company and apps. If access is denied, ask them to check app access and scopes. Lookups require `cpass.read`; drafts also require `cpass.prepare`. Never ask for passwords, API keys, or one-time codes.

## Prepare a notification

1. Use `cpass_capabilities_get` to list authorized apps, optionally filtered by `channel` (`SMS` or `EMAIL`). If no apps are returned, ask the user to check their authorization and app access. If several apps match, ask which one to use.
2. Use `cpass_templates_list` with the selected `appRef` to find the approved notification template and its required variable names. If no approved template matches, ask the user to choose or arrange approval for a template in CPaaS.
3. Ask for one recipient and any missing template values. Use an international number for SMS or an email address for email. Call `cpass_message_prepare` with `appRef`, `templateId`, `recipient`, and the required values as strings in the `variables` object. For requests involving multiple recipients, ask the user to select one.
4. Say the draft is awaiting confirmation. Show the returned `approvalUrl` as the CPaaS review link, and include the masked recipient and quoted amount with currency when available. The user reviews the message and confirms sending in CPaaS, even if they already said "send" in chat.

## Check a message

Use `cpass_delivery_get` with exactly one of `draftId` or `operationId`, or with both `appRef` and `messageId`. Report dispatch and delivery separately. `PROVIDER_SUBMITTED` means the provider accepted the submission. Report delivery only when the status is `DELIVERED`. If the outcome is unknown, keep checking the original reference. Create a replacement only after confirming that the original will not be sent and the user requests a new draft. If an unsent draft has expired, ask before preparing a replacement.
