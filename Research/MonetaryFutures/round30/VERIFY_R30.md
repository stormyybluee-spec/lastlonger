# VERIFY R30: check of the three lanes, the questions file and the predictions

Checked 2026-12-24 by recomputing every number in the lanes from the saved records in round30/records (38 files, checksums in INDEX.json). The script is kept outside the repo (scratchpad), and every value it checks is listed below so anyone can redo it from the records. One agent did the verifying (the main loop, R-CHECKER-SEAT), which is weaker than an independent verifier. x.com was not opened. The Congressional Research Service page that returned a Cloudflare block was not retried.

## Verdict

All recomputed numbers match the records. Six wording problems were found and fixed before the cards were written (listed in the second table). One check added a fact the first draft lacked: the Fed raised rates on 10 December 2026, six days before the chair list, and bitcoin's close fell 7.0% that day.

## Numbers recomputed from the records

| check | recomputed | in the files | result |
|---|---|---|---|
| Checksums of the 38 record files | all 38 | INDEX.json | match |
| Roll call vote 234, member records | 100 records: 49 Yea, 50 Nay, 1 Not Voting | 49 to 50, 1 absent (R30A-01) | match |
| Party split on vote 234 | Republicans 49 Yea and 4 Nay (Collins, Hawley, Moran, Tillis). Democrats 44 Nay, 1 Not Voting (Coons). Independents 2 Nay | same (R30A-02) | match |
| Warren's vote on vote 234 | Nay | Nay (R30A-02) | match |
| Votes needed for cloture with 100 sworn | three fifths of 100 is 60, so 49 was 11 short | 60 and 11 (R30A-03) | match |
| Class II seats by party | 13 Democrats, 20 Republicans | 13 and 20 (R30A-07) | match |
| Kalshi Democratic seat markets | at least 22: settled yes. At least 23: settled no | 22 (R30A-06) | match |
| New Senate, Democratic side | 47 minus 13 plus 22 is 56 | 56 (R30A-08) | match |
| New Senate, Republican side | 53 minus 22 plus 13 is 44, and 56 plus 44 is 100 | 44 (R30A-08) | match |
| House vote on H.R. 3633 | 294 to 134, Roll no. 199 | same (R30B-01) | match |
| Senate cloture vote in the bill file | 49 to 50, Record Vote 234 | same (R30B-03) | match |
| GENIUS Act tallies and law number | Senate 68 to 30 (vote 318), House 308 to 122 (roll 200), Public Law 119-27 | same (R30B-13) | match |
| Wallet bill of 2023 (S. 2669) cosponsors | 19: 16 Democrats, 2 Republicans, 1 independent. Introduced 27 July 2023 | same (R30B-08) | match |
| Wallet bill of 2022 (S. 5267) | 1 cosponsor, introduced 15 December 2022 | same (R30B-08) | match |
| Fed target range changes in 2026 | plus 25 on 17 September to 3.75 to 4.00, plus 25 on 10 December to 4.00 to 4.25 | same (R30C-11) | match |
| Days from the Fed rise to the chair list | 10 to 16 December is 6 days | 6 (R30C-11) | match |
| OCC approval date plus 12 and 18 months | 14 August 2027 and 14 February 2028 | same (R30C-02) | match |
| Days from the application (7 January) to Warren's first letter (13 January) | 6 | used in R30C-04 | match |
| Bitcoin closes on 3 November, 4 November, 18 November, 16 December, 23 December | 77,336.75, 80,428.31, 62,981.71, 43,982.33, 47,002.85 | same (R30C-09) | match |
| Bitcoin, 4 November close to 16 December close | minus 45.3% | 45.3% (R30C-10) | match |
| Bitcoin, 3 November close to 16 December close | minus 43.1% | 43.1% (R30C-10) | match |
| Bitcoin, 3 November close to 18 November close | minus 18.6% | 18.6% (R30C-10) | match |
| Bitcoin on 16 December, from the 15 December close | minus 0.58% | 0.6% (R30C-10) | match |
| Bitcoin, 16 December close to 23 December close | plus 6.9% | 6.9% (R30C-10) | match |
| Bitcoin on 10 December, from the 9 December close | minus 7.0% | 7.0% (R30C-11) | match |
| Lowest trade from 25 October to 23 December 2026 | 40,787.96 on 5 December | same (R30C-09) | match |
| Bitcoin, 4 November close to the 5 December lowest trade | minus 49.3% | 49.3% (R30C-10) | match |
| Bitcoin record close in the 480 days read | 124,720.09 on 6 October 2025 (highest trade 126,296 that day) | 124,720.09 (R30C-16) | match |
| Bitcoin closes on 1 July and 1 October 2026 | 59,961.45 and 84,848.73 | same (R30C-16) | match |
| Bitcoin, record close to election day close, and to 16 December | minus 38.0% and minus 64.7% | 38.0% and 64.7% (R30C-16) | match |
| Kalshi, market structure law before 1 January 2028 | last 0.18, bid 0.18, ask 0.19, mid 18.5, 190,671.71 contracts | 18, mid 18.5, about 190,672 (R30B-17, P30-01) | match |
| Kalshi, before 1 April and 1 July 2027 | last 0.04 (bid 0.03) and 0.09 (bid 0.07, ask 0.09) | 4 and 9 (R30B-17) | match |
| Polymarket, CLARITY Act law in 2026 | 0.0025, volume 27.2 million dollars | 0.25% and 27.2 million (R30B-18) | match |
| Polymarket, over 60 senators vote for the CLARITY Act | 0.0135 | near 1% (R30B-18) | match |
| Chair list of 16 December 2026 | dated 12.16.2026, names Warren for Banking and Brown for Agriculture | same (R30A-10, R30A-11) | match |

## Wording checks

| check | result |
|---|---|
| R30C-06 said the February hearing came "six months" before the approval | corrected: 26 February to 14 August is 169 days, now "almost six months (169 days)" |
| R30C-13 first said the timing does not support the post's story, because most of the fall came before the 16 December list | corrected after the red team (RT-04): a Warren chair was likely from 4 November, so the claim now says the timing fits the election as one possible cause, not the list itself |
| P30-01 and the answer page first said both incoming chairs opposed the 2026 bill | corrected: Brown was not a senator in 2026 and Brown's view is not on record. Only Warren's no vote is stated (RT-16) |
| R30B-17 gave the October 2027 market as "16" | corrected: 16 is the last trade, above the current ask of 15, so the mid of 14.5 is now shown too |
| The record index first called the OCC letter a "Conditional Decision" | corrected: the letter is "Corporate Decision #1385" |
| R30A-14, R30A-15 and R30A-16 first quoted three news headlines that were seen only as search listings | fixed: the quote cells now say n/a and give the listed address words |
| Every T0 and T1 claim has a link and sits at depth D2 or D3 | match (round gate claims check) |
| No owner sentence, post sentence or chatbot sentence is copied into the lanes | match (round gate privacy check, and a read of the three lanes) |
