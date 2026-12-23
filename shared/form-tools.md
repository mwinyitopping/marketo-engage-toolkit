# Counting form and booking submissions as conversions

How to connect six common tools to Google Ads, LinkedIn Ads and Meta Ads without writing code. Steps come from each company's own pages, or its plugin's published code where stated, read on 23 December 2026. Menus move, so open the link if a name does not match.

This file is the same in the Google, LinkedIn and Meta toolkits. Change it in all three.

## Find your tool

| Tool | Google Ads | LinkedIn Ads | Meta Ads |
|-|-|-|-|
| **HubSpot** | Built in: form or lifecycle stage | Built in: lifecycle stage only | Built in: form or lifecycle stage |
| **Typeform** | Google Tag Manager | Thank you page | Built in |
| **Calendly** | Through Google Analytics | Thank you page | Built in |
| **Contact Form 7** | Google's Site Kit plugin, through Analytics | Needs a developer | Meta's WordPress plugin |
| **WPForms** | Thank you page | Thank you page | Thank you page |
| **Marketo Engage** | Thank you page. Later stages: built in, if your contract includes it | Thank you page | Thank you page. Later stages: built in, for Facebook Lead Ads only |

Use **one** method for each form on each platform. Two methods at once is the most common cause of double counting.

Another tool? Look in its own help pages for a Google, LinkedIn or Meta connection. If there is none, use the thank you page method if the tool can redirect after a submission.

## The thank you page method

After a real submission, the tool sends the person to a page nobody else sees. The ad platform counts visits to that page. It works for any tool that can redirect.

1. Make a page on your own site, such as `yoursite.com/thank-you-demo`. Use a different page for each form that counts separately.
2. Keep it out of menus and search results, and do not link to it anywhere else. Every visit can count.
3. Make sure the ad platform's tag is on that page.
4. Set the form to redirect there. The steps for each tool are below.
5. Create the conversion:

