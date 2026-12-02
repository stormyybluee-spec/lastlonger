"""Build the Round 23 draft: r23_data.json, prereg.json, DESK_EDITS.md and a readable DRAFT_R23.md.
Usage: python3 -I round23/r23_build_draft.py   (run from the research root)
Only lane rows marked confirmed or plausible with a URL are used. Memory, speculative and unverified rows are not printed."""
import json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(here, n)

def item(i, h, s, c, q, a, g, b, p):
    return {"id": f"R23-{i}", "mod": False, "h": h, "s": s, "c": c, "q": q, "a": a, "v": {"g": g, "b": b, "p": p}}

lead = {
    "title": "A three-way summit in China, and a quieter rebuild of world trade",
    "paras": [
        "The owner asked whether, about two weeks ago, the Association of Southeast Asian Nations (ASEAN) and Russia agreed to meet in China, in a three-way talk between Xi Jinping, Vladimir Putin and Donald Trump. The owner also asked whether the Desk had kept track of the many trade talks since October. It had not. Round 20 had no lane for summits or trade, and the last round on trade policy ended on 22 October. So this round catches up on 1 October to 2 December 2026.",
        "The short answer: the three-way meeting is real. The leaders of China, Russia and the United States (US) met in Shenzhen, China, on 19 November 2026, the first meeting of its kind. They adopted a short text on reform of the United Nations (UN), fuel supply, international courts and nuclear risk. It says nothing about trade, tariffs, currencies or the dollar. We found no agreement between ASEAN and Russia to meet in China. The closest real events are ASEAN's summits in Manila on 15 to 17 November, where Russia's foreign minister attended, and the Asia-Pacific Economic Cooperation (APEC) week in Shenzhen right after, where some ASEAN leaders met Putin one by one.",
        "The bigger story for money is quieter. The US and China kept their trade truce alive to 10 January 2027. The US proposed new tariffs on 14 economies, including up to 18% on Malaysia. A new US rule requires licences for advanced artificial intelligence (AI) chips sent to Malaysia and four other countries. The ASEAN and China trade upgrade entered into force on 1 December. Four ASEAN central banks, including Bank Negara Malaysia, signed a pact to settle more trade in their own currencies. None of this replaces the dollar. It changes the routes around it. This page is general education, not financial advice.",
    ],
}

g_owner = {
    "id": "r23-owner", "nav": "Your question", "eyebrow": "Round 23, lane R23A",
    "title": "Shenzhen and Manila: what really happened",
    "intro": "The owner remembered two things: ASEAN and Russia agreeing to meet in China, and a three-way talk between Xi, Putin and Trump. The second is confirmed by the three governments' own texts. The first was not found as remembered, but its pieces were real. They happened in two cities, in two summit weeks that came one after the other.",
    "items": [
        item(1, "H0", "confirmed", 95, "Did Xi, Putin and Trump really meet together in China?", [
            "Yes. Your memory is right on this part. President Xi Jinping of China, President Vladimir Putin of Russia and President Donald Trump of the US held their first ever three-way meeting on Thursday 19 November 2026. It took place at the Kylin Villa state guest house in Shenzhen, China, on the sidelines of the APEC leaders' week, which China hosted this year. The White House, the Kremlin and China published the same short joint text that day.",
            "The idea reportedly came from Putin in a 90-minute phone call with Trump on 9 October 2026 (The Wall Street Journal, as cited by CNBC). China confirmed the meeting on 16 November.",
            "There were also two-way meetings. Xi and Putin held talks on 18 November. On 19 November Xi and Trump met over lunch, and Trump and Putin met for about 35 to 42 minutes, mainly on Ukraine, per Kremlin aide Yury Ushakov. No agreement came out of it.",
        ], "The three permanent members of the UN Security Council now have a top-level three-way channel, even if it has met only once.",
           "One meeting is not a trend. Plans should change only on the texts and rules that follow, not on the photo.",
           "Yes, it happened, on 19 November in Shenzhen. It was a first, and it was short."),
        item(2, "H0", "confirmed", 90, "What did the three leaders agree, and what did they leave out?", [
            "They adopted a four-point text that the White House calls the \"Heads of State Declaration toward Peace\". In plain words: (1) they will work to reform the UN so it can respond better to world problems. (2) They plan to increase \"the production and supply of refined petroleum products\", such as diesel, and called stable energy flows important. (3) They said the International Criminal Court (ICC) and similar courts must not abuse their power. (4) They repeated that \"a nuclear war cannot be won and must never be fought\" and will hold a dialogue on reducing nuclear risks. China's published text matches these points.",
            "What the text does NOT cover matters just as much. It says nothing about Ukraine, Iran, trade, tariffs, currencies, the dollar, sanctions or payments. It gives no date for the nuclear dialogue and no date for a second three-way meeting.",
            "Agreed, announced and proposed are different. Agreed: the four-point text. Announced, with no date or plan: the nuclear dialogue and UN reform. After the Xi and Trump lunch, China's Foreign Ministry said both sides agreed to draft an \"action plan\" for a \"constructive relationship of strategic stability\", also with no date. On 20 November Trump said he and Xi agreed on \"joint guardrails\" for AI, with no details.",
            "For the Desk, the fuel point matters most. It points to more acceptance of Russian refined fuel in world markets, but the text has no numbers. Confidence medium on direction, low on size. It would matter if US licences ease trade in Russian diesel, and not if nothing changes by March 2027.",
        ], "A text that names energy but not money. The dollar's role was not on the table.",
           "Watch for licence changes on Russian fuel, not for summit words.",
           "Kind words on peace and fuel. No change yet to prices, tariffs or your savings."),
        item(3, "H0", "plausible", 80, "Did ASEAN and Russia agree to meet in China?", [
            "We could not find this. Our searches found no agreement between ASEAN and Russia to meet in China, and no ASEAN and Russia meeting in China in November 2026. It is an easy mix-up, because two big summit weeks came one after the other, and Russian and ASEAN leaders appeared in both.",
            "Here are the closest real events. First, ASEAN's summits were in Manila, the Philippines, from 15 to 17 November. Russia is a member of the East Asia Summit (EAS), which met there on 17 November, so Russia was in the room. It was represented by Foreign Minister Sergey Lavrov, not by Putin, as reported. ASEAN also adopted a plan of action with Russia for 2026 to 2030.",
            "Second, the APEC week in Shenzhen came straight after. ASEAN leaders were there as APEC members, and some met Putin one by one. Indonesia's President Prabowo Subianto met Putin for about an hour on 19 November, as reported. Malaysia's Prime Minister Anwar Ibrahim had a short informal talk with Putin on 18 November and a 20-minute meeting with Xi on 20 November. No agreements were reported.",
            "Third, a real ASEAN and Russia summit took place this year, in Kazan, Russia, on 18 June 2026. So the honest grade: the three-way meeting is confirmed, the ASEAN and Russia meeting in China was not found, and the pieces you remembered were real, in two cities.",
        ], "Russia keeps a seat in ASEAN-led talks through the EAS and a plan of action, but no new ASEAN and Russia summit was set.",
           "For firms in Malaysia, nothing new was signed with Russia in either week.",
           "Your memory joined two real summit weeks. That is a common and fair mistake."),
        item(4, "H0", "confirmed", 85, "Did the Manila and Shenzhen summits agree anything on money and trade?", [
            "A little, and mostly plumbing. In Manila, ASEAN signed its Digital Economy Framework Agreement (DEFA), which the chair calls a legally binding framework for digital trade across borders. ASEAN also reported that, as of August 2026, there were 30 links between national QR (quick response) code payment systems and 4 links between instant payment systems for transfers between people, within ASEAN and with partners. Work continues on Nexus, a project to join many national fast payment systems at once.",
            "The ASEAN summit statement had no new item on settling trade in local currencies. The EAS statement asked for dialogue and cooperation \"on payment connectivity\". It also voiced concern about the effect of the Middle East conflict on energy and supported cooperation on oil stockpiles.",
            "In Shenzhen, the 21 APEC economies adopted a Leaders' Declaration with the \"Shenzhen Outlook\" by consensus, plus three outcome papers on trade digitalisation, connectivity and digital technology for jobs. Xi pledged US$20 million for APEC cooperation. We found no tariff, currency or payments text in it.",
            "What it means: no main text mentions the dollar, so its role did not change. Confidence high. Payment links are slow plumbing, not a break with the dollar. They would matter if Nexus goes live with Malaysia among the first users, or if DEFA is ratified in 2027 under Singapore's chair.",
        ], "Signed texts were about digital trade and payment links, not currencies.",
           "Cheaper cross-border QR and instant payments help small exporters first.",
           "Paying by QR code across ASEAN borders keeps getting easier, step by step."),
    ],
}

