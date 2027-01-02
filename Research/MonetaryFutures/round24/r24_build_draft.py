"""Build the Round 24 draft: r24_data.json, prereg.json and a readable DRAFT_R24.md.
Usage: python3 -I round24/r24_build_draft.py   (run from the research root)
Sources: lanes R24A (world), R24B (money and prices) and R24C (scores). Only graded, sourced rows are used.
Price diet (PLAN 8.6): at most two prices or money figures in the visible part of a card, five in the whole card."""
import json, os, re

here = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(here, n)


def item(i, h, s, c, q, a, g, b, p):
    return {"id": f"R24-{i}", "mod": False, "h": h, "s": s, "c": c, "q": q, "a": a, "v": {"g": g, "b": b, "p": p}}


lead = {
    "title": "The Miami G20: a split text, loud claims, and a quieter oil market",
    "paras": [
        "The owner shared four White House videos of the Group of 20 (G20) summit at Doral, Miami, on 14 and 15 December 2026, and asked the Desk to update the picture of tensions, worries and the economy, with a pinch of salt. So every number said at the table was treated as a claim by the speaker and checked against other sources. The full transcripts are kept whole in the Vault (sources SRC-007A to SRC-007D).",
        "The short answer: the summit did agree a text, the Doral Declaration, but not all members signed it. Brazil refused and South Africa was not invited. The text is about energy security, growth and voluntary rules for artificial intelligence (AI). It says nothing about climate, Ukraine, Gaza, Iran or the dollar.",
        "Of 78 claims checked, about one in four was confirmed in full and about one in three was partly right. About one in eight was wrong. The wrong ones were mostly big round numbers: an oil price on the wrong date, a share of world oil reserves far too high, an Ebola death count too low. Oil itself is calmer than the speeches. US interest rates are going up, not down, and Malaysia's exports are booming on AI chips while a US tariff decision comes in the first months of 2027.",
    ],
}

