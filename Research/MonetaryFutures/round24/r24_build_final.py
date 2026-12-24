"""Build the Round 24 final (court version): r24_data.json, prereg_final.json (also copied to prereg.json) and a readable DRAFT_R24_FINAL.md.
Usage: python3 -I round24/r24_build_final.py   (run from the research root)
Copy of r24_build_draft.py with the court's accepted changes (see round24/DEBATE_R24.md).
Sources: lanes R24A (world), R24B (money and prices) and R24C (scores), the transcripts SRC-007A to SRC-007D, and the court's own read of the Kalshi and Polymarket public APIs (2026-12-23 14:36 UTC). Only graded, sourced rows are used.
Price diet (PLAN 8.6): at most two prices or money figures in the visible part of a card, five in the whole card."""
import json, os, re

here = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(here, n)


def item(i, h, s, c, q, a, g, b, p):
    return {"id": f"R24-{i}", "mod": False, "h": h, "s": s, "c": c, "q": q, "a": a, "v": {"g": g, "b": b, "p": p}}


lead = {
    "title": "The Miami G20: a split text, big claims, and a quieter oil market",
    "paras": [
        "The owner shared four White House videos of the Group of 20 (G20) summit at Doral, Miami, on 14 and 15 December 2026, and asked the Desk to update the picture of tensions, worries and the economy, with a pinch of salt. So every number said at the table was treated as a claim by the speaker and checked against other sources. The full transcripts are kept whole in the Vault (sources SRC-007A to SRC-007D).",
        "The short answer: the summit did agree a text, the Doral Declaration, but not all members signed it. Brazil did not sign and South Africa was not invited. It is the second G20 in a row whose leaders' text went out without all members. The text is about energy security, growth and voluntary rules for artificial intelligence (AI). It says nothing about climate, Ukraine, Gaza, Iran or the dollar.",
        "The Desk graded 78 claims that it chose to check. About one in four was confirmed in full and about one in three was partly right. About one in eight was contradicted. The clearest misses were big round numbers: an oil price on the wrong date, a share of world oil reserves far too high, and more oil said to pass through Hormuz than before the war. These counts describe the claims checked. They are not a score of any leader.",
        "Leaders talked a lot about energy and not at all about the dollar. Oil itself is calmer than the speeches. US interest rates are going up, not down, and Malaysia's exports are booming on AI chips while a US tariff decision comes in the first months of 2027.",
    ],
}

g_summit = {
    "id": "r24-summit", "nav": "What was agreed", "eyebrow": "Round 24, lane R24A",
    "title": "What the Miami summit agreed, and who did not sign",
    "intro": "A summit produces three kinds of thing: texts that were signed, promises that were spoken, and ideas that were floated. This section keeps them apart.",
    "items": [
        item(1, "H0", "confirmed", 85, "What did the G20 agree in Miami, and who leads it next?", [
            "One main text, the Doral Declaration of 15 December 2026. The G20 has 21 members (19 countries, the European Union and the African Union). 19 of them endorsed it. Brazil came but did not sign. One news report says its government called the text \"a G36 text\" because 17 guest countries also signed. South Africa, a founding member, was not invited, after a decision by President Trump on 26 November 2025. It is the second G20 in a row whose leaders' text went out without all members: in Johannesburg in 2025 the text was adopted while the US stayed away, as reported by CBS News and Dawn.",
            "What the text says, in plain words: energy security is \"fundamental\", countries should keep oil reserves and may use nuclear power, and ships need safe passage through the Strait of Hormuz, the Bab al-Mandab and the Black Sea. It supports clean cooking, secure supplies of critical minerals \"respecting national sovereignty\", faster treatment of poor countries' debts, and action on crime and \"all forms of illicit financial flows\".",
            "What it leaves out matters as much: climate, the Paris Agreement, Ukraine, Gaza, Iran, tariffs, the World Trade Organization and the dollar are not mentioned. The only currency line repeats an old 2021 promise by finance ministers on exchange rates. Brazil's President Lula said it was the first G20 in 18 years to ignore climate. The text indeed has no climate words. The Desk did not check the 18-year count. France's President Macron raised currency problems, trade rules that reach across borders, and giving more of the IMF's reserve asset (special drawing rights) to Africa. Italy's Prime Minister Meloni asked for joint seizure of criminal money across borders, including crypto. The text names neither.",
            "Signed is not the same as binding. The Declaration has no enforcement. It is a political statement of what most members want to be seen agreeing on.",
            "The United Kingdom holds the presidency in 2027, with the leaders' summit in Manchester on 27 and 28 November 2027. Then Korea in 2028, Mexico in 2029 and Saudi Arabia in 2030, as listed in the Declaration. Andy Burnham became UK Prime Minister in July 2026 after winning a by-election and the Labour leadership. He named three aims, \"trusted AI, universal health, good growth\", a review of poor countries' debts led by former Prime Minister Gordon Brown, and a hoped-for \"Manchester Compact\" on AI. The UK government's own page confirms AI at the top and that \"humans must always retain control\". The rest is in his speech only so far.",
            "India's Prime Minister Modi proposed cheaper money transfers between countries (\"G20 FAST\") and fairer credit ratings (\"G20 FAIR\"). These are proposals, not in the text. If the UK picks up FAST in 2027, payment rails become a G20 topic again.",
        ], "A split G20 is weaker as a rule-maker. A UK presidency that leads on debt and AI safety may pull it back toward full agreement, or show that the split is lasting.",
           "Nothing in the text changes a tariff, a price or a payment rule. The UK's first work plan in early 2027 will show whether debt relief rules and a remittance track are on the agenda.",
           "Most leaders signed a short statement about energy, growth and AI. Two members did not sign (Brazil came, South Africa was not invited), and climate was left out. Next year's host is the UK."),
        item(2, "H1", "confirmed", 80, "What did they agree about AI, and is any of it binding?", [
            "The Declaration has no enforcement for AI. It uses the words \"Super Intelligence\" (SI) \"out of respect for the Presidency\", in place of artificial intelligence. It supports human-centric technology, \"safe, secure, and trustworthy\" use, intellectual property for creators, and \"voluntary international cooperation\". The words \"guardrails\", \"frontier\" and \"incident\" are not in it.",
            "The UK's Prime Minister Burnham listed four points he wanted, and all four are in the text. The \"White House Accords\" he named are the White House Accord on Super Intelligence of 29 September 2026, signed by six large AI firms. Its own supporters call it voluntary. The \"Carolina Principles\" that several leaders praised were adopted by G20 ministers on 2 September. Leaders \"encouraged\" their use.",
            "China runs a separate track. Its World AI Cooperation Organization was founded in Shanghai on 16 July 2026 by 29 countries, including Russia and Brazil. Whether Malaysia joined was not found. President Xi said China and the US have \"an AI dialogue\". Both sides say so, but there is no text or date.",
            "Two leaders gave warnings with dates. Finland's President Stubb predicted \"an AI catastrophe in one form or another\" within six months. That is a prediction, and the Desk turned it into a narrower test it can score (see the predictions table). Italy's Prime Minister Meloni and Australia's Prime Minister Albanese pointed to real events: a 2 December warning by the US National Security Agency that AI found weaknesses in some encryption in use today, and large break-ins at an Australian supermarket chain and Australia Post that a minister linked to AI tools.",
            "On jobs, Italy's Prime Minister Meloni said the feared mass job loss \"has not happened yet, but the challenge will be profound\". Argentina's President Milei said such fears were wrong before. Singapore's Prime Minister Wong spoke of workers' concerns about jobs being disrupted. In the US, the share of business income paid to workers fell to 52.7% in the third quarter of 2026, the lowest in the series (US Bureau of Labor Statistics). The Desk has not shown that AI caused that fall.",
        ], "Two AI rulebooks are forming, one led by the US with voluntary pledges, one led by China with a new body. Neither has teeth yet.",
           "Expect voluntary codes, not laws, for now. Cyber risk is the near-term cost: banks and payment firms are being told to upgrade encryption.",
           "No new AI law came from Miami. Reports now link some online attacks to AI tools, so guard your passwords and bank logins."),
        item(4, "H1", "plausible", 75, "How much of what leaders said holds up, among the claims the Desk checked?", [
            "The Desk graded 78 claims across two research tracks, using five grades: confirmed, partly confirmed, contradicted, not found, and opinion or plan. Two claims were checked by both tracks, and three have mixed grades. Of those graded, about 27% were confirmed in full, about 36% partly right, about 12% contradicted, about 9% not found and about 13% opinion or plan. The rest have mixed grades.",
            "How the claims were chosen matters. The Desk graded the claims it chose to check, mostly numbers about money, energy and security. The host, President Trump, spoke most and was checked most: 32 of the 78 graded rows are his claims. Many numbers from other leaders were not checked this round, and the claims table lists some of them. So these counts describe the claims checked. They are not a score of any leader.",
            "Some leaders spoke in their own language. The English here is the live interpretation in the White House video. The Desk checked the original language only for President Lula's oil price, which Brazilian press reported in the same words. For the others, a slip may be the speaker's or the interpreter's.",
            "The pattern: leaders were mostly right in direction and often off in size or date. US pump prices did fall a lot, but by about 25%, not 28%. US growth was 4.3%, not 4.4%. Part of the prisoner exchange happened, 1,002 people each side, with more planned.",
            "The clearest misses: an oil price placed on the wrong date (next section), and US and Venezuelan reserves called \"52% of world oil\" when Venezuela alone holds about 17% to 20%. To reach 52% the US would need to hold more than a third of world reserves, far above any published figure. Another was more oil said to pass through Hormuz than before the war, when Gulf oil exports were about 28% below pre-war (IEA) and ship crossings about 80% fewer (UKMTO). Germany's Chancellor Merz was heard, in the English interpretation, to say the EU would sign a trade deal with China \"the day after tomorrow\". No such signing was found. The EU signed with India two days later. The German original was not checked.",
            "A rule for readers: check the numbers in every speech, whoever gives it, whether it praises a government's own year or names a rival's failure.",
        ], "Summit speeches are a weak source for numbers and a good source for intentions.",
           "Use speeches to learn what a government wants. Use statistics offices and markets to learn what happened.",
           "Numbers in speeches are often rounded. Trust the direction more than the number."),
    ],
}

