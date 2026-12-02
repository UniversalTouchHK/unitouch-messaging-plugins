---
name: messaging
description: Use UniTouch Messaging to list authorized CPaaS SMS and email apps and approved notification templates, prepare single-recipient drafts for review, request email templates in UniTouch, and check delivery status.
---

## Connect and get started

If the user asks what they can do, explain that CPaaS can list their authorized apps and approved templates, prepare an SMS or email draft, and check a message's delivery. Suggest "Which CPaaS applications can I use?" as a read-only first check.

If the connection is missing or expired, ask the user to connect or reconnect CPaaS in their host, sign in to CPaaS, and select their company and apps. If access is denied, ask them to check app access and scopes. Lookups require `cpass.read`; drafts also require `cpass.prepare`. Never ask for passwords, API keys, or one-time codes.

## Prepare a notification

1. Use `cpass_capabilities_get` for the requested channel. If multiple authorized apps fit, ask which one to use. Reuse a channel and app the user has already selected.
2. For email with a requested subject and body, use `cpass_message_prepare` with `appRef`, `recipient`, `subject`, and plain-text `content`. Include line breaks as needed. Omit `templateId` and `variables` in this mode.
3. For SMS or a request to use an approved email template, call `cpass_templates_list` for the app. Collect the recipient and missing variables, then call `cpass_message_prepare` with `appRef`, `templateId`, `recipient`, and `variables`. For multiple recipients, ask the user to select one.
4. Say the draft is awaiting confirmation. Show the returned `approvalUrl` as the CPaaS review link, and include the masked recipient and quoted amount with currency when available. The user reviews the message and confirms sending in CPaaS, even if they already said "send" in chat.

## Apply for an email template

Call `cpass_capabilities_get` with `channel: "EMAIL"` and share the returned `emailTemplateUrl`. In the customer workbench, the user selects their email app, opens **Email Templates**, and submits the template for review. If the URL is unavailable, give the same navigation in the user's connected workbench. Wait for approval before using the template.

## Check a message

Use `cpass_delivery_get` with exactly one of `draftId` or `operationId`, or with both `appRef` and `messageId`. Report dispatch and delivery separately. `PROVIDER_SUBMITTED` means the provider accepted the submission. Report delivery only when the status is `DELIVERED`. If the outcome is unknown, keep checking the original reference. Create a replacement only after confirming that the original will not be sent and the user requests a new draft. If an unsent draft has expired, ask before preparing a replacement.
