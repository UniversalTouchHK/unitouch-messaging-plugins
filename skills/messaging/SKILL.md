---
name: messaging
description: Use UniTouch Messaging to list authorized CPaaS SMS and email apps and approved notification templates, prepare single-recipient drafts for review, submit email templates for review, check delivery status and sending history, and read company balances.
---

## Connect and get started

If the user asks what they can do, summarize the available notification, template, sending history, delivery and balance tools. Suggest "Which CPaaS applications can I use?" as a read-only first check.

If the connection is missing or expired, ask the user to connect or reconnect CPaaS in their host, sign in to CPaaS, and select their company and apps. If access is denied, ask them to check app access and scopes. Lookups require `cpass.read`; drafts also require `cpass.prepare`. Never ask for passwords, API keys, or one-time codes.

## Prepare a notification

1. Use `cpass_capabilities_get` for the requested channel. If multiple authorized apps fit, ask which one to use. Reuse a channel and app the user has already selected.
2. For email with a requested subject and body, use `cpass_message_prepare` with `appRef`, `recipient`, `subject`, and plain-text `content`. Include line breaks as needed. Omit `templateId` and `variables` in this mode.
3. For SMS or a request to use an approved email template, call `cpass_templates_list` for the app. Collect the recipient and missing variables, then call `cpass_message_prepare` with `appRef`, `templateId`, `recipient`, and `variables`. For multiple recipients, ask the user to select one.
4. Say the draft is awaiting confirmation. Show the returned `approvalUrl` as the CPaaS review link, and include the masked recipient and quoted amount with currency when available. The user reviews the message and confirms sending in CPaaS, even if they already said "send" in chat.

## Apply for an email template

1. Call `cpass_capabilities_get` with `channel: "EMAIL"`. Use the email app the user selected, or ask which one to use if several fit.
2. Collect the template name, subject, and plain-text content. Use `${name}` for values that will be supplied when the template is used. Show the exact app, name, subject, and content, then get the user's confirmation in chat.
3. Call `cpass_email_template_request` with `appRef`, `templateName`, `subject`, and `content`. This tool requires `cpass.template.request`. If prompted, have the user reconnect and authorize email template requests.
4. Report a successful submission as pending review and share the returned `emailTemplateUrl`. If the outcome is uncertain, check Email Templates in the workbench before submitting again. Use an approved template for sending.

When the host has no template request tool, share the `emailTemplateUrl` from the application lookup so the user can submit it in the workbench.

## Look up sending records and balances

- For a list of SMS or email sends, call `cpass_message_history_list` for one authorized app. Use `cpass_capabilities_get` to resolve its `appRef` when needed. History requires `cpass.history.read`. The default is the past seven days, page 1, 10 records. Use ISO 8601 timestamps with timezone for custom ranges of up to 90 days. Optionally filter by recipient or delivery status. Returned recipients are masked. Use a row's `messageId` and the same `appRef` for individual delivery details.
- For an account balance or available funds, call `cpass_balance_get` with no arguments. It requires `cpass.balance.read` and returns amounts and currency for the connected company. Distinguish the account balance from the total available amount, which can include credit.
- If authorization is needed, have the user connect or approve the requested lookup scope in their host. Preserve the requested app, filters and date range when continuing the query.

## Check a message

Use `cpass_delivery_get` with exactly one of `draftId` or `operationId`, or with both `appRef` and `messageId`. Report dispatch and delivery separately. `PROVIDER_SUBMITTED` means the provider accepted the submission. Report delivery only when the status is `DELIVERED`. If the outcome is unknown, keep checking the original reference. Create a replacement only after confirming that the original will not be sent and the user requests a new draft. If an unsent draft has expired, ask before preparing a replacement.