g_tension = {
    "id": "r24-tension", "nav": "Tension map", "eyebrow": "Round 24, lane R24A",
    "title": "The tension map on 23 December 2026",
    "intro": "Where the risks stand after the summit. Each line says what is done, what is only announced, and what is only hoped.",
    "items": [
        item(5, "H1", "partly confirmed", 70, "Is there a ceasefire in Ukraine?", [
            "Not a general one. Russia's Defence Ministry announced three 48-hour pauses on 14 December, ordered by President Putin: from 23:01 Kyiv time on 23 December to 25 December, then over New Year and over Orthodox Christmas (5 to 7 January). Ukraine's President Zelensky said Kyiv supports them. When this was written, the first pause had not started. On 23 December Russian strikes on Kyiv killed 7 people, as reported.",
            "President Trump called the Christmas pause \"a complete ceasefire\" from 24 to 26 December. The Russian text is a 48-hour pause with a request that Ukraine do the same. Past holiday pauses ended with each side accusing the other of thousands of violations.",
            "The prisoner exchange is real but not finished. President Trump spoke of about 3,400 people (about 1,700 each side). 1,002 from each side (2,004 in all) were exchanged in Belarus on 15 and 16 December, with US envoys present. About 700 more each side are planned before the end of the year.",
            "A prediction market, Polymarket, gave a general ceasefire by 31 March 2027 a 15.5% chance on 23 December, up from 13.5% on 2 December. The Desk's earlier prediction on this question (P23-04, Round 23) says 12% and stays as it is. The holiday pauses do not count.",
        ], "Pauses and swaps build some trust but do not change the war's money side: sanctions, frozen assets and energy routes stay as they are.",
           "War conditions are the base case through the first quarter of 2027. A real ceasefire would lower energy risk in Europe.",
           "Short pauses, a big prisoner swap, no peace yet."),
        item(6, "H1", "plausible", 70, "What is happening with Iran, Hormuz and Gulf oil?", [
            "The US naval blockade of Iran's ports has been back in force since 14 July 2026, by the dates on a Wikipedia page built from military and wire reports. It first began on 13 April, was lifted after a deal in June, and came back a month later. On 10 December the International Monetary Fund (IMF) was reported to say that Iran's oil exports by sea are zero. Some oil still moves by land through Iraq, according to the consultancy FGE.",
            "Far fewer ships cross the Strait of Hormuz: about 80% fewer than before the war in the week of 10 to 16 December, by the count of the UK's maritime trade office (UKMTO). Oil volume fell less: Gulf oil exports in November were about 28% below pre-war, according to the International Energy Agency (IEA). Either way, President Trump's claim that more oil went through Hormuz than before the war is contradicted.",
            "Attacks continue. Saudi Arabia said an attack on its Jazan refinery on 26 November killed a worker and stopped work there. On 20 December the Saudi-led coalition said a drone from the Houthi movement in Yemen hit a gas plant in Jeddah. One press count, seen only in a search summary, put Iranian strikes on commercial ships at 23 in December so far.",
            "Two markets run side by side. Official barrels move through Hormuz under escort. Iranian oil that still moves goes by land through Iraq, and Venezuela's oil moves under US licences with little public detail. The Desk looked at the IMF, FGE and CFR reports and could not size the hidden part.",
            "Producers framed energy security their own way. Saudi Arabia's Foreign Minister, Prince Faisal bin Farhan, said it \"cannot be achieved through an abundance of production\" and needs protected sites and sea lanes. Russia's Foreign Minister Lavrov asked that pipelines be \"reliably protected against sanctions\". These are their views.",
            "On 22 December President Trump met Israel's new Prime Minister, Gadi Eisenkot, and said he was \"not looking for anything immediate\" on Iran. Polymarket gave an end to the blockade by 31 December a 1.7% chance. The Desk gives 15% for an end by 31 March 2027.",
        ], "The Gulf is the biggest live risk for oil and shipping. The US is using naval and financial power together.",
           "Insurance and freight costs on Gulf routes stay high. A second source of supply matters for any firm that relies on Gulf fuel.",
           "Iran's oil is cut off by sea, far fewer ships cross Hormuz, and attacks go on. That keeps fuel prices jumpy."),
        item(7, "H1", "plausible", 70, "What else moved: Israel, Venezuela, Turkiye and the Caucasus?", [
            "Israel has a new Prime Minister. Gadi Eisenkot, a former army chief, was sworn in on 10 December 2026 with a minority government, ending Benjamin Netanyahu's term. He has backed the US 20-point plan for Gaza.",
            "Venezuela: the US captured Nicolas Maduro on 3 January 2026, and the US Treasury now licenses business with Venezuela's state oil firm. Venezuela exported about 969,000 barrels a day in November, about half to the US. President Trump's claim that US and Venezuelan oil together are \"52% of world oil\" is contradicted: the US would need over a third of world reserves. His \"65 billion barrels\" was not found in any source.",
            "The \"Trump Route\" deal for a trade corridor through the South Caucasus was signed on 15 December by the US, Armenia, Azerbaijan, Kazakhstan, Uzbekistan and Turkiye. The signed text promises \"best efforts\" only. The money pledge and the freight tonnage were spoken at the signing, not written in the text, and Uzbekistan's own freight figure was much smaller.",
            "Turkiye: President Trump said its F-35 fighter jets are \"all set to go\" and that its Russian S-400 missile problem is \"solved\". US sanctions from 2020 are still in force. Under the US defence law for fiscal year 2020, the US must certify to Congress that Turkiye no longer has the S-400, then wait 90 days. Indonesia denies a report that it would buy them. Polymarket, in a thinly traded market, gave Turkiye's return to the F-35 program by mid-2027 a 36% chance.",
        ], "Several announcements were bigger in the room than on paper. The pattern: a signed frame, with money and dates left for later.",
           "Corridor and arms deals are plans until a law, a licence or a payment appears.",
           "New leader in Israel. Big promises on trade routes and jets, but the paperwork is not done."),
        item(8, "H1", "confirmed", 75, "What about Ebola and AI-linked cyberattacks?", [
            "The Ebola outbreak in the Democratic Republic of the Congo (DRC) is the largest ever in that country. The European Centre for Disease Prevention and Control (ECDC) counted 13,392 confirmed cases and 6,710 deaths by 15 December. The African Union chair said \"more than 13,000\" cases, which is right, and \"5,000 deaths\", which is below the latest ECDC count. Counts differ by date and definition: the World Health Organization (WHO) had 5,678 deaths on 17 November. He also said \"since 16 June\", but WHO dates it from 15 May. It is not the worst in history: West Africa in 2014 to 2016 had more. There is no approved vaccine or treatment for this strain.",
            "Cases rose by about 1,800 in four weeks to mid-December. The Desk gives 90% that the count passes the West African confirmed total (15,227) by 31 March 2027.",
            "Cyber risk moved from talk to events in December. On 2 December the US National Security Agency and eight tech firms warned that AI had found weaknesses in \"some cryptography currently in use\", while saying there is no immediate threat. Australia's Woolworths and Australia Post were broken into in early December, and a minister linked AI tools to both. No technical report was seen. Canada said government data was stolen in an AI-assisted attack. Canada's Prime Minister Carney said attacks rose \"tenfold\". That is his estimate, with no published data.",
        ], "Health and cyber shocks are now part of the risk picture next to wars and tariffs.",
           "Encryption upgrades are coming in 2027. OpenAI and Anthropic said they will move to post-quantum encryption in the first half of 2027.",
           "The Ebola outbreak is still growing. Reports now link some online attacks to AI tools, so guard your passwords and bank logins."),
    ],
}

