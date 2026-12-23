# Launch and run

Harbourline is an invented company and its numbers are made up. **[House]** marks a working rule.

Part 5 is in [lifecycle-and-scoring.md](lifecycle-and-scoring.md).

## Part 9. Before you switch anything on

Write down **how many people you expect** before you look at the number Marketo shows. If they differ by more than 10% **[House]**, stop and find out why.

Then work through the [QA checklist](qa-checklist.md). It has five gates: who, what, side effects, test, way back.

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

## Page dates

Checked on 23 December 2026.

- Abort: 13 May 2026
- Stopping a trigger: 15 Dec 2026

[abort]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/core-marketo-concepts/smart-campaigns/using-smart-campaigns/abort-a-smart-campaign
[stop]: https://experienceleague.adobe.com/en/docs/experience-cloud-kcs/kbarticles/ka-29207
