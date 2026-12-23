# Setup and Salesforce

Harbourline is an invented company and its numbers are made up. **[House]** marks a working rule.

Part 4 is in [lifecycle-and-scoring.md](lifecycle-and-scoring.md).

## Part 1. How Marketo thinks

Six ideas explain most of the product.

| Idea | Plain meaning | Harbourline example |
|-|-|-|
| **Person** | One record per human. In Salesforce the same human is a lead or a contact | Dana, HR manager |
| **Program** | A container for one marketing effort, with its emails, pages and automation | "WBN 2027-02 Payroll changes" |
| **Channel and status** | The kind of program, and the steps a person moves through in it | Webinar: Invited, Registered, Attended |
| **Success** | The one status that means the effort worked | Attended |
| **Smart Campaign** | The automation: who, what happens, and when | "When someone registers, send the confirmation" |
| **Token** | A value you set once and reuse | Webinar date, used in five emails |

There are four program types: event, engagement (nurture), email and default. [[Adobe]][programs]

**Triggers and batches are different risks.** A trigger campaign acts on one person when they do something. A batch campaign acts on a whole group at a set time. [[Adobe]][batch] A wrong trigger leaks slowly, and you may not notice for weeks. A wrong batch reaches everybody at once.

**Three behaviours that surprise beginners**

1. A person goes through a campaign **only once** unless you change it. [[Adobe]][qual] Repeat scoring and returning leads then fail without an error.
2. A program status **only moves to an equal or higher step**. [[Adobe]][channel] Put the steps in the right order before anyone uses the channel.
3. An **operational** email ignores unsubscribes and communication limits. [[Adobe]][operational] Use it for receipts and confirmations. Marking a promotion as operational to reach more people sends marketing to people who opted out.

## Part 2. Decide before you build

Sit down once with whoever leads sales. Write the answers in the [instance profile](instance-profile.md). If you have an `about-business.md` file from another toolkit, it already answers the first two.

1. What do we sell, to whom, and who is never a customer?
2. What is one new customer worth, and how long does a sale take?
3. Which actions mean "call me now"? For Harbourline: a demo request, and nothing else.
4. How many new leads can sales work properly in a month?
5. How fast will sales respond, and what happens when they do not?
6. Which reasons may sales give for rejecting a lead?
7. Who approves an email to more than a few hundred people?
8. Where are our contacts, and what permission did they give?

Question 4 matters most. A lead model that ignores it sends sales more leads than they can call, and they stop trusting all of them.

## Part 3. Set up in the right order

The order prevents damage that is hard to undo.

1. **Email and web basics.** Branded tracking links, SPF, DKIM, landing page domain and the tracking code. Several steps need your IT team, so ask on day one. [[Adobe]][setup]
2. **The safety limit.** Set the maximum number of people who may qualify for a campaign. If more qualify, a batch campaign or email program does not run. [[Adobe]][cap] It does not protect trigger campaigns. Start with a number just above your usual audience **[House]**.
3. **Folders and names.** Adobe suggests top folders for active programs, learning, operational work, Sales Insight and archive, and names like `NL 2015-06 Newsletter`: type, date, description. [[Adobe]][folders]
4. **Channels.** Settle statuses, step order and the success status for each kind of program.
5. **Test people.** At least four, on addresses you control: a new person, an existing lead, an existing contact and an unsubscribed person **[House]**.
6. **Salesforce.** Before you add custom fields. If a matching Marketo custom field already exists at the first sync, a duplicate is created. [[Adobe]][fields]
7. **Marketo-only fields**, then lifecycle, scoring and nurture.

### Salesforce, step by step

**What moves where.** Leads, contacts and Salesforce campaigns sync both ways. Accounts, opportunities and other objects only come from Salesforce into Marketo. After each sync, Marketo waits five minutes before the next. [[Adobe]][sync] So fix an account or opportunity in Salesforce, never in Marketo.

1. **List the fields you need.** For each: who owns it, whether Marketo may write to it, and why marketing needs it. The [instance profile](instance-profile.md) has the table.
2. **Ask the Salesforce admin for a dedicated sync user.** A shared login makes it impossible to see what Marketo changed. Adobe's setup also gives this user permission to delete records. [[Adobe]][user] Make sure the admin knows that.
3. **Hide every field you do not need from that user, before the first sync.** Fields it can see are created in Marketo and cannot be deleted. [[Adobe]][connect]
4. **Agree how Marketo signs in.** Since September 2025 Salesforce restricts connected apps that are not installed. [[Salesforce]][sfapps] Adobe's page gives two ways to handle it. [[Adobe]][oauth]
5. **Connect, then compare.** Pick ten records and check every field on both sides before building anything on top.
6. **Protect first-touch fields.** Block later updates to fields such as original source, so the first value stays. [[Adobe]][block]

