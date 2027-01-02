# Round 37 checks: every number recomputed, every quote found

Written 2027-01-02 by the Desk. Every reading in vault/data/readings.csv (81 rows, then 94 after the second pass) was checked against the record file it names in round37/records (checksums in INDEX.json). Numbers taken straight from a table were searched for in the saved file. Numbers that are sums, differences or unit changes were recomputed by a script from the raw file, and the nets in track A were recomputed a second time by a separate script. Where two sources gave the same number, both were compared. The two scripts are tools/sweep_compute.py (kept in the repository, run with `python3 -I tools/sweep_compute.py . --round 37`) and the round's own check script, whose results are in the table below. General education, not advice.

## Numbers and quotes

| check | item | what was compared | result | how |
|---|---|---|---|---|
| VF-01 | CFTC disaggregated file | Open interest against the sum of long, short and spread positions of every group, in all 2,686 rows (January 2024 to 28 December 2026) | match in every row | tools/sweep_compute.py |
| VF-02 | CFTC financial futures file | The same test for all 3,318 rows | match in every row | tools/sweep_compute.py |
| VF-03 | The 17 net positions of track A (R37A-03 to R37A-19) | Long minus short for the 28 December report, recomputed from the raw JSON by a second script that does not share code with the first | match, 17 of 17 | round check script |
| VF-04 | Treasury futures face value, 16 December 2026 | This round's sum over six contracts against the audit's worked example (about 883 billion dollars net short for leveraged funds, about 1.2 trillion net long for asset managers) | match: 883.3 billion short and 1,202.8 billion long | tools/sweep_compute.py |
| VF-05 | Treasury futures face value, every report date | Each of the 158 report dates from 2 January 2024 to 28 December 2026 carries all six contracts, so the most-short figure (1,184.4 billion on 12 November 2024) compares like with like | match, 158 of 158 | tools/sweep_compute.py |
| VF-06 | The 11 OFR values (R37A-20 to R37A-30) | Dates and values recomputed from the raw JSON, in trillions where the row says trillions | match, 11 of 11 | round check script |
| VF-07 | Japan MOF weekly CSV | Net against acquisition minus disposition, six flows, last 60 weeks | match, 0 differences | tools/sweep_compute.py |
| VF-08 | EIA weekly stocks | Crude including the SPR against commercial crude plus the SPR, six weeks to 25 December 2026 | match in all six weeks | tools/sweep_compute.py |
| VF-09 | EIA-930 yearly demand | Sum of the daily values for each year. Imputed values in 2026 counted | computed: 4,411.5 terawatt hours for 2026, 2.6% above 2025, no imputed values in 2026 | tools/sweep_compute.py |
| VF-10 | Taiwan central bank, 2026 Q2 | udn's report (net sales of 44.5億美元) against the bank's own table (minus 44.46) | match after rounding | record note |
| VF-11 | Taiwan central bank, 2026 Q1 | udn's report (125.5) against the bank's own table (minus 125.93) | differ by 0.43. The Desk uses the table (D-37-02) | record note |
| VF-12 | Taiwan central bank, first half of 2026 | udn's 170億美元 against the table's two quarters (125.93 plus 44.46 is 170.39) | match after rounding | arithmetic |
| VF-13 | Taiwan export orders, November 2026 | The ministry's table (130,976 million dollars, up 79.4%) against Focus Taiwan (130.98 billion, up 79.4%) | match | record note |
| VF-14 | WASDE corn ending stocks | USDA's own text file (1,858, November 1,758) against DTN (1.858 billion bushels, from 1.758) | match | record note |
| VF-15 | NY Fed household debt | The press release (19.1 trillion dollars) against its table (19.105 trillion) | match after rounding | record note |
| VF-16 | Terror designation notices in 2026 | The 21 State Department results of the Federal Register search read one by one: 8 designation notices in 2026. The ninth 2026 result (25 June) is a delegation notice, not a designation | match: 8 | saved API answer |
| VF-17 | Federal Register public inspection list | Count and kinds recomputed from the saved list: 47 documents (40 notices, 4 proposed rules, 3 rules), no presidential document, 46 set for 4 January 2027 and one with no date. The Ukraine notice shows 22 pages | match | saved API answer |
| VF-18 | The four 1260H notices | Document numbers and publication dates of the govinfo texts against the Federal Register's own metadata (10 June, 10 November, 16 December and 29 December 2026) | match, 4 of 4 | saved API answers |
| VF-19 | Court grounds in the 1260H removals | "Hesai Technology" and "August 18, 2026" searched in the Novogene and CXMT notices. "August 7, 2026" and "Motion for Preliminary Injunction" in the WuXi notice. "without prejudice to relisting" in all three | match, all found | search in the saved files |
| VF-20 | Bank of Japan decision of 18 December 2026 | "around 1.5 percent" and "7-2 majority vote" searched in the bank's own PDF | match | PDF text |
| VF-21 | Bank of Japan Summary of Opinions | The two opinions in section II that argue to keep the rate, and the quoted words on AI investment after the midterm elections | match | PDF text |
| VF-22 | Values from reader notes and files (44 rows: 29 read, 14 second-hand, 1 lead) | Each value searched in its saved record after commas were removed | match, 43 of 44. The one left is VF-23 | round check script |
| VF-23 | Korea exports, 2026 | The report's 1.1931 trillion dollars written as 1,193.1 billion | match (a change of unit only) | arithmetic |
| VF-24 | P5-42 resolution | Repo with foreign official accounts, H.4.1 week average through FRED, weeks ending 28 October to 30 December 2026 | match: every week 0 to 3 million dollars, none above 1 billion | saved FRED file |
| VF-25 | P5-41 resolution | The MOF's monthly intervention releases for 29 September to 28 December 2026 | match: zero yen in all three | saved MOF pages |
| VF-26 | Stale copies | A DSCA list copy whose newest item is from January 2026, the FAA notice A0011/26 (expired 2 February 2026) and a selling price article from March 2025 | not used as December 2026 readings. The FAA row says the notice has expired | record notes |
| VF-27 | MOPS reach result | The reach test first marked MOPS ok, although the page was a refusal | fixed: tools/reach_test.py now treats "for security reasons" and "cannot be accessed" as a refusal, and MOPS shows blocked | vault/reach.json |
| VF-28 | Japan MOF weekly reach target | The address under /english/ returned 404 | fixed: the target uses the ministry's own /policy/ path and reads ok | engine/reach_targets.json |
| VF-29 | WuXi removal wording | The reading first named the court as the District Court for the District of Columbia | corrected to the notice's own words (the U.S. District Court of Columbia) | readings.csv |
| VF-30 | Public inspection reading | The first reading gave only the count | corrected: the kinds of document and the undated entry added (VF-17) | readings.csv |
| VF-31 | PortWatch file (second pass) | One row per day for each of the eight chokepoints, 1 January 2025 to 27 December 2026 (5,808 rows) | match: no gap and no repeated day | tools/sweep_compute.py |
| VF-32 | PortWatch averages (R37C-11 to R37C-20) | The ten averages, and the 1 to 27 December 2025 figure in each December row's note, recomputed from the saved file | match, 10 of 10 | tools/sweep_compute.py |
| VF-33 | Hormuz, two official measures | PortWatch's count for 1 to 27 December 2026 (96 percent below February 2026) against UKMTO's "about 80 percent below pre-war levels" for 10 to 16 December (Round 24) | differ: PortWatch counts only ships that send location signals, and the two use different weeks and baselines. Both figures are shown with their sources (RT-24) | round brief |
| VF-34 | Yuan fixing, 30 December 2026 | CFETS's own table against the news figure behind R37E-11 (D37-079) | match: 6.6998 in both. The gap to the Reuters estimate is not in CFETS's table, so R37E-11 stays second-hand | tools/sweep_compute.py |
| VF-35 | CFETS files | The site serves at most one year per query, so two half-year files were saved. Their dates must join with no gap and no repeat | match: 24 December 2025 to 30 June 2026 and 1 July to 31 December 2026, 248 fixing days | tools/sweep_compute.py |
| VF-36 | Change in the fixing over 2026 (R37E-16) | 6.6988 on 31 December 2026 against 7.0288 on 31 December 2025, recomputed | match: minus 4.69 percent | tools/sweep_compute.py |
| VF-37 | P5-42 against the Fed's own release | The H.4.1 release of 31 December 2026 (week ended 30 December) against the FRED series used to score P5-42 (D-37-04) | match: repo with foreign official accounts is 0 million dollars as the week average and on Wednesday, and 0 in FRED | tools/sweep_compute.py |
| VF-38 | Taiwan central bank page file | The page saved as a file on 2 January 2027 against the four quarterly figures the web reader read (D37-035 to D37-038) | match, 4 of 4. The page writes the 2025 fourth quarter as "- 68.48", with a space | tools/sweep_compute.py |
| VF-39 | UKMTO | The reach test (plain curl) gets a Cloudflare check (HTTP 403) on the alerts page. Earlier the same day the pages' text opened, but the alerts and weekly reports load through scripts that the same check refused, and the report files sit on a host that is not on the list | not read: sent to the owner's browser (BLK-058) | vault/reach.json |
| VF-40 | China's customs register (CIFER) | The query page opens, but its search runs through scrambled (obfuscated) code, so the Desk did not try to call it directly | not read: sent to the owner's browser (BLK-059) | reach note |

## Tally

40 checks. 30 clean matches, 6 not clean (VF-11, a news figure that differs from the table, VF-27 and VF-28, two reach fixes, VF-29 and VF-30, two wording corrections, and VF-33, two official Hormuz measures that differ), and 4 computed values or notes (VF-09, VF-26, VF-39, VF-40). Every fix is already made in the files named. VF-31 to VF-40 are the second pass of 2 January 2027, after the owner allowed seven more hosts.

## What the checks cannot show

A match with the saved record shows that the Desk copied the record right. It does not show that the record is right. The CFTC, OFR, EIA, MOF, PortWatch and CFETS figures are the publishers' own and may be revised. PortWatch's counts are the IMF's estimates from ship location signals, not a count of every ship. The 15 second-hand readings match their reports, not the records behind them, which is why they stay second-hand (D-37-02).
