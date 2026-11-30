# AI/LLM methods for extracting, structuring, verifying and reasoning over scientific (especially causal) claims, and whether a specially trained model is needed

Method note for the report writer: I used web search only. Direct page fetches to arxiv.org, cepr.org, cambridge.org and econstor.eu were refused by this session's network policy, so I read no full papers. Every figure below comes from search-result extracts of the primary page that I cite, usually an arXiv abstract or HTML page, a publisher page or a project page. Where versions of a paper report different numbers, I say so. A few items are marked "[background, not re-verified]". These are well-known facts from the canonical paper that I could not re-check this session. Treat them as lower confidence.

---

## 1. Causal-claim extraction from economics and social-science text (incl. effect sizes, study designs, systematic-review data extraction)

### Takeaway
Garg & Fetzer show that a cheap general model (GPT-4o-mini) can build causal-claim graphs over roughly 45k economics papers, with each edge labelled by whether a causal-inference design supports it. Their published materials do not yet report rigorous per-edge validation numbers. In evidence-synthesis work, 2024–2026 LLM pipelines reach about 93–96% accuracy on well-defined categorical or string fields. They remain weak on numeric and effect-size fields, multi-table content and implicit causal statements. Benchmarks for causal-relation extraction (span-level F1 about 0.54–0.73 for fine-tuned models; graph-level F1 about 0.48–0.54 for LLMs) show that this is still the hardest part.

