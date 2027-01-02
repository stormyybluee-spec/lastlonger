# Resolution pass, 24 December 2026 (REQ-015, first run of the version 6.0 method)

The 24 predictions due on 31 December 2026, checked a week early. Rule used: score an item now only when the source named in its rule has already settled it (a YES that already happened, or a fixed release that is already out). Never score a NO while its window is still open. Depth: D3 is the record itself, D2 an official page about it, D1 news quoting it (PLAN 8.8.1).

## Scored today (9)

| Item | Desk | Outcome | Source and depth |
|---|---|---|---|
| P20-09 ECB raises the deposit rate to 2.75% or higher in December | 72 (market 80) | YES | ECB Data Portal API, series FM.D.U2.EUR.4F.KR.DFR.LEV: 2.50 to 22 December, 2.75 from 23 December 2026 (decision of 17 December). D3. https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV |
| P23-02 Trump and Xi meet in person, 2 to 31 December | 90 (market 96.5) | YES | China's Foreign Ministry readout, 16 December 2026: on the evening of 15 December, at Doral in Miami, Xi attended Trump's dinner and "两国元首就中美关系及共同关心的问题深入交换意见" (the two heads of state exchanged views in depth on China and US relations). Xi: "我同特朗普总统4次会晤" (four meetings with President Trump this year). D3. https://www.mfa.gov.cn/gjhdq_676201/gjhdqzz_681964/zgzyjz_148218/xgxw_688964/202612/t20261216_12080788.shtml |
| P5-37 COFER Q3 2026 dollar share below Q2's 56.70% | 80 | YES | IMF data API, COFER G001 AFXRA CI_USD SHRO_PT: 56.33% in 2026 Q3 (Q2 now revised to 56.82%). IMF Data Brief of 21 December 2026 gives the same figures. D3. https://api.imf.org/external/sdmx/2.1/data/IMF.STA,COFER/G001..CI_USD.SHRO_PT.Q |
| P5-38 COFER Q3 2026 dollar share below 56.0% | 30 | NO | Same release: 56.33%. D3 |
| P5-39 COFER Q3 2026 yuan share above 2.5% | 3 | NO | IMF data API, CI_CNY SHRO_PT: 2.06% (Q2 2.05%). D3. Note: since 2025 Q3 the IMF fills in the unallocated part and publishes shares of all reserves, so "allocated" in the rule now reads as the IMF's headline share |
| P5-53 Article 49.3 used on the 2027 state budget | 55 (market 61.5) | YES | The Prime Minister engaged the government's responsibility under 49.3 on the 2027 budget bill on 11 December 2026, and again on the final reading. D1, two specialist sources: Le Club des juristes, Banque des Territoires. https://www.leclubdesjuristes.com/en-bref/budget-2027-49-3-et-examen-des-motions-de-censure-19086/ and https://www.banquedesterritoires.fr/plf-sebastien-lecornu-surmonte-deux-motions-de-censure-et-engage-un-nouveau-493 |
| P5-54 At least one censure motion tabled, 24 October to 31 December | 85 | YES | Motions filed by LFI, the Greens and GDR, and the Socialists, voted on 14 and 18 December 2026 (120 and 142 votes on the budget motions, 289 needed). D1. Same sources, plus https://www.legifiscal.fr/actualites-fiscales/4798-budget-2027-definitivement-adopte-dernieres-motions-rejetees-calendrier-complet-plf.html |
| P20-16 The White House committee holds its hearing on Governor Cook | 60 | YES | Held on 14 December 2026, closed session, Cook and her counsel absent. The rule's backup (two major news organisations) applies: ABC News and Bloomberg reports, also AP's report of the same day on the Justice Department letter. A White House aide said on 19 December that the panel's report would reach the President "sometime soon". D1. https://investmentnews.com/regulation-legal-compliance/lisa-cook-hearing-proceeds-as-white-house-admits-no-doj-probe-exists/269469 and https://bdnews24.com/business/qbl8slj8t7 |
| P5-61 Fitch changes France's rating or outlook before 2027 | 7 | YES | Fitch affirmed France at A+ and moved the outlook to negative on 30 October 2026. D1 (fitchratings.com not reached): euronews 31 October 2026, Malay Mail 31 October 2026. The Desk recorded it in Round 20 (VERIFY_R20.md) and on the Round 24 Desk card, but did not score it. https://fr.euronews.com/2026/10/31/dette-fitch-degrade-la-perspective-de-la-france-a-negative and https://www.malaymail.com/news/money/2026/10/31/can-france-survive-its-debt-fitch-issues-major-warning-to-the-eus-second-largest-economy/241355 |