g_summit = {
    "id": "r24-summit", "nav": "What was agreed", "eyebrow": "Round 24, lane R24A",
    "title": "What the Miami summit agreed, and who did not sign",
    "intro": "A summit produces three kinds of thing: texts that were signed, promises that were spoken, and ideas that were floated. This section keeps them apart.",
    "items": [
        item(1, "H0", "confirmed", 90, "What did the G20 actually agree in Miami?", [
            "One main text, the Doral Declaration of 15 December 2026. The G20 has 21 members (19 countries, the European Union and the African Union). 19 of them endorsed it. Brazil came but did not sign, and its government called it \"a G36 text\" rather than a G20 one, because 17 guest countries also signed. South Africa, a founding member, was not invited, after a decision by President Trump on 26 November 2025. This is the first time a G20 leaders' text went out without all members.",
            "What the text says, in plain words: energy security is \"fundamental\", countries should keep oil reserves and may use nuclear power, and ships need safe passage through the Strait of Hormuz, the Bab al-Mandab and the Black Sea. It supports clean cooking, secure supplies of critical minerals \"respecting national sovereignty\", faster treatment of poor countries' debts, and action on crime and illicit money flows.",
            "What it leaves out matters as much: climate, the Paris Agreement, Ukraine, Gaza, Iran, tariffs, the World Trade Organization and the dollar are not mentioned. The only currency line repeats an old 2021 promise by finance ministers on exchange rates. Brazil's President Lula said it was the first G20 in 18 years to ignore climate. That part is confirmed by the text itself.",
            "Signed is not the same as binding. The Declaration has no enforcement. It is a political statement of what most members want to be seen agreeing on.",
        ], "A split G20 is weaker as a rule-maker. The texts that matter for money (tariffs, payments, currencies) were not in it.",
           "Nothing in the text changes a tariff, a price or a payment rule. Plan on the trade notices and central bank decisions, not on the Declaration.",
           "Most leaders signed a short statement about energy, growth and AI. Two members were missing, and climate was left out."),
        item(2, "H1", "confirmed", 85, "What did they agree about AI, and is any of it binding?", [
            "Nothing on AI is binding. The Declaration uses the words \"Super Intelligence\" (SI) \"out of respect for the Presidency\", in place of artificial intelligence. It supports human-centric technology, \"safe, secure, and trustworthy\" use, intellectual property for creators, and \"voluntary international cooperation\". The words \"guardrails\", \"frontier\" and \"incident\" are not in it.",
            "The UK's Prime Minister Andy Burnham listed four points he wanted, and all four are in the text. The \"White House Accords\" he named are the White House Accord on Super Intelligence of 29 September 2026, signed by six large AI firms. Its own supporters call it voluntary. The \"Carolina Principles\" that several leaders praised were adopted by G20 ministers on 2 September. Leaders \"encouraged\" their use.",
            "China runs a separate track. Its World AI Cooperation Organization was founded in Shanghai on 16 July 2026 by 29 countries, including Russia and Brazil. Whether Malaysia joined was not found. President Xi said China and the US have \"an AI dialogue\". Both sides say so, but there is no text or date.",
            "Two leaders gave warnings with dates. Finland's President Stubb predicted \"an AI catastrophe in one form or another\" within six months. That is a prediction, and the Desk turned it into a test it can score (see the predictions table). Italy's Prime Minister Meloni and Australia's Prime Minister Albanese pointed to real events: a 2 December warning by the US National Security Agency that AI found weaknesses in some encryption in use today, and large break-ins at an Australian supermarket chain and Australia Post that a minister linked to AI tools.",
        ], "Two AI rulebooks are forming, one led by the US with voluntary pledges, one led by China with a new body. Neither has teeth yet.",
           "Expect voluntary codes, not laws, for now. Cyber risk is the near-term cost: banks and payment firms are being told to upgrade encryption.",
           "No new AI law came from Miami. But AI-assisted hacking is real now, so guard your passwords and bank logins."),
        item(3, "H0", "confirmed", 90, "Who leads the G20 next, and what will they push?", [
            "The United Kingdom holds the presidency in 2027, with the leaders' summit in Manchester on 27 and 28 November 2027. Then Korea in 2028, Mexico in 2029 and Saudi Arabia in 2030, as listed in the Declaration.",
            "Andy Burnham is the UK Prime Minister, but not through a general election. He won a by-election in June 2026 and became Labour Party leader unopposed on 17 July. President Trump's words about a \"big sweeping election victory\" fit the by-election, not a national vote.",
            "Burnham named three aims: \"trusted AI, universal health, good growth\". He also named a review of poor countries' debts led by former Prime Minister Gordon Brown, and a hoped-for \"Manchester Compact\" on AI. The UK government's own page confirms AI at the top and that \"humans must always retain control\". The rest is in his speech only so far.",
            "India's Prime Minister Modi proposed cheaper money transfers between countries (\"G20 FAST\") and fairer credit ratings (\"G20 FAIR\"). These are proposals, not in the text. If the UK picks up FAST in 2027, payment rails become a G20 topic again.",
        ], "A UK presidency that leads on debt and AI safety may pull the G20 back toward full consensus, or show that the split is lasting.",
           "Watch the UK's first work plan in early 2027 for debt relief rules and a remittance track.",
           "Next year's host is the UK. Its leader wants safer AI and help for poor countries in debt."),
        item(4, "H1", "plausible", 75, "How much of what the leaders said holds up?", [
            "The Desk checked 78 claims across two research tracks, using five grades: confirmed, partly confirmed, contradicted, not found, and opinion or plan. About 27% were confirmed in full, about 36% partly right, about 12% contradicted, about 9% not found, and about 13% were opinions or plans. A few claims were checked by both tracks.",
            "The pattern is clear. Leaders were mostly right in direction and often wrong in size or date. US pump prices did fall a lot, but by about 25%, not 28%. US growth was 4.3%, not 4.4%. Most of the prisoner exchange happened, but 1,002 people each side, not 1,700. Each of these is a real event with a rounded-up number.",
            "The clear misses were bigger: an oil price placed on the wrong date (next section), US and Venezuelan reserves called \"52% of world oil\" when Venezuela alone holds about 17% to 20%, more oil said to be going through Hormuz than before the war when traffic is about 80% lower, and an Ebola death count of 5,000 when the European health agency counts 6,710. EU leader Merz said the EU would sign a trade deal with China \"the day after tomorrow\". No such deal was signed. The EU signed with India on that day, so he most likely meant India.",
            "A rule for readers: when a leader praises their own year, check the number. When a leader names a rival's failure, check that too. Both kinds of claim appeared on all sides.",
        ], "Summit speeches are a weak source for numbers and a good source for intentions.",
           "Use speeches to learn what a government wants. Use statistics offices and markets to learn what happened.",
           "Leaders round up. Trust the direction more than the number."),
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
            "The prisoner exchange is real but not finished. Trump spoke of 3,404 people. 1,002 from each side (2,004 in all) were exchanged in Belarus on 15 and 16 December, with US envoys present. About 700 more each side are planned before the end of the year.",
            "A prediction market, Polymarket, gave a general ceasefire by 31 March 2027 a 15.5% chance on 23 December, up from 13.5% on 2 December. The Desk says 12%. The holiday pauses do not count.",
        ], "Pauses and swaps build some trust but do not change the war's money side: sanctions, frozen assets and energy routes stay as they are.",
           "Plan for war conditions through the first quarter of 2027. A real ceasefire would lower energy risk in Europe.",
           "Short pauses, a big prisoner swap, no peace yet."),
        item(6, "H1", "confirmed", 80, "What is happening with Iran, Hormuz and Gulf oil?", [
            "The US naval blockade of Iran's ports has been back in force since 14 July 2026. It first began on 13 April, was lifted after a deal in June, and came back a month later. On 10 December the International Monetary Fund (IMF) said Iran's oil exports by sea are zero. Some oil still moves by land through Iraq.",
            "Shipping through the Strait of Hormuz is far below normal: about 80% lower than before the war in the week of 10 to 16 December, by the count of the UK's maritime trade office. So President Trump's claim that more oil went through Hormuz than before the war is contradicted. Gulf oil exports in November were about 28% below pre-war, according to the International Energy Agency (IEA).",
            "Attacks continue. Saudi Arabia said an attack on its Jazan refinery on 26 November killed a worker and stopped work there. On 20 December the Saudi-led coalition said a drone from the Houthi movement in Yemen hit a gas plant in Jeddah. A report counted 23 Iranian strikes on commercial ships in December so far.",
            "On 22 December Trump met Israel's new Prime Minister, Gadi Eisenkot, and said he was \"not looking for anything immediate\" on Iran. Polymarket gave an end to the blockade by 31 December a 1.7% chance. The Desk gives 15% for an end by 31 March 2027.",
        ], "The Gulf is the biggest live risk for oil and shipping. The US is using naval and financial power together.",
           "Insurance and freight costs on Gulf routes stay high. A second source of supply matters for any firm that relies on Gulf fuel.",
           "Iran's oil is cut off by sea, Hormuz is mostly empty, and attacks go on. That keeps fuel prices jumpy."),
        item(7, "H1", "plausible", 70, "What else moved: Israel, Venezuela, Turkiye and the Caucasus?", [
            "Israel has a new Prime Minister. Gadi Eisenkot, a former army chief, was sworn in on 10 December 2026 with a minority government, ending Benjamin Netanyahu's term. He has backed the US 20-point plan for Gaza.",
            "Venezuela: the US captured Nicolas Maduro on 3 January 2026 and now controls much of the oil trade. Venezuela exported about 969,000 barrels a day in November, about half to the US. Trump's claim that US and Venezuelan oil together are \"52% of world oil\" is contradicted, and his \"65 billion barrels\" was not found in any source.",
            "The \"Trump Route\" deal for a trade corridor through the South Caucasus was signed on 15 December by the US, Armenia, Azerbaijan, Kazakhstan, Uzbekistan and Turkiye. The signed text promises \"best efforts\" only. The money pledge and the freight tonnage were spoken at the signing, not written in the text, and Uzbekistan's own freight figure was much smaller.",
            "Turkiye: Trump said its F-35 fighter jets are \"all set to go\" and that its Russian S-400 missile problem is \"solved\". US sanctions from 2020 are still in force. US law requires a written statement to Congress that Turkiye no longer has the S-400, then 90 days. Indonesia denies a report that it would buy them. Polymarket gave Turkiye's return to the F-35 program by mid-2027 a 36% chance.",
        ], "Several announcements were bigger in the room than on paper. The pattern: a signed frame, with money and dates left for later.",
           "Treat corridor and arms deals as plans until a law, a licence or a payment appears.",
           "New leader in Israel. Big promises on trade routes and jets, but the paperwork is not done."),
        item(8, "H1", "confirmed", 80, "What about Ebola and AI-driven cyberattacks?", [
            "The Ebola outbreak in the Democratic Republic of the Congo (DRC) is the largest ever in that country. The European Centre for Disease Prevention and Control (ECDC) counted 13,392 confirmed cases and 6,710 deaths by 15 December. The African Union chair said \"5,000 deaths\", which is too low, and \"since 16 June\", but the World Health Organization (WHO) dates it from 15 May. It is not the worst in history: West Africa in 2014 to 2016 had more. There is no approved vaccine or treatment for this strain.",
            "Cases rose by about 1,800 in four weeks to mid-December. The Desk gives 80% that the count passes the West African confirmed total (15,227) by 31 March 2027.",
            "Cyber risk moved from talk to events in December. On 2 December the US National Security Agency and eight tech firms warned that AI had found weaknesses in \"some cryptography currently in use\", while saying there is no immediate threat. Australia's Woolworths and Australia Post were broken into in early December, and a minister linked AI tools to both. Canada said government data was stolen in an AI-assisted attack. Canada's Prime Minister Carney said attacks rose \"tenfold\". That is his estimate, with no published data.",
        ], "Health and cyber shocks are now part of the risk picture next to wars and tariffs.",
           "Firms should plan for encryption upgrades in 2027. Some browsers will stop trusting an older type of security key in March 2027.",
           "The Ebola outbreak is still growing. Online attacks using AI are real now."),
    ],
}

