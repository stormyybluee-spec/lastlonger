# Study: curiosity, surprise and searching in other fields (25 December 2026, REQ-026)

Why: the owner asked for a seat with the strongest creative mind that watches the Desk's searching and reasoning, wakes only when set conditions are met, asks forward-looking questions, searches sources in other fields, and then either adds what it finds to the stack or lists it in the Desk's evidence. This file records what the Desk studied to build it (PLAN section 8.10).

How the sources were checked: every title, year and venue below was checked on 25 December 2026 against Crossref (17 journal papers) or the arXiv API (10 papers). "Abstract read" means the authors' own abstract was read that day. "Known work" means only the metadata was checked that day and the Desk relies on the widely cited core idea, stated plainly and without numbers it did not see. Two classic texts (Peirce and Doyle) were not checked online.

## Part 1. What makes curiosity start

| Source | Checked | What it teaches | What the Desk takes |
|---|---|---|---|
| Loewenstein, "The psychology of curiosity: A review and reinterpretation", Psychological Bulletin, 1994 (https://doi.org/10.1037/0033-2909.116.1.75) | Known work | Curiosity starts when attention falls on a gap between what one knows and what one wants to know. A gap that looks closable pulls harder than a total blank | A trigger must name the gap and the record that could close it (the "learnable" gate) |
| Berlyne, "Curiosity and Exploration", Science, 1966 (https://doi.org/10.1126/science.153.3731.25) | Known work | Novelty, surprise, conflict, complexity and uncertainty drive exploring. Specific curiosity chases one answer, diversive curiosity roams | The trigger signals: surprise and conflict score highest. The seat does specific probes only, never roaming |
| Peirce, lectures on pragmatism, 1903 (Collected Papers 5.189) | Classic, not checked online | Inquiry starts from a surprising fact: if a guess were true, the fact would be ordinary, so there is reason to suspect the guess | A surprise is the main wake signal, and the first question asks what else must be true if the best guess holds |
| Kidd and Hayden, "The Psychology and Neuroscience of Curiosity", Neuron, 2015 (https://doi.org/10.1016/j.neuron.2015.09.010) | Known work | Curiosity is a drive for information that helps learning, and it is not the same as liking novelty | The seat chases information that can change a number, not whatever is new |
| Gottlieb, Oudeyer, Lopes and Baranes, "Information-seeking, curiosity, and attention", Trends in Cognitive Sciences, 2013 (https://doi.org/10.1016/j.tics.2013.09.001) | Known work | Looking for information is driven by its value for reducing uncertainty and by the chance to learn | Two gates: the stake (what it could change) and the learnable test |
| Kang and others, "The Wick in the Candle of Learning", Psychological Science, 2009 (https://doi.org/10.1111/j.1467-9280.2009.02402.x) | Abstract read | People spent scarce tokens or waiting time to learn answers they were curious about, and remembered surprising answers better weeks later | Curiosity has a cost, so the seat gets a fixed budget, and surprising answers are written down at once |
| Itti and Baldi, "Bayesian surprise attracts human attention", Vision Research, 2009 (https://doi.org/10.1016/j.visres.2008.09.007) | Known work | Surprise can be measured as how far a new fact moves one's beliefs | Surprise is scored by how far a record or an outside number sits from the Desk's own number, in points |

## Part 2. When curiosity goes wrong, and how machines are kept on track

| Source | Checked | What it teaches | What the Desk takes |
|---|---|---|---|
| Oudeyer, Kaplan and Hafner, "Intrinsic Motivation Systems for Autonomous Mental Development", IEEE Transactions on Evolutionary Computation, 2007 (https://doi.org/10.1109/TEVC.2006.890271) | Known work | A curious machine does best when it seeks where it is learning fastest, and avoids both what it already knows and what cannot be learned | Skip what the Desk already holds, and skip pure noise |
| Schmidhuber, "Formal Theory of Creativity, Fun, and Intrinsic Motivation (1990 to 2010)", IEEE Transactions on Autonomous Mental Development, 2010 (https://doi.org/10.1109/TAMD.2010.2056368) | Known work | Interest is the progress a mind makes in explaining its data more simply | A good find explains a surprise in fewer words than before. The finding field says what it explains |
| Pathak and others, "Curiosity-driven Exploration by Self-supervised Prediction", 2017 (https://arxiv.org/abs/1705.05363) | Abstract read | Curiosity as the error in predicting the results of one's own actions, while ignoring what cannot affect the agent | The seat ignores facts that cannot touch a Desk number, card or line |
| Burda and others, "Large-Scale Study of Curiosity-Driven Learning", 2018 (https://arxiv.org/abs/1808.04355) | Abstract read | Curiosity alone worked well in 54 test worlds, but prediction-error rewards break down where outcomes are random | Daily price wiggles are random. A price move with no mechanism fails the learnable gate |
| Burda and others, "Exploration by Random Network Distillation", 2018 (https://arxiv.org/abs/1810.12894) | Abstract read | A simple novelty bonus, mixed with the real goal, solved games that need long exploration | Curiosity serves the Desk's real goal (better numbers), it never replaces it |
| Hong and others, "Curiosity-driven Red-teaming for Large Language Models", 2024 (https://arxiv.org/abs/2402.19464) | Abstract read | Rewarding novelty made a testing model find a wider range of failures while staying effective | A curious seat widens what the Desk checks. The variety rule from the Creative seat carries over |

## Part 3. When to search, and what to ask

| Source | Checked | What it teaches | What the Desk takes |
|---|---|---|---|
| Jiang and others, "Active Retrieval Augmented Generation" (FLARE), 2023 (https://arxiv.org/abs/2305.06983) | Abstract read | Search during writing, when the next sentence would contain low-confidence words, and use that forward-looking sentence as the query | Checkpoints during collection, not only before it, and a fragile key claim is a wake signal |
| Su and others, "DRAGIN", 2024 (https://arxiv.org/abs/2403.10081) | Abstract read | Decide when to search from the real-time need for information, and build the query from the whole context, not the last sentence | The watch tool reads the whole Desk state, not just the newest lane |
| Asai and others, "Self-RAG", 2023 (https://arxiv.org/abs/2310.11511) | Abstract read | Searching every time, whether needed or not, makes answers worse. Search on demand and judge what comes back | The seat stays asleep below the trigger score |
| Press and others, "Measuring and Narrowing the Compositionality Gap in Language Models", 2022 (https://arxiv.org/abs/2210.03350) | Abstract read | Models answer single facts better than chains of facts, and the gap does not close with size. Asking explicit follow-up questions helps | Each probe writes its follow-up questions before it searches |
| Shao and others, "STORM", 2024 (https://arxiv.org/abs/2402.14207) | Abstract read | Asking questions from several perspectives, grounded in trusted sources, gave articles judged better organized (by 25 points) and broader (by 10 points) | The question deck asks from other fields' points of view |
| Jiang and others, "Co-STORM", 2024 (https://arxiv.org/abs/2408.15232) | Abstract read | Agents that ask questions on a user's behalf help find unknown unknowns. 70% of people preferred it to a search engine | The owner can read the seat's questions and notes on the Desk page |
| Howard, "Information Value Theory", IEEE Transactions on Systems Science and Cybernetics, 1966 (https://doi.org/10.1109/TSSC.1966.300074) | Known work | Information is worth its cost only if it could change a decision | The stake gate: a probe must name what it could change, by how much |

## Part 4. Searching in other fields

| Source | Checked | What it teaches | What the Desk takes |
|---|---|---|---|
| Swanson, "Fish Oil, Raynaud's Syndrome, and Undiscovered Public Knowledge", Perspectives in Biology and Medicine, 1986 (https://doi.org/10.1353/pbm.1986.0087) | Known work | Two bodies of research that never cite each other can hold the two halves of an answer, joined by a shared middle idea | The "bridge" signal and the outsider-field question: find the middle idea, then read the other field's records |
| Jeppesen and Lakhani, "Marginality and Problem-Solving Effectiveness in Broadcast Search", Organization Science, 2010 (https://doi.org/10.1287/orsc.1090.0491) | Abstract read | In 166 science challenges with over 12,000 solvers, winning was more likely the further the solver's field was from the problem's field | Look in neighbouring and distant fields on purpose |
| Uzzi and others, "Atypical Combinations and Scientific Impact", Science, 2013 (https://doi.org/10.1126/science.1240474) | Abstract read | In 17.9 million papers the highest-impact work mixed mostly conventional sources with a dose of unusual combinations | A lateral find is added to the Desk's primary records, never a substitute for them |
| Bates, "The design of browsing and berrypicking techniques for the online search interface", Online Review, 1989 (https://doi.org/10.1108/eb024320) | Abstract read | Real searches change as the searcher learns, picking pieces from many sources | Questions may change during a probe, and each change is logged |
| Pirolli and Card, "Information foraging", Psychological Review, 1999 (https://doi.org/10.1037/0033-295X.106.4.643) | Known work | Searchers follow the scent of information and leave a patch when it stops paying | The stop rule: two empty steps in a row end a probe |
| Foster and Ford, "Serendipity and information seeking: an empirical study", Journal of Documentation, 2003 (https://doi.org/10.1108/00220410310472518) | Abstract read | Lucky finds come from conditions and strategies, both planned and unplanned | A seat whose job is to notice makes lucky finds more likely, and the side notes keep them |
| Chamberlin, "The Method of Multiple Working Hypotheses", Science, 1890 (https://doi.org/10.1126/science.ns-15.366.92) | Known work | Holding several explanations at once guards against falling for the first one | Each probe asks at least one question that could prove the Desk wrong |
| Mellers and others, "The psychology of intelligence analysis: Drivers of prediction accuracy in world politics", Journal of Experimental Psychology: Applied, 2015 (https://doi.org/10.1037/xap0000040) | Known work | The most accurate forecasters are open-minded, enjoy thinking, and keep updating | Curiosity pays when it ends in a dated update, so every find that fits goes into the belief record |
| Doyle, "Silver Blaze", 1892 | Classic, not checked online | The clue was the dog that did not bark | The missing-signal question |
| The Desk's own mirror check (decision D-27-04, UN Comtrade) | Desk record | Reading the other country's customs data exposed a figure that could not be true | The mirror-record question |

## Part 5. What this means for the seat

1. Watch cheaply, wake rarely. A script reads the Desk's files and scores each open item. The seat itself wakes only when a candidate scores 3 points or more and passes two gates. Searching every time makes answers worse (Self-RAG), and curiosity has a real cost (Kang).
2. Score the signals the research names: surprise and conflict first (Berlyne, Peirce, Itti and Baldi), then gaps that can be closed (Loewenstein), fragile key claims (FLARE), bridges between themes (Swanson) and stalled searches (Pirolli and Card).
3. Two gates. Stake: name what it could change and by how much (Howard). Learnable: name the record that could answer it and why it is not noise (Oudeyer, Burda).
4. Ask before searching, and ask forward. Write the follow-up questions first (Press, STORM), each tied to a record or a field to read.
5. Go lateral on purpose: mirror records, early witnesses, markets that price the doubt, and outside fields that study the same mechanism (Swanson, Jeppesen).
6. Stop like a forager: two empty steps in a row, or the budget, ends a probe (Pirolli and Card).
7. Sort every find. What meets the Desk's source rules and touches a number, card or line goes into the stack. The rest is listed on the Desk page as a side note and never used for odds (Uzzi: add, do not replace).
8. Measure it: how often a wake ends in a find, what moved, and what it cost.
