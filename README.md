# UniTouch Messaging

Connect Codex to UniTouch CPaaS to look up authorized SMS and email applications, find approved templates, prepare a notification for review, request email templates, check sending records and delivery, and review company balances. This release connects to UniTouch production. Sign in with your UniTouch CPaaS customer account to authorize access.

## Install in Codex

1. Open Plugins and select **Add plugin marketplace**.
2. Paste the HTTPS URL of this repository into **Source**. Leave **Git ref** and **Sparse paths** blank.
3. Open **UniTouch Plugins**, select **UniTouch Messaging**, and click **Install**.
4. Open **Settings → MCP servers**, find **unitouch-messaging**, and click **Authenticate**. Sign in to UniTouch, review the requested permissions, select your application, and approve access. The browser returns to Codex automatically.

In a new conversation, select **UniTouch Messaging** and ask “Which applications can I use?” Only applications selected during authorization should appear. You can ask in your preferred language. Sending history and company balance each require separate consent.

## Use the four Skills

| Skill | Try asking |
| --- | --- |
| [Messaging](plugins/unitouch-messaging/skills/messaging) | “Prepare an email with an approved notification template.” |
| [Message Templates](plugins/unitouch-messaging/skills/message-templates) | “Which email notification templates are approved?” |
| [Message Tracking](plugins/unitouch-messaging/skills/message-tracking) | “Did the email I just sent get delivered?” |
| [Account Balance](plugins/unitouch-messaging/skills/account-balance) | “What are my company balance and available funds?” |

Codex can select the appropriate Skill from your request. Review and confirm sends in the workbench. For a new email template, review the preview and confirm in chat to submit it for review.

## Update or disconnect

Refresh the **UniTouch Plugins** marketplace in Codex and check the installed plugin version. To revoke a connection, open **Manage AI app authorizations** in the UniTouch customer workbench and revoke the corresponding grant.