g_money = {
    "id": "r24-money", "nav": "Oil, growth, rates", "eyebrow": "Round 24, lane R24B",
    "title": "Oil, growth and interest rates: the numbers behind the speeches",
    "intro": "This section prints only the few prices that carry an argument. Every other reading, with its trading place, session and source, is kept in the Vault price table (74 rows for this round).",
    "items": [
        item(9, "H1", "contradicted", 85, "Was oil really at $117 during the summit?", [
            "No. On 14 December, the day Brazil's President Lula said Brent crude had reached that level, the Brent futures contract on the ICE exchange in London settled at $84.78. Two reports agree, and the US Energy Information Administration's spot price was close to it. The nearest real number is 30 October, when an expiring contract settled just above 117 dollars. Brazilian press reported the same words, so it is not only a transcript error.",
            "Since then: Brent fell to its lowest settle since August on 15 December, then rose again after a run of tanker attacks, to settle at $93.90 on 22 December (the February contract, from a weaker source, with a second reading 4 cents lower). Before the war, in late February, Brent was about $70, as Lula also said. So oil is about 20 dollars a barrel above its pre-war level, after being far higher in October.",
            "The Vault lesson (Plan Lens 4): the word \"Brent\" covered very different prices in the same three months. The paper futures price and the price of real barrels loaded on ships were far apart in October, and different contract months gave different numbers. That is why the Desk now records where, when and what kind of price each reading is, and keeps them out of the reading view.",
            "Re-check of an older Desk decision. In Round 20 the Desk removed a line saying Brent was \"near 110\" and recorded a fall to about 92 in November. Under the new price rules that call still holds: the November settles were confirmed by a second dated reading, and the new data show the same path.",
        ], "The war premium is mostly gone from paper prices but not from physical risk. One week of tanker attacks still moves Brent by about a tenth.",
           "Do not budget on a leader's oil number. Use a dated settlement price, and expect swings of 10% in a week while the Gulf stays tense.",
           "Oil is cheaper than the October peak but still jumpy. Speakers often quote the wrong date."),
        item(10, "H1", "partly confirmed", 80, "Are US fuel prices and growth as strong as claimed?", [
            "Partly. President Trump said pump prices fell \"almost 28%\" and that the most common price is under $3. The US Energy Information Administration's weekly average fell about 25% from the 2026 high in May to 14 December, and stood at $3.324 a gallon on 21 December. One report says 2.99 became the most common price at single stations, but most drivers still pay more.",
            "Growth is strong. The US Bureau of Economic Analysis said on 23 December that the economy grew at a 4.3% yearly rate in the third quarter of 2026. Trump's 4.4% is the average of two measures of the economy, not the main one. Spending on equipment rose about 22%, not 29%, and the AI build-out drives it: computer and data equipment rose much faster.",
            "Russia's President Putin said world AI investment is about 2.75 trillion dollars in 2026. The research firm Gartner forecasts 2.67 trillion, so that is close. His figure for 2027 is about 10% above Gartner's.",
        ], "The US is growing fast on AI spending. That keeps the dollar strong and US rates high.",
           "A strong US economy is good for exporters to the US, but it keeps borrowing costs high everywhere.",
           "US growth is real and strong. Pump prices fell, but not as far as claimed."),
        item(11, "H1", "confirmed", 90, "Are interest rates going up or down?", [
            "Up. The US Federal Reserve (the Fed) raised its target range to 4.00% to 4.25% on 9 December 2026, by a vote of 12 to 0. It was the second rise of 2026, and the statement said \"inflation remains elevated\". At the summit Trump asked for cuts. That is his opinion. The Fed did the opposite.",
            "Japan's central bank raised its rate to around 1.5% on 18 December. Malaysia's central bank, Bank Negara Malaysia, has held its rate at 2.75% since July 2025, and its next decision is on 21 January 2027.",
            "The dollar is near a 21-month high. The ringgit weakened from about 4.04 per dollar in early November to about 4.18 on 21 December, as reported by the national news agency Bernama. On 21 December a cabinet change named a new Finance Minister, also as reported by Bernama.",
            "The Desk gives 45% that the Fed raises again at its meeting of 27 and 28 January 2027.",
        ], "Rising rates in the US and Japan pull money toward them. That is the squeeze emerging market leaders described in Miami.",
           "Plan for borrowing costs to stay high through early 2027, and for a weaker ringgit if the Fed keeps raising.",
           "Interest rates are going up in the US and Japan. Loans may not get cheaper soon."),
        item(12, "H2", "partly confirmed", 70, "Is a new debt crisis coming, as some leaders warned?", [
            "The numbers behind the warnings are mostly right. Canada's Prime Minister Carney said governments run deficits of about 5% of world output. The IMF confirms that. He said world debt is over 100% of output. Government debt alone is about 95%, and all debt together is about three times world output (the Institute of International Finance, IIF).",
            "Germany's Chancellor Merz said debt is higher than in 2008 and \"the next financial crisis will come\". The IIF counts a record 372 trillion dollars of debt at the end of September. But measured against the size of the world economy, total debt is lower than its 2021 peak, because inflation made economies bigger. The crisis warning is his opinion.",
            "Indonesia's President Subianto said 82 billion dollars left emerging markets in March. One data set shows that, another shows less. Brazil's President Lula said investment into poorer countries is at its lowest since 2005. The UN trade body UNCTAD says it rose in 2025 and early 2026, so that is contradicted. Kenya's President Ruto said guarantees could cut his country's borrowing cost from about 10% to 4%. Kenya does pay 8% to 10% today. The 4% is a plan.",
        ], "Debt is high and expensive, but no leader showed a trigger. Rising US rates are the pressure point.",
           "Countries and firms that borrow in dollars face the most strain in 2027.",
           "Debt is high around the world, but nothing broke this month."),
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
            "The EU did not sign with China. Merz said the EU would \"sign a trade agreement with China\" two days later. No such signing was found. On 16 December the EU signed a large deal with India. The EU also signed with Indonesia (21 November) and Mexico (May), finished talks with Australia, and applies its Mercosur deal for now. Canada finished talks with India on 12 December.",
        ], "The EU is building trade links outside the US tariff wall. The US is signing frames and keeping rates as leverage.",
           "A signed frame is not a tariff cut. Check whether a deal is in force before changing prices or suppliers.",
           "Several deals were signed. Few are in force yet."),
        item(14, "H1", "plausible", 70, "Where do the US and China stand after the dinner?", [
            "President Trump and President Xi had a private dinner of about two and a half hours on 15 December. China's account says the US is \"willing to export more chips to China\" and does not support the views of Taiwan's leader. Taiwan said Beijing was trying to mislead. The White House gave no account of its own.",
            "Trump said Xi ordered 250 Boeing planes. That was not found in any Chinese or Boeing statement. Boeing has confirmed a 200-plane commitment from May 2026. China is buying more US soybeans, on track for its yearly pledge. Trump's idea of sending US oil to China to be refined is a plan only. No talks are reported.",
            "The truce runs to 10 January 2027. Trump said \"we'll extend it\" on 10 December, and China's commerce ministry said on 17 December both sides will extend it. No new end date was found. The Desk gives 50% that a notice with an end date of 10 March 2027 or later comes by 11 January.",
        ], "The chip line in China's account matters most. It would change what Malaysian chip plants can ship and to whom.",
           "Do not plan on an extended truce until a dated notice appears. 10 January is still the cliff.",
           "The two leaders talked about chips and Taiwan. The trade truce is likely to roll on, but it is not signed yet."),
    ],
}