Effect: Brier 0.127 on 61 became 0.131 on 70. Head to head with markets: Desk 0.084, market 0.093 on 19. The other eight new items averaged 0.076. P5-61 alone scored 0.865.

## Still open, with today's reading (15)

| Item | Desk | Reading on 24 December 2026 | Next source |
|---|---|---|---|
| P20-17 Cook or counsel takes part in the hearing | 30 | The hearing ran without Cook or her counsel. NO unless a written submission enters the record by 31 December | Committee or White House statement |
| P5-23 Trump issues a removal order for Cook | 40 | None yet. On 18 December Trump said "I'd like to". The panel's report is pending | White House, court filings |
| P5-25 Cook out as governor by 31 December | 8 | Still listed on the Fed Board page (read 24 December, D3) | federalreserve.gov board page |
| P20-20 IEA December report shows a Q1 2027 surplus | 70 | The 11 December report sees a surplus in Q4 2026 and in 2027 (2.5 mb/d), but news also says stocks rebuild only "from around mid-2027". The Q1 2027 row needs the IEA table. iea.org refuses this machine | Owner's browser (PLAN 8.7) |
| P23-05 Russia and Ukraine delegations meet with US mediators, 2 to 31 December | 35 | No such meeting found. The last three-way round was in Abu Dhabi on 10 and 11 November | Governments, Reuters and AP, late rule to 7 January |
| P24-01 Third exchange stage, at least 300 per side, 17 to 31 December | 60 | 1,002 per side came home on 15 and 16 December (before the window). About 700 per side more is planned before year end, no date yet | Coordination Headquarters, Russia's Defence Ministry |
| P5-20 Bills above 22.37% of marketable debt at end December | 60 | Round 28: 23.4% at end November | Monthly Statement of the Public Debt, early January |
| P5-41 Any Japan yen-buying intervention | 20 | MOF: zero from 29 October to 26 November. 2026 interventions were on 30 April and 30 July | MOF monthly release about 30 December, then end of January |
| P5-42 FIMA repo above $1 billion in any week | 8 | Week averages since 23 October: 0 to 3 million dollars (FRED H41RESPPALGTRFXAWNWW, D3) | H.4.1 of 24 and 31 December |
| P5-44 Public US dollar line with a Gulf state | 7 | Talks reported since April 2026, nothing signed or announced | Treasury, Fed |
| P5-46 USDT reaches $200 billion | 15 (market 42) | 169.5 billion on 24 December. 2026 high 190.2 billion on 20 May (DefiLlama, D2) | DefiLlama |
| P5-47 All dollar stablecoins reach $500 billion | 1 (market 2.6) | 280.1 billion. 2026 high 312.3 billion on 17 May (DefiLlama, D2) | DefiLlama |
| P5-52 France's 2027 budget law published in the Journal officiel by 31 December | 40 (market 46.5) | Adopted 18 December. Five referrals to the Constitutional Council on 21 December, no decision yet | Conseil constitutionnel, Légifrance |
| P5-55 A censure motion passes | 15 (market 19) | All motions failed (120 and 142 votes) | Assemblée nationale |
| P5-69 Freddie Mac 30-year rate above 7.00% on the last 2026 survey | 70 | 7.15% on 17 December (FRED MORTGAGE30US, D3) | Freddie Mac survey of 30 or 31 December |

## How the pass searched (version 6.0 protocol)

15 searches, 5 in other languages (Chinese, Russian twice, French twice), 2 with site:, 2 with OR, 1 disconfirming. 9 downloads, 8 of them primary records. The early-YES sweep (`tools/early_yes.py`) then showed that five of the nine settled items were already in the Desk's own files. Full counts in `AGENTS_2026-12-24.md`.
