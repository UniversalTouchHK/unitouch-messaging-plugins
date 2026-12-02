---
name: messaging
description: Use UniTouch CPaaS to find authorized SMS or email apps or prepare a notification for one recipient, including sending with an existing template.
---

# Messaging

- Use `cpass_capabilities_get` to list authorized apps. Set `channel` to `SMS` or `EMAIL` when the user specifies one channel. Omit it when listing both. Reuse an app the user has already selected. Ask which to use when several authorized apps fit.
- For an email with a subject and body, call `cpass_message_prepare` with `appRef`, `recipient`, `subject`, and plain-text `content`. Keep the intended line breaks. Leave out `templateId` and `variables` in this mode.
- A request to send with an existing template follows this messaging workflow. For SMS or a template-based email, call `cpass_templates_list` for the app if a template ID or its variables need to be resolved. Collect missing values, then call `cpass_message_prepare` with `appRef`, `recipient`, `templateId`, and `variables`. Each draft supports one recipient.
- Share the returned `approvalUrl` and report that the draft is awaiting confirmation. Include the masked recipient and quoted amount with currency when available. The user reviews and confirms sending in the CPaaS customer workbench, even if they already said to send it in chat.

App discovery requires `cpass.read`. Draft preparation also requires `cpass.prepare`. If the connection or permission is missing, have the user authorize the app and the requested scope in their host. Ask for missing business details in the user's preferred language.
