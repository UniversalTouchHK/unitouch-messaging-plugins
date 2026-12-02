---
name: messaging
description: Use UniTouch CPaaS to find authorized SMS or email apps or prepare a notification for one recipient, including sending with an existing template.
---

# Messaging

- Use `cpass_capabilities_get` to list authorized apps. Filter by `channel` when the user specifies SMS or email. Reuse an app the user has already selected. Ask which to use when several authorized apps fit.
- For an email with a subject and body, call `cpass_message_prepare` with `appRef`, `recipient`, `subject`, and plain-text `content`. Keep the intended line breaks. Leave out `templateId` and `variables` in this mode.
- For SMS or an email that uses an existing template, call `cpass_templates_list` for the app if a template ID or its variables need to be resolved. Collect missing values, then call `cpass_message_prepare` with `appRef`, `recipient`, `templateId`, and `variables`. Each draft supports one recipient.
- Share the returned `approvalUrl` and report that the draft is awaiting confirmation. Include the masked recipient and quoted amount with currency when available. The user reviews and confirms sending in the CPaaS customer workbench, even if they already said to send it in chat.

App discovery requires `cpass.read`. Draft preparation also requires `cpass.prepare`. If the connection or permission is missing, have the user authorize the app and the requested scope in their host. Ask for missing business details in the user's preferred language.
