# Round 29 collection plan (Collection manager, PLAN 8.8.2)

Written 2026-12-24 before any search. Reach map: vault/reach.json (tested 24 December 2026). Budget for the round: about 45 searches and 25 API pulls or fetches, counted by requirement. At the cap, open requirements are written down as gaps.

Search protocol for each requirement (PLAN 8.8.3): one search for the record, one in the actor's language where the actor does not publish in English, one for the opposite view. Dates go in as words. site: is used for official hosts.

| Req | What must be known | The record that would show it | Where it lives (reach map) | Language | Budget |
|---|---|---|---|---|---|
| 1.1 | US paper dollars held abroad | Fed estimate of currency abroad, currency in circulation | Fed papers, FRED CURRCIR (fred, open) | English | 1 search, 1 pull |
| 1.2 | Tariff money collected in 2026 and who bears it | Monthly Treasury Statement, customs duties. Studies of who pays | Treasury fiscal data API (open). Studies by search | English | 2 searches, 1 pull |
| 1.3 | Dollar stablecoins held outside the US | IMF or BIS estimate by region | Search (IMF on file: R3A-06) | English | 1 search |
| 1.4 | Money from frozen Russian reserves | Euroclear results, the EU decision of 2026 | Search | English | 1 search |
| 1.5 | US minerals deals that pay cash | The US and Ukraine fund, others | Search | English | 1 search |
| 2.1 | Athens: citizen pay and who funded it | Ancient sources and standard histories | Search | English | 1 search |
| 2.2 | Rome: free grain, who received it, who paid, how it ended | Augustus's own record (Res Gestae 15), standard histories | Search | English | 1 search |
| 2.3 | Macau: the yearly cash payment and the gaming tax behind it | Macau's finance and statistics offices | Search | Chinese, English | 2 searches |
| 2.4 | Mongolia and Iran: cash payments from mining and oil | IMF or World Bank reports | Search | English | 1 search |
| 2.5 | A permanent universal payment paid only by taxing citizens' work | Any such case | Disconfirming search | English | 1 search |
| 3.1 | US net primary income, by quarter to 2026 | BEA international accounts | FRED (open) | English | 1 search, 1 pull |
| 4.1 | US government equity stakes in companies, 2025 to 2026 | Company filings, Commerce and Defense releases | Search, SEC (open) | English | 2 searches |
| 4.2 | Trump Accounts and private gifts | Treasury, the givers' own statements | Search (stack: L2-19, L2-33) | English | 1 search |
| 5.1 | Keynes's 1930 forecast for 2030 | The essay itself | Search | English | 1 search |
| 5.2 | Output per person and hours worked, 1930 against now | BEA, BLS, long-run series | FRED (open) | English | 2 pulls |
| 5.3 | Prices of things machines make against things they cannot | CPI parts | FRED (open) | English | 1 pull |
| 6.1 | What the 193 states adopted in 2015, and is it binding | UN resolution A/RES/70/1 | Search | English | 1 search |
| 6.2 | How much of the 2030 Agenda is on track | UN SDG Report 2025 or 2026 | Search | English | 1 search |
| 6.3 | Which "2030" items bind: EU digital identity wallets, G20 payment targets | EU regulation 2024/1183, FSB progress report | Search | English | 2 searches |
| 7.1 | PJM capacity price after 2027/28 and the effect on household bills | PJM auction reports, utility filings | Search (stack: L3-20) | English | 2 searches |
| 7.2 | US household electricity prices 2024 to 2026 | CPI electricity | FRED (open) | English | 1 pull |
| 7.3 | Malaysia's household and data-centre power tariffs | Energy Commission, TNB | Search (bot walls likely, PLAN 8.7) | Malay, English | 1 search |
| 8.1 | The 401(k) order on private assets and the rule that followed | Executive order, Labor Department rule | Federal Register API (open) | English | 1 search, 1 pull |
| 8.2 | Retirement money flowing into private credit | Fund launches, rule status | Search | English | 1 search |
| 9.1 | The November 2026 chip licence rule for Southeast Asia | Federal Register (stack: R23B-06) | Federal Register API (open) | English | 1 pull |
| 9.2 | Chip access traded for investment (Gulf, Pax Silica) | Commerce and State releases | Search | English | 2 searches |
| 9.3 | Malaysia's answer | MITI statements | Search | Malay | 1 search |
| 10.1 | Japan's 550 billion dollar pledge: terms, money moved, how funded | US and Japan memorandum, JBIC, Japanese press | Search, MOF Japan (open) | Japanese, English | 2 searches |
| 10.2 | Korea's 350 billion dollar pledge: terms and money moved | Memorandum, Korean press | Search | Korean, English | 2 searches |
| 11.1 | Has any society cut extreme wealth gaps without war, revolution, collapse or plague | Scheidel (2017), critics, Latin America in the 2000s | Search | English | 2 searches |
| 11.2 | Reset tools in long-lived states | Standard histories (stack: R11B-35, R11B-40) | Search | English | 1 search |
| 11.3 | US top 1% wealth share now | Fed Distributional Financial Accounts | Fed (open) | English | 1 pull |
| 12.1 | How many scored items the Desk needs to show skill over markets | The Desk's own prereg files | Local files | none | 0 |
| 12.2 | Benchmarks for forecasting skill | Good Judgment Project and IARPA results | Search | English | 1 search |
| 13.1 | Malaysia's universal cash credit (SARA) and the citizen fuel price (BUDI95) in 2026 and 2027 | Budget speeches, MOF | Search | Malay, English | 2 searches |
| 13.2 | Petronas money behind them | Petronas results, Budget 2027 (stack: R24B-40) | Search | English | 1 search |

Disconfirming searches assigned (red-team duty, R-SEARCH-PROTOCOL): tariffs paid by foreign exporters, the dollar's privilege not ending, universal income without outside money, peaceful levelling, the 2030 Agenda as binding, the 401(k) rule stalled, pledges paid in full.