g_money = {
    "id": "r24-money", "nav": "Oil, growth, rates", "eyebrow": "Round 24, lane R24B",
    "title": "Oil, growth and interest rates: the numbers behind the speeches",
    "intro": "This section prints only the few prices that carry an argument. Every other reading, with its trading place, session and source, is kept in the Vault price table (74 rows for this round).",
    "items": [
        item(9, "H1", "contradicted", 85, "Was oil really at $117 during the summit?", [
            "No. Brazil's President Lula said Brent crude reached that level on 14 December. That day the Brent futures contract on the ICE exchange in London settled at $84.78. Two reports agree, and the US Energy Information Administration's spot price was close to it. In the English interpretation he first said November, then December. Neither date had a price near that level. The nearest real number is 30 October, when an expiring contract settled just above it. Brazilian press reported the same words, so it is not only a transcript error.",
            "Since then: Brent fell to its lowest settle since August on 15 December, then rose again after a run of tanker attacks, to settle at $93.90 on 22 December (the February contract, from a weaker source, with a second reading 4 cents lower). Before the war, on 27 February, the EIA's Brent spot price was about $71, so President Lula's pre-war figure was close. About half of the war premium has left futures prices.",
            "The case for lower prices: the IEA still expects more oil than the world needs in 2027, and the US Energy Information Administration expects Brent to average $85 next year. The case for higher prices: Gulf exports stay well below pre-war, and attacks on ships go on.",
            "Lesson from the Vault: the word \"Brent\" covered very different prices in the same three months. The paper futures price and the price of real barrels loaded on ships were far apart in October, and different contract months gave different numbers. That is why the Desk records where, when and what kind of price each reading is in the Vault price table, and prints only the few that carry the argument. The Desk did not look for trading footprints before the tanker attack news this round.",
            "Re-check of a Round 20 decision: removing the old front-page line on a much higher Brent price still holds. In the Vault price table, the 16 November settle (P20-003) confirms the 9 November settle (P20-001) from a second outlet, and a 20 November reading (P20-005) confirms it again. See the Vault price table for the figures.",
        ], "About half of the war premium has left futures prices. The rest, and the physical risk, remain. One week of tanker attacks still moves Brent by about a tenth.",
           "A leader's oil number is a weak base for a budget. A dated settlement price is a better one, and swings of 10% in a week are possible while the Gulf stays tense.",
           "Oil is cheaper than the October peak but still jumpy. Speakers often quote the wrong date."),
        item(10, "H1", "partly confirmed", 80, "Are US fuel prices and growth as strong as claimed?", [
            "Partly. President Trump said pump prices fell \"almost 28%\" and that the most common price is under $3. The US Energy Information Administration's weekly average fell about 25% from the 2026 high in May to 14 December, and stood at $3.324 a gallon on 21 December.",
            "A report from about 1 December said 2.99 dollars was the most common price at single stations, but most drivers still pay more. Growth is strong. The US Bureau of Economic Analysis said on 23 December that the economy grew at a 4.3% yearly rate in the third quarter of 2026. The 4.4% figure is the average of two measures of the economy, not the main one. Spending on equipment rose about 22%, not 29%, and the AI build-out drives it: computer and data equipment rose much faster.",
            "Russia's President Putin said world AI investment is about 2.75 trillion dollars in 2026 and might pass four trillion in 2027. Gartner's forecast of 12 November gives about the same: 2.746 trillion in 2026 and 4.05 trillion in 2027 (Gartner release, checked on its own page on 24 December 2026). Corrected in Round 25: this line first compared him with an older Gartner forecast from September.",
        ], "The US is growing fast on AI spending. That keeps the dollar strong and US rates high.",
           "A strong US economy is good for exporters to the US, but it keeps borrowing costs high everywhere.",
           "US growth is real and strong. Pump prices fell, but not as far as claimed."),
        item(11, "H1", "confirmed", 90, "Are interest rates going up or down?", [
            "Up. The US Federal Reserve (the Fed) raised its target range to 4.00% to 4.25% on 9 December 2026, by a vote of 12 to 0. It was the second rise of 2026, and the statement said \"inflation remains elevated\". At the summit President Trump said the Fed should cut. That is an opinion. The Fed raised.",
            "The statement started no long-end bond buying. Separately, on 11 December the New York Fed restarted buying short-term Treasury bills, about $10 billion over a month, to keep bank reserves ample (as reported). So the Fed raised rates and added to its holdings of bills in the same week.",
            "Japan's central bank raised its rate to around 1.5% on 18 December. Malaysia's central bank, Bank Negara Malaysia, has held its rate at 2.75% since July 2025, and its next decision is on 21 January 2027.",
            "The dollar is described as near a 21-month high. The ringgit weakened from about 4.04 per dollar in early November to about 4.18 on 21 December, as reported by the national news agency Bernama. On 21 December a cabinet change named a new Finance Minister, also as reported by Bernama.",
            "The Fed's next decision is on 27 January 2027, after a meeting on 26 and 27 January. Two prediction markets, Kalshi and Polymarket, put a rise at about 88% on 23 December. The Desk says 75%: the December statement gave no signal for January, core consumer prices rose only 0.2% in November, and a rise at two meetings in a row would be faster than the pace of 2026 so far.",
        ], "Rising rates in the US and Japan pull money toward them. That is the squeeze emerging market leaders described in Miami.",
           "Borrowing costs are likely to stay high through early 2027, and the ringgit may weaken further if the Fed keeps raising.",
           "Interest rates are going up in the US and Japan. Loans may not get cheaper soon."),
        item(12, "H2", "partly confirmed", 70, "Is a new debt crisis coming, as some leaders warned?", [
            "The numbers behind the warnings are mostly right. Canada's Prime Minister Carney said governments run deficits of about 5% of world output. The IMF confirms that. He said world debt is over 100% of output. Government debt alone is about 95%, and all debt together is about three times world output (the Institute of International Finance, IIF).",
            "Germany's Chancellor Merz said debt is higher than in 2008 and \"the next financial crisis will come\". The IIF counts a record 372 trillion dollars of debt at the end of September. But measured against the size of the world economy, total debt is lower than its 2021 peak, because inflation made economies bigger. The crisis warning is his opinion.",
            "Indonesia's President Subianto said 82 billion dollars left emerging markets in March. One data set shows that, another shows less. Brazil's President Lula said investment into poorer countries is at its lowest since 2005. The UN trade body UNCTAD says it rose in 2025 and early 2026, so that is contradicted. A narrower measure, announced new projects, did fall by more than a fifth.",
            "Kenya's President Ruto said guarantees could cut his country's borrowing cost from about 10% to 4%. Kenya does pay 8% to 10% today. The 4% is a plan. He also proposed an African credit rating agency, and using about 4 trillion dollars of African savings (pensions, insurance and central bank deposits) in place of costly foreign debt. These are his figures and were not checked.",
        ], "Debt is high and expensive, but no leader showed a trigger. Rising US rates are the pressure point.",
           "Countries and firms that borrow in dollars face the most strain in 2027.",
           "Debt is high around the world, but nothing broke this month."),
        item(19, "H1", "plausible", 65, "What does Miami say about energy, AI and the dollar?", [
            "Leaders talked a lot about energy and not at all about the dollar. The text puts oil reserves, nuclear power and safe sea lanes into a G20 text, but its only currency line repeats a 2021 promise on exchange rates. Money moved the usual way: foreign governments held more US government bonds in October, not fewer (US Treasury data), and the dollar is described as near a 21-month high.",
            "Energy as the base of AI was said plainly. The European Commission President, Ursula von der Leyen, said nations that want to lead in AI \"will first need to secure reliable electricity supply\". Spain's Prime Minister Sanchez said countries should keep the value of their energy \"at home, in terms of compute power\". These are views, not checked facts.",
            "Part of the AI build-out is paid for with borrowed money. The IIF counts more than 540 billion dollars of AI-related company bonds this year, more than double last year. Brazil's President Lula warned that an AI bubble \"may be forming\". That is his opinion. Malaysia's electronics exports more than doubled in November. In the US, workers' share of business income is the lowest in the series. The Desk has not shown that AI caused this.",
            "The Desk's reading: energy is what countries compete for, and the dollar is still what they settle in. Miami showed no step toward energy as money. What would change this view: a summit text on settling energy trade in other currencies, or foreign official holdings of US government bonds falling for several months in a row.",
        ], "Energy security is now a G20 topic. Currency questions were left to finance ministers.",
           "The AI boom runs on power and on dollar credit. Both have prices that move with oil and with US rates.",
           "Leaders compete over energy, but they still count in dollars. That did not change in Miami."),
    ],
}