g_malaysia = {
    "id": "r24-malaysia", "nav": "Malaysia", "eyebrow": "Round 24, lanes R24A and R24B",
    "title": "Malaysia's seat",
    "intro": "Malaysia was not at the table. Singapore (ASEAN chair in 2027) and Vietnam (APEC host in 2027) were. The Netherlands and Australia raised the downing of Malaysia Airlines flight MH17. Malaysia's exposure comes through oil, chips and US tariffs.",
    "items": [
        item(15, "H1", "plausible", 70, "Does oil at today's level help or hurt Malaysia?", [
            "Both, from different seats in the same government. The fuel subsidy bill is about RM40 billion in 2026, against RM15 billion in the budget, because pump prices for RON95 are held for drivers. At the same time Petronas, the state oil company, earns more and pays a larger dividend to the government.",
            "Budget 2027 assumes Brent at $85. At about 90 to 94 today, that is above plan. One research house estimates each extra dollar a barrel adds about RM1.25 billion a year to the subsidy bill, before counting the extra oil income. That is a simple scenario, not an official forecast.",
            "Who gains and who loses at today's price: Petronas gains on price but ships less liquefied gas, as gas export volume fell 27% in November. Fuel retailers lose on squeezed margins. Drivers are shielded, so the cost moves to the budget. The full winners and losers table is below.",
        ], "For Malaysia, oil near 90 roughly balances: more income from Petronas, more spending on subsidies.",
           "Firms that buy fuel at market prices (airlines, shipping, plastics) feel the swings. Firms on subsidised fuel do not.",
           "The government pays more to keep petrol cheap, and earns more from Petronas. For drivers, little changes."),
        item(16, "H1", "confirmed", 80, "What do the chip boom and the US tariff plan mean for Malaysia?", [
            "Malaysia's exports rose 75.4% in November 2026 on a year before, driven by electronics and AI chips, the statistics office (DOSM) said on 18 December. Electrical and electronic goods were more than half of all exports, and the US was the largest buyer.",
            "The risk is a US tariff decision. The US proposed on 25 November a new tariff on 14 economies for overcapacity, up to 18% for Malaysia. Comments are due on 5 January 2027, hearings start on 25 January, and final rates are expected in the first quarter of 2027. Reports disagree on whether the 18% is in addition to the 10% Malaysia already pays. The Desk treats that as open until the final notice. Chips under a separate US law and palm oil are exempt.",
            "Neighbours matter. If Vietnam's US rate ends near 18% to 20%, it competes with Malaysia on equal terms. If it stays near 35%, Malaysian plants gain an edge. Indonesia now has signed deals with both the US and the EU, while no EU and Malaysia deal was found.",
        ], "Malaysia is a winner of the AI chip trade and is exposed to one US decision in early 2027.",
           "Exporters to the US should prepare comments by 5 January and plan for two cases: 18% in total, or more than 25%.",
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
            "Right calls: the Fed raised by a quarter point with no dissent, Japan's central bank raised to around 1.5%, Japan did not step in to support the yen, the French Senate passed the budget, S&P moved France's outlook to negative without a downgrade, China extended its mineral export pause, and Putin did not attend in person (he spoke by video).",
            "The biggest misses: the Desk expected foreign governments, and Japan, to hold fewer US government bonds in October. Both held more. The Desk also expected the France and Germany bond gap to close above 1.5 percentage points on 30 November, and it was lower. These misses point the same way: demand for US and euro government debt held up better than the Desk thought.",
        ], "The Desk's calls on central banks were good. Its calls on selling of US bonds by foreign governments were too bearish.",
           "Foreign demand for US bonds is holding for now. The Desk will weigh that more in the next round.",
           "The Desk got 17 of 21 right. It was too gloomy about foreign buyers of US debt."),
        item(18, "H1", "plausible", 75, "What should we watch in the next three months?", [
            "Dates: the US tariff comments (5 January), the US and China truce cliff (10 January), the US gasoline average on 11 January and Brent on 15 January, the Fed (27 and 28 January), Malaysia's central bank (21 January), the start of the US tariff hearings (25 January), and the final US rates in the first quarter.",
            "Signs the risk is rising: Brent settles above 100 dollars again (the Desk gives 35% by 31 March), more attacks on Gulf energy sites, the Fed raises again in January, or Malaysia's total US tariff ends above 19%.",
            "Signs the risk is falling: a dated, long US and China extension, the Russian holiday pauses holding and a third prisoner swap, ship traffic through Hormuz returning toward normal, or the UK bringing Brazil and South Africa back to a full G20 text in 2027.",
            "All 12 new predictions, each with a rule for how it will be scored, are in the table below.",
        ], "The first quarter of 2027 is crowded with deadlines that touch trade, energy and rates at once.",
           "Mark 5 January, 10 January and the end of January in the plan.",
           "Many decisions land in January. The Desk will score them in the next round."),
    ],
}

