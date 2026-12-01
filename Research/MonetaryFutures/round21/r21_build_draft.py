"""Build the Round 21 draft: r21_data.json, prereg.json, DESK_EDITS.md and a readable DRAFT_R21.md.
Usage: python3 -I round21/r21_build_draft.py   (run from the research root)"""
import json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(here, n)

def item(i, h, s, c, q, a, g, b, p):
    return {"id": f"R21-{i}", "mod": False, "h": h, "s": s, "c": c, "q": q, "a": a, "v": {"g": g, "b": b, "p": p}}

lead = {
    "title": "Who gets paid when machines do more of the work",
    "paras": [
        "The owner shared a talk called \"the real fourth sector\". Its story is simple. Economists split the economy into three sectors: taking from nature, making things, and serving people. The talk says a fourth sector is now growing, in which machines create value with almost no human work. If that is right, a person's place in the economy depends less on the work they do and more on what they own. The desk tested the talk's 14 claims against primary sources. Four hold, six hold in part, one is wrong, and three cannot be tested yet.",
        "The main correction is about measurement. The three sectors sort what is produced: wheat, cars, haircuts. Automation describes how it is produced. Wheat cut by a robot is still farm output. So an automated sector cannot be counted as a fourth slice of output. What can be counted is how income is split between pay for work and returns to owners, and who the owners are. On those measures the talk's direction fits the data. In Q3 2026 the US labor share was 53.0%, the lowest since the series began in 1947. Pay to employees was 49.8% of GDP, also the lowest since 1947. Company profits were 14.9% of GDP, the highest since 1947. The richest 1% of households held 50.9% of US stocks and funds, and the poorer half held 0.6%.",
        "The talk agrees with the desk's own earlier finding that the real split is between owning and not owning. That is exactly when the desk must be most careful. The labor share has fallen for several reasons, and machines are only one of them. This round sets out the case against the desk's reading next to the case for it. It also measures the owner's three \"complexes\" (military, tech and finance) by size, profit, concentration and lobbying, and says plainly what those numbers cannot show. This page is general education, not financial advice.",
    ],
}

