# QA checklist

Use it on the built campaign, with its build spec open. One "no" means stop. Write "does not apply" with a reason instead of leaving a line empty.

**Campaign:**  **Spec version:**  **Checked by:** (not the person who built it, if you can)

## Gate 1. Who
- [ ] The number of people is within 10% of the number written in the spec beforehand
- [ ] Ten people opened at random belong in the audience
- [ ] All or any is set the way the spec says
- [ ] Standard exclusions are there, and an unsubscribed test person is left out
- [ ] Permission covers this message in each country
- [ ] The once or every time setting matches the spec

## Gate 2. What
- [ ] Every link works, goes to the right page and carries the right campaign values
- [ ] Every token shows a real value, and has a fallback when the field is empty
- [ ] Sender, reply address, subject and postal address are right
- [ ] The unsubscribe link works
- [ ] Any email marked operational is a message the person needs, with no promotion in it
- [ ] It reads well on a phone and with images turned off

## Gate 3. Side effects
- [ ] The number of new Salesforce records is known and accepted
- [ ] Contacts never go to a lead queue
- [ ] Only lifecycle campaigns change the stage
- [ ] The score step matches the scoring model
- [ ] A step that pauses nurture is limited to people already in that nurture
- [ ] No other active campaign reacts in a way the spec does not list
- [ ] Shared lists, snippets or fields were not edited without checking what uses them
- [ ] The campaign does not trigger itself

## Gate 4. Test
- [ ] New person, lead, contact and unsubscribed person all gave the result in the spec
- [ ] The person's activity log shows each step, in order
- [ ] The Salesforce record has the right owner, source and reason
- [ ] Test people were added at least 25 hours before a nurture send
- [ ] Settings were read back after saving, and match the spec

## Gate 5. Way back
- [ ] The person who can stop it is available at launch
- [ ] They know that stopping a trigger does not stop people already inside
- [ ] There is an export of every value this will change in bulk
- [ ] Someone will look after 1 hour and after 1 day

## Verdict
**Go / Stop**
Reason:
Approved to launch by, for exactly this action:
Date and time:
