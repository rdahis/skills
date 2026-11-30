# Existing infrastructure for representing scientific knowledge as a structured graph: who has built it, what survived, what is reusable (status as of 2026-11-30)

> Method note for the report writer: research ran on 2026-11-30. The session's network blocked direct page fetches from arxiv.org, cos.io, system.com and causal.claims, so many 2025–2026 facts below come from search-engine extracts of the primary pages, not full-page reads. Items marked **[background, not re-verified this session]** are standard bibliographic facts (mostly DOIs of founding papers) that I am confident of but did not re-open here. Figures that conflicted across sources are flagged as conflicts.

## Q1. Claim-level semantic publishing: nanopublications, micropublications, SWAN, SEPIO, Discourse Graphs, ScholOnto/ClaiMaker, Hypothes.is, CiTO

### Takeaway
Thirty years of claim-level models (ScholOnto 2000 → SWAN 2008 → nanopublications 2010 → micropublications 2014 → SEPIO 2016 → Discourse Graphs 2020s) agree on one basic design. A claim is a small, individually identifiable, attributed assertion, and evidence and support/oppose relations hang off it. The schemas are mature and openly licensed. Adoption by authors has been the bottleneck: most nanopublications ever made were bulk-converted from curated databases, not written by researchers. The surviving projects (Knowledge Pixels/Nanodash, Discourse Graphs, Hypothes.is) are small but active in 2026, and they live by fitting into tools people already use.

