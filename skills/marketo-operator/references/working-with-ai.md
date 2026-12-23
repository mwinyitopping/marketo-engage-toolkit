# Working with an AI assistant

Harbourline is an invented company and its numbers are made up. **[House]** marks a working rule.

## Part 11. Working with an AI assistant

Start at the lowest level that does the job.

| Level | What the assistant can do | What it needs |
|-|-|-|
| **0. No connection** | Plan, write specs, check exports and screenshots, guide you through each step | Nothing |
| **1. Read** | Fill in the instance profile and find problems | A read-only API user |
| **2. Draft** | Create inactive programs from an approved spec, then read them back | A separate API user with limited write access, in a sandbox or test workspace |
| **3. Launch** | Switch on, schedule, send or import | A person's approval for that exact action, every time |

Most people should work at level 0 or 1. The specs are the valuable part, and they are the same at every level.

**Who does what**

| Work | Use |
|-|-|
| Read records and settings, create drafts, schedule a batch campaign | Adobe's [MCP server][mcp]. Adobe described it as an open beta in August 2026. [[Adobe]][mcpblog] It must be enabled for your account |
| Plan a campaign, build from a template, check a program, import a list, investigate a lead | [Coworker][coworker], inside Marketo |
| Filters and flow steps after Coworker builds a program | You. Its build skill does not set them. [[Adobe]][buildskill] |
| Users, permissions, workspaces, field changes, anything destructive | Your Marketo admin |
| Anything in Salesforce | Your Salesforce admin. The Marketo connection does not reach the CRM. [[Adobe]][mcp] |

**Rules for a connected assistant**

- One API user per person or purpose, with only the permissions it needs. What the assistant can do depends on that user, not on who is typing. [[Adobe]][govern]
- Show the change, wait for approval, make it, then read the saved result back. [[Adobe]][mcpops]
- Approval of a plan is not approval to launch it.
- **An empty result is not proof that nothing is there.** It usually means the API user lacks permission. [[Adobe]][mcp]
- If something is not supported, say so. Never use a similar action instead.
- If a change may or may not have been saved, look before trying again.
- The connection shares your account's API limits: 50,000 calls a day, 100 every 20 seconds and 10 at once. [[Adobe]][api] Other tools use the same allowance.
- No passwords, keys or lists of people in chats, specs or logs.

**Audit the live account, and draft in the sandbox.** A Marketo sandbox starts empty [[Adobe]][sandbox], so auditing one tells you nothing about how you really work.

## Page dates

Checked on 23 December 2026.

- API limits: 7 Oct 2026
- Build programs: 5 Nov 2026
- Coworker: 5 Nov 2026
- Governance: 18 Nov 2026
- MCP server: 10 Dec 2026
- MCP announcement: 3 Aug 2026
- MCP operations: 1 Dec 2026
- Sandbox: 13 May 2026

[api]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/rest/rest-api
[buildskill]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/coworker-for-marketo/skills/build-programs
[coworker]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/coworker-for-marketo/overview
[govern]: https://experienceleague.adobe.com/en/perspectives/get-your-marketo-engage-instance-ready-for-ai-governance
[mcp]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server
[mcpblog]: https://business.adobe.com/blog/connect-the-power-of-your-ai-tools-with-the-mcp-server-for-marketo-engage
[mcpops]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server-operations
[sandbox]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/miscellaneous/marketo-sandbox
