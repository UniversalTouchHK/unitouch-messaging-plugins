# CPaaS Agent Integrations

This repository contains the [CPaaS Agent Skill](skills/cpass/SKILL.md), plugin manifests for ChatGPT and Codex, Claude, and WorkBuddy, and the MCP tool contract in `contracts/tools.json`. The manifests connect to the remote CPaaS service hosted by `uni-customer-console`.

Install the directory [skills/cpass](skills/cpass) using your host's Agent Skills workflow. The host also needs a CPaaS MCP connection configured with a registered OAuth client.

Use the MCP URL supplied by your CPaaS administrator. Sign in to CPaaS and authorize the applications you intend to use. Your administrator can restrict access by company and application.

The skill discovers authorized SMS and email applications, lists notification templates, creates single-recipient drafts, and checks delivery. Open the returned CPaaS confirmation link to review and send a draft.

Example prompts:

- "Which CPaaS applications can I use?"
- "Prepare a notification email using template Welcome. Ask me for any missing variables."
- "Check the delivery status of the original operation."

Revoke an OAuth connection in the CPaaS customer console when it is no longer needed.

## Build local previews

Run `python3 scripts/package.py` from this repository. The output is four ZIP files in `dist/`: an Agent Skill, a Claude plugin, a ChatGPT/Codex plugin, and a WorkBuddy connector. Use `--out /path/to/output` to choose another directory. All packages share the same English Skill.

Run `claude plugin validate .` from the repository root to check the Claude manifest. The built archives use `https://cpass.example/mcp` and placeholder OAuth client settings for package validation.

## Configure a host connection

The CPaaS OAuth server uses authorization code with S256 PKCE. Register the host's callback URI and allow the host to request `cpass.read` and `cpass.prepare` as needed. The authorization and code exchange requests use the MCP URL as the OAuth `resource`.

- **ChatGPT and Codex** use the portable `plugin.json` and `mcp.json`. Configure the host's registered OAuth client and provide its secret in the connection setup. [OpenAI packaging documentation](https://developers.openai.com/plugins/build/plugins)
- **Claude** uses [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [.mcp.json](.mcp.json). Use the host's connector setup to configure OAuth. Claude Code supports a pre-registered client and callback port in a local MCP configuration. [Claude plugin packaging](https://claude.com/docs/plugins/build) · [Claude Code MCP setup](https://code.claude.com/docs/en/mcp)
- **WorkBuddy** uses `connector-meta.json` and `mcp.json`. Configure the pre-registered OAuth client and exact callback with WorkBuddy. The example includes the required resource on authorization and code exchange. Enter credentials only in the private submission flow. [WorkBuddy connector documentation](https://open.workbuddy.cn/docs/connector)

Before submission, configure the approved public endpoint and platform client settings, complete the platform's required listings and license information, and test OAuth and tool calls from the target host. Keep credentials and customer data out of this repository and public archives.
