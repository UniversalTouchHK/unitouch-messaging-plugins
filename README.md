# UniTouch Messaging

UniTouch Messaging is the AI plugin for SMS and email notifications on the Universal Touch CPaaS platform. Use approved templates to prepare a draft, review its content and price in the customer console, confirm sending, and track delivery.

## Get started

1. Install UniTouch Messaging for your host, or add the [Messaging Skill](skills/messaging) and connect the CPaaS MCP server using the URL supplied by your administrator.
2. Sign in to CPaaS to authorize the company and apps you want to use. Drafts require an approved notification template.
3. Ask **"Which CPaaS applications can I use?"** The assistant should show the names and channels of your authorized apps. This check creates no draft and sends no message.

| Try asking | Expected result |
| --- | --- |
| "Prepare an SMS notification using an approved template." | The assistant asks for missing details, then gives you a CPaaS review link for one recipient. |
| "Prepare an email notification using an approved template." | The assistant uses an authorized email app, asks for missing template values, and gives you a CPaaS review link. |
| "Check delivery for my last CPaaS operation." | The assistant checks the original operation and distinguishes provider submission from delivery. It asks for a reference if none is available. |

If your host asks to permit draft creation, approve it there to continue. Review and confirm sending in CPaaS. If the connection is expired, reconnect it in your host. If no applications appear, check the company and apps selected during authorization or ask your CPaaS administrator about app access. Revoke old connections in the CPaaS customer console.

## Frequently asked questions

**Which channels does UniTouch Messaging support?** The plugin supports SMS and email notifications, with one recipient per draft. The platform's broader channel portfolio, including WhatsApp and Voice, is described in the [Universal Touch product catalog](https://www.uni-interconnection.com/en/products.html).

**Who can use the plugin?** A Universal Touch CPaaS customer can connect their account and authorize the company and messaging apps they have access to.

**What does “provider submitted” mean?** The provider accepted the message for processing. Look for `DELIVERED` to confirm delivery.

## Build local previews

Run `python3 scripts/package.py` from this repository. The output is four ZIP files in `dist/`: an Agent Skill, a Claude plugin, a ChatGPT/Codex plugin, and a WorkBuddy connector. Use `--out /path/to/output` to choose another directory. All packages share the same English Skill.

Run `claude plugin validate .` from the repository root to check the Claude manifest. Claude Code 2.1.333 was used to verify the `displayName` field. The built archives use `https://cpass.example/mcp` and placeholder OAuth client settings for package validation.

## Configure a host connection

The MCP tool contract in `contracts/tools.json` describes the four tools served by CPaaS. The OAuth server uses authorization code with S256 PKCE. Register the host's callback URI and allow the host to request `cpass.read` and `cpass.prepare` as needed. The authorization and code exchange requests use the MCP URL as the OAuth `resource`.

### Install the Singapore TEST plugin in Codex

Add the [GitHub repository](https://github.com/UniversalTouchHK/unitouch-messaging-plugins) as a Codex marketplace source and select the `test/20261202-codex-plugin` Git ref. You can also open a local checkout of this branch in Codex. Select **UniTouch Plugins** and install **UniTouch Messaging**. The plugin ID is `unitouch-messaging`, and Codex exposes its English Skill as `unitouch-messaging:messaging`. This branch connects to Singapore TEST. Use a regular TEST customer account and an approved fixture recipient.

If you installed the earlier preview, remove or disable it and install the new entry. The marketplace and plugin IDs changed in this preview release.

Configure OAuth in the local Codex host. The TEST OAuth client currently registers the HTTPS customer console callback. A Codex loopback callback requires its own registered client configuration. Use the OpenAI submission build below for the submission-only authentication metadata.

- **ChatGPT and Codex** use the portable `plugin.json` and `mcp.json`. For public submission, build the OpenAI-specific ZIP described below and enter the client secret in the submission portal when required. [OpenAI packaging documentation](https://developers.openai.com/plugins/build/plugins)
- **Claude** uses [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [.mcp.json](.mcp.json). Use the host's connector setup to configure OAuth. The CPaaS service supports registered HTTPS callbacks. Claude Code loopback OAuth has yet to be validated with this service. [Claude plugin packaging](https://claude.com/docs/plugins/build) · [Claude Code MCP setup](https://code.claude.com/docs/en/mcp)
- **WorkBuddy** uses `connector-meta.json` and `mcp.json`. Configure the pre-registered OAuth client and exact callback with WorkBuddy. The example includes the required resource on authorization and code exchange. Enter credentials only in the private submission flow. [WorkBuddy connector documentation](https://open.workbuddy.cn/docs/connector)

### Build the OpenAI submission ZIP

Run the following command with the approved MCP URL, the public ID of the registered OAuth client, and its configured token authentication method. The preview ZIPs are also produced.

```bash
python3 scripts/package.py --openai-mcp-url https://cpass.example/mcp \
  --openai-client-id your-registered-client-id \
  --openai-token-auth-method client_secret_post
```

Upload `dist/unitouch-messaging-openai-submission.zip` through **With MCP**. Register the exact callback shown by the portal and enter the client secret there when required. The MCP URL must match the resource metadata exactly. The OpenAI extension requests `cpass.read` on every authorization and lets the host request `cpass.prepare` when creating a draft. [OpenAI OAuth submission](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)

Before submission, configure the approved public endpoint and platform client settings, complete the platform's required listings and license information, and test OAuth and tool calls from the target host. Keep credentials and customer data out of this repository and public archives.