g_video = {
    "id": "r21-video", "nav": "The talk, tested", "eyebrow": "Round 21, lane R21A",
    "title": "A good story with three wrong turns",
    "intro": "The history in the talk is mostly right. Two claims are wrong or overstated: the windmills of 1086, and the idea that economists could not imagine output without workers. The third wrong turn is the biggest: an automated sector is not a fourth sector of output. It is a question of who gets paid.",
    "items": [
        item(1, "H0", "confirmed", 90, "Does the history in the talk hold up?", [
            "Mostly, yes. Allan Fisher of New Zealand set out three sectors in a 1935 book, after a 1933 article. Colin Clark built on it in 1940 and measured the sectors by counting workers. The talk's numbers for England in 1381 match the estimates of the economic historians Broadberry, Campbell and van Leeuwen (2013): farming and other extraction 45.5% of output, making things 28.8%, services 25.7%. For Britain in 1851 they give 18.7%, 32.1% and 49.2%. In 1851 industry employed 45.6% of workers, so the talk is right that jobs and value told different stories.",
            "For the US today the talk says about 1%, under 20% and about 80%. The Bureau of Economic Analysis (BEA) gives farming 0.8% of value added in Q2 2026, or 2.4% with mining, goods 16.3%, and services 83.7% including government. US farm output is nearly three times its 1948 level (USDA Economic Research Service). So sectors shrink as a share without disappearing, as the talk says.",
            "Two details are off. England did not have thousands of windmills in 1086. The Domesday Book records about 6,000 mills, nearly all water mills. English windmills appear from the 1180s. And official statistics do not use three sectors. The US and UN systems use about 20 sectors, although the World Bank, the International Labour Organization and China also publish a three-way split. The quote that Fisher said services existed long before the modern economy was not found in his texts.",
        ], "Sector shares before 1700 are careful estimates by historians, not records of the time. Use them for the broad picture, not for exact decimals.",
           "Value and jobs can move apart. In 1851 industry had the most workers, but services made the most value. The same gap may open again as machines take tasks.",
           "Food did not vanish when farming shrank. It got cheaper to make, so it became a small share of a much larger economy."),
        item(2, "H0", "confirmed", 85, "Could economists really not imagine output without workers?", [
            "No, that claim is too strong. It is true that the textbook formula most students learn (the Cobb-Douglas production function) gives zero output when labor is zero. But economists have studied the other case for almost a century. John Maynard Keynes wrote about \"technological unemployment\" in 1930. Joseph Zeira modelled automation in 1998. Daron Acemoglu and Pascual Restrepo built a model of tasks moving from people to machines (2018 and 2019). Philippe Aghion, Benjamin Jones and Charles Jones asked what happens to growth when almost all tasks are automated (2017). William Nordhaus tested the data for signs of an \"economic singularity\" in 2021. Anton Korinek and Donghyun Suh modelled a full move to artificial general intelligence in 2024.",
            "The talk also cites \"an economist at Google DeepMind\" on a \"relational sector\", where the human is the product. That is Alex Imas, writing with Koh and Legg in an essay dated 29 October 2026. Their essay expects this human sector may employ much of the workforce at high real wages. So the source the talk cites sees a different ending from the talk's own forecast.",
        ], "When a talk says experts never thought of something, check the literature first. Here the claim fails, but the talk's question is still a fair one.",
           "Research on automation is large and old. The live debate is not whether machines can replace work, but how fast prices, wages and new jobs adjust.",
           "Economists did imagine a world with little human work. They disagree about who would get the income in it."),
        item(3, "H1", "plausible", 75, "Is \"the automated sector\" a real fourth sector?", [
            "Not as a sector of output. Fisher and Clark sorted the economy by what is produced: food and raw materials, made goods, services. Every product sits in one of them. \"Automated\" describes which input does the work. A robot farm is still farming, and an AI-written legal draft is still a legal service. So an automated sector would cut across all three sectors instead of sitting beside them. The talk accuses the fourth and fifth sector proposals of a category error. Its own fourth sector has a version of the same problem.",
            "The strongest form of the talk's case is fair. Sectors were never drawn by output alone. \"Manufacturing\" first meant making by hand, and Clark's secondary sector was partly defined by large-scale, machine-heavy methods. Statisticians already publish cross-cutting \"satellite accounts\", such as BEA's digital economy account. An automation account of that kind would be legitimate. And the talk's practical point holds: the share of value that pays no wage matters for households, taxes and money, and GDP alone hides it.",
            "No statistical office publishes \"the share of output made by machines\", and the desk found none. A robot factory's profit is paid to its owners, not to the robot, so machine value cannot be split from human value inside one firm. What can be measured now is the split of income between pay and returns to owners (the labor share), the share of household income that comes from owning things, and who owns. The panel below tracks those three.",
        ], "Measure the split between pay and profit, and who owns the profit. Those numbers already exist and are revised on a fixed timetable.",
           "Calling it a new sector does not change the figures firms report. The useful question for a business is how much of its value added goes to pay.",
           "A machine does not earn a wage. Its earnings go to whoever owns it. So the question for a household is what it owns, not which sector it works in."),
        item(4, "H2", "plausible", 65, "Does the talk's \"ten times bigger\" arithmetic hold?", [
            "The sum is right. If today's economy is 1 and it grows to 10, and machines make 90% of the value, then the human part is 1, the size of today's whole economy. The talk concludes that all new growth goes to the owners of the machines. That follows only if four things also hold.",
            "First, prices must not fall. When a sector's output gets much cheaper to make, its share of total value usually shrinks. Farming fell from 45.5% of England's output in 1381 to under 1% of America's in 2026, while producing far more food. Aghion, Jones and Jones show that with this effect the owners' share can stay well below 100% even as more tasks are automated. Second, workers buy the cheap automated goods, so their real living standards can rise even if their share falls. Third, automated firms still pay engineers and managers, and that pay counts as labor income. Fourth, \"owners\" can include pension funds, public funds and the state through taxes. Who they are depends on policy and saving.",
            "So the talk's conclusion is a real risk under today's ownership, not a law of arithmetic. Ownership today is very concentrated (see the panel), which is why the risk is real.",
        ], "If more output comes without wages, the fair-share question becomes a question of who owns the machines and how their income is taxed.",
           "Cheaper output can shrink a sector's share of value even while its volume grows. A high automated share of value is an assumption, not a certainty.",
           "Your share of the pie can fall while your slice still grows. Whether it grows depends on prices, wages and whether you own any of the machines."),
    ],
}

