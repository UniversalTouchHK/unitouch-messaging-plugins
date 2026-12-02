# UniTouch Messaging

UniTouch Messaging connects your AI host to SMS and email notifications on UniTouch CPaaS. One connection serves four English Skills. You can ask in your preferred language.

| Skill | Try asking |
| --- | --- |
| [Messaging](skills/messaging) | “Prepare an email with an approved notification template.” |
| [Message Templates](skills/message-templates) | “Which email notification templates are approved?” |
| [Message Tracking](skills/message-tracking) | “Did the email I just sent get delivered?” |
| [Account Balance](skills/account-balance) | “What are my company balance and available funds?” |

Sign in to CPaaS and authorize the company and apps you want to use. Start by asking which apps you can use. Confirm sending in the customer workbench. Approve a template application in chat before submitting it for review. Revoke connections in the customer workbench.

## Frequently asked questions

**Which channels does UniTouch Messaging support?** The plugin supports SMS and email notifications, with one recipient per draft. The platform's broader channel portfolio, including WhatsApp and Voice, is described in the [Universal Touch product catalog](https://www.uni-interconnection.com/en/products.html).

**Who can use the plugin?** A Universal Touch CPaaS customer can connect their account and authorize the company and messaging apps they have access to.

**What does “provider submitted” mean?** The provider accepted the message for processing. Look for `DELIVERED` to confirm delivery.

## Build local previews

Run `python3 scripts/package.py` from this repository. The output is four ZIP files in `dist/`: a standalone Skill bundle, a Claude plugin, an OpenAI plugin preview, and a WorkBuddy connector preview. Use `--out /path/to/output` to choose another directory. Each archive includes the four English Skills. The WorkBuddy preview places the bundled Skills in the connector's standard `skills/` directory.

Run `claude plugin validate .` from the repository root to check the Claude manifest. The built archives use `https://cpass.example/mcp` and placeholder OAuth client settings for package validation.

## Configure a host connection

The MCP tool contract in `contracts/tools.json` describes the seven tools served by CPaaS. The OAuth server uses authorization code with S256 PKCE. Register the host's callback URI. The baseline scope is `cpass.read`. The tools can also require `cpass.prepare`, `cpass.template.request`, `cpass.history.read`, or `cpass.balance.read`. The authorization and code exchange requests use the MCP URL as the OAuth `resource`.

### Install the Singapore TEST plugin in Codex

Add the [GitHub repository](https://github.com/UniversalTouchHK/unitouch-messaging-plugins) as a Codex marketplace source. Leave Git ref and sparse paths blank to use the public TEST release. Select **UniTouch Plugins** and install **UniTouch Messaging**. Refresh the marketplace to update an existing installation. This source connects to Singapore TEST.

The plugin ID is `unitouch-messaging`. Codex exposes `unitouch-messaging:messaging`, `unitouch-messaging:message-templates`, `unitouch-messaging:message-tracking`, and `unitouch-messaging:account-balance`.

In Codex Settings → MCP servers, select **unitouch-messaging** and choose **Authenticate**. Sign in to the UniTouch customer workbench and approve access to the selected applications. The browser returns to Codex automatically.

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

Upload `dist/unitouch-messaging-openai-submission.zip` through **With MCP**. Register the exact callback shown by the portal and enter the client secret there when required. The MCP URL must match the resource metadata exactly. The OpenAI extension requests `cpass.read` on every authorization and lets the host request additional scopes declared by individual tools. [OpenAI OAuth submission](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)

Before submission, configure the approved public endpoint and platform client settings, complete the platform's required listings and license information, and test OAuth and tool calls from the target host. Keep credentials and customer data out of this repository and public archives.
