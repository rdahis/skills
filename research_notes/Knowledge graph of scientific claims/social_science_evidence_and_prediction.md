# Social-science evidence-aggregation databases and expert-prediction / forecasting platforms (as data sources, validation targets, or ground truth for a claim graph)

Research note, compiled 2026-11-30. **Method caveat:** several primary hosts could not be reached from the research session (socialscienceprediction.org, nature.com, nber.org, ncbi.nlm.nih.gov/PMC, eurekalert.org failed DNS resolution under the session's network allowlist). Figures below therefore come mostly from search-engine extracts of primary pages and repository copies, not full-text reads. Where numbers conflict across versions, both are given. Anything I could not verify is in a Gaps section, not stated as fact.

---

## 1. Social Science Prediction Platform (SSPP): how it works, scale, data access, published analyses, LLM comparisons

### Takeaway
The SSPP (DellaVigna, Vivalt and collaborators; hosted with BITSS at Berkeley, launched July 2020) is the largest structured archive of *ex-ante* expert and lay forecasts of social-science study results. Its homepage reports about 176 studies and 87k predictions, and the main analysis paper covers 100 projects, 53,298 forecasts and 4,721 forecasters (2020–2024). The core finding is that forecasters over-estimate treatment effects on average, but the mean forecast is quite predictive of the true effect. Confident forecasters are *less* accurate. The raw forecast data appear to be released to each project's authors, not as a public bulk download, so a graph project would probably need a data-sharing agreement.

### Cited Findings
**What it is / who runs it / when**
- The SSPP launched in July 2020. It was announced by Eva Vivalt, BITSS and the World Bank Development Impact blog — [Vivalt blog, July 2020](https://evavivalt.com/2020/07/announcing-the-launch-of-the-social-science-prediction-platform); [BITSS announcement](https://www.bitss.org/announcing-the-launch-of-the-social-science-prediction-platform/); [World Bank Development Impact blog](https://blogs.worldbank.org/en/impactevaluations/announcing-launch-social-science-prediction-platform)
- BITSS describes the SSPP as a tool that lets researchers "systematically collect, catalog, and access forecasts" of research results. It sits within the BITSS "Forecasting Social Science Results" research line — [BITSS Forecasting page](https://www.bitss.org/research/forecasting/)
- The site describes itself as collecting and assessing expert forecasts of the effects of untested social programs — [socialscienceprediction.org (search extract)](https://socialscienceprediction.org/)
- The intellectual precursor is DellaVigna, Pope and Vivalt, "Predict science to improve science," *Science* policy forum (Oct 2019). It argued for routinely collecting forecasts in order to (i) measure how novel a result is, (ii) mitigate publication bias against null results, and (iii) improve experimental design — [ScienceDaily press release, 30 Oct 2019](https://www.sciencedaily.com/releases/2019/10/191030151447.htm)

**Scale**
- The homepage counter (crawl date unknown, presumably 2026) shows **452 active forecasters, 87,272 predictions, 176 studies**. It also cites contributions from "over 2,500 forecasters at 350+ institutions in 54 countries" — [socialscienceprediction.org (search extract)](https://socialscienceprediction.org/)
- DellaVigna & Vivalt, "Forecasting Social Science: Evidence from 100 Projects" (NBER WP 34493, ©2025; VoxDev cites it as a 2026 manuscript), covers projects posted **July 2020 – December 2024**. That is **100 projects, 53,298 forecasts, 4,721 unique forecasters, 1,482 key questions**, with results available for **66 projects** — [NBER w34493 PDF](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf); [IDEAS/RePEc listing](https://ideas.repec.org/p/nbr/nberwo/34493.html); [author PDF](https://sdellavi.com/pdf/DellaVignaVivaltSSPP_paper.pdf); [VoxDev summary](https://voxdev.org/topic/education/can-forecasting-social-science-make-experiments-better); [MPI Bonn seminar listing](https://www.econ.mpg.de/events/41987/2553)
- *Conflict:* the homepage's "over 2,500 forecasters" is lower than the paper's 4,721 unique forecasters through 2024. The homepage line is likely stale, or it counts differently (e.g., registered vs. one-off survey respondents) — same sources as above.

**Key findings from SSPP data**
- On average, forecasters **over-estimate treatment effects**. However, the **average forecast is "quite predictive"** of the actual treatment effect — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)
- **Confidence in one's own forecast is "perversely associated with lower accuracy"** — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)
- The authors propose "optimal" forecasts: shrink raw forecasts, put more weight on high-accuracy forecasters, then use the result in experimental design (e.g., power calculations) — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf); [VoxDev](https://voxdev.org/topic/education/can-forecasting-social-science-make-experiments-better)
- The authors caution that the sample "is not a random draw from all social science" — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)

**Earlier "who knows what" evidence (pre-SSPP)**
- DellaVigna & Pope, "Predicting Experimental Results: Who Knows What?" (NBER WP 22566; *JPE* 2018). Academics forecast more accurately than non-academics, but **expertise in the specific field does not increase accuracy** — [NBER w22566 PDF](https://www.nber.org/papers/w22566.pdf)
- DellaVigna & Linos (nudge units, "RCTs to Scale"): most forecasters **overestimate** the impact of Nudge Unit interventions, whereas **nudge practitioners are almost perfectly calibrated** — reported in search extract associated with [NBER conference paper](https://conference.nber.org/conf_papers/f142659/f142659.pdf) (attribution to this exact URL not verified)

**Data access**
- Authors can download forecast results for their own project as .csv on a pre-specified date. Platform rules describe access for the *posting authors*, not general public access. Support contact: support@socialscienceprediction.org — [BITSS](https://www.bitss.org/research/forecasting/); [World Bank blog](https://blogs.worldbank.org/en/impactevaluations/announcing-launch-social-science-prediction-platform)
- The NBER paper itself is marked "Downloadable (with restrictions)" (subscriber access) — [IDEAS/RePEc](https://ideas.repec.org/p/nbr/nberwo/34493.html)

**LLM-vs-expert comparisons (2024–2026)**
- Ashokkumar, Hewitt, Ghezae & Willer, "Large language models can predict the results of social science experiments," ***Nature* 656 (2026)**. LLM-simulated samples of Americans predict experimental effects about as accurately as a group of human forecasters. This holds even for studies not published before the model's training cutoff, and for open-weight models. However, the LLMs **overestimate effect sizes**. Archive: **70 pre-registered, nationally representative U.S. survey experiments, 469 effects, 119,330 participants**. The preprint version reported 476 effects and 105,165 participants. Humans + LLM combined beat either alone (preprint) — [Nature](https://www.nature.com/articles/s41586-026-10742-x); [RePEc listing](https://ideas.repec.org/a/nat/nature/v656y2026i8126d10.1038_s41586-026-10742-x.html); [preprint PDF copy](https://samim.io/dl/Predicting%20results%20of%20social%20science%20experiments%20using%20large%20language%20models.pdf)
- 2024 study on a complex behavioural-science study: **GPT-4 matched a cohort of 119 human experts**. Correlations between aggregated forecasts and realized effect sizes were **0.89 (GPT-4)**, **0.07 (GPT-3.5)** and **0.87 (human experts)** — [PMC11421891](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11421891/)
- "Large language models surpass human experts in predicting neuroscience results" (BrainBench) is a cross-field analogue for "does a model know what the literature implies?" — [arXiv 2403.03230](https://arxiv.org/pdf/2403.03230); [PMC11860209](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11860209/)
- SOCSCI210 (Stanford, "Finetuning LLMs for Human Behavior Prediction in Social Science Experiments"): **2.9 million responses from 400,491 participants in 210 open-source social-science experiments**. The authors state data, models and finetuning code will be released — [arXiv 2509.05830](https://arxiv.org/pdf/2509.05830); [project page](https://stanfordhci.github.io/socrates/)
- Other 2026 preprints in this line, details not verified: "How Well Do LLMs Predict Human Behavior? A Measure of their Pretrained Knowledge" — [arXiv 2601.12343](https://arxiv.org/pdf/2601.12343); "Using Language Models to Predict Group Experiment Results" — [arXiv 2611.36776](https://arxiv.org/pdf/2611.36776)

### Inferences
- SSPP is the most direct existing **"test set of expert knowledge"**. Each key question gives an ex-ante belief distribution (experts and non-experts) and, for about two-thirds of projects, a realized effect. A graph that "knows the literature" should be able to produce a forecast for the same question. Comparing graph-derived forecasts with SSPP crowd forecasts, both scored against realized results, is a clean validation design.
- The finding that the mean forecast is predictive but biased upward tells you what to benchmark against. The relevant bar for a graph is the *shrunk, accuracy-weighted* crowd forecast, not the raw mean.
- Ashokkumar et al. show LLMs already roughly match human forecasters on survey experiments. So a graph adds value only if it beats LLM-alone (or LLM + crowd) forecasts, or if it explains *which* evidence drives a forecast. That makes "graph-grounded forecast vs. ungrounded LLM forecast vs. SSPP crowd" a natural three-way benchmark.
- Because public bulk access is not confirmed, a pilot should plan on a data-use agreement with the SSPP team, or on re-using forecasts already published in individual papers' appendices.

### Gaps
- Could not read socialscienceprediction.org directly (blocked). I could not confirm (a) whether any public bulk download/API exists, (b) the license, (c) the exact date of the homepage counter, or (d) the per-domain breakdown of the 176 studies (e.g., how many are cash-transfer, education or nudge projects).
- Could not read the full NBER w34493. Exact accuracy metrics (correlations, MSE, shrinkage factor, expert-type comparisons) are therefore not recorded here.
- No source found for a paper that runs LLMs specifically on the **SSPP** forecast questions. The Nature paper uses its own archive of survey experiments, and the search did not confirm overlap with SSPP.
- Vivalt & Coville appear in Section 4 (policymaker priors). The 2019 *Science* paper itself (DOI-level text) was not read; only the press release was.

---

## 2. Other prediction / forecasting of research results (replication markets, SCORE, megastudies, Forecasting Collaborative)

### Takeaway
There is a mature literature showing that crowds can forecast **which published findings replicate** with about 70–75% accuracy. Examples are the 2015 PNAS markets, the 103-finding pooled analysis, and DARPA SCORE (published in *Nature*, April 2026, with data on OSF). By contrast, experts are poor at forecasting **which new intervention works best** (megastudies) and **how society will change** (Forecasting Collaborative). Automated replicability predictors in SCORE were not consistently effective.

### Cited Findings
**Prediction markets for replication (Dreber, Camerer et al.)**
- Dreber et al. (2015, *PNAS*): prediction markets on **44 studies** from the Reproducibility Project: Psychology "predict the outcomes of the replications well and outperform a survey of individual forecasts." A secondary summary gives **71% correct vs. 58%** for the survey — [PNAS PDF (Harvard copy)](https://projects.iq.harvard.edu/files/yiling/files/pnas.1516179112.pdf); [Harvard EconCS copy](https://econcs.seas.harvard.edu/resource/pnas-2015-dreber-15343-7pdf); secondary summary via [Berkeley stats reading](https://www.stat.berkeley.edu/users/aldous/157/Papers/prediction_replication.pdf)
- Gordon et al. (2021, *PLoS ONE*) pooled four forecasting studies on **103 published findings**, including the Social Science Replication Project (Camerer et al. 2018). Markets predicted direct-replication outcomes with **73% accuracy**. Correlations with outcomes were **0.581 (market prices)** and **0.564 (survey averages)**, both p<.001. Markets had somewhat lower prediction error than surveys — [arXiv 2102.00517](https://arxiv.org/abs/2102.00517v1); [DOAJ record](https://doaj.org/article/999f585048464807a021a167c9a6a6ab); [RePEc](https://econpapers.repec.org/RePEc:plo:pone00:0248780)

**DARPA SCORE (Center for Open Science, Replication Markets, repliCATS, machine methods)**
- SCORE results were published in ***Nature* on 1 April 2026** as three papers (reproducibility, replicability, forecasting) plus five additional preprints. The programme involved **865 researchers** — [COS news release](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility); [EurekAlert](https://www.eurekalert.org/news-releases/1121267)
- Claims were sampled from **3,900 papers (2009–2018) in 62 journals** across the social and behavioural sciences — [phys.org, Mar 2026](https://phys.org/news/2026-03-replicate.html); [Investigating the replicability of the social and behavioural sciences (White Rose eprint)](https://eprints.whiterose.ac.uk/id/eprint/240910/1/score.replicability.fullmanuscript.pdf); [PMC13456834](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13456834)
- Reported replication rate: **about 49% of 164 papers** (another summary gives 49–55%). Sources differ on the exact range — [phys.org](https://phys.org/news/2026-03-replicate.html); [ResearchGate record](https://www.researchgate.net/publication/403411254_Investigating_the_replicability_of_the_social_and_behavioural_sciences)
- Human forecasting: **Replication Markets classification accuracy 73% [68–76%]** and **repliCATS 68% [59–78%]**. These are "informative forecasts" with trade-offs between scale and accuracy — [MetaArXiv preprint vgyed_v2](https://osf.io/preprints/metaarxiv/vgyed_v2). An earlier validation on **n=37** high-powered replications gave **AUC 0.76** for both methods — same source (via search extract)
- Machine forecasting (Rajtmajer et al.) tested three automated methods: Synthetic Markets, MACROSCORE and A+. "None of the three methods were consistently effective at predicting which claims would replicate" — [COS news release](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility)
- An unverified secondary claim (LinkedIn) puts the best human methods at about 75% accuracy. It also says AI methods matched the general patterns of human judgments but struggled to discriminate replicable claims — [LinkedIn post](https://sk.linkedin.com/in/andrej-findor-bb700b5)
- **Data:** SCORE data and code are on OSF, **DOI 10.17605/OSF.IO/DTZX4**. A searchable SCORE registry of individual reproduction/replication registrations is at osf.io/registries/score — [COS news release](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility); [COS SCORE process page](https://www.cos.io/score-process)
- Earlier SCORE community forecasts of replication rates by field — [Gordon et al. 2020, PMC7428244](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7428244/); [dataset record](https://www.researchgate.net/publication/352848706_Data_from_Are_replication_rates_the_same_across_academic_fields_community_forecasts_from_the_DARPA_SCORE_program)
- Replication Markets lessons paper — [arXiv 2005.04543](https://arxiv.org/pdf/2005.04543). Hybrid human-AI replication market prototype — [arXiv 2303.00866](https://arxiv.org/pdf/2303.00866)
- An April 2026 hybrid human-AI replication-market preprint draws on SCORE: **89 of 402 training outcomes and all 30 test outcomes** come from SCORE, so it is not an independent test — [arXiv 2605.27394 (CC BY 4.0)](https://arxiv.org/html/2605.27394)
- Further 2026 preprints (details not verified): "Forecasting Replication Study Results from Meta-Analyses" — [arXiv 2611.10943](https://arxiv.org/html/2611.10943); "How Replicable Are Statistically Significant Findings?" — [arXiv 2608.23257](https://arxiv.org/pdf/2608.23257); "Read the Paper, Write the Code: Agentic Reproduction of Social-Science Results" — [arXiv 2604.21965](https://arxiv.org/pdf/2604.21965)

**Institute for Replication (I4R; Brodeur et al.)**
- Brodeur et al., "Reproducibility and robustness of economics and political science research," ***Nature* 652, 151–156 (online 2 April 2026)**. It covers **110 papers (79 economics, 31 political science)** from leading journals with data/code-sharing policies. More than **85% of claims were computationally reproducible**. **72% of statistically significant estimates stayed significant** and in the same direction under robustness checks, and the **median reproduced effect was about 99%** of the original. Teams with more experience found *lower* robustness, and robustness did not correlate with author characteristics. The sample over-represents observational work and is not random — [Ted Miguel research page](https://emiguel.econ.berkeley.edu/research/reproducibility-and-robustness-of-economics-and-political-science-research/); [UEA portal](https://research-portal.uea.ac.uk/en/publications/reproducibility-and-robustness-of-economics-and-political-science/); [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:ef39b582-9041-4c2e-aaff-f427599e85e1); [Springer Nature "Behind the paper"](https://communities.springernature.com/posts/behind-the-paper-a-new-hope-studying-reproducibility-at-scale)
- I4R also publishes a discussion-paper series (e.g., DP287) and the "Replication games" *Nature* piece — [I4R DP287](https://eprints.whiterose.ac.uk/id/eprint/240013/1/I4R-DP287.pdf); [Replication games (UEA eprint)](https://ueaeprints.uea.ac.uk/102994/1/Replication_games_-_Nature.pdf)

**Megastudies with expert predictions (Milkman et al.)**
- 24 Hour Fitness gym megastudy: **53 behavioural nudges** to encourage exercise. **90 practitioners** from behavioural-science companies predicted each nudge's effectiveness. Walmart flu-vaccination megastudy: **22 text-message treatments** — [Bowen, "Simple models predict behavior at least as well as behavioral scientists" (arXiv 2208.01167)](https://ar5iv.labs.arxiv.org/html/2208.01167)
- Milkman et al. (2021) state that "forecasts by impartial judges failed to predict which interventions would be most effective" — [Milkman 2021 (gwern copy)](https://Www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf); see also [HKS "Megastudies improve the impact of applied behavioural science"](https://www.hks.harvard.edu/publications/megastudies-improve-impact-applied-behavioural-science)
- Bowen's conclusion is that simple models predict behaviour at least as well as behavioural scientists — [arXiv 2208.01167](https://arxiv.org/pdf/2208.01167v1.pdf)

**Forecasting Collaborative (Grossmann et al. 2023)**
- "Insights into the accuracy of social scientists' forecasts of societal change," ***Nature Human Behaviour* 7(4):484–501 (2023), DOI 10.1038/s41562-022-01517-1** — [Strathprints](https://strathprints.strath.ac.uk/84314/); [Oxford INET](https://www.inet.ox.ac.uk/publications/insights-into-the-accuracy-of-social-scientists-forecasts-of-societal-change); [Stanford Sociology](https://sociology.stanford.edu/publications/insights-accuracy-social-scientists-forecasts-societal-change)
- Two tournaments: **86 teams / 359 forecasts** and **120 teams / 546 forecasts**. Targets included ideological preferences, polarization and life satisfaction, with monthly forecasts over 12 months and an update at 6 months. On average, scientists' forecasts were **no more accurate than simple statistical baselines** (historical mean, random walk, linear regression) or than a **lay sample (N=802)**. Accuracy was better with domain expertise, interdisciplinary teams, simpler models and use of prior data — [Strathprints](https://strathprints.strath.ac.uk/84314/); [Nottingham repository](https://nottingham-repository.worktribe.com/output/17087610/insights-into-the-accuracy-of-social-scientists-forecasts-of-societal-change)

### Inferences
- **Replicability forecasts** (Replication Markets/repliCATS/SCORE) are the best-developed ground truth for a graph's *edge-confidence* layer. Each SCORE claim has a coded claim, a forecast probability and (for a subset) a realized replication or reproduction outcome. A graph that attaches evidence for/against to each claim can be scored on whether its implied confidence predicts replication. Human crowds at about 73% accuracy set the bar, and SCORE machine baselines were weak.
- **Effect-size forecasts** (SSPP, megastudies, nudge-unit forecasts) test something different: whether knowledge of the literature lets you predict the *magnitude* or *ranking* of new interventions. Megastudies suggest experts fail at ranking. This is the regime where a graph aggregating prior effect sizes could add value, or could show that the literature itself does not contain the answer.
- I4R's finding that robustness falls with replicator experience suggests that "robustness" labels in a graph depend on who checks. Edges should therefore store provenance (who reproduced, with what protocol), not a single binary.

### Gaps
- Not found / not verified in this session: **Camerer et al. 2016 (*Science*, economics experiments)** and **2018 (*NHB*, Science/Nature papers)** headline replication rates and market accuracies. **Many Labs 1–5** forecast data. **Metaculus or Good Judgment** questions on scientific results (no source found). The license terms on the SCORE OSF project (DOI given, license not confirmed).
- The title and exact accuracy figures of the SCORE *forecasting* Nature paper (Mody et al. per COS) could not be confirmed from the full text. The 73%/68% figures come from the MetaArXiv preprint.
- No count was found for how many SCORE claims have realized replication vs. reproduction outcomes vs. forecasts only.

---

## 3. Evidence / meta-analysis databases in social science (scale, data model, access)

### Takeaway
Several databases already encode social-science findings in a structured, near-graph form. The most graph-ready are the **Cooperation Databank** (ontology-coded, about 2,600 studies and about 14k effects, served as linked data on TriplyDB) and **metaBUS** (about 1M correlations, I/O psychology, with a taxonomy). The **Human Behaviour-Change Project** contributes a formal ontology (BCIO, on BioPortal) built for exactly this purpose. Development economics has the broadest study coverage: the **3ie Development Evidence Portal** (10k–20k+ records) is a bibliographic and evidence-map layer, and **AidGrade** (about 600 papers, 20 intervention meta-analyses) is an effect-size layer. Replication databases (FReD, FLoRA, SCORE, I4R) supply robustness labels.

### Cited Findings
**Cooperation Databank (CoDa)**
- Spadaro et al. (2022), "The Cooperation Databank: Machine-Readable Science Accelerates Research Synthesis," *Perspectives on Psychological Science* 17(5) — [PMC9442633](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9442633/); [PubMed 35580271](https://pubmed.ncbi.nlm.nih.gov/35580271/); [APS journal page](https://www.psychologicalscience.org/journals/perspectives/17456916211053319/)
- Scale: **2,636 studies (1958–2017), 78 societies, 356,283 participants**. Experts coded **312 variables**, including **13,959 effects**. Other sources give 2,641 studies and 275 variables — [PMC9442633](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9442633/); [CORDIS project report](https://cordis.europa.eu/project/id/635356/reporting/de)
- Inclusion: human participants in a conflict-of-interest situation modelled as a prisoner's dilemma, public-goods game or resource dilemma — [PMC9442633](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9442633/)
- Data model: an **ontology that defines and relates concepts in cooperation research** and can represent relations between results of correlational and experimental studies. A platform supports study retrieval, meta-analysis, meta-regression, publication-bias and power analysis — [PMC9442633](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9442633/)
- Access: completed and made **public and open access** (cooperationdatabank.org). It is also served as **linked data on ODISSEI's TriplyDB instance** — [CORDIS](https://cordis.europa.eu/project/id/635356/reporting/de); [odissei.triply.cc/coda](https://odissei.triply.cc/coda)

**metaBUS (I/O psychology / management)**
- About **1,038,319 effect sizes from 16,616 articles (1980–2017)**. An earlier version had about 780,000 correlations from about 9,000 articles. Each article contributes on average about 75 zero-order correlations (2018 version). It is a "standards-based platform for curating applied-psychology research" built on correlation matrices — [Bosco et al. 2020, AMPPS](https://journals.sagepub.com/doi/full/10.1177/2515245919882693); [ResearchGate: Advancing Meta-Analysis With Knowledge-Management Platforms](https://www.researchgate.net/publication/337548979_Advancing_Meta-Analysis_With_Knowledge-Management_Platforms_Using_metaBUS_in_Psychology); [Personnel Assessment and Decisions vol. 1](https://repository.rice.edu/server/api/core/bitstreams/eb3e9e31-f21b-4ebf-828c-cad705a79c40/content); [Cloud-based meta-analysis: Welcome to metaBUS](https://www.researchgate.net/publication/285912916_Cloud-based_Meta-analysis_to_Bridge_Science_and_Practice_Welcome_to_metaBUS)
- Used for published meta-analyses, e.g., on career satisfaction — [Emerald](https://www.emerald.com/cdi/article-abstract/22/5/565/94195/A-metaBUS-enabled-meta-analysis-of-career?redirectedFrom=PDF)

**Human Behaviour-Change Project (HBCP; Michie et al., UCL) and BCIO**
- Aim: an AI-based knowledge system to find behavioural-science research, **extract key information using an ontology**, and **predict intervention outcomes in novel scenarios** — [UCL HBCP page](https://www.ucl.ac.uk/brain-sciences/behaviour-change/research-0/advancing-behavioural-science-and-its-application/human-behaviour-change-project)
- The **Behaviour Change Intervention Ontology (BCIO)** is public on BioPortal. It was last uploaded **9 July 2025**, and its upper level specifies **42 entities** — [BioPortal BCIO](https://bioportal.bioontology.org/ontologies/BCIO)
- Background and ML papers: [Mac Aonghusa & Michie, AI and behavioural science (UCL Discovery)](https://discovery-pp.ucl.ac.uk/10118969/1/Mac%20Aonghusa%20%26%20Michie%20Artificial%20Intelligence%20and%20Behavioural%20Science.pdf); [HBCP prediction paper (UCL Discovery)](https://discovery.ucl.ac.uk/id/eprint/10056962/1/paper_13.pdf); [PMC7791611](https://pmc.ncbi.nlm.nih.gov/articles/PMC7791611); [Michie 2025 conference slides](https://usher.ed.ac.uk/sites/default/files/2025-06/Professor%20Susan%20Michie%26%23039%3Bs%20Psychology%2C%20Health%20and%20Medicine%20Annual%20Conference%202025%20presentation%20slides..pdf)

**AidGrade (Vivalt)**
- A non-profit founded by Eva Vivalt in **2012**. It ran **20 meta-analyses/systematic reviews** of development programmes, with data collected 2012–2014. The database holds about **600 papers** (blog), or 647 papers (2015 draft) — [Vivalt, "How Much Can We Generalize" (2015 draft)](https://evavivalt.com/wp-content/uploads/2015/05/aer20151015.pdf); [World Bank Development Impact guest post](https://blogs.worldbank.org/en/impactevaluations/what-do-600-papers-20-types-interventions-tell-us-about-how-much-impact-evaluations-generalize-guest)
- Method: leave-one-out hierarchical Bayesian meta-analyses within each intervention–outcome pair, testing how well the pooled estimate predicts the held-out study. Results varied more than expected. Most programmes were statistically indistinguishable on a given goal, government-implemented programmes fared worse than academic/NGO ones, and there was little evidence of bias in RCTs — same sources; [Giving What We Can interview](https://www.givingwhatwecan.org/blog/without-kind-work-we-could-make-fantastically-wrong-predictions-interview-eva-vivalt)

**3ie Development Evidence Portal (DEP) and Evidence Gap Maps**
- An undated 3ie workshop page says the DEP holds **over 20,000 impact evaluations and systematic reviews**. Other 3ie pages say >10,000 or >11,000 IEs and about 1,000 SRs. The 2020 launch listed **3,745 IEs, 730 SRs, 20 EGMs** — [3ie DEP workshop](https://www.3ieimpact.org/events/hands-workshop-using-3ies-development-evidence-portal-dep); [3ie strategy](https://www.3ieimpact.org/about/strategy); [15 years of 3ie](https://www.3ieimpact.org/blogs/15-years-3ie-reflecting-our-contributions-and-work-ahead); [3ie EGMs](https://www.3ieimpact.org/evidence-hub/evidence-gap-maps); [DEP insights: where is the evidence?](https://www.3ieimpact.org/blogs/insights-development-evidence-portal-where-evidence-map)

**EEF Teaching and Learning Toolkit (education, UK)**
- First created in 2011 from **over 250 meta-analyses across 30 areas**. The version launched in **autumn 2021** draws on a database of **over 2,500 single studies**, coded to consistent inclusion criteria under a 2019 protocol — [EEF Evidence Database Protocol (June 2019)](https://educationendowmentfoundation.org.uk/public/files/Toolkit/EEF_Evidence_Database_Protocol_and_Analysis_Plan_June2019.pdf); [EEF Toolkit](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit); [Durham repository](https://durham-repository.worktribe.com/OutputFile/1207896)

**Replication databases (psychology-centred)**
- **FReD (FORRT Replication Database)**: **1,239 original findings paired with replication findings** in its descriptive paper — [PMC12270267](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12270267/); [UvA DARE](https://www.dare.uva.nl/id/8f33ae48-bbfe-4bbf-b192-38c104874595). The data are on GitHub (forrtproject/FReD-data), with an explorer app — [FReD-data mirror](https://gh.r-mj.com/forrtproject/FReD-data); [FReD explorer](https://forrt.org/fred-apps/explorer/)
- **FLoRA (FORRT Library of Reproduction and Replication Attempts)**: cross-field tracking, but **without statistical data**. Its outcome labels are a starting point only — [FLoRA](https://forrt.org/replication-hub/flora/); [FLoRA explorer](https://forrt.org/flora-explorer/); [FORRT Replication Hub](https://forrt.org/replication-hub)

**Registries**
- **AEA RCT Registry** (socialscienceregistry.org): cached search pages report **11,722 to 12,910 trials**, with the latest visible registrations dated 30 Sept 2026. The live count is likely at or above the upper figure — [AEA RCT Registry search](https://www.socialscienceregistry.org/trials/search?page=10)
- **OSF SCORE registry**: hundreds of registrations for individual reproduction/replication tests — [COS](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility)

### Inferences
Inventory summary for the graph project. Access and coding are as reported above; "seed / validate / divergence" uses the brief's (a)/(b)/(c):

| Source | Unit coded | Approx. scale | Access | Best use |
|---|---|---|---|---|
| Cooperation Databank | study → effect, ontology variables | 2.6k studies / 14k effects | Open; linked data (TriplyDB) | (a) seed: already a typed graph |
| metaBUS | bivariate correlation, taxonomy-coded | about 1M effects / 16.6k articles | Platform (terms not verified) | (a) seed, correlational edges |
| HBCP / BCIO | intervention, context, outcome ontology | 42 upper-level entities | Open ontology (BioPortal) | (a) schema for intervention claims |
| AidGrade | intervention × outcome effect sizes | about 600 papers, 20 interventions | Not verified | (a) seed, (c) heterogeneity |
| 3ie DEP / EGMs | study records, EGM cells | 10k–20k+ records | Free web portal (bulk terms not verified) | (a) bibliographic scaffold; "missing evidence" from EGM gaps |
| EEF Toolkit DB | single studies under 30 strands | >2.5k studies | Not verified | (a) education pilot |
| FReD / FLoRA / SCORE / I4R | original → replication pairs | 1.2k pairs (FReD); 3.9k papers (SCORE); 110 papers (I4R) | GitHub / OSF | (b) robustness labels for claims |
| SSPP | question → forecast distribution → realized result | 176 studies / 87k predictions | Author-level; bulk not confirmed | (b) and (c) |
| AEA RCT Registry | pre-registered trial, outcomes, PAP | about 12–13k trials | Public web | (a) declared hypotheses, (c) unpublished/null trials ("missing evidence") |

- **EGMs map directly onto "missing evidence" nodes.** 3ie's evidence gap maps are, by construction, an intervention × outcome matrix showing where evidence is absent.
- **Registries plus published outcomes** allow "registered but never reported" claims to be represented as explicit missing evidence.

### Gaps
- Not verified in this session; to check on project sites:
  - **Campbell Collaboration** library size and data model.
  - **J-PAL** policy insights / evaluation database counts.
  - **What Works Clearinghouse** study-review data download (WWC is known to offer downloadable review data, but this was not confirmed here).
  - **MetaLab** (developmental/language meta-analyses) and **MetaPsy** (psychotherapy RCT meta-analytic databases).
  - **Psychological Science Accelerator** datasets.
  - **Replication WIKI** (economics).
  - **Brodeur et al. p-hacking datasets** ("Star Wars" 2016; "Methods Matter" 2020), including their test counts.
- Current (2026) sizes and licenses were not confirmed for metaBUS, AidGrade and the EEF database. The metaBUS 1M figure dates to about 2017–2018.
- The 3ie "20,000+" figure is undated, and the bulk-export/API terms for the DEP were not found.
- No accuracy figures were found for HBCP's ML outcome prediction.

---

## 4. What these sources reveal about the gap between expert beliefs and the evidence

### Takeaway
Four patterns recur. Experts and policymakers systematically **over-predict effect sizes** (SSPP, nudge units, LLMs too). Crowds are **good at sign/replicability but poor at ranking interventions**. Confidence and field-specific expertise often **do not** improve accuracy. Policymakers **update asymmetrically and ignore uncertainty**. I found no study that explicitly measures "knowledge that exists in the literature but not in experts' heads." AidGrade-style leave-one-out prediction combined with SSPP-style forecasts would be the natural way to construct that measurement.

### Cited Findings
- **Over-prediction:**
  - SSPP forecasters over-estimate treatment effects on average — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)
  - Most forecasters over-estimate nudge-unit effects, but practitioners are nearly calibrated — [NBER conference paper (DellaVigna & Linos, attribution unverified)](https://conference.nber.org/conf_papers/f142659/f142659.pdf)
  - LLM-simulated experiments also overestimate effect sizes — [Nature 2026](https://www.nature.com/articles/s41586-026-10742-x)
- **Aggregate accuracy vs. ranking:**
  - The mean SSPP forecast is quite predictive — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)
  - Megastudy judges failed to predict which interventions would be most effective — [Milkman 2021](https://Www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf); [Bowen](https://ar5iv.labs.arxiv.org/html/2208.01167)
- **Expertise and confidence:**
  - Field expertise does not raise accuracy (academics do beat non-academics) — [DellaVigna & Pope, NBER w22566](https://www.nber.org/papers/w22566.pdf)
  - Confidence is negatively associated with accuracy — [NBER w34493](https://www.nber.org/system/files/working_papers/w34493/w34493.pdf)
  - Social scientists' societal-change forecasts are no better than naive statistical baselines or lay forecasts — [Grossmann et al. 2023](https://strathprints.strath.ac.uk/84314/)
- **Replicability beliefs are informative:**
  - Markets reached 71% (Dreber 2015) and 73% (pooled 103 findings) accuracy; SCORE Replication Markets 73%, repliCATS 68% — [Dreber PNAS](https://projects.iq.harvard.edu/files/yiling/files/pnas.1516179112.pdf); [Gordon et al. 2021](https://arxiv.org/abs/2102.00517v1); [MetaArXiv vgyed_v2](https://osf.io/preprints/metaarxiv/vgyed_v2)
  - Machine methods were not consistently effective — [COS](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility)
- **Policymaker priors and updating:** Vivalt & Coville (*J. Development Economics*, 2023) elicited priors from policymakers, practitioners and researchers at World Bank/IDB impact-evaluation workshops. Participants were then shown high or low point estimates with narrow or wide confidence intervals. All groups showed **asymmetric updating on good news** and **insensitivity to confidence intervals**, with few between-group differences — [Vivalt & Coville PDF](https://evavivalt.com/wp-content/uploads/How-Do-Policymakers-Update.pdf); [AEA 2023 session](https://aeaweb.org/conference/2023/program/paper/t2Y8NNFr)
- Follow-up work: Vivalt, Coville & KC (2025) on local-expert advice vs. formal impact-evaluation evidence. A separate finding is that policymakers' valuations of programmes are **inelastic to measured impact** (Toma & Bell) — summarized via [World Bank SIEF slides](https://thedocs.worldbank.org/en/doc/ed591692bc57c37f24021244b7be3b5a-0090052025/original/SIEF.pdf) and [Harvard People Lab, "What policymakers want" (2026)](https://peoplelab.hks.harvard.edu/wp-content/uploads/2026/07/What-policymakers-want.pdf) (exact attribution of each finding to each PDF not verified)
- **Literature vs. new studies:** AidGrade's leave-one-out analysis shows prior studies in the same intervention–outcome cell predict a new study's result poorly, because heterogeneity is larger than expected — [World Bank guest post](https://blogs.worldbank.org/en/impactevaluations/what-do-600-papers-20-types-interventions-tell-us-about-how-much-impact-evaluations-generalize-guest); [Vivalt 2015 draft](https://evavivalt.com/wp-content/uploads/2015/05/aer20151015.pdf)

### Inferences
- These sources support a concrete operationalization of "knowledge in the literature but not in experts' heads." For a question with an SSPP forecast, compute a **literature-implied prediction**, e.g., an AidGrade/3ie meta-analytic estimate for the same intervention–outcome cell. Then compare three errors against the realized result: (i) the crowd forecast error, (ii) the literature-implied error, and (iii) an LLM's error. Cases where (ii) is small and (i) is large are "knowledge the literature has but experts don't." Cases where both are large are "results nobody knew," the novel findings that the 2019 *Science* piece argued forecasts would help identify.
- AidGrade's heterogeneity result is a warning. The literature-implied prediction may itself be weak, so the graph needs moderator/context nodes (implementer, country, dosage), not just intervention → outcome edges. The BCIO setting/population/mode-of-delivery classes are a ready-made schema for these.
- Over-prediction by both humans and LLMs suggests a systematic "optimism prior" in the published literature, consistent with publication bias. A graph that stores null/unpublished registry results could correct it.

### Gaps
- No paper found that explicitly measures "literature knowledge not held by experts" by pairing meta-analytic predictions with SSPP forecasts. This looks like an open research opportunity, but absence of evidence from about 25 searches is not proof none exists.
- Not found: systematic studies of *belief updating* by academic experts after SSPP results, beyond the policymaker work.

---

## 5. Best-suited narrow pilot domains (many coded studies AND expert predictions)

### Takeaway
The strongest pilots combine (1) a structured, already-coded evidence base, (2) ex-ante expert forecasts, and (3) realized outcomes. Development RCTs (cash transfers and related anti-poverty interventions) and nudge/behavioural interventions satisfy all three. Cooperation games offer the most graph-ready coded data but lack forecasts. SCORE/I4R/FReD give the best replicability ground truth.

### Cited Findings
- Development RCTs have:
  - an effect-size database across 20 intervention types (AidGrade) — [World Bank guest post](https://blogs.worldbank.org/en/impactevaluations/what-do-600-papers-20-types-interventions-tell-us-about-how-much-impact-evaluations-generalize-guest)
  - a 10k–20k+ record evidence portal with gap maps (3ie) — [3ie](https://www.3ieimpact.org/events/hands-workshop-using-3ies-development-evidence-portal-dep)
  - a forecast archive (SSPP, with World Bank/BITSS involvement) — [World Bank blog](https://blogs.worldbank.org/en/impactevaluations/announcing-launch-social-science-prediction-platform)
  - policymaker prior data — [Vivalt & Coville](https://evavivalt.com/wp-content/uploads/How-Do-Policymakers-Update.pdf)
  - about 12–13k registered trials — [AEA RCT Registry](https://www.socialscienceregistry.org/trials/search?page=10)
- Nudges have megastudies with expert predictions (53 gym nudges, 90 practitioner forecasters; 22 flu-vaccination texts), nudge-unit forecast data, and a formal intervention ontology (BCIO) — [Bowen](https://ar5iv.labs.arxiv.org/html/2208.01167); [Milkman 2021](https://Www.Gwern.net/doc/statistics/prediction/2021-milkman.pdf); [BioPortal BCIO](https://bioportal.bioontology.org/ontologies/BCIO)
- Cooperation has 2,636 ontology-coded studies with 13,959 effects, openly served as linked data — [PMC9442633](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9442633/); [TriplyDB](https://odissei.triply.cc/coda)
- Replicability has SCORE (claims from 3,900 papers, forecasts and outcomes, OSF DOI 10.17605/OSF.IO/DTZX4), I4R (110 papers) and FReD (1,239 pairs) — [COS](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility); [Miguel page](https://emiguel.econ.berkeley.edu/research/reproducibility-and-robustness-of-economics-and-political-science-research/); [PMC12270267](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12270267/)
- Survey experiments have a 70-study / 469-effect archive with human-forecaster and LLM benchmarks — [Nature 2026](https://www.nature.com/articles/s41586-026-10742-x)
- Education has the EEF database of >2,500 single studies in 30 strands — [EEF protocol](https://educationendowmentfoundation.org.uk/public/files/Toolkit/EEF_Evidence_Database_Protocol_and_Analysis_Plan_June2019.pdf)

### Inferences
**Ranked pilot domain / data combinations:**

1. **Cash transfers and adjacent anti-poverty RCTs (development economics):** AidGrade + 3ie DEP/EGMs + AEA Registry to seed the graph, SSPP development-project forecasts and Vivalt–Coville priors to validate.
   - *Why:* this is the only domain with all four layers: coded effect sizes, an evidence-gap map for "missing evidence," registry entries for unpublished results, and ex-ante expert/policymaker beliefs scored against realized RCT outcomes.
   - *Fit:* it is the user's home discipline, so coding quality can be checked in-house.
   - *Risk:* SSPP bulk access must be negotiated. The number of cash-transfer projects on SSPP is unverified.
2. **Nudges / behavioural interventions (vaccination, exercise, savings):** megastudy arms with practitioner forecasts, nudge-unit trials with forecasts, and BCIO as the schema.
   - *Why:* many arms test one outcome under one protocol, so ground truth is clean. Experts demonstrably fail at ranking, which makes this the clearest test of whether a graph "knows more than experts."
   - *Fit:* BCIO already defines intervention/context/outcome classes.
3. **Replicability of published social and behavioural claims:** SCORE claims + Replication Markets/repliCATS forecasts + outcomes, I4R robustness data, FReD pairs.
   - *Why:* this is the best ground truth for the *evidence-for/against and confidence* layer. It is open (OSF, GitHub) and has strong human baselines (about 73%) and weak machine baselines to beat.
   - *Limit:* it tests claim credibility, not domain knowledge.
4. **Human cooperation / social dilemmas:** Cooperation Databank.
   - *Why:* it is already an ontology-coded, openly accessible linked-data graph of about 14k effects, ideal for testing the schema and LLM extraction against expert gold coding.
   - *Gap:* no expert forecasts exist; they could be elicited on SSPP for new cooperation experiments.
5. **U.S. survey experiments (TESS-style):** Ashokkumar et al.'s archive of 70 experiments, with human-forecaster and LLM accuracy benchmarks.
   - *Why:* this is a ready "graph vs. LLM vs. crowd" benchmark.
   - *Limit:* it is less tied to a cumulative causal literature, so it is weaker for seeding.

Lower priority: education (EEF/WWC; large coded bases, but forecast data are sparse and access unverified) and growth mindset/minimum wage (rich literatures, but no structured forecast archive was found in this research).

### Gaps
- I could not verify how many SSPP projects fall in each candidate domain. That is the single most important fact for choosing between pilots 1 and 2, and it requires access to socialscienceprediction.org or the w34493 appendix.
- I could not confirm whether megastudy prediction data (practitioner forecasts per arm) are publicly posted alongside the megastudy replication files.
- No structured expert-forecast archive was found for minimum wage, growth mindset, microcredit or deworming specifically. Deworming and microcredit are among AidGrade's intervention meta-analyses per its 20-programme scope, but the exact list was not verified in this session.