g_trade = {
    "id": "r24-trade", "nav": "Trade deals", "eyebrow": "Round 24, lane R24B",
    "title": "Trade deals around the summit: signed, spoken or only hoped",
    "intro": "Most deals at the summit were signatures on frames, with tariff rates still open. The dates that matter come from the US tariff process and the US and China truce.",
    "items": [
        item(13, "H1", "partly confirmed", 80, "Which trade deals from the summit are real?", [
            "The US and India signed a deal on 14 December. The US trade office says India promised to buy $500 billion of US energy, aircraft, technology and coal over five years. India describes it as a trade goal for 2030. It is not in force yet, and no US tariff rate is named.",
            "The US and Vietnam signed a joint statement on 14 December that talks are \"substantially concluded\". Vietnam will remove tariffs on almost all US goods. The US rate for Vietnam is not set. It is tied to a wider US investigation.",
            "The EU did not sign with China. Germany's Chancellor Merz was heard, in the English interpretation, to say the EU would \"sign a trade agreement with China\" two days later. No such signing was found. On 16 December the EU signed a large deal with India. The EU also signed with Indonesia (21 November) and Mexico (May), finished talks with Australia, and applies its Mercosur deal for now. Canada finished talks with India on 12 December.",
        ], "The EU is building trade links outside the US tariff wall. The US is signing frames and keeping rates as leverage.",
           "A signed frame is not a tariff cut. What matters for prices and suppliers is whether a deal is in force.",
           "Several deals were signed. Few are in force yet."),
        item(14, "H1", "plausible", 70, "Where do the US and China stand after the dinner?", [
            "President Trump and President Xi had a private dinner of about two and a half hours on 15 December. China's account says the US is \"willing to export more chips to China\" and does not support the views of Taiwan's leader. Taiwan said Beijing was trying to mislead. The White House gave no account of its own.",
            "President Trump said President Xi ordered 250 Boeing planes. That was not found in any Chinese or Boeing statement. Boeing has confirmed a 200-plane commitment from May 2026. China is buying more US soybeans, on track for its yearly pledge. The idea of sending US oil to China to be refined is a plan only. No talks are reported.",
            "The truce runs to 10 January 2027. President Trump said \"we'll extend it\" on 10 December, and China's commerce ministry said on 17 December both sides will extend it. No new end date was found. The Desk gives 50% that a dated notice with an end date of 10 March 2027 or later comes by 11 January.",
        ], "The chip line in China's account matters most. It would change what Malaysian chip plants can ship and to whom.",
           "An extended truce is not certain until a dated notice appears. 10 January is still the cliff.",
           "The two leaders talked about chips and Taiwan. The trade truce is likely to roll on, but it is not signed yet."),
    ],
}

