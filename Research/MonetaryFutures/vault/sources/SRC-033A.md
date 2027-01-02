# SRC-033A: The Desk browse list as filled by a browsing Claude chat, passes 2 and 3, 20 rows, read back on 31 Dec 2026

- From request: REQ-033
- Received: 2026-12-31T14:05:39Z UTC (the owner said the list was filled: "check the desk monetary list"). Read with the Claude Docs connector, Sheet revision 20, tab "Browse list", cells A1:M40
- Link: https://claude.ai/artifact/RbbJ9XQtpWB4H4RxRHN2KF (the Desk browse list, a Sheet. Private to the owner)
- sha256 (first 16) of rows 3 and 20 to 40 as returned (JSON object keyed by row number, keys sorted, no spaces, UTF-8): 4831a99580d44aff
- Stored word for word. Each row below is one Sheet row. Each line is one cell, labelled with its column header. Line breaks inside a cell are kept. Links are kept as the Sheet holds them. "(empty)" marks an empty cell. Columns A, B, D, E, F and M were written by the Desk (REQ-028, REQ-032). Columns G to L and the Status in column C were filled by the browsing chat, which read the pages in the owner's browser between about 06:35 and 06:48 Malaysia time (UTC+8) on 31 December 2026, and read BLK-047 again at about 22:02 the same day.
- Rows 4 to 18 (pass 1) are not repeated here. They were checked cell by cell, columns A to L, against SRC-030A on 31 December 2026 and are unchanged. Rows 19 and 24 are blank.
- The chat's own sums (for example CoreWeave's 10,572 and Strategy's 6,948 coins sold) are its work, not the Desk's. The Desk checks them before it uses them.

---

## Row 20: BLK-030

**ID:** BLK-030

**Priority:** 1. By 31 Jan 2027

**Status:** Not public

**What to read:** Second try. The IEA's quarterly table is for subscribers only (pass 1, row 4). Look instead for a news report (for example Reuters, Bloomberg, Argus, S&P Global or a national news agency) or a free IEA page, chart or presentation that quotes the December 2026 report's figure for the first quarter of 2027: world supply minus world demand, or the implied stock change, in million barrels a day. Copy the sentence and its date. Do not open paid pages or try to get around the paywall.

