# Research: how to compare bathroom remodel quotes (accessed 2026-12-08)

Topic slug: compare-bathroom-remodel-quotes. Intent: trust. Hub: pricing (/bathroom-remodel-cost-seattle).
Target query: "how to compare bathroom remodel quotes". Variants: "bathroom remodel estimate", "what should a bathroom remodel quote include", "bathroom remodel quote breakdown".
Calls used: 7 WebSearch, 6 WebFetch (one of them failed: app.leg.wa.gov certificate error; the same statute was read on lawfilesext.leg.wa.gov). Two DOR PDFs came back as binary and were read locally with pypdf.

## Cannibalization check
- sales-tax-remodeling-washington targets "sales tax on remodeling washington" (how-to). This post covers the tax line only as one row of a quote checklist and adds the January 1, 2027 King County rate change; it links there for the full tax rules. No shared primary query, no two shared question headings.
- /bathroom-remodel-cost-seattle has a short "How to read a quote" block (six one-line questions) that already links to /blog/compare-bathroom-remodel-quotes/ with the anchor "How to compare bathroom remodel quotes line by line". This post is the deeper page that block points to.
- Permit posts (seattle-bathroom-permit, bathroom-permits-seattle-renton-bellevue): this post only says the quote must name permits and who applies, then links out.

## SERP picture
Primary query "how to compare bathroom remodel quotes" (search, 2026-12-08):
- modernize.com "Evaluating contractors' bathroom remodel quotes": marketplace / lead aggregator
- consumeraffairs.com "How to choose a bathroom remodeling contractor": aggregator
- greatbuildz.com "How to evaluate an estimate for remodeling bathrooms": marketplace (contractor matching)
- checkbook.org "How much do prices vary for remodeling work": reputable consumer nonprofit (Boston and Chicago editions; not Washington)
- trustedpros.ca "Best ways to gather quotes": directory (Canada)
- homeadvisor.com city pages: marketplace
Variant "what should a bathroom remodel quote include allowances": jlconline.com "Full Disclosure" (trade magazine), houzz.com discussion (forum), atp.nebraska.gov standard quote form (official, Nebraska assistive tech program, not relevant to WA), simplywise.com (app blog), clearestimates.com (estimating software), tilequarter.pages.dev (spam/lead site), estimaterocket.com (software).
Variant "bathroom remodel quote breakdown red flags Seattle estimate": angi.com Seattle cost pages (aggregator), thisoldhouse.com near-me pages (directory), modernize.com (marketplace), latestcost.com and a risingsunartscentre.org page (spam/PR), craigslist ad, cloudfront-hosted contractor blog (unknown).
No official Washington page and no local Seattle contractor page ranks for the primary query.

## Questions
From headings and FAQs seen: how many quotes to get; what should be itemized; what is an allowance; is the lowest bid a red flag; what red flags to watch; when a quote becomes a contract; how to verify a license; what payment schedule is normal.
Topic variants: bathroom remodel estimate; what should a bathroom remodel quote include; bathroom remodel quote breakdown.

## Claim coverage
Floor (on at least half of the content pages): get several written, itemized quotes; give each contractor the same scope; compare line items as well as totals; allowances can make a quote look cheaper; very low bids deserve questions; verify the license.
Gaps none of them cover: Washington's own rules. No page mentions the RCW 18.27.114 disclosure statement and its $1,000 threshold, the DOR rule that "tax included" does not satisfy itemizing, the job-address tax rate, the King County rate increase on January 1, 2027 (Seattle 10.55% to 10.66%), L&I's advice to tie payments to finished phases, or L&I's lien release step before the final payment.