g_paid = {
    "id": "r21-paid", "nav": "Who gets paid", "eyebrow": "Round 21, lanes R21A and R21B",
    "title": "Who gets paid: a panel the desk will re-check every round",
    "intro": "Pay to workers is at its lowest share of US output since 1947, and company profits are at their highest. Income from owning things is a bigger slice of household income than in 1970 or 2000. These facts fit the talk's direction. They do not show that machines are the cause.",
    "items": [
        item(5, "H0", "confirmed", 90, "How much of US output goes to pay, and how much to profit?", [
            "The Bureau of Labor Statistics (BLS) publishes the labor share: the part of business output paid to workers as pay and benefits. It was 53.0% in Q3 2026 (preliminary, released 5 November 2026), \"the lowest level in the series\", which begins in 1947. The 52.8% for Q2 2026 that this page quoted before came from an older version of the data. The annual revision of the national accounts raised it. A revised Q3 figure is due on 8 December 2026, so the number can move again.",
            "Other measures point the same way. Pay to employees was 49.8% of GDP in Q3 2026, the lowest quarter since 1947 (it peaked at 58.5% in Q1 1970). Company profits were 14.9% of GDP, the highest since 1947. The previous high was 13.5% in Q4 2025. Productivity rose 3.6% at an annual rate in Q3 2026 while unit labor costs fell. (These BEA shares are the desk's own sums from BEA data.)",
            "What the labor share counts matters. It covers nonfarm business, about three quarters of output. A chief executive's pay counts as labor. For the self-employed, BLS assumes an average wage and counts the rest of their income as capital. The other 47% is not all profit either. It includes interest, rent, and the cost of machines and software wearing out.",
        ], "A record low on one quarter's preliminary figure is fragile. The record has been broken several times in a row, and each version was later revised.",
           "Profits at a record share of GDP while pay is at a record low means business gains are landing in margins more than in wages, for now.",
           "For every 100 dollars of business output, about 53 go to the people who work there. In 1947 it was about 66."),
        item(6, "H1", "plausible", 70, "Is the fall in the labor share caused by machines, or by something else?", [
            "Researchers have found many causes, and they overlap. One review (Grossman and Oberfield, 2022) says the papers together explain the fall \"many times over\". Automation of tasks is one cause (Acemoglu and Restrepo). Cheaper machines are another: a 25% fall in the price of investment goods since 1975 explains about half of a 5 point global fall (Karabarbounis and Neiman, 2014). Other causes are not about machines. A few very large firms with high profit margins took more of the sales (Autor and others, 2020). Average markups over cost rose from 21% in 1980 to 61% in 2016 (De Loecker, Eeckhout and Unger, 2020).",
            "Part of the fall is about how it is counted. About a third of the long fall in the headline share comes from how the income of the self-employed is split (Elsby, Hobijn and Sahin, 2013). Another study finds the fall is mostly explained by counting software and research as investment since 1999 (Koh and others, 2020). Outside housing and after the cost of wear and tear, the owners' share has risen little (Rognlie, 2015). The fall also began around 2000, before modern robots spread and long before today's AI.",
            "The desk's verdict: the labor share is the right number to watch, but it is not \"the automated slice\". It moves for at least six reasons. Reading every fall as automation would be the flattery the desk must avoid. The desk keeps its reading that the split is between owning and not owning, and rates it plausible, not confirmed.",
        ], "If the cause is market power, the answer is competition policy. If it is automation, the answer is about ownership and tax. The evidence supports some of both.",
           "Higher markups raise profits without any machine doing more work. Firms should not read record margins as proof of a technology shift.",
           "A falling share can come from robots, from bigger firms charging more, or from accounting changes. The panel tries to tell these apart over time."),
        item(7, "H0", "confirmed", 85, "How much household income comes from owning things, and who owns?", [
            "In October 2026, rent, interest and dividends were 21.4% of US personal income. In January 1970 they were 15.4%, and in January 2000, 18.7%. Compared with pay and government transfers together, income from owning rose from 0.19 to 0.27. This is a rough version of the talk's first proposed measure. It is not exact: \"interest\" includes interest earned inside pension and insurance funds, and business owners' income mixes pay for work with returns on their capital. (These shares are the desk's own sums from BEA data.)",
            "Ownership is very concentrated. In Q2 2026 the richest 1% of households held 50.9% of US stocks and investment funds, the richest 0.1% held 25.0%, and the poorer half held 0.6% (Federal Reserve Distributional Financial Accounts). In 1989 the top 1% held 42.8%. For total wealth, the top 1% held 32.5% and the poorer half 2.3%.",
            "The case against reading this as a closed club is real. Tens of millions of people own shares through retirement accounts. Government transfers were 18.9% of personal income in October 2026, so the state already moves a large slice of income. And real wages can rise while the share falls. What would support the desk's reading: more record lows after revisions, a rising share of income from owning, and rising concentration in the next Federal Reserve update.",
        ], "Income from owning things is often taxed at lower rates than wages. As its share grows, so does the question of how it is taxed.",
           "Concentrated ownership means the gains from record profits reach a narrow group directly, and others mostly through pensions.",
           "Half of all US stocks belong to the top 1% of households. The poorer half own less than 1 in every 100 dollars of them."),
        item(8, "H0", "confirmed", 85, "What does the panel show for Malaysia?", [
            "Malaysian employees received 33.9% of GDP as pay in 2025, up from 33.6% in 2024 (Department of Statistics Malaysia, DOSM, released 29 July 2026). DOSM linked the rise partly to the minimum wage of RM1,700 and the new civil service pay scheme. The Twelfth Malaysia Plan aimed for 40% by 2025, and that target was missed. The Thirteenth Plan sets 40% by 2030. Do not put 33.9% next to the US 53.0%. They count different things. The closest US comparison is pay as a share of gross domestic income, which was 50.9% in 2025.",
            "In the 2024 household income survey, paid jobs gave 62.9% of mean household income, self-employment 14.8%, property and investment 11.7%, and transfers 10.6% (DOSM). The property figure may include the estimated rent of people who own their homes, so it is not the same measure as the US 21.4%. Ordinary Malaysians also own capital through public funds. The EPF retirement fund paid a 6.15% dividend for 2025 on RM1,409 billion of investments. PNB manages RM365.3 billion, and its ASB fund paid 5.75 sen per unit for 2025.",
            "Malaysia shows that a low employee share is not mainly about machines. Malaysia has a much lower employee share than the US with far less automation. Economic structure matters too: many self-employed people, commodity profits, and foreign-owned firms. Malaysia is not in the public robot ranking of the International Federation of Robotics (IFR). For comparison, there are 323 industrial robots per 10,000 factory workers in the US, 1,066 in Korea and 193 in China, against a world average of 152 (2025 data).",
        ], "Malaysia already has an official target for the employee share. That makes the question of who gets paid a live policy question there, not only a forecast.",
           "Low employee share can come from structure, not only automation. Firms in Malaysia face wage policy aimed at lifting that share.",
           "For every 100 ringgit of Malaysia's output, about 34 go to employees as pay. Many people also own a small part of the country's capital through EPF and ASB."),
        item(9, "H1", "confirmed", 80, "Does anyone already pay income from wealth the public owns together?", [
            "Yes, in a few places. This is the talk's second proposed measure. Norway's sovereign fund held NOK 22,014 billion at the end of Q3 2026, about NOK 3.9 million per resident (the desk's own sum). Norwegians do not receive it as cash. The state spends a capped share of the fund's expected return through the budget. Alaska paid every eligible resident USD 1,200 in 2026, including a USD 200 energy relief payment. In Malaysia, PNB paid a record RM15.3 billion to 13.1 million unitholders for 2025, but only people who bought units receive it.",
            "No statistical office publishes \"the share of household income from publicly owned wealth\". In each case the payments are small next to wages. That gap is the honest reading today.",
        ], "Public funds are one working answer to the question of who owns the machines. Each case has its own rules on how much is spent and who receives it.",
           "Large public funds are major shareholders in listed firms around the world, so they already share in corporate profits.",
           "Some countries already give people a share of income from wealth held together. Today it is small next to wages."),
    ],
}

