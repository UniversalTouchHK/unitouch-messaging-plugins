# UniTouch Messaging

Connect Codex to UniTouch CPaaS to look up authorized SMS and email applications, find approved templates, prepare a notification for review, request email templates, check sending records and delivery, and review company balances. This release connects to Singapore TEST. An enabled UniTouch TEST customer account is required to use the tools.

## Install in Codex

1. Open Plugins and select **Add plugin marketplace**.
2. Paste the HTTPS URL of this repository into **Source**. Leave **Git ref** and **Sparse paths** blank.
3. Open **UniTouch Plugins**, select **UniTouch Messaging**, and click **Install**.
4. Open **Settings → MCP servers**, find **unitouch-messaging**, and click **Authenticate**. Sign in to UniTouch, review the requested permissions, select your application, and approve access. The browser returns to Codex automatically.

In a new conversation, select **UniTouch Messaging** and ask “Which applications can I use?” Only applications selected during authorization should appear. You can ask in your preferred language. Sending history and company balance each require separate consent.

## Update or disconnect

Refresh the **UniTouch Plugins** marketplace in Codex and check the installed plugin version. To revoke a connection, open **Manage AI app authorizations** in the UniTouch customer workbench and revoke the corresponding grant.