## Sources table
| claim | source | URL | accessed | supporting words (12 or fewer) | status |
| :- | :- | :- | :- | :- | :- |
| A contract should list price incl. sales tax, specific work, permit fees, payment terms and completion date, warranties, change order process | L&I, Hire Smart Step-by-Step | https://www.lni.wa.gov/licensing-permits/contractors/hiring-a-contractor/hire-smart-step-by-step | 2026-12-08 | "Warranties and processes for change orders." | official |
| Registration number appears on the written bid | same | same | 2026-12-08 | "on your written bid" | official |
| Get bids in writing | same | same | 2026-12-08 | "get your bids in writing." | official |
| Reasonable down payment, then pay as phases are completed, not by date | same | same | 2026-12-08 | "pay your contractor only when specific phases of a project are completed" | official |
| Warning signs: cash only, large deposits, entire cost up front | same | same | 2026-12-08 | "require large deposits or the entire cost up-front." | official |
| Verify tool shows bond, liability insurance, outstanding infractions | same | same | 2026-12-08 | "bonded, have liability insurance, and no outstanding infractions." | official |
| Ask for lien releases from major subcontractors and suppliers before final payment | same | same | 2026-12-08 | "request a completed lien release from all major subcontractors" | official |
| Disclosure statement required before work on residential jobs (4 or fewer units) of $1,000 or more | RCW 18.27.114 | https://lawfilesext.leg.wa.gov/law/RCW/RCW%20%2018%20%20TITLE/RCW%20%2018%20.%2027%20%20CHAPTER/RCW%20%2018%20.%2027%20.114.htm | 2026-12-08 | subsection (1), bid or contract price of $1,000 or more | official |
| Form: bond might not be sufficient to cover a claim | same | same | 2026-12-08 | "MIGHT NOT BE SUFFICIENT TO COVER A CLAIM" | official |
| Form: your property may be liened; customer may request lien release documents; customer may withhold retainage | same | same | 2026-12-08 | "YOUR PROPERTY MAY BE LIENED" | official |
| Contractor cannot bring a lien claim without proving the disclosure was provided | same, subsection (4) | same | 2026-12-08 | lien claim requires "alleging and proving" the disclosure was provided | official |
| Contractor collects sales tax on gross contract price; invoices separately state tax | DOR, Custom construction | https://dor.wa.gov/education/industry-guides/construction/custom-construction | 2026-12-08 | "Billing invoices must separately state the sales tax." | official |
| Quoted price presumed to exclude tax unless itemized; "tax included" not sufficient | same | same | 2026-12-08 | "The words 'tax included' is not sufficient" | official |
| Construction is sourced to where it takes place; Seattle example | same | same | 2026-12-08 | "sourced to the location where the construction takes place." | official |
| Seattle combined rate .1055, effective October 1 to December 31, 2026 | DOR, Quarter 4 2026 Local Sales and Use Tax Rates flyer | https://dor.wa.gov/sites/default/files/2026-08/Q426_LSU-flyer-by-county.pdf | 2026-12-08 | "King Seattle 1726 .0405 .0650 .1055" | official |
| King County increase of .0011 from January 1, 2027; Seattle new total .1066 | DOR, Local sales tax change: King County Children and Family Services and Transportation Benefit District (Q1 2027 notice) | https://dor.wa.gov/sites/default/files/2026-11/Q127_King_County_CFS_TBD.pdf | 2026-12-08 | "Seattle 1726 .0416 .0650 .1066" | official |
| DOR address lookup tool | DOR notice names dor.wa.gov/TaxRateLookup, which 301-redirects to the webgis tool | https://webgis.dor.wa.gov/taxratelookup/SalesTax.aspx | 2026-12-08 | "use our Tax Rate Lookup Tool" | official |
| TrueSquare registration active, general contractor, through 2027-11-12 | L&I verify page (facts file, Company section) | https://secure.lni.wa.gov/verify/Detail.aspx?UBI=606001506&LIC=TRUESRL759QK&SAW= | 2026-12-08 (facts file; page answered 200 today) | facts file line | official |

Arithmetic shown in the article (not a quote): $20,000 x 10.55% = $2,110; $20,000 x 10.66% = $2,132.

Not used:
- Which rate applies to progress bills on a contract signed before January 1, 2027 (RCW 82.14.055 and an old 2010 WSR rule surfaced in search; not fetched, not current). The article only tells the reader to ask in writing.
- "At least three bids" (L&I worksheet F625-111-000, seen only in a search summary, not fetched).
- Checkbook's price spread example, GreatBuildz "$15,000 or below" rule, Angi labor percentages: third-party, not Washington-specific or unverified.
- L&I bond amounts: our own bond is ⬜ FILL in the facts file, so no bond figure appears.

