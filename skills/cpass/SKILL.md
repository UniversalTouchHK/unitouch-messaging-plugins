---
name: cpass
description: Prepare single-recipient CPaaS SMS and email notifications and check delivery for authorized applications.
---

Use CPaaS when the user asks about their authorized messaging applications, needs to prepare a notification, or wants to check a message.

- Use `cpass_capabilities_get` to list authorized applications and `cpass_templates_list` to list templates for the chosen `appRef`.
- To prepare a new notification, resolve the application and template if needed. Ask for the recipient and any missing required template variables. Call `cpass_message_prepare` for one recipient. Show the CPaaS confirmation link and say the draft is awaiting confirmation. The user reviews and sends it within CPaaS.
- After confirmation or when checking an existing message, call `cpass_delivery_get` with `draftId`, `operationId`, or both `appRef` and `messageId`. Report acceptance, delivery, and billing separately when evidence is available. If the result is unknown, check the original reference.
- Access requires `cpass.read` for lookups and `cpass.prepare` to create drafts. If the connection has expired, ask the user to reconnect. If access is denied, ask them to check the authorized application and permissions. Never ask for a password, API key, or one-time code.