g_malaysia = {
    "id": "r24-malaysia", "nav": "Malaysia", "eyebrow": "Round 24, lanes R24A and R24B",
    "title": "Malaysia's seat",
    "intro": "Malaysia was not at the table. Singapore (ASEAN chair in 2027) and Vietnam (APEC host in 2027) were. Singapore's Prime Minister Wong asked the US, China and other G20 members to take part in ASEAN's energy plans, including the ASEAN power grid, of which Malaysia is part as an ASEAN member, and said Singapore is studying small nuclear reactors. The Netherlands and Australia raised the downing of Malaysia Airlines flight MH17. Malaysia's exposure comes through oil, chips and US tariffs.",
    "items": [
        item(15, "H1", "plausible", 60, "Does oil at today's level help or hurt Malaysia?", [
            "Both, seen from different seats in the same government. The fuel subsidy bill is about RM40 billion in 2026, against RM15 billion in the budget, because pump prices for RON95 are held for drivers. At the same time Petronas, the state oil company, earns more and pays a larger dividend to the government.",
            "Budget 2027 assumes Brent at $85, and today's price is above that plan (see the oil card). One research house estimates each extra dollar a barrel adds about RM1.25 billion a year to the subsidy bill. That is a simple scenario, not an official forecast. The Desk has no matching number for the income side, so it cannot say whether the two balance. A weaker ringgit makes oil dearer in ringgit, which raises both sides.",
            "Malaysia sells oil and gas and also buys crude and fuel. In November it earned more from energy because prices rose, not because it shipped more: crude export volume fell 46% and LNG volume 27%, while refined product exports rose in value. Petronas gains on price but ships less gas. Fuel retailers lose on squeezed margins. Drivers are shielded, so the cost moves to the budget. The full winners and losers table is below.",
        ], "For Malaysia, oil near 90 cuts both ways: more income from Petronas and more spending on subsidies. The Desk has not netted the two.",
           "Firms that buy fuel at market prices (airlines, shipping, plastics) feel the swings. Firms on subsidised fuel do not.",
           "The government pays more to keep petrol cheap, and earns more from Petronas. For drivers, little changes."),
        item(16, "H1", "confirmed", 80, "What do the chip boom and the US tariff plan mean for Malaysia?", [
            "Malaysia's exports rose 75.4% in November 2026 on a year before, driven by electronics and AI chips, the statistics office (DOSM) said on 18 December. Electrical and electronic goods were more than half of all exports, and the US was the largest buyer.",
            "The risk is a US tariff decision. The US proposed on 25 November a new tariff on 14 economies for overcapacity, up to 18% for Malaysia. Comments are due on 5 January 2027, hearings start on 25 January, and final rates are expected in the first quarter of 2027. Reports disagree on whether the 18% is in addition to the 10% Malaysia already pays. The Desk treats that as open until the final notice. Chips are left out of this tariff because they fall under a separate US process (Section 232) with its own rules. Palm oil is exempt.",
            "A separate US rule of 16 November on licences for advanced AI chip exports also names Malaysia. Comments on it close in mid-January.",
            "Neighbours matter. If Vietnam's US rate ends near 18% to 20%, it competes with Malaysia on equal terms. If it stays near 35%, Malaysian plants gain an edge. Indonesia now has signed deals with both the US and the EU, while no EU and Malaysia deal was found.",
        ], "Malaysia is a winner of the AI chip trade and is exposed to one US decision in early 2027.",
           "Exporters to the US can file comments until 5 January. The final rate could be 18% in total, or about 28% if it is added to the 10% already in force.",
           "Malaysia is selling record amounts of chips. A US tariff decision in early 2027 could change that."),
    ],
}

g_score = {
    "id": "r24-score", "nav": "Scorecard", "eyebrow": "Round 24, lane R24C",
    "title": "The Desk's scorecard, and what to watch next",
    "intro": "Predictions written down before the results, now scored. Lower Brier scores are better: 0 is perfect, 0.25 is what a coin toss would get.",
    "items": [
        item(17, "H0", "confirmed", 90, "How did the Desk's earlier predictions do?", [
            "21 predictions came due by 23 December and were scored. The Desk was on the right side of 50% on 17 of them, with a Brier score of 0.137 for this batch. Across all 58 scored so far the Desk's Brier score is 0.124. On the 16 where a market also gave odds, the Desk scored 0.081 and the markets 0.099. One more, the yuan's share of world payments, could not be scored because the source file was blocked.",
            "Right calls: the Fed raised by a quarter point with no dissent, Japan's central bank raised to around 1.5%, Japan did not step in to support the yen, the French Senate passed the budget, S&P moved France's outlook to negative without a downgrade, China extended its mineral export pause (as reported, the official notice was not opened), and Putin did not attend in person (he spoke by video).",
            "The biggest misses: the Desk expected foreign governments, and Japan, to hold fewer US government bonds in October. Both held more. The Desk also expected the France and Germany bond gap to close above 1.5 percentage points on 30 November, and it was lower. These misses point the same way: demand for US and euro government debt held up better than the Desk thought.",
        ], "The Desk's calls on central banks were good. Its calls on selling of US bonds by foreign governments were too bearish.",
           "Foreign demand for US bonds is holding for now. The Desk will weigh that more in the next round.",
           "The Desk got 17 of 21 right. It was too gloomy about foreign buyers of US debt."),
        item(18, "H1", "plausible", 75, "What should we watch in the next three months?", [
            "Dates: the US tariff comments (5 January), the US and China truce cliff (10 January), the US gasoline average on 11 January and Brent on 15 January, comments on the US chip licence rule (mid-January), Malaysia's central bank (21 January), the start of the US tariff hearings (25 January), the Fed (meeting 26 and 27 January, decision 27 January), and the final US rates in the first quarter.",
            "Signs the risk is rising: Brent settles above 100 dollars again (the Desk gives 35% by 31 March), more attacks on Gulf energy sites, the Fed raises again in January, or Malaysia's total US tariff ends above 19%.",
            "Signs the risk is falling: a dated, long US and China extension, the Russian holiday pauses holding and a third prisoner swap, ship traffic through Hormuz returning toward normal, or the UK bringing Brazil and South Africa back to a full G20 text in 2027.",
            "All 11 new predictions, each with a rule for how it will be scored, are in the table below. One draft prediction, a Russia and Ukraine ceasefire by 31 March 2027, was dropped because it repeats P23-04 from Round 23.",
        ], "The first quarter of 2027 is crowded with deadlines that touch trade, energy and rates at once.",
           "5 January, 10 January and the end of January are the dates to mark.",
           "Many decisions land in January. The Desk will score them in the next round."),
    ],
}