**Start page:** [iea.org: Oil Market Report, December 2026](https://www.iea.org/reports/oil-market-report-december-2026)

**Needed for:** Scoring prediction P20-20: supply above demand in Q1 2027 counts as Yes. Void if the figure is not found by 31 January 2027 (decision D-20-03).

**Figures:** No free figure for the first quarter of 2027 found. Free figures from the December 2026 report (published 11 December 2026): world surplus for 2027 as a whole about 2.5 million barrels a day (down from 3.8 million barrels a day in the November report). 2027 supply forecast 106.9 million barrels a day. 2027 demand growth 2.18 million barrels a day.

**Quote:**

    Reuters (via BNN Bloomberg, 11 Dec 2026): "Global supply will exceed demand by 2.5 million barrels per day in 2027, the IEA said in a monthly report, versus a surplus of 3.8 million bpd previously expected."
    IEA, as quoted by OilPrice.com: "While the market looks set to be in surplus for both 4Q26 and 2027, significant risks remain, and we have adopted a more cautious outlook for supply."

**Page address:** https://www.iea.org/reports/oil-market-report-december-2026 and https://www.bnnbloomberg.ca/markets/oil/2026/12/11/world-oil-market-to-see-smaller-surplus-in-2027-iea-says/ and https://oilprice.com/Latest-Energy-News/World-News/IEA-Tempers-Forecast-of-2027-Oil-Glut-as-Supply-Dips.html

**Page date:** 2026-12-11

**Read at:** 31 Dec 2026, about 06:35 to 06:37 Malaysia time (UTC+8)

**Notes:** The free IEA page shows only the title, the date and a Subscribe button. I read three news pages (Reuters via BNN Bloomberg, OilPrice.com, TradeLuma). None gives a figure for Q1 2027 alone, only the full year 2027 and the words "surplus for both 4Q26 and 2027". A Reuters story titled "significant surplus in first quarter" turned out to be from 21 January 2026, about Q1 2026, so it does not count. Older IEA reports become free PDFs later (the January 2026 one is free now), so the December 2026 PDF may open for free in some months. Claude Code must rule whether the full year wording is enough for P20-20.

**Tried before:** Desk machine: tried once (24 Dec 2026), 403. Browsing chat: tried once (25 Dec 2026, row 4), the table is for subscribers only. This row was not worked yet.


## Row 21: BLK-026

**ID:** BLK-026

**Priority:** 2. Upgrade

**Status:** Done

**What to read:** Second try. On 25 December 2026 loc.gov was down (errors 525 and 503), so try again. The New-York Tribune of 4 December 1921 on the Library of Congress site. Find the article on Henry Ford's idea of an energy currency (money backed by energy). Copy the headline, the page number and the paragraphs that describe the idea.

**Start page:** [loc.gov: New-York Tribune, 4 Dec 1921](https://chroniclingamerica.loc.gov/lccn/sn83030214/1921-12-04/ed-1/seq-1/)

**Needed for:** Round 34 energy money card (Q9, R34C-06).

**Figures:** Headline (page 1): "Ford Would Replace Gold With Energy Currency and Stop Wars". Subheads: "Declares if Government Will Give Him Muscle Shoals Plant He Can Demonstrate Success of Plan to Substitute Natural Wealth as Basis of World's Money". Starts on page 1 (image 1 of 90), continues on image 6 of 90 under "Ford Would Replace Gold With Energy (Continued from page 1)". Sums in the article: $30,000,000 to finish the dam, a river "capable of furnishing a million horsepower", the dollar as about one twentieth of an ounce of gold.

**Quote:**

    Page 1: "Henry Ford, by building the world's greatest power plant here on the Tennessee River, expects to eliminate gold as the basis of world wealth and substitute for it something different, the units of power."
    Page 1: "We shall demonstrate to the world two things, first, the practicability, second, the desirability of displacing gold as the basis of currency and substituting in its place the world's imperishable natural wealth."
    Continued page: "Under the currency system the standard would be a certain amount of energy exerted for one hour that would be equal to one dollar."
    Continued page: "Mr. Ford says the United States should issue currency to the amount of $30,000,000, and thereby pay for the dam" and "he proposes to back up the Muscle Shoals currency by an entirely new unit of value."

**Page address:** https://www.loc.gov/resource/sn83030214/1921-12-04/ed-1/?sp=1 (page 1) and https://www.loc.gov/resource/sn83030214/1921-12-04/ed-1/?sp=6 (continued). Text read from the Library of Congress OCR files of those pages.

**Page date:** New-York Tribune, Sunday 4 December 1921. Dateline FLORENCE, Ala.

**Read at:** 31 Dec 2026, about 06:35 to 06:38 Malaysia time (UTC+8)

**Notes:** The quotes come from the page's machine read text (OCR), which has typos, so I fixed only obvious letter errors (for example "Pord" to Ford). The OCR shows the dateline as "Dec. 8", which must be a misread of Dec. 3 since the paper is dated 4 December. The printed page number of the continued page is unreadable in the OCR ("pags Ik"), so I give the image number. A Cloudflare "verify you are human" page showed first and cleared by itself after a few seconds, without any click. Note for neutral wording: Mr. Ford's quotes in this article blame "international bankers" for war. If the Desk quotes him, it should present this as his claim, not as fact.

**Tried before:** Desk machine: tried once (24 Dec 2026), a check page (403). Browsing chat: tried twice and the owner once (25 Dec 2026, row 14), the site was down. This row was not worked yet.


## Row 22: BLK-031

**ID:** BLK-031

**Priority:** 2. Upgrade

**Status:** Done

**What to read:** The IMF External Sector Report 2026 (published around July 2026, it assesses 2025). Find China's page or table. Copy the current account gap and the real exchange rate (REER) gap for 2025, with their ranges and midpoints, and the sentence that gives the overall assessment.

**Start page:** [imf.org: External Sector Report](https://www.imf.org/en/Publications/ESR)

**Needed for:** Round 32 currency card (Q7, R32-9): the IMF's own estimate for 2025, next to the analysts' 21%.

**Figures:** China, 2025 data (Table 2.6. China: Economy Assessment): current account 3.8 percent of GDP. Cyclically adjusted CA 3.6. EBA norm 0.6. EBA gap 3.0. Staff adjustment 0.0. Staff CA gap 3.0 percent of GDP (range 2.4 to 3.6, midpoint 3.0). REER gap: staff range minus 17.3 to minus 25.3 percent, midpoint minus 21.3 percent (elasticity 0.14). EBA REER index model 0.5 percent, EBA REER level model minus 2.7 percent. NIIP 20.7 percent of GDP. Reserves about US$3.7 trillion at end 2025, about 100 percent of the IMF ARA metric adjusted for capital controls.

**Quote:**

    Overall: "The external position in 2025 was stronger than the level implied by medium-term fundamentals and desirable policies."
    CA: "Based on the EBA CA model, the CA gap ranges from 2.4 to 3.6 percent of GDP with a midpoint of 3.0 percent of GDP."
    REER: "Consistent with the staff CA gap, staff assess the REER gap to be in the range of -17.3 to -25.3 percent with a midpoint of -21.3 percent (with an estimated elasticity of 0.14 applied)."

**Page address:** https://www.imf.org/-/media/files/publications/esr/2026/english/ch2.pdf (Chapter 2, PDF page 9, printed page 63), from https://www.imf.org/en/publications/esr/issues/2026/07/30/external-sector-report-2026

**Page date:** 30 July 2026 (2026 External Sector Report: Amid Rising Imbalances, the Case for Rebalancing)

**Read at:** 31 Dec 2026, about 06:38 to 06:39 Malaysia time (UTC+8)

**Notes:** The page also says the REER depreciated 3.2 percent in the first seven months of 2025, rose 4.8 percent from July 2025 to March 2026, and in March 2026 was still 11.8 percent weaker than its 2021 level. The staff REER midpoint of minus 21.3 percent sits close to the analysts' 21 percent the Desk card cites. The PDF opened in the browser without any sign-in. The full report is at .../esr/2026/english/text.pdf.

**Tried before:** Not tried yet by any route. imf.org refused the Desk machine on other files (BLK-013, BLK-025).


## Row 23: BLK-009

**ID:** BLK-009

**Priority:** 3. After 20 Jan 2027

**Status:** Not out yet

**What to read:** After about 20 January 2027, open China customs data for December 2026. Copy crude oil imports (HS 2709) from Malaysia for December 2026, in tonnes, from the query site or the customs release by country. Leave this row until then.

**Start page:** [stats.customs.gov.cn](http://stats.customs.gov.cn/) and [english.customs.gov.cn](http://english.customs.gov.cn/)

**Needed for:** Scoring prediction P27-01: less than 0.50 million tonnes counts as Yes.

**Figures:** (empty)

**Quote:** (empty)

**Page address:** (empty)

**Page date:** (empty)

**Read at:** (empty)

**Notes:** (empty)

**Tried before:** Desk machine: refused in Round 27 (403, 405, 412 or 503). Browsing chat: not tried yet, it waits for its date.


## Row 25: BLK-047

**ID:** BLK-047

**Priority:** 1. Scoring baseline

**Status:** Done

**What to read:** Strategy's purchases page. Copy the newest entry dated on or before 31 December 2026: the total bitcoin held and its date. If an entry dated 31 December 2026 shows later, that one counts, so say in Notes when you read it. Also copy every sale in 2026 that the page lists, with its date and number of coins.

**Start page:** [strategy.com: purchases](https://www.strategy.com/purchases)

**Needed for:** Prediction P35-20: the count at the end of 2026 is the baseline it is scored against.

**Figures:**

    Newest entry: 12/21/2026, total bitcoin held 855,000 (row 132, bought 1,500 that week). No entry dated after 12/21/2026 when read.
    Sales in 2026 (shown as negative numbers): 6/1/2026 (32), 6/30/2026 (1,363), 7/6/2026 (2,225), 8/3/2026 (1,638), 8/10/2026 (1,690). Total sold in 2026: 6,948 coins.
    End of 2025 entry: 12/31/2025, 672,500 held.

**Quote:** Ledger row: "132 12/21/2026 1,500 $45,551 $68 855,000". Footnote: "With respect to the totals row, all BTC sold and corresponding figures for the average acquisition price of such BTC and the total cost of such acquisitions, have been removed."

**Page address:** https://www.strategy.com/purchases (redirects to https://www.strategy.com/ledger)

**Page date:** Securities data last updated 12/29/2026 04:00 PM ET. Bitcoin data last updated 12/30/2026 09:25 AM ET.

**Read at:** 31 Dec 2026, about 06:39 Malaysia time (UTC+8)

**Notes:**

    Strategy usually reports each Monday, so an entry dated 28 or 31 December 2026 may still appear. Check again in early January before scoring P35-20. The totals line reads 855,000 BTC with an average price of $75,340 and a cost of $64,416 million.
    Rechecked 31 Dec 2026, about 22:02 Malaysia time (page's bitcoin data updated 12/31/2026 09:00 AM ET): newest entry is still 12/21/2026, 855,000 BTC. No entry for 28 December.

**Tried before:** Desk machine: tried once (30 Dec 2026), 403. Browsing chat: not tried yet.


## Row 26: BLK-046

**ID:** BLK-046

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** Daily closing prices for three listed shares: MSTR (Strategy), BIZD (a fund of business development companies) and CRWV (CoreWeave). For each, copy the close on the newest day and on 30 December 2026, and the highest and lowest close of the last 52 weeks. If the page offers the daily price file without a sign-in, say so in Notes.

**Start page:** [stooq.com: MSTR](https://stooq.com/q/?s=mstr.us), [stooq.com: BIZD](https://stooq.com/q/?s=bizd.us) and [stooq.com: CRWV](https://stooq.com/q/?s=crwv.us)

**Needed for:** Round 35 tripwires for lines FL-07, FL-01 and FL-06: share prices read as pressure signs.

**Figures:**

    MSTR (Strategy): close 62.4200 on 2026-12-30 (newest day). Day high/low 65.4600 / 61.7390. 52 week high/low 197.0000 / 51.6500. 52 week change -93.1900 (-59.89%). YTD -58.92%.
    BIZD (VanEck BDC Income ETF): close 11.6800 on 2026-12-30. 52 week high/low 12.9662 / 10.8928. 52 week change -0.8396 (-6.71%). YTD -6.84%.
    CRWV (CoreWeave): close 53.8200 on 2026-12-30. 52 week high/low 138.2500 / 37.4000. 52 week change -20.0800 (-27.17%). YTD -24.84%.

**Quote:** Stooq quote boxes, each: "Last", "Date 2026-12-30 22:00:00", "52W High/Low".

**Page address:** https://stooq.com/q/?s=mstr.us and https://stooq.com/q/?s=bizd.us and https://stooq.com/q/?s=crwv.us

**Page date:** Quotes dated 2026-12-30 22:00 (Stooq time, CET)

**Read at:** 31 Dec 2026, about 06:39 to 06:41 Malaysia time (UTC+8)

**Notes:** The newest day is 30 December 2026, so newest close and 30 December close are the same. Stooq's 52 week high and low may be intraday prices, not closing prices: the page does not say. The daily price file (CSV) does NOT download without a sign-in: the download link answered "Access denied". To get true 52 week closing highs and lows, someone would need to page through the daily history table by hand.

**Tried before:** Desk machine: tried once (30 Dec 2026), 3 files, each cut off (connection reset). Browsing chat: not tried yet.


## Row 27: BLK-048

**ID:** BLK-048

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** Trepp's own report on delinquent loans in commercial mortgage bonds (CMBS) for November 2026, and for December 2026 if it is out (usually in the first days of the next month). Copy the overall rate and the office rate, with the month. In Quote, copy the sentence that gives the office rate.

**Start page:** [trepp.com: TreppTalk research](https://www.trepp.com/trepptalk) and [connectcre.com: November story](https://www.connectcre.com/stories/cmbs-delinquencies-ease-downward-in-november-as-resolutions-predominate/)

**Needed for:** Round 35 commercial property line (FL-05) and prediction P35-14: is the November office rate 11.87 percent on Trepp's own page?

**Figures:**

    Trepp CMBS delinquency, November 2026: overall 7.73% (down 14 bps). Office 11.87% (down 46 bps). Industrial 1.07%. Multifamily 8.25%. Retail 7.39%. Lodging 5.94%. Overall peak this cycle so far 8.02% in September 2026.
    December 2026: not out yet.

**Quote:** "Office CMBS delinquency fell 46 bps to 11.87% as cures outweighed new delinquencies, and industrial fell three bps to 1.07%."

**Page address:** https://www.connectcre.com/stories/cmbs-delinquencies-ease-downward-in-november-as-resolutions-predominate/

**Page date:** 2 December 2026 (by Paul Bubny, Connect CRE)

**Read at:** 31 Dec 2026, about 06:40 Malaysia time (UTC+8)

**Notes:** Second-hand: this is the trade story citing Trepp, not Trepp's own page. A "verify you are human" page showed first and cleared by itself after a few seconds, with no click. Trepp's own TreppTalk front page did not list the November delinquency report, and my one guessed topic address gave 404. So P35-14's 11.87% matches the trade story but is still not confirmed on Trepp's own site. The December report should come out in the first days of January 2027.

**Tried before:** Desk machine: tried once (30 Dec 2026), the trade story answered 403. Trepp's own page: not tried yet. Browsing chat: not tried yet.


## Row 28: BLK-049

**ID:** BLK-049

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** The SEC's page on Treasury clearing. Copy the compliance dates for eligible cash Treasury trades and for eligible repo, and the date of any newer change to them. In Quote, copy the sentence with the repo date.

**Start page:** [sec.gov: Treasury clearing implementation](https://www.sec.gov/securities-topics/treasury-clearing-implementation)

**Needed for:** Round 35 Treasury plumbing line (FL-02): is repo clearing still due on 30 June 2027, a quarter end?

**Figures:** Compliance dates: eligible cash market transactions 31 December 2026. Eligible repo transactions 30 June 2027. No newer change to these dates shown on the page.

**Quote:** "The Commission has extended the original compliance dates for these rules by one year to Dec. 31, 2026, for eligible cash market transactions and June 30, 2027, for eligible repo market transactions."

**Page address:** https://www.sec.gov/featured-topics/treasury-clearing-implementation (the start page redirects here)

**Page date:** Last Reviewed or Updated: Dec. 2, 2026

**Read at:** 31 Dec 2026, about 06:40 Malaysia time (UTC+8)

**Notes:** So yes, repo clearing is still due on 30 June 2027, a quarter end. Recent approvals listed: CMESC cross-margin standards (approved 27 Nov 2026) and FICC trade submission requirement (approved 25 Nov 2026). Commissioner Uyeda leads the work. I did not open any EDGAR filing pages.

**Tried before:** Desk machine: tried once (30 Dec 2026), 403. Browsing chat: not tried yet.


## Row 29: BLK-050

**ID:** BLK-050

**Priority:** 2. Round 35 upgrade

**Status:** Not out yet

**What to read:** The final results of the fourth quarter 2026 tender offer at OCIC, OTIC and ASIF. For each fund, copy the shares or dollars asked, the amount bought back and the share of each request paid. Use the fund's own repurchase page or its press release (OTIC is on the same Blue Owl site, and for ASIF search for Ares Strategic Income Fund tender offer results). Do not open the SEC's filing pages unless the owner says so.

**Start page:** [blueowl.com: OCIC repurchase offers](https://www.blueowl.com/repurchase-offers-ocic)

**Needed for:** Round 35 private credit line (FL-01) and prediction P35-02: how much of each request the largest funds paid.

**Figures:** No results yet. OCIC 4Q 2026 repurchase offer: status OPEN, started 12/2/2026, expires 12/31/2026 at 7:00 PM ET, payment expected 1/29/2027, price TBD. OTIC 4Q 2026 offer: the same dates and status OPEN.

**Quote:** OCIC page: "Repurchase Offer calendar 4Q 2026 Status OPEN ... Commencement date 12/2/2026 Expiration date (7:00PM ET) 12/31/2026 Anticipated payment date 1/29/2027 Repurchase price TBD"

**Page address:** https://www.blueowl.com/repurchase-offers-ocic and https://www.blueowl.com/repurchase-offers-otic

**Page date:** Offer calendar for 4Q 2026 (no date printed on the page)

**Read at:** 31 Dec 2026, about 06:41 Malaysia time (UTC+8)

**Notes:** The fourth quarter offers close on 31 December 2026 (US time), so the final results cannot exist yet. Expect them in early to mid January 2027. I did not check ASIF (Ares) this time. I did not open the SEC's filing pages.

**Tried before:** Desk machine: not tried (the filing service asks automated tools for contact details). Numbers so far come from news. Browsing chat: not tried yet.


## Row 30: BLK-051

**ID:** BLK-051

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** CoreWeave's quarterly report (form 10-Q) for the quarter ended 30 September 2026, from the company's own investor relations pages. Find the debt note. Copy each facility's name, amount outstanding, interest rate and maturity, and the table of payments due by year (2027 and 2028). In Quote, copy the table's title and its 2027 row.

**Start page:** [coreweave.com](https://www.coreweave.com/) (open its investor relations pages)

**Needed for:** Round 35 AI build-out line (FL-06) and prediction P35-17: how much CoreWeave must repay in 2027, from its own report.

**Figures:**

    Note 10, Debt, at 30 September 2026 (US$ millions; maturity; effective rate):
    Recourse: DDTL 1.0 1,139 (Mar 2028, 15%). DDTL 2.0 2,796 (Aug 2030, 11%). DDTL 2.1 2,494 (Mar 2031, 9%). DDTL 3.0 2,323 (Aug 2030, 9%). DDTL 5.0 2,749 (Nov 2031, 9%). DDTL 5.5 1,555 (Sep 2031, 11%). 2030 Senior Notes 2,000 (Jun 2030, 10%). 2031 9.00% Senior Notes 1,750 (Feb 2031, 10%). 2031 9.75% Senior Notes 2,750 (Oct 2031, 10%). 2032 9.625% Senior Notes 1,250 (Jul 2032, 10%). 2032 EUR Senior Notes 2,272 (Jul 2032, 9%). 2031 Convertible 2,588 (Dec 2031, 2%). 2032 Convertible 4,000 (Oct 2032, 2%). 2033 Convertible 4,200 (Apr 2033, 3%). Revolving Credit Facility 1,200 (Nov 2029, 7%). OEM and Software License Financing 6,891 (Dec 2026 to Jul 2030, 10%). Magnetar Loan 195 (Jan 2029, 12%). Total recourse debt net 41,600, of which current 9,183, non-current 32,417.
    Non-recourse: DDTL 4.0 4,583 (Mar 2032, 7%). OEM and Software License Financing 770 (Oct 2026 to Aug 2028, 9%). Total net 5,273, of which current 1,389, non-current 3,884.
    Current debt (due within 12 months, so to about 30 Sep 2027): 9,183 + 1,389 = 10,572.

**Quote:** Table title: "10. Debt. The total debt obligations are as follows (dollars in millions):" Rows: "Less: Recourse debt, current (9,183)" and "Less: Non-recourse debt, current (1,389)". I found no table of payments due by year (2027, 2028) in note 10. The only year table nearby is for the DCSP financing obligation (2027 row: 20 and 19), which is tiny.

**Page address:** https://s205.q4cdn.com/133937190/files/doc_financials/2026/q3/CoreWeave-Inc-10-Q-Q3-2026.pdf (note 10 starts on PDF page 33), linked from https://investors.coreweave.com/financials/quarterly-results/default.aspx

**Page date:** Form 10-Q for the quarter ended 30 September 2026 (cover: shares outstanding as of 30 October 2026)

**Read at:** 31 Dec 2026, about 06:42 to 06:43 Malaysia time (UTC+8)

**Notes:** Read from the company's own investor relations copy, not EDGAR. Note 10 has no year by year maturity table, so I cannot give a 2027 total from it. The best proxy is current debt of $10.57 billion due within 12 months of 30 September 2026. A year table may be in the MD&A section (Item 2, liquidity or contractual obligations), which I did not reach. The OEM financing alone had $7.4 billion outstanding. Weighted average rate on short term OEM debt: 9%.

**Tried before:** Desk machine: not tried (the filing service asks automated tools for contact details). A secondary reading only. Browsing chat: not tried yet.


## Row 31: BLK-052

**ID:** BLK-052

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** The Mortgage Bankers Association's newest public note on commercial and multifamily mortgage maturities (its loan maturity volumes survey). Copy the dollar amount maturing in 2026 and in 2027, in total and for banks, and the share of all such mortgages. Read only the public note, not the paid survey.

**Start page:** [mba.org](https://www.mba.org/) (open its newsroom)

**Needed for:** Round 35 commercial property line (FL-05): the size of the 2027 refinancing wall.

**Figures:** Scheduled maturities (unpaid balance at 31 December 2025): 2026: $875 billion, 17% of $5.0 trillion outstanding (down 9% from $957 billion in 2025). 2027: $652 billion (total only, no share or bank split given). Depositories (banks) 2026: $396 billion, 21% of their balance. CMBS, CLO and other ABS 2026: $200 billion (25%). Credit companies and others 2026: $163 billion (29%). GSEs and FHA 2026: $39 billion (4%). Life insurers 2026: $76 billion (10%).

**Quote:** "Seventeen percent ($875 billion) of $5.0 trillion of outstanding commercial mortgages held by lenders and investors is scheduled to mature in 2026, a 9% decrease from the $957 billion that was scheduled to mature in 2025." Fratantoni: "$875 billion in scheduled maturities in 2026 and $652 billion in 2027 will fuel additional lending activity"

**Page address:** https://newslink.mba.org/mba-newslinks/2026/february/mba-newslink-tuesday-feb-10-2026/17-of-commercial-and-multifamily-mortgage-balances-to-mature-in-2026/

**Page date:** 9 February 2026 (MBA 2025 Commercial Real Estate Survey of Loan Maturity Volumes)

**Read at:** 31 Dec 2026, about 06:43 Malaysia time (UTC+8)

**Notes:** The same release on mba.org itself showed a Cloudflare "Sorry, you have been blocked" page in your Chrome, so I read MBA's own NewsLink copy, which is MBA's site too. The public note gives the bank figure only for 2026, not 2027. The full survey is sold. Balances at maturity will be lower than these because most loans pay down principal.

**Tried before:** Desk machine: not fetched (the survey is sold, and search showed the public note only in part). Browsing chat: not tried yet.


## Row 32: BLK-053

**ID:** BLK-053

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** The IMF's latest Article IV review of China (press release or staff report). Copy the IMF's estimate of the debt of local government financing vehicles (in trillion yuan or percent of GDP) and of the augmented fiscal deficit, with the year each is for. In Quote, copy the sentences.

**Start page:** [imf.org: China](https://www.imf.org/en/Countries/CHN)

**Needed for:** Round 35 China line (FL-04): the IMF's own size of the hidden debt, next to the official figure.

**Figures:**

    IMF 2025 Article IV (Table 2, General Government Fiscal Data, RMB billion and percent of GDP):
    LGFV debt stock: 2024 66,282 (49.1% of GDP). 2025 estimate 71,399 (50.9%). 2026 projection 76,673 (52.7%).
    Additional debt tied to SCF and GGFs: 2024 9,465.
    Augmented debt (Selected Indicators): 2024 117.0% of GDP. 2025 126.6%. 2026 135.3%. 2030 153.7%.
    Augmented net lending/borrowing (the augmented deficit): 2024 -13.2% of GDP. 2025 -14.3%. 2026 -14.2%. 2027 -13.7%.

**Quote:**

    Table row: "LGFV debt 8/ 47187 53683 58966 64449 66282 71399 76673 83852 91014 98145 105296" (2020 to 2030). In percent of GDP: "LGFV debt 8/ 45.3 45.8 47.8 49.8 49.1 50.9 52.7 54.9 56.5 57.7 58.7".
    Note: "Augmented Debt includes debt of LGFVs and other off-budget government funds."
    Text: "about RMB 4 trillion hidden debt having been swapped."

**Page address:** https://www.imf.org/-/media/files/publications/cr/2026/english/1chnea2026001-source-pdf.pdf (Country Report No. 2026/044; Table 2 on PDF page 67, Selected Indicators on PDF page 5), from https://www.imf.org/en/publications/cr/issues/2026/02/17/peoples-republic-of-china-2025-article-iv-consultation-press-release-staff-report-and-574028

**Page date:** 18 February 2026 (2025 Article IV, the latest the IMF China page links)

**Read at:** 31 Dec 2026, about 06:43 to 06:44 Malaysia time (UTC+8)

**Notes:** 2025 figures are staff estimates and 2026 on are projections. The years in each row are read from the table header 2020 to 2030, and the text was pulled from the PDF by a reader in the browser, so check one or two figures against the PDF by eye. Units: I took the fiscal table to be RMB billion because headline revenue reads 21,970 for 2024. I found no 2026 Article IV yet on the IMF China page.

**Tried before:** Desk machine: not tried on this file (imf.org refused it before, BLK-013 and BLK-025). Browsing chat: not tried yet.


## Row 33: BLK-054

**ID:** BLK-054

**Priority:** 2. Round 35 upgrade

**Status:** Done

**What to read:** The BIS credit to GDP gaps and debt service ratios. Choose China, private non-financial sector. Copy the credit to GDP gap and the debt service ratio for each quarter from 2024 to the newest, with the newest quarter's date. In Quote, copy each series title.

**Start page:** [bis.org: credit to GDP gaps](https://www.bis.org/statistics/c_gaps.htm) and [bis.org: debt service ratios](https://www.bis.org/statistics/dsr.htm)

**Needed for:** Round 35 China line (FL-04): is China's private debt burden still rising?

**Figures:**

    China, private non-financial sector, credit from all sectors.
    Credit to GDP gap (actual minus trend, percent of GDP): 2024 Q1 -5.087, Q2 -5.688, Q3 -6.011, Q4 -7.658. 2025 Q1 -4.491, Q2 -5.330, Q3 -6.420, Q4 -7.727. 2026 Q1 -5.177, Q2 -7.685 (newest, 30 June 2026).
    Debt service ratio (percent): 2024 Q1 18.5, Q2 18.5, Q3 18.5, Q4 18.4. 2025 Q1 18.8, Q2 18.8, Q3 18.8, Q4 18.8. 2026 Q1 19.1, Q2 19.0 (newest, 30 June 2026).

**Quote:** Series titles: "China - Credit-to-GDP gaps (actual-trend), Credit from All sectors to Private non-financial sector" (Q.CN.P.A.C) and "China - Debt service ratio Private non-financial sector" (Q.CN.P).

**Page address:** https://data.bis.org/topics/CREDIT_GAPS/BIS,WS_CREDIT_GAP,1.0/Q.CN.P.A.C and https://data.bis.org/topics/DSR/BIS,WS_DSR,1.0/Q.CN.P (Observations view)

**Page date:** Newest quarter 30 June 2026

**Read at:** 31 Dec 2026, about 06:44 Malaysia time (UTC+8)

**Notes:** The gap is negative throughout, so credit is below its long run trend. The debt service ratio crept up from 18.4 at end 2024 to 19.0 to 19.1 in 2026, so the burden is still rising slowly even though the gap is negative. The BIS data portal opened fine in your Chrome. I did not download the CSV (Export button) because a download needs your yes.

**Tried before:** Desk machine: not tried (the BIS data service is closed to it, see BLK-035). Browsing chat: not tried yet.


## Row 34: BLK-032

**ID:** BLK-032

**Priority:** 3. Case file upgrade

**Status:** Could not open

**What to read:** The studio's own link to the film's screenplay. If a PDF opens, write its page count and the date on its title page in Figures, and copy its title line in Quote. Tell the owner, who can save the file for the Desk. If the link only reaches the studio's home page, set Status to Could not open. Do not use copies on other sites.

**Start page:** [paramountguilds.com: The Big Short screenplay](https://www.paramountguilds.com/pdf/the-big-short.pdf)

**Needed for:** REQ-031 case file (engine/CASE_2008.md, section 8): the film may be read only from the rights holder's own copy.

**Figures:** (empty)

**Quote:** (empty)

**Page address:** https://www.paramountguilds.com/pdf/the-big-short.pdf (redirected to https://www.paramount.com/)

**Page date:** (empty)

**Read at:** 31 Dec 2026, about 06:46 Malaysia time (UTC+8)

**Notes:** In your Chrome too, the studio's link sent the tab straight to the Paramount home page. No PDF opened. I did not look for copies on other sites.

**Tried before:** Desk machine: tried once (27 Dec 2026), the link sent it to the studio's home page, which answered 403. Browsing chat: not tried yet.


## Row 35: BLK-034

**ID:** BLK-034

**Priority:** 3. Case file upgrade

**Status:** Done

**What to read:** The 2005 Jackson Hole paper Has Financial Development Made the World Riskier? Copy its opening summary and its main conclusion in Quote, with page numbers. In Figures, write the paper's date and its page range in the proceedings.

**Start page:** [kansascityfed.org: the 2005 symposium paper](https://www.kansascityfed.org/documents/3326/PDF-Rajan2005.pdf)

**Needed for:** REQ-031 expert map (Phase 2): the 2005 warning in the author's own words, not only the inquiry report's summary.

**Figures:** Paper: Raghuram G. Rajan, "Has Financial Development Made the World Riskier?", in the 2005 Jackson Hole symposium proceedings, printed pages 313 to 369 (57 PDF pages). The PDF gives no date on its pages, the symposium was August 2005.

**Quote:**

    Opening summary (page 313): "In the last 30 years, financial systems around the world have undergone revolutionary change. People can borrow greater amounts at cheaper rates than ever before, invest in a multitude of instruments catering to every possible profile of risk and return, and share risks with strangers from across the globe. Have these undoubted benefits come at a cost?"
    Main argument (page 315): "I will argue in this paper that the changes in the financial sector have altered managerial incentives, which in turn have altered the nature of risks undertaken by the system, with some potential for distortions."
    Key warning (page 318): "it is possible these developments may create more financial-sector-induced procyclicality than the past. They also may create a greater (albeit still small) probability of a catastrophic meltdown."
    Conclusion (pages 359 to 360): "I believe the changes have, in general, expanded opportunities significantly and, even on net, have made the world tremendously better off. But opportunities can be used for good and for bad. This is why it is so critically important to get incentives right."

**Page address:** https://www.kansascityfed.org/documents/3326/PDF-Rajan2005.pdf

**Page date:** 2005 (Jackson Hole symposium, August 2005. No date printed on the pages I read)

**Read at:** 31 Dec 2026, about 06:46 to 06:47 Malaysia time (UTC+8)

**Notes:** The PDF opened in your Chrome with no block. Quotes were pulled from the PDF text in the browser and page numbers are the printed ones at the foot of each page. The same warning sentence appears again on page 346 in nearly the same words ("are creating" in place of "may create").

**Tried before:** Desk machine: tried twice (27 Dec 2026), one copy answered 403 and the host's copy gave an empty reply. Browsing chat: not tried yet.


## Row 36: BLK-035

**ID:** BLK-035

**Priority:** 3. Case file upgrade

**Status:** Done

**What to read:** The BIS credit to GDP gaps data. Choose the United States, credit to the private non-financial sector. In Figures, copy the gap for each quarter from 2004 to 2008, and download the CSV if the page offers one. In Quote, copy the series title.

**Start page:** [bis.org: credit to GDP gaps](https://www.bis.org/statistics/c_gaps.htm)

**Needed for:** REQ-031 Phase 4 test T6: was the US credit gap above 10 points before 2007?

**Figures:**

    United States, private non-financial sector, credit from all sectors, credit to GDP gap (actual minus trend, percent of GDP):
    2004: Q1 7.218, Q2 7.231, Q3 7.155, Q4 8.013.
    2005: Q1 7.140, Q2 7.684, Q3 7.869, Q4 8.169.
    2006: Q1 8.771, Q2 9.553, Q3 9.713, Q4 10.108.
    2007: Q1 9.971, Q2 11.223, Q3 11.638, Q4 11.635.
    2008: Q1 11.098, Q2 9.595, Q3 9.127, Q4 6.682.
    First quarter above 10 points: 2006 Q4 (10.108). Above 10 again from 2007 Q2.

**Quote:** Series title: "United States - Credit-to-GDP gaps (actual-trend), Credit from All sectors to Private non-financial sector" (Q.US.P.A.C).

**Page address:** https://data.bis.org/topics/CREDIT_GAPS/BIS,WS_CREDIT_GAP,1.0/Q.US.P.A.C (Observations view, timespan set to 2004-01-01 to 2008-12-31)

**Page date:** Quarterly series, latest release on the portal (newest point 30 June 2026)

**Read at:** 31 Dec 2026, about 06:45 Malaysia time (UTC+8)

**Notes:** So yes for test T6: the US credit gap was above 10 points before 2007 (2006 Q4, 10.108), and stayed above 10 for most of 2007. The BIS data portal opened fine in your Chrome. The page offers an Export button, but I did not download the CSV because a download needs your yes. Note the gap is revised as new data arrive, so a vintage from 2007 would show other numbers.

**Tried before:** Desk machine: tried twice (27 Dec 2026), 503 both times, then a permission check stopped the data service. The BIS pages themselves opened. Browsing chat: not tried yet.


## Row 37: BLK-036

**ID:** BLK-036

**Priority:** 3. Case file upgrade

**Status:** Not public

**What to read:** The paper Predictable Financial Crises (Journal of Finance, 2022). Find the section that tests the model out of sample. In Figures, copy the out-of-sample results (the hit rate, false alarm rate or AUROC, and the years tested). In Quote, copy the sentence that sums up the out-of-sample result. If no open copy loads, set Status to Not public.

**Start page:** [Wiley: Predictable Financial Crises](https://onlinelibrary.wiley.com/doi/10.1111/jofi.13105)

**Needed for:** REQ-031 math map: can this credit boom signal be KEEP? It needs a test on data the model had not seen.

**Figures:** Out-of-sample results: not available. Only the abstract is free. From the abstract: rapid credit and asset price growth together gives about a 40% chance of a crisis within the next three years, against about 7% in normal times.

**Quote:** Abstract: "the combination of rapid credit and asset price growth over the prior three years, whether in the nonfinancial business or the household sector, is associated with a 40% probability of entering a financial crisis within the next three years. This compares with a roughly 7% probability in normal times"

**Page address:** https://onlinelibrary.wiley.com/doi/10.1111/jofi.13105

**Page date:** 2022 (The Journal of Finance)

**Read at:** 31 Dec 2026, about 06:47 Malaysia time (UTC+8)

**Notes:** A Cloudflare "verify you are human" page showed first and cleared by itself, without a click. The page shows the abstract and references only, no full text, so the out-of-sample section is behind a paywall. I did not sign in or try other copies. The abstract does not mention any out-of-sample test, so this row cannot move to KEEP from the free page.

**Tried before:** Desk machine: tried 5 times (27 Dec 2026), the publisher and 4 author or library copies, all refused. Browsing chat: not tried yet.


## Row 38: BLK-038

**ID:** BLK-038

**Priority:** 3. Case file upgrade

**Status:** Could not open

**What to read:** The long-run US stock market data set (monthly, from 1871). In Figures, write the name and date of the newest data file and its last month of data. In Notes, say whether the file downloads without a sign-in. Save the file for the Desk if it downloads.

**Start page:** [Yale: Shiller data page](http://www.econ.yale.edu/~shiller/data.htm)

**Needed for:** REQ-031 Phase 4 tests of valuation and bubble signals on data from 1871.

**Figures:** (empty)

**Quote:** (empty)

**Page address:** http://www.econ.yale.edu/~shiller/data.htm (and https://www.econ.yale.edu/~shiller/data.htm)

**Page date:** (empty)

**Read at:** 31 Dec 2026, about 06:47 Malaysia time (UTC+8)

**Notes:** Neither address opened in your Chrome. The http address failed with ERR_BLOCKED_BY_CLIENT, which means something in your Chrome (most likely an ad or privacy blocker, as with China customs before) stopped it. The https address gave ERR_CONNECTION_REFUSED. I also saw that shillerdata.com loads (title "Shiller Data", "ACCESS ALL DATA FROM PROFESSOR ROBERT J. SHILLER"), but I could not confirm from the Yale page that it is the official home of the data, so I read nothing from it. Try the Yale page with the blocker off, and check whether it points to shillerdata.com.

**Tried before:** Desk machine: tried once (27 Dec 2026), connection reset. The Yale page itself opened. Browsing chat: not tried yet.


## Row 39: BLK-041

**ID:** BLK-041

**Priority:** 3. Case file upgrade

**Status:** Done

**What to read:** The FDIC chair's speech of 6 March 2023. In Figures, copy any number on unrealized losses at banks. In Quote, copy the sentence that warns about them. Write the speech date in Page date.

**Start page:** [FDIC: speech of 6 March 2023](https://www.fdic.gov/news/speeches/2023/remarks-fdic-chairman-martin-j-gruenberg-institute-international-bankers)

**Needed for:** REQ-031 expert map: was there a dated public warning before the 2023 US bank failures?

**Figures:** Unrealized losses on bank securities (available for sale plus held to maturity): about $620 billion at year end 2022.

**Quote:** "The total of these unrealized losses, including securities that are available for sale or held to maturity, was about $620 billion at yearend 2022. Unrealized losses on securities have meaningfully reduced the reported equity capital of the banking industry." and "unrealized losses weaken a bank's future ability to meet unexpected liquidity needs."

**Page address:** https://www.fdic.gov/news/speeches/2023/spmar0623.html

**Page date:** 6 March 2023 (Remarks by Chairman Martin J. Gruenberg, Institute of International Bankers)

**Read at:** 31 Dec 2026, about 06:47 Malaysia time (UTC+8)

**Notes:** The address in the Start page column now gives FDIC "Page not found". The speech lives at the spmar0623.html address above, which I found by a web search and read on fdic.gov itself. The same speech also says banks were "generally in a strong financial condition". Silicon Valley Bank failed four days later, on 10 March 2023.

**Tried before:** Desk machine: tried once (27 Dec 2026), 403. Browsing chat: not tried yet.


## Row 40: BLK-042

**ID:** BLK-042

**Priority:** 3. Case file upgrade

**Status:** Done

**What to read:** The Bank of England letter on liability-driven investment on the UK Parliament committee page. In Figures, write the year the letter says the risk was first assessed. In Quote, copy that sentence. Write the letter's date in Page date.

**Start page:** [UK Parliament: Bank of England letter](https://committees.parliament.uk/publications/30163/documents/174845/default/)

**Needed for:** REQ-031 expert map: was the 2022 gilt crisis risk flagged in public before it came?

**Figures:** Year the risk was first assessed: 2018 (FPC assessment of leverage in non-bank finance, including pension schemes and a 100 basis point rate shock).

**Quote:** "The FPC conducted an assessment of the risks from leverage in the non-bank financial system in 2018." and "The results suggested that pension funds would be resilient to a severe but plausible shock of that magnitude. However, the exercise also concluded that it was not clear whether pension funds pay sufficient attention to liquidity risks."

**Page address:** https://committees.parliament.uk/publications/30163/documents/174845/default/

**Page date:** 7 October 2022 (letter from Andrew Bailey, Governor, to Lord Bridges and Lord Hollick, House of Lords)

**Read at:** 31 Dec 2026, about 06:48 Malaysia time (UTC+8)

**Notes:** The PDF opened in your Chrome with no block. Page 1 also says the Bank's letter to the Treasury Committee covers "background to the identification of this vulnerability in 2018". The 2018 test used a 100 basis point shock, smaller than the gilt moves of September 2022, which is the gap the Desk may want to note.

**Tried before:** Desk machine: tried once (27 Dec 2026), 403. Browsing chat: not tried yet.

## Status options on the Sheet

Open, Done, Could not open, Not public, Not out yet
