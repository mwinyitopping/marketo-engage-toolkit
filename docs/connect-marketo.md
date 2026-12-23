# Connect Claude to Marketo (optional)

You do not need this. The skill works from what you describe, screenshots and exports. A connection saves you some copying, and it can also change your account.

Adobe runs the official connection, called the Marketo MCP server. Adobe described it as an open beta in [August 2026](https://business.adobe.com/blog/connect-the-power-of-your-ai-tools-with-the-mcp-server-for-marketo-engage). The steps below come from [Adobe's setup page](https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server), dated 10 December 2026.

## Three rules first

1. **Start with read only.** Adobe's page describes no read-only switch. What Claude can do depends on the role of the API user you give it. So ask your admin for an API user whose role can only read.
2. **Keep approval on.** In Claude, open [Connectors](https://claude.ai/customize/connectors), choose the connector, open **Permissions**, and set every tool that can change something to **Always ask**.
3. **A person launches.** Do it yourself in Marketo, after the [preflight checklist](../templates/qa-checklist.md).

Whatever the connection reads goes to Claude, so check that your company allows it.

## What your Marketo admin does

1. Confirm that MCP access is enabled for your account. If it is not, Claude gets a 403 error.
2. Create a dedicated API user with only the permissions needed. Do not reuse an admin's.
3. Open **Admin**, **LaunchPoint**, **New**, **New Service**, choose **Custom**, and assign that user.
4. Open **View Details** and copy the Client ID and Client Secret. Copy the Munchkin Account ID from **Admin**, **Munchkin**.

The Client Secret is a password. Put it in the connector settings only, never in a chat, a spec or a shared file.

## In the Claude app

1. Open **Customize**, then **Connectors**, **Add**, **Add custom connector**. On Team and Enterprise, an owner adds it first in Organization settings.
2. Enter `https://marketo-mcp.adobe.io/mcp` and click **Continue**.
3. Give it a name and choose **No sign-in**.
4. Under **Other options**, choose **Add extra header** and add these three: `X-Marketo-Client-Id`, `X-Marketo-Client-Secret`, `X-Marketo-Munchkin-Id`.
5. Click **Add**, then set the permissions from rule 2.
6. In a new chat, turn the connector on and ask: "List our Marketo channels. Do not change anything."

For Claude Code, follow the command on [Adobe's page](https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server). It saves the secret in a settings file on your computer, so do not share or commit that file.

## Good to know

- **An empty answer does not mean there is nothing there.** Check the API user's permissions.
- It does not reach Salesforce.
- It shares your account's API limits with every other tool you have connected.
- Audit the live account with the read-only user. If you let Claude create drafts, use a separate user in a sandbox or a test workspace.

What to let an assistant do, step by step, is in [Part 11 of the playbook](../playbook.md#part-11-working-with-an-ai-assistant).