### Cited Findings
**Garg & Fetzer, "Causal Claims in Economics" (arXiv 2501.06873; CESifo WP 11462; CEPR DP19701)**
- They build claim graphs for **44,852 economics papers from 1980–2023**, drawn from NBER and CEPR working papers. — [arXiv abstract](https://arxiv.org/abs/2501.06873); [CEPR DP19701](https://cepr.org/publications/dp19701)
- Model: **GPT-4o-mini**, run in a "multi-stage AI workflow" to extract and analyse claims. — [arXiv PDF](https://arxiv.org/pdf/2501.06873); [IDEAS/RePEc](https://ideas.repec.org/p/arx/papers/2501.06873.html). A related Garg/Fetzer methods piece describes prompts written for a "custom fine-tuned LLM" that returns JSON. Sources therefore differ on whether a fine-tuned variant was used for some stages. — [VoxEU column on LLMs for large-scale information retrieval in economics](https://cepr.org/voxeu/columns/leveraging-large-language-models-large-scale-information-retrieval-economics); [Garg slides, Leibniz Open Science Day 2024](https://www.zbw.eu/fileadmin/pdf/veranstaltungen/2024/04-garg-leibniz-open-science-day.pdf)
- Each edge carries an **evidentiary label**: whether a causal-inference design supports it or only non-causal evidence. — [arXiv PDF](https://arxiv.org/pdf/2501.06873)
- Trend: in v2 (February 2026), the share of causal edges rises from **7.7% (1990) to 31.7% (2020)**. The earlier version reported about **4% to about 28%**. — [arXiv v2](https://arxiv.org/abs/2501.06873v2); [CESifo WP](https://www.ifo.de/en/cesifo/publications/2024/working-paper/causal-claims-economics)
- Findings: measures of causal narrative structure and causal novelty are positively associated with top-five publication and long-run citations. Their non-causal counterparts are weakly related or negatively related. — [arXiv abstract](https://arxiv.org/abs/2501.06873); [VoxEU column "Causal claims in economics"](https://cepr.org/voxeu/columns/causal-claims-economics)
- Data downloads and interactive author- and paper-level knowledge graphs are released. — [arXiv HTML v1](https://arxiv.org/html/2501.06873v1)
- Related economics work extracting structure at scale with LLMs: "AI-Generated Production Networks: Measurement and Applications to Global Trade" (Nov 2024). — [AIPNet paper](https://aipnet.io/wp-content/paper/ai_generated_production_networks_aipnet_v20241118.pdf)

**Pre-LLM economics "narrative" extraction**
- Ash, Gauthier & Widmer, *Relatio* (Political Analysis 2024, 32:115–132): they use semantic role labelling to extract agent–verb–patient "narratives" from the US Congressional Record, cluster hundreds of thousands of unique roles into interpretable groups, and validate the clusters with human annotators. The open-source Python package is `relatio`. — [arXiv 2108.01720](https://arxiv.org/pdf/2108.01720); [EconPapers](https://econpapers.repec.org/RePEc:cup:polals:v:32:y:2024:i:1:p:115-132_8)

**Causal-relation extraction corpora and benchmarks**
- BECauSE 2.0 (Dunietz, Levin & Carbonell, LAW 2017) annotates causal language plus seven commonly co-present relations (e.g., temporal, correlation) expressed through the same constructions. It reports "high inter-annotator agreement". — [ACL Anthology W17-0812](https://aclanthology.org/W17-0812/). I could not retrieve the exact kappa values.
- Causal News Corpus / CASE 2022 Shared Task 3: best F1 **86.19%** on sentence-level causal detection (Subtask 1) and **54.15%** on cause/effect/signal span extraction (Subtask 2). All top systems were fine-tuned pretrained LMs. — [Tan et al., arXiv 2211.12154](https://arxiv.org/pdf/2211.12154)
- CASE 2023: best Subtask 1 F1 **84.66%** (DeepBlueAI). Best Subtask 2 F1 **72.79%** (BoschAI, fine-tuned BERT-large/RoBERTa-large sequence tagging, up to three causal relations per sentence). — [CASE 2023 report, arXiv 2312.01244](https://arxiv.org/pdf/2312.01244)
- ReCITE / ReCAST (arXiv 2505.18931): LLMs reconstruct causal graphs from academic papers that contain causal-loop diagrams. The best model reaches average **F1 0.535** (an earlier version reported **0.477**). LLMs "particularly struggle with implicitly stated causal information". — [arXiv 2505.18931v3](https://arxiv.org/html/2505.18931v3)
- An LLM pipeline extracting associational relations from scientific literature to build causal graphs used self-consistency prompting to reduce uncertainty. — [arXiv 2402.15301](https://arxiv.org/html/2402.15301v1)
- Counterclaims in causality extraction is now a research topic. This matters for "evidence against" edges. — ["Investigating Counterclaims in Causality Extraction from Text", arXiv 2510.08224](https://arxiv.org/html/2510.08224v2)
- I could not find any LLM (ChatGPT/GPT-4) evaluation on the Causal News Corpus. CausalBank (Li et al. 2020, reportedly about 314M cause–effect pairs mined from web text) did not surface in search, so I did not verify it.

**Effect sizes, study designs and systematic-review data extraction (2023–2026)**
- Kataoka et al., *Research Synthesis Methods* (2025): a GPT-4o + o3 pipeline reached **96.3% accuracy on an external validation set**, with lower accuracy on other datasets. String variables (country, design, drug, outcome definitions) were extracted better than **numeric variables, whose extraction "remained inadequate"**. — [Cambridge Core](https://www.cambridge.org/core/journals/research-synthesis-methods/article/automating-the-data-extraction-process-for-systematic-reviews-using-gpt4o-and-o3/28C54A601B80E2BE6611C8B7B15FEDAF)
- Claude 2 vs GPT-4 on 10 articles from a completed systematic review: Claude 2 reached **96.2–96.3% data-element correctness** (secondhand citation of Konet et al.). The authors stress that human validation is essential and that PDF parsing quality matters. — [PubMed 38895747](https://pubmed.ncbi.nlm.nih.gov/38895747/)
- otto-SR (Cao et al., medRxiv preprint, June 2025): an end-to-end LLM systematic-review workflow. Screening sensitivity **96.7%** and specificity 97.9%, against human dual screening at 81.7% and 98.1%. Data-extraction accuracy **93.1%** against **79.7%** for humans. On a full issue of **12 Cochrane reviews** it found 114 eligible studies against 64 found by the original authors. Re-analysis made effects newly significant in 2 reviews and removed significance in 1. The work is not peer-reviewed and the tool is not public. — [medRxiv 2025.06.13.25329541](https://www.medrxiv.org/content/10.1101/2025.06.13.25329541.full.pdf); [ISPOR 2026 poster](https://www.ispor.org/heor-resources/presentations-database/presentation-cti/ispor-2026/poster-session-2-4/automation-of-systematic-reviews-with-large-language-models)
- Meta-analysis extraction benchmark (Li et al., arXiv 2507.15152; Gemini-2.0-flash, Grok-3 and GPT-4o-mini on full-text RCTs): models are weak on participant and intervention data. Task-specific prompts and model ensembles give "distinct but complementary benefits". The authors argue the level of automation should match task risk. — [arXiv 2507.15152](https://arxiv.org/html/2507.15152v1); [Massey repository](https://mro.massey.ac.nz/bitstreams/ac6c526f-1705-49d7-882a-b552020f4c8f/download)
- Elicit: Bianchi et al. (*Cochrane Evidence Synthesis and Methods*, 2025) compared it with humans on 20 RCTs and concluded that human verification is necessary. — [Halle repository PDF](https://www.opendata.uni-halle.de/bitstream/1981185920/122207/1/Cochrane%20Evidence%20Synthesis%20and%20Methods%20-%202025%20-%20Bianchi%20-%20Data%20Extractions%20Using%20a%20Large%20Language%20Model%20Elicit%20and%20Human.pdf). In an evaluation across 7 reviews in life and environmental sciences, Elicit's "high-accuracy mode" reached **77% value matches, 10% quote matches and 0% reasoning matches**. Performance was sensitive to prompt, account and algorithm changes. — [EcoEvoRxiv](https://ecoevorxiv.org/repository/object/9909/download/18365)
- A study comparing LLMs and human experts on extracting effect sizes from **156 educational meta-analyses** found accuracy comparable to human experts. — via [search summary of Cambridge Core RSM article](https://www.cambridge.org/core/product/2EA4DAFAAC11E76216DC0A512CA29D59/core-reader) (title and authors not confirmed)
- An Asian Development Bank working paper on LLM extraction for evidence synthesis found that models struggle to interpret data spread across multiple tables and **fail to compute effect sizes when only raw figures are reported**. — [IDEAS ADB WP](https://ideas.repec.org/p/ris/adbewp/022484.html)
- In economics meta-analysis, estimates "often require reading several pages of a model section, a table of calibration targets, and an appendix". One LLM-assisted inflation meta-analysis therefore used a small hand-coded training set. — [arXiv 2608.00567](https://arxiv.org/pdf/2608.00567)
- Prompt iteration matters: in a JMIR AI (Sept 2025) ChatGPT study, accuracy improved by 33% and 23% between initial and final prompts for two item types. — [PMC12425462](https://pmc.ncbi.nlm.nih.gov/articles/PMC12425462)

**Pre-LLM evidence-synthesis automation (older and largely superseded, but useful baselines)**
- RobotReviewer's risk-of-bias classification was 5–10 points below published human assessments (ACL 2017 system paper). — [ACL P17-4002](https://preview.aclanthology.org/fix_video/P17-4002.pdf). A 2022 BMC MRM evaluation found its RoB accuracy exceeded that of *new* human assessors by 1–2%. — [BMC MRM 2022](https://link.springer.com/content/pdf/10.1186/s12874-022-01649-y.pdf)
- Trialstreamer is a daily-updated database of RCTs with ML-extracted PICO, sample sizes, key findings and a risk-of-bias indicator. — [medRxiv 2020](https://medrxiv.org/content/10.1101/2020.05.15.20103044v1.full-text)

### Inferences
- Garg & Fetzer's design (a cheap model, a multi-stage workflow, an evidentiary label per edge) is the closest template for an economics-wide claim graph. They report correlations between graph features and publication outcomes. A precision/recall audit of the edges themselves is less visible. A new project should treat per-edge validation as its own contribution.
- Across evidence-synthesis studies, the error budget sits in numeric fields (effect sizes, SEs, Ns), multi-table aggregation and implicit relations. A causal-claim graph that stores effect magnitudes needs either a separate, more careful table-extraction pass or human verification of numeric fields.
- Span-level causal extraction F1 of about 0.54–0.73 (fine-tuned, news text) and graph-level F1 of about 0.5 (LLMs, papers) suggest that "who causes what" is still far from solved at the relation level. Paper-level claim extraction, where the model summarises the paper's main findings, is easier than exhaustive sentence-level extraction, and is what Garg & Fetzer appear to do.

### Gaps
- I could not access the Garg & Fetzer full text, so the following are unknown: exact input length per paper, schema fields, node-normalisation method (embedding clustering or JEL mapping), human-validation numbers and cost.
- I found no published LLM benchmark for extracting identification strategy (DiD/IV/RDD/RCT) together with effect size, SE and sample from economics papers, and no inter-annotator agreement figures for that task.
- No exact kappa for BECauSE 2.0. CausalBank was not verified.

---

## 2. Scientific claim verification, citation stance/intent and argument mining

### Takeaway
Claim-verification benchmarks (SciFact, HealthVer, Climate-FEVER, COVID-Fact) are mature. Their gold labels are noisy enough that 2–4-point F1 differences between models may not be meaningful. LLMs beat lay humans but are "not sufficient" under standard prompting. On citation intent, fine-tuned SciBERT (about 85 F1 on SciCite) remains competitive with fine-tuned 7B LLMs. For a claim graph, the most useful operational evidence is PaperQA2/ContraCrow-style contradiction mining: about 2.3 contradictions flagged per biology paper, 70% confirmed by experts.

### Cited Findings
- SciFact (Ai2) has a public leaderboard reporting sentence-level, abstract-level and label+rationale micro-F1. — [SciFact leaderboard](https://leaderboard.allenai.org/scifact/submissions/public). In an older full-pipeline setting, models reached about 46.5% F1, against 72.7% when given oracle abstracts. Retrieval is therefore a major bottleneck. — [alphaXiv SciFact benchmark page](https://alphaxiv.org/benchmarks/university-of-washington/scifact). These are older figures and likely superseded.
- 2026 BioNLP: an LLM-assisted audit of SciFact gold labels found that correcting the dev labels changes binary macro-F1 by **1.7–3.8 points** for GPT-5.4 mini/nano and Claude Haiku 4.5. That is comparable to the gaps between leaderboard entries. — [ACL Anthology 2026.bionlp-1.9](https://aclanthology.org/2026.bionlp-1.9/)
- On a 138-claim scientific truthfulness benchmark (2025 CEUR workshop), all LLMs beat human testers on F1 and accuracy, but performance was "still not sufficient for reliable scientific claim verification under standard prompt settings". — [CEUR-WS Vol-4161](https://ceur-ws.org/Vol-4161/paper1.pdf)
- New directions: cross-modal claim verification against figures and tables (SciClaimEval, 2026) and end-to-end generative biomedical claim analysis (SciClaims, 2025). — [SciClaimEval arXiv 2602.07621](https://arxiv.org/html/2602.07621v1); [SciClaims arXiv 2503.18526](https://arxiv.org/html/2503.18526v2)
- Dataset sizes [background, not re-verified]: SciFact has 1,409 expert-written claims against 5,183 abstracts ([Wadden et al. EMNLP 2020](https://aclanthology.org/2020.emnlp-main.609/)). Climate-FEVER has 1,535 real-world claims ([Diggelmann et al. 2020](https://arxiv.org/abs/2012.00614)). HealthVer has about 14k claim–evidence pairs ([Sarrouti et al. 2021](https://aclanthology.org/2021.findings-emnlp.297/)). COVID-Fact has about 4k claims ([Saakyan et al. ACL 2021](https://aclanthology.org/2021.acl-long.165/)).
- PaperQA2/ContraCrow (FutureHouse, 2024): it flags **2.34 ± 1.99 contradictions per paper** in a random subset of biology papers, and **70%** of these are validated by human experts. — [arXiv 2409.13740](https://arxiv.org/html/2409.13740v2); [FutureHouse PaperQA2 page](https://www.futurehouse.org/paperqa)
- Citation intent: SciBERT-base scores about **84.8 F1 on SciCite** and **71.8 F1 on ACL-ARC** (mean of 5 seeds). — [arXiv 2506.23990](https://arxiv.org/pdf/2506.23990). Across 12 open LLM variants, fine-tuning beat the instruction-tuned baseline by a relative **8% F1 on SciCite and 4.3% on ACL-ARC**. — [arXiv 2502.14561](https://arxiv.org/html/2502.14561v3). Fine-tuned Falcon-7B reaches **73.3 macro-F1 on ACL-ARC** (LREC 2026). — [arXiv 2607.17738](https://arxiv.org/abs/2607.17738)
- Hedging and certainty: Pei & Jurgens (EMNLP 2021) annotated **2,167 scientific findings** for sentence- and aspect-level certainty. A fine-tuned SciBERT reached **Pearson r = 0.63** on sentence-level certainty and was applied to **431k findings**. Hedges are only a partial proxy for certainty. — [arXiv 2109.14776](https://arxiv.org/abs/2109.14776). Scientific uncertainty also covers research limitations and ungeneralisable conclusions, not just hedges and modals (2025). — [arXiv 2503.11376](https://arxiv.org/html/2503.11376v1). A 2026 preprint documents LLMs *distorting* claim certainty when rewriting or summarising scientific and medical text. — [arXiv 2606.07951](https://arxiv.org/pdf/2606.07951)

### Inferences
- For a claim graph, "evidence for/against" edges can come from two sources: (a) citation-context stance classification (cheap, mature, about 85 F1 for coarse intent), and (b) LLM retrieval-and-compare contradiction mining (ContraCrow-like, 70% precision on flagged contradictions, recall unknown). Both need human spot-checks.
- The certainty-distortion finding implies that the pipeline should extract hedging as a separate field, *quoted verbatim*, rather than letting the summarising model paraphrase it.
- Because label noise is of the same order as model differences, the project's own gold set needs double annotation with adjudication. Otherwise model comparisons will be uninformative.

### Gaps
- I found no current (2025–26) frontier-LLM SOTA figure for SciFact, HealthVer or Climate-FEVER, no zero-shot LLM F1 on SciCite/ACL-ARC from full texts, and no argument-mining benchmark numbers for scientific text (e.g., the SciARG or AbstRCT corpora).
- ContraCrow recall (how many real contradictions it misses) is unreported.

---

## 3. Scientific information extraction and KG construction with LLMs (entities, relations, normalisation, GraphRAG/KGGen)

### Takeaway
Zero-shot and few-shot LLMs still trail fine-tuned small models on strict span-level scientific IE such as SciERC. A modest fine-tune of an LLM (about 500 examples) that outputs JSON records performs well for domain-specific schemas. Graph construction with LLMs (GraphRAG, KGGen) works, but costs are dominated by the LLM calls at indexing time, and entity resolution and de-duplication is the key quality lever.

### Cited Findings
- LLMs for KG construction (Zhu et al., 2023): GPT-4 zero/one-shot on SciERC "has not yet surpassed fully supervised small models" (fine-tuned SOTA about 53.2 F1). — [arXiv 2305.13168](https://arxiv.org/pdf/2305.13168). Older result.
- A one-shot gpt-4o prompt on SciERC joint entity–relation extraction scored about **7.9 micro-F1** in one setup, against **26.6** for a fine-tuned model (a strict end-to-end metric). — [arXiv 2508.12611](https://arxiv.org/pdf/2508.12611)
- Biomedical end-to-end zero-shot relation extraction with GPT-4/o1 came "proximal to fine-tuned methods". It performs poorly on instances with many relations and makes errors at mention boundaries. — [arXiv 2504.04083](https://arxiv.org/pdf/2504.04083)
- For scientific IE, RL-style fine-tuning (MimicSFT + R²GRPO) has been proposed because zero-shot general LLMs such as DeepSeek-V3 sit well below SFT baselines on SciER. — [arXiv 2505.22068](https://arxiv.org/pdf/2505.22068)
- Dagdelen et al. (*Nature Communications* 2024): GPT-3 and Llama-2 fine-tuned on **about 500 prompt–completion pairs** perform joint NER + relation extraction into JSON records on three materials-science tasks (dopant–host links, MOF cataloguing, composition/phase/morphology/application). The authors argue that scientific knowledge often cannot be modelled as pairwise relations. — [Nature Communications s41467-024-45563-x](https://www.nature.com/articles/s41467-024-45563-x); [arXiv 2212.05238](https://arxiv.org/abs/2212.05238v1)
- KGGen (Stanford et al.; ICLR 2025 workshop; NeurIPS 2025 poster): an LLM extracts triples, then iterative clustering de-duplicates entities and edges to reduce sparsity. On its MINE benchmark (about 100 Wikipedia-length articles; RAG answers questions from the KG), it beats existing extractors by **18%** (one version) and performs comparably to GraphRAG while scaling better as corpus size grows (another version). It is available as a Python package. — [arXiv 2502.09956](https://arxiv.org/abs/2502.09956); [NeurIPS 2025 poster](https://neurips.cc/virtual/2025/poster/117386)
- Microsoft GraphRAG: the LLM calls that build the graph, repeated over the whole corpus, drive most of the cost. — [Microsoft Tech Community, "GraphRAG costs explained"](https://techcommunity.microsoft.com/blog/azure-ai-services-blog/graphrag-costs-explained-what-you-need-to-know/4207978). LazyGraphRAG reports indexing cost equal to vector RAG and **0.1% of full GraphRAG**, plus a configuration at **4% of GraphRAG global-search query cost**. These are Microsoft's own benchmarks on 5,590 AP news articles. — [Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)
- An independent 2025 analysis measured average query prompts of about **38.7k tokens (GraphRAG local)** and about **331k tokens (GraphRAG global)**, against about **879 tokens for vanilla RAG**. — [arXiv 2506.05690](https://arxiv.org/pdf/2506.05690). A 2026 paper argues for explicit "structure pricing", i.e., testing when graph structure is worth the cost. — [arXiv 2609.18099](https://arxiv.org/pdf/2609.18099)
- Causal KGs with frontier agents: CAMEL, a GPT-5/Gemini 2.5 multimodal agent pipeline that reads text and figures, built causal KGs from materials-science literature with **>90% correctness**. That is a correctness rate, not F1, and comes from a 2025 hackathon report. — [arXiv 2605.03205](https://arxiv.org/pdf/2605.03205)
- Ontology learning: the LLMs4OL challenge (2024; 2nd edition 2025 with 8 teams) covers term typing, taxonomy discovery and non-taxonomic relation extraction, and in 2025 added Text2Onto. LLMs performed strongly on term typing and taxonomy discovery. — [LLMs4OL 2024 overview, arXiv 2409.10146](https://arxiv.org/html/2409.10146v1); [2025 participant paper, arXiv 2508.19428](https://arxiv.org/html/2508.19428v1)
- Background datasets [background, not re-verified]: SciERC has 500 AI abstracts with 6 entity and 7 relation types ([Luan et al. EMNLP 2018](https://aclanthology.org/D18-1360/)). SciREX has 438 full papers with document-level N-ary (dataset, method, metric, task) relations ([Jain et al. ACL 2020](https://aclanthology.org/2020.acl-main.670/)). SciRIFF is Ai2's instruction-tuning set for scientific literature tasks ([arXiv 2406.07835](https://arxiv.org/abs/2406.07835)).

### Inferences
- The empirical gap between zero-shot LLMs and fine-tuned extractors is largest on strict span and boundary metrics. It shrinks a lot when the target is normalised, record-level JSON (Dagdelen) or paper-level claims (Garg & Fetzer). A claim graph should be scored on record-level semantic match, not exact spans, plus a separate check that each record is backed by a verbatim quote.
- Entity resolution (merging "minimum wage", "MW increases", "wage floors") will drive graph usefulness more than raw extraction F1. KGGen-style clustering plus LLM adjudication, then mapping to JEL codes, Wikidata or a custom ontology, is the evidenced approach.
- For a static research graph, full GraphRAG-style community summarisation is probably not needed at indexing time. Structured extraction into a property graph, plus vector retrieval over claim texts, keeps costs near vector-RAG levels (LazyGraphRAG logic).

### Gaps
- I found no benchmark of LLM entity linking or normalisation to economics ontologies (JEL codes, or concept schemes such as STW or Wikidata for economic variables), and no official LLMs4OL F1 figures.

---

## 4. Do LLMs encode or predict scientific knowledge? (BrainBench, social-science prediction, replication, AI scientists, literature agents)

### Takeaway
There is strong evidence that general LLMs carry a usable "prior" over results. They beat neuroscience experts at picking real versus altered abstracts (81% vs 63%), correlate at r ≈ 0.85–0.90 with the results of US survey experiments, and reach about 78% directional accuracy on field experiments. The same models systematically **overestimate effect sizes** and turn nulls into significant effects, and they fail on socially complex topics. Retrieval-grounded literature agents (PaperQA2, OpenScholar) can synthesise and cite as well as experts, while ungrounded GPT-4o fabricates 78–90% of citations. Autonomous "AI scientist" systems are company-evaluated and uneven. Synthesis-level statements are about 58% accurate in Kosmos.

### Cited Findings
**Prediction of results**
- Luo et al., *Nature Human Behaviour* (2024), BrainBench: 200 test cases from *Journal of Neuroscience* abstracts across 5 subfields. LLMs averaged **81.4%** accuracy against **63.4%** for human experts (66% for the highest-expertise humans). LLMs were better calibrated. **BrainGPT** (Mistral fine-tuned on neuroscience literature) scored **86% vs 83%** for base Mistral, a gain of about 3 points. — [arXiv 2403.03230](https://arxiv.org/html/2403.03230v4); [UCL news](https://www.ucl.ac.uk/news/2024/nov/ai-can-predict-study-results-better-human-experts)
- Hewitt, Ashokkumar, Ghezae & Willer (Stanford, 2024): GPT-4 simulating US samples on **70 pre-registered survey experiments** gave predicted effects that correlated **r = 0.85** with actual effects, matching or beating human forecasters. On unpublished studies that could not be in training data, **r = 0.90**. — [Stanford AI4PB project page](https://ai4pb.stanford.edu/projects/predicting-results-of-social-science-experiments-using-large-language-models). The revised version covers **469 effects / 119,330 participants**. It finds predictions systematically **overestimate effect sizes**, and on **15 megastudies** correlations were lower but comparable to expert forecasters. — [Stanford GSB](https://www.gsb.stanford.edu/faculty-research/publications/large-language-models-can-predict-results-social-science-experiments)
- Chen, Hu & Lu, "Predicting Field Experiments with LLMs" (arXiv 2504.01167): **276 field experiments** from top journals, 2000–2024 (v1 used 319). Average accuracy is **78%** with no fine-tuning. The distribution is bimodal: about 100% accuracy on 71% of conclusions and about 0% on 18%. Failures concentrate on ethnicity, social norms and ethical dilemmas. — [arXiv 2504.01167v3](https://arxiv.org/html/2504.01167v3)
- Replication: Saynova et al. (2025) used LLM synthetic samples to flag non-replicable studies among **14 Many Labs 2 studies**, reaching F1 up to **77% (Mistral-7B)**, 67% (GPT-4o, Llama-3-8B) and 55% (Qwen-2-7B). — [arXiv 2503.10671](https://arxiv.org/html/2503.10671v1). Cui, Li & Zhou replicated **156 psychology and management experiments** with GPT-4, Claude 3.5 Sonnet and DeepSeek-v3. Main effects replicated in **73–81%** of cases and interactions in **46–63%**. Effect sizes were **2–3× larger** than in human studies. Where originals were null, LLMs produced significant results **68–83%** of the time. — [arXiv 2409.00128](https://arxiv.org/pdf/2409.00128)

**Literature agents and grounded synthesis**
- PaperQA2 (FutureHouse, Sept 2024): on LitQA2, **85.2% precision** (correct when it answers) and **66.0% accuracy**. It exceeds PhD students and postdocs on retrieval and summarisation tasks. WikiCrow summaries were judged more accurate than Wikipedia by blinded biology PhDs and postdocs. — [arXiv 2409.13740](https://arxiv.org/html/2409.13740v2); [FutureHouse](https://www.futurehouse.org/articles/wikicrow)
- OpenScholar (Ai2/UW; *Nature*, 4 Feb 2026): in the study's experiments, GPT-4o (GPT-4 in the arXiv version) **fabricated citations 78–90%** of the time when asked to cite recent literature. OpenScholar cited as accurately as human experts. On correctness it beat GPT-4o by about 5–6.1% and PaperQA2 by about 5.5–7% (figures vary by version). Experts preferred OpenScholar-8B over expert-written answers **51%** of the time and OpenScholar+GPT-4o **70%** of the time, against **32%** for GPT-4o alone. — [UW news](https://www.washington.edu/news/2026/02/04/in-a-study-ai-model-openscholar-synthesizes-scientific-research-and-cites-sources-as-accurately-as-human-experts/); [arXiv 2411.14199](https://arxiv.org/html/2411.14199v1). One critic notes that the benchmarking predates current frontier models. — [Rogue Scholar post](https://rogue-scholar.org/records/yd37z-emb56)

**"AI scientist" systems**
- Google AI co-scientist (Feb 2025): a Gemini 2.0 multi-agent hypothesis generator. Its proposed AML drug-repurposing candidates were validated in vitro (e.g., KIRA6 inhibited KG-1 cell viability at clinically relevant concentrations). Google notes the sample size was small, and its Elo ratings are auto-evaluations, not ground truth. — [Google Research blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/); [arXiv 2502.18864](https://arxiv.org/pdf/2502.18864v1)
- Sakana "AI Scientist", independent evaluation (Beel, Kan & Baumgart, 2025): **$6–15 per paper** with about 3.5 h of human involvement. Code changes were small, a median of 5 citations per paper, and only 5 of 34 citations were from 2020 or later. "Critical shortcomings" but a real step forward. — [arXiv 2502.14297](https://arxiv.org/abs/2502.14297). A Siegen reproduction of 8 papers found about $9 per paper. — [Siegen replication PDF](https://isg.beel.org/wp-content/uploads/2025/07/AI-Scientist-in-Practice-Reproducing-and-Evaluating-Autonomous.pdf)
- Kosmos (Edison Scientific/FutureHouse, Nov 2025): **79.4%** of report statements were judged accurate overall. By statement type: data-analysis claims **85.5%**, literature-review claims **82.1%**, **synthesis statements 57.9%**. These are company-reported figures. — [arXiv 2511.02824](https://arxiv.org/html/2511.02824v2); [Edison announcement](https://edisonscientific.com/articles/announcing-kosmos)
- LLM ideation: in Si, Yang & Hashimoto (ICLR 2025), 79 experts blind-reviewed 49 ideas per condition. AI ideas were rated **more novel (p < 0.05)** and slightly less feasible. LLM self-evaluation and diversity were failure points. — [arXiv 2409.04109](https://arxiv.org/abs/2409.04109). The follow-up execution study ("ideation–execution gap") reportedly found that the advantage of AI ideas shrank or reversed once the ideas were executed [background, not re-verified: [arXiv 2506.20803](https://arxiv.org/abs/2506.20803)].

### Inferences
- "Buried" knowledge is partly recoverable from model weights. For a claim graph, though, LLM priors are best used as features or forecasts, for example a predicted effect sign or a predicted replication probability, kept separate from extracted evidence. Their known biases (inflated effects, false positives on nulls, failure on socially complex topics) make them unsuitable as evidence nodes.
- The OpenScholar and PaperQA2 results are the strongest argument for retrieval grounding with citation-level provenance over parametric recall. They also show that a small (8B) open model plus a good retriever and datastore can match much larger closed models on literature synthesis.
- Kosmos's 58% accuracy on synthesis statements, against 82–86% on single-source statements, mirrors the extraction literature: single-span grounded facts are reliable, while cross-document synthesis is where errors concentrate. A graph should therefore store atomic grounded claims and compute syntheses explicitly.

### Gaps
- I found no independent evaluation of Kosmos, Robin (the ripasudil/dry-AMD claim was traceable only to a secondary source) or the co-scientist beyond the developers' own reports.
- There is no study on whether LLMs can predict *economics* RCT results by design type (IV vs RCT) or forecast replication of economics papers specifically.

---

## 5. Literature-based discovery (recovering "undiscovered public knowledge")

### Takeaway
Content-only embeddings of abstracts can anticipate discoveries years ahead (Tshitoyan: top-50 predictions about 4× more likely than random to be confirmed later). Adding *who works on what* roughly doubles forecast precision (Sourati & Evans). Link prediction on concept graphs works, but simple baselines such as preferential attachment are strong. LLM-era hypothesis benchmarks (MOOSE-Chem, ideation studies) show rediscovery is possible, but contamination control and execution-level validation are the open problems.

### Cited Findings
- Tshitoyan et al., *Nature* 571:95–98 (2019): Word2vec trained on **3.3M materials-science abstracts** captures periodic-table structure and structure–property relations without supervision. Among the top-50 thermoelectric candidates, later-reported materials were found at **4× the rate of random selection**. This is older but foundational work. — [LBNL news](https://newscenter.lbl.gov/2019/07/03/machine-learning-algorithms-can-uncover-hidden-scientific-knowledge/); [OSTI](https://www.osti.gov/pages/servlets/purl/1608271)
- Sourati & Evans, *Nature Human Behaviour* 7:1682–1696 (2023): accounting for the distribution of human experts in the literature yields about a **100% increase in precision** of forecasts of future materials discoveries over a content-only Word2vec model (preprint figure). Press coverage gives 50%–400% gains depending on field. The same model can be inverted to generate "alien", complementary hypotheses. — [arXiv 2306.01495](https://arxiv.org/pdf/2306.01495); [UChicago news](https://news.uchicago.edu/story/human-aware-ai-helps-accelerate-scientific-discoveries-new-research-shows)
- Krenn et al., *Nature Machine Intelligence* 5:1326–1335 (2023), Science4Cast: future research topics are framed as link prediction in an exponentially growing semantic network of AI concepts, from the IEEE BigData 2021 competition and scored by AUC. A simple preferential-attachment baseline beats some learned models but not the top entries. — [Nature MI PDF](https://www.nature.com/articles/s42256-023-00735-0.pdf); [arXiv 2210.00881](https://arxiv.org/abs/2210.00881)
- MOOSE-Chem (ICLR 2025): **51 chemistry papers** annotated by PhD chemists with background, inspirations and hypothesis. Working from the background alone, an LLM with a pre-2024 cutoff "rediscovers many hypotheses with high similarity to the ground truth". The work decomposes discovery into inspiration retrieval → composition → ranking. — [arXiv 2410.07076](https://arxiv.org/abs/2410.07076)
- Swanson's ABC model (fish oil → blood viscosity → Raynaud's, 1986) and the Arrowsmith system are the classic LBD paradigm [background, not re-verified: [Arrowsmith project](http://arrowsmith.psych.uic.edu/)].

### Inferences
- A claim graph with typed causal edges directly supports ABC-style path queries (A→B in one literature, B→C in another, no A→C edge). Sourati & Evans imply that the graph should also store *author and community* metadata, because the human-social structure of the literature carries predictive information.
- Evaluation of discovery claims needs temporal hold-outs: train on literature before year T and test on links that appear after T. Science4Cast and Tshitoyan used this design, and it guards against LLM training-data contamination (MOOSE-Chem's cutoff trick).

### Gaps
- I did not retrieve the exact Science4Cast winning AUC, or any LBD study on economics or social-science literature.

---

## 6. Domain-specific models: what does training a specialised model actually buy?

### Takeaway
The 2023–2026 evidence consistently favours frontier general models with good prompting, retrieval and light fine-tuning over pretraining a domain LLM. BloombergGPT (50B, trained on finance data) lost badly to GPT-4 few-shot. Medprompt GPT-4 beat fine-tuned Med-PaLM 2. Domain pretraining (BrainGPT) adds only about 3 points on top of a strong base. Galactica was withdrawn after about 3 days for hallucination. Domain models still win in specific niches: cheap open models for narrow tasks, privacy or local deployment, and strict span-level IE after fine-tuning.

### Cited Findings
- BloombergGPT vs GPT-4 (Li et al., EMNLP 2023 Industry): on the Financial PhraseBank 50%-agreement subset, **BloombergGPT 5-shot F1 0.51 vs GPT-4 5-shot 0.86**. GPT-4 few-shot is comparable to fine-tuned FinBERT, but GPT-4 struggles on financial NER. — [ACL Anthology 2023.emnlp-industry.39](https://aclanthology.org/2023.emnlp-industry.39); [arXiv 2305.05862](https://arxiv.org/html/2305.05862v2). BloombergGPT itself was a 50B-parameter model trained on about 363B finance tokens plus about 345B general tokens [background, not re-verified: [arXiv 2303.17564](https://arxiv.org/abs/2303.17564)].
- Medprompt (Nori et al., Microsoft, Nov 2023): GPT-4 with general-purpose prompting (dynamic few-shot, CoT, choice-shuffle ensembling) reached SOTA on all 9 MultiMedQA datasets and **>90% on MedQA**, cutting error by **27% relative to Med-PaLM 2**, which uses expensive task-specific fine-tuning. — [arXiv 2311.16452](https://arxiv.org/abs/2311.16452v1); [Microsoft Research](https://www.microsoft.com/en-us/research/publication/can-generalist-foundation-models-outcompete-special-purpose-tuning-case-study-in-medicine/)
- A 2025 survey reports GPT-4 at **90.2 on MedQA**, against open domain models PMC-LLaMA at **56.3** and BioMedLM at **50.3**. Closed general models are most effective, and domain models mostly win among open-source models. — [arXiv 2502.10708](https://arxiv.org/pdf/2502.10708)
- BrainGPT (neuroscience fine-tune of Mistral): **86% vs 83%** for the base model on BrainBench. — [arXiv 2403.03230](https://arxiv.org/html/2403.03230v4)
- Galactica (Meta, Nov 2022): 120B parameters trained on 48M scientific papers, textbooks, lecture notes and other sources. The public demo was pulled after about 2–3 days because it generated fake papers attributed to real researchers and could not separate truth from falsehood. — [MIT Technology Review](https://www.technologyreview.com/2022/11/18/1063487/meta-large-language-model-ai-only-survived-three-days-gpt-3-science/); [OECD AI incident](https://oecd.ai/en/incidents/2022-11-22-6a50)
- Mixing a small share of domain data into *pretraining* beats saving it for fine-tuning in small-scale experiments (ChemPile, MusicPile, ProofPile). For narrow domains this can offset differences in model scale (2026 preprint). — [arXiv 2603.16177](https://arxiv.org/html/2603.16177)
- Medical-domain pretraining study: frontier models often suffice, but they cannot run locally, which matters for sensitive data. — [arXiv 2407.14076](https://arxiv.org/pdf/2407.14076)
- Fine-tuned small open LLMs beat instruction-tuned ones on citation intent by a relative 4–8% F1. — [arXiv 2502.14561](https://arxiv.org/html/2502.14561v3). Fine-tuned extractors beat zero-shot LLMs on strict SciERC metrics. — [arXiv 2508.12611](https://arxiv.org/pdf/2508.12611)
- Background [not re-verified]: SciBERT was pretrained on about 1.14M Semantic Scholar papers ([Beltagy et al. 2019](https://aclanthology.org/D19-1371/)). BioGPT is a 347M–1.5B-parameter PubMed-pretrained GPT ([Luo et al. 2022](https://arxiv.org/abs/2210.10341)).

### Inferences
- Pretraining a domain LLM from scratch costs on the order of millions of dollars (BloombergGPT scale) and was overtaken within months by general models. Nothing in the evidence suggests economics differs. What a project *does* gain from training is: (a) a cheap, reproducible, open model distilled from frontier-labelled data for bulk extraction; (b) better strict-schema compliance and span boundaries; (c) data-governance independence. Supervised fine-tuning or LoRA on a 7–70B open model delivers all three, and none needs pretraining.
- BrainGPT's +3 points on top of base Mistral is the best estimate of "domain knowledge injection" value for *prediction*. It is real but small compared with the jump from weaker to stronger base models.

### Gaps
- I found no econ-specific LLM ("EconBERT"-type) comparison against frontier models on extraction tasks, and no 2025–26 FinBen-style head-to-head.
- I did not verify Meditron, Darwin or OLMo-based science-model figures.

---

## 7. Practicalities in 2026: full text, parsing, cost per paper, agreement, faithfulness, active learning

### Takeaway
PDF to structured text is now cheap: about $176–190 per million pages with open VLM OCR (olmOCR), against about $6,240 with GPT-4o. LLM extraction costs roughly $0.005–$0.15 per paper per pass depending on model tier (see the arithmetic below). The binding constraints are full-text licensing, numeric and table fidelity, and human validation. Evidence-synthesis studies uniformly recommend human verification. Grounded pipelines with verbatim provenance are the main hallucination control.

### Cited Findings
- olmOCR (Ai2, 2025): **< $190 per million pages** (v1) or **$176** (v2), against **> $6,240 per million pages for GPT-4o**. — [arXiv 2502.18443](https://arxiv.org/abs/2502.18443); [Ai2 blog](https://allenai.org/blog/olmocr). On olmOCR-Bench, olmOCR scores **82.4**, against Marker 76.1, MinerU 75.2 and Mistral OCR API 72.0 (third-party review; the cost estimate there of about $108 per million pages is the reviewer's own). — [DEV Community review](https://dev.to/andrew-ooo/olmocr-review-allenais-vlm-beats-mistral-marker-on-pdfs-4cci). Marker is a pipeline of ML components (segmentation, table parsing). Nougat is end-to-end from rasterised pages. GROBID is specialised for scholarly-paper structure. — [arXiv 2502.18443](https://arxiv.org/html/2502.18443v2)
- PDF parsing quality affects LLM extraction accuracy (Claude 2/GPT-4 extraction study). — [PubMed 38895747](https://pubmed.ncbi.nlm.nih.gov/38895747/)
- 2026 API price points (per 1M input/output tokens; secondary aggregators that are partly inconsistent, so verify on vendor pages):
  - DeepSeek V4-Flash: **$0.14 / $0.28** (Aug 2026).
  - Gemini 2.5 Flash-Lite: **$0.10 / $0.40**.
  - Claude Haiku 4.5: **$1 / $5**.
  - GPT-5 mini: **$0.75 / $3** (possibly outdated).
  - GPT-5: **$1.25 / $10**.
  - Claude Sonnet 5: **$3 / $15** after its introductory price.

  — [Spheron 2026 comparison](https://www.spheron.network/blog/llm-api-pricing-comparison-gpt-claude-gemini-deepseek-2026/); [dev.to May 2026 table](https://dev.to/owen_fox/ai-api-pricing-comparison-may-2026-every-major-model-in-one-table-112g); [hashnode](https://hashnode.com/blog/llm-api-pricing)
- Garg & Fetzer used GPT-4o-mini (a low-cost tier) for about 45k papers. — [arXiv PDF](https://arxiv.org/pdf/2501.06873)
- Sakana's end-to-end "paper generation" costs $6–15 per paper, an upper reference point for heavy agentic loops. — [arXiv 2502.14297](https://arxiv.org/abs/2502.14297)
- Faithfulness and provenance:
  - Ungrounded GPT-4o fabricates 78–90% of citations, while retrieval-grounded OpenScholar matches experts. — [UW news](https://www.washington.edu/news/2026/02/04/in-a-study-ai-model-openscholar-synthesizes-scientific-research-and-cites-sources-as-accurately-as-human-experts/)
  - Elicit's "quote match" was only 10% even at 77% value match, so value-level correctness does not imply correct provenance. — [EcoEvoRxiv](https://ecoevorxiv.org/repository/object/9909/download/18365)
  - Kosmos links every conclusion to code and citations as its audit mechanism. — [dig.watch](https://dig.watch/?p=234478)
- Human verification is the consensus recommendation across Kataoka 2025, Bianchi 2025 (Elicit) and Konet 2024. — [Cambridge RSM](https://www.cambridge.org/core/journals/research-synthesis-methods/article/automating-the-data-extraction-process-for-systematic-reviews-using-gpt4o-and-o3/28C54A601B80E2BE6611C8B7B15FEDAF); [Bianchi PDF](https://www.opendata.uni-halle.de/bitstream/1981185920/122207/1/Cochrane%20Evidence%20Synthesis%20and%20Methods%20-%202025%20-%20Bianchi%20-%20Data%20Extractions%20Using%20a%20Large%20Language%20Model%20Elicit%20and%20Human.pdf)
- Human error is non-trivial. In otto-SR's reference standard, human extraction accuracy was **79.7%** and human dual-screening sensitivity **81.7%**. — [medRxiv](https://www.medrxiv.org/content/10.1101/2025.06.13.25329541.full.pdf). RobotReviewer RoB beat *new* human assessors by 1–2%. — [BMC MRM 2022](https://link.springer.com/content/pdf/10.1186/s12874-022-01649-y.pdf)
- Background [not re-verified]: S2ORC provides about 81M paper records, about 8M with parsed full text ([Lo et al. ACL 2020](https://aclanthology.org/2020.acl-main.447/)). Nougat is Meta's academic-PDF OCR model ([arXiv 2308.13418](https://arxiv.org/abs/2308.13418)).

### Inferences
Cost arithmetic. My assumptions: about 30k input tokens per full economics working paper and about 3k output tokens of JSON per extraction pass.
- Flash-Lite tier at $0.10/$0.40: about $0.003 + $0.0012 ≈ **$0.004 per paper-pass**, so about $4k per million papers.
- Haiku-4.5 tier at $1/$5: about $0.03 + $0.015 ≈ **$0.045 per paper-pass**, so about $45k per million papers.
- Sonnet tier at $3/$15: about **$0.135 per paper-pass**, so about $135k per million papers.
- A realistic three-pass pipeline (extract → verify/critique → normalise) costs about 3× these figures. Batch APIs and prompt caching of the system prompt typically lower them.
- Parsing 1M papers × 40 pages at olmOCR rates ≈ 40M pages × $0.00018 ≈ **$7k**.
- For a pilot of 5k papers, the LLM cost is negligible (about $20–$2,000). The real cost is expert annotation: about 200–300 double-coded papers at perhaps 1–2 hours each.

Further inferences:
- Human baselines are imperfect (80% on extraction and screening in otto-SR's comparison). Targets should therefore be set relative to measured human–human agreement on the project's own schema, not 100%.

### Gaps
- I found no published active-learning loop for LLM claim extraction with expert-in-the-loop sample-efficiency numbers, and no inter-annotator agreement benchmark for causal-claim extraction from economics papers.
- I found no direct GROBID-vs-olmOCR-vs-Marker comparison on economics PDFs (equations, regression tables).
- Vendor prices change quickly, and the aggregator figures above conflict in places.

---

## 8. Recommended technical approach for a pilot (and whether to train a special LLM at MVP stage)

### Takeaway
At MVP stage, **do not train or pretrain a special LLM**. Use a frontier or mid-tier general model with a strict JSON schema, verbatim provenance spans, multi-pass self-verification and an ensemble, applied to well-parsed full text. Build a double-annotated gold set from day one. Fine-tune or distil a small open model only once roughly 500–2,000 adjudicated records exist and bulk cost or reproducibility becomes binding. The evidence: BloombergGPT vs GPT-4, Medprompt vs Med-PaLM 2, BrainGPT's +3 points, Galactica, Garg & Fetzer's success with GPT-4o-mini, and Dagdelen's roughly 500-example fine-tunes.

### Cited Findings
Evidence anchors for each pilot design choice:
- **A cheap general model is sufficient for a first economics-wide graph.** — [Garg & Fetzer arXiv 2501.06873](https://arxiv.org/abs/2501.06873)
- **Prompting and ensembling a general model beats domain pretraining.** — [Medprompt](https://arxiv.org/abs/2311.16452v1); [BloombergGPT vs GPT-4](https://aclanthology.org/2023.emnlp-industry.39); [BrainGPT](https://arxiv.org/html/2403.03230v4)
- **Ensembles and task-specific prompts help extraction.** — [arXiv 2507.15152](https://arxiv.org/html/2507.15152v1)
- **Numeric and effect-size fields need extra care or human checks.** — [Kataoka 2025](https://www.cambridge.org/core/journals/research-synthesis-methods/article/automating-the-data-extraction-process-for-systematic-reviews-using-gpt4o-and-o3/28C54A601B80E2BE6611C8B7B15FEDAF); [ADB WP](https://ideas.repec.org/p/ris/adbewp/022484.html)
- **About 500 examples suffice to fine-tune an LLM for structured scientific JSON extraction.** — [Dagdelen et al. 2024](https://www.nature.com/articles/s41467-024-45563-x)
- **Retrieval grounding with citations controls hallucination; a small open model plus a datastore can match frontier synthesis.** — [OpenScholar](https://www.washington.edu/news/2026/02/04/in-a-study-ai-model-openscholar-synthesizes-scientific-research-and-cites-sources-as-accurately-as-human-experts/); [PaperQA2](https://arxiv.org/html/2409.13740v2)
- **Entity de-duplication and clustering is the main KG quality lever.** — [KGGen](https://arxiv.org/abs/2502.09956)
- **Contradiction mining is feasible at about 70% precision.** — [PaperQA2/ContraCrow](https://arxiv.org/html/2409.13740v2)
- **Full GraphRAG indexing is costly; lazy or structured approaches are about 1000× cheaper to index.** — [LazyGraphRAG](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)
- **Cheap open-VLM parsing is about $0.18 per 1,000 pages.** — [olmOCR](https://allenai.org/blog/olmocr)
- **LLM result-priors are informative but biased (inflated effects, false-positive nulls), so keep them separate from evidence.** — [Hewitt et al.](https://www.gsb.stanford.edu/faculty-research/publications/large-language-models-can-predict-results-social-science-experiments); [Cui et al.](https://arxiv.org/pdf/2409.00128); [Chen, Hu & Lu](https://arxiv.org/html/2504.01167v3)

### Inferences
These steps are my synthesis for the report writer.

1. **Scope.** Take one subfield (e.g., labour or development economics) with about 2–5k papers from NBER/CEPR/arXiv/OA sources, where full-text rights are clear. Use a temporal hold-out (e.g., papers after 2023) for prediction and discovery tests.
2. **Parsing.** GROBID for structure and references, plus olmOCR or Marker for body text and tables. Keep page and character offsets so every extracted field can point back to a span.
3. **Schema.** Each claim record holds:
   - cause and effect (as stated, plus normalised),
   - sign and direction, magnitude, unit, SE or CI, N,
   - population, place and time,
   - identification design (RCT, DiD, IV, RDD, event study, structural, descriptive),
   - claim status (the paper's own finding, cited prior finding, or hypothesis/conjecture),
   - hedging or certainty level, quoted,
   - **verbatim evidence quote(s) with offsets**.

   Separate edges cover citation stance (supports, contradicts, uses method) to cited works.
4. **Extraction.** Pass 1 uses a mid-tier model (Haiku/Flash/GPT-5-mini class) at temperature 0 with schema-constrained JSON. Pass 2 uses a stronger model as verifier/critic, which checks each record against its quote and flags unsupported fields. Automatically reject any record whose quote does not string-match the source. Use two-model or self-consistency agreement to route disagreements to humans.
5. **Numbers.** Extract regression tables in a dedicated pass and verify a stratified sample by hand. Do not compute effect sizes from raw figures without a deterministic code step.
6. **Normalisation.** Embed and cluster entity strings (KGGen-style), have an LLM adjudicate merges, and map clusters to JEL codes and Wikidata/STW concepts. Keep both raw and canonical labels.
7. **Evaluation.** 200–300 papers double-annotated by economists with adjudication. Report human–human agreement first, then model precision and recall per field. Set acceptance thresholds relative to human agreement.
8. **Reasoning layer.** Store the graph as a property graph with vector retrieval over claim texts. Add ContraCrow-style contradiction search for "evidence against" and ABC path queries for "missing evidence". Add LLM-predicted effects (Hewitt-style) as a separate, labelled *prior* layer.
9. **When to train.** Once the gold set plus verified records exceed roughly 1–2k, LoRA-fine-tune a 7–32B open model on frontier-verified outputs for cheap, reproducible bulk runs over the full corpus (millions of papers). Pretraining from scratch is not warranted by any evidence found.
10. **Budget (pilot).** LLM API costs of a few hundred to about $2k for 5k papers × 3 passes. Parsing is under $100. The dominant cost is expert annotation, at about 300–600 expert-hours. At full scale (1M papers), API costs are about $10k–400k depending on tier and passes. Distillation to a self-hosted open model is where fine-tuning pays off.

### Gaps
- None of the evidence directly measures the precision and recall of causal-claim extraction on economics papers against economist annotators. That number has to be produced by the pilot itself.
- Cost estimates rest on assumed token counts per paper (about 30k input, 3k output per pass) and on aggregator price lists that should be checked against vendor pages at budgeting time.