g_china = {
    "id": "r23-uschina", "nav": "US, China, tariffs", "eyebrow": "Round 23, lane R23B",
    "title": "A truce that holds, and a tariff wall rebuilt on a new legal base",
    "intro": "The US and China kept their truce to 10 January 2027 but signed nothing new in Shenzhen. Meanwhile the US is rebuilding the tariffs a court struck down, using a different law, and paying back most of the old ones.",
    "items": [
        item(5, "H0", "confirmed", 85, "Is the US and China trade truce still holding?", [
            "Yes, until 10 January 2027. The truce dates from October 2025 and has no single signed text. Each side keeps it alive with its own notices. On 9 November 2026 China's Ministry of Commerce (MOFCOM) extended its pause on six export-control announcements from October 2025, covering rare earth items, equipment, and battery and graphite items, to 10 January 2027. China also kept its extra 24% tariff on US goods suspended to the same date. Its 10% tariff stays.",
            "The US kept its side, as reported. The Bureau of Industry and Security (BIS), in the US Commerce Department, extended its pause of the \"Affiliates Rule\" on firms 50% owned by listed firms. The Office of the US Trade Representative (USTR) kept its ship-fee action suspended and extended 178 tariff exclusions for Chinese goods.",
            "New talks have started but not finished. The US-China Board of Trade met for the first time on 13 November, by video. Each side is negotiating tariff cuts on about $30 billion of goods. No agreement was announced. The Shenzhen meeting brought no new tariff cut, no new extension and no signed trade text. In September the US Treasury Secretary said China was meeting its soybean pledge but lagging on other farm goods. That is the US account.",
            "What it means: each deadline so far was rolled before it hit. Kalshi, a prediction market, priced another roll before 11 January at 85%, on very thin trading. The Desk says 80%. A roll keeps rare earth and chip supply chains calm, which matters for Malaysia's factories. A lapse would be a real shock.",
        ], "The truce is kept alive by matching notices, not a treaty. Both sides can end it quickly.",
           "Plan for 10 January 2027 as a real date. Supply of rare earth items depends on it.",
           "Nothing changes for you unless the truce breaks. The Desk thinks it will be rolled again."),
        item(6, "H1", "confirmed", 85, "What is the new US tariff proposal of 25 November?", [
            "On 25 November 2026 USTR found \"structural excess capacity\" in 14 economies under Section 301, a US trade law that lets the government act against unfair trade practices, and proposed new tariffs. This is only a proposal. Nothing is in force. Comments are due on 5 January 2027 and hearings begin on 25 January 2027.",
            "For China the proposal is up to 20% after taking off the existing forced-labour tariff, 10% on a list called Annex A, no new tariff on Annex B goods (tied to Board of Trade commitments), and a fallback of up to 40%. For Malaysia it is up to 18%, with a fallback up to 25%. For the European Union (EU), Japan, Korea and Taiwan it is up to 15%, with fallbacks of 20% to 25%. Each lower rate is tied to a deal the economy already made with the US.",
            "China's Foreign Ministry said on 26 November that tariff wars serve no one and that China could take \"necessary measures\". China also says the US promised that duties would not exceed 20%. A final China rate above 20% in total would test that line and the truce.",
            "What it means: tariffs did not end with the court ruling. They are moving to a new legal base, country by country, and a deal now buys a lower rate. This keeps partners tied to US rules and dollar trade. Confidence 65. It matters if partners sign export-control clauses to get the lower rate, and not if countries refuse and still get low rates.",
        ], "A slower legal route, with comments and hearings, but no time limit once in force.",
           "Importers into the US should file comments by 5 January 2027 if a rate affects them.",
           "These are proposals. US prices may rise later if they come into force."),
        item(7, "H0", "confirmed", 80, "Where do US tariffs and refunds stand after the court ruling?", [
            "On 20 February 2026 the US Supreme Court ruled 6 to 3 that the International Emergency Economic Powers Act (IEEPA) does not let the President set tariffs. All IEEPA tariffs fell, including the 2025 \"reciprocal\" tariffs. Since 24 July 2026, Section 301 \"forced labour\" tariffs of 10% or 12.5% apply to imports from 60 economies, replacing a temporary tariff under another law, Section 122. Malaysia pays 10% because it promised to ban imports made with forced labour. Section 232 tariffs on some sectors stay, including 25% on a narrow set of advanced chips since 15 January 2026.",
            "Refunds are being paid. The Court of International Trade (CIT) ordered US Customs and Border Protection (CBP) to refund IEEPA duties. By 5 November 2026, CBP reported $138.3 billion accepted into its refund system and $128.4 billion, with interest, sent to the Treasury for payment, out of about $166 billion in total, as reported by law firms. On 8 October the CIT certified a class of importers who paid but did not sue. The government's reply on their refunds is due on 9 December 2026.",
            "This overtakes a Desk line. The Landscape page says replacement tariffs left a rate near 7%, with up to about $175 billion of refunds owed. The legal base changed again in July, the 7% is not confirmed, and most refunds are on their way. The Desk proposes a fix (edit D01).",
        ], "Courts limited one tariff power, and the government moved to another. Tariffs changed legal base rather than vanished.",
           "US importers that paid IEEPA duties should track the refund process and the 9 December filing.",
           "For Malaysia, the number that matters is the US rate on its goods: 10% today."),
    ],
}

