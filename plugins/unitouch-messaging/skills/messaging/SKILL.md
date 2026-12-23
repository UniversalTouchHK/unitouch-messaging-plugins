---
name: messaging
description: Find authorized UniTouch SMS, email and WhatsApp apps, check setup, or prepare a notification for one recipient, including sending with an existing template. Confirm in the UniTouch workbench.
---

# Messaging

- Use `cpass_capabilities_get` to list authorized apps. Set `channel` to `SMS`, `EMAIL` or `WA` when the user specifies one channel. Omit it when listing all channels. Reuse an app the user has already selected. Ask which to use when several authorized apps fit.
- For SMS setup, onboarding, or a failed SMS draft, first identify the authorized SMS app and destination country. Call `cpass_capabilities_get` with the complete `appRef` and a two-letter `countryCode` such as `HK`. If the destination is ambiguous, ask. Do not request a phone number for a setup check.
- Explain the returned `issues` in the user's language. Share `setupUrl`. For `select_platform_sender`, guide the customer to Manage Apps → Configuration Details → destination → Platform Sender (or complete notification forwarding) → Save. For `country_not_enabled`, direct them to the app's country settings. Recheck after they finish. Never edit settings on the customer's behalf.
- A missing route or price, a restricted policy, or an unknown status is not ready. Report the exact gap. Do not promise delivery, suggest changing API security settings, or claim that a new sender registration is mandatory. Check approved templates separately. A clean setup check does not send a message. For a test, prepare a single draft only if requested.
- For an email with a subject and body, call `cpass_message_prepare` with `appRef`, `recipient`, `subject`, and plain-text `content`. Preserve supplied subject and body text exactly, including punctuation and line breaks. Leave out `templateId` and `variables` in this mode.
- For SMS or template email, resolve a name with `cpass_templates_list` for the selected app. Match the approved template, then copy its exact `templateId`, never its `name`. If the match is missing or ambiguous, ask. Do not switch to plain email.
- Collect all required variables. For an SMS template whose only variable is the entire message (`content`), write a complete notification in the language of that individual request, preserving the supplied facts. Ask for missing details. Never invent a code.
- Call `cpass_message_prepare` with `appRef`, `recipient`, the resolved `templateId` and `variables` for one recipient. Do not send `subject` or top-level `content` in template mode.
- Share the returned `approvalUrl` and report that the draft is awaiting confirmation. Include the masked recipient and quoted amount with currency when available. The user reviews and confirms sending in the CPaaS customer workbench, even if they already said to send it in chat.

App discovery requires `cpass.read`. Draft preparation also requires `cpass.prepare`. If the connection or permission is missing, have the user authorize the app and the requested scope in their host. Ask for missing business details in the user's preferred language.

## WhatsApp

- For WhatsApp, discover the exact `WA:` app using `channel` set to `WA`. If setup needs checking, call `cpass_capabilities_get` with that `appRef`. Explain the returned issues and share the setup URL. A basic setup check does not guarantee a sender, a quote or delivery.
- An empty WhatsApp page can be filtered. If `hasMore` is true, keep the same app and language filter and increment `page` as needed to find the requested ID or resolve language matches. Before reporting no match, check remaining pages. If you stop early or reach page 100 with more results, say the search is incomplete.
- Call `cpass_templates_list` for the selected app, even when the user supplies a template ID. Match the approved text-only utility template and language exactly. Ask for ambiguous languages and missing variables. Use the original variable keys and string values. Direct media, promotional or verification requests to the workbench. Never translate an approved template or substitute a different channel.
- Call `cpass_message_prepare` once with the complete `appRef`, international `recipient`, `templateId` and `variables`. Never pass a sender, custom text, callback, pricing or consent. The customer must have permission from the recipient and must review the message and confirm that permission in the workbench. Stop if they report an opt-out or lack permission.
- Reuse the returned operation ID for follow-up questions. Include the channel, masked recipient, estimated amount, currency and expiry when available. When submission is uncertain, check the original operation. Never submit another send to resolve uncertainty.
