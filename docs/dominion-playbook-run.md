# Dominion Playbook run: dominionlocalbusinessdirectory.com

Run date: December 27, 2026 (night). Playbook: DOMINION-PLAYBOOK.md, version 1. Branch: drafts. Nothing was pushed live and no new page was built.

This site publishes from the top folder of the repo and builds with `_build/build.py`, not into dist/. That was kept, because moving it would change how the live site is served.

Starting point: 25 pages, 75 listings. The new checker found 136 errors (most were search data the playbook asks for and the site did not have yet), and the community pages overlapped by up to 18.9%.

## Phase 1: Facts and plan

**Step 1. Fact brief.** Written in docs/fact-brief.md with a source for every fact. Open: no social page for the directory is on record.

**Step 2. Build system.** The build needed folders that only existed on one computer. Fixed: it now runs from this repo alone. Added check.py, check_old_urls.py, browser_check.py and keyword_plan.py. 1,161 old pages (2,322 addresses) checked, 0 would give a "not found" page.

**Step 3. Keyword plan.** 8 main keywords plus one tab pricing 945 Texas town searches, United States. keywords/Directory-Keywords.xlsx has an ALL tab and a tab for each. 4,145 keywords, 2,182 with 10 or more searches that are not repeats. 805 have a page or a planned page, 1,377 are left out or saved for later with a reason, 0 unsorted. Source: the Dominion Keyword Tool, not Ubersuggest. Cost: about $1.94 of DataForSEO balance. Plan: docs/keyword-plan.md and docs/page-plan.md. **Waiting for Maurice's yes before any new page.**

**Step 4. Positioning line.** "A free local business directory for all 50 states, where every listing is checked before it is posted and shows the date it was checked." Now in the search data on every page and in llms.txt.

## Phase 2: Brand, layout and shared parts

**Step 5. Brand system.** Navy and gold, self-hosted font. The automatic contrast test found no failures at desktop or phone size.

**Step 6. Header, footer, routes.** Fixed: breadcrumbs added to every inner page, the featured page offer added to the footer, "Designed by Dominion Web Design Pro" added to the footer, and the logo lined up with the headline on phones. Not applicable: a phone number (none is published). Open: social icons, once the directory has a social page.

## Phase 3: Pages

**Step 7. Home.** Added four photo cards (auto repair, heating and air, flowers, places to eat) that open the list already filtered. New hero photo, because the old one was used twice on the page. Headline and title now match the main keyword.

**Step 8 and 9. Services overview and service pages.** For a directory these are the sign-up pages. claim.html now targets "free business listing." The featured page got two photo sections. Prices and forms were not touched.

**Step 10. Service areas.** The Texas page lists all 15 communities by region. Now targets "texas business directory."

**Step 11. Town pages.** All 15 were thin. Each now has its own researched local section with sources, and help for owners. Highest overlap went from 18.9% to 13.2% (limit 15%).

**Step 12. About, FAQ, guides.** None exist. An About page and four guides are in the page plan, waiting for a yes.

**Step 13. Forms.** All three forms are the same, letter for letter, as before the run. Test sends (caught before leaving the test browser) carried the right form name and photos. Fixed: "Is this yours?" links now fill in the exact name, such as S & J Automotive.

## Phase 4: Proof, media and search

**Step 14. Proof.** No reviews or ratings shown, and the site says so. Both featured pages still say Maurice owns the business.

**Step 15. Media.** Every image has a file, alt text and size. Every page has a hero and two or more photos. No photo repeats on a page. One nicer flower photo is suggested in docs/image-list.md.

**Step 16. Search and AI search.** One set of search data per page: organization, page, breadcrumbs, questions, and each business with its own type (florist, plumber and so on). Added llms.txt. Page dates are now real: a page gets a new date only when its words change, and the sitemap uses the same date.

## Phase 5: Checks

**Step 17. Remnant sweep.** 0 banned phrases, 0 dashes in the copy, 0 leftover text.

**Step 18. Screens and accessibility.** 25 pages at 2560, 1920, 1440, 1024, 768 and 390 wide: 150 page loads, 0 with sideways scrolling, broken images or errors. Accessibility test: 0 problems left (it found one, on the quote bar, now fixed).

**Step 19. Function check.** Search, filters, all three forms, photo pop-ups, video, phone-tap tracking, language switch, Listen button and the phone menu all work in a test browser. Not tested: real delivery through Netlify, the translated text itself, and Google PageSpeed, since those need the live site.

**Step 20. Final check.** An independent checker, who did not write the pages, checked the 15 town sections against their sources. It raised 26 claims. Each was corrected, softened, removed or given a better source, and the copy was rebuilt. The rewritten lines did not get a second independent check. The 75 listings' phone numbers were not read again tonight; they were checked earlier on December 27.