# ---- tables
grades = [
    ["Lula (Brazil)", "First G20 in 18 years to ignore climate", "confirmed", "The Declaration has no climate, Paris or transition language"],
    ["Lula", "Brent reached 117 dollars on 14 December", "contradicted", "ICE Brent settled near 85 that day. 117 was the 30 October settle of an expiring contract"],
    ["Lula", "Brent was 70 dollars before the war", "confirmed", "About 71 to 72 in late February"],
    ["Lula", "Investment into poorer countries is at its lowest since 2005", "contradicted", "UNCTAD: rose 2% in 2025 and 8% in early 2026"],
    ["Trump (US)", "Pump prices fell almost 28%", "partly confirmed", "EIA: about 25% from the 2026 high"],
    ["Trump", "US growth 4.4%", "partly confirmed", "BEA: 4.3%. 4.4 is the average of two measures"],
    ["Trump", "More oil went through Hormuz than before the war", "contradicted", "UKMTO: traffic about 80% below pre-war. IEA: Gulf exports about 28% lower"],
    ["Trump", "US and Venezuela hold 52% of world oil", "contradicted", "Venezuela alone holds about 17% to 20% of proven reserves"],
    ["Trump", "Holiday ceasefire 24 to 26 December, complete", "partly confirmed", "Russia announced 48-hour pauses, the first from 23:01 on 23 December, Kyiv time"],
    ["Trump", "Prisoner exchange of 3,400", "partly confirmed", "2,004 exchanged on 15 and 16 December, about 1,400 more planned"],
    ["Trump", "Xi ordered 250 Boeing planes", "not found", "Not in China's account or Boeing's statements"],
    ["Trump", "Turkiye's F-35s all set to go", "opinion or plan", "Sanctions in force, a certification to Congress is still needed"],
    ["Trump", "Kazakhstan and Uzbekistan pledge money and 11 million tonnes a year", "partly confirmed", "Spoken at the signing, not in the signed text"],
    ["Merz (Germany)", "EU signs a trade deal with China in two days", "contradicted", "No signing found. EU and India signed on 16 December"],
    ["Merz", "Jamie Dimon spoke of Pearl Harbor on AI", "not found", "Reported only by Merz himself"],
    ["Putin (Russia)", "World AI investment about 2.75 trillion dollars in 2026", "partly confirmed", "Gartner: 2.67 trillion in 2026, lower for 2027 than Putin said"],
    ["Costa (EU)", "The war cost Europe an extra 127 billion in energy imports", "confirmed", "The European Commission President gave the same figure on 3 November"],
    ["Carney (Canada)", "Global deficits about 5% of world output", "confirmed", "IMF Fiscal Monitor, April 2026"],
    ["Subianto (Indonesia)", "82 billion dollars left emerging markets in March", "partly confirmed", "OECD data agree. The IIF counted less"],
    ["Ndayishimiye (African Union)", "Ebola: over 13,000 cases and 5,000 deaths", "partly confirmed", "Cases confirmed (13,392). Deaths too low: ECDC counts 6,710"],
    ["Meloni (Italy)", "US agencies and tech firms warned AI found flaws in encryption in use", "confirmed", "NSA statement of 2 December"],
    ["Albanese (Australia)", "AI-enabled attacks hit a supermarket chain and the postal service", "confirmed", "Woolworths and Australia Post, early December"],
    ["Stubb (Finland)", "An AI catastrophe within six months", "opinion or plan", "A prediction. The Desk will score a version of it in June 2027"],
    ["Burnham (UK)", "The text covers human-centric, safe, creators' rights and voluntary AI cooperation", "confirmed", "All four are in the Declaration"],
]

