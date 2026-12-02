# Round 23 Desk edits for site/index.html (final, after the Court, 2026-12-02)

Each old string was checked with python3 -I against site/index.html as it is now: it occurs exactly once, and all six edits still apply cleanly when run in order. Old strings are copied from the HTML source. Edits D02, D03 and D04 sit in the static front-page HTML. Edits D01, D05 and D06 sit inside script data strings (the Landscape and odds data, not the built round data), so their new text has no double quotes. The header line names the lane claim ids and the Court points behind each edit. Changes from the draft are listed in DEBATE_R23.md, section 4. General education, not advice.

**D01** | R23B-12, R23B-13, R23B-14, R23B-08 | VF-52, VF5-D01, RT-03, RT-N09
- old: `Replacement tariffs left an effective rate near 7%, with up to about $175B of refunds owed`
- new: `The Section 122 tariff that replaced them ended on 2026-07-24. Section 301 forced-labour tariffs of 10% or 12.5% now apply and are challenged in court (heard 2026-09-30, no ruling found by 2026-12-02), and more Section 301 tariffs were proposed on 2026-11-25. IEEPA refunds are being paid in stages, against a government estimate of about $166B of IEEPA duties (Round 23)`

**D02** | R23A-36, R23A-37, R23A-34 | VF-76, VF-77, VF5-D02
- old: `<div class="row"><span class="d">2026-12-14</span><p>Lisa Cook removal hearing, moved from 11-05 <span>· Fed independence</span></p></div>`
- new: `<div class="row"><span class="d">2026-12-14</span><p>Lisa Cook removal hearing, moved from 11-05 <span>· Fed independence</span></p></div>
        <div class="row"><span class="d">2026-12-14</span><p>G20 leaders' summit in Miami, to 12-15. Xi expected per the US State Department (mid-November), not confirmed by Beijing. Putin invited, undecided on 11-26. Xi, Putin and Trump last met together on 11-19 in Shenzhen <span>· summits and sanctions</span></p></div>`

**D03** | R23B-01, R23B-02, R23B-04, R23B-06, R23B-10, R23B-16, R23B-17 | VF-58, VF5-D03, RT-02, RT-04
- old: `</div>\n        <div class="row"><span class="d">2027-01-10</span><p>China's export-control pause ends unless renewed again</p></div>
        <div class="row"><span class="d">2027-01-18</span><p>Stablecoin law switches on. Reserves must sit in short bills.</p></div>`
- new: `</div>
        <div class="row"><span class="d">2027-01-05</span><p>Comments due on proposed US Section 301 tariffs on 14 economies. For Malaysia, a total of up to 18%, counting the 10% it pays now <span>· Malaysia exposure</span></p></div>
        <div class="row"><span class="d">2027-01-10</span><p>US and China truce ends unless renewed again: China's export-control pause and 24% tariff suspension, and the US pauses on the Affiliates Rule and ship fees <span>· tariffs and rails</span></p></div>
        <div class="row"><span class="d">2027-01-18</span><p>Stablecoin law switches on. Reserves must sit in short bills.</p></div>
        <div class="row"><span class="d">2027-01-19</span><p>Comments due on the US licence rule for advanced AI chips to Malaysia and four other countries <span>· Malaysia exposure</span></p></div>
        <div class="row"><span class="d">2027-01-25</span><p>Hearings begin on the Section 301 proposals. Malaysia seeks 19% or less in all and will negotiate until Q1 2027 <span>· Malaysia exposure</span></p></div>`

Note on D03: the old text begins with the two characters backslash and n, which sit in the HTML source after the 2026-12-18 row and show on the page as stray text. The edit removes them and keeps the calendar in date order.

**D04** | R23B-06, R23B-13, R23B-16, R23B-17, R23B-20 | VF-64, VF-65, VF5-D04, RT-02, RT-03, RT-04
- old: `<tr><td>Energy- or compute-indexed transfer bill</td><td class="num">none</td><td>First bill opens S3 in H2</td></tr>`
- new: `<tr><td>Energy- or compute-indexed transfer bill</td><td class="num">none</td><td>First bill opens S3 in H2</td></tr>
          <tr><td>US tariff on Malaysian goods (general rate)</td><td class="num">10%</td><td>Section 301 forced-labour tariff since 2026-07-24, challenged in the US trade court (heard 2026-09-30, no ruling found by 2026-12-02). Proposed on 2026-11-25: a total of up to 18%, counting the 10%, fallback 25%, chips under Section 232 left out. Malaysia seeks 19% or less in all. A total above 19% raises the export risk. Advanced AI chips to Malaysia need a US licence since 2026-11-19, unless the buyer is US-headquartered</td></tr>`

**D05** | R23B-37 (figure kept, tagged unofficial, not reprinted as new) | VF5-D05
- old: `mBridge has handled about $55 billion in total (0.60).`
- new: `mBridge has handled about $55 billion in total, as reported, with no official source found by Round 23 (0.60).`

**D06** | R23B-01, R23B-08 | VF5-D06
- old: `Tariffs widened under Section 301 after the US-China suspension expires on 2026-11-10`
- new: `Tariffs widened under Section 301 (new rates proposed on 2026-11-25) after the US-China truce, now extended to 2027-01-10, ends`