g_asean = {
    "id": "r23-asean", "nav": "ASEAN and Malaysia", "eyebrow": "Round 23, lanes R23A and R23B",
    "title": "ASEAN and Malaysia: deals signed, deals pending, and a chip rule",
    "intro": "Malaysia now sits between two systems. With the US it has a signed but unratified deal, a new chip licence rule and a proposed tariff. With China and its neighbours it has a trade upgrade now in force and a new pact on local currencies. Its export boom rides on AI chips.",
    "items": [
        item(8, "H1", "confirmed", 80, "Where do the US trade deals with Malaysia and its neighbours stand?", [
            "Malaysia signed an Agreement on Reciprocal Trade (ART) with the US on 26 October 2025 in Kuala Lumpur. It is signed but not ratified, as Malaysia's Ministry of Investment, Trade and Industry (MITI) said on 21 February 2026. Its 19% rate was an IEEPA tariff, which the court struck down. The deal still matters, because signed deals now set lower Section 301 rates.",
            "The signed text asks Malaysia to align with US export controls and make sure its firms do not \"backfill or undermine\" them. It says Malaysia intends to buy US goods, such as up to 5 million tonnes a year of liquefied natural gas (LNG), and to help about $70 billion of investment in the US over 10 years \"to the extent practicable\". The purchase and investment lines are intentions, not binding duties.",
            "On 25 November the US proposed up to 18% on Malaysian goods, with a fallback up to 25%. On 26 November MITI Minister Johari Abdul Ghani said Malaysia will negotiate until the first quarter of 2027 to keep all US tariffs combined at 19% or less, and that semiconductors are excluded \"for now\".",
            "Neighbours: Thailand and the US announced a \"substantial conclusion\" of their deal on 17 November, with no rate published. That is not a signed deal. Vietnam's Prime Minister said on 27 November that talks were \"essentially concluded\" and the rate would be \"well below\" 35%. Cambodia and Indonesia have signed deals not yet in force.",
        ], "Trade deals now trade lower tariffs for alignment with US export controls.",
           "Exporters to the US should plan for 10% now and a decision in early 2027.",
           "If the final US rate stays at 19% or less, Malaysian factory jobs face less risk."),
        item(9, "H1", "confirmed", 80, "What does the new US chip rule mean for Malaysia?", [
            "On 16 November 2026 BIS released a rule on remote access to advanced chips. It requires a US licence to send advanced AI chips to, or within, Indonesia, Malaysia, Singapore, Thailand and Brazil, with each case reviewed one by one. It also covers data centres anywhere that sell large amounts of computing power to firms headquartered in China. It cancels the 2025 \"AI Diffusion Rule\". It took effect on publication, expected on 19 November.",
            "The rule does not ban sales. It adds a licence step. Malaysia's deal with the US already asks it to align with US export controls, so the two pull the same way. Malaysia now sits inside two US systems at once: chip licences and Section 301 tariff rates.",
            "What would show it matters: slower deliveries of advanced chips to Malaysian data centres, or a fall in electrical and electronic (E&E) exports to the US. What would show it does not: licences granted smoothly, and exports to the US still growing in early 2027 data. Confidence 75 that US trade policy, not China, is the main near-term risk to Malaysia's exports.",
        ], "Export control is now a tool of trade policy, applied to friendly countries by licence.",
           "Data centre projects in Malaysia should allow time for US licences for advanced chips.",
           "This mainly affects big data centres, not phones or laptops you buy."),
        item(10, "H1", "confirmed", 75, "What changes now that the ASEAN and China trade upgrade is in force?", [
            "The upgrade of the ASEAN-China Free Trade Area, called ACFTA 3.0, was signed in Kuala Lumpur in October 2025. On 15 November 2026 the ASEAN summit statement said it still awaited entry into force. On 16 November, at the China and ASEAN leaders' meeting in Manila, leaders announced that it enters into force on 1 December 2026.",
            "It is not mainly about tariffs. Most tariff cuts came earlier and stay. A Chinese commerce ministry official said the upgrade moves the pact from \"market opening\" to \"institutional cooperation\". It covers the digital economy, green development, standards, a first chapter just on supply chains, and electronic invoices, payments and shipping documents, as reported.",
            "It applies first to members that finished their legal steps, and to others 60 days after they notify ASEAN. Press lists of who is in do not agree, so check the ASEAN Secretariat notice.",
            "What it means: this is trade plumbing with China, next to the US deals. Malaysia keeps both. Electronic payment and invoice rules can make local-currency settlement easier, but the text does not require any currency. It would show it matters if new e-payment links appear under the pact in 2027. It would show it does not if 2027 trade data show no change.",
        ], "ASEAN deepens rules with China while it negotiates with the US. Both tracks run at once.",
           "Firms trading with China should check whether their country has finished its legal steps.",
           "You may not notice it directly. It changes paperwork and digital rules more than prices."),
        item(11, "H1", "confirmed", 85, "Did ASEAN agree to settle more trade in its own currencies?", [
            "Yes, in a small but real step. On 13 November 2026 four central banks signed a memorandum of understanding (MoU) on a Local Currency Transaction (LCT) Framework: Bank Negara Malaysia (BNM), Bank Indonesia, the Bank of Thailand and Bangko Sentral ng Pilipinas. It replaces earlier two-way MoUs among Malaysia, Indonesia and Thailand and adds the Philippines. The aim is to settle trade and investment between two of these countries in their own currencies, to cut conversion costs and currency risk. BNM said it expects to \"gradually expand\" such transactions. There is no volume target.",
            "This corrects Round 20 (item R20C-42), which found no new ASEAN local-currency item. The leaders' statement in Manila did not mention the pact.",
            "Malaysia has other currency lines too. BNM and the People's Bank of China (PBoC) renewed their currency swap on 7 August 2026 for 2026 to 2031, at 220 billion yuan or 130 billion ringgit. BNM and Japan's Ministry of Finance agreed in September 2026 to promote direct ringgit and yen settlement and doubled their swap line to $6 billion, as reported. A swap is a standby deal to exchange the two currencies if needed.",
            "What it means: more local-currency pairs, not one rival to the dollar. Confidence 70 that this stays a slow change to 2028. It would show it matters if the four banks publish settlement volumes that grow. It would show it does not if no volume data appear through 2027.",
        ], "Central banks, not leaders, moved on local currencies this time.",
           "A Malaysian firm selling to Thailand or the Philippines may be able to price in baht or pesos without the dollar.",
           "It may make cross-border payments a little cheaper over time. It does not change the ringgit you hold."),
        item(12, "H0", "confirmed", 85, "How exposed is Malaysia's trade right now?", [
            "Very exposed to one sector. October 2026 exports were RM239.20 billion, up 61.1% on a year (MITI and the Department of Statistics Malaysia, DOSM, 20 November). The trade surplus was RM41.80 billion, the 78th monthly surplus in a row. E&E exports were RM125.59 billion, 52.5% of all exports, up 87.2%.",
            "October exports to the US were RM38.29 billion, up 107.8%. Exports to Taiwan were RM31.84 billion, up 292.6%. Exports to China were RM23.30 billion, up 34.8%. From January to October, exports to the US were RM320.37 billion, about 17.7% of exports and up 73.0%. Exports to China were RM192.37 billion, up 24.8%.",
            "So the boom is an AI chip boom, much of it going to the US and Taiwan. The 10% US tariff has not slowed it. One month is not a trend, but ten months point the same way.",
            "What it means: the main near-term risk is a US step on chips, such as a broader chip tariff or slow licences. What would show it: a fall in E&E exports to the US in early 2027. What would show the opposite: exports to the US in January to March 2027 above the same months of 2026. The Desk puts that at 80%.",
        ], "Malaysia's trade surplus now depends heavily on US chip demand and US policy.",
           "Firms in the chip supply chain carry most of the tariff and licence risk.",
           "Strong exports support jobs and the ringgit now, but they lean on one industry."),
    ],
}