timeline = [
    ["2026-04-13", "US naval blockade of Iran's ports begins", "Gulf", "official"],
    ["2026-07-14", "Blockade back in force after a June pause", "Gulf", "official"],
    ["2026-07-16", "China's World AI Cooperation Organization founded by 29 countries", "Shanghai", "news"],
    ["2026-09-02", "G20 ministers adopt the Carolina Principles on new technology", "Chapel Hill, US", "official"],
    ["2026-09-29", "White House Accord on Super Intelligence signed by six AI firms (voluntary)", "Washington", "news"],
    ["2026-11-25", "US proposes overcapacity tariffs on 14 economies, up to 18% for Malaysia", "Washington", "official"],
    ["2026-12-02", "US security agency warns AI found weaknesses in some encryption in use", "Washington", "official"],
    ["2026-12-09", "Fed raises rates to 4.00% to 4.25%, 12 to 0", "Washington", "official"],
    ["2026-12-10", "Gadi Eisenkot sworn in as Israel's Prime Minister", "Jerusalem", "news"],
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
    ["Gulf states that ship through Hormuz", "state", "mixed", "higher price, but exports about 28% below pre-war"],
    ["US oil and gas producers", "private firms", "gain", "high prices and record US output"],
    ["EU importers", "states, firms, households", "lose", "an extra 127 billion euros of import costs by early November (EU estimate)"],
    ["Brazil", "state and state oil firm", "mixed", "more oil income, but large fuel support costs"],
    ["Malaysia, the budget", "state", "mixed", "bigger Petronas dividend, bigger fuel subsidy bill"],
    ["Petronas", "state-owned firm", "gain", "higher prices, but lower gas export volume"],
    ["Malaysian fuel retailers", "listed firms", "lose", "squeezed margins"],
    ["Malaysian drivers", "households", "shielded", "RON95 price held, cost moved to the budget"],
    ["US drivers", "households", "lose less now", "pump prices down about a quarter from the May high"],
    ["Airlines and truckers", "firms", "lose", "diesel and jet fuel still high"],
    ["Tanker owners and insurers", "firms", "mixed", "war-risk costs up on Gulf routes"],
    ["Central banks", "public bodies", "lose room to cut", "Fed and Bank of Japan raising, Bank Negara on hold"],
]

