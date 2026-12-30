![Marketo Engage Toolkit: a playbook and a skill for running Marketo from first login to revenue](assets/banner.png)

<p align="center">
  <a href="playbook.md">Playbook</a> ·
  <a href="#what-you-can-ask">What to ask</a> ·
  <a href="#how-to-use-this">How to use</a> ·
  <a href="#try-it-in-two-minutes">Try it</a> ·
  <a href="#limits">Limits</a>
</p>

# Marketo Engage Toolkit

For the marketer who runs growth and has just been handed Marketo. It takes you from first login to knowing which ads bring customers, and it helps you avoid the mistakes that email the wrong people or fill Salesforce with duplicates.

There are two ways in, with the same content:

- **[The playbook](playbook.md).** Read it and do the work by hand. No AI needed.
- **The skill.** Ask in plain words, in Claude, Codex, Copilot or Gemini. It writes the exact campaign to build, and checks it before you switch it on.

What makes it useful:

- **It starts with the decision, not the button.** Who counts as qualified, who gets the lead, and what happens when sales says no.
- **It follows the ad to the deal.** Source and click ID are carried from the form to Salesforce, so you can judge a campaign on customers and not on cheap leads.
- **It checks before launch.** A script reads your plan and finds known traps, such as a pause step that adds people to a nurture.
- **It is sourced.** What Marketo, Salesforce and Google do links to their own pages, checked on 23 December 2026. Working rules are labelled as ours.
- **A person launches.** The skill never activates, schedules, sends or imports. You get the exact steps, and you decide.

## What you can ask

One skill, [marketo-operator](skills/marketo-operator/SKILL.md), covers all of it.

| Stage | Ask | You get |
|-|-|-|
| **Set up** | "I just got access to Marketo. Where do I start?" | The order for your first 30 days, and the requests to send to IT and Salesforce |
|  | "We are about to connect Salesforce. What do I check?" | Which fields to sync, who owns each, and what to hide first |
| **Plan** | "Define our stages and the handoff to sales" | Stages, owners, response times, and the campaigns behind them |
|  | "What score should send a lead to sales?" | A number from your own results, or a plain "too few deals to tell" |
|  | "Plan a nurture for people who are not ready" | Streams, what moves people between them, and when to stop |
| **Build** | "Build our webinar program" | A spec with every trigger, filter and flow step, ready to type in |
| **Check** | "Is this campaign safe to turn on?" | A stop or a go to the next check, with the reason for each problem |
|  | "I inherited this account. What is risky?" | A read of what is there before anything changes |
| **Run** | "Which ads bring deals?" | Cost per person, per accepted lead and per deal, and where tracking breaks |
|  | "We just emailed the wrong list" | What to stop first, then how to repair it |

You also get three templates to fill in: [instance profile](templates/instance-profile.md), [build spec](templates/build-spec.md) and [preflight checklist](templates/qa-checklist.md).

## How to use this

You do not write code, and you do not need to learn commands. You install it once, then ask questions in plain words.