g_russia = {
    "id": "r23-russia", "nav": "Russia and the dollar", "eyebrow": "Round 23, lanes R23A and R23B",
    "title": "Russia, payments and the dollar: more local pairs, no single rival",
    "intro": "Sanctions law did not change in the window, and the war talks did not reach a deal. Russia's exports are now paid mostly in roubles, less in yuan. Yuan flows in China's own system grow fast, but the yuan's world share stays near 3%.",
    "items": [
        item(13, "H0", "plausible", 75, "What changed for Russia's sanctions and the war talks?", [
            "Less than the summit headlines suggest. On 19 November 2026 the US Office of Foreign Assets Control (OFAC) issued General License 131L. It allows talks and draft contracts for the sale of Lukoil's foreign arm, Lukoil International, until 19 December 2026. Closing a sale needs a separate licence, and money owed to Lukoil must stay frozen. The EU price cap on Russian crude oil was set at $44.10 a barrel from 1 February 2026. We could not confirm later changes.",
            "On the war, US-mediated talks between Russian and Ukrainian delegations took place in Abu Dhabi on 10 and 11 November, with no breakthrough reported. On 26 November Kremlin spokesman Dmitry Peskov said the peace process was not going smoothly. On 30 November a Ukrainian negotiator said the next round has no date yet. On 2 December, Polymarket, a prediction market, priced a ceasefire by 31 March 2027 at 13.5%. The Desk says 12%.",
            "What it means: the three-way text points toward more Russian fuel in world markets, but sanctions rules have not changed. Anwar said the summit helps Malaysia's trade with Russia, \"especially oil imports\". It matters if US licences ease Russian fuel trade, and not if they only manage asset sales, as now.",
        ], "Sanctions are being managed licence by licence, not lifted.",
           "Deals touching Lukoil assets still need US approval.",
           "No peace deal yet. Fuel prices still depend more on the Middle East than on these talks."),
        item(14, "H0", "plausible", 65, "How does Russia get paid for its exports now?", [
            "Mostly in roubles, and less in yuan. On 11 November Bloomberg, citing Bank of Russia data, reported that the yuan's share of payments for Russian exports has halved from its mid-2024 peak to about 22%. The rouble now settles about 69% of export earnings from Asia, based on August data. The reports do not make the month of the 22% figure clear.",
            "The yuan replaced the dollar in Russia's trade for a while. Now Russia is moving from the yuan to its own currency. Press reports link this to US secondary sanctions on foreign banks that deal with Russia.",
            "What it means: this does not bring the dollar back to Russia's trade. But it weakens the idea that one currency, the yuan, takes over from the dollar. Sanctions can push trade out of the yuan as well as out of the dollar. The picture is many two-country pairs, each settling in home currencies.",
            "Confidence medium, because the figures are press reports of central bank data. A rising rouble share in the next releases would confirm it. A yuan recovery would not.",
        ], "Sanctions shape which currency a country uses, not only whether it uses the dollar.",
           "Firms trading with Russia face rouble settlement more often, with its own risks.",
           "The yuan is not simply taking the dollar's place, even in Russia."),
        item(15, "H1", "plausible", 65, "Is settlement outside the dollar growing? The dated figures", [
            "In volume, yes. China's Cross-Border Interbank Payment System (CIPS), its yuan clearing network, handled 182.8 trillion yuan (about $27.4 trillion) from January to October 2026, already above the 2025 total, Bloomberg calculated on 9 November. The PBoC and the Central Bank of Oman signed a five-year swap of 30 billion yuan in early November.",
            "In world share, not much. SWIFT, the global bank messaging network, tracks which currencies are used in payments. In July 2026 the yuan had about 3.10% of world payments by value, ranked fifth, according to a secondary summary. In trade finance it had about 8.43%, ranked second. Another summary gave a lower figure, so read the payments share as about 2% to 3%.",
            "These are different measures. CIPS counts flows in China's own system, SWIFT counts payments across the world. Both can be true at once.",
            "The Desk does not print a figure for mBridge, a shared platform for central bank digital money, because no official source for the widely quoted total was found. The Desk proposes to tag that figure on the front page as unofficial (edit D05). A real shift would be the yuan above 4% of SWIFT payments for three months. The Desk puts the yuan at 3.5% or more in any edition by June 2027 at 20%.",
        ], "Rails outside the dollar grow in volume and legal reach, but not yet in world share.",
           "Firms trading with China can use yuan rails more easily, but most world trade still clears in dollars.",
           "Yuan payments are growing inside China's network, but the yuan is still a small share of world payments."),
        item(16, "H1", "plausible", 65, "What does all this mean for the Desk's answer on the dollar, energy, gold and Malaysia?", [
            "The dollar's role: no summit text mentioned the dollar. US market access pulls partners into US export controls, which keeps their trade tied to US rules and dollar rails. Confidence 65. Payment rails: local-currency pairs grow in small steps while the yuan's world share stays near 3%. Confidence 70 that this stays slow to 2028.",
            "Energy: energy is now a bargaining chip inside deals, such as Malaysia's intended LNG purchases and the three-way text on fuel, priced in dollars. Confidence 55, as the pledges are not binding. Gold: no text mentions gold. Sanctions keep a reason for some central banks to hold gold, but the link is indirect. Confidence 45.",
            "Malaysia: it wins from the AI chip trade but sits inside two US control systems, and hedges with China and its neighbours. Confidence 75 that US trade policy is the main near-term risk.",
            "The Desk's main answer does not change. The dollar stays the main rail. What changed is the route: tariffs moved to a new law, and local-currency pairs grew. One summit and one month of trade data are not a trend.",
        ], "Power over trade now runs through licences and tariff rates, more than through currency deals.",
           "Expect dollar pricing for energy deals and more local-currency options for regional trade.",
           "Your ringgit and savings are not directly changed by these summits."),
    ],
}

