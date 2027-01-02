# Round 29 red team: attack on the three lanes, the questions file and the predictions

Red team, Round 29, written 2026-12-24. One agent covering the nine voices (PLAN 4.1, Standard tier). The same agent wrote the lanes, which makes this a weaker check than an independent red team. Inputs read: round29/BRIEF_R29.md, REQS_R29.md, the three lane files, QUESTIONS_R29.md and prereg.json. General education, not advice.

## Verdict

Ready to register after fixes. The data work is strong (40 numbers recomputed from the records, all matching, see VERIFY_R29.md). The main risks were in the reading, not the numbers: one pattern stated too widely (RT-01), one large saving left out of the fence ledger (RT-02), one belief judged on a single meaning (RT-07), and one proposed rule that could reward disagreeing for its own sake (RT-11). All were fixed in the files. Two findings were not adopted, with reasons.

## Findings

| finding | voice | where | attack | severity | fix | status |
|---|---|---|---|---|---|---|
| RT-01 | Economic historian | Q2, R29A-34, the one-page answer | "Every lasting citizen income was paid from a rent outside citizens' wages" ignores payments to groups that citizens' own taxes have paid for generations, such as state pensions and child benefits. US payroll taxes were 1,811.8 billion dollars, 33.5% of federal receipts (Round 21 panel) | high | Limit the pattern to incomes paid to everyone and name the group payments as the counter-case | fixed |
| RT-02 | Monetary economist | Q1 fence ledger | The ledger leaves out the largest possible pipe: foreign demand for US debt may lower the interest rate the US pays on all its debt, not only on what foreigners hold. Estimates differ widely | high | Name it as the largest open item. Do not put a number on it until a source is collected | fixed (named, not measured) |
| RT-03 | Statistician | Q3, R29A-14 to R29A-17 | Companies book profits where taxes are low, so the primary income line is not a pure measure of the "privilege" | medium | Add a caution. The direction of the change since 2022 still holds | fixed |
| RT-04 | Statistician | Q12, R29B-26 | A bootstrap share (64.5%) was called the "chance that the Desk is truly better". That is not what a bootstrap gives | medium | Reword as the share of resamples, a rough guide only | fixed |
| RT-05 | Labour economist | Q5, hours table | 1930 hours are for manufacturing workers, today's for all private employees. The comparison is not like with like | low | Mark as different coverage | fixed |
| RT-06 | Trade economist | Q1 tariff row | Pass-through studies cover the 2025 tariffs. In 2026 the tariff mix changed after the court ruling, so the foreign share may differ | low | Keep the range (9 to 24 billion, up to 110 on one study) and say it rests on 2025 studies | kept as written (the lane already names the studies and their years) |
| RT-07 | The owner's voice (steelman) | B3 verdict | "Not supported" reads only the strict meaning (earmarked payments). In a looser meaning the owner is right: US residents spend about 1.2 trillion dollars a year more than they produce, and the world lends it | high | Give both readings in the verdict | fixed |
| RT-08 | Sceptic | Q2 confidence | Eight cases chosen by the Desk are not a random sample. Cases that would break the pattern are less likely to be searched for | medium | Say the sample is chosen and lower confidence from 70 to 65 | fixed |
| RT-09 | Policy analyst | Q1 denominator | Comparing free inflows only with a Musk-scale income (7.86 trillion) is a straw man | low | Add a middle size: 1,000 dollars a month per adult, about 3.1 trillion a year, of which the free pipes cover about 5% at most | fixed |
| RT-10 | Sceptic | Q9 "chips as collateral" | The loan-against-collateral picture is an analogy, not a finding | low | Already labelled "confirmed facts, plausible reading" | no change needed |
| RT-11 | Forecaster | Q12 proposed rule R-DISAGREE | A rule that requires disagreement can push the Desk to disagree without a reason, which would make its scores worse | high | Require a written reason and allow "none found" | fixed |
| RT-12 | Statistician | P29-04 at 90 | The Fed may revise recent quarters again | low | The rule reads only the 2026 Q4 value in its first release, so a revision of Q3 does not matter. 97% of quarterly moves since 1989 were 0.5 points or less. Keep 90, which R-CALIBRATION allows | no change needed |
| RT-13 | Legal analyst | P29-02 at 80 | The other party holds Congress from 3 January 2027, but a Congressional Review Act veto would need the President's signature. The main risk is a court stay, and no lawsuit was found | medium | Raise to 85 before registration | fixed |
| RT-14 | Energy analyst | Q7 | The 63% data-centre share is the market monitor's estimate. Plant closures and auction rules also raised prices | medium | Add the caution in the lane | fixed |
| RT-15 | Accountant | Q1 "borrowing raised the net debt" | Identity check: in Q3 2026 more than half of the rise in the net debt came from price changes, not borrowing | medium | Add the identity check in the lane and the questions file | fixed |
| RT-16 | Political economist | Q6 "Europe builds a state digital identity, the US bans a state digital dollar" | The two are not the same kind of tool. The EU wallet is identity, the US ban is money. The contrast could mislead | low | Not adopted. The point is that the binding "2030" items differ by place, and both are named for what they are | not adopted |
| RT-17 | Malaysia desk | Q13 "Malaysia is a small Alaska" | Alaska pays cash to all residents from a saved fund. Malaysia pays targeted aid and a fuel price from current oil income and borrowing. The fit is loose | low | Not adopted as a change. The text already says "oil money pays a citizen benefit" and names the citizenship fence, which is the point | not adopted |

## Checks the red team ran

- Recomputed the free-pipe sums: 46 + 9 = 55 and 46 + 24 = 70 billion dollars a year. The generous sum 46 + 110 = 156 billion is 2.0% of 7.86 trillion, 59.5% of 262 billion and 5.0% of 3.14 trillion.
- Recomputed the base rate for P29-04 from the new vintage: 97.3% of 148 quarterly changes were 0.5 points or less, 97.7% of the 43 since 2016.
- Searched the claims ledger for L4-22, L2-20, R24B-40, R2X-13, L2-08 and R27A-22 to confirm that the predictions quote them correctly. One prediction (P29-07) quoted a 2025 amount that the ledger does not hold. Removed.