g_complex = {
    "id": "r21-complexes", "nav": "Military, tech, finance", "eyebrow": "Round 21, lane R21B",
    "title": "Military, tech and finance by the numbers",
    "intro": "The owner asked whether the military, tech and finance \"complexes\" can be measured. They can be measured by size, profit, concentration and lobbying spending. The numbers show where money and lobbying gather. They cannot show that any group controls policy.",
    "items": [
        item(10, "H0", "confirmed", 85, "How big is the military side?", [
            "The phrase \"military-industrial complex\" comes from President Eisenhower's farewell address of 17 January 1961. US national defense spending was USD 965.2 billion in fiscal year 2026, up 5.3%. That is 13.1% of federal spending and about 3.0% of GDP (Monthly Treasury Statement, the desk's own sums). In the same year, net interest on the federal debt cost more: USD 1,051.8 billion. World military spending was USD 2,887 billion in 2025, the 11th rise in a row, and the US was 33% of it (SIPRI).",
            "Contracts are concentrated. Five firms (Lockheed Martin, RTX, Boeing, General Dynamics and Northrop Grumman) received USD 771 billion of USD 2.4 trillion in Pentagon contracts from 2020 to 2024, about a third. That figure comes from a study by authors who argue for lower military spending (Hartung and Semler, 2025), built from federal contract data. The same five firms reported USD 62.7 million in federal lobbying spending in 2025 (Lobbying Disclosure Act filings, the desk's own sum).",
        ], "Defense is a large and concentrated buyer. A third of contract money going to five firms is a fact about the market, not proof of how decisions are made.",
           "Defense firms depend on one main customer, which makes lobbying a normal part of their business.",
           "Of every 100 dollars the US federal government spent in 2026, about 13 went to defense and about 14 to interest on its debt."),
        item(11, "H0", "confirmed", 85, "How big is the tech side?", [
            "President Biden warned of a possible \"tech-industrial complex\" in his farewell address of 15 January 2025. Official statistics make tech hard to measure. BEA's information industry was 5.9% of GDP in Q2 2026, up from 4.7% in 2007. That understates tech, because Amazon's shop counts as retail and Apple's devices as manufacturing.",
            "Market measures show more weight. The ten largest companies were 38.5% of the S&P 500 index on 30 November 2026 (State Street's SPY fund holdings). One report put it at 43% in July 2026. Amazon, Alphabet, Microsoft and Meta spent about USD 209 billion on capital investment in Q3 2026 alone, roughly 2.5% of that quarter's GDP (company releases, mixed definitions). Spending on computers and software was about 44% of US real growth in the four quarters to Q3 2026, before subtracting imports. The five largest platform firms reported USD 76.9 million in lobbying spending in 2025.",
        ], "A few firms now carry a large share of the stock market and of business investment. That concentration matters for financial stability as well as for policy.",
           "AI investment is large enough to move national growth figures, but much of the equipment is imported, so the net effect on GDP is smaller.",
           "Ten companies make up more than a third of the main US share index. Many retirement savings depend on how they do."),
        item(12, "H0", "confirmed", 80, "How big is the finance side?", [
            "The economist Jagdish Bhagwati wrote of a \"Wall Street-Treasury complex\" in 1998, and an IMF official disputed it in the same journal. Finance and insurance were 9.0% of US GDP in Q2 2026, up from 7.5% in 2007. The financial sector earned 22.8% of domestic company profits in Q3 2026 (the desk's own sum from BEA data). That share was over 40% in late 2001 and about 29% in 2006 and 2019, so it is not at a peak.",
            "Index funds have grown. The three largest index fund managers held an average combined stake of 20.5% in S&P 500 companies in 2017, up from 5.2% in 1998, and cast about a quarter of the votes at their meetings (Bebchuk and Hirst, 2019). The desk found no newer peer-reviewed figure. The five largest banks reported USD 19.3 million in lobbying spending in 2025. Finance also lobbies through trade groups: SIFMA USD 9.0 million, the American Bankers Association USD 7.6 million, and the Investment Company Institute USD 4.9 million.",
        ], "Index managers hold stakes for millions of savers. Their voting power is a growing governance question, which the desk may take up as its own question later.",
           "Finance's share of profits is below its past peaks. The bigger change is how much of company ownership now runs through a few fund managers.",
           "If you have a pension or index fund, you likely own a tiny part of these firms through a few large managers."),
        item(13, "H1", "plausible", 75, "What can these numbers show, and what can they not?", [
            "They can show where money pools: profits at a record share of GDP, concentrated share ownership, and a handful of firms with a large share of military contracts and of the stock index. They can show where lobbying spending pools: in 2025 the five platform firms spent more than the five defense firms, which spent more than the five banks (company filings only). Total federal lobbying was about USD 5.1 billion in 2025 by one count, a record (secondary report). Health care lobbied more than any of the three in 2024.",
            "They cannot show that any group controls policy. Lobbying spending measures effort, not success, and many campaigns fail. They cannot show cause: concentration can come from scale, networks and better products, not only political links. And three sectors growing at the same time is not proof that they act together.",
            "The strongest counter-reading: defense is about 3% of GDP and cost less than interest in 2026. Finance's share of profits is below past peaks. USD 77 million of tech lobbying is tiny next to about USD 209 billion of investment in one quarter. Index funds mostly vote with company boards. These numbers are a map of size and influence spending, not a map of power.",
        ], "Measure, then argue. Size and lobbying are facts that can be checked each year. Claims of control need evidence about decisions, not only about money.",
           "Every large sector lobbies. The useful comparison is lobbying against the size of the money at stake, which is small in each case.",
           "Big numbers show where money gathers. They do not by themselves prove who is in charge."),
    ],
}