# ---- tables
grades = [
    ["Lula (Brazil)", "First G20 in 18 years to ignore climate", "partly confirmed", "No climate, Paris or transition language. The 18-year count was not checked"],
    ["Lula", "Brent reached 117 dollars on 14 December", "contradicted", "ICE Brent settled near 85 that day. 117 was the 30 October settle of an expiring contract. Checked in Portuguese press too"],
    ["Lula", "Brent was 70 dollars before the war", "confirmed", "About 71 to 72 in late February, so rounded down"],
    ["Lula", "Investment into poorer countries is at its lowest since 2005", "contradicted", "UNCTAD: rose 2% in 2025 and 8% in early 2026. A narrower measure, announced new projects, fell by more than a fifth"],
    ["Trump (US)", "Pump prices fell almost 28%", "partly confirmed", "EIA: about 25% from the 2026 high"],
    ["Trump", "US growth 4.4%", "partly confirmed", "BEA: 4.3%. 4.4 is the average of two measures"],
    ["Trump", "More oil went through Hormuz than before the war", "contradicted", "UKMTO: ship crossings about 80% fewer than before the war. IEA: Gulf oil exports about 28% lower"],
    ["Trump", "US and Venezuela hold 52% of world oil", "contradicted", "Venezuela alone holds about 17% to 20% of proven reserves. The US would need over a third"],
    ["Trump", "Holiday ceasefire 24 to 26 December, complete", "partly confirmed", "Russia announced 48-hour pauses, the first from 23:01 on 23 December, Kyiv time"],
    ["Trump", "Prisoner exchange of 3,400", "partly confirmed", "2,004 exchanged on 15 and 16 December, about 1,400 more planned"],
    ["Trump", "Xi ordered 250 Boeing planes", "not found", "Not in China's account or Boeing's statements"],
    ["Trump", "Turkiye's F-35s all set to go", "opinion or plan", "Sanctions in force, a certification to Congress is still needed"],
    ["Trump", "Kazakhstan and Uzbekistan pledge money and 11 million tonnes a year", "partly confirmed", "Spoken at the signing, not in the signed text"],
    ["Merz (Germany)", "EU signs a trade deal with China in two days", "contradicted (as interpreted)", "No signing found. EU and India signed on 16 December. Merz spoke German, and the German original was not checked"],
    ["Merz", "Jamie Dimon spoke of Pearl Harbor on AI", "not found", "Reported only by Merz himself"],
    ["Putin (Russia)", "World AI investment about 2.75 trillion dollars in 2026", "confirmed", "Gartner, 12 November: 2.746 trillion in 2026 and 4.05 trillion in 2027 (re-graded in Round 25, Gartner page checked 24 December 2026)"],
    ["Costa (EU)", "The war cost Europe an extra 127 billion in energy imports", "confirmed", "The Commission President gave the same figure on 3 November. It is the EU's own estimate and the Commission text was not opened"],
    ["Carney (Canada)", "Global deficits about 5% of world output", "confirmed", "IMF Fiscal Monitor, April 2026"],
    ["Subianto (Indonesia)", "82 billion dollars left emerging markets in March", "partly confirmed", "OECD data agree. The IIF counted less"],
    ["Ndayishimiye (African Union)", "Ebola: over 13,000 cases and 5,000 deaths", "partly confirmed", "Cases right (13,392 confirmed). Deaths below the latest ECDC count of 6,710. WHO had 5,678 on 17 November. Counts differ by date and definition"],
    ["Meloni (Italy)", "US agencies and tech firms warned AI found flaws in encryption in use", "confirmed", "NSA statement of 2 December"],
    ["Albanese (Australia)", "AI-enabled attacks hit a supermarket chain and the postal service", "partly confirmed", "Woolworths and Australia Post were breached in early December. A minister linked AI tools to both. No technical report seen"],
    ["Stubb (Finland)", "An AI catastrophe within six months", "opinion or plan", "A prediction. The Desk will score a narrower event in June 2027, not his exact words"],
    ["Burnham (UK)", "The text covers human-centric, safe, creators' rights and voluntary AI cooperation", "confirmed", "All four are in the Declaration"],
    ["Lula", "Global temperature passed two degrees above pre-industrial levels in the last month", "not checked this round", "Queued for the next round"],
    ["Lula", "More than 3,000 billionaires in the world", "not checked this round", "Queued for the next round"],
    ["Wright (US)", "The US is the world's largest exporter of LNG, LPG and refined oil products", "not checked this round", "Queued for the next round"],
    ["Wright", "The US added over 75GW to its power grid this year, a record", "not checked this round", "Queued for the next round"],
    ["Sanchez (Spain)", "Wholesale electricity prices have gone down dramatically in Spain", "not checked this round", "Queued for the next round"],
    ["Lavrov (Russia)", "Russia has never reneged on any of its contracts", "not checked this round", "Queued for the next round"],
    ["Trump", "Iran leads the world in inflation", "not checked this round", "Queued for the next round"],
]

timeline = [
    ["2026-04-13", "US naval blockade of Iran's ports begins", "Gulf", "news"],
    ["2026-07-14", "Blockade back in force after a June pause", "Gulf", "news"],
    ["2026-07-16", "China's World AI Cooperation Organization founded by 29 countries", "Shanghai", "news"],
    ["2026-09-02", "G20 ministers adopt the Carolina Principles on new technology", "Chapel Hill, US", "official"],
    ["2026-09-29", "White House Accord on Super Intelligence signed by six AI firms (voluntary)", "Washington", "news"],
    ["2026-11-25", "US proposes overcapacity tariffs on 14 economies, up to 18% for Malaysia", "Washington", "official"],
    ["2026-12-02", "US security agency warns AI found weaknesses in some encryption in use", "Washington", "official"],
    ["2026-12-09", "Fed raises rates to 4.00% to 4.25%, 12 to 0", "Washington", "official"],
    ["2026-12-10", "Gadi Eisenkot sworn in as Israel's Prime Minister", "Jerusalem", "news"],
    ["2026-12-11", "New York Fed restarts buying short-term Treasury bills to keep bank reserves ample (as reported)", "New York", "news"],
    ["2026-12-14", "G20 day 1 at Doral. Putin and Saudi Arabia's crown prince speak by video. US and India sign a deal. US and Vietnam joint statement. Russia announces three holiday pauses", "Miami", "official and news"],
    ["2026-12-15", "Doral Declaration (19 of 21 members, Brazil does not sign). Trump Route declaration signed. UK takes the 2027 presidency. Trump and Xi dinner", "Miami", "official"],
    ["2026-12-15 to 16", "Russia and Ukraine exchange 1,002 prisoners each", "Belarus", "news"],
    ["2026-12-16", "EU and India sign a trade deal", "Brussels", "official"],
    ["2026-12-18", "Bank of Japan raises its rate to around 1.5%. DOSM: Malaysia's November exports up 75.4%", "Tokyo, Putrajaya", "official"],
    ["2026-12-20", "Saudi-led coalition says a Houthi drone hit a Jeddah gas plant", "Jeddah", "news"],
    ["2026-12-22", "Trump meets Eisenkot. Brent rises after tanker attacks", "Florida, London", "news"],
    ["2026-12-23", "First Russian holiday pause due from 23:01 Kyiv time", "Ukraine", "official"],
]