**Decide when a person enters Salesforce.** The safest default is when they become a marketing qualified lead **[House]**. Sales then sees only people worth a look.

These actions put a person into Salesforce even if you did not mean to:

- Adding them to a Salesforce campaign, changing their status in one, changing the owner, converting them or creating a task. [[Adobe]][implied]
- Linking a program to a Salesforce campaign. Every member who is missing from Salesforce is created there as a lead. [[Adobe]][campsync]

So if people enter at the qualified stage, do not link large top-of-funnel programs. Add people to the Salesforce campaign in the handoff instead. When you do link one, the statuses must match exactly or it will not sync. [[Adobe]][match]

**Three more traps**

- Salesforce refuses a lead without a last name and a company. [[Adobe]][syncstep] Ask for both on any form that leads to sales.
- Assigning an existing contact to a lead queue creates a duplicate lead. [[Adobe]][dupe] Send contacts down their own path.
- Deleting in Salesforce does not delete in Marketo. Syncing that person again creates a new lead. [[Adobe]][delete]

## Your first 30 days

| Week | Do | You are done when |
|-|-|-|
| 1 | Parts 1 and 2. Fill in the instance profile. Ask IT for domains and Salesforce for the sync user | Sales has agreed the stages, response time and reasons |
| 2 | Part 3. Safety limit, folders, channels, test people, Salesforce fields | Ten records match on both sides |
| 3 | Part 4, with demo requests only. One content download | A test person goes from form to accepted, and back again when rejected |
| 4 | Capture ad source and click ID. First scores, seen by marketing only | A tagged click reaches a test opportunity |

Turn on score-based leads and nurture in month two. By then you have real behaviour to set the numbers with.

## No Salesforce, or selling to consumers

- **Another CRM or none:** the lifecycle, scoring and preflight logic still hold. The sync details in Part 3 do not.
- **Consumers:** replace Qualified, Accepted and Opportunity with First purchase and Repeat purchase. Drop fit scoring and the handoff. Judge nurture on profit per person.

## Page dates

Checked on 23 December 2026.

- Batch and trigger: 13 May 2026
- Blocking updates: 3 Nov 2026
- Campaign sync: 7 Oct 2026
- Person limit: 3 Nov 2026
- Channels: 3 Nov 2026
- Connecting: 7 Oct 2026
- Deleting: 7 Oct 2026
- Duplicate leads: 18 Aug 2026
- Choosing fields: 6 Oct 2026
- Organising programs: 13 May 2026
- Actions that sync people: 7 Oct 2026
- Matching statuses: 7 Oct 2026
- Sign in: 4 Dec 2026
- Operational email: 7 Oct 2026
- Program types: 13 May 2026
- Qualification rules: 13 May 2026
- Setup steps: 3 Nov 2026
- Connected app change: 25 Aug 2025
- What syncs: 7 Oct 2026
- Sync step: 7 Oct 2026
- Sync user: 7 Oct 2026

[batch]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/creating-a-smart-campaign/understanding-batch-and-trigger-smart-campaigns
[block]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/field-management/block-updates-to-a-field
[campsync]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-campaign-sync
[cap]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/email-setup/enable-person-restrictions-for-smart-campaigns
[channel]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/administration/tags/create-a-program-channel.html?lang=en
[connect]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/setup/enterprise-unlimited-edition/step-3-of-3-connect-marketo-and-salesforce-enterprise-unlimited
[delete]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-deleting-a-lead-contact
[dupe]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-29531
[fields]: https://experienceleague.adobe.com/en/docs/experiences-by-you/implementing-new-instance/syncing-fields-for-crm-integration
[folders]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/programs/working-with-programs/best-practice-how-to-organize-your-programs
[implied]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/implied-salesforce-actions
[match]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/how-to-match-program-statuses-and-salesforce-campaign-statuses-prior-to-sync
[oauth]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/log-in-using-oauth-2-0
[operational]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/email-marketing/general/functions-in-the-editor/make-an-email-operational
[programs]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/programs/creating-programs/understanding-programs
[qual]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/using-smart-campaigns/edit-qualification-rules-in-a-smart-campaign
[setup]: https://experienceleague.adobe.com/en/docs/marketo/using/getting-started/initial-setup/setup-steps
[sfapps]: https://admin.salesforce.com/blog/2025/get-ready-for-changes-to-connected-app-usage-restrictions
[sync]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/understanding-the-salesforce-sync
[syncstep]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/salesforce-flow-actions/sync-person-to-sfdc
[user]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/setup/enterprise-unlimited-edition/step-2-of-3-create-a-salesforce-user-for-marketo-enterprise-unlimited