## This article adds
This article adds a line-by-line quote checklist built from Washington's own rules, which none of the ranking pages (all national aggregators and marketplaces) cover: L&I's minimum contract list and its phase-based payment advice, the RCW 18.27.114 disclosure statement for residential jobs of $1,000 or more (with the lien and retainage warnings on the form), the DOR rule that "tax included" does not meet the itemizing requirement, and a verified rate change that makes two honest Seattle quotes differ: 10.55% through December 31, 2026 and 10.66% from January 1, 2027 (DOR Q1 2027 change notice). It also adds the owner's process facts (itemized written price within 5 hours, two reasons a price can change, milestone payment schedule) and the approved $16,000 to $28,500 range for a full remodel inside the existing walls.

## Owner facts (content/business-facts.md)
- Company: "Washington L&I contractor registration: TRUESRL759QK (general contractor); verify link: https://secure.lni.wa.gov/verify/Detail.aspx?UBI=606001506&LIC=TRUESRL759QK&SAW="
- Company: "Registration status: active, general contractor, through 2027-11-12 (L&I verify page, checked 2026-12-08)"
- Company: "Serhii is the general contractor and the client's single point of contact; he measures every project himself and writes every price"
- License, bond, insurance: "Disclosure statement: we provide the Washington contractor disclosure statement (RCW 18.27.114) before work on residential projects of $1,000 or more."
- Published price ranges: "Full bathroom remodel: $16,000–$28,500, excludes Washington sales tax, approved on 2026-10-23 ... Scope: a full remodel inside the existing walls. Smaller bathrooms fall at the lower end; larger or more complex projects may exceed the range; final price after the free in-home visit."
- Published price ranges: "Sales tax rule (always stated): Washington retail sales tax is added as a separate line at the rate of the project address"
- Process, Estimate: "free in-home visit; Serhii measures every project himself and writes every price; an itemized written price within 5 hours after the visit; written scope of work; no decision needed at the visit; no obligation."
- Process, Price rule: "the price only changes if the client chooses an upgrade or hidden damage is found; the client sees the change in writing and approves it before additional work begins. The rest of the price stays the same."
- Process, Payment schedule: "a deposit when the contract is signed, the next payment after the rough-in inspection passes, the final payment after the walk-through together. Percentages are not published."
- Process, Change orders: "we stop, send photos and a written price for the fix; nothing moves forward without the client's written OK; the rest of the price stays the same."
- Process, Permits: "when a project includes plumbing or electrical work, it is done with permits and we handle the paperwork."
- Process, Warranty: "1-year written workmanship warranty on our work and installation, plus the manufacturer warranties on fixtures and materials. Not covered: normal wear, misuse, materials supplied by the client, work by others."

Not used: "No allowances to fill in later" appears on the generated site pages but not in business-facts.md, so the article does not claim it.

## Images
| slot | what must be visible | why there | orientation | photo id | real/generated | candidates | tokens |
| :- | :- | :- | :- | :- | :- | :- | :- |
| hero | a finished bathroom vanity and tile | sets the subject: the finished room a quote pays for | 3:2 slot (photo is portrait 900x1200) | b14 | real, clientConsent true | 0 | 0 |
| body (allowances section) | tile and a vanity, the two items most often written as allowances | the paragraph explains how a tile or vanity choice changes the price | 4:3 slot (photo is portrait, used size="half") | b16 | real, clientConsent true | 0 | 0 |

Hero alt comes from photos.json altDefault ("Vanity with vessel sink and large-format tile"); this run may not edit photos.json, so the hero alt does not carry the target query.

## Correction after the critic (2026-12-08)
L&I Hire Smart lists, for all contracts at a minimum: price including sales tax, payment terms and completion date; permit fees if applicable; the specific work; a list of materials, major suppliers and subcontractors; warranties and the change order process. The first draft dropped the materials/suppliers/subcontractors item and the completion date row and implied an order; both fixed in the article (Schedule row added, Materials row extended, FAQ 1 extended).

Note (orchestrator, 2026-12-08): photos.json `usedIn` for b14 and b16 was updated by the orchestrator after drafting (allowed: content/** is in scope).

## Critic verdicts (2026-12-08)
Pass 1 FAIL → required edits applied by the orchestrator. Pass 2: PASS.