g_watch = {
    "id": "r23-watch", "nav": "What to watch", "eyebrow": "Round 23, lanes R23A and R23B",
    "title": "What to watch next: dated tests",
    "intro": "The next three months bring hard dates: the G20 summit in Miami, the 10 January truce deadline, and comments and hearings on the new US tariffs. Each one can show whether this round's readings matter or not.",
    "items": [
        item(17, "H0", "plausible", 70, "Will the three leaders meet again at the G20 in Miami?", [
            "Perhaps two of them. The Group of Twenty (G20) leaders' summit is set for 14 and 15 December 2026 at Trump National Doral in Miami. The US State Department said Xi will attend, but we found no confirmation from Beijing. Putin is invited, and the Kremlin said on 26 November he had not decided.",
            "No government has announced a second three-way meeting. On 2 December Polymarket priced a Putin visit to the US by 31 December at 7% and a Trump and Xi meeting by then at 96.5%. The Desk says 8% and 85%, lower on Xi because Beijing had not confirmed. The Desk puts a second meeting of all three by 31 March 2027 at 7%.",
            "G20 foreign ministers in Atlanta on 30 and 31 October ended with only a chair's statement, as reported. That fits the Desk's line that the G20 split in the open in 2025 and 2026.",
            "What would show the new channel matters: a G20 text on payments or sanctions, a dated nuclear dialogue, or a published US and China action plan with trade or payments items. What would show it does not: Miami ends with only a chair's statement and the action plan stays unpublished.",
        ], "The G20 works by agreement, so a chair's statement alone would mean the split continues.",
           "A Trump and Xi meeting in Miami could set the tone for the 10 January deadline.",
           "Watch the news on 14 and 15 December. It is the next big meeting."),
        item(18, "H0", "confirmed", 75, "Which dates decide the trade picture in the next three months?", [
            "9 December 2026: the US government replies in court on refunds for importers who paid IEEPA duties but did not sue. 19 December 2026: the OFAC licence for talks on selling Lukoil International ends unless renewed. 1 January 2027: Singapore takes the ASEAN chair, with the theme \"Deeper Integration, Wider Partnerships\".",
            "5 January 2027: comments close on the proposed Section 301 tariffs. 10 January 2027: the US and China truce ends unless both sides extend it. The Desk puts a full roll at 80%. 25 January 2027: hearings start on the Section 301 proposals. MITI expects a decision on Malaysia's rate in the first quarter of 2027.",
            "Other deals: the EU and Indonesia signed a Comprehensive Economic Partnership Agreement (CEPA) and an investment protection deal in Brussels on 21 November. Ministers of the Comprehensive and Progressive Agreement for Trans-Pacific Partnership (CPTPP) agreed in Hanoi on 27 November to open talks on joining with the United Arab Emirates, Indonesia and the Philippines. The Quad (the US, Japan, India and Australia) plans a business leaders' forum in early 2027.",
            "How to read it: a roll on 10 January and a Malaysian rate of 19% or less mean calm. A lapse, or a rate above 19%, would test Malaysia's export boom.",
        ], "Trade policy now moves through dated legal steps that anyone can follow.",
           "Mark 5 January, 10 January and 25 January 2027 in the calendar.",
           "Two numbers to watch: whether the truce is rolled, and Malaysia's final US tariff rate."),
    ],
}

timeline = [
    ["2025-10-26", "Malaysia signs its trade deal (ART) with the US", "Kuala Lumpur", "Government text (USTR)"],
    ["2026-02-20", "US Supreme Court rules IEEPA does not allow tariffs, 6 to 3", "Washington", "Court ruling (Congressional Research Service)"],
    ["2026-06-18", "Russia-ASEAN Commemorative Summit, 35 years of relations", "Kazan, Russia", "ASEAN chair's statement"],
    ["2026-07-24", "Section 301 forced-labour tariffs of 10% and 12.5% start", "US", "Law firm summary of US notices"],
    ["2026-08-07", "BNM and PBoC renew their currency swap to 2031", "Kuala Lumpur and Beijing", "Central bank release"],
    ["2026-10-08", "Court certifies a class of importers seeking refunds", "New York (CIT)", "Court record, via a refund tracker"],
    ["2026-10-09", "Putin and Trump phone call, about 90 minutes", "By phone", "Xinhua, citing the Kremlin"],
    ["2026-10-21", "China and Russia heads of government meet, sign trade documents", "St Petersburg", "China embassy readout"],
    ["2026-11, early", "PBoC and Central Bank of Oman sign a 30 billion yuan swap", "Muscat and Beijing", "Chinese government release"],
    ["2026-11-09", "China extends its export-control pause and tariff suspension to 2027-01-10", "Beijing", "News report of official notices"],
    ["2026-11-10 to 11", "US-mediated Russia and Ukraine talks, no breakthrough", "Abu Dhabi", "News report"],
    ["2026-11-13", "US-China Board of Trade first meeting, by video", "Video", "News report"],
    ["2026-11-13", "Four ASEAN central banks sign the local-currency (LCT) MoU", "Malaysia, Indonesia, Thailand, Philippines", "Central bank release"],
    ["2026-11-15", "49th ASEAN Summit. DEFA signed", "Manila", "ASEAN chair's statement"],
    ["2026-11-16", "US chip licence rule for five countries. ACFTA 3.0 date announced", "Washington and Manila", "Law firm alert, news report"],
    ["2026-11-17", "East Asia Summit (Russia by Lavrov), ASEAN-US summit, Quad summit, US-Thailand statement", "Manila", "ASEAN and White House texts"],
    ["2026-11-18", "Xi and Putin talks. Anwar's short informal talk with Putin", "Shenzhen", "Kremlin, Bernama"],
    ["2026-11-19", "Xi, Putin and Trump three-way meeting and joint declaration", "Shenzhen", "White House, Kremlin and China texts"],
    ["2026-11-19", "APEC leaders adopt the Shenzhen Outlook. OFAC issues GL 131L", "Shenzhen and Washington", "China Foreign Ministry, law firm alert"],
    ["2026-11-20", "Anwar and Xi meet. Malaysia's October trade data", "Shenzhen and Putrajaya", "Bernama, MITI release"],
    ["2026-11-21", "EU and Indonesia sign CEPA. APEC publishes its outcome papers", "Brussels and Singapore", "News report, APEC release"],
    ["2026-11-25", "USTR proposes Section 301 tariffs on 14 economies", "Washington", "Law firm summary of USTR notices"],
    ["2026-11-26", "MITI sets a 19% target. Kremlin says Putin undecided on G20", "Kuala Lumpur and Moscow", "The Edge, TASS"],
    ["2026-11-27", "CPTPP opens joining talks with UAE, Indonesia, Philippines. Vietnam says US talks essentially concluded", "Hanoi", "News reports"],
    ["2026-12-01", "ACFTA 3.0 enters into force", "ASEAN and China", "News report of leaders' announcement"],
    ["2026-12-14 to 15", "G20 Leaders' Summit (scheduled)", "Miami", "News report"],
    ["2027-01-10", "US and China truce pauses end unless extended", "Washington and Beijing", "Official notices, as reported"],
]