g_money = {
    "id": "r21-money", "nav": "What it means for money", "eyebrow": "Round 21, lane R21B",
    "title": "If pay shrinks as a share, the tax base and the budget feel it",
    "intro": "The US federal budget leans on taxes on pay. If more income goes to owners and less to workers, those taxes grow more slowly than the economy. Malaysia's budget leans less on taxes on pay.",
    "items": [
        item(14, "H1", "plausible", 75, "What happens to taxes if pay shrinks as a share of income?", [
            "In fiscal year 2026, US federal receipts were USD 5,403.3 billion. Individual income taxes were 52.7%, payroll taxes 33.5%, and corporate income taxes 7.1%, down from 8.6% in 2025 (Monthly Treasury Statement, the desk's own shares). The deficit was USD 1,992.5 billion, about 6.2% of GDP. Social Security is paid mainly from payroll tax on wages up to a cap of USD 184,500 in 2026. The payroll tax does not apply to dividends, interest, rent or capital gains. The 2026 Trustees Report says the main retirement fund can pay full benefits until the end of 2032, and about 78% after that unless the law changes.",
            "The desk's reasoning, not data: if more income goes to owners, the payroll tax base grows more slowly than the economy, and Social Security's finances get harder. Income from owning is often taxed at lower rates than wages, so federal receipts could fall as a share of GDP unless the law changes. One puzzle to check: corporate tax receipts fell 15.6% in fiscal 2026 while profits reached a record share of GDP. Faster write-offs for investment under the 2025 tax law are a likely reason, but the desk has not confirmed it.",
            "Interest on the federal debt now costs more than defense. Interest is income to bond holders, so the budget itself now sends a large flow to owners of financial assets. This links the who-gets-paid panel to the desk's core question about debt and money.",
        ], "A tax system built on wages was designed for an economy where most income was wages. If that changes, the tax mix becomes a central policy question.",
           "Record profits are not turning into record corporate tax, for now. Watch whether that is a one-off from investment write-offs.",
           "Social Security is paid from taxes on pay. If pay grows more slowly than the economy, the system gets harder to fund."),
        item(15, "H1", "confirmed", 80, "How does Malaysia's budget compare?", [
            "Malaysia's federal revenue was RM336.1 billion in 2025. Company income tax was 29.1%, individual income tax 13.5%, petroleum income tax 5.4%, sales and service tax 16.6%, and investment income, mainly dividends from state-owned firms, 13.1% (Ministry of Finance, Fiscal Outlook 2027).",
            "So Malaysia already leans on company tax more than on personal income tax, the opposite of the US. And more than a tenth of revenue already comes from owning things. In that narrow sense, Malaysia's budget is less exposed to a fall in the share of pay than the US budget. It is more exposed to company profits and oil.",
        ], "Malaysia's tax mix already follows profits more than wages. Its risks come more from commodity prices and company earnings.",
           "Company tax is the largest single tax in Malaysia, so company profits matter directly for the budget.",
           "In Malaysia, more of the government's money comes from companies and state-owned firms than from taxes on people's pay."),
        item(16, "H1", "plausible", 70, "What does this change in the desk's answer?", [
            "The desk's core answer does not change: energy will not become the money people spend, but it is becoming the hard limit on what money can buy. This round adds a lens for the second half of that story, which is about who receives the income from the machines and power plants that money builds. The desk will re-check the who-gets-paid panel every round, and has written dated predictions on it.",
            "What would count against the desk's ownership-gap reading: the labor share climbing back above 53.5%, the share of income from owning things falling, the top 1% share of stocks falling, or evidence that the owners' share, after wear and tear and outside housing, is flat. What would count for it: more record lows after revisions, and rising concentration. The scenario odds for 2028 stay at 62/15/1/22, because this round adds a lens, not a new event.",
        ], "The panel gives a fixed, dated set of numbers to judge policy by, instead of stories.",
           "The same panel helps a business see whether gains are reaching wages or margins.",
           "If machines make more of the value, what you own matters more. The panel tracks whether that is really happening."),
    ],
}

