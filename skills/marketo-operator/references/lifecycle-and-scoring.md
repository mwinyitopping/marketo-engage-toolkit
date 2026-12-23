# Lifecycle and scoring

Harbourline is an invented company and its numbers are made up. **[House]** marks a working rule.

Part 6 is in [nurture-and-programs.md](nurture-and-programs.md).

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

## Page dates

Checked on 23 December 2026.

- Apple Mail: 12 Dec 2025
- Bot filter: 7 Oct 2026
- Conversion, Adobe: 7 Oct 2026
- Conversion, Salesforce: no date shown
- Opportunities: 7 Oct 2026
- Campaign priority: 18 Aug 2026
- Scoring model: 19 Aug 2024

[apple]: https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/
[bots]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/email-setup/filtering-email-bot-activity
[conv2]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-converting-a-lead-into-a-contact-in-salesforce
[convert]: https://help.salesforce.com/s/articleView?id=sf.leads_convert.htm&language=en_US&type=5
[opp]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/crm-sync/salesforce-sync/sfdc-sync-details/sfdc-sync-opportunity-sync.html?lang=en
[priority]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-28258
[scoring]: https://experienceleague.adobe.com/en/docs/experiences-by-you/implementing-new-instance/building-person-scoring-model