measures = [
    ["China pauses: six export controls, extra 24% tariff, port fees", "China", "In force to 2027-01-10", "Roll or lapse by 2027-01-10"],
    ["China's 10% tariff on US goods", "China", "In force", "No change announced"],
    ["US pauses: Affiliates Rule, Section 301 ship fees, 178 exclusions", "US", "In force to 2027-01-10", "Roll or lapse by 2027-01-10"],
    ["Section 301 forced-labour tariff: 10% (Malaysia), 12.5% (China, Thailand)", "US", "In force since 2026-07-24", "No end date"],
    ["Section 232 tariff of 25% on a narrow set of advanced chips", "US", "In force since 2026-01-15", "No broader chip tariff found"],
    ["Section 301 overcapacity tariffs: China up to 20% (fallback 40%), Malaysia up to 18% (fallback 25%), EU, Japan, Korea, Taiwan up to 15%", "US", "Proposed 2026-11-25", "Comments 2027-01-05, hearings from 2027-01-25"],
    ["IEEPA refunds: $128.4B sent for payment by 2026-11-05, of about $166B", "US", "Being paid", "Government reply on class refunds 2026-12-09"],
    ["Licence rule for advanced AI chips to Indonesia, Malaysia, Singapore, Thailand, Brazil", "US", "In force on publication, expected 2026-11-19", "Licence decisions case by case"],
    ["US-Malaysia ART", "US and Malaysia", "Signed 2025-10-26, not ratified", "Talks on a 19% ceiling to Q1 2027"],
    ["US-Thailand ART", "US and Thailand", "Substantially concluded 2026-11-17, not signed", "Signing"],
    ["US-Cambodia and US-Indonesia ARTs", "US, Cambodia, Indonesia", "Signed, not in force", "Entry into force"],
    ["ACFTA 3.0 upgrade", "ASEAN and China", "In force 2026-12-01 for members that finished legal steps", "Others 60 days after notice"],
    ["ASEAN DEFA (digital trade)", "ASEAN", "Signed 2026-11", "Ratification"],
    ["Local Currency Transaction Framework MoU", "BNM, Bank Indonesia, Bank of Thailand, Bangko Sentral ng Pilipinas", "Signed 2026-11-13", "No volume target"],
    ["PBoC and Oman swap, 30 billion yuan, five years", "China and Oman", "Signed early 2026-11", "n/a"],
    ["Three-way declaration: UN reform, fuel supply, ICC, nuclear dialogue", "China, Russia, US", "Adopted 2026-11-19", "Nuclear dialogue announced, no date"],
    ["US and China action plan for strategic stability", "China and US", "Announced by China 2026-11-19", "No date"],
    ["OFAC GL 131L, talks on selling Lukoil International", "US", "Issued 2026-11-19", "Ends 2026-12-19 unless renewed"],
    ["EU price cap on Russian crude, $44.10 a barrel", "EU", "Set from 2026-02-01", "Later changes not confirmed"],
    ["EU-Indonesia CEPA", "EU and Indonesia", "Signed 2026-11-21", "Entry into force"],
    ["CPTPP joining talks with UAE, Indonesia, Philippines", "CPTPP members", "Agreed to open 2026-11-27", "Working groups"],
    ["EU-Mercosur interim agreement", "EU and Mercosur", "Applied provisionally since 2026-05-01", "Court opinion pending"],
]

