---
name: message-templates
description: Browse approved UniTouch SMS, email and WhatsApp templates and their variables. Preview or submit notification email templates for review after confirmation.
---

# Message templates

Use `cpass_capabilities_get` to identify the authorized notification app when needed. Set `channel` to `SMS`, `EMAIL` or `WA` for a single channel. Use the app the user already selected, or ask which one to use if several fit. Template lookup requires `cpass.read`.

- To browse approved templates, call `cpass_templates_list` with the app's `appRef` and optional `page`. Report template names, IDs, and variable names as requested.
- To apply for a new email notification template, collect the template name, subject, and plain-text content. Preserve placeholders such as `${name}`. Show the exact email app, name, subject, and content, then wait for the user's confirmation in chat before submitting.
- After confirmation, call `cpass_email_template_request` with `appRef`, `templateName`, `subject`, and `content`. The connection needs `cpass.template.request`. Report a successful submission as pending review and share the returned `emailTemplateUrl`.
- When the host lacks the submission tool, share the `emailTemplateUrl` from capability discovery so the user can submit in the workbench. Check Email Templates there before retrying a submission with an uncertain outcome.

## WhatsApp

- For WhatsApp, use the full `WA:` app reference. Use `languageCode` only for a known template locale, and show the returned template ID, language and exact variable keys. Ask the customer to select a language if several match. Only approved text-only utility templates are candidates. A template listing is not a quote or proof of eligibility.
- An empty WhatsApp page can be filtered. If `hasMore` is true, keep the same app and language filter and increment `page` as needed to find the requested ID or resolve language matches. Before reporting no match, check remaining pages. If you stop early or reach page 100 with more results, say the search is incomplete.
- For a new WhatsApp template, use the returned `templateUrl` to guide the customer to the workbench. Never submit a WhatsApp template through the email tool. A request to draft a message using a template belongs to the messaging workflow.
