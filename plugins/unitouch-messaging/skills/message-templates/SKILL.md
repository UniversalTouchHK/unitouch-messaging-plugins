---
name: message-templates
description: Answer template catalog questions for UniTouch CPaaS SMS and email notifications, such as which templates are approved and which variables they use. Prepare or submit new email notification templates for review.
---

# Message templates

Use `cpass_capabilities_get` to identify the authorized notification app when needed. Set `channel` to `SMS` or `EMAIL` for a single channel. Use the app the user already selected, or ask which one to use if several fit. Template lookup requires `cpass.read`.

- To browse approved templates, call `cpass_templates_list` with the app's `appRef` and optional `page`. Report template names, IDs, and variable names as requested.
- To apply for a new email notification template, collect the template name, subject, and plain-text content. Preserve placeholders such as `${name}`. Show the exact email app, name, subject, and content, then wait for the user's confirmation in chat before submitting.
- After confirmation, call `cpass_email_template_request` with `appRef`, `templateName`, `subject`, and `content`. The connection needs `cpass.template.request`. Report a successful submission as pending review and share the returned `emailTemplateUrl`.
- When the host lacks the submission tool, share the `emailTemplateUrl` from capability discovery so the user can submit in the workbench. Check Email Templates there before retrying a submission with an uncertain outcome.