# (id, event, date, desk, market, market_source, rule, lane)
prereg = [
    ("P23-01", "Putin attends the G20 Leaders' Summit in Miami in person", "2026-12-15", 8, 7, "Polymarket, Putin visits US by 31 Dec 2026, read 2026-12-02 (close, not the same question)",
     "Source: the Kremlin or the White House, or matching reports by Reuters, AP and Bloomberg. YES if Putin is physically present at the summit in Miami on 14 or 15 December 2026. Video or a stand-in does not count. Boundary: presence in the Miami area from 13 to 16 December with at least one meeting with a G20 leader there counts as YES even if he skips the formal session. Late rule: if the summit moves, the question follows the new date up to 2027-03-31, otherwise void. If reports stay unclear, wait up to 60 days, then void.", "R23A"),
    ("P23-02", "Trump and Xi meet in person between 2026-12-02 and 2026-12-31", "2026-12-31", 85, 96.5, "Polymarket, Will Trump meet with Xi Jinping by December 31, 2026, read 2026-12-02, thin volume",
     "Source: a readout by China's Foreign Ministry or the White House of an in-person meeting or talk between the two leaders. Phone or video calls do not count. Boundary: a meeting that starts on 31 December in either capital's time zone counts. Late rule (stated otherwise): readouts published by 2027-01-15 about a meeting inside the window count. After that the item resolves on what is public.", "R23A"),
    ("P23-03", "A second meeting of Xi, Putin and Trump together takes place by 2027-03-31", "2027-03-31", 7, None, "none found (R23A)",
     "Source: readouts by at least two of the White House, the Kremlin and China's Foreign Ministry of a meeting in which all three leaders take part at the same time, held from 2026-12-02 to 2027-03-31. A joint video call counts if two governments call it a meeting or talks. Being at the same summit without a joint session does not count. Boundary: a meeting on 31 March 2027 in any time zone counts. Late rule (stated otherwise): readouts published by 2027-04-07 count, then the item resolves NO on what is public.", "R23A"),
    ("P23-04", "A Russia and Ukraine ceasefire starts by 2027-03-31 and lasts at least 10 days", "2027-03-31", 12, 13.5, "Polymarket, Russia x Ukraine ceasefire by March 31, 2027, read 2026-12-02",
     "Source: follows the Polymarket rule. YES if a mutually agreed general halt to direct fighting across the main front starts by 23:59 Eastern European Time on 31 March 2027 and lasts at least 10 calendar days, as announced by both governments or confirmed by a consensus of credible reports. Local, holiday, energy-only or humanitarian pauses do not count. Boundary: a ceasefire starting on 31 March counts if it lasts 10 days. One that breaks before day 10 is NO. Late rule: the 10-day check may finish after 31 March. If the outcome is still unclear on 2027-04-15, wait up to 60 days, then void.", "R23A"),
    ("P23-05", "Russian and Ukrainian delegations meet in person in a new US-mediated round by 2026-12-31", "2026-12-31", 45, None, "none found (R23A)",
     "Source: at least two of the three governments, or both Reuters and AP. YES if official Russian and Ukrainian delegations meet face to face with US mediators present, anywhere, from 2026-12-02 to 2026-12-31. Face-to-face technical meetings on prisoner exchange in a US-mediated format count. Video calls do not count. Meetings of only one side with European officials do not count. Boundary: a meeting on 31 December in local time counts. Late rule (stated otherwise): confirmations published by 2027-01-07 count, then the item resolves on what is public.", "R23A"),
    ("P23-06", "China, Russia and the US sign or adopt a written text on nuclear weapons by 2027-06-30", "2027-06-30", 5, 10.95, "Polymarket, US-China-Russia nuclear deal by June 30, 2027, read 2026-12-02",
     "Source: follows the Polymarket rule, checked against official texts of the three governments. YES if all three sign or formally adopt a written text with a new commitment on nuclear weapons (limits, checks, test bans or use) from 2026-11-25 to 2027-06-30. It need not be legally binding. A text that only promises talks does NOT count, and neither does the 19 November 2026 declaration or a repeat of its words. Boundary: adoption on 30 June 2027 in any time zone counts. Late rule: if the outcome is unclear on 2027-07-15, wait up to 60 days, then void.", "R23A"),
    ("P23-07", "The US and China roll their truce again before 2027-01-11", "2027-01-10", 80, 85, "Kalshi, US and China extend trade truce before 11 Jan 2027, via an aggregator snapshot of 2026-12-02, very thin volume",
     "Source: official notices from both sides (MOFCOM or China's tariff commission, and BIS, USTR or the Federal Register). YES if, before 00:00 Beijing time on 11 January 2027, both extend or replace with a longer arrangement China's suspension of the extra 24% tariff and its export-control pause, and the US pauses of the Affiliates Rule and the Section 301 ship fees. Boundary: a notice published at 23:59 Beijing time on 10 January counts. A partial or one-sided extension is NO unless the other side confirms by the deadline. Late rule (stated otherwise): a notice dated on or before 10 January and published within 14 days after it counts. Otherwise the item resolves on what was public.", "R23B"),
    ("P23-08", "A final US Section 301 overcapacity tariff on Malaysian goods takes effect by 2027-06-30", "2027-06-30", 45, None, "none found (R23B)",
     "Source: the Federal Register. YES if a notice of final action covering Malaysia sets an effective date on or before 30 June 2027. Boundary: an effective date of exactly 30 June 2027 counts. A final rate of 0% or a suspension is NO. Late rule (stated otherwise): a notice dated on or before 30 June 2027 and published within 14 days after it counts. Otherwise the item resolves NO.", "R23B"),
    ("P23-09", "The combined general Section 301 rate on Malaysian goods is 19% or less on 2027-06-30", "2027-06-30", 70, None, "none found (R23B)",
     "Source: the US Harmonized Tariff Schedule (HTS), chapter 99 headings in force on 30 June 2027, as published by the US International Trade Commission. Read the general rate (forced labour plus any overcapacity rate) for Malaysian goods not under Section 232. Boundary: exactly 19.0% is YES. Higher product-specific rates do not count if the general rate is 19% or less. Late rule: if the HTS for that date is not published by 30 June 2027, wait up to 60 days, then void.", "R23B"),
    ("P23-10", "The US and Vietnam sign an Agreement on Reciprocal Trade by 2027-03-31", "2027-03-31", 65, None, "none found (R23B)",
     "Source: a White House or USTR statement that the agreement was signed. Boundary: a signing on 31 March 2027 in Washington time counts. A substantial conclusion or political statement without signature is NO. Late rule (stated otherwise): a statement published within 14 days after the deadline about a signing on or before it counts. Otherwise the item resolves NO.", "R23B"),
    ("P23-11", "Any SWIFT Global Currency Tracker edition shows the yuan at 3.5% or more of world payments", "2027-06-30", 20, None, "none found (R23B)",
     "Source: SWIFT Global Currency Tracker editions published from 2026-12-01 to 2027-06-30, headline global figure by value (not the figure that leaves out euro area payments). Boundary: 3.50% is YES, 3.49% is NO. Late rule: an edition dated on or before 30 June 2027 counts if published within 60 days after it. If SWIFT stops publishing the series, void.", "R23B"),
    ("P23-12", "Malaysia's exports to the US in January to March 2027 are above January to March 2026 in ringgit", "2027-04-20", 80, None, "none found (R23B)",
     "Source: the DOSM or MITI trade release for March 2027 (expected about 20 April 2027), first published figures. Boundary: equal values are NO. Late rule: if the release is late, wait up to 60 days after 20 April 2027, then void.", "R23B"),
]

data = {
    "lead": lead,
    "groups": [g_owner, g_china, g_asean, g_russia, g_watch],
    "extra": [
        {"id": "r23-t-timeline", "nav": "Timeline", "eyebrow": "Round 23 data", "title": "Dated timeline of events, October to December 2026",
         "cols": ["Date", "Event", "Place", "Source type"], "rows": timeline},
        {"id": "r23-t-measures", "nav": "Trade measures", "eyebrow": "Round 23 data", "title": "Trade and payment measures: in force, signed, announced or proposed",
         "cols": ["Measure", "Who", "Stage", "Next step"], "rows": measures},
        {"id": "r23-t-prereg", "nav": "New predictions", "eyebrow": "Round 23 data", "title": "New predictions, written down before the results",
         "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
         "rows": [[e, d, str(p), ("n/a" if m is None else f"{m} ({ms.split(',')[0]})"), r] for _, e, d, p, m, ms, r, _l in prereg]},
    ],
}

pre = [{"id": i, "event": e, "date": d, "desk": p, "market": m, "market_source": ms, "resolution_rule": r,
        "lane": l, "status": "open"} for i, e, d, p, m, ms, r, l in prereg]