| Platform | Where | What to choose |
|-|-|-|
| Google Ads | Goals, Summary, **Create conversion action**, then conversions on a website. Choose to set it up with a URL. [Create](https://support.google.com/google-ads/answer/16560108), [URL setup](https://support.google.com/google-ads/answer/12676738) | "URL contains" with your page. "URL is" needs an exact match, so it misses visits when a tool adds text to the end of the address. Count: **One** for leads. This method needs the Google tag, and cannot be set up through Tag Manager |
| LinkedIn Ads | Campaign Manager, Account Assets, **Conversions**. [LinkedIn](https://business.linkedin.com/advertise/ads/conversion-tracking) | A page visit conversion with your page. Then add it to each ad set, or nothing is recorded |
| Meta Ads | Events Manager, Create, **Create Custom Conversion**. [Meta](https://developers.facebook.com/documentation/meta-pixel/implementation/conversion-tracking), [WPForms walkthrough](https://wpforms.com/track-form-submissions-facebook-pixel/) | All URL traffic, with a rule that matches your page |

The page address must never contain a name, email or phone number, because the tags send the address to the ad platforms.

## HubSpot

**Before you start:** connect the ad account in HubSpot. Conversion events need Marketing Hub Starter or higher (5 events on Starter, 50 on Professional, 100 on Enterprise). On a plan without them, use the thank you page method.

**Add the tag.** Settings icon, Marketing, Ads, **Pixels** tab, **Add pixel**. It then loads on HubSpot pages and on any page with the HubSpot tracking code. If the same pixel is already on the site by hand or through Tag Manager, keep only one of them. [Install pixels](https://knowledge.hubspot.com/ads/install-pixels-from-external-ad-networks)

**Google Ads.** Marketing, Ads, **Create**, **Conversion event**. Ad network: Google. Event trigger: **Form submission**. Pick the pixel, the HubSpot form, and a new or existing Google conversion action. Under **Data sharing**, choose at least one contact detail (HubSpot recommends email), then **Create event**. HubSpot says form data does not sync through Enhanced Conversions when the ad account is managed under a Google Ads manager account. For a later stage, such as qualified lead, choose **Lifecycle stage change**. [Google events](https://knowledge.hubspot.com/ads/create-and-sync-ad-conversion-events-with-your-google-ads-account)

**LinkedIn Ads.** Marketing, Ads, **Create event**. Ad network: LinkedIn. Choose the lifecycle stage and a value, then the data sharing settings, then **Create event**. There is no form trigger, so choose the stage your form gives a new contact. It only counts stage changes made after you create the event. [LinkedIn events](https://knowledge.hubspot.com/ads/create-and-sync-ad-conversion-events-with-your-linkedin-ads-account)

**Meta Ads.** Marketing, Ads, **Create**, **Event**. Ad network: Meta. Event trigger: **Form Submission**. Pick the form and the Meta event, then **Create event**. The Meta pixel must be installed through HubSpot, and any copy added by hand removed. HubSpot sends a browser and a server copy, and Meta removes the duplicate. Only HubSpot forms work. [Meta events](https://knowledge.hubspot.com/ads/create-and-sync-ad-conversion-events-with-your-meta-ads-accounts-using-metas-conversion-api)

**Consent.** Each event has an optional consent setting that names the contact property holding the person's choice.

## Typeform

**Google Ads.** Uses Google Tag Manager, and needs a Typeform Business account. It cannot be used on a form with a payment question.
1. In the form settings, turn on **Cookie consent** and publish.
2. **Connect** tab, **Google Tag Manager**, **Connect**. Paste the container ID (GTM-XXXXXX) and save. [Typeform](https://help.typeform.com/hc/en-us/articles/360029583611-Add-Google-Tag-Manager-to-a-form)
3. In Tag Manager, make a trigger of type **Custom Event** with the event name `TypeformSubmit`. [Triggers](https://support.google.com/tagmanager/answer/7679219)
4. Add a **Google Ads Conversion Tracking** tag with your conversion ID and label, use that trigger, preview, then publish. [Google Ads tag](https://support.google.com/tagmanager/answer/6105160)

People who refuse Typeform's cookies are not tracked.

**Meta Ads.** **Connect** panel, **Facebook Pixel**, **Connect**, paste the pixel ID. Needs a Business, Growth or Enterprise plan. Typeform sends two custom events, `TypeformFirstInteraction` and `TypeformSubmit`. Count only `TypeformSubmit`. This connection does not work with Meta's Conversions API. [Setup](https://help.typeform.com/hc/en-us/articles/360029259432-Facebook-pixel-integration-Installation-and-setup), [limits](https://help.typeform.com/hc/en-us/articles/10583590511124-Facebook-pixel-integration-Troubleshooting-limitations-and-other-FAQs)

**LinkedIn Ads.** Use the thank you page. In the **Content** panel, click **+** next to **Endings**, choose **Redirect to URL**, then **URL**, and enter your page. It must start with https. Needs the Plus plan or higher. Do not put answers into the address. [Redirects](https://help.typeform.com/hc/en-us/articles/360051791392-End-Screens-and-redirects)

## Calendly

The built-in connections and the redirect need a paid plan. The connections are set by an owner or admin.

**Google Ads.** Calendly has no direct Google Ads connection. It goes through Google Analytics:
1. Calendly: **Automations**, **Integrations & apps**, **Google Analytics**. Paste the Measurement ID (G-XXXXXXXXXX) and save. [Calendly](https://calendly.com/help/calendly-google-analytics)
2. Book a test meeting. In Google Analytics, mark `invitee_meeting_scheduled` as a key event.
3. Google Ads: **Tools**, **Data manager**. Link the Analytics property, then select that key event as a conversion. It can take 24 to 48 hours to appear. [Google](https://support.google.com/google-ads/answer/16560108)
4. Leave out the earlier events, such as `invitee_select_time`. They are clicks, not bookings.

**Meta Ads.** **Automations**, **Integrations & apps**, **Meta Pixel**, **Go to Setup**, paste the pixel ID, save. A booking arrives as `invitee_meeting_scheduled`. Build the custom conversion on that event only. [Calendly](https://calendly.com/help/calendly-meta-pixel)

**LinkedIn Ads.** Use the thank you page. Edit the event type, **More options**, **Confirmation page**, **Redirect to an external site**, enter your page, save. Leave **Pass event details to your redirected page** off: it adds the person's name and email to the address, and the ad tags would send them on. [Redirect](https://calendly.com/help/how-to-redirect-invitees-to-another-site-after-booking)

## Contact Form 7 (WordPress)

**Google Ads.** Use Google's free Site Kit plugin.
1. Install **Site Kit by Google** and connect Analytics.
2. **Site Kit**, **Settings**, **Connected Services**, **Analytics**, **Edit**, turn on **Plugin conversion tracking**. [Site Kit](https://sitekit.withgoogle.com/documentation/using-site-kit/plugin-conversion-tracking/)
3. Send a test form. In version 1.194.0 the plugin's code sends an Analytics event named `contact`. Mark it as a key event.
4. Bring it into Google Ads through **Data manager**, as in step 3 for Calendly.

**Meta Ads.** Install **Meta pixel for WordPress**, made by Meta, and finish its setup. In version 5.2.2 its code sends a `Lead` event after Contact Form 7 confirms the message was sent, from the browser and the server. Do not run a second Meta pixel plugin. [Plugin](https://wordpress.org/plugins/official-facebook-pixel/)

**LinkedIn Ads.** No setup without code is documented by either company. A developer can act on the form's `wpcf7mailsent` event, which happens only when the message was sent. Do not use `wpcf7submit`: it also happens when sending fails. [Events](https://contactform7.com/?p=21911)

## WPForms (WordPress)

One thank you page covers all three platforms, and it is the method WPForms describes.

1. Create and publish the page.
2. In the form: **Settings**, **Confirmations**. Set **Confirmation Type** to **Show Page** and pick the page. Leave **URL Parameters** free of personal details. [WPForms](https://wpforms.com/docs/setup-form-confirmation-wpforms/)
3. Create the conversion on each platform, as in the table above. WPForms has its own guides for [Google Ads](https://wpforms.com/how-to-track-form-submissions-as-google-adwords-conversions/) and [Meta](https://wpforms.com/track-form-submissions-facebook-pixel/).

**Watch for a second count.** Two plugins also report WPForms by themselves:
- **Site Kit**, with Plugin conversion tracking on, sends `submit_lead_form`. Do not make it a second primary conversion next to the thank you page.
- **Meta pixel for WordPress** sends `Lead`. In version 5.2.2 its code does so when WPForms starts to process the form, before WPForms checks it for errors, so failed attempts can be included. Optimize for the thank you page conversion, not for `Lead`.

## Marketo Engage

**Form submissions, all three platforms.** Use the thank you page.

1. Create the page first. A Marketo landing page must be approved before a form can use it.
2. **Marketing Activities**, select the form, **Edit Form**, **Form Settings**, **Settings**, then scroll to **Thank You Page**.
3. Set **Follow Up With** to **Landing Page** and pick it, or to **External URL** and enter the full address. If you use several choices, check the **Default** one too. With **Stay On Page** there is no page to count.
4. **Finish**, then **Approve and Close**. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/forms/creating-a-form/set-a-form-thank-you-page)
5. The ad tags must be on the thank you page. For a Marketo landing page: **Edit Draft**, **Landing Page Actions**, **Edit Page Meta Tags**. Paste the platform's own tag into the custom HEAD content, save, and approve the page. If your template already loads the tags, skip this, or they run twice. [Adobe](https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/landing-pages/landing-page-actions/edit-landing-page-title-and-metadata.html?lang=en)
6. Create the conversion on each platform, as in the thank you page table.

Must the visitor stay on the page? Then a developer is needed. Ask them to use the form's `onSuccess` event, which runs after a successful submission. `onSubmit` runs before Marketo knows whether it worked. [Adobe](https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/javascriptapi/forms-api-reference)

**Google Ads, later stages.** Marketo can send stages of your revenue model, such as qualified lead, to Google. Not every contract includes it, so ask your Adobe account manager. Auto-tagging must be on in Google Ads.
1. **Admin**, **LaunchPoint**, **New**, **New Service**, **Google AdWords**. Authorize, then choose daily or weekly uploads and first or last click. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/additional-integrations/add-google-adwords-as-a-launchpoint-service)
2. **Analytics**, open the model, **Edit Draft**, pick a conversion for each stage, then approve the stages. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/reporting/revenue-cycle-analytics/revenue-cycle-models/set-google-adwords-conversions-in-the-revenue-model)
3. Conversions created from Marketo are switched on for bidding. Keep only one step of the funnel for bidding, and set the others to secondary in Google Ads.

**Meta Ads, later stages.** Marketo can send revenue model stages to Meta, but Adobe describes this only for people who came from **Facebook Lead Ads**, not from a form on your website. [Adobe](https://experienceleague.adobe.com/docs/marketo/using/product-docs/demand-generation/facebook/understanding-facebook-offline-conversions.html?lang=en), [setup](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/facebook/set-up-facebook-offline-conversions)

**LinkedIn Ads, later stages.** Adobe's list of ad connections shows audiences for LinkedIn, not conversions. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/ad-network-integrations/understanding-ad-network-integrations)

### How the click ID gets into Marketo

A click ID is a code the ad platform adds to your page address when someone clicks an ad. Google's is `gclid`. LinkedIn's is `li_fat_id`. If the form saves it on the person's record, you can later tell the platform which click became a qualified lead or a sale.

Marketo does not pick up either code until you add a field for it. The ad platform documents the code, and Adobe documents the form field. Neither describes the whole route, so test it as shown below.

**Set up the fields, once for each platform**

1. **Admin**, **Field Management**, **New Custom Field**. Make one text field for each code, such as `Google Click ID` and `LinkedIn Click ID`. The name cannot be changed later. If a CRM syncs with Marketo and needs the code too, create the field in the CRM and it appears in Marketo. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/administration/field-management/create-a-custom-field-in-marketo)
2. Add the field to the form and make it hidden.
3. Select it and click **Edit** next to **Autofill**. Choose where the value comes from, using the table, and enter the **Parameter Name** exactly as shown.
4. **Save**, **Finish**, then **Approve and Close**. [Adobe](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/demand-generation/forms/form-fields/set-a-hidden-form-field-value)

| | Google | LinkedIn |
|-|-|-|
| Turn on first | **Admin**, **Account settings**, **Auto-tagging** [Google](https://support.google.com/google-ads/answer/3095550) | **Enhanced conversion tracking** for the Insight Tag in Campaign Manager [LinkedIn](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/enabling-first-party-cookies?view=li-lms-2026-11) |
| Form is on the page the ad opens | **URL Parameter**, `gclid` | **URL Parameter**, `li_fat_id` |
| Form is on a later page | Needs a developer, see below | **Cookie Value**, `li_fat_id`. The Insight Tag must be on the site |
| How long the code is kept in the browser | 90 days with Google's script | 30 days from the latest ad click |

**Google, when the form is on a later page.** **URL Parameter** reads only the address of the page the person is on, so the code is gone once they click through. Google publishes a [script](https://support.google.com/google-ads/answer/7012522) that remembers it for 90 days and fills the hidden field. It fills fields once, when the page loads. A Marketo form can appear after that, so ask a developer to check the timing, or to save the code in a cookie that **Cookie Value** can read.

**Send the later stage back**

- **Google:** store the code exactly as it arrived, because capital letters matter. Send it with the person's email and the stage through Data Manager. Google's limit is 90 days after the click for click ID imports.
- **Google, with the built-in connection above:** Adobe's setup pages ask only for auto-tagging. They do not say how the connection finds the click, or whether it reads a field you made. Ask Adobe before you rely on your own field for it.
- **LinkedIn:** LinkedIn matches the person by hashed email, by `li_fat_id`, or both, and recommends sending both. [LinkedIn](https://learn.microsoft.com/en-us/linkedin/marketing/conversions/conversions-faq?view=li-lms-2026-10) Saving the code in Marketo sends nothing by itself. There are two ways to send it:
  - **Zapier** connects Marketo to LinkedIn Conversions. Its action has fields for email and **First Party Cookie ID**. That looks like the place for `li_fat_id`, but Zapier does not say so, so confirm it with Zapier. [Zapier](https://zapier.com/apps/marketo/integrations/linkedin-conversions)
  - **A developer** sends it through LinkedIn's Conversions API, where the code goes in as `LINKEDIN_FIRST_PARTY_ADS_TRACKING_UUID`. A Marketo [webhook](https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/webhooks/webhooks) in a trigger campaign can start it when the stage changes.
- **LinkedIn Lead Gen Forms:** the person never visits your site, so there is no `li_fat_id` to save. LinkedIn accepts its own lead ID instead, or the hashed email.

**Test it**

1. Open the page with `?gclid=TeSt123` at the end of the address, or `?li_fat_id=TeSt123`. If the address already has a `?`, use `&` instead.
2. Submit the form with test details, then open the person in Marketo. The field should show `TeSt123`, with the same capitals.
3. If the form is on a later page, start on the ad's page and click through before you submit. For LinkedIn, also do this with a real ad click, because the cookie is set by LinkedIn's tag.
4. Delete the test person. Never send a test code to an ad platform.

A click ID can point to one person. Save it only if the visitor's cookie choice and your privacy policy allow it.

## Check that one submission counts once

Do this for each form and each platform.

1. Accept cookies, turn off ad blockers, and open the page with the platform's checker: **Tag Assistant** for Google, **Test Events** in Events Manager for Meta. For LinkedIn, look at the conversion's status in Campaign Manager.
2. Click submit with a required field empty. **Nothing should count.** If it does, a click is being counted, not a submission.
3. Submit once with test details. **One** conversion should show, and one new entry in the form tool.
4. Reload the thank you page if you use one. Google's "One" setting stops a repeat for the same ad click. Meta can record the visit again, so never link to or reuse that page.
5. Refuse cookies and submit again. What is sent should match what your banner promises.
6. After a week, compare the platform with the form tool by day. Close to double means two methods are running: look for a second plugin, a pixel added by hand, or both an Analytics import and a Google Ads tag.

Delete the test entries from the form tool and the CRM.

## Personal details and consent

- Ad tags must follow the visitor's choice in your cookie banner. Connecting a tool does not ask for consent for you.
- Several of these connections can send hashed contact details, such as an email, to match people to ads. HubSpot asks you which ones. Your privacy policy has to cover it.
- Forms about health, finances or other sensitive subjects need legal advice before any ad tag goes on them.