prereg = [
    ("P24-01", "The third stage of the Russia and Ukraine prisoner exchange (at least 300 per side) takes place", "2026-12-31", 60, None, None,
     "YES if Ukraine's Coordination Headquarters, President Zelensky or Russia's Defence Ministry reports at least 300 prisoners per side handed over in one or more swaps dated 17 to 31 December 2026, Kyiv time. Exchanges of bodies do not count. Reports published by 7 January 2027 count.", "R24A"),
    ("P24-02", "A general Russia and Ukraine ceasefire is in effect by 31 March 2027", "2027-03-31", 12, 15.5, "Polymarket, Russia x Ukraine ceasefire by March 31 2027, read 2026-12-23 about 14:10 UTC",
     "Follows the Polymarket rule as used in P23A-04. The three holiday pauses announced on 14 December 2026 do not count.", "R24A"),
    ("P24-03", "The US announces the end of the naval blockade of Iran", "2027-03-31", 15, None, "Polymarket asks only to 31 Dec 2026: 1.7% on 2026-12-23",
     "YES if the White House, the Pentagon or US Central Command states that the blockade of Iranian ports is lifted or suspended, between 23 December 2026 and 31 March 2027, US Eastern time. A pause of less than 7 days announced as temporary does not count. A partial easing for named cargoes (for example food or medicine) does not count.", "R24A"),
    ("P24-04", "The US certifies to Congress that Turkiye no longer has the S-400", "2027-06-30", 25, None, "Related, wider question: Polymarket, Turkey rejoins F-35 program by June 30 2027, 36% on 2026-12-23",
     "YES if a certification by the Secretaries of State and Defense under the 2020 defence law is reported by the State Department, the Pentagon, or two of Reuters, AP and Bloomberg, dated on or before 30 June 2027.", "R24A"),
    ("P24-05", "A G7 or EU government blames an AI-enabled cyberattack for an outage of a critical public service lasting 24 hours or more", "2027-06-15", 30, None, None,
     "Window 15 December 2026 to 15 June 2027. YES if a minister or the national cyber agency of a G7 or EU country says AI tools were used in an attack that caused an outage of power, water, payments, hospitals or air traffic lasting 24 hours or more. Data breaches without a service outage, and portals taken offline as a precaution, do not count.", "R24A"),
    ("P24-06", "WHO or ECDC reports more than 15,227 cumulative confirmed Ebola cases in the DRC", "2027-03-31", 80, None, None,
     "YES if a WHO Disease Outbreak News item or an ECDC update with a data cut-off on or before 31 March 2027, published by 15 April 2027, gives a DRC cumulative confirmed count above 15,227.", "R24A"),
    ("P24-07", "ICE Brent front-month settles at 85.00 dollars or more on 15 January 2027", "2027-01-15", 65, None, None,
     "ICE settle for the front month (the March 2027 contract) on 15 January 2027, as reported by ICE, CNBC or Reuters. If no settlement that day, use the next trading day.", "R24B"),
    ("P24-08", "The EIA weekly US regular gasoline average for 11 January 2027 is below 3.300 dollars a gallon", "2027-01-11", 55, None, None,
     "EIA Gasoline and Diesel Fuel Update, US regular retail, the weekly reading dated 11 January 2027 (first print).", "R24B"),
    ("P24-09", "A US and China truce extension with an end date on or after 10 March 2027 is published", "2027-01-11", 50, None, None,
     "YES if by 11 January 2027, Beijing time, China's commerce ministry or the US Trade Representative publishes an extension of the arrangement with an end date on or after 10 March 2027. A notice with an earlier end date, or no notice, resolves NO.", "R24B"),
    ("P24-10", "The Fed raises its target range above 4.00% to 4.25% at its January 2027 meeting", "2027-01-28", 45, None, None,
     "Federal Reserve press release for the meeting of 27 and 28 January 2027. YES if the range is raised.", "R24B"),
    ("P24-11", "Malaysia's December 2026 exports are up 40% or more on December 2025", "2027-01-20", 80, None, None,
     "DOSM Malaysia External Trade Statistics for December 2026, first release. If the release comes after 20 January 2027, score on that release.", "R24B"),
    ("P24-12", "ICE Brent front-month settles above 100.00 dollars on any trading day from 24 December 2026 to 31 March 2027", "2027-03-31", 35, None, None,
     "ICE settle as reported by ICE, CNBC or Reuters. Intraday prices and physical spot prices do not count.", "R24B"),
]