verdicts = [
    ["V01. With zero labor the textbook formula gives zero output, and economists could not imagine otherwise", "Holds in part", "True of the common Cobb-Douglas formula. False that it was unimagined: Keynes 1930, Zeira 1998, Acemoglu and Restrepo, Aghion, Jones and Jones, Nordhaus 2021, Korinek and Suh 2024"],
    ["V02. Fisher (1935) and Clark (1940) built the three-sector model, Clark counted workers", "Holds", "Fisher's 1935 book followed a 1933 article. Clark measured by working population"],
    ["V03. Fisher said services existed long before the modern economy", "Cannot be tested", "Not found in Fisher's texts. Plausible in substance"],
    ["V04. England 1381: about 45%, under 30%, about 26%", "Holds", "Broadberry and others: 45.5%, 28.8%, 25.7%"],
    ["V05. Britain 1851: under 20%, about 32%, about 50% by value, industry nearly half of jobs", "Holds", "18.7%, 32.1%, 49.2%. Industry 45.6% of jobs"],
    ["V06. US today: about 1%, under 20%, about 80%, more food than ever", "Holds in part", "Farming 0.8% (2.4% with mining), goods 16.3%, services 83.7% with government (BEA, Q2 2026). Farm output nearly 3 times 1948"],
    ["V07. Fourth and fifth sector proposals sort jobs, so official statistics keep three sectors", "Holds in part", "Both versions are real. Only the textbook version sorts jobs. Official systems use about 20 sectors"],
    ["V08. A Google DeepMind economist describes a relational sector", "Holds", "Alex Imas, with Koh and Legg, 29 October 2026. They expect it may employ much of the workforce"],
    ["V09. The real fourth sector is value made with negligible human input", "Cannot be tested", "A definition, not a fact. As a measure it mixes what is made with how it is made"],
    ["V10. England had thousands of windmills by 1086", "Wrong", "Domesday's mills were nearly all water mills. English windmills appear from the 1180s"],
    ["V11. Labor share 52.8% in Q2, lowest since 1947", "Holds in part", "Right for the September 2026 data. Now 53.0% in Q3 2026, still a record low on revised data. Not a measure of automation"],
    ["V12. Ten times growth with 90% automated means all new growth goes to owners", "Holds in part", "The sum is right. The conclusion depends on prices, wages and who owns the machines"],
    ["V13. Two new measures: income from owning, and income from public wealth", "Holds in part", "The first can be roughly built from BEA data (21.4%). No official series exists for the second. The book was not confirmed from a primary source"],
    ["V14. Machines will make 75% to 90% of value within decades, and near 99% later", "Cannot be tested", "A forecast. The panel lists what would count for and against"],
]

