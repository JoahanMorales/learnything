# Legal and platform-policy constraints for learnything.ai (as of December 2026)

> Research notes, not legal advice. Every clause below comes from a page fetched on 2026-12-01/02 unless it is marked otherwise. Items marked "lawyer needed" need review by counsel in Mexico, the US and/or the EU before launch.

## 1. YouTube: embedding, monetization, the player, caching, search results, quota and audits

### Takeaway
A commercial, ad-supported site may embed YouTube videos through the IFrame Player / YouTube API Services, but under strict conditions:
- You may not charge users to watch embeds, and you may not sell ads on a page whose only value is YouTube data.
- You may not overlay, modify or obscure the player.
- Data that was not authorized by a user must be deleted or refreshed every 30 days, and search results must not be altered or mixed with other sources.

Since June 1, 2026, `search.list` has its own quota bucket, separate from the default 10,000 units/day. Getting more quota requires an API Compliance Audit, and Google also runs periodic audits.

### Cited Findings
**Monetization and charging**
- Ad-enabled sites are explicitly permitted: "Developing ad-enabled API Clients, such as an ad-enabled blog or website" (III.G.2.c) — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Prohibited: to "sell advertising, sponsorships, or promotions that are placed on or within YouTube audiovisual content" (III.G.1) — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Prohibited: to sell ads "on any page or screen that contains YouTube API Data" (III.G.1.d). The exception is when other, non-YouTube content on that page "offers enough independent value to justify such sales if the YouTube API Data were removed." — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- "must not charge users to watch content in an embedded YouTube player." (III.F.3.a) — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Prohibited: to "sell YouTube API Services or access to any components of YouTube API Services" (III.G.1.b) — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

**Player modification, overlays, autoplay**
- Prohibited: to "modify, build upon, or block any portion or functionality of a YouTube player" (III.I.6). Also: "must not remove, obscure, alter, or disable any links that appear in YouTube players" (III.I.4). Nesting the player in iframes "to circumvent YouTube policies" is banned (III.I.21). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Required Minimum Functionality says:
  - "Embedded players must have a viewport that is at least 200px by 200px" (480×270 is recommended for 16:9).
  - "You must not display overlays, frames, or other visual elements in front of any part of a YouTube embedded player."
  - "A page or screen must not have more than one YouTube player that automatically plays content simultaneously."
  - Autoplay must not start "until the player is visible" (more than half of it on screen).
  - "You must not make changes to the YouTube player that are not explicitly described by the API documentation."
  — [YouTube Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality)
- No downloading or caching of the audiovisual content "without YouTube's prior written approval" (III.E.1.a). No offline playback (III.E.1.b). No background playback (III.I.9). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Clients "must not mimic or replicate YouTube's core user experiences" unless they add significant independent value (III.I.1). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