### Cited Findings
**Nanopublications (Groth, Mons, Velterop, Kuhn; Knowledge Pixels / Nanodash)**
- Founding paper: Groth P, Gibson A, Velterop J (2010), "The anatomy of a nanopublication," *Information Services & Use* 30(1–2):51–56. It defines a nanopub as a named-graph bundle of an *assertion*, its *provenance*, and *publication info* — [doi:10.3233/ISU-2010-0613](https://doi.org/10.3233/ISU-2010-0613) **[background, not re-verified this session]**
- Decentralized infrastructure: Kuhn et al. (2016), "Decentralized provenance-aware publishing with nanopublications," *PeerJ Computer Science* 2:e78. The server network grew from 5 to 15 instances, anyone can publish, and anyone can run a node — [PeerJ](https://peerj.com/articles/cs-78); [VU research portal](https://research.vu.nl/en/publications/decentralized-provenance-aware-publishing-with-nanopublications/)
- A 2018 description reports the network as "fifteen server instances in nine countries" — [Kuhn, Meroño-Peñuela et al., arXiv 1809.06532](https://ar5iv.labs.arxiv.org/html/1809.06532)
- Scale: a 2019 workshop paper reports **>10 million nanopublications** on the network, "mostly from life sciences datasets such as DisGeNET, neXtProt, and WikiPathways." These are bulk conversions of curated databases, not author-written claims — [Workshop on Research Objects 2019, Zenodo](https://zenodo.org/records/3268904/files/Workshop_on_Research_Objects_2019__RO2019.pdf)
- Status 2026: Knowledge Pixels (the company led by Tobias Kuhn) was active through spring 2026. It released a Nanodash demo (Feb 2026) and the nanopub-js and nanopub-elements libraries, was a Startup Pitch finalist at the Knowledge Graph Conference, and held "Nano Session #31" (May 5, 2026) on the Registry, Query and Nanodash components — [Knowledge Pixels April 2026 updates](https://groups.google.com/g/knowledgepixels/c/41ankkSSh1o); [nanopub-users April 2026](https://groups.google.com/g/nanopub-users/c/5QmgE-OU6C4); [Nano Session #31](https://groups.google.com/g/nanopub-users/c/1-DTRihhEZo)
- Kuhn released the "Knowledge Space" vision document v1.0 on 2026-04-27. In it, nanopublications implement the "knowledge records" — [nanopub-users, Knowledge Space 1.0](https://groups.google.com/g/nanopub-users/c/Xr63lRycvYg)
- Commercial model: Knowledge Pixels describes nanopubs as "small snippets of a knowledge graph, such as scientific findings, study designs, or opinions, each a publication in its own right with full attribution." It sells Nanodash to publishers as "lightweight Software-as-a-Service" — [knowledgepixels.com](https://knowledgepixels.com/); [for publishers](https://knowledgepixels.com/for-publishers.html)
- 2025 activity: a full-day tutorial at ESWC 2025, a feature at SEMANTiCS 2025, and a 6-month German project on nanopubs for FAIR Digital Objects — [nanopub-users, ESWC 2025 tutorial](https://groups.google.com/g/nanopub-users/c/CRoHIGxIy2s)

**Micropublications (Clark, Ciccarese, Goble 2014)**
- Clark T, Ciccarese PN, Goble CA, "Micropublications: a semantic model for claims, evidence, arguments and annotations in biomedical communications," *J Biomed Semantics* 5:28 (published 4 July 2014) — [doi:10.1186/2041-1480-5-28](https://dx.doi.org/10.1186/2041-1480-5-28); [PMC4530550](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4530550/)
- Data model: the *minimal* micropublication is "a statement with its attribution." The *maximal* one is a statement with "its complete supporting argument, consisting of all relevant evidence, interpretations, discussion and challenges brought forward in support of or opposition to it." It can be serialized in RDF as stand-off metadata, with an OWL 2 vocabulary at purl.org/mp. It is grounded in argumentation theory and activity theory, and it explicitly "complements" nanopublications. The authors argue statement-based models lack "a complete representation of scientific argument including empirical evidence and methods" — [arXiv 1305.3506](https://arxiv.org/pdf/1305.3506); [FORCE11 summary](https://force11.org/post/micropublications-a-semantic-model-for-claims-evidence-arguments-and-annotations-in-biomedical-communications/)

**SWAN (Semantic Web Applications in Neuromedicine)**
- Ciccarese P, Wu E, Wong G, et al. (2008), "The SWAN biomedical discourse ontology," *J Biomed Inform* 41(5):739–751. A hypothesis/claim/evidence discourse model built with the Alzheimer Research Forum (Alzforum). It was the direct ancestor of micropublications — [doi:10.1016/j.jbi.2008.04.010](https://doi.org/10.1016/j.jbi.2008.04.010) **[background, not re-verified this session]**. I found no evidence of active use in 2026.

**SEPIO (Scientific Evidence and Provenance Information Ontology)**
- An OWL ontology for the evidence and provenance behind scientific claims. It was first built for the Monarch Initiative's genotype–phenotype associations and later generalized into a domain-independent core. It has a core ontology, an information model and "profiles," for example a ClinGen–ACMG profile for clinical variant pathogenicity. Latest BioPortal release 2023-06-13: about 125 classes and 210 object properties. License CC BY 3.0. Main paper ICBO 2016 (CEUR Vol-1747) — [OBO Foundry](https://obofoundry.org/ontology/sepio); [GitHub monarch-initiative/SEPIO-ontology](https://WWW.GITHUB.COM/monarch-initiative/SEPIO-ontology); [BioPortal](https://bioportal.bioontology.org/ontologies/SEPIO); [ICBO 2016 reference](https://icbo2016.cgrb.oregonstate.edu/bibcite/reference/74)

**Discourse Graphs (Joel Chan, University of Maryland, et al.)**
- Data model: typed "discourse nodes" (Question, Claim, Evidence, Source) linked by default relations **supports, opposes, informs, derivedFrom** — [GitHub DiscourseGraphs/discourse-graph](https://github.com/DiscourseGraphs/discourse-graph); [DeepWiki summary](https://deepwiki.com/DiscourseGraphs/discourse-graph)
- It began as a Roam Research extension (Chan and David Vargas) used to "track claims and their evidence across papers" — [Logseq forum](https://discuss.logseq.com/t/discourse-graph/2645/7); [Roam Discourse Graph extension](https://synthesis.jon-e.net/Roam_Discourse_Graph_extension)
- Status 2026: the Obsidian plugin went public in the Obsidian community plugin browser (July 2026 newsletter) and works on Obsidian mobile (October 2026). A new Roam version was still in testing as of June 2026. A monthly newsletter is active through October 2026 — [DG News July 2026](https://buttondown.com/DiscourseGraphs/archive/dg-news-july-2026/); [DG News Oct 2026](https://buttondown.com/DiscourseGraphs/archive/dg-news-october-2026/); [DG News June 2026](https://buttondown.com/DiscourseGraphs/archive/dg-news-june-2026/)
- Vision paper: "Steps Towards an Infrastructure for Scholarly Synthesis" (2024) — [arXiv 2407.20666](https://arxiv.org/html/2407.20666v1)

**ScholOnto / ClaiMaker (Buckingham Shum, Open University KMi)**
- Buckingham Shum S, Motta E, Domingue J (2000), "ScholOnto: an ontology-based digital library server for research documents and discourse," *Int J Digital Libraries* 3:237–248. Authors were to make typed rhetorical links between claims, such as "supports/challenges/uses/is-evidence-for" — [doi:10.1007/s007990000034](https://doi.org/10.1007/s007990000034) **[background, not re-verified this session]**
- ClaiMaker / ClaimFinder user evaluation: Uren V, Buckingham Shum S, Bachler M, Li G (2006), "Sensemaking tools for understanding research literatures," *IJHCS* 64(5):420–445 — [doi:10.1016/j.ijhcs.2005.09.004](https://doi.org/10.1016/j.ijhcs.2005.09.004) **[background, not re-verified this session]**. The project is dormant. It is a historical precedent for author-made claim links, which saw little uptake.

**Hypothes.is (open web annotation)**
- More than 95 million annotations, over 3 million annotators and 300+ institutions (undated "About" page; an earlier blog post marked 80M) — [About Hypothesis](https://web.hypothes.is/about-us/); [80M blog post](https://web.hypothes.is/blog/what-we-learned-from-80-million-annotations-and-why-it-matters/)
- Governance: began as a nonprofit. In August 2022 it formed a public-benefit company, Annotation Unlimited PBC ("Anno"), with a $14M seed, because grants and donations alone were limiting — [Wikipedia: Hypothes.is](https://en.wikipedia.org/wiki/Hypothes.is); [Harvard TagTeam feed, "Say Hello to Anno"](https://tagteam.harvard.edu/hub_feeds/4457/feed_items/4785948)
- Still shipping in 2026 (an April 2026 feature release is in the changelog) — [changelog](https://web.hypothes.is/help/hypothesis-web-app-change-log/)

**CiTO (Citation Typing Ontology)**
- Peroni S, Shotton D (2012), "FaBiO and CiTO: ontologies for describing bibliographic resources and citations," *J Web Semantics* 17:33–43. CiTO defines about 90 citation-intent properties (e.g., cito:supports, cito:disputes, cito:usesMethodIn) — [doi:10.1016/j.websem.2012.08.001](https://doi.org/10.1016/j.websem.2012.08.001) **[background, not re-verified this session]**

### Inferences
- The *schema* problem is largely solved. Nanopub (assertion + provenance + pubinfo), micropub (claim + support/challenge graph + attribution) and Discourse Graphs (Question/Claim/Evidence/Source + supports/opposes/informs) are compatible and can be mapped onto each other. A new project should reuse one of them rather than invent its own.
- The 10M+ nanopubs came from converting existing curated databases, not from authors. This is the clearest evidence that semantic-publishing infrastructure grows when it ingests existing structured data, not when it waits for researchers to write formal claims.
- Hypothes.is shows that very low-friction, unstructured claim attachment (annotations on a PDF or web page) can reach tens of millions of contributions. Structured claim entry (ScholOnto, SWAN) never did. A pipeline of "LLM-proposed structure + human light-touch correction via annotation" sits between the two.

### Gaps
- No current (2026) total count of nanopublications was found. The live monitor/registry was not reachable in this session.
- Knowledge Pixels' founding date, funding and customer list were not found.
- I found no 2025–2026 evidence of micropublication or SWAN deployments. They appear dormant, but no explicit shutdown notice exists.
- How many Discourse Graph users there are, and whether any shared, public discourse graph exists beyond personal or lab notebooks, is not documented.

---

## Q2. Scholarly knowledge graphs: ORKG, OpenAlex, Semantic Scholar/S2ORC/S2AG, Microsoft Academic Graph, Wikidata/WikiCite/Scholia, Dimensions, Crossref, OpenCitations

### Takeaway
The *bibliographic* layer is solved, open and huge: works, authors, venues, citations, topics, mostly CC0 or ODC-BY. Crossref holds 180M records, OpenCitations 2.5B+ citations, S2AG 2.4B citation edges, and OpenAlex replaces MAG. The only large *content-level* scholarly KG, ORKG, is small: about 29k papers in 2024. It depends on manual curation and is turning to LLMs (ORKG ASK). Two events show how fragile even well-funded infrastructure is. Microsoft shut MAG down in 2021 for corporate reasons. In 2025 Wikidata had to split scholarly articles into a separate query graph because they swamped the main service.

### Cited Findings
**ORKG (Open Research Knowledge Graph, TIB Hannover / L3S)**
- Founding description: Jaradeh et al. (2019), "Open Research Knowledge Graph: Next Generation Infrastructure for Semantic Scholarly Knowledge" (K-CAP 2019) — [arXiv 1901.10816](https://arxiv.org/pdf/1901.10816)
- Data model: papers have "contributions," each linked to a research problem and described by properties (method, dataset, result). Structured "Comparisons" aggregate contributions on a common research problem into tables. Comparisons can receive DOIs. Templates constrain properties per domain, and there are leaderboards and visualizations — [TIB Labs ORKG](https://labs.tib.eu/orkg); [CEUR Vol-4322 paper 9 (2026)](https://ceur-ws.org/Vol-4322/paper_9.pdf)
- Scale, 2023: ">10,000 research papers … >5,000 research problems … >1,000 comparisons, 224 templates, 2,216 benchmarks" — [arXiv 2308.12981](https://arxiv.org/pdf/2308.12981)
- Scale, snapshot of 30 Apr 2024: **29,379 papers, 1,407,164 triples**, 432,323 resources, 768,212 literals — [KG-EmpiRE, arXiv 2405.08351](https://arxiv.org/pdf/2405.08351)
- Quality remains an open issue. A DMKG 2026 workshop paper (published 2026-11-09) proposes a "Comparison score" with modeling guidelines and metrics for ORKG comparisons — [CEUR Vol-4322 paper 9](https://ceur-ws.org/Vol-4322/paper_9.pdf)
- LLM turn: **ORKG ASK** is a neuro-symbolic RAG search over about 76–80M open-access publications (Nomic embeddings, Qdrant, Mistral 7B at launch), MIT-licensed code, live at ask.orkg.org — [arXiv 2412.04977](https://arxiv.org/pdf/2412.04977); [arXiv 2512.16425](https://arxiv.org/pdf/2512.16425); [Auer announcement, public-lod 2024](https://lists.w3.org/Archives/Public/public-lod/2024Jun/0004.html)
- Example of a domain-specific "living review" built on ORKG: KG-EmpiRE, a community-maintained KG on empirical research in requirements engineering — [arXiv 2405.08351](https://arxiv.org/pdf/2405.08351)

**Microsoft Academic Graph (MAG), shut down 2021**
- Microsoft retired the whole Microsoft Academic service (MAG, API, website) on **31 Dec 2021**. Its stated reason was a shift of focus to "applying these AI technologies in Microsoft 365" — [Microsoft Research blog](https://www.microsoft.com/en-us/research/?p=743605); [CASRAI dictionary](https://www.casrai.org/dictionary/term/microsoft-academic-graph)
- Nature Index described the announcement as sudden, and bibliometricians reacted "with dismay" — [Nature Index](https://www.nature.com/nature-index/news-blog/microsoft-academic-graph-discontinued-whats-next)
- MAG's machine-curated design ("when experts are not enough") is described in Wang K et al. (2020), *Quantitative Science Studies* 1(1):396–413 — [doi:10.1162/qss_a_00021](https://doi.org/10.1162/qss_a_00021) **[background, not re-verified this session]**

**OpenAlex (OurResearch, nonprofit)**
- Launched January 2022 as MAG's successor, seeded with MAG's final dump (without patents), and has since diverged. The Lens also claims succession — [Wikipedia: OpenAlex](https://en.wikipedia.org/wiki/OpenAlex); [CASRAI](https://www.casrai.org/dictionary/term/microsoft-academic-graph)
- Founding paper: Priem J, Piwowar H, Orr R (2022), "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts" — [arXiv 2205.01833](https://arxiv.org/abs/2205.01833) **[background, not re-verified this session]**
- **Business-model change, Feb 2026:** an API key is now required for all production use, with usage-based billing. Each free key gets $1/day of free usage. Singleton lookups are free, list queries cost $0.0001 and search queries $0.001 per call. Sources conflict on the no-key allowance ($0.01/day vs $0.10/day) — [OpenAlex developer docs: authentication](https://developers.openalex.org/api-reference/authentication); [OpenAlex blog: New Features and Usage-Based Pricing](https://blog.openalex.org/?p=3953); [help.openalex.org quick reference](https://help.openalex.org/api/llm-quick-reference.md)

**Semantic Scholar (Ai2): S2AG, S2ORC, features**
- S2AG is "a disambiguated bibliographic knowledge graph" distributed through APIs and bulk datasets. Its 2023 size was 200M+ papers, 80M+ authors and 2.4B+ citation edges. A revised paper (Apr 2025) gives 650M paper–author edges — [Kinney et al., "The Semantic Scholar Open Data Platform," arXiv 2301.10140](https://arxiv.org/html/2301.10140v2)
- The datasets API's latest release in this search was **2026-05-21**. Its citations dataset has about 2.4B records and its abstracts dataset about 75M records. A third-party summary claims 225M papers and 2.8B citation edges, which conflicts with this — [S2 datasets API](https://api.semanticscholar.org/datasets/v1/release/latest); [alphaXiv overview](https://alphaxiv.org/overview/2301.10140v2)
- S2ORC full-text corpus: Lo K et al. (2020), "S2ORC: The Semantic Scholar Open Research Corpus," ACL 2020 — [doi:10.18653/v1/2020.acl-main.447](https://doi.org/10.18653/v1/2020.acl-main.447) **[background, not re-verified this session]**

**Wikidata / WikiCite / Scholia**
- Scholarly articles (WikiCite) make up **over 50% of Wikidata's triples** but only about 2% of queries. To keep the Wikidata Query Service from crashing, they were split into a separate endpoint (query-scholarly.wikidata.org), **live May 9, 2025**. Queries that mix scholarly and general data now need SPARQL federation — [Meta-Wiki: WikiCite/WDQS graph split](https://meta.wikimedia.org/wiki/WikiCite/WDQS_graph_split); [Wikidata Oct 2023 scaling update](https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/WDQS_backend_update/October_2023_scaling_update); [Lubiana, Rasberry, Mietchen, SEMANTiCS 2025](https://dblp.dagstuhl.de/rec/conf/i-semantics/LubianaRM25.html)
- Scholia (scholarly profiles built on Wikidata) was among the affected tools. One commentator said it serves this content about 100,000 times/day — [Wikipedia Signpost Op-Ed 2024-05-16](https://EN.wikipedia.com/wiki/Wikipedia:Wikipedia_Signpost/2024-05-16/Op-Ed)

**Crossref**
- As of 14 Mar 2026 Crossref held **180,034,490 metadata records**. The 2026 Public Data File (JSON Lines, 208 GB, via Academic Torrents or AWS) adds 12.7M records (+7.6%) over 2025 — [Crossref blog: 2026 public data file](https://crossref.org/blog/2026-public-data-file-now-available/); [Crossref Public Data File](https://crossref.org/services/metadata-retrieval/public-data-file/)

**OpenCitations**
- Latest OpenCitations Index dump: **July 2026 (released 2026-07-28), 2.5B+ citations**. It adds Crossref Feb-2026 and JaLC Aug-2025 data plus two new sources, OUTCITE and Matilda. Meta dump v13.1.0 released 2026-06-27 — [OpenCitations downloads](https://download.opencitations.net/); [Zenodo Meta v13.1.0](https://zenodo.org/records/15625650)
- July 2025 figure: >2.2B citations from five sources — [OpenAIRE guide](https://www.openaire.eu/opencitations-guide)
- Infrastructure description: Peroni S, Shotton D (2020), "OpenCitations, an infrastructure organization for open scholarship," *QSS* 1(1):428–444 — [doi:10.1162/qss_a_00023](https://doi.org/10.1162/qss_a_00023) **[background, not re-verified this session]**

**Dimensions (Digital Science)**
- Commercial linked database of publications, grants, patents, clinical trials and policy documents. Described in Hook DW, Porter SJ, Herzog C (2018), *Frontiers in Research Metrics and Analytics* 3:23 — [doi:10.3389/frma.2018.00023](https://doi.org/10.3389/frma.2018.00023) **[background, not re-verified this session]**

### Inferences
- For a claims graph, the bibliographic backbone (paper IDs, authors, venues, citation edges, concepts) can be taken off the shelf from OpenAlex + Crossref + OpenCitations + S2AG. Claim nodes should key on DOI / OpenAlex Work ID / S2 Corpus ID so they join this layer.
- ORKG is the closest existing "structured contributions" KG, and it is the cautionary tale: after about 7 years of public funding it holds about 29k papers (≈1.4M triples). Manual, template-driven curation does not scale to "all of science." ORKG itself moved to LLM-based RAG search (ASK), which retrieves text rather than building structured claims.
- MAG shows that infrastructure owned by a company outside the research community can disappear at a year's notice. OpenAlex's 2026 move to mandatory keys and metered pricing shows that "open" infrastructure also needs a revenue model. A new project should plan bulk-dump mirroring, not dependence on an API.
- The Wikidata split is a real scale warning. Even 40-odd million article stubs (mainly bibliographic triples) were enough to threaten a general-purpose triple store. Claim-level triples with provenance would be orders of magnitude larger. A purpose-built store (columnar / property graph / Parquet dumps) is safer than piggy-backing on Wikidata.

### Gaps
- No live 2026 ORKG statistics were retrieved. Whether ORKG has any economics or social-science templates or comparisons was not found. ORKG's data license was not verified.
- OpenAlex's current work count and the license wording after the pricing change were not retrieved. The CC0 status of bulk snapshots was not re-verified.
- I could not retrieve Dimensions' current scale or access terms.
- Exact Wikidata counts (number of scholarly items in 2026) were not retrieved.

---

## Q3. Citation-stance and claim-search products: scite, Consensus, Elicit, Undermind, OpenScholar, ORKG ASK, Semantic Scholar features, FutureHouse/Edison

### Takeaway
The commercial winners of 2020–2026 did not build a curated claim graph. They built (a) citation-statement classification at scale (scite: 1.6B+ statements classified supporting/contrasting/mentioning) and (b) LLM retrieval-and-synthesis over 45–220M papers (Consensus, Elicit, Undermind, OpenScholar, Edison/Kosmos). These products prove there is demand and that extraction at scale is workable. Their outputs are mostly ephemeral answers or closed indices, not an open, persistent claim graph. Independent tests show that LLM extraction is "partly correct" and needs human checking.

### Cited Findings
**scite.ai (now part of Research Solutions)**
- Founding paper: Nicholson JM et al. (2021), "scite: A smart citation index that displays the context of citations and classifies their intent using deep learning," *QSS* 2(3):882–898 — [doi:10.1162/qss_a_00146](https://doi.org/10.1162/qss_a_00146) **[background, not re-verified this session]**
- Acquisition: Research Solutions (NASDAQ: RSSS) announced it on 27 Nov 2023 and closed it on 1 Dec 2023. Reported values conflict: a $14.8M agreement figure vs about $20.9M net at closing. scite brought about $3.6M of annualized software subscription revenue, and the brand was retained — [Research Solutions press release](https://researchsolutions.investorroom.com/2023-11-27-Research-Solutions-Announces-Acquisition-of-scite); [MarketScreener (agreement)](https://ca.marketscreener.com/quote/stock/RESEARCH-SOLUTIONS-INC-15295099/news/Research-Solutions-Inc-entered-into-an-agreement-to-acquire-Scite-Inc-for-14-8-million-45446884/); [MarketScreener (completion)](https://in.marketscreener.com/quote/stock/RESEARCH-SOLUTIONS-INC-15295099/news/Research-Solutions-Inc-completed-the-acquisition-of-Scite-Inc-for-20-9-million-45517866/); [SEC EX-99.1](https://www.sec.gov/Archives/edgar/data/1386301/000110465923121108/tm2331467d1_ex99-1.htm)
- 2026 status: active. It reports 1.6B+ citation statements classified as supporting / contrasting / mentioning, ~317M indexed articles, partnerships with 30–44+ publishers (figures vary across its own pages) and ~2M users. Products: Scite Assistant (RAG), Search, Collections with alerts on new supporting/contrasting citations and retractions, Reference Check, an API, and an MCP server for LLM agents — [scite llms.txt](https://scite.ai/llms.txt); [scite features](https://scite.ai/features)
- Data model: the unit is a *citation statement*, meaning the citing sentence and its context, with a three-way stance label and links to citing and cited DOIs. Access requires a subscription, so the index is not openly licensed — [scite features](https://scite.ai/features)

**Consensus**
- $11.5M Series A (Aug 2024), then a $30M round announced on its own blog ("AI OS for Researchers"; a third-party site dates it May 2026). It indexes 200–220M papers. It covers academic literature only — [Bloomberg/BNN](https://bnnbloomberg.ca/business/technology/2024/08/14/consensus-nabs-11-million-to-build-ai-search-engine-for-academics); [Consensus blog](https://consensus.app/home/blog/30m-in-new-funding-to-reach-the-next-10m-researchers/); [Aaron Tay 2025 deep dive](https://aarontay.substack.com/p/a-2025-deep-dive-of-consensus-promises)

**Elicit**
- Offers a guided systematic-review workflow with data extraction — [Elicit help center](https://support.elicit.com/en/articles/4267649)
- Independent evaluation (Cochrane Evidence Synthesis and Methods, 2025): on RCTs, Elicit extracted data "partly correct," and variables such as "intervention effect" need a human — [PMC12462964](https://pmc.ncbi.nlm.nih.gov/articles/PMC12462964)
- Reproducibility preprint across 7 reviews: repeated extractions agreed on 90% of values, but supporting quotes agreed only 46% of the time and reasoning 30%. Elicit is best used "as a secondary reviewer" — [EcoEvoRxiv 9909](https://ecoevorxiv.org/repository/view/9909/)
- Funding figures conflict across aggregators ($9M seed; totals of $22M or $31M). I found no primary 2025–2026 funding announcement — [CB Insights](https://www.cbinsights.com/company/elicit-2)

**Undermind**
- YC S24. Positioned as exhaustive literature search ("make sure you have not missed a paper"); Pro plan about $16–20/month. No disclosed funding found — [comparison: Elicit vs Consensus vs Undermind](https://wetheflywheel.com/en/comparisons/elicit-vs-consensus-vs-undermind/)

**OpenScholar (Ai2 / University of Washington)**
- Asai A et al., "Synthesizing scientific literature with retrieval-augmented language models," *Nature* (published 4 Feb 2026), doi:10.1038/s41586-025-10072-4. It does RAG over **45M open-access papers** with an 8B model. GPT-4o fabricated 78–90% of citations in their tests, while OpenScholar's citation accuracy approached that of human experts. Scientists preferred its answers to human-written ones 51% of the time. Code, data and weights are open (Hugging Face, GitHub). Successor: DR Tulu — [Ai2 blog](https://allenai.org/blog/openscholar-nature); [UW News](https://www.washington.edu/news/2026/02/04/in-a-study-ai-model-openscholar-synthesizes-scientific-research-and-cites-sources-as-accurately-as-human-experts/); [CMU News](https://cs.cmu.edu/news/2026/open-scholar)

**FutureHouse / Edison Scientific**
- FutureHouse (nonprofit) spun out Edison Scientific (for-profit) in late 2025, and Edison now runs the FutureHouse platform. Edison raised $70M in Dec 2025 — [FutureHouse: Announcing Edison Scientific](https://www.futurehouse.org/news/announcing-edison-scientific); [SiliconANGLE 2025-12-18](https://siliconangle.com/2025/12/18/edison-scientific-raises-70m-build-autonomous-ai-scientists-research)
- Kosmos ("AI scientist") reads thousands of papers per run and links every conclusion to code and citations. The company says 79.4% of its claims were validated by PhD experts. Independent observers are skeptical — [Edison: Announcing Kosmos](https://edisonscientific.com/articles/announcing-kosmos); [arXiv 2511.02824](https://arxiv.org/html/2511.02824v2)

**ORKG ASK:** see Q2.

### Inferences
- scite is the only large-scale, persistent, claim-adjacent graph that runs commercially. Its unit, a citation statement with a stance label, is cheap to produce automatically and useful to users. That makes it a strong design precedent for "evidence for/against" edges. Its closed license is the obvious gap a public-good project could fill, for example by building stance edges on OpenCitations + open full text.
- The 2024–2026 market has settled on "answer engines" (RAG). These regenerate synthesis per query instead of accumulating a reusable graph. A persistent, open, versioned claim graph complements them, and they are its natural *consumers* through API or MCP.
- Independent Elicit evaluations (partly correct; 90% value agreement but 30–46% agreement on reasoning and quotes) are a realistic accuracy prior for any LLM claim-extraction pipeline. Plan for human verification sampling.

### Gaps
- scite's post-acquisition revenue and user trends (2024–2026), and whether its stance-classifier accuracy has been independently re-evaluated, were not found.
- Primary sources for Elicit's and Undermind's 2025–2026 funding were not found.
- I did not systematically search for Semantic Scholar's 2025–2026 features (TLDR, Semantic Reader, Asta agents).

---

## Q4. Causal / world-model knowledge graphs: System, Causaly, SemMedDB, Hetionet/SPOKE, INDRA, DARPA (Big Mechanism, ASKE, ASKEM, World Modelers, SCORE), CORD-19 KGs

### Takeaway
Biomedicine is the only field where large causal/mechanistic literature graphs have been built and used: SemMedDB (~130M predications), INDRA/CoGEx (54M nodes / 325M edges), SPOKE (27M nodes / 53M edges), and Causaly's commercial Bio Graph. All of them use the same pattern: subject–relation–object triples normalized to a controlled ontology (UMLS, HGNC, MeSH) and tied to a source sentence. Even so, the flagship public resource, NLM's SemMedDB, issued its *final* release in 2024. DARPA's programs (Big Mechanism → ASKE → ASKEM; World Modelers; SCORE) produced reusable open-source tools and benchmark datasets rather than lasting public graphs. SCORE's 2026 Nature results show that machine-predicted claim credibility is still weaker than human judgment. System (Adam Bly) is the only general "graph of statistical relationships" company. It is still operating, but it has narrowed to health and life sciences.

### Cited Findings
**System (system.com, Adam Bly; Public Benefit Corporation)**
- System Pro (launched May 2023) uses AI "to extract statistical results from all original studies on PubMed." Its graph has nodes (variables/concepts) and edges that "indicate a statistical relationship between two nodes in a specific context." Users can filter statistical associations and mechanistic relations (activation, inhibition). Statistical relationships about the same variables are clustered and then synthesized with LLMs, with citations. Non-significant findings are included — [System Pro product page](https://about.system.com/product/system-pro); [System blog, "Reinventing search for research," 4 May 2023](https://system.com/blog/reinventing-search-for-research); [System Pro docs: Maps](https://docs.system.com/system-pro-documentation/using-system-pro/maps)
- System published its own risk disclosures: LLM synthesis "may misinterpret or exclude some of the underlying evidence," and PubMed coverage is incomplete — [System Pro v1.0 release risks](https://about.system.com/blog/release-risks-may-2023)
- It added Retraction Watch data to System Pro (2023 LinkedIn post) — [System Inc. LinkedIn](https://www.linkedin.com/posts/systeminc_system-introducing-retraction-watch-in-system-activity-7116102069865848832-xPC0)
- Status 2026: Bly is still CEO. The company blog has a 26 Jun 2026 post on "System Health" differential diagnosis, and the team attended AMIA 2026. This suggests a pivot toward clinical/health products. I found no 2026 independent coverage — [System blog](https://www.system.com/blog); [Crunchbase](https://www.crunchbase.com/organization/system)

**Causaly (London)**
- $60M Series B (2023) led by ICONIQ Growth, total about $93M — [Index Ventures](https://indexventures.com/perspectives/causaly-raises-60m-to-catalyze-ai-powered-biomedical-research)
- The "Bio Graph" covers drugs, targets, diseases and pathways. Size claims conflict: "70 million directional relationships" vs "500 million facts" — [R&D World](https://www.rdworldonline.com/?p=82016); [Causaly llms.txt](https://www.causaly.com/llms.txt)
- 2026 (secondary sources, unverified): a Microsoft collaboration on agentic AI (June 2026), Copilot/Teams integration (Sept 2026), a Sage full-text deal covering 400+ journals (July 2026), and a Syneos Health partnership (Aug 2026). The product is proprietary and enterprise-licensed — [CB Insights](https://www.cbinsights.com/company/causaly)

**SemMedDB / SemRep (US National Library of Medicine)**
- Kilicoglu H et al. (2012), "SemMedDB: a PubMed-scale repository of biomedical semantic predications," *Bioinformatics* 28(23):3158–3160. It holds subject–predicate–object predications over UMLS concepts, extracted by the SemRep rule-based NLP system, each tied to its PubMed sentence — [doi:10.1093/bioinformatics/bts591](https://doi.org/10.1093/bioinformatics/bts591) **[background, not re-verified this session]**
- **Final release:** semmedVER43_R (MEDLINE 2022 baseline plus updates to 8 May 2024), about **130M predications**, labeled "final update." Earlier versions were deleted, and NLM's tools "will no longer be maintained as of December 31, 2024" — [NLM SemMedDB download page](https://lhncbc.nlm.nih.gov/ii/tools/SemRep_SemMedDB_SKR/SemMedDB_download.html)

**Hetionet / SPOKE (Baranzini lab, UCSF)**
- Hetionet v1.0 has 47,031 nodes (11 types) and 2,250,197 relationships (24 types), integrated from public databases. Himmelstein DS et al. (2017), *eLife* 6:e26726 (Project Rephetio, drug repurposing) — [GitHub hetio/hetionet](https://WWW.GITHUB.COM/hetio/hetionet); [doi:10.7554/eLife.26726](https://doi.org/10.7554/eLife.26726)
- SPOKE: 27M nodes (21 types), 53M edges (55 types) from 41 databases. Per-source licenses are tracked — [Bioinformatics 2023, btad080](https://academic.oup.com/bioinformatics/article/39/2/btad080/7033465); [SPOKE source licenses](https://spoke.rbvi.ucsf.edu/docs/licenses.html)

**INDRA / INDRA CoGEx (Harvard Medical School → Gyori lab, Northeastern)**
- INDRA (from DARPA Big Mechanism) assembles mechanistic *Statements* (e.g., Activation, Phosphorylation) from many text-mining "readers" and databases, with Evidence objects and belief scores. Gyori BM et al. (2017), *Mol Syst Biol* 13:954 — [doi:10.15252/msb.20177651](https://doi.org/10.15252/msb.20177651) **[background, not re-verified this session]**; [INDRA docs](https://indra.readthedocs.io/)
- CoGEx integrates INDRA causal mechanisms with non-causal context (ontology, properties, data): **54M nodes, 325M edges** (2022 figures). Repo last pushed 2025-04-24; docs v1.0.0 (2025) — [INDRA CoGEx docs](https://indra-cogex.readthedocs.io/); [Gyori, KGC 2022 HCLS presentation](https://healthcare-life-sciences.github.io/2022/presentations/Benjamin-2022-05-02_kgc_hcls.pdf); [GitHub gyorilab/indra_cogex](https://redirect.github.com/gyorilab/indra_cogex)

**DARPA programs**
- *Big Mechanism* (from 2014): machines read cancer-biology papers and assemble causal models. Cohen PR (2015), "DARPA's Big Mechanism program," *Physical Biology* 12(4):045008 — [doi:10.1088/1478-3975/12/4/045008](https://doi.org/10.1088/1478-3975/12/4/045008) **[background, not re-verified this session]**
- *ASKE* (Automating Scientific Knowledge Extraction): DARPA claimed its integrated environment showed "a 50x speedup" in extending an epidemiology model compared with manual work — [DARPA 2021 announcement](https://www.darpa.mil/news/2021/leveraging-ai-accelerate-models); [ASKE program page](https://www.darpa.mil/research/programs/automating-scientific-knowledge-extraction)
- *ASKEM* (Automating Scientific Knowledge Extraction and Modeling): teams selected Sept 2022 for a 42-month, two-phase program. It covers extracting models from papers and code, composing and comparing models, and a modeling workbench, with epidemiology and space-weather use cases — [DARPA ASKEM page](https://www.darpa.mil/research/programs/automating-scientific-knowledge-extraction-modeling); [DARPA news 2022](https://www.darpa.mil/news/2022/models-simulations); [darpa-askem.github.io](https://darpa-askem.github.io)
- *World Modelers*: combined qualitative causal analysis with quantitative models, with food insecurity as the first use case. DARPA lists it as "now complete" — [DARPA World Modelers](https://www.darpa.mil/research/programs/world-modelers)
- *SCORE* (Systematizing Confidence in Open Research and Evidence): results published in *Nature* on **1 Apr 2026** by a collaboration of 865 researchers. Across 164 papers, about half replicated, and replication effect sizes were about half of the originals. Thirteen success metrics gave 28.6%–74.8% (median 49.3%). Human forecasters did reasonably well, while machine forecasts gave "weaker evidence" of accuracy than earlier studies had suggested. Primary paper: "Investigating the replicability of the social and behavioural sciences," doi:10.1038/s41586-025-10078-y — [COS news release](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility); [EurekAlert](https://www.eurekalert.org/news-releases/1121267); [DARPA SCORE](https://www.darpa.mil/research/programs/systematizing-confidence-in-open-research-and-evidence); [cos.io/score](https://cos.io/score)

**CORD-19 and COVID-19 KGs**
- CORD-19 (Ai2 with partners, 2020) was the open COVID-19 literature corpus that most COVID knowledge graphs were built on. Wang LL et al. (2020), "CORD-19: The COVID-19 Open Research Dataset" — [arXiv 2004.10706](https://arxiv.org/abs/2004.10706) **[background, not re-verified this session]**

### Inferences
- The biomedical pattern is the template to copy. (1) Normalize entities to a controlled vocabulary. (2) Store *every* extraction as an evidence-bearing statement with a sentence/DOI pointer. (3) Aggregate many statements into a belief score per relation (INDRA). (4) Keep "causal" relations separate from contextual or ontological ones (CoGEx). For economics the equivalents of UMLS/HGNC are missing: concept normalization (JEL plus a variable/construct vocabulary) is the hard part.
- SemMedDB's end in 2024, after more than a decade, shows that even government-funded extraction resources die when the extraction stack (rule-based SemRep) ages and the funder's priorities change. Open dumps keep the data usable; the pipeline does not survive.
- DARPA's pattern: programs run 3–4 years, produce open tools, papers and benchmarks, then end ("program now complete"). A new project should treat DARPA-funded code (INDRA, ASKEM tools) as a parts bin, not as live infrastructure.
- SCORE is directly relevant to the "evidence for/against" and "confidence" layer: large-scale human-coded replication outcomes now exist for social and behavioural science claims, and machine confidence scores are not yet reliable enough to stand alone.

### Gaps
- I found no independent 2025–2026 evaluation or coverage of System's graph size, accuracy or user base. Whether System Pro is still offered as a public product in late 2026 is unconfirmed.
- ASKEM's actual close-out date and final outputs were not found. By schedule it would end around 2026.
- The size and availability of SCORE's claim-extraction database (number of claims coded per paper) was not retrieved in this session.
- I did not separately verify individual COVID-19 KGs (e.g., COVID-KG, AWS CKG, IBM).
- Causaly's 2026 partnership claims come from secondary sources only.

---

## Q5. General knowledge-base precedents and their lessons: Cyc, Freebase, Google Knowledge Graph, Semantic Web, Galactica

### Takeaway
Each precedent warns against a different design mistake. Cyc: 40 years of hand-curated logic produced a proprietary, little-used knowledge base. Freebase: open crowdsourced structured data, absorbed by Google and shut down, with licensing and sourcing problems when migrated to Wikidata. Google's Knowledge Graph: succeeded as a closed product layer. Galactica: an LLM-as-knowledge-base for science that lasted three days because fluent fabrication with no provenance is unacceptable for science.

### Cited Findings
- **Cyc / Cycorp:** in development since 1984. Founder Doug Lenat died on 31 Aug 2023, and Cycorp reportedly continues under existing leadership (secondary, wiki-based). Access is via paid licenses, with free research licenses; OpenCyc was discontinued. A 2024 summary gives the size as about 25M rules and 1.5M concepts — [Wikipedia: Cyc](https://www.wikipedia.org/wiki/Cyc); [Wikipedia: Douglas Lenat](https://en.wikipedia.org/wiki/Douglas_Lenat); [Cycorp About](https://cyc.com/?p=8999); [MIT Tech Review 2016, "An AI with 30 years' worth of knowledge finally goes to work"](https://www.technologyreview.com/2016/03/14/108873/an-ai-with-30-years-worth-of-knowledge-finally-goes-to-work/); [MIT Tech Review 2005, "Cycorp: the cost of common sense"](https://www.technologyreview.com/2005/03/01/274581/cycorp-the-cost-of-common-sense-2/); retrospective commentary: [M. Tsai, "Obituary for Cyc," 14 Apr 2025](https://mjtsai.com/blog/2025/04/14/obituary-for-cyc)
- **Freebase:** Google announced the shutdown in 2014 and the site went offline on 2 May 2016. A dump of about 1.9B triples remains under CC-BY — [Wikipedia: Freebase](https://EN.wikipedia.com/wiki/Freebase_(database)); [Wikidata Help:FAQ/Freebase](https://www.wikidata.org/wiki/Help:FAQ/Freebase)
- Migration lessons (Pellissier Tanon, Vrandečić, Schaffert, Steiner, Pintscher, "From Freebase to Wikidata: The Great Migration," WWW 2016). About 42M facts (~1.4% of ~3B) were removed because they could not be republished under a compatible license. Source references needed vetting, which required a domain blacklist. The "Primary Sources Tool" was built so humans could review imported statements before acceptance — [Google Research](https://research.google/pubs/from-freebase-to-wikidata-the-great-migration/); [WWW 2016 PDF](https://archives.iw3c2.org/www2016/WWW2016-Proceedings/proceedings/p1419.pdf)
- **Google Knowledge Graph:** launched 2012 as "things, not strings," partly seeded from Freebase — [Google blog, Singhal 2012](https://blog.google/products/search/introducing-knowledge-graph-things-not/) **[background, not re-verified this session]**. On how opaque its ontology is to outsiders, see [Shimizu et al., "OK Google, What Is Your Ontology?" arXiv 1805.03885](https://ar5iv.labs.arxiv.org/html/1805.03885)
- **Galactica (Meta AI, Papers with Code):** public demo released 15 Nov 2022 and pulled about 17–18 Nov 2022, after users showed it producing authoritative-sounding fabricated science and offensive content. Joelle Pineau said it was pulled so people were "not misled," and noted it lacked a responsible-use guide. It came about two weeks before ChatGPT — [MIT Technology Review, 18 Nov 2022](https://www.technologyreview.com/2022/11/18/1063487/meta-large-language-model-ai-only-survived-three-days-gpt-3-science/?cid=te&source=ams); [VentureBeat](https://venturebeat.com/ai/what-meta-learned-from-galactica-the-doomed-model-launched-two-weeks-before-chatgpt); [OECD AI incident](https://oecd.ai/en/incidents/2022-11-22-6a50). Model paper: Taylor R et al. (2022), [arXiv 2211.09085](https://arxiv.org/abs/2211.09085) **[background, not re-verified this session]**

### Inferences
- Cyc → avoid trying to formalize everything in a rich logic by hand. Freebase → licensing and provenance must be designed in from the start; imported facts need source references and a human review queue. Google KG → closed graphs succeed when they power a product people already use. Galactica → a "knowledge base" that generates claims without traceable evidence is a liability. Every claim node must resolve to a source span.
- Semantic Web adoption problems (heavy ontologies, few author incentives, tooling friction) recur in Q1. The practical alternative that has worked is property graphs or tables plus stable IDs plus bulk dumps (OpenAlex, Hetionet, OpenCitations).

### Gaps
- I found no authoritative 2025–2026 primary source on Cycorp's corporate status.
- I did not retrieve a primary-source postmortem on Semantic Web adoption (e.g., Hendler, Hogan).

---

## Q6. Projects specific to economics and the social sciences

### Takeaway
Garg & Fetzer's "Causal Claims in Economics" is the only large economics claim graph found. It is LLM-built from 44,852 NBER and CEPR working papers (1980–2023), with concept nodes and causal/non-causal edges labeled by identification strategy, and its data, code and prompts are public. It is the closest existing prototype of the user's project. Other social-science pieces exist but are not claim graphs: an ontology (HBCP/BCIO for behaviour change), taxonomies and metadata (JEL, RePEc), replication outcomes (SCORE), argument platforms (Kialo), and DeSci review markets (ResearchHub).

### Cited Findings
**Garg & Fetzer, "Causal Claims in Economics" (2025, revised 2026)**
- Versions: arXiv 2501.06873 (v1 Jan 2025, v2 Feb 2026); CEPR DP 19701; CESifo WP 11462; I4R Discussion Paper 183; OSF preprint; SSRN 5045487; VoxEU column — [arXiv](https://arxiv.org/abs/2501.06873); [IDEAS CEPR DP 19701](https://ideas.repec.org/p/cpr/ceprdp/19701.html); [EconStor CESifo WP 11462](https://www.econstor.eu/bitstream/10419/308358/1/cesifo1_wp11462.pdf); [IDEAS I4R DP 183](https://ideas.repec.org/p/zbw/i4rdps/183.html); [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5045487); [VoxEU column](https://cepr.org/voxeu/columns/causal-claims-economics)
- Corpus: **44,852 papers = 28,186 NBER + 16,666 CEPR working papers, 1980–2023** — [CESifo WP 11462](https://www.econstor.eu/bitstream/10419/308358/1/cesifo1_wp11462.pdf); [arXiv abstract](https://arxiv.org/abs/2501.06873v2)
- Data model: one "evidence-annotated claim graph" per paper. Nodes are standardized economic concepts. Edges are stated relationships, each labeled by evidentiary basis: a causal-inference design (DiD, IV, RDD, RCT, etc.) or non-causal evidence — [arXiv v2](https://arxiv.org/abs/2501.06873v2)
- Method: "structured multi-stage AI workflow" (LLM-based) — [arXiv v2](https://arxiv.org/abs/2501.06873v2)
- Findings: the causal share is 7.7% (1990) → 31.7% (2020) of edges in v2, versus ~4% → ~28% of claims in v1 (different measures). "Causal narrative depth" predicts top-5 publication and citations, and novelty matters for top-5 publication only when backed by credible causal methods — [arXiv v2](https://arxiv.org/abs/2501.06873v2); [SSRN v1 abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5045487)
- Caveats stated by the authors: the graph does not adjudicate whether claims are true. The dataset contains duplicates and is primarily NBER — [arXiv](https://arxiv.org/abs/2501.06873); [IDEAS](https://ideas.repec.org/p/arx/papers/2501.06873.html)
- Availability: the authors state "data, code, prompts, and workflow documentation are publicly available" on GitHub (repo reported as github.com/prashgarg/CausalClaimsInEconomics; not opened in this session). The project site causal.claims hosts data downloads and interactive author- and paper-level graphs — [arXiv abstract](https://arxiv.org/abs/2501.06873v2); [Prashant Garg research page](https://www.prashantgarg.org/research)
- Related: Garg's 2024 Leibniz Open Science Day talk — [ZBW slides](https://www.zbw.eu/fileadmin/pdf/veranstaltungen/2024/04-garg-leibniz-open-science-day.pdf); EconCausal benchmark for LLM causal reasoning in social science — [arXiv 2510.07231](https://arxiv.org/html/2510.07231v3); "CSQL: Mapping Documents into Causal Databases" (2026) — [arXiv 2601.08109](https://arxiv.org/pdf/2601.08109) (not read)

**Human Behaviour-Change Project (HBCP) / Behaviour Change Intervention Ontology (BCIO)**
- A UCL-led collaboration (with IBM Research and others) building an AI "Knowledge System" that extracts information from intervention evaluation reports with NLP/ML, structured by the BCIO. The BCIO upper level specifies 42 entities, and the BCI scenario is elaborated across 21 entities and 7 relationship types. Sub-ontologies include the Intervention Source Ontology (140 entities). Intended users are practitioners, policymakers and researchers — [UCL HBCP](https://www.ucl.ac.uk/behaviour-change/research/human-behaviour-change-project-hbcp); [Michie et al., PMC5648456](https://pmc.ncbi.nlm.nih.gov/articles/PMC5648456); [IBM Research](https://researcher.watson.ibm.com/publications/the-human-behaviour-change-project-developing-a-behaviour-change-intervention-ontology); [Intervention Source Ontology, PMC8406443](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8406443/)

**Other social-science claim/argument work**
- A 2025 *Knowledge Organization* study builds causal argument graphs from 30 sociology papers, linking research claims to supporting evidence and arguments — [Knowledge Organization 52(7)](https://www.imrpress.com/journal/KO/52/7/10.31083/KO44513)
- SCORE (see Q4) is the main social-science claim-credibility dataset.

**Taxonomies and metadata**
- JEL classification codes (AEA): the standard economics topic taxonomy — [AEA JEL codes](https://www.aeaweb.org/econlit/jelCodes.php) **[background, not re-verified this session]**
- IDEAS/RePEc is the volunteer-run bibliographic index of economics working papers and articles, and it indexes the Garg–Fetzer paper itself — [IDEAS listing](https://ideas.repec.org/p/arx/papers/2501.06873.html)

**Argument-mapping and DeSci platforms**
- Kialo: pro/con argument trees in which users rate each argument's impact on its parent claim. More than 10,000 debates (2018). Kialo Edu reports over 500k users and 100k discussions, and one listing claims more than 1M educators and students — [Wikipedia: Kialo](https://en.wikipedia.org/wiki/Kialo); [Kialo Edu blog](https://blog.kialo-edu.com/?p=1059)
- ResearchHub (co-founded by Brian Armstrong): token-incentivized publishing and paid peer review. It self-reports $1M paid to reviewers and 8.5K reviews. Inside Philanthropy calls it "experimental" and says the paid-review experiment "didn't fully work" — [researchhub.com](https://www.researchhub.com/); [Inside Philanthropy](https://www.insidephilanthropy.com/home/researchhub-an-answer-to-dysfunction-in-traditional-science-giving); [Blockworks](https://blockworks.com/news/web3-can-fix-academias-broken-incentives)

### Inferences
- Garg–Fetzer is the obvious seed dataset and the benchmark to beat. It already provides concept nodes, directed edges, and an identification-strategy label (a proxy for evidence quality) for about 45k economics papers. What it lacks for the user's design: cross-paper claim identity (the same claim in different papers), support/contradict edges *between* papers, effect sizes or signs, entity normalization to a shared vocabulary, coverage of journals and books, and a "missing evidence" layer. The authors also flag duplicates and an NBER skew.
- HBCP/BCIO is the best social-science precedent for an *ontology-first* approach to interventions (intervention, population, setting, outcome, mechanism). It is reusable for policy-intervention claims in economics (development, labour, health economics).
- Argument platforms (Kialo) and DeSci (ResearchHub) show that crowds *will* build pro/con structures when the platform is a debate or social product. That evidence is not anchored to papers, and paying for review has had mixed results.

### Gaps
- The LLM(s) Garg–Fetzer used, the exact edge schema (field names), the license of the causal.claims data, and the number of nodes and edges were not retrieved: arxiv.org and causal.claims could not be fetched in this session.
- HBCP's current (2026) status, funding and whether the Knowledge System is publicly live were not found.
- I did not research Metaculus or other forecast-linked knowledge bases, "Wikipedia of claims" proposals (e.g., Polymath-style), Convergent Research FROs, Astera, Arcadia, Open Philanthropy-funded tooling, or Bluesky science feeds, for lack of tool budget.
- RePEc's current size and data-licensing terms were not retrieved.
- Whether ORKG has economics content (Q2 gap) remains unknown.

---

## Q7. Recurring failure modes and success factors

### Takeaway
Failures cluster in six modes: (1) curation cost and author-incentive gaps, (2) schema or ontology rigidity, (3) entity and concept resolution, (4) licensing and full-text access, (5) dependence on one funder or company, and (6) lack of a daily-use product. The successes share four traits: they ingest existing data at scale (bulk conversion, NLP/LLM extraction), keep every assertion tied to provenance, publish open bulk dumps under permissive licenses with stable IDs, and plug into a workflow people already use (search, reference managers, note-taking, annotation).

### Cited Findings
- *Curation cost / scale ceiling:* ORKG reached about 29k papers after years of template-based curation — [arXiv 2405.08351](https://arxiv.org/pdf/2405.08351). Cyc's decades of hand curation stayed proprietary and little used — [MIT Tech Review 2005](https://www.technologyreview.com/2005/03/01/274581/cycorp-the-cost-of-common-sense-2/)
- *Bulk ingestion drives scale:* most of the >10M nanopubs came from curated life-science databases (DisGeNET, neXtProt, WikiPathways) — [RO2019 Zenodo](https://zenodo.org/records/3268904/files/Workshop_on_Research_Objects_2019__RO2019.pdf); SemMedDB reached about 130M predications through automated NLP — [NLM](https://lhncbc.nlm.nih.gov/ii/tools/SemRep_SemMedDB_SKR/SemMedDB_download.html)
- *Single-owner and funding risk:* MAG was retired for corporate priority reasons — [Microsoft Research](https://www.microsoft.com/en-us/research/?p=743605); Freebase was closed by Google — [Wikipedia](https://EN.wikipedia.com/wiki/Freebase_(database)); SemMedDB's final release came in 2024 — [NLM](https://lhncbc.nlm.nih.gov/ii/tools/SemRep_SemMedDB_SKR/SemMedDB_download.html); DARPA programs end on schedule — [World Modelers "now complete"](https://www.darpa.mil/research/programs/world-modelers)
- *Sustainability pivots:* Hypothes.is formed a PBC with a $14M seed because grants and donations were limiting — [Wikipedia](https://en.wikipedia.org/wiki/Hypothes.is); OpenAlex introduced mandatory keys and metered pricing in Feb 2026 — [OpenAlex docs](https://developers.openalex.org/api-reference/authentication); scite was sold to a document-delivery company — [Research Solutions](https://researchsolutions.investorroom.com/2023-11-27-Research-Solutions-Announces-Acquisition-of-scite)
- *Licensing / provenance:* the Freebase→Wikidata migration dropped about 42M facts that could not be republished and needed reference vetting plus a human review tool — [WWW 2016](https://archives.iw3c2.org/www2016/WWW2016-Proceedings/proceedings/p1419.pdf); SPOKE tracks per-source licenses because integrated KGs inherit their sources' restrictions — [SPOKE licenses](https://spoke.rbvi.ucsf.edu/docs/licenses.html); OpenScholar restricted itself to 45M *open-access* papers — [Ai2](https://allenai.org/blog/openscholar-nature)
- *Infrastructure scale:* scholarly triples (>50% of Wikidata) forced the 2025 WDQS graph split — [Meta-Wiki](https://meta.wikimedia.org/wiki/WikiCite/WDQS_graph_split)
- *Hallucination / trust:* Galactica was withdrawn after 3 days — [MIT Tech Review](https://www.technologyreview.com/2022/11/18/1063487/meta-large-language-model-ai-only-survived-three-days-gpt-3-science/?cid=te&source=ams); GPT-4o fabricated 78–90% of citations in OpenScholar's tests — [UW News](https://www.washington.edu/news/2026/02/04/in-a-study-ai-model-openscholar-synthesizes-scientific-research-and-cites-sources-as-accurately-as-human-experts/); Elicit's extraction was only "partly correct" on key RCT variables — [PMC12462964](https://pmc.ncbi.nlm.nih.gov/articles/PMC12462964); SCORE's machine credibility forecasts were weaker than human ones — [COS](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility)
- *Quality of curated comparisons is still unresolved:* ORKG is proposing a comparison-quality score in 2026 — [CEUR Vol-4322](https://ceur-ws.org/Vol-4322/paper_9.pdf)
- *Workflow fit wins users:* Hypothes.is (95M+ annotations) — [About](https://web.hypothes.is/about-us/); Discourse Graphs moved to Obsidian and Roam plugins — [DG News](https://buttondown.com/DiscourseGraphs/archive/dg-news-july-2026/); scite ships alerts, Reference Check and an MCP server — [scite features](https://scite.ai/features); Causaly embeds in Microsoft 365/Teams (secondary source) — [CB Insights](https://www.cbinsights.com/company/causaly)

### Inferences
- The economics-specific risks are mainly **concept normalization** (economics has no UMLS: "minimum wage," "wage floor" and "statutory minimum" must merge while different elasticity definitions stay distinct) and **full-text licensing**. Journal full text from Elsevier, Wiley and similar publishers is mostly closed. NBER, CEPR, IZA and SSRN working papers are more accessible, which is likely why Garg–Fetzer used NBER and CEPR.
- A sustainable design probably needs a hybrid: LLM extraction for coverage, sampled expert verification with published accuracy, community correction via annotation or plugins, and a revenue or consortium model (OpenAlex-style metered API, or institutional memberships as Crossref and OpenCitations use).
- "Missing evidence" (claims without tests, gaps) has no precedent in any surveyed system. This would be new.

### Gaps
- No systematic cross-project study quantifying curation cost per claim was found.
- No published postmortem of ORKG's adoption or user numbers was found.

---

## Q8. What is reusable for a new project (open data dumps, schemas/ontologies, APIs, licenses)

### Takeaway
A new economics claims graph can assemble most of its plumbing from open parts. Bibliographic and citation backbone: OpenAlex, Crossref, OpenCitations, S2AG. Seed claims: Garg–Fetzer. Claim and evidence schema: nanopub, micropub, SEPIO, Discourse Graph relations, CiTO. Concept vocabularies: JEL, Wikidata, BCIO. Extraction and assembly code: INDRA design, OpenScholar, ORKG ASK. Credibility ground truth: SCORE. Building the claim layer itself, and normalizing concepts in it, remains new work.

### Cited Findings
| Component | Resource | Access / license (as found) | Source |
|---|---|---|---|
| Works/authors/venues/topics backbone | OpenAlex | Bulk snapshot + API; API key mandatory since Feb 2026; $1/day free usage | [OpenAlex docs](https://developers.openalex.org/api-reference/authentication) |
| DOI metadata | Crossref Public Data File 2026 | 180M records, 208 GB JSONL, Academic Torrents/AWS | [Crossref](https://crossref.org/blog/2026-public-data-file-now-available/) |
| Citation edges | OpenCitations Index (July 2026) | 2.5B+ citations, dumps | [OpenCitations downloads](https://download.opencitations.net/) |
| Citation graph + abstracts + full-text subset | Semantic Scholar S2AG / S2ORC | Datasets API, release 2026-05-21; 2.4B citations | [S2 datasets](https://api.semanticscholar.org/datasets/v1/release/latest); [Kinney et al.](https://arxiv.org/html/2301.10140v2) |
| Scholarly entities in an open KG | Wikidata scholarly graph | query-scholarly.wikidata.org since May 2025 | [Meta-Wiki](https://meta.wikimedia.org/wiki/WikiCite/WDQS_graph_split) |
| Economics causal-claim seed graph | Garg & Fetzer / causal.claims | Data, code, prompts on GitHub (license not verified) | [arXiv 2501.06873](https://arxiv.org/abs/2501.06873v2) |
| Claim packaging + provenance + signing | Nanopublications (nanopub-js, Registry, Query, Nanodash) | Open source; decentralized network | [Knowledge Pixels](https://groups.google.com/g/knowledgepixels/c/41ankkSSh1o); [PeerJ CS](https://peerj.com/articles/cs-78) |
| Claim–argument–evidence model | Micropublications OWL (purl.org/mp) | Open vocabulary | [JBMS 2014](https://dx.doi.org/10.1186/2041-1480-5-28) |
| Evidence/provenance ontology | SEPIO | CC BY 3.0; OBO | [OBO Foundry](https://obofoundry.org/ontology/sepio) |
| Question/Claim/Evidence + supports/opposes/informs | Discourse Graphs | Open source plugins | [GitHub](https://github.com/DiscourseGraphs/discourse-graph) |
| Citation-intent vocabulary | CiTO | Open ontology | [Peroni & Shotton 2012](https://doi.org/10.1016/j.websem.2012.08.001) |
| Intervention ontology (social science) | BCIO (HBCP) | Published ontology | [UCL HBCP](https://www.ucl.ac.uk/behaviour-change/research/human-behaviour-change-project-hbcp) |
| Economics topic taxonomy | JEL codes | AEA | [AEA](https://www.aeaweb.org/econlit/jelCodes.php) |
| Statement assembly + belief scoring design | INDRA / INDRA CoGEx | Open source (GitHub) | [INDRA docs](https://indra.readthedocs.io/); [CoGEx docs](https://indra-cogex.readthedocs.io/) |
| Literature RAG with citation grounding | OpenScholar (8B model, 45M-paper index) | Open code, data, weights | [Ai2](https://allenai.org/blog/openscholar-nature) |
| Neuro-symbolic scholarly search | ORKG ASK | MIT-licensed code | [arXiv 2412.04977](https://arxiv.org/pdf/2412.04977) |
| Structured comparison UI/model | ORKG comparisons/templates | Open platform | [TIB Labs](https://labs.tib.eu/orkg) |
| Replication / credibility ground truth (social science) | SCORE (Nature 2026) | Data released with papers | [COS](https://www.cos.io/about/news/large-scale-collaboration-releases-new-findings-on-research-credibility) |
| Biomedical causal-triple precedent | SemMedDB final (VER43, ~130M predications) | NLM download (UMLS license terms apply) | [NLM](https://lhncbc.nlm.nih.gov/ii/tools/SemRep_SemMedDB_SKR/SemMedDB_download.html) |
| Heterogeneous KG precedent | Hetionet v1.0 | GitHub; integrated public sources | [hetio/hetionet](https://WWW.GITHUB.COM/hetio/hetionet) |
| Freebase dump (general KB) | ~1.9B triples | CC-BY | [Wikipedia](https://EN.wikipedia.com/wiki/Freebase_(database)) |
| Commercial stance data (license, not reuse) | scite API / MCP | Subscription | [scite](https://scite.ai/features) |

### Inferences
- A minimal stack: OpenAlex/Crossref IDs for papers. Garg–Fetzer edges as seed claims. A claim record = nanopub-style assertion (subject concept, relation, object concept, sign/effect, identification strategy, population/context) + provenance (DOI, page/sentence span, extractor model and version, human verifier) + pubinfo (license, timestamp). Cross-paper edges use Discourse Graph / CiTO relations (supports, opposes, replicates, extends). Credibility uses SCORE-style replication outcomes where available.
- Publish CC0 or CC-BY bulk dumps (Parquet/JSONL) with stable IDs from day one. That is the common trait of OpenAlex, OpenCitations, Hetionet and Crossref, which survived or got successors, and it is what let OpenAlex replace MAG.
- Avoid depending on any single API (OpenAlex pricing change, MAG shutdown). Mirror the dumps.

### Gaps
- Licenses were not verified for causal.claims, ORKG content, OpenAlex snapshots (believed CC0), S2AG (believed ODC-BY) and OpenCitations (believed CC0). Each should be checked before reuse.
- The availability of SCORE's claim-level coding data (beyond replication outcomes) was not confirmed.