seat = [
    ["Gulf states that ship through Hormuz", "states and state-owned firms", "mixed", "higher price, but Gulf exports about 28% below pre-war in November", "IEA December report, via Oil and Gas Journal"],
    ["Iran", "state", "loses", "seaborne oil exports zero under the blockade, some oil moves by land through Iraq", "IMF on 10 December as reported (Wikipedia), FGE via OilPrice"],
    ["Venezuela", "state and state oil firm", "mixed", "exports about 969,000 barrels a day in November, about half to the US under US licences", "Reuters via BOE Report, CFR via a search summary"],
    ["Russia", "state and state-owned firms", "not measured", "sells under sanctions. Its Foreign Minister asked that pipelines be protected from sanctions", "Transcript SRC-007B. Export income not checked this round"],
    ["US oil and gas producers", "private firms", "gain", "high prices and record US output", "EIA"],
    ["Brazil", "state and state oil firm", "mixed", "extra oil revenue of about R$67.5 billion against fuel support of R$75 billion to R$85 billion", "Brazil's finance and planning ministries, November 2026"],
    ["EU importers", "states, firms, households", "lose", "an extra 127 billion euros of import costs by early November (EU estimate)", "European Commission President, 3 November"],
    ["Malaysia, the budget", "state", "mixed, net not measured", "Petronas dividend RM27 billion in 2026 against a fuel subsidy bill of about RM40 billion. The income side has no published sensitivity", "Budget 2027"],
    ["Petronas", "state-owned firm", "gain", "higher prices, but LNG export volume down 27% in November", "DOSM, Petronas interim report"],
    ["Refiners", "firms", "mixed, likely gain on diesel", "US diesel stays well above gasoline, which points to wide diesel margins. The Desk did not measure refining margins", "EIA weekly prices (Vault P24-063, P24-064)"],
    ["Malaysian fuel retailers", "listed firms", "lose", "squeezed margins, Petronas Dagangan third-quarter profit down 22%", "NST, The Star"],
    ["Malaysian drivers", "households", "shielded", "RON95 price held, cost moved to the budget", "Budget 2027"],
    ["US drivers", "households", "lose less now", "pump prices down about a quarter from the May high, still above a year ago", "EIA"],
    ["Airlines and truckers", "firms", "lose", "diesel and jet fuel still high", "EIA, AAA"],
    ["Tanker owners and insurers", "firms", "mixed", "war-risk costs up on Gulf routes", "Reuters via Pipeline and Gas Journal"],
    ["Central banks", "public bodies", "lose room to cut", "Fed and Bank of Japan raising, Bank Negara on hold", "Fed, Bank of Japan, Bank Negara"],
    ["Traders long Brent", "financial firms and funds", "gain on attacks, lose on surplus news", "Brent fell 29% from 30 October to 15 December, then rose 13% in a week", "ICE settles in the Vault price table"],
    ["Traders short Brent", "financial firms and funds", "the mirror image", "gain if the IEA's expected 2027 surplus shows up, lose on each tanker attack", "IEA, ICE settles in the Vault price table"],
]

# Desk 45 to 75 on P24-10 after the court's own read of both venues (RT-03). P24-02 dropped as a repeat of P23-04 (VF-02, RT-32).
prereg = [
    ("P24-01", "The third stage of the Russia and Ukraine prisoner exchange (at least 300 per side) takes place", "2026-12-31", 60, None, None,
     "YES if Ukraine's Coordination Headquarters, President Zelensky or Russia's Defence Ministry reports at least 300 prisoners per side handed over in one or more swaps dated 17 to 31 December 2026, Kyiv time. Exchanges of bodies do not count. Reports published by 7 January 2027 count.", "R24A"),
    ("P24-03", "The US announces the end of the naval blockade of Iran", "2027-03-31", 15, None, "Polymarket asks only to 31 Dec 2026: 1.7% on 2026-12-23. No March 2027 market found",
     "YES if the White House, the Pentagon or US Central Command states that the blockade of Iranian ports is lifted or suspended, between 23 December 2026 and 31 March 2027, US Eastern time. A pause of less than 7 days announced as temporary does not count. A partial easing for named cargoes (for example food or medicine) does not count.", "R24A"),
    ("P24-04", "The US certifies to Congress that Turkiye no longer has the S-400", "2027-06-30", 25, None,
     "Related, wider question: Polymarket, Turkey rejoins F-35 program by June 30 2027, 36% on 2026-12-23. Thin market (about 13,000 dollars traded on that date, under the Plan 4.1c line). Its rule counts formal entry to the F-35 program, which the Desk reads as needing this certification first, so the market number looks high rather than the Desk number low. Desk kept at 25 because Turkiye has not confirmed giving up the S-400 and Indonesia denies buying it",
     "YES if a certification by the Secretaries of State and Defense to Congress that Turkiye no longer has the S-400, as required by the National Defense Authorization Act for Fiscal Year 2020, is reported by the State Department, the Pentagon, or two of Reuters, AP and Bloomberg, dated on or before 30 June 2027. A waiver, a sale announcement or a sanctions change without that certification does not count.", "R24A"),
    ("P24-05", "A G7 or EU government blames an attack using AI tools for an outage of a critical public service lasting 24 hours or more", "2027-06-15", 30, None, None,
     "Window 15 December 2026 to 15 June 2027. YES if a minister or the national cyber agency of a G7 or EU country says the attackers used AI tools in an attack that caused an outage of power, water, payments, hospitals or air traffic lasting 24 hours or more, in a service used by at least 100,000 people, as published on the government or agency website or reported by Reuters, AP or the BBC. Saying only that AI may have been used does not count. Data breaches without a service outage, and portals taken offline as a precaution, do not count. No qualifying event was found from 15 to 23 December 2026. This is a narrower test than President Stubb's words.", "R24A"),
    ("P24-06", "WHO or ECDC reports more than 15,227 cumulative confirmed Ebola cases in the DRC", "2027-03-31", 90, None, None,
     "YES if a WHO Disease Outbreak News item or an ECDC update with a data cut-off on or before 31 March 2027, published by 15 April 2027, gives a DRC cumulative confirmed count above 15,227.", "R24A"),
    ("P24-07", "ICE Brent front month (the March 2027 contract) settles at 85.00 dollars or more on 15 January 2027", "2027-01-15", 65, None, None,
     "ICE settle for the March 2027 contract, the front month after the February contract expires on 31 December 2026, on 15 January 2027, as reported by ICE, CNBC or Reuters. If no settlement that day, use the next trading day.", "R24B"),
    ("P24-08", "The EIA weekly US regular gasoline average for 11 January 2027 is below 3.300 dollars a gallon", "2027-01-11", 45, None, None,
     "EIA Gasoline and Diesel Fuel Update, US regular retail, the weekly reading dated 11 January 2027 (first print).", "R24B"),
    ("P24-09", "A US and China truce extension with an end date on or after 10 March 2027 is published by 11 January 2027", "2027-01-11", 50, None, None,
     "YES if by 11 January 2027, Beijing time, China's commerce ministry (MOFCOM) or the US Trade Representative publishes a dated notice extending the US and China truce (the pauses that now end on 10 January 2027), with a new end date on or after 10 March 2027. The notice must extend at least China's 24% tariff suspension and the US pause on the Affiliates Rule. A stated length that ends on or after 10 March 2027 counts as an end date. Statements without an end date, an earlier end date, or no notice, resolve NO.", "R24B"),
    ("P24-10", "The Fed raises its target range above 4.00% to 4.25% at its meeting of 26 and 27 January 2027", "2027-01-27", 75, 88,
     "Kalshi KXFEDDECISION-27JAN (rise of 25bp 0.87, rise of more than 25bp 0.02, last trades) and Polymarket Fed Decision in January (25bp rise 0.875, 50bp or more 0.0095), both read by the court on 2026-12-23 at 14:36 UTC through the public APIs. Both venues trade well over 1 million dollars and agree at about 88. The red team's report of Polymarket near 77% for a hold (12 December) is not current. Desk 75, 13 points below, because the December statement gave no signal for January, core CPI rose only 0.2% in November, and a rise at two meetings in a row would be faster than the 2026 pace (September, then December)",
     "Federal Reserve press release for the meeting of 26 and 27 January 2027. YES if the target range is raised above 4.00% to 4.25%.", "R24B"),
    ("P24-11", "Malaysia's December 2026 total exports in ringgit are up 60% or more on December 2025", "2027-01-20", 60, None, None,
     "YES if DOSM's first release of Malaysia External Trade Statistics for December 2026 shows total exports in ringgit up 60.0% or more on December 2025. If the release comes after 20 January 2027, score on that release.", "R24B"),
    ("P24-12", "ICE Brent front month settles above 100.00 dollars on any trading day from 24 December 2026 to 31 March 2027", "2027-03-31", 35, None, "No Brent market found on Polymarket or Kalshi, 2026-12-23",
     "ICE settle of the contract ICE lists as front month on each day (the February 2027 contract until it expires on 31 December 2026, then each next month in turn), as reported by ICE, CNBC or Reuters. On the last trading day of a contract, use the next contract month's settle. Intraday prices and physical spot prices do not count.", "R24B"),
]
venue = {"P24-10": "Kalshi and Polymarket"}