desk = """# Round 23 Desk edits for site/index.html (draft, 2026-12-02)

Each old string occurs exactly once in site/index.html, and all edits apply in order. Lane claim ids in the header line. Edits D01, D05 and D06 sit inside script data strings, so their new text has no double quotes.

**D01** | R23B-12, R23B-13, R23B-14, R23B-08
- old: `Replacement tariffs left an effective rate near 7%, with up to about $175B of refunds owed`
- new: `Section 301 tariffs of 10% to 12.5% replaced them on 2026-07-24, and more Section 301 tariffs were proposed on 2026-11-25. By 2026-11-05 about $128B of refunds, with interest, had been sent to the Treasury for payment, out of about $166B paid (as reported, Round 23)`

**D02** | R23A-36, R23A-37, R23A-34
- old: `<div class="row"><span class="d">2026-12-14</span><p>Lisa Cook removal hearing, moved from 11-05 <span>· Fed independence</span></p></div>`
- new: `<div class="row"><span class="d">2026-12-14</span><p>Lisa Cook removal hearing, moved from 11-05 <span>· Fed independence</span></p></div>
        <div class="row"><span class="d">2026-12-14</span><p>G20 leaders' summit in Miami, to 12-15. Xi expected per the US State Department, not confirmed by Beijing. Putin invited, undecided on 11-26. First test after the 11-19 Xi, Putin and Trump meeting in Shenzhen <span>· summits and sanctions</span></p></div>`

**D03** | R23B-01, R23B-02, R23B-04, R23B-10, R23B-16
- old: `<div class="row"><span class="d">2027-01-10</span><p>China's export-control pause ends unless renewed again</p></div>`
- new: `<div class="row"><span class="d">2027-01-05</span><p>Comments due on proposed US Section 301 tariffs on China, Malaysia (up to 18%) and 12 other economies <span>· Malaysia exposure</span></p></div>
        <div class="row"><span class="d">2027-01-10</span><p>US and China truce ends unless renewed again: China's export-control pause and 24% tariff suspension, and the US pauses on the Affiliates Rule and ship fees <span>· tariffs and rails</span></p></div>
        <div class="row"><span class="d">2027-01-25</span><p>Hearings begin on the Section 301 proposals. Malaysia seeks 19% or less in all, decision expected in Q1 2027 <span>· Malaysia exposure</span></p></div>`

**D04** | R23B-16, R23B-17, R23B-20, R23B-06
- old: `<tr><td>Energy- or compute-indexed transfer bill</td><td class="num">none</td><td>First bill opens S3 in H2</td></tr>`
- new: `<tr><td>Energy- or compute-indexed transfer bill</td><td class="num">none</td><td>First bill opens S3 in H2</td></tr>
          <tr><td>US tariff on Malaysian goods (general rate)</td><td class="num">10%</td><td>Section 301 since 2026-07-24. Up to 18% proposed on 2026-11-25, fallback 25%. Malaysia seeks 19% or less in all. A final rate above 19% raises the export risk. Advanced AI chips to Malaysia need a US licence since 2026-11</td></tr>`

**D05** | R23B-37 (figure kept, tagged unofficial, not reprinted as new)
- old: `mBridge has handled about $55 billion in total (0.60).`
- new: `mBridge has handled about $55 billion in total, as reported, with no official source found by Round 23 (0.60).`

**D06** | R23B-01, R23B-08
- old: `Tariffs widened under Section 301 after the US-China suspension expires on 2026-11-10`
- new: `Tariffs widened under Section 301 (new rates proposed on 2026-11-25) after the US-China suspension, now extended to 2027-01-10, expires`
"""

def bad(s):
    return [c for c in ("—", "–", ";") if c in s]

out = json.dumps(data, ensure_ascii=False, indent=1)
pre_out = json.dumps(pre, ensure_ascii=False, indent=1)
problems = bad(out) + bad(pre_out) + bad(desk)
if problems:
    sys.exit(f"banned characters: {problems}")

# Check predictions: ids, count, fields, rule words.
if not 8 <= len(pre) <= 12 or len({p["id"] for p in pre}) != len(pre):
    sys.exit("predictions: need 8 to 12 unique ids")
for p in pre:
    r = p["resolution_rule"]
    if not ("Source" in r and "Boundary" in r and "Late rule" in r):
        sys.exit(f"{p['id']}: rule must name source, boundary and late rule")
    if not (p["market"] is None or isinstance(p["market"], (int, float))):
        sys.exit(f"{p['id']}: market must be a number or null")

# Check Desk edits: each old occurs once in the original page and once at its turn, applied in order.
html = open(os.path.join(here, "..", "site", "index.html"), encoding="utf-8").read()
edits = re.findall(r"\*\*(D\d+)\*\* \|[^\n]*\n- old: `(.*?)`\n- new: `(.*?)`\n", desk, re.S)
if len(edits) != desk.count("**D"):
    sys.exit("desk edits: could not parse every edit")
cur = html
for d, o, n in edits:
    if html.count(o) != 1 or cur.count(o) != 1:
        sys.exit(f"{d}: old text found {html.count(o)} times in the page and {cur.count(o)} times at its turn: {o[:60]}")
    line = html[html.rfind("\n", 0, html.find(o)) + 1: html.find("\n", html.find(o))]
    if line.lstrip().startswith("const ") and ('"' in n or "\\" in n or "\n" in n):
        sys.exit(f"{d}: new text sits in a script string and must not contain quotes, backslashes or newlines")
    cur = cur.replace(o, n, 1)

open(P("r23_data.json"), "w", encoding="utf-8").write(out)
open(P("prereg.json"), "w", encoding="utf-8").write(pre_out)
open(P("DESK_EDITS.md"), "w", encoding="utf-8").write(desk)

md = ["# DRAFT_R23 (readable export of r23_data.json)", "", "General education, not financial advice. As of 2026-12-02.", "", "## Lead: " + lead["title"], ""] + lead["paras"] + [""]
for g in data["groups"]:
    md += [f"## Group {g['id']}: {g['title']}", "", g["intro"], ""]
    for it in g["items"]:
        md += [f"### [{it['id']}] {it['q']} ({it['h']}, {it['s']}, {it['c']})", ""] + it["a"] + [""]
        md += [f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}", ""]
for t in data["extra"]:
    md += [f"## Table {t['id']}: {t['title']}", "", "| " + " | ".join(t["cols"]) + " |", "|" + "---|" * len(t["cols"])]
    md += ["| " + " | ".join(r) + " |" for r in t["rows"]] + [""]
md_text = "\n".join(md)
if bad(md_text):
    sys.exit(f"banned characters in DRAFT_R23.md: {bad(md_text)}")
open(P("DRAFT_R23.md"), "w", encoding="utf-8").write(md_text)
words = sum(len(" ".join([*it["a"]]).split()) for g in data["groups"] for it in g["items"])
print("ok: groups", len(data["groups"]), "items", sum(len(g["items"]) for g in data["groups"]), "tables", len(data["extra"]),
      "predictions", len(pre), "desk edits", len(edits), "answer words", words)
for g in data["groups"]:
    for it in g["items"]:
        print(" ", it["id"], len(" ".join(it["a"]).split()))