panel = [
    ["US labor share, nonfarm business", "53.0%, lowest since 1947", "Q3 2026 (preliminary)", "BLS, 2026-11-05", "Revised 2026-12-08. Above 53.5% would weaken \"still falling\""],
    ["US pay to employees, share of GDP", "49.8%, lowest since 1947 (peak 58.5% in 1970)", "Q3 2026", "BEA, desk's own sum", "Q4 2026 above 50.5% would make Q3 a low point"],
    ["US company profits, share of GDP", "14.9%, highest since 1947", "Q3 2026", "BEA, desk's own sum", "Q4 2026 profits, spring 2027"],
    ["US income from rent, interest and dividends, share of personal income", "21.4% (15.4% in 1970, 18.7% in 2000)", "October 2026", "BEA, desk's own sum", "Falls first if interest rates fall"],
    ["US government transfers, share of personal income", "18.9%", "October 2026", "BEA, desk's own sum", "November data, late December 2026"],
    ["US stocks and funds held by the top 1% and by the poorer half", "50.9% and 0.6% (top 1% held 42.8% in 1989)", "Q2 2026", "Federal Reserve DFA", "Q3 2026 update, late December 2026"],
    ["US net worth held by the top 1% and by the poorer half", "32.5% and 2.3%", "Q2 2026", "Federal Reserve DFA", "Same update"],
    ["Industrial robots per 10,000 factory workers", "Korea 1,066, US 323, China 193, world 152. Malaysia not ranked", "2025 data", "IFR World Robotics 2026", "Do not compare across editions. China's count method changed"],
    ["Malaysia pay to employees, share of GDP", "33.9% (target 40% by 2030)", "2025", "DOSM, 2026-07-29", "Next release about July 2027"],
    ["Malaysia household income from property and investment", "11.7% (paid jobs 62.9%, self-employment 14.8%, transfers 10.6%)", "2024", "DOSM Household Income Survey", "May include estimated rent of home owners"],
    ["Malaysia EPF dividend and ASB payout", "EPF 6.15%, ASB 5.75 sen per unit", "2025", "EPF, PNB", "ASB late December 2026, EPF early 2027"],
]

complexes = [
    ["Where the term comes from", "Eisenhower, 17 January 1961", "Biden, 15 January 2025", "Bhagwati, \"Wall Street-Treasury complex\", 1998"],
    ["Size", "Defense USD 965.2B, about 3.0% of GDP (FY2026). Net interest was larger", "Information industry 5.9% of GDP (Q2 2026), an undercount", "Finance and insurance 9.0% of GDP (Q2 2026)"],
    ["Concentration", "Five firms got about a third of USD 2.4T in contracts, 2020 to 2024", "Top ten firms 38.5% of the S&P 500 (2026-11-30)", "Three index managers held 20.5% of S&P 500 firms on average (2017)"],
    ["Profit or investment", "n/a", "Four cloud firms invested about USD 209B in Q3 2026", "22.8% of domestic company profits (Q3 2026), below past peaks"],
    ["Lobbying, five largest firms, 2025", "USD 62.7M", "USD 76.9M", "USD 19.3M, plus trade groups (SIFMA USD 9.0M, ABA USD 7.6M)"],
    ["What it cannot show", "Control of decisions", "Control of decisions", "Control of decisions"],
]

prereg = [
    ("P21-01", "BLS revised Q3 2026 nonfarm business labor share is 53.0% or lower", "2026-12-08", 55, "YES if the revised Q3 2026 figure in the BLS Productivity and Costs release of 2026-12-08 is 53.0 or lower, as printed to one decimal (53.0 counts as YES). If the release is late, wait up to 60 days, then void."),
    ("P21-02", "BLS first estimate of the Q4 2026 nonfarm business labor share is below 53.5%", "2027-02-28", 75, "First BLS Productivity and Costs release with Q4 2026 (expected early February 2027). YES if below 53.5, as printed to one decimal. Exactly 53.5 is NO. If not published by 2027-02-28, wait up to 60 days, then void."),
    ("P21-03", "US corporate profits (with IVA and CCAdj) are 14.5% of GDP or more in Q4 2026", "2027-03-31", 60, "First BEA release with Q4 2026 profits. Profits divided by nominal GDP for Q4 2026, rounded to one decimal. 14.5 counts as YES. If not published by 2027-03-31, wait up to 60 days, then void."),
    ("P21-04", "The financial sector's share of US domestic corporate profits is below 24.0% in Q4 2026", "2027-03-31", 70, "Same BEA release as P21-03. Financial industries line divided by domestic industries line (with IVA and CCAdj), one decimal. 24.0 is NO. Late rule as P21-03."),
    ("P21-05", "The top 1% share of US corporate equities and mutual fund shares is 51.0% or higher in 2026:Q3", "2027-01-31", 50, "Federal Reserve Distributional Financial Accounts, first file containing 2026:Q3 (top 0.1% plus the next 0.9%). 51.0 counts as YES. If not published by 2027-01-31, wait up to 60 days, then void."),
    ("P21-06", "PNB declares an ASB distribution for financial year 2026 of 5.75 sen per unit or more", "2026-12-31", 65, "Total ASB distribution per unit including any bonus, as announced by PNB. 5.75 counts as YES. If not announced by 2026-12-31, wait up to 60 days, then void."),
    ("P21-07", "EPF declares a 2026 dividend of 6.00% or more on conventional savings", "2027-05-31", 60, "Conventional savings dividend rate as announced by EPF. 6.00 counts as YES. Void if not announced by 2027-05-31."),
    ("P21-08", "The five platform firms' self-filed federal lobbying spending for 2026 exceeds their 2025 total of USD 76.9 million", "2027-02-20", 55, "Lobbying Disclosure Act filings for Meta, Alphabet (Google Client Services), Amazon, Apple and Microsoft, latest amendment per quarter, self-filed expenses only, summed by the desk. Exactly 76.9 million is NO. If any Q4 2026 filing is missing on 2027-02-20, wait up to 60 days, then void."),
]