Pick your app: [Claude](#in-the-claude-app-web-or-desktop), [Claude Code](#in-claude-code), or [Codex, Copilot and Gemini](#in-codex-microsoft-copilot-or-gemini).

### In the Claude app (web or desktop)

Nothing to install on your computer.

1. **Download** [marketo-engage-toolkit.zip](https://github.com/mwinyitopping/marketo-engage-toolkit/raw/main/downloads/marketo-engage-toolkit.zip). Do not unzip it. If your browser unzips it for you (Safari can), zip the folder again.
2. **Let Claude run code.** In Claude, open Settings, then Capabilities, and turn on "Code execution and file creation". Newer versions call it "Create and edit files".
3. **Add the toolkit.** Open [Plugins](https://claude.ai/customize/plugins), click **Add**, then **Upload plugin**, and choose the ZIP. If you see **Customize** in the sidebar, Plugins is inside it.
4. **Start a chat** and ask. For example: "I just got access to Marketo. We use Salesforce. Where do I start?"

Claude picks the skill by itself. If it does not, name it: "Use marketo-operator."

Claude's help pages say plugins work on every plan. On a Team or Enterprise plan, an owner may have to allow it. [Claude's own instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude), read on 23 December 2026.

**Only want the skill?** Download [Marketo operator](https://github.com/mwinyitopping/marketo-engage-toolkit/raw/main/downloads/marketo-operator.zip) or [Business setup](https://github.com/mwinyitopping/marketo-engage-toolkit/raw/main/downloads/business-setup.zip) and upload it in the same place. If Claude refuses it there, use Customize, then Skills, then the plus button, then Create skill, then Upload a skill.

### In Claude Code

```
/plugin marketplace add mwinyitopping/marketo-engage-toolkit
/plugin install marketo-engage-toolkit@marketo-engage-toolkit
```

This runs on your own computer, so you need Python 3.9 or newer there. Check with `python3 --version`.

### In Codex, Microsoft Copilot or Gemini

The skills use the open SKILL.md format, which these apps read too. The steps come from each company's own help pages, read on 23 December 2026.

<details>
<summary><b>Codex</b>: the whole toolkit at once</summary>

1. Open a terminal and paste these two lines. They need the [Codex CLI](https://github.com/openai/codex).

   ```
   codex plugin marketplace add mwinyitopping/marketo-engage-toolkit
   codex plugin add marketo-engage-toolkit@marketo-engage-toolkit
   ```

2. Restart Codex or the ChatGPT desktop app.
3. Open the folder with your exports and ask. To name a skill, type `$` in the CLI or `@` in the app, then pick it.

The scripts run on your own computer, so you need Python 3.9 or newer. OpenAI says its IDE extension does not support plugins. Sources: [plugins](https://learn.chatgpt.com/docs/plugins), [adding a marketplace](https://developers.openai.com/plugins/build/plugins), [skills](https://learn.chatgpt.com/docs/build-skills).

</details>

<details>
<summary><b>Microsoft Copilot</b>: one skill at a time, Premium only</summary>

1. Download a skill from the list below. Do not unzip it.
2. In Copilot, open **Home**, right-click **Agents**, and choose **More agents**.
3. Open **Add**, choose **Upload skill**, and pick the ZIP.
4. Check the name and description, then save.
5. Start a chat, pick the skill under Agents & Skills, attach your export, and ask.

Microsoft says skills need Microsoft Copilot (Premium). It accepts Python scripts, without internet access. You also need permission to open Agents & Skills, so ask your admin if you do not see it. Sources: [adding skills](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot), [what scripts can do](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).

</details>

<details>
<summary><b>Gemini</b>: one skill at a time</summary>

1. Download a skill from the list below. Do not unzip it.
2. On [gemini.google.com](https://gemini.google.com), open **Customize**, then **Skills**.
3. Click **Create**, then **Upload**. Pick the ZIP, click **Open**, then **Upload**.
4. Review it and click **Create**.
5. In a chat, type `/`, pick the skill, attach your export, and ask.

Google says you must be 18 or over and signed in. It says scripts can run, but not ones that need the internet. Sources: [bringing skills from other apps](https://support.google.com/gemini/answer/18977944), [using skills](https://support.google.com/gemini/answer/17094296).

</details>

<details>
<summary><b>Downloads for Copilot and Gemini</b></summary>

These ZIPs hold the same skills as the ones for Claude, packed the way Copilot and Gemini ask for. You need Marketo operator. Business setup is optional.

[Marketo operator](https://github.com/mwinyitopping/marketo-engage-toolkit/raw/main/downloads/gemini-copilot/marketo-operator.zip) · [Business setup](https://github.com/mwinyitopping/marketo-engage-toolkit/raw/main/downloads/gemini-copilot/business-setup.zip)

</details>

**Check the numbers.** When the skill uses a script, ask: "Did the script run? Paste its raw output." If it did not run, do not rely on the numbers.

### Why does it mention Python?

The skill comes with four small checkers, written in Python. AI models can miss a step or slip on arithmetic. With a script, the same file gives the same answer every time, and anyone can check how it was worked out.

Your AI app runs them for you. They work only on the files you give them, need nothing else installed, and never go online.

### What to bring

| For | Bring |
|-|-|
| Starting out | Nothing. The skill asks up to five questions |
| Checking a campaign | Screenshots of the Smart List, Flow and Schedule, and how many people you expect |
| Salesforce fields | A sheet of the fields you plan to sync. Columns are in [fields.csv](examples/fields.csv) |
| A score threshold | Past scores and who became a deal, with at least 50 deals. See [scores.csv](examples/scores.csv) |
| Ads to deals | People with their source and deal, and spend by campaign. See [leads.csv](examples/leads.csv) |

Use record IDs, not names or emails. The scripts do not need them. In the app a file is uploaded to Claude, so check your own privacy rules. Never paste a password or an API key into a chat.

### Describe your business once (optional)

Ask: "Set up my business file." It asks a few questions and writes `about-business.md`, one page with what you sell, your margin, what a customer is worth, your goals, who approves budgets, and examples you liked and rejected. Every skill here reads it, so you do not answer the same questions again. The same file works with [google-ads-toolkit](https://github.com/mwinyitopping/google-ads-toolkit), [linkedin-ads-toolkit](https://github.com/mwinyitopping/linkedin-ads-toolkit), [meta-ads-toolkit](https://github.com/mwinyitopping/meta-ads-toolkit) and [growth-marketing-toolkit](https://github.com/mwinyitopping/growth-marketing-toolkit).

- **In the Claude app,** a file does not follow you to the next chat. Download it, then attach it each time. Or create a [project](https://claude.ai/projects), add the file to its project knowledge, and start your chats there. After a change, replace the old copy. ([Claude's steps](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects), read on 23 December 2026)
- **In Claude Code,** it stays in your folder. Start Claude in that folder.

What you say in the chat wins over the file, and the skills point out old figures. Keep passwords, customer names and contact details out of it. Anyone you share the file or the project with can read your margins.

### Can Claude connect to Marketo directly?

You do not need it. The skill works from what you describe, screenshots and exports.

Adobe does have an official connection. It can change your account, so read the [setup steps and the rules for keeping it safe](docs/connect-marketo.md) first.

## Try it in two minutes

The [examples](examples/) folder follows Harbourline, a made-up payroll software company. It spent 10,000 USD on each of two campaigns. The template brings leads for 50 USD and the guide for 200, so the team wants to cut the guide.

```
python3 shared/lead_trace.py examples/leads.csv --spend examples/spend.csv --today 2027-07-01 --cycle-days 90
```

```
LEAD TRACE: 250 people created 2027-01-04 to 2027-06-02, 15 with a deal

Where it gets lost
- People with no source: 20 of 250 (8%)
- Deals that lost the source the person had: 3 of 15 (20%)
- Google people with no click ID: 30 of 230 (13%)
- Deals that lost the click ID the person had: 10 of 15 (67%)
- Deals with no contact role: 4 of 15 (27%)

campaign                   spend  people     each  accepted     each  deals     each
Search | Buyers guide     10,000      50      200        18      556     10    1,000
Search | Free template    10,000     200    50.00        14      714      5    2,000

Cheapest per person: Search | Free template. Cheapest per deal: Search | Buyers guide. They are not the same campaign.
Fewer than 10 deals, so read the cost per deal as a hint: Search | Free template.
99 people arrived less than 90 days before 2027-07-01. Their deals may still come, so do not judge them yet.
This shows which campaign the person came from. It does not prove the campaign caused the deal.
```

The guide costs four times as much per lead and half as much per deal. Cutting it is the wrong move. The output also shows that most deals lost their Google click ID on the way, so Google cannot learn from them.

Then look at a campaign with ten problems in it, and the repaired version:

```
python3 shared/check_spec.py examples/handoff-before.json
python3 shared/check_spec.py examples/handoff-after.json
```

## Whose rule is it?

- **[Adobe]**, **[Salesforce]**, **[Google]** and **[LinkedIn]** link to that company's own page. Page dates are in the [playbook's sources](playbook.md#sources).
- **[House]** is a working rule of ours. Change it when your own numbers say otherwise.

If a decision depends on a fact and the date is more than 60 days old, open the link again.

## Works with the other toolkits

Marketo is where the leads land. The ad side is in [google-ads-toolkit](https://github.com/mwinyitopping/google-ads-toolkit), [linkedin-ads-toolkit](https://github.com/mwinyitopping/linkedin-ads-toolkit) and [meta-ads-toolkit](https://github.com/mwinyitopping/meta-ads-toolkit). Email wording and testing are in [growth-marketing-toolkit](https://github.com/mwinyitopping/growth-marketing-toolkit). They share one decision log and one business file.

## Limits

- The checkers read the file you give them. They do not see your live account, and a clean result is not approval.
- Packages differ. Where a feature is not in every contract, the playbook says so. Ask your Adobe account manager.
- The Salesforce steps are for Marketo's built-in sync. For another CRM, the stages, scoring and launch checks still apply.
- This is not legal or privacy advice. Ask a qualified person about consent rules where you send.
- Independent work, not made or endorsed by Adobe or Salesforce. Adobe and Marketo are trademarks of Adobe. Salesforce is a trademark of Salesforce, Inc.

## Contributing

Found a fact that is out of date? Open an issue with the link to the company's own page.

Edit `playbook.md`, `templates/` or `shared/`, never the copies inside the skill. `skills/business-setup`, `shared/campaign-id.md` and the line about `about-business.md` are the same in every toolkit, so change them everywhere or not at all. After an edit, run:

```
python3 sync-shared.py
python3 build-zips.py
python3 tests/test_toolkit.py
```

## Author and license

Made by Mwinyi Topping. Free to use, change and share under the [MIT license](LICENSE).