scores = []
for l in open(os.path.join(here, "lanes", "R24C-scores.md"), encoding="utf-8").read().split("## Scores", 1)[1].split("## Unresolved")[0].splitlines():
    p = [x.strip() for x in l.split("|")]
    if len(p) > 6 and re.match(r"P\d", p[1]):
        scores.append([p[1], p[2], p[4].replace("1", "yes").replace("0", "no") if p[4] in ("0", "1") else p[4], p[5][:220]])

extra = [
    {"id": "r24-t-grades", "nav": "Claims checked", "eyebrow": "Round 24 data", "title": "With salt: what leaders said, and what other sources show",
     "cols": ["Speaker", "Claim", "Grade", "What other sources show"], "rows": grades},
    {"id": "r24-t-seat", "nav": "Whose seat", "eyebrow": "Round 24 data", "title": "Oil near 90 dollars: who gains and who loses (Plan Lens 1)",
     "cols": ["Actor", "Type", "Gains or loses", "How"], "rows": seat},
    {"id": "r24-t-timeline", "nav": "Timeline", "eyebrow": "Round 24 data", "title": "Timeline to 23 December 2026",
     "cols": ["Date", "Event", "Place", "Source type"], "rows": timeline},
    {"id": "r24-t-scores", "nav": "Scored", "eyebrow": "Round 24 data", "title": "Predictions scored on 23 December 2026",
     "cols": ["Id", "Prediction", "Result", "The fact that decides it"], "rows": scores},
    {"id": "r24-t-prereg", "nav": "New predictions", "eyebrow": "Round 24 data", "title": "New predictions, written down before the results",
     "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
     "rows": [[e, d, str(k), (f"{m} (Polymarket)" if m is not None else "none"), r] for _, e, d, k, m, _ms, r, _l in prereg]},
    {"id": "r24-t-glossary", "nav": "Short forms", "eyebrow": "Round 24 data", "title": "Short forms used in this round",
     "cols": ["Short form", "Meaning"], "rows": [
         ["G20", "Group of 20: 19 countries, the European Union and the African Union"],
         ["SI", "Super Intelligence, the term the US presidency used in place of AI"],
         ["ICE", "Intercontinental Exchange, where Brent crude futures trade in London"],
         ["EIA", "US Energy Information Administration"],
         ["BEA", "US Bureau of Economic Analysis"],
         ["IEA", "International Energy Agency"],
         ["IIF", "Institute of International Finance"],
         ["UKMTO", "UK Maritime Trade Operations, which counts ships through Hormuz"],
         ["ECDC", "European Centre for Disease Prevention and Control"],
         ["DOSM", "Department of Statistics Malaysia"],
         ["Brier score", "A score for predictions: 0 is perfect, 0.25 is a coin toss"],
         ["The Vault", "The Desk's background store: full transcripts, every price reading and every decision with its reasons"]]},
]

data = {"lead": lead, "groups": [g_summit, g_tension, g_money, g_trade, g_malaysia, g_score], "extra": extra}
json.dump(data, open(P("r24_data.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump([{"id": i, "event": e, "date": d, "desk": k, "market": m, "market_source": ms, "resolution_rule": r, "lane": l, "status": "open"}
           for i, e, d, k, m, ms, r, l in prereg], open(P("prereg.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---- checks: banned characters and the price diet
PRICE = re.compile(r"(?:US\$|\$|RM ?|€|£|¥)\s?\d|\d+(?:\.\d+)? ?(?:a barrel|per barrel|an ounce|per ounce)|\d[\d,.]*(?: (?:billion|trillion|million))? (?:dollars|euros|ringgit|reais)\b")
txt = json.dumps(data, ensure_ascii=False)
bad = [c for c in ("\u2014", "\u2013", ";") if c in txt]
diet = []
for g in data["groups"]:
    for it in g["items"]:
        seen = len(PRICE.findall(" ".join([it["h"], it["q"], it["a"][0]])))
        tot = len(PRICE.findall(json.dumps({k: it[k] for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
        if seen > 2 or tot > 5:
            diet.append((it["id"], seen, tot))
L = ["# Round 24 draft (readable copy)", "", "## " + lead["title"], ""] + lead["paras"]
for g in data["groups"]:
    L += ["", f"## {g['title']}", "", g["intro"]]
    for it in g["items"]:
        L += ["", f"### {it['id']} [{it['s']}, {it['c']}] {it['q']}", ""] + it["a"] + ["", f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}"]
for e in extra:
    L += ["", f"## {e['title']}", "", "| " + " | ".join(e["cols"]) + " |", "|" + "---|" * len(e["cols"])] + ["| " + " | ".join(map(str, r)) + " |" for r in e["rows"]]
open(P("DRAFT_R24.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"items {sum(len(g['items']) for g in data['groups'])}, predictions {len(prereg)}, scores {len(scores)}, banned {bad}, price diet over {diet}")