data = {
    "lead": lead,
    "groups": [g_video, g_paid, g_complex, g_money],
    "extra": [
        {"id": "r21-t-verdicts", "nav": "Verdicts", "eyebrow": "Round 21 data", "title": "The talk's 14 claims, graded", "cols": ["Claim", "Verdict", "Why"], "rows": verdicts},
        {"id": "r21-t-panel", "nav": "Who gets paid", "eyebrow": "Round 21 data", "title": "Who gets paid: the panel the desk will re-check", "cols": ["Measure", "Reading", "As of", "Source", "Next check"], "rows": panel},
        {"id": "r21-t-complexes", "nav": "Three complexes", "eyebrow": "Round 21 data", "title": "Military, tech and finance by the numbers", "cols": ["Measure", "Military", "Tech", "Finance"], "rows": complexes},
        {"id": "r21-t-prereg", "nav": "New predictions", "eyebrow": "Round 21 data", "title": "New predictions, written down before the results", "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
         "rows": [[e, d, str(p), "n/a", r] for _, e, d, p, r in prereg]},
    ],
}

pre = [{"id": i, "event": e, "date": d, "desk": p, "market": None, "market_source": "none found (R21B)", "resolution_rule": r,
        "lane": "R21B", "status": "open"} for i, e, d, p, r in prereg]

desk = """# Round 21 Desk edits for site/index.html (draft, 2026-12-01)

Each old string occurs exactly once in site/index.html and all edits apply in order. Lane claim ids in the header line.

**D01** | R21A labour share, R21B row D
- old: `<li>AI gains are landing in margins: unit profits up 43% annualized, labor share at a record low 52.8%.</li>`
- new: `<li>Gains are landing in margins: in Q3 2026 company profits reached 14.9% of GDP, the highest since 1947, and the labor share fell to 53.0%, the lowest. The causes are debated (Round 21).</li>`

**D02** | R21A labour share, R21B rows A and D
- old: `<tr><td>US labor share</td><td class="num">52.8%</td><td>Further record lows strengthen the ownership-gap case</td></tr>`
- new: `<tr><td>US labor share</td><td class="num">53.0%</td><td>Q3 2026, a record low on revised data. Further lows strengthen the ownership-gap case. Above 53.5% weakens it</td></tr>
          <tr><td>Top 1% share of US stocks and funds</td><td class="num">50.9%</td><td>Q2 2026 (42.8% in 1989). A rising share widens the ownership gap</td></tr>`
"""

def bad(s):
    return [c for c in ("—", "–", ";") if c in s]

out = json.dumps(data, ensure_ascii=False, indent=1)
problems = bad(out) + bad(json.dumps(pre, ensure_ascii=False)) + bad(desk.replace("&nbsp;", ""))
if problems:
    sys.exit(f"banned characters: {problems}")
html = open(os.path.join(here, "..", "site", "index.html"), encoding="utf-8").read()
for o in re.findall(r"- old: `(.*?)`", desk, re.S):
    if html.count(o) != 1:
        sys.exit(f"desk old text found {html.count(o)} times: {o[:60]}")
open(P("r21_data.json"), "w", encoding="utf-8").write(out)
json.dump(pre, open(P("prereg.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(P("DESK_EDITS.md"), "w", encoding="utf-8").write(desk)

md = ["# DRAFT_R21 (readable export of r21_data.json)", "", "## Lead: " + lead["title"], ""] + lead["paras"] + [""]
for g in data["groups"]:
    md += [f"## Group {g['id']}: {g['title']}", "", g["intro"], ""]
    for it in g["items"]:
        md += [f"### [{it['id']}] {it['q']} ({it['h']}, {it['s']}, {it['c']})", ""] + it["a"] + [""]
        md += [f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}", ""]
for t in data["extra"]:
    md += [f"## Table {t['id']}: {t['title']}", "", "| " + " | ".join(t["cols"]) + " |", "|" + "---|" * len(t["cols"])]
    md += ["| " + " | ".join(r) + " |" for r in t["rows"]] + [""]
open(P("DRAFT_R21.md"), "w", encoding="utf-8").write("\n".join(md))
words = sum(len(" ".join([*it["a"]]).split()) for g in data["groups"] for it in g["items"])
print("ok: items", sum(len(g["items"]) for g in data["groups"]), "tables", len(data["extra"]), "predictions", len(pre), "answer words", words)
