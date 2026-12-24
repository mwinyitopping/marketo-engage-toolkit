# Ads to revenue

Harbourline is an invented company and its numbers are made up. **[House]** marks a working rule.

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

**One idea in several channels?** Give it an ID such as `idea014` and use it as the campaign value in every link. Original campaign then holds the first idea and Latest campaign the newest one, with the rules in the table. The [campaign ID guide](campaign-id.md) has the steps for ads, links, forms and the CRM **[House]**.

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

## Page dates

Checked on 23 December 2026.

- Ad connections: 13 May 2026
- Google and revenue models: 7 Oct 2026
- Google and Salesforce: no date shown
- Hidden fields: 13 May 2026
- LinkedIn conversions: no date shown
- LinkedIn forms: 3 Nov 2026
- Meta offline conversions: 13 May 2026
- Packages: 14 Dec 2026
- First and multi-touch: 7 Oct 2026

[adnet]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/ad-network-integrations/understanding-ad-network-integrations
[forms]: form-tools.md#how-the-click-id-gets-into-marketo
[gmodel]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/reporting/revenue-cycle-analytics/revenue-cycle-models/set-google-adwords-conversions-in-the-revenue-model
[gsf]: https://support.google.com/google-ads/answer/13548778?hl=en
[gtk]: https://github.com/mwinyitopping/google-ads-toolkit
[hidden]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/forms/form-fields/set-a-hidden-form-field-value
[liconv]: https://business.linkedin.com/advertise/ads/conversion-tracking
[linkedin]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/social/social-functions/set-up-linkedin-lead-gen-forms.html?lang=en
[ltk]: https://github.com/mwinyitopping/linkedin-ads-toolkit
[meta]: https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/facebook/understanding-facebook-offline-conversions.html?lang=en
[mtk]: https://github.com/mwinyitopping/meta-ads-toolkit
[packages]: https://helpx.adobe.com/legal/product-descriptions/adobe-marketo-engage---product-description.html
[touch]: https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/reporting/revenue-cycle-analytics/program-analytics/understanding-the-program-opportunity-analysis-area