scores = []
for l in open(os.path.join(here, "lanes", "R24C-scores.md"), encoding="utf-8").read().split("## Scores", 1)[1].split("## Unresolved")[0].splitlines():
    p = [x.strip() for x in l.split("|")]
    if len(p) > 6 and re.match(r"P\d", p[1]):
        scores.append([p[1], p[2], p[4].replace("1", "yes").replace("0", "no") if p[4] in ("0", "1") else p[4], p[5][:220]])

extra = [
    {"id": "r24-t-grades", "nav": "Claims checked", "eyebrow": "Round 24 data", "title": "With salt: the claims the Desk chose to check, and what other sources show (counts are not a score of any leader)",
     "cols": ["Speaker", "Claim", "Grade", "What other sources show"], "rows": grades},
    {"id": "r24-t-seat", "nav": "Whose seat", "eyebrow": "Round 24 data", "title": "Oil near 90 dollars: who gains and who loses, each judged from its own seat",
     "cols": ["Actor", "Type", "Gains or loses", "How, and rough size", "Source"], "rows": seat},
    {"id": "r24-t-timeline", "nav": "Timeline", "eyebrow": "Round 24 data", "title": "Timeline to 23 December 2026",
     "cols": ["Date", "Event", "Place", "Source type"], "rows": timeline},
    {"id": "r24-t-scores", "nav": "Scored", "eyebrow": "Round 24 data", "title": "Predictions scored on 23 December 2026",
     "cols": ["Id", "Prediction", "Result", "The fact that decides it"], "rows": scores},
    {"id": "r24-t-prereg", "nav": "New predictions", "eyebrow": "Round 24 data", "title": "New predictions, written down before the results",
     "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
     "rows": [[e, d, str(k), (f"{m} ({venue.get(i, 'Polymarket')})" if m is not None else "none"), r] for i, e, d, k, m, _ms, r, _l in prereg]},
    {"id": "r24-t-glossary", "nav": "Short forms", "eyebrow": "Round 24 data", "title": "Short forms used in this round",
     "cols": ["Short form", "Meaning"], "rows": [
         ["G20", "Group of 20: 19 countries, the European Union and the African Union"],
         ["SI", "Super Intelligence, the term the US presidency used in place of AI"],
         ["ICE", "Intercontinental Exchange, where Brent crude futures trade in London"],
         ["Front month", "The futures contract that expires next"],
         ["EIA", "US Energy Information Administration"],
         ["BEA", "US Bureau of Economic Analysis"],
         ["IEA", "International Energy Agency"],
         ["IIF", "Institute of International Finance"],
         ["UKMTO", "UK Maritime Trade Operations, which counts ships through Hormuz"],
         ["ECDC", "European Centre for Disease Prevention and Control"],
         ["DOSM", "Department of Statistics Malaysia"],
         ["Special drawing rights", "The IMF's own reserve asset, shared out among member countries"],
         ["Section 232", "A US law that allows tariffs for national security reasons, used for chips, steel and some other goods"],
         ["Kalshi, Polymarket", "Prediction markets, where people trade on whether an event will happen"],
         ["Brier score", "A score for predictions: 0 is perfect, 0.25 is a coin toss"],
         ["The Vault", "The Desk's background store: full transcripts, every price reading and every decision with its reasons"]]},
]

data = {"lead": lead, "groups": [g_summit, g_tension, g_money, g_trade, g_malaysia, g_score], "extra": extra}
json.dump(data, open(P("r24_data.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
pre = [{"id": i, "event": e, "date": d, "desk": k, "market": m, "market_source": ms, "resolution_rule": r, "lane": l, "status": "open"}
       for i, e, d, k, m, ms, r, l in prereg]
for n in ("prereg_final.json", "prereg.json"):
    json.dump(pre, open(P(n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---- checks: banned characters and the price diet
PRICE = re.compile(r"(?:US\$|\$|RM ?|€|£|¥)\s?\d|\d+(?:\.\d+)? ?(?:a barrel|per barrel|an ounce|per ounce)|\d[\d,.]*(?: (?:billion|trillion|million))? (?:dollars|euros|ringgit|reais)\b")
txt = json.dumps(data, ensure_ascii=False) + json.dumps(pre, ensure_ascii=False)
bad = [c for c in ("\u2014", "\u2013", ";") if c in txt]
diet = []
for g in data["groups"]:
    for it in g["items"]:
        seen = len(PRICE.findall(" ".join([it["h"], it["q"], it["a"][0]])))
        tot = len(PRICE.findall(json.dumps({k: it[k] for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
        if seen > 2 or tot > 5:
            diet.append((it["id"], seen, tot))
L = ["# Round 24 final (readable copy, after the court)", "", "## " + lead["title"], ""] + lead["paras"]
for g in data["groups"]:
    L += ["", f"## {g['title']}", "", g["intro"]]
    for it in g["items"]:
        L += ["", f"### {it['id']} [{it['s']}, {it['c']}] {it['q']}", ""] + it["a"] + ["", f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}"]
for e in extra:
    L += ["", f"## {e['title']}", "", "| " + " | ".join(e["cols"]) + " |", "|" + "---|" * len(e["cols"])] + ["| " + " | ".join(map(str, r)) + " |" for r in e["rows"]]
open(P("DRAFT_R24_FINAL.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"items {sum(len(g['items']) for g in data['groups'])}, predictions {len(prereg)}, scores {len(scores)}, banned {bad}, price diet over {diet}")