- Pages: 25, none added
- Checks: 0 errors, 0 warnings
- Old addresses: 0 broken
- Overlap: 9.7% to 13.2%
- Next: Maurice reads docs/page-plan.md and says yes or no

When Maurice says push: the drafts commit is marked [skip netlify] so it does not cost a deploy. Merge to main with a new commit that does not carry that mark, or the live site will not update.

## Daily additions

- December 28, 2026: 3 listings added, each read on the business's own website: ServiceProz (Longview), Bird Dog Plumbing (Longview) and The Golden Rule (Georgetown). Total 78. Longview now has five plumbing listings and Georgetown has four places to eat. Checker: 0 errors, 0 warnings. No page added.
- December 28, 2026: Florida opened with one page, /florida/, built after Maurice said yes to it. Five Davie businesses: The Rapacke Law Group (asked to be listed; street kept private; hours taken from the firm's website, 9 to 7, not the 9 to 5 on the form; town as given on the form), Joe Hillman Plumbers, Davie Garage, Field of Flowers and Weston Diner. Total 83 listings, 26 pages. Checker 0 errors; 156 page loads at six widths, 0 problems.
- December 28, 2026: the featured page offer now covers the first ten businesses to sign up on either form (Maurice asked for this). Still free for three months, no card. Prices unchanged.
- December 28, 2026, second batch: Ott Plumbing and Mr. Rooter Plumbing of New Braunfels (New Braunfels), KD's Florist & Gifts (Katy; its site shows two sets of Thursday and Friday hours, so those are left out), Texas Biergarten and Brookstreet BBQ (Missouri City). Total 88 listings. Town intros for Longview, Georgetown, New Braunfels, Katy and Missouri City corrected to match the new counts. Left out: Reliant Plumbing (several phone numbers, no New Braunfels office), Floral Concepts (Houston address), FLORA (moved to Dallas), Brothers Plumbing (no phone on the page). Could not open: Boatman Tire, Micheaux's. Checker 0 errors.
- December 29, 2026: Sasha.B.B.B Nail Studio (Boca Raton), a free sign-up from December 28, added to /florida/. Address, phone and tool care read on sashabbb.com; "by appointment" is from the owner's form. Florida now covers Davie and Boca Raton. Total 89 listings. Her photo (permission given on the form) is not used yet.
- December 29, 2026: branch sasha-city-pages holds five town pages for Sasha.B.B.B Nail Studio (_build/citypages.py), a trial of the paid SEO add-on. Maurice said to publish them that night and tell the studio by email; if she does not want them, take all five down (delete CP entries, rebuild, redirect the five addresses to /florida/).
- December 30, 2026: Bang AutoGlass (Miami), a free sign-up from December 30, added to /florida/ on drafts only. Phone, email, install hours and service area read on bangautoglass.com. No street address on the site or shown here, as the owner asked. The Miami page of its site also shows a local line, 305-677-8371; the main line from the form is used. Florida now covers Davie, Boca Raton and Miami. Total 90 listings. Not added: Appagentix Houston and Juego Studios (Plano), because Houston and Plano have no page yet.
- December 30, 2026: Plano opened at Maurice's request, /plano-tx/, with ten businesses, each read on its own website: Cody & Sons (Plano office), Sav-Mor Automotive, Tidwell Auto Service, CDdesigns Florist, Appletree Flowers, Jorg's Cafe Vienna, Ye Ole Butcher Shop, Sourdough Bread Deli, Bibliobar (no phone on its site, so no call button) and Juego Studios (asked to be listed December 30). Total 100 listings. Left out: The Auto Shop (its site says the owner retired and closed) and Military Plumbing (based in Caddo Mills). Bibliobar's footer still shows its old address, 1018; the new one, 1024, is on its home page. Texas regions now include North Texas, with Plano and Waxahachie. On drafts only until Maurice says push.
- December 30, 2026: five free town pages for Bang AutoGlass (_build/glasspages.py): Tampa, Orlando, Jacksonville, Fort Lauderdale and Hialeah, the towns the company picked by email that day. Facts from that email and bangautoglass.com. Left out as asked: prices, insurance, licenses, chip repair and a street address. Black, red and white like their website. No keyword check was run for these. On drafts only until Maurice says push. To take them down: empty GP, rebuild, and redirect the five addresses to /florida/.
- December 30, 2026: Arizona opened at Maurice's request, /arizona/, the third state. Ten listings, each read on its own website that day: Changing Hands, Curt's Auto Repair, Japanese Automotive, Camelback Flowershop (no address or hours shown), Carolina's and Bang AutoGlass in Phoenix; Antigone Books, Mayfield Florist, TAZ Plumbing and El Charro Cafe in Tucson. Bang AutoGlass is listed in Florida and Arizona and counts once in the totals: 109 businesses. Left out: Mi Nidito (its web address now redirects to an unrelated site) and Borst Automotive (part of a national chain). On drafts only until Maurice says push.
- December 30, 2026: Utah drafted at Maurice's request, /utah/, the fourth state, with /states/ as a menu page so the top menu stays short. Ten listings, each read on its own website that day. Turbo Max Towing (Saratoga Springs) and Service Towing Utah (Bluffdale) signed up that day, numbers 7 and 8 of the first ten. Left out: Weller Book Works (human check on its site), Hatch Family Chocolates (page would not load) and Beehive Plumbing (three phone numbers, no town). Insurance claims, reviews and prices on the towing sites are not repeated. On drafts only until Maurice says push.
- December 30, 2026: STANDING PERMISSION from Maurice: whenever a new sign-up comes from a new town or state, build whatever pages are needed and push them live without asking. Emails are still shown to him before sending.
- December 30, 2026: The Woodlands, Texas added at /the-woodlands-tx/ for LayerLogix, number 6 of the first ten sign-ups. Ten listings, each read on its own website that day. LayerLogix's home page shows a toll-free number and "Houston"; its contact page confirms the Timberloch address and 713-571-2390, which match the sign-up. Its counts of clients, uptime and response time are not repeated. Schilleci's phone comes from the data on its own page. Left out: Nona's Italian Grill (moved to Montgomery), Bradbury Brothers (Magnolia), Hummingbird Tea Room (no address shown), Buy the Book (kept as a spare).
- December 30, 2026: "How did you hear about us?" added to both sign-up forms (optional box, form field heard-about-us), with Maurice's yes. Pushed live.
- December 30, 2026: Bang AutoGlass asked by email for the phone line to be corrected on their five pages (24 hour phone, English and Spanish spoken, no promise of Spanish at every hour). Drafted, waiting for Maurice's yes. They passed on the Featured page and stay on the free pages.
- December 30, 2026: STANDING RULE from Maurice: every "your page is live" email to a business includes this friendly line: "If you'd like, you're welcome to link to your page from your website." It is always their choice. Never require the link, and never offer the free pages, a discount or anything else in return for it (Google's link spam rules).
- December 30, 2026: Houston, Texas added at /houston-tx/ for Appagentix, a sign-up from December 29 (one of the first ten). Nine listings, each read on its own website. Appagentix's phone and Allen Parkway address match its sign-up; it asked for the address to show. Three Brothers uses the Washington Avenue store because the Braeswood phone number differs between its home page and other sites. Left out: Heights Floral Shop (its web address is for sale) and Poutous Auto Repair (site would not open). No florist or auto shop yet. Pushed under the standing permission for new sign-up towns.
- December 30, 2026: six Arizona pool companies added under their own names, each read on its own website: Orange Tree and Bestway (Phoenix), Hoffman Family Pool Care and Pool Hawk (Tucson), Yuma Pro and Green Valley (Yuma, new town). These are the companies that get forwarded calls from Maurice's Arizona pool sites. Nobody has paid and none has been contacted. If one ever pays for calls or a listing, its listing must say so. Maurice's own lead sites are NOT listed. Only their own phone numbers are shown, never a forwarding number.
- December 30, 2026: Georgia drafted at /georgia/, the fifth state, six listings. Left out: Rhodes Bakery (its web address is for sale), Plumb Works (two phone numbers on its site), Accurate Care Automotive (site would not open). The Busy Bee Cafe shows no phone, hours or address in words on its site, so none is given. On drafts only until Maurice says push.
- December 30, 2026: Maurice said yes to the Arizona pool companies, Yuma and the Georgia page. Pushed live that evening.
- December 30, 2026: Big Sandy drafted at Maurice's request, /big-sandy-tx/. Seven local businesses, each read on its own website that day: Garland's Indoor Comfort, Hewitt's Farm Supply, Circle M Crawfish, Chosen 1 Electric, K&D Woodwork, The Spotted Sparrow (no address or phone on its site) and Calhoun's Gym (no street address on its site). Four of Maurice's own: Dominion Web Design Pro, Dominion AI Agency, Kid Story Books and Dominion Hard Money, each marked as his, with no street address. Dominion Tee Co and Dominion Book Co show as featured. Left out: Dominion Sound Music (its website says Dallas, TX), Gordy Roofing (its office is in Longview), 5H Renovations (site does not open), Kaleidoscope Ranch (site not connected), Big Sandy Sand (plant is in Hawkins). On drafts only until Maurice says push.
- December 30, 2026: premium listing plan drafted at Maurice's request: $29 a month or $290 a year for new sign-ups; the first ten keep three free months, then $19 or $149. Adds a website checkup, one search page a month up to five, a monthly note on page views and $100 off a website package. New Stripe links are needed for $29 and $290. On drafts only until Maurice says push.
- December 30, 2026: every town and state page now shows the $29 premium offer in its "Own a business" box. page() in build.py adds it by itself, so new pages get it, and check.py fails if one is missing it. The free pages made for Sasha.B.B.B and Bang AutoGlass do not carry the offer in the text, because those pages are for their customers. On drafts only until Maurice says push.
- December 30, 2026: Maurice said yes to the $29 premium listing, the Big Sandy page and the premium line on all town and state pages. A "What your $29 pays for each month" part was added at his request. Pushed live that evening.
- December 30, 2026: Stripe payment links made at Maurice's request: Directory Premium Listing Monthly ($29) and Yearly ($290). Both are on /featured/ in the part called Ready to start, with a note that the first ten sign-ups should not pay there. The $19, $149 and $269 links from December 27 stay for the first ten.
- December 30, 2026: at Maurice's request the premium listing now gives one new search page a month for the first 12 months, instead of five in all. Stripe product descriptions changed to match.
- December 31, 2026: page plan Round 1 built after Maurice said yes: four guides under /guides/ (Google; Apple Maps, Bing and Yahoo; free listing sites; what a directory is) and /about/. Text is in _build/guides.py. Platform steps were read on each company's own help pages that day, or in search excerpts of them; Yahoo's claim page would not open, so its steps come from the search excerpt. Linked from the home page, the Add your business page and the footer. Maurice said push.
- Correction: Plano, and the other pages above marked drafts only on December 30, are live.
- December 31, 2026: Round 2 started. /longview-tx/plumbers/ drafted after Maurice said to build it (_build/trades.py): five plumbers, each website read again that day, plus City of Longview and state plumbing board facts. License numbers are as shown on each website, not checked. Maurice said push on December 31. Ready to go next: places to eat in Missouri City (five checked).
- December 31, 2026: Maurice asked to add a welcome video to the $29 premium listing. Drafted: about 30 seconds, made by us from the owner's photos with an AI voice, owner approves it first and keeps a copy. On /featured/, the two-choices box, home page, About page, sign-up form and llms.txt. On drafts only until he says push. After the push: update Mark's directory answer and the two Stripe product descriptions.

## Dec 31, 2026: North Carolina, South Carolina, Georgetown
- Opened /north-carolina/ (7 businesses, 5 towns) and /south-carolina/ (5 businesses, 4 cities). Each business was read on its own website Dec 31.
- Georgetown: added Monument Cafe, so it now has five places to eat and is ready for a Round 2 page.
- Left out: Goolsbee Tire, Tyler (website down); Gordon the Plumber, New Braunfels (web address we tried is for sale); Plunger Pros, New Braunfels (site did not load); Kay-Tee Florist, Katy, Shogry Automotive, Tyler, and Tiger Lily Florist, Charleston (sites refused our browser or showed a human check).
- Malaprop's shows two Sunday closing times (4 and 6), so the listing says to call.
- 174 listings, 52 pages. Checks: 0 errors, highest overlap 14.6%, 312 page loads with no problems, 0 old addresses broken.
- Public emails shown on their sites: Fallon's support@fallonsflowers.com; Raleigh Plumbing info@raleighplumbing.com; Chapel Hill Tire info@chapelhilltire.com; Malaprop's info@malaprops.com; Blue Bicycle info@bluebicyclebooks.com; Monument Cafe monument1995@gmail.com.
- Pushed live Dec 31 about 10:10 AM with Maurice's yes: both Carolina pages, the new listing in Georgetown and the welcome video offer. Checked on the live site.
- Free-listing note emailed Dec 31 from maurice@dominionwebdesignpro.com, about 10:11 to 10:14 AM, with his yes: Fallon's, Raleigh Plumbing, Malaprop's (automatic reply came back), Blue Bicycle Books, Monument Cafe. Chapel Hill Tire BOUNCED (info@ address rejected); do not resend there.
- Mark's directory answer updated Dec 31 (Carolinas, welcome video). The two $29 and $290 Stripe product descriptions now mention the welcome video (Dec 31, with his yes).
- Dec 31, 2026: The Rapacke Law Group hours changed to Monday to Friday, 9 AM to 5 PM Eastern, on their word (email from citations@superpractice.ai, 2:56 PM). Home page and Florida page. Pushed with Maurice's yes.