**Storing metadata (the 30-day rule)**
- Non-Authorized Data (data fetched without user credentials, which covers all of learnything's video metadata) may be stored temporarily in limited amounts, "but not longer than 30 calendar days" (III.E.4.d). "After 30 calendar days, the API Client must either delete or refresh the stored data." (III.E.4.c). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Statistics retrieved as Non-Authorized Data must not be stored "for more than 30 days" (III.E.4.b). Stored data must be kept reasonably "consistent with the current data" (III.E.4.e). Clients must not "replace API Data with similar, independently calculated data" (III.E.4.h). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- When deletion is required, data must be deleted "as soon as possible and within 7 calendar days" (III.E.4.g). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- For Made For Kids videos, "API Clients must turn off tracking" (III.E.4.j). Child-directed clients must not use personalized ads (III.J.1.c). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

**Search results and mixing**
- "must not modify or replace the text, images, information, or other content of, the search results". Also "must not merge or intermix results from sources other than YouTube and present them as YouTube search results" (III.C.5). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Clients must "make clear to the viewer that YouTube is the source of the relevant content" and display YouTube attribution and brand features (III.F.2.a–c). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- "Do not aggregate API Data", except for channels under the same content owner (III.E.2.a). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

**Required ToS and privacy policy content**
- The site's terms must link to the YouTube ToS and state that "users are agreeing to be bound by the YouTube Terms of Service" (III.A.1).
- The privacy policy must "reference and link to the Google Privacy Policy" (III.A.2.c) and disclose cookies or similar technology (III.A.2.g).
- If Authorized Data is used, the policy must explain revocation via the Google security settings page (III.A.2.h).
— [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

**Quota (current 2026 version)**
- Default: "10,000 units per day combined for all other endpoints," plus separate daily buckets for `search.list` and `videos.insert`. `search.list`: "100 quota per day. Each call costs 1 quota." `videos.list`, `channels.list` and `playlistItems.list` cost 1 unit each. Every request costs at least 1 unit, including invalid ones, and each extra page costs again. — [YouTube Data API quota costs](https://developers.google.com/youtube/v3/determine_quota_cost)
- **Recent change:** On June 1, 2026 YouTube moved to granular quota buckets: "API calls to the `videos.insert` and `search.list` methods will be charged to their own respective quota buckets." The revision-history entry does not itself state the 100/day figure; that figure comes from the quota-cost page. On June 3, 2026 a new `videos.batchGetStats` method was added (1 unit, its own bucket, 10,000/day). On December 4, 2025, the upload cost dropped from about 1,600 to about 100 units. — [YouTube Data API revision history](https://developers.google.com/youtube/v3/revision_history)

**Getting more quota and the audit**
- "you can apply for a quota extension by completing an API Compliance Audit" (III.D.3). YouTube "reserves the right to survey, monitor, or audit" use (III.H). — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- The process:
  - Submit the "YouTube API Services - Audit and Quota Extension Form".
  - The audit checks compliance with the YouTube API Services Terms, the project's intended use case, and that use is "free from abuse".
  - No timeline is given; a team member "will contact you as soon as possible".
  - "We conduct periodic audits to ensure quality"; these use a separate Periodic Audit Form.
  — [Quota and Compliance Audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits)

### Inferences
- Under the old model, `search.list` cost 100 units (pre-2026 docs, from training knowledge), so 10,000 units gave about 100 searches a day. The new bucket keeps roughly the same 100 searches/day, but those searches no longer eat the 10,000 units used by `videos.list`. **Design implication:** use `search.list` sparingly, for example once per roadmap topic. Cache video IDs per topic and hydrate details with cheap `videos.list` calls (up to 50 IDs per call, 1 unit). At meaningful scale (thousands of roadmaps a day), a quota extension, and therefore an audit, will be needed early.
- The roadmap UI mixes YouTube videos with books, articles and courses. That is allowed as long as the YouTube items are not presented as "YouTube search results" and are clearly attributed. Having the LLM re-rank video candidates for a roadmap is not explicitly prohibited. However, III.C.5 bans modifying or intermixing *search results*, so the UI should present a "curated roadmap", not a "YouTube search". Flag for a lawyer or for audit preparation.
- Ads or sponsorships are permissible on roadmap pages, because the roadmap structure, LLM explanations and non-YouTube resources give "independent value". They are risky on a page that is just a wall of embedded videos.
- **Paywall conflict (key design issue):** III.F.3.a bars charging users to watch embedded content. A premium subscription that gates access to roadmaps containing embeds risks breaching this. A safer pattern (inference, not a rule) is freemium:
  - Embeds and the basic roadmap stay free.
  - Paid features are things like progress tracking, AI tutoring, syllabus parsing and exports.
  Lawyer and/or YouTube audit review needed.
- Video metadata in the database (titles, durations, view counts) needs a refresh-or-delete job on a cycle of 30 days or less.

### Gaps
- No clause found that lets video IDs or channel IDs be stored indefinitely. Whether a stored ID must also be refreshed every 30 days was not confirmed; treat it as subject to the 30-day rule until verified.
- The audit's typical turnaround time is not published.
- The last-updated date of the Developer Policies page was not shown; changes are logged in the ToS Revision History, which was not fetched.

## 2. Amazon Associates (US and Amazon.com.mx), plus Bookshop.org, Google Books and Open Library

### Takeaway
Amazon allows plain affiliate text links to books, but three conditions apply:
- The account is only reviewed once it makes 3 qualifying sales within 180 days.
- Prices, star ratings and reviews may only be shown through the Creators API, the successor to PA-API 5.0, which is now deprecated. The Creators API requires 10 qualifying sales in the last 30 days.
- A specific disclosure is mandatory.

Apps are allowed only as "Approved Mobile Applications", must be free, and must not use WebViews. Among the alternatives, Bookshop.org pays 10%. Google Books bars charging users for the app. Open Library is not meant as a commercial backend.

### Cited Findings
**Amazon (US): version and changes**
- The Program Policies were updated "April 14, 2026". — [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)
- The Operating Agreement was "Updated: October 15, 2025". — [Amazon Associates Operating Agreement](https://affiliate-program.amazon.com/help/operating/agreement)

**Getting accepted**
- The review starts after the applicant drives qualifying sales, at least 3 within the first 180 days. Personal orders don't count. Without them, "your application can be withdrawn". "We're unable to reinstate your account or Associates ID after it's been rejected." — [Amazon Application Review Process](https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM)

**Disclosure**
- Required: "As an Amazon Associate I earn from qualifying purchases." It must be stated "clearly and prominently" (Section 5), and breaching it is a material breach (Section 6). — [Amazon Associates Operating Agreement](https://affiliate-program.amazon.com/help/operating/agreement)

**Prices and ratings**
- §4(t): "You will not display or otherwise use any of our customer reviews or star ratings, in part or in whole, on your Site" unless obtained "through Creators API or PA API". Prices and availability likewise may only appear when served by Amazon or the APIs. A date/time stamp and disclaimer must sit next to prices ("Product prices and availability are accurate as of the date/time indicated and are subject to change."). — [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)
- PA-API 5 "has been deprecated", calls to it return HTTP 403, and the Creators API is "the supported successor". Amazon's official page gives no date. — [Amazon PA-API v5 deprecation notice](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation)
- **Conflict on the date (third-party sources only):** one source gives April 30, 2026 for deprecation and May 15, 2026 for endpoint retirement — [dev.to](https://dev.to/th3nate/amazon-pa-api-v5-is-shutting-down-april-30-2026-here-is-what-changes-at-the-auth-layer-22ek). A .NET client README gives April 30, 2026 — [GitHub Nager.AmazonCreatorsApi](https://github.com/nager/Nager.AmazonCreatorsApi). Old PA-API keys don't work on the Creators API — [Amazon migration guide](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/migrating-to-creatorsapi-from-paapi)
- Creators API eligibility: enrollment in that marketplace's Associates program and at least 10 qualifying sales in the past 30 days — [Creators API introduction](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction). Access is lost after a consecutive 30-day period with no qualified referring sales — [Creators API rates](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates)

**Apps, framing, email, paid search**
- No use in client-side software such as browser extensions or toolbars, "other than Approved Mobile Applications" (§5).
- "You will not frame an Amazon Site" (§4(n)).
- The Mobile Application Policy says apps "must not host or render Amazon web pages in WebViews" (e). Apps "must be free to download and all Amazon links must be accessible without paying for access" (b).
- Use in mobile apps needs prior written approval (IP License §2(d)).
- Sales through links in non-approved apps earn no commission (Commission Income Statement §2(h)).
— [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)
- The Operating Agreement lets Associates monetize an "online software application, or Alexa skill" using tagged links (Section 1). — [Amazon Associates Operating Agreement](https://affiliate-program.amazon.com/help/operating/agreement)
- Links in emails and SMS are allowed only if "solicited (i.e., opted into by the receiving customer)". Offline use, printed material and ebooks are prohibited. — [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)
- No bidding on Amazon or Kindle trademarks as keywords (§6(e)–(f)). Purchases via bought ads or links displayed on search engines are excluded from commission (Commission Income Statement §2(c)–(d)). No cloaking, and no link shorteners that hide that the link goes to Amazon (§4(v)–(w)). No intermediate redirect sites (§2(e)). — [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)

**Amazon.com.mx**
- The Mexican program help center covers tax regime and invoicing (CSF, facturación). — [Amazon Afiliados México help](https://afiliados.amazon.com.mx/help/node/topic/G2GLS43JW9RDLHLG)
- In 2026 Amazon México launched an influencer program with up to 10% commission via "Tu Tienda". — [Publimetro, Feb 22 2026](https://www.publimetro.com.mx/plus/2026/02/22/amazon-acerca-a-creadores-y-compradores-con-su-nuevo-programa-de-influencers/)

**Bookshop.org**
- Non-bookstore affiliates earn "10% commission of every book purchased in their name" — [Bookshop.org support](https://support.bookshop.org/en/support/solutions/articles/65000169802-what-is-the-difference-between-a-bookstore-and-non-bookstore-affiliate-). The formal terms (updated April 15, 2020, hosted on Awin) state "ten percent (10%) of Revenues" — [Awin Bookshop terms](https://ui.awin.com/merchant-profile-terms/92005)
- Attribution: last click. The window is 48 hours per the help center, or "2 Days" per Awin. — [Bookshop.org affiliate FAQ](https://support.bookshop.org/en/support/solutions/articles/65000191390-can-you-explain-bookshop-org-s-affiliate-program-); [Awin](https://ui.awin.com/merchant-profile/92005)
- Bookshop.org operates in the US and UK. It is not a Latin American option (inferred from its member pages: the ABA requirement and the UK booksellers association) — [Booksellers Association UK](https://booksellers.org.uk/Member-Services/Saving-Time-and-Money/BookshopDotOrg)

**Google Books API**
- "You may not charge users any fee for the use of your application" without a separate agreement or Google's written permission.
- Content must be removed if alleged to infringe, and rights-holder contact information must be provided.
- Last modified "April 25, 2012" (still the current page). It incorporates the Google APIs Terms of Service.
— [Google Books API Terms](https://developers.google.com/books/terms)

**Open Library API**
- No key is needed (use cases are registered via a form).
- Rate limit: 1 req/s by default, 3 req/s with an identifying User-Agent and contact.
- "do not use our APIs to bulk download metadata"; use the monthly dumps instead.
- The APIs are not meant as a backend for "high-traffic commercial infrastructure", and violations may get "aggressive rate limiting or blocking".
— [Open Library API docs](https://openlibrary.org/developers/api)

**Goodreads**
- "As of December 8th 2020, Goodreads no longer issues new developer keys for our public developer API and plans to retire the current version of these tools." — [Goodreads Developers discussion](https://www.goodreads.com/topic/show/21788520-api-deprecation)

### Inferences
- **At launch, learnything.ai can only show Amazon text links or basic links.** No prices, no stars, no review excerpts. Without the Creators API, which requires 10 sales in 30 days, those are prohibited. A site that has not yet hit 3 sales in 180 days also risks losing the Associates account entirely.
- **Book metadata (cover, title, author, description) should come from Google Books or Open Library, not Amazon.** Both carry conditions:
  - Google Books bars charging users for the app (another paywall conflict).
  - Open Library discourages commercial high-traffic use, so use its data dumps or cache aggressively.
  Cover images and descriptions have their own copyright; see section 4.
- **Paywall conflict, second instance:** Amazon apps must keep links accessible without payment, and Google Books bars app fees. Combined with YouTube III.F.3.a, this strongly suggests keeping resource links and embeds outside any paywall. Lawyer review needed.
- **Disclosure stacking:** a "Paid link" label next to each affiliate link (FTC), plus the Amazon sentence on the page (Amazon §5).
- **A native app wrapper** (Capacitor, WebView) with Amazon links needs Amazon's prior written approval and must not render Amazon pages in a WebView. Links should open in the external browser.

### Gaps
- Amazon.com.mx book commission rate and whether the 3-in-180 rule applies identically there: not confirmed from official pages.
- The Amazon US current commission rate for physical books and Kindle: not fetched in this session.
- Separate Associates IDs are needed per marketplace (US vs MX vs ES/DE for Europe). The rules for geo-redirecting users (OneLink) were not researched.
- The text of the Mobile Application Policy's approval process was not fetched.

## 3. Course affiliate programs: Udemy, Coursera, edX, Skillshare, Domestika, Platzi

### Takeaway
Most course platforms run their affiliate programs on Impact:
- Coursera: up to 45%, 30-day cookie.
- Udemy: 10% baseline, 7-day cookie.
- Skillshare: 20%, up to $34.
- Domestika: about 20–40%, figures conflict.
- edX: verified certificates and paid courses only.

Brand-keyword paid search is commonly banned. **Recent change:** Coursera completed its merger with Udemy on May 11, 2026, so those two programs may consolidate. No official information was found on Platzi.

### Cited Findings
- **Coursera:**
  - "Earn up to 45% commission on 4,000+ courses and Specializations"; the baseline is 15%–45% with performance bonuses.
  - Cookie: purchases "within 30 days of clicking a qualified link".
  - Runs on Impact; last click wins; subscriptions pay on the first month only.
  - **Internal conflict:** the page says "Degrees and Certificate purchases excluded", while its FAQ lists professional certificates as eligible.
  — [Coursera Affiliates](https://www.coursera.org/about/affiliates)
- **Udemy:** a "baseline commission is 10% of valid affiliate sales with an increase based on performance" — [Udemy partner support: What is the Commission](https://partnersupport.udemy.com/hc/en-us/articles/360049412813-What-is-the-Commission). The program runs on Impact — [udemy.com/affiliate](https://udemy.com/affiliate). The 7-day cookie and $10 minimum payout come from search snippets of Udemy's help center. An APAC listing shows 7% — [Involve Asia Udemy APAC](https://app.involve.asia/directory/udemy-affiliate-program)
- **Udemy restricted methods:** the official page returned HTTP 403. Per its search snippet, restricted methods include bidding on Udemy's trademark, on branded or trademarked terms and derivatives, and broad match on branded terms — [Udemy: Restricted Promotional Methods](https://partnersupport.udemy.com/hc/en-us/articles/360049414273-Are-There-any-Restricted-Promotional-Methods-for-Affiliates) (snippet only, verify)
- **Coursera–Udemy merger:**
  - Completed May 11, 2026; Udemy is now a wholly owned subsidiary of Coursera.
  - Coursera.org and Udemy.com content stays separate at closing; integration is long-term.
  — [Coursera 10-Q Q3 2026 (SEC)](https://www.sec.gov/Archives/edgar/data/0001651562/000165156226000072/cour-20260930.htm); [Coursera blog](https://blog.coursera.org/coursera-and-udemy-are-now-one-company-creating-the-worlds-most-comprehensive-skills-platform/); [Axios](https://axios.com/2026/05/11/coursera-udemy-ai-skills)
- **Skillshare:** "Earn 20% commission, up to $34, for every new customer"; 30-day sign-up window; tracked via Impact. — [Skillshare Affiliates](https://www.skillshare.com/en/affiliates)
- **edX:**
  - Commission only for "valid purchases of verified certificates and pay only courses".
  - Tracked via impact.com.
  - "Promoting Masters and/or Boot Camp content is not allowed in our affiliate program."
  — [edX affiliate program](https://edx.org/affiliate-program)
- **Domestika:** managed by Acceleration Partners, at 40% for new customers and 20% for returning ones, with a 30-day cookie — [Acceleration Partners: Domestika](https://www.accelerationpartners.com/affiliate-programs/domestika/). **Conflict:** LinkClicky lists "$2 per account created" plus 20–40% via Impact — [LinkClicky](https://linkclicky.com/affiliate-program/domestika/). Domestika's own page shows only a sign-up form — [Domestika affiliates](https://domestika.org/affiliates)

### Inferences
- For a roadmap product, Coursera (30-day cookie, high rate) and Skillshare/Domestika (subscription-style payouts) fit better than Udemy's 7-day cookie.
- With Coursera and Udemy now one company, terms may change. Monitor both Impact listings.
- **Ranking risk:** if roadmaps systematically prefer higher-commission courses, that is a form of paid ranking and triggers the disclosure duties in section 6.
- learnything is a "comparison"-like site. Impact advertisers often set rules for coupon or comparison sites individually in each program's contract terms, so review each contract inside Impact before joining.

### Gaps
- Platzi affiliate program: nothing found. Contact Platzi directly.
- Official Coursera and Udemy terms on paid search and comparison or coupon sites: Coursera's page says nothing on this, and Udemy's page was blocked.
- Whether these programs accept publishers in Mexico, and how payouts work there: not researched.
- The Udemy cookie length and payout minimum are from search snippets, not a fetched page.

## 4. Showing third-party articles: titles, snippets, ratings, reviews, scraping, robots.txt

### Takeaway
Linking to an article with its title and a short, original summary written by learnything or the LLM is the lowest-risk pattern. Copying snippets, ratings or reviews scraped from other sites carries several risks:
- Copyright, plus EU database rights (lawyer needed).
- The site's terms of service.
- Platform-specific bans. For Amazon reviews and stars, the ban is an explicit contractual one.

Goodreads has issued no new API keys since 2020.

### Cited Findings
- Amazon contractually bans showing its "customer reviews or star ratings, in part or in whole" outside the APIs (§4(t)). — [Amazon Associates Program Policies](https://affiliate-program.amazon.com/help/operating/policies)
- YouTube bars replacing API data with "similar, independently calculated data" (III.E.4.h). For example, you cannot compute your own view metric and present it in place of YouTube's. — [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- Goodreads stopped issuing API keys on December 8, 2020. — [Goodreads Developers](https://www.goodreads.com/topic/show/21788520-api-deprecation)
- *Meta v. Bright Data* (N.D. Cal., Jan. 23, 2024): Meta's terms "do not apply to and prohibit Bright Data's scraping of publicly available data while logged off". This is a district-court ruling only; Meta later dropped the case, so there is no appellate precedent. — [TechCrunch](https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued); [Farella Braun + Martel](https://www.fbm.com/technology/publications/major-decision-affects-law-of-scraping-and-online-data-collection-meta-platforms-v-bright-data/)
- EU consumer law: "Stating that reviews of a product are submitted by consumers who have actually used or purchased the product... without taking reasonable and proportionate steps to check that they originate from such consumers" is blacklisted (UCPD Annex I point 23b, added by Directive 2019/2161). — [Directive (EU) 2019/2161](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L2161)
- The US Copyright Office's Circular 33, "Works Not Protected by Copyright", covers words, short phrases and titles. The PDF text could not be extracted in this session, so verify the exact wording. — [Circular 33](https://www.copyright.gov/circs/circ33.pdf)

### Inferences
- **Safe pattern:**
  - Show the title, source domain and author.
  - Add a summary written by learnything (LLM-generated from the article, not copied).
  - Link out.
  - Do not reproduce body text, images or paywalled content.
  Lower risk still:
  - Respect robots.txt and noai/AI-crawler opt-outs when fetching articles to summarize.
  - Fetch on demand rather than building a mirror.
- **Ratings and reviews:**
  - Show only learnything's own users' ratings, with verification steps (UCPD 23b), or ratings provided through an official API whose terms allow display.
  - Do not scrape ratings from Coursera, Udemy, Amazon or Goodreads. Logged-in scraping, and any scraping by an affiliate who has accepted those sites' terms, is the risky case under the Meta v. Bright Data reasoning: Associates are bound by Amazon's terms.
- Letting an LLM summarize copyrighted articles at length can create derivative-work and fair-use questions, which have no clear US answer for AI outputs. Keep summaries short. This is an inference; lawyer needed.

### Gaps
- No primary-source text was fetched for US fair use (17 U.S.C. §107), the EU sui generis database right (Directive 96/9/EC), EU DSM Art. 15 press publishers' right (which covers snippets of news), or Mexican LFDA quotation rights (Art. 148). All are "lawyer needed".
- No authoritative source was found on the legal force of robots.txt. In the US it is generally seen as a convention, not law (unverified here). EU TDM opt-outs under DSM Art. 4 were not fetched.

## 5. User-uploaded syllabi and photos of class material: copyright, takedown, privacy, minors

### Takeaway
User uploads make learnything a hosting provider. To keep safe-harbor protection it needs:
- In the US: a registered DMCA agent and expeditious takedown.
- In the EU: a DSA Art. 16 notice-and-action mechanism.
- In Mexico: the LFDA 2020 notice-and-takedown regime, whose constitutionality is partly unresolved.

It also needs privacy compliance under GDPR, Mexico's new LFPDPPP (DOF March 20, 2025, with the INAI abolished) and the amended COPPA Rule (full compliance from April 22, 2026), plus age limits (GDPR Art. 8: 16 by default, 13 at minimum).

### Cited Findings
**US: DMCA**
- Providers that let users store material must designate an agent with the Copyright Office online and publish the agent's contact details on their website. "Upon receipt of a complaint takedown notice, a service provider must respond expeditiously to remove, or disable access to, the material". Failing to do so "may lose its safe harbor protection". — [US Copyright Office DMCA Designated Agent Directory](https://www.copyright.gov/dmca-directory/)

**EU: DSA**
- Art. 16(1): hosting providers must have mechanisms "to allow any individual or entity to notify them of the presence on their service of specific items of information" they consider illegal. — [Regulation (EU) 2022/2065 (DSA)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065)

**Mexico: LFDA**
- The 2020 reform created notice-and-takedown in LFDA Arts. 114 Bis–114 Octies; Art. 114 Octies is the ISP safe harbor. — [DOF decree reforming the LFDA](https://www.gob.mx/cms/uploads/attachment/file/561641/DECRETO_reforman_adicionan_Ley_Federal_Derecho_Autor.pdf); [Gobierno de México explainer](https://www.gob.mx/cms/uploads/attachment/file/598313/Lo_ba_sico_sobre_las_medidas_tecnolo_gicas_de_proteccio_n_y_el_aviso_y_retirada.pdf)
- The SCJN reviewed it in Acciones de Inconstitucionalidad 217/2020 and 249/2020. The May 2024 draft proposed invalidating parts of 114 Octies, while the May 30, 2024 session minutes indicate the court did not share invalidity on some fractions. The final per-paragraph outcome is unresolved in these sources. — [SCJN session minutes, 30 May 2024](https://scjn.gob.mx/sites/default/files/actas-sesiones-publicas/documento/2024-06-19/53%20-%2030%20de%20mayo%20de%202024.pdf); [SCJN transcript, 30 May 2024](https://www.scjn.gob.mx/sites/default/files/versiones-taquigraficas/documento/2024-05-30/30%20de%20mayo%20de%202024%20-%20Versi%C3%B3n%20definitiva.pdf)

**Mexico: LFPDPPP 2025**
- A new law (not a reform), published in the DOF on March 20, 2025 and in force the next day.
- The INAI's private-sector data-protection powers moved to the Secretaría Anticorrupción y Buen Gobierno.
- Art. 15 no longer expressly lists transfers among the minimum privacy-notice contents.
— [Cámara de Diputados – LFPDPPP text](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf); [IDC Online](https://idconline.mx/corporativo/2025/03/31/ajustes-en-el-aviso-de-privacidad-con-la-ley-de-proteccion-de-datos); [Hogan Lovells](https://www.hoganlovells.com/es/publications/mexicos-new-federal-data-protection-law-what-it-means-for-companies)
- Other points:
  - Tacit consent is the general rule.
  - Sensitive data requires express, written consent (signature, e-signature or an authentication mechanism).
  - A new purpose requires new consent (Art. 11).
  - Per IAPP, the new law does not include a specific regime for minors' data.
  - Chambers reports rumors of a further new law in 2026.
  — [Usercentrics](https://usercentrics.com/es/knowledge-hub/lfpdppp-mexico/); [IAPP](https://iapp.org/news/a/entendiendo-la-ley-federal-de-protecci-n-de-datos-personales-en-posesi-n-de-los-particulares-en-mexico); [Chambers 2026](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/mexico/trends-and-developments)

**EU: GDPR minors**
- GDPR Art. 8(1): for information-society services offered directly to a child on the basis of consent, processing "shall be lawful where the child is at least 16 years old". Below that age, it needs parental consent or authorization. Member States may lower the age, but "not below 13 years". Art. 8(2) requires reasonable efforts to verify parental consent. — [GDPR Art. 8](https://gdpr-info.eu/art-8-gdpr/)

**US: COPPA**
- The amended COPPA Rule was published April 22, 2025 (90 FR 16918) and took effect June 23, 2025. Operators had until April 22, 2026 to comply, except §312.11(d)(1), (d)(4) and (g). — [Federal Register, COPPA Rule](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule); [Finnegan](https://www.finnegan.com/en/insights/articles/coppas-amended-rule-is-now-in-full-effect-what-operators-need-to-know.html)

**EU: DSA minors**
- DSA Art. 28: online platforms accessible to minors must ensure "a high level of privacy, safety, and security of minors". They "shall not present advertisements on their interface based on profiling" when reasonably certain the user is a minor. — [DSA](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065)

### Inferences
- **Copyright of uploads:**
  - A syllabus or course outline may be copyrighted by the professor or institution.
  - Photos of slides, handouts or textbook pages almost certainly contain copyrighted material.
  - Lowest-risk processing is to extract topics, use them only to build *that user's* private roadmap, not publish or share the uploaded file, and delete the original after processing (or after a short retention period).
  Keeping uploads private sharply reduces exposure. Hosting them publicly, as in a "shared syllabus library", would bring notice-and-takedown fully into play.
- **Compliance checklist for uploads:**
  - DMCA agent registration.
  - A takedown and counter-notice form.
  - A repeat-infringer policy in the ToS (a 512 condition from training knowledge; verify).
  - DSA Art. 16 notice form.
  - An LFDA aviso-y-retirada procedure.
  - A ToS clause in which the user warrants they have the right to upload.
- **Photos of class material may contain personal data** (names of students or professors, faces, handwriting, grades). They need:
  - A privacy notice (aviso de privacidad) under LFPDPPP.
  - A lawful basis under GDPR.
  - Data minimization: strip or avoid storing images.
  - Disclosure that images are sent to an LLM provider (a processor or transfer).
- **Age gating:**
  - The simplest compliant posture is 13+ globally plus parental consent flows where required: under 16 in some EU states, under 13 under COPPA if any child-directed element exists.
  - Alternatively, 16+ for the EU and 13+ elsewhere.
  - A product for high-school "class material" will attract minors, so "not directed to children" must be credible, or COPPA applies.
  - No profiling-based ads to minors (DSA Art. 28).
- **DSA classification:** whether private, non-public uploads make learnything an "online platform" (which disseminates to the public) or merely a hosting service changes which DSA articles apply. Lawyer needed.

### Gaps
- The final SCJN ruling on LFDA 114 Octies is unresolved. Lawyer needed (Mexico).
- The LFPDPPP articles on international transfers (Art. 36 exceptions) and any minors provisions were not read in the primary text.
- The details of GDPR Art. 3(2) territorial scope and Art. 27 (EU representative for non-EU controllers) were not fetched. A Mexican company offering services to EU users likely needs to assess both. Lawyer needed.
- The DMCA agent registration fee and renewal period are not shown on the fetched page.
- US state laws (CCPA/CPRA, state age-appropriate-design or age-verification laws) were not researched.
- Brazil's LGPD and other Latin American privacy laws were not researched.

## 6. Sponsored placement and paid ranking ("platforms pay us to show their courses more")

### Takeaway
Paid placement is legal in the US, EU and Mexico only if clearly disclosed.
- **US:** the FTC Endorsement Guides (revised 2023) require clear and conspicuous disclosure close to the recommendation, and treat payment that affects placement or prominence as potentially deceptive.
- **EU (applies to any size of trader):**
  - UCPD Annex I point 11a blacklists search results that do not clearly disclose paid ads or payment for higher ranking.
  - Art. 7(4a) makes the main ranking parameters "material".
  - DSA Art. 26 (ad labeling) and Art. 27 (recommender transparency) apply to online platforms, but micro and small enterprises are exempt (Art. 19).

### Cited Findings
**US: FTC**
- The FTC Endorsement Guides were "revised in 2023", with a new definition of "clearly and conspicuously". — [FTC: Endorsement Guides – What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- Affiliate disclosure guidance:
  - Sample wording: "I get commissions for purchases made through links in this post."
  - "'Paid link' right next to an affiliate link should be an adequate disclosure."
  - "'Commissionable link' is probably not a clear disclosure."
  - "affiliate link" alone may not be understood.
  - "The closer the disclosure is to your recommendation, the better."
  — [FTC FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- On payment affecting placement: the FTC warns about payment affecting "the placement or prominence of those reviews". A display-ad purchase that "positively impacts the editorial content of the review" could make it deceptive. Manufacturers linking to sellers need no disclosure only if they don't give "any benefits or preferences to the ones that pay affiliate fees". — [FTC FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- Historic FTC staff position on search engines: paid placement should be clearly and conspicuously disclosed, because consumers "otherwise might believe that the sites placed higher up in the list were independently chosen." — [FTC Commercial Alert response letter](https://www.ftc.gov/sites/default/files/documents/closing_letters/commercial-alert-response-letter/commercialalertletter.pdf)

**EU: UCPD as amended by Directive 2019/2161 (the Omnibus Directive)**
- Annex I point 11a: "Providing search results in response to a consumer's online search query without clearly disclosing any paid advertisement or payment specifically for achieving higher ranking of products within the search results." — [Directive (EU) 2019/2161](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L2161)
- Art. 7(4a): information "on the main parameters determining the ranking of products presented to the consumer as a result of the search query and the relative importance of those parameters" is material. "Ranking" is defined as "the relative prominence given to products, as presented, organised or communicated by the trader... irrespective of the technological means used". — [Directive (EU) 2019/2161](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L2161)
- The Dutch ACM says that if ranking information is missing or unclear it is a misleading practice. Its guidance calls failing to disclose that "a business has paid for a higher position in the ranking" a misleading practice. — [ACM: Rules regarding ranking of search results](https://acm.nl/en/publications/information-for-companies/acm-guideline/guidelines-protection-online-consumer/rules-regarding-ranking-search-results)

**EU: DSA**
- Art. 26(1): online platforms must show, for each ad, "that the information is an advertisement, including through prominent markings", "the natural or legal person on whose behalf the advertisement is presented", "the natural or legal person who paid for the advertisement" and "meaningful information... about the main parameters" used to target it.
- Art. 27(1): platforms "shall set out in their terms and conditions, in plain and intelligible language, the main parameters" of recommender systems.
- Art. 19(1): this section "shall not apply to providers of online platforms that qualify as micro or small enterprises".
— [DSA](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065)

### Inferences
- **For a startup, the binding EU duty is the UCPD, not the DSA.** DSA Arts. 26–27 are excused for micro and small enterprises (Art. 19). UCPD 11a and 7(4a) apply to any trader, and AI-generated roadmaps are plausibly "search results in response to a consumer's online search query" plus a "ranking" under that broad, technology-neutral definition. Lawyer needed to confirm.
- **Required design:**
  1. Label any sponsored or paid-boosted resource as "Patrocinado / Sponsored / Anuncio" visibly on the item itself.
  2. Publish a plain-language page explaining the main ranking parameters (relevance to the goal, level, format, ratings, language, and whether commissions or sponsorship influence order).
  3. If affiliate commission influences which course is recommended, disclose that too, not only the existence of affiliate links.
  4. Put "Paid link" or "Enlace de afiliado: ganamos comisión" next to affiliate links (FTC).
- The cleanest approach, both legally and for trust: rank organically, never let commission affect the LLM's choice, and show sponsored slots as separate, labeled cards.

### Gaps
- Mexican rules on paid ranking or advertising disclosure (Ley Federal de Protección al Consumidor, PROFECO guidance and NOM codes) were not researched. Lawyer needed (Mexico).
- The 2024 FTC Rule on Consumer Reviews and Testimonials (16 CFR Part 465) was not fetched; it is relevant if learnything shows reviews.
- The EU Digital Fairness Act proposal status in late 2026 was not researched.
- The P2B Regulation (EU) 2019/1150 ranking transparency toward business users (course platforms) was not researched.

## 7. Using LLM output for users: OpenAI usage policies on education and minors

### Takeaway
The OpenAI Usage Policies in force since November 20, 2026 (previous version October 29, 2025):
- Prohibit facilitating "academic dishonesty".
- Prohibit automating high-stakes decisions in education without human review.
- Restrict emotion inference in educational settings.
- Require extra protection for minors, including no age-inappropriate content.

The minimum user age lives in OpenAI's Terms of Use, which were not fetched.

### Cited Findings
- "Effective: November 20, 2026". The changelog shows the previous version dated 2025-10-29. — [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)
- "academic dishonesty" is listed as a prohibited use under "Empower people". The same section bars uses that "interfere with their ability to get an education". — [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)
- Prohibited: "automation of high-stakes actions in sensitive areas without human review", with education listed as a sensitive area. Emotion inference is restricted in "educational settings" except for medical or safety reasons. — [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)
- Minors: "OpenAI tools must not be used to endanger anyone under 18". The prohibited list includes "exposing minors to age-inappropriate content, such as graphic self-harm, sexual, or violent content", "promoting unhealthy dieting or exercise behavior to minors", and "shaming or otherwise stigmatizing the body type or appearance of minors". — [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)
- The policy has no API-specific obligations for minors. OpenAI gives developers "practical moderation tools and guidance". Users may not be told, directly or by implication, that the AI holds professional credentials. — [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)

### Inferences
- **Roadmaps and tutoring are aligned with the policy. "Do my homework" features are not.** A syllabus-upload feature should produce study plans and explanations, not completed assignments or exam answers. Add guardrails and ToS language accordingly.
- **Don't let the LLM make consequential educational decisions automatically** (for example, certifying competency or placing users into programs) without human review.
- **If minors use the product:** apply moderation (the OpenAI Moderation API or equivalent) to inputs and outputs, and keep content age-appropriate.
- **If a different LLM provider is used** (Anthropic, Google), equivalent usage policies apply. Those were not researched here.

### Gaps
- OpenAI's minimum age (Terms of Use) and any parental-consent requirements for API apps serving 13–17-year-olds were not fetched.
- OpenAI's data retention for API inputs (relevant to uploaded photos of class material) and zero-data-retention options were not researched.
- Whether to disclose to users that content is AI-generated: OpenAI's policy has no general requirement. The EU AI Act Art. 50 transparency obligations (applying from August 2026) were not fetched. Lawyer needed.
