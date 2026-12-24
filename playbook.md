# The Marketo Engage playbook

For the marketer who runs growth and has just been handed Marketo. It takes you from first login to knowing which ads bring customers. You can follow all of it by hand, with no connection between an AI assistant and your account.

**How to read it**

- **[Adobe]**, **[Salesforce]**, **[Google]** and **[LinkedIn]** mark something stated on that company's own page. The link is next to it, and the page's date is in [Sources](#sources).
- **[House]** marks a working rule. It is a sound starting point, not a law. Change it when your own data disagrees.
- The examples follow Harbourline, an invented company that sells payroll software to firms with 50 to 500 staff. Every Harbourline number is made up.

**Where to start**

| Your situation | Start at |
|-|-|
| New, empty account | Part 1, then in order |
| You inherited an account that is already running | Part 1, then the [instance profile](templates/instance-profile.md). Change nothing until it is filled in |
| You must launch something this week | Part 8 for the recipe, Part 9 before you switch it on |
| Sales says the leads are bad | Parts 4 and 5 |
| You cannot say which ads work | Part 7 |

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

Sit down once with whoever leads sales. Write the answers in the [instance profile](templates/instance-profile.md). If you have an `about-business.md` file from another toolkit, it already answers the first two.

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

1. **List the fields you need.** For each: who owns it, whether Marketo may write to it, and why marketing needs it. The [instance profile](templates/instance-profile.md) has the table.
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

## Part 4. The lifecycle

A lifecycle is a shared answer to one question: what is this person's next step, and who owes it?

| Stage | Enters when | Owner | Leaves when |
|-|-|-|-|
| **Known** | We have a name and a way to contact them | Marketing | They show interest |
| **Engaged** | Interest score reaches 10 | Marketing | They qualify or go quiet |
| **Qualified (MQL)** | They ask to talk, or pass both scores in Part 5 | Sales, on a clock | Sales accepts or rejects |
| **Accepted** | Sales agrees to work it | Sales | A deal opens or it is rejected |
| **Opportunity** | They are on an open deal in Salesforce | Sales | Won or lost |
| **Customer** | The deal is won | Customer team | |
| **Recycled** | Right company, wrong time | Marketing, with a return date | They qualify again |
| **Disqualified** | Will never buy: wrong fit, student, competitor | Nobody | |

Stage names and the number 10 are **[House]**. Keep the list short. If nobody does anything different at a stage, delete it.

**Rules that keep it honest [House]**

- One field holds the stage. Only the lifecycle campaigns change it. Everything else reads it.
- Record the date of entry to each stage. Without dates you cannot measure speed or conversion.
- Marketing sets stages up to Qualified. Accepted and rejected come from sales, in Salesforce. Opportunity and Customer come from the deal.
- Every campaign checks the current stage first, so a customer who downloads a guide does not become a new lead.

### The campaigns to build

Build them in one operational program. Set each one to run **every time**, not once.

| # | Starts when | Only if | Then |
|-|-|-|-|
| L1 | A person is created | Stage is empty | Stage becomes Known |
| L2 | Interest score changes to 10 or more | Stage is Known | Stage becomes Engaged |
| L3 | Demo form is filled out | Stage is Known, Engaged or Recycled | Reason is "Asked to talk", then stage becomes Qualified |
| L4 | Either score changes | Fit and interest both pass, and stage is Engaged, or Recycled with its return date passed | Reason is "Score", then stage becomes Qualified |
| L5 | Stage changes to Qualified | | Handoff, below |
| L6 | Sales changes the lead status | Stage is Qualified or Accepted | Accepted, Recycled or Disqualified, by reason |
| L7 | Added to an opportunity | Stage is not Customer | Stage becomes Opportunity |
| L8 | Opportunity is updated to won | | Stage becomes Customer |
| L9 | Opportunity is updated to lost | Stage is Opportunity and no other deal is open | Stage becomes Recycled, with a return date |

A demo request from a customer, or from someone already in a deal, matches none of these. Add an alert to the account owner for it.

**Why L4 starts on the scores and not on the form.** Marketo handles campaign steps by priority: triggered alerts are high, score changes are low. [[Adobe]][priority] A campaign that starts on the form fill and checks the score can run before the new points arrive. Starting on the score change avoids that race. Listen to both scores, because a job title can arrive after the interest.

**Why L7 can stay silent.** Marketo links people to deals through Opportunity Contact Roles. A deal without one belongs to nobody. [[Adobe]][opp] Ask sales to make the contact role a required habit, and check it every month. Without it, your revenue reports are wrong however good your ads are.

### The handoff

| Step | What happens |
|-|-|
| 1. Check | Last name, company and email are present |
| 2. Send | A **new person or lead** syncs to Salesforce and goes to the owner or queue. A **contact** gets a task for its owner, never a lead queue |
| 3. Explain | The alert says why: what they asked for or did, their fit, the ad or page they came from. "Score 72" alone helps nobody |
| 4. Pause | Nurture stops, only for people who are in it (Part 6) |
| 5. Clock | Asked to talk: 4 working hours. By score: 2 working days **[House]** |
| 6. Chase | Still untouched: remind the owner, then tell their manager |
| 7. Close | Sales accepts, or rejects with a reason |

| Rejection reason | Goes to | Marketing does |
|-|-|-|
| Not a fit | Disqualified | Checks the fit rules if this grows |
| Bad timing | Recycled, date from sales | Slow nurture until then |
| No answer | Recycled, 60 days **[House]** | Nurture again |
| Wrong details | Stays Qualified | Repairs the record and returns it |
| Already talking to us | Follows the deal | Checks for duplicates |

When a person is recycled, reset the interest score to zero. Otherwise one click makes them qualified again.

**Converting a lead cannot be undone.** [[Salesforce]][convert] The person stays one record in Marketo and becomes a contact. [[Adobe]][conv2] Before launch, the Salesforce admin must map the lead's custom fields to contact and opportunity, or source and click ID stop at the lead.

## Part 5. Scoring that sales will trust

Use two scores. **Fit** says whether they could buy. **Interest** says whether they might buy now. One combined number hides the difference between a keen student and a quiet finance director.

Adobe also recommends using both kinds, and keeping the values in tokens so you can change them in one place. [[Adobe]][scoring]

**Harbourline's model [House]**

| Fit | Points | | Interest | Points |
|-|-|-|-|-|
| 50 to 500 staff | 20 | | Attended a webinar | 20 |
| 20 to 49, or 501 to 1,000 staff | 10 | | Pricing page visit, once a day | 15 |
| Payroll, HR or finance role | 20 | | Downloaded a guide | 10 |
| Manager or above | 10 | | Clicked an email, once a day | 3 |
| | | | Opened an email | 0 |
| | | | No activity for 30 days | −10 |

- **Fit gate: 30.** Below that, no amount of clicking creates a lead.
- **A demo request skips the score.** It goes straight to sales, unless the person is disqualified.
- **Opens score zero.** Apple Mail loads images whether or not a person reads. [[Apple]][apple]
- **Clicks score low.** Software can click links too. Marketo can log or filter activity that looks like a bot. [[Adobe]][bots] Check those settings before you trust clicks.
- **Fit rules run once per person.** If a job title changes, recalculate the whole fit score. Do not add to it.
- **The monthly deduction** stops at zero.

### Choose the threshold with your own data

Adobe's guide suggests starting at 100, and its worked example uses 50. [[Adobe]][scoring] Neither number knows your sales team. Do this instead:

1. Export people from the last six months who passed the fit gate, with their score **as it was before a deal opened**. A score taken afterwards includes the activity sales caused, and makes the model look better than it is.
2. Group them by score. Count people and deals in each group.
3. Pick the lowest threshold that sales can still handle.

Harbourline's sales team can work 120 scored leads a month:

| Interest score | People, 6 months | Became deals | Rate |
|-|-|-|-|
| 80 and over | 240 | 48 | 20.0% |
| 60 to 79 | 420 | 42 | 10.0% |
| 40 to 59 | 900 | 27 | 3.0% |
| Under 40 | 4,440 | 22 | 0.5% |

| Threshold | Leads a month | Share of deals caught | Verdict |
|-|-|-|-|
| 80 | 40 | 35% | Sales has time to spare, and most deals are missed |
| **60** | **110** | **65%** | **Fits the team. Choose this** |
| 40 | 260 | 84% | More than twice what sales can work |

If the rate does not rise with the score, the score is not measuring interest. Fix the points before the threshold.

**Fewer than about 50 past deals [House]?** Do not calculate a threshold. Send sales the demo requests plus anyone with good fit who did two strong things in 30 days, such as a webinar and a pricing visit. Review after a quarter.

## Part 6. Nurture

Nurture is for people who fit but are not ready. It should answer the next question they have, and stop when they talk to sales.

A stream is an ordered set of content. The cadence decides when the next piece goes out. When someone has received everything in a stream, they are exhausted. [[Adobe]][engagement]

| Stream | For | Content answers | Moves on when |
|-|-|-|-|
| 1. Problem | Known, Engaged | Is this worth fixing? | They view the product or pricing pages |
| 2. Options | Engaged | What are my choices? | They qualify |
| 3. Later | Recycled | What changed since we spoke? | Return date passes and they are active |

Start with streams 1 and 2, four emails each, every two weeks **[House]**. Write the content before you build the streams.

**Entry:** fit gate passed, permission to email, stage is Known, Engaged or Recycled, no open deal.
**Exit or pause:** Qualified, Accepted, Opportunity, Customer, Disqualified, unsubscribed.

**Traps**

- The step that pauses someone also **adds them to the program** if they were not in it. [[Adobe]][cadence] Always filter for members first, or your handoff fills the nurture with strangers.
- Rules for moving between streams sit on the stream people move **into**. All filters must match, and the rules also apply to paused people. [[Adobe]][transition]
- Add people at least 25 hours before the next send, or they miss it. [[Adobe]][notsent] A test person added an hour before the send receives nothing, and nothing is broken.
- Nobody notices an exhausted stream. Check it monthly.

To decide which emails are worth writing, and to judge them by money instead of opens, use the Email skill in the [growth marketing toolkit][growth].

## Part 7. From ad click to revenue

An ad platform can count leads. Only your CRM knows which became customers. The job here is to carry a few values the whole way, then send the outcome back.

**Harbourline spent $10,000 on each of two campaigns:**

| Campaign | Leads | Cost per lead | Deals | Cost per deal |
|-|-|-|-|-|
| Free template | 200 | $50 | 5 | $2,000 |
| Buyer's guide | 50 | $200 | 10 | $1,000 |

Judged on cost per lead, they would cut the campaign that brings twice the deals.

### Carry these values

| Value | Form or person | Salesforce lead | Salesforce opportunity | Rule |
|-|-|-|-|-|
| Original source and campaign | Yes | Yes | Yes | Written once, then blocked |
| Latest source and campaign | Yes | Yes | No | Always overwritten |
| Google click ID | Yes | Yes | Yes | Latest click. 255 characters [[Google]][gsf] |
| LinkedIn click ID | Yes | Yes | Yes | Only if you will send results back to LinkedIn **[House]** |
| Reason qualified | Yes | Yes | No | Set by L3 or L4 |

1. **Capture.** Hidden form fields can read a value from the page address, a cookie or the referring page. [[Adobe]][hidden] The page address alone fails when a visitor lands on one page and fills in the form on another. One way around it is to store the values in a first-party cookie, subject to your consent rules, and let the form read that **[House]**. The exact field settings for the Google and LinkedIn click IDs, and a test for each, are in the [form tracking guide][forms].
2. **Map.** The Salesforce admin maps lead fields to opportunity fields, so the values survive conversion.
3. **Prove it.** Click a real tagged link, look at two other pages, fill in the form, and follow the values to a test opportunity.

**One idea in several channels?** Give it an ID such as `idea014` and use it as the campaign value in every link. Original campaign then holds the first idea and Latest campaign the newest one, with the rules in the table. The [campaign ID guide](shared/campaign-id.md) has the steps for ads, links, forms and the CRM **[House]**.

### Each platform

| Platform | Lead comes in | Outcome goes back |
|-|-|-|
| **Google** | Your website form | Connect Salesforce to Google's Data Manager. It can send an event when a lead status or deal stage changes. [[Google]][gsf] |
| **LinkedIn** | Marketo's lead form connection. It expires one year after you authorise it, so put a reminder in the calendar. [[Adobe]][linkedin] | Upload conversions by file, daily or weekly. [[LinkedIn]][liconv] Adobe lists its own LinkedIn connection for audiences, not conversions. [[Adobe]][adnet] |
| **Meta** | Marketo's Facebook lead ads connection, or your website form | Marketo can send stages back through a revenue model. Adobe describes this only for people who came from Facebook lead ads, not from a website form. [[Adobe]][meta] |

Marketo has its own Google upload too, but it works through a revenue model. [[Adobe]][gmodel] The model is not included in the Select package. [[Adobe]][packages] Ask your Adobe account manager what your contract covers. That is why the Google row above goes through Salesforce.

**Choose the right outcome to send.** Google does not import a conversion uploaded more than 90 days after the last click. [[Google]][gsf] If your sales take longer, send an earlier stage such as Accepted. It should be a stage sales confirms, happen soon after the click, and happen often enough for the platform to learn from.

For the platform side, use the conversion tracking skills in the [Google][gtk], [LinkedIn][ltk] and [Meta][mtk] toolkits.

### Read results by start month

Group people by the month they arrived, and follow each group. This month's deals mostly come from ads you ran months ago. Dividing them by this month's spend tells you nothing.

First touch credits the program that first brought the person in. Multi-touch shares credit across programs that helped. [[Adobe]][touch] Neither proves the ads caused the sale. For that you need a test where some people or places see no ads.

## Part 8. Recipes

Each starts from the [build spec](templates/build-spec.md). Copy the row, then fill in the spec.

| Program | Statuses, in step order (success in bold) | Core automation | Common mistake |
|-|-|-|-|
| **Content download** | Visited, **Downloaded** | Form fill: set status, deliver by email, score, set source | Sending every download to sales |
| **Webinar** | Invited, Registered, No show, **Attended** | Form fill: confirm. Reminders to Registered only. Afterwards: one email for each result | Reminding people who never registered |
| **Newsletter** | Sent, **Clicked** | One email program to an agreed audience | A growing list with no exit for people who stopped clicking |
| **Nurture** | Member, **Qualified** | Part 6 | No exit when sales steps in |
| **Win back** | Sent, **Returned** | No click, visit or form fill in 180 days **[House]**: two emails, then stop mailing them | Choosing people by opens |
| **Confirmation** | Sent, **Delivered** | One operational email per action | Adding a promotion to it |

No show comes before Attended because a status cannot move down. If the attendance list is corrected later, the person can still move up.

## Part 9. Before you switch anything on

Write down **how many people you expect** before you look at the number Marketo shows. If they differ by more than 10% **[House]**, stop and find out why.

Then work through the [QA checklist](templates/qa-checklist.md). It has five gates: who, what, side effects, test, way back.

Launch in this order **[House]**: test people, then a small real group, then everyone.

### If something goes wrong

| What is running | Do this first | Then |
|-|-|-|
| **A batch** | Abort it. No more people enter | Finished steps are not undone. A sent email stays sent. [[Adobe]][abort] |
| **A trigger** | Deactivate it. No new people enter | People already inside **keep going**. Remove them with a small batch campaign: filter on members of that campaign, and use Remove from Flow. [[Adobe]][stop] |
| **A nurture** | Turn the program off | Find out who received what |
| **Bad data into Salesforce** | Stop the campaign that writes it, and call the Salesforce admin | Restore from an export. Take one before every mass change |

Then write down what happened, how many people it reached and which check would have caught it. Send an apology email only if the mistake harms or confuses people. A second unwanted email is rarely the cure.

## Part 10. Run it

**Every week, 20 minutes**

- Leads past the response time, by owner
- Sync errors
- Campaigns that failed or ran on an unexpected number of people
- New people with no source

**Every month**

- Conversion and days between stages, by start month
- Rejection reasons. The largest one is your next project
- Deals with no contact role
- Exhausted and paused people in nurture
- Active trigger campaigns nobody recognises

**Every quarter**

- Redo the threshold table in Part 5
- Meet with sales. Bring ten accepted and ten rejected leads, and read them together
- Archive finished programs and switch off their triggers

End each review with decisions, not only numbers: what changes, who does it, and which number should move.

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

## Sources

Checked on 23 December 2026. Dates in brackets are the "last updated" dates on the pages. These pages change. If a decision depends on one and more than 60 days have passed, open it again.

**Marketo basics:** [Program types][programs] (13 May 2026) · [Batch and trigger][batch] (13 May 2026) · [Qualification rules][qual] (13 May 2026) · [Channels][channel] (3 Nov 2026) · [Operational email][operational] (7 Oct 2026) · [Setup steps][setup] (3 Nov 2026) · [Person limit][cap] (3 Nov 2026) · [Organising programs][folders] (13 May 2026) · [Campaign priority][priority] (18 Aug 2026) · [Abort][abort] (13 May 2026) · [Stopping a trigger][stop] (15 Dec 2026) · [Packages][packages] (14 Dec 2026) · [Sandbox][sandbox] (13 May 2026)

**Salesforce:** [What syncs][sync] (7 Oct 2026) · [Choosing fields][fields] (6 Oct 2026) · [Sync user][user] (7 Oct 2026) · [Connecting][connect] (7 Oct 2026) · [Sign in][oauth] (4 Dec 2026) · [Connected app change][sfapps] (25 Aug 2025) · [Blocking updates][block] (3 Nov 2026) · [Actions that sync people][implied] (7 Oct 2026) · [Campaign sync][campsync] (7 Oct 2026) · [Matching statuses][match] (7 Oct 2026) · [Sync step][syncstep] (7 Oct 2026) · [Duplicate leads][dupe] (18 Aug 2026) · [Deleting][delete] (7 Oct 2026) · [Opportunities][opp] (7 Oct 2026) · [Conversion, Salesforce][convert] (no date shown) · [Conversion, Adobe][conv2] (7 Oct 2026)

**Scoring, nurture and ads:** [Scoring model][scoring] (19 Aug 2024) · [Bot filter][bots] (7 Oct 2026) · [Apple Mail][apple] (12 Dec 2025) · [Engagement programs][engagement] (7 Oct 2026) · [Pausing][cadence] (29 Sep 2026) · [Moving between streams][transition] (7 Oct 2026) · [Nurture not sending][notsent] (15 Dec 2026) · [Hidden fields][hidden] (13 May 2026) · [Google and Salesforce][gsf] (no date shown) · [Google and revenue models][gmodel] (7 Oct 2026) · [LinkedIn forms][linkedin] (3 Nov 2026) · [LinkedIn conversions][liconv] (no date shown) · [Meta offline conversions][meta] (13 May 2026) · [Ad connections][adnet] (13 May 2026) · [First and multi-touch][touch] (7 Oct 2026)

**AI connection:** [MCP server][mcp] (10 Dec 2026) · [MCP announcement][mcpblog] (3 Aug 2026) · [MCP operations][mcpops] (1 Dec 2026) · [Coworker][coworker] (5 Nov 2026) · [Build programs][buildskill] (5 Nov 2026) · [Governance][govern] (18 Nov 2026) · [API limits][api] (7 Oct 2026)

Independent work, not made or endorsed by Adobe, Salesforce, Google, LinkedIn, Meta or Apple.

[programs]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/programs/creating-programs/understanding-programs
[batch]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/creating-a-smart-campaign/understanding-batch-and-trigger-smart-campaigns
[qual]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/using-smart-campaigns/edit-qualification-rules-in-a-smart-campaign
[channel]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/administration/tags/create-a-program-channel.html?lang=en
[operational]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/email-marketing/general/functions-in-the-editor/make-an-email-operational
[setup]: https://experienceleague.adobe.com/en/docs/marketo/using/getting-started/initial-setup/setup-steps
[cap]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/email-setup/enable-person-restrictions-for-smart-campaigns
[folders]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/programs/working-with-programs/best-practice-how-to-organize-your-programs
[priority]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-28258
[abort]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/using-smart-campaigns/abort-a-smart-campaign
[stop]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-29207
[packages]: https://helpx.adobe.com/legal/product-descriptions/adobe-marketo-engage---product-description.html
[sandbox]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/miscellaneous/marketo-sandbox
[sync]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/understanding-the-salesforce-sync
[fields]: https://experienceleague.adobe.com/en/docs/experiences-by-you/implementing-new-instance/syncing-fields-for-crm-integration
[user]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/setup/enterprise-unlimited-edition/step-2-of-3-create-a-salesforce-user-for-marketo-enterprise-unlimited
[connect]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/setup/enterprise-unlimited-edition/step-3-of-3-connect-marketo-and-salesforce-enterprise-unlimited
[oauth]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/log-in-using-oauth-2-0
[sfapps]: https://admin.salesforce.com/blog/2025/get-ready-for-changes-to-connected-app-usage-restrictions
[block]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/field-management/block-updates-to-a-field
[implied]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/implied-salesforce-actions
[campsync]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-campaign-sync
[match]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/how-to-match-program-statuses-and-salesforce-campaign-statuses-prior-to-sync
[syncstep]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/salesforce-flow-actions/sync-person-to-sfdc
[dupe]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-29531
[delete]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-deleting-a-lead-contact
[opp]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-opportunity-sync.html?lang=en
[convert]: https://help.salesforce.com/s/articleView?id=sf.leads_convert.htm&language=en_US&type=5
[conv2]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-converting-a-lead-into-a-contact-in-salesforce
[scoring]: https://experienceleague.adobe.com/en/docs/experiences-by-you/implementing-new-instance/building-person-scoring-model
[bots]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/email-setup/filtering-email-bot-activity
[apple]: https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/
[engagement]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/email-marketing/drip-nurturing/creating-an-engagement-program/understanding-engagement-programs
[cadence]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/program-flow-actions/change-engagement-program-cadence
[transition]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/email-marketing/drip-nurturing/engagement-program-streams/transition-people-between-engagement-streams
[notsent]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-28581
[hidden]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/forms/form-fields/set-a-hidden-form-field-value
[gsf]: https://support.google.com/google-ads/answer/13548778?hl=en
[gmodel]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/reporting/revenue-cycle-analytics/revenue-cycle-models/set-google-adwords-conversions-in-the-revenue-model
[linkedin]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/social/social-functions/set-up-linkedin-lead-gen-forms.html?lang=en
[liconv]: https://business.linkedin.com/advertise/ads/conversion-tracking
[meta]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/facebook/understanding-facebook-offline-conversions.html?lang=en
[touch]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/reporting/revenue-cycle-analytics/program-analytics/understanding-the-program-opportunity-analysis-area
[mcp]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server
[mcpops]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/mcp-server-operations
[coworker]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/coworker-for-marketo/overview
[buildskill]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/coworker-for-marketo/skills/build-programs
[govern]: https://experienceleague.adobe.com/en/perspectives/get-your-marketo-engage-instance-ready-for-ai-governance
[api]: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/rest/rest-api
[growth]: https://github.com/mwinyitopping/growth-marketing-toolkit
[gtk]: https://github.com/mwinyitopping/google-ads-toolkit
[ltk]: https://github.com/mwinyitopping/linkedin-ads-toolkit
[mtk]: https://github.com/mwinyitopping/meta-ads-toolkit
[forms]: shared/form-tools.md#how-the-click-id-gets-into-marketo
[adnet]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/ad-network-integrations/understanding-ad-network-integrations
[mcpblog]: https://business.adobe.com/blog/connect-the-power-of-your-ai-tools-with-the-mcp-server-for-marketo-engage
