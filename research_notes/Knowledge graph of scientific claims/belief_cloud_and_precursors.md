# The 'Belief Cloud' paper and the intellectual precursors / science-of-science of knowledge held by the literature but by no one

Legend: items marked † are cited from their canonical bibliographic record (DOI/JSTOR/publisher), which I know well, but whose text I did not retrieve this session. Unmarked items were confirmed via search results or fetched pages in this session.

## 1. The 'belief cloud' paper: is it findable, and what does it say?

### Takeaway
The paper exists as "The Belief Cloud: Framework and Applications", a single-author essay listed in the "other writing" section of the user's personal website (source repo `rdahis/website`, file `data/other_writing/list.yaml`, PDF at `/papers/…_BC.pdf`). It is not indexed by any public search engine, SSRN, arXiv, NBER, OSF or Google Scholar result I could reach. Only its abstract could be read. It is a conceptual framework: a "cloud" over the space of claims, split into settled facts and still-debated claims, used to picture the current state of knowledge and how it grows. It has no data model, extraction method or empirical findings that I could see.

### Cited Findings
- Title and abstract, quoted verbatim from the GitHub code-search text-match on `data/other_writing/list.yaml` in `rdahis/website`: title "The Belief Cloud: Framework and Applications". Abstract: "This essay introduces the concept of a belief cloud as a representation of belief structure over claims humans can make. It divides claims into facts, and those others that are still open for debate. The cloud represents the current state of our knowledge, and it also helps visualizing how it grows. Based on this framework, I discuss various applications in communication, policy making, business, and science." The source is GitHub code search (`gh api search/code -q '"belief cloud" user:rdahis'`, with the text-match header). There is no public URL I am permitted to cite. See Gaps.
- Local clone `/home/user/skills` and `gh api search/code '"belief cloud" repo:rdahis/skills'`: zero mentions of "belief cloud" or "belief" anywhere in the skills repo. (Local grep and GitHub API, run this session.)
- Title and topic searches found no indexed copy or citation of the paper. That covers "belief cloud" with economics, meta-science, SSRN/arXiv/NBER/OSF, and the exact title in quotes. The closest hits under the same name are unrelated:
  - "clouds" in imprecise-probability theory, where a cloud [δ, π] is represented by a pair of possibility distributions — [Destercke et al., "Unifying Practical Uncertainty Representations: II. Clouds" (arXiv 0808.2779)](https://arxiv.org/pdf/0808.2779)
  - belief annotations in databases — [Gatterbauer et al., "Believe It or Not: Adding Belief Annotations to Databases" (arXiv 0912.5241)](https://arxiv.org/pdf/0912.5241)
  - a patented "belief data model management service" — [US10360513B2](https://patents.google.com/patent/US10360513)
  - psychological "networks of beliefs" — [Dalege, Galesic & Olsson, Psychological Review (NSF PAR copy)](https://par.nsf.gov/servlets/purl/10556270)
  - the "Belief Landscape" modelling project — [c4-lab](https://c4-lab.github.io/belief-landscape)
- The nearest *meta-science* concept to the belief cloud in the literature is Evans & Foster's "metaknowledge": mining publication archives to "uncover regularities in scientific claims and infer the beliefs, preferences, research tools, and strategies behind those regularities" — [Evans & Foster 2011, Science 331:721](https://www.science.org/doi/10.1126/science.1201765).

### Inferences
- From the abstract, the belief cloud is (i) a *set of claims*, (ii) a *partition* of that set into "facts" and "open" claims, and (iii) a *dynamic picture* of growth over time. It has no stated edges between claims, no evidence objects, no provenance to papers, no causal/descriptive typing, no measure of *who* believes *what*, and no gaps or missing evidence. Each of these is a natural axis along which a "much more complete" version would extend it.
- Mapping to the planned project:
  - claims → claim nodes
  - facts vs. open → a graded consensus or evidence-strength attribute, rather than a binary
  - growth → versioned graph snapshots
- New components:
  - typed objects/entities
  - typed relations (supports, contradicts, refines, is-a-condition-of)
  - causal claims with scope conditions
  - evidence nodes linked to sources and study designs
  - explicit "missing evidence" nodes. These are Swanson-style A–B–C gaps and untested edges (see Q2/Q3).
- The fact/open split already has close analogues that could ground it:
  - Latour & Woolgar's ladder of statement modalities (see Q5)
  - Cook-style literature consensus coding (see Q4)
  - IPCC/GRADE calibrated confidence levels (see Q4)
- The judgment-aggregation literature (List & Pettit, see Q4) predicts that a claim-by-claim "community belief cloud" can be logically inconsistent even if every individual is consistent. The data model needs to tolerate this rather than assume a coherent global belief set.

### Gaps
- I could not read the full PDF:
  - Attaching `rdahis/website` to the session was refused by the permission system.
  - The PDF sits on the user's personal domain, and fetching it would mean a request that carries the user's name, which the constraints forbid.
- So nothing here covers the paper's body: the formal definitions, any figures or visual design of the "cloud", any data, and the details of its applications.
- I found no date, venue or citations for the paper. It seems to be an unpublished essay. The user (or the coordinator, with the user's OK) should supply the PDF so its definitions can be compared with the graph data model.

## 2. Precursors: knowledge that exists collectively but in no individual mind

### Takeaway
A long lineage separates "what is known" from "what any person knows":
- Hayek's dispersed knowledge
- Popper's World 3
- Polanyi's tacit knowledge
- Hardwig, Bird and Kitcher in social epistemology
- Hutchins' distributed cognition
- the documentalist dream of Otlet, Wells, Bush, Licklider and Engelbart

Swanson gave the idea an operational, testable form: "undiscovered public knowledge" consists of inferences implied jointly by literatures that never cite each other. Jones's "burden of knowledge" supplies the economic mechanism for why such knowledge accumulates: specialists narrow as the stock of knowledge grows.

### Cited Findings
**Swanson and literature-based discovery (LBD)**
- Swanson, "Undiscovered public knowledge," *Library Quarterly* 56(2):103–118 (1986). This is the founding statement of the idea. Secondary sources describe it as linking "literatures that are related but bibliographically noninteractive" — [Bawden 2004, J. Documentation, "Forgotten and undiscovered knowledge"](https://www.emerald.com/insight/content/doi/10.1108/jd.2004.27860faa.001/full/html); [Spasser 1997, JASIS 48(8):707–717 (RePEc)](https://ideas.repec.org/a/bla/jamest/v48y1997i8p707-717.html).
- Swanson, "Fish Oil, Raynaud's Syndrome, and Undiscovered Public Knowledge," *Perspectives in Biology and Medicine* 30(1):7–18 (Autumn 1986). It compared 25 articles arguing that dietary fish oil causes certain blood changes with 34 articles on how similar changes might ameliorate Raynaud's. Each literature was public, but "they have not heretofore been brought together in print" — [Project MUSE](https://muse.jhu.edu/article/403510).
- Later confirmation: a double-blind controlled trial found fish oil "improves tolerance to cold exposure and delays the onset of vasospasm" in primary (but not secondary) Raynaud's — [DiGiacomo et al. 1989, Am J Med (PubMed 2536517)](https://pubmed.ncbi.nlm.nih.gov/2536517/).
- Spasser found that Swanson's ideas were not widely cited in the biomedical disciplines, so their reception has been uneven — [Spasser 1997 (RePEc)](https://ideas.repec.org/a/bla/jamest/v48y1997i8p707-717.html).
- † Follow-ups:
  - Swanson's migraine–magnesium hypothesis, built from 11 indirect connections — [Swanson 1988, Perspect Biol Med 31(4):526–557](https://doi.org/10.1353/pbm.1988.0009)
  - the ARROWSMITH A–B–C software — [Swanson & Smalheiser 1997, Artificial Intelligence 91:183–203](https://doi.org/10.1016/S0004-3702(97)00008-8)
  - a survey of LBD methods — [Henry & McInnes 2017, J Biomed Inform 74:20–32](https://doi.org/10.1016/j.jbi.2017.08.011)
- † Modern "latent knowledge" analogue: word embeddings trained only on materials-science abstracts ranked thermoelectric candidates years before those materials were reported — [Tshitoyan et al. 2019, Nature 571:95–98](https://doi.org/10.1038/s41586-019-1335-8).

**Economics of dispersed knowledge**
- † Hayek: "the knowledge of the circumstances of which we must make use never exists in concentrated or integrated form but solely as the dispersed bits of incomplete and frequently contradictory knowledge which all the separate individuals possess" — [Hayek 1945, AER 35(4):519–530 (JSTOR)](https://www.jstor.org/stable/1809376). Note the fit: "incomplete and frequently contradictory" is exactly the property a claim graph must represent.
- Jones, "The Burden of Knowledge and the 'Death of the Renaissance Man'":
  - Innovators respond to a growing knowledge stock by "seeking narrower expertise", which reduces individual capacity and increases reliance on teamwork.
  - In US inventor micro-data, age at first invention, specialization and teamwork all rise over time.
  - Specialization and teamwork are greater in "deeper" fields.
  - This offers an explanation for why productivity growth did not accelerate despite enormous growth in research effort.
  - Sources: [NBER w11360](https://www.nber.org/papers/w11360); [RES 76(1):283–317 (EconPapers)](https://econpapers.repec.org/RePEc:oup:restud:v:76:y:2009:i:1:p:283-317)
- † Teams increasingly dominate the production of knowledge across science, engineering and patents — [Wuchty, Jones & Uzzi 2007, Science 316:1036](https://doi.org/10.1126/science.1136099).
- † Recombinant growth: new ideas come from combining old ones, and the binding constraint becomes the ability to process combinations — [Weitzman 1998, QJE 113(2):331–360](https://doi.org/10.1162/003355398555595).
- † AI as a tool for searching the combinatorial space of existing knowledge to find "needles in haystacks" — [Agrawal, McHale & Oettl 2018, NBER w24541](https://www.nber.org/papers/w24541).
- † Mokyr distinguishes propositional knowledge held by a society (the union of what individuals know and what is stored in libraries) from what is usable, and stresses *access costs* as the key variable — [Mokyr 2002, The Gifts of Athena (Princeton UP)](https://press.princeton.edu/books/paperback/9780691120133/the-gifts-of-athena). This is the most direct economics framing for a "lower the access cost of buried knowledge" project.

**Philosophy: knowledge without a knowing subject; epistemic dependence**
- Popper's World 3 is the realm of "objective contents of thought", first developed in "Epistemology without a knowing subject" — [Holtz, "Three Worlds" preprint](https://www.scribd.com/document/586686220/Holtz-Three-Worlds-Preprint).
- Hardwig's dilemma for large research teams: "either the group as a whole, but no single member, knows or it is possible to know vicariously." Some experimental results rest on evidence "not fully understood by any single participant" — [SEP, "The Social Dimensions of Scientific Knowledge"](https://plato.stanford.edu/entries/scientific-knowledge-social). The primary text is † [Hardwig 1985, "Epistemic Dependence," J Phil 82(7):335–349](https://doi.org/10.2307/2026523).
- Bird's "social knowing": science is a form of social knowing that cannot be reduced to individual credences. It is defended in a 2025 *Erkenntnis* paper (via search summary). The primary text is † [Bird 2010, "Social Knowing: The Social Sense of 'Scientific Knowledge'," Philosophical Perspectives 24:23–56](https://doi.org/10.1111/j.1520-8583.2010.00184.x).
  - Inference: Bird's thesis is the closest philosophical licence for the motivating claim that there is knowledge in the literature but in no one's mind.
- The SEP notes that philosophers of social scientific knowledge trace their lineage to Mill, Peirce and Popper — [SEP](https://plato.stanford.edu/entries/scientific-knowledge-social).
- † Kitcher's "division of cognitive labor": a community gains from individuals spreading over rival approaches even when that is individually suboptimal — [Kitcher 1990, J Phil 87(1):5–22](https://doi.org/10.2307/2026796).
- † Polanyi: "we can know more than we can tell" (The Tacit Dimension, 1966). Tacit knowledge is the counterpoint, the knowledge that never enters the literature at all — [Wikipedia: Tacit knowledge](https://en.wikipedia.org/wiki/Tacit_knowledge).
- † Collins & Evans' "Third Wave" typology of expertise (contributory vs. interactional) — [Collins & Evans 2002, Social Studies of Science 32(2):235–296](https://doi.org/10.1177/0306312702032002003).

**Distributed cognition**
- † Hutchins showed that cognitive properties, such as a cockpit "remembering" its speeds, belong to the socio-technical system rather than to any pilot — [Hutchins 1995, Cognitive Science 19(3):265–288](https://doi.org/10.1207/s15516709cog1903_1); [Cognition in the Wild (MIT Press 1995)](https://mitpress.mit.edu/9780262581462/cognition-in-the-wild/).

**The documentalist / "world brain" lineage**
- Otlet:
  - Otlet argued that books arrange facts arbitrarily, "making individual facts difficult to locate". In 1892 he proposed cards each holding an individual "chunk" of information.
  - With La Fontaine he built the Répertoire Bibliographique Universel (RBU) of 3×5 cards. It held 400,000 entries by the end of 1895, 13 million by 1927, and more than 15 million by 1934. Some sources say 16–18 million.
  - The cards were indexed with the Universal Decimal Classification. A mail query service has been called an "analog search engine".
  - Sources: [Wikipedia: Paul Otlet](https://www.wikipedia.org/wiki/Paul_Otlet); [HistoryofInformation: RBU](https://www.historyofinformation.com/detail.php?entryid=653)
  - Inference: Otlet's breaking of books into fact-cards is the direct ancestor of claim-level extraction.
- † H. G. Wells, *World Brain* (1938): a permanent world encyclopaedia acting as a clearing house that receives, sorts, digests and compares knowledge — [Wikipedia: World Brain](https://en.wikipedia.org/wiki/World_Brain).
- † Vannevar Bush, "As We May Think" (Atlantic, July 1945):
  - The record is growing faster than our means of "threading through the consequent maze".
  - Mendel's laws were lost to the world for a generation because the publication did not reach the few who could have grasped it.
  - He proposed the Memex, with associative "trails".
  - Source: [The Atlantic](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)
- † Licklider, "Man-Computer Symbiosis" (1960), and *Libraries of the Future* (1965), which envisioned "procognitive systems" that would digest the corpus rather than just store documents — [IRE Trans. HFE-1:4–11](https://doi.org/10.1109/THFE2.1960.4503259).
- † Engelbart, "Augmenting Human Intellect: A Conceptual Framework" (SRI, 1962) — [Doug Engelbart Institute](https://www.dougengelbart.org/content/view/138).

### Inferences
- Two distinct notions of "knowledge in no one's mind" should be separated in the project's framing:
  - *Stored-but-unread* (Bush, Otlet, Mokyr access costs): the fact is stated somewhere, but nobody currently holds it.
  - *Implied-but-unstated* (Swanson, Tshitoyan): the conclusion is never stated anywhere and exists only as an inference across documents.
- A claim graph addresses the first directly, through retrieval and aggregation. It addresses the second only if it supports inference over paths: A–B–C chaining, transitivity of causal edges, and contradiction detection.
- The Jones burden-of-knowledge mechanism implies the stock of unheld knowledge rises endogenously with field size. That is a testable prediction the project could measure, for example as the share of graph edges whose endpoints are never co-cited.

### Gaps
- I did not retrieve the full texts of Swanson 1986 (LQ), Hayek, Bush, Wells, Licklider or Engelbart this session. The quotations above are from well-known canonical texts. They should be spot-checked before verbatim quotation in a final report.
- I could not confirm the content of Bird 2010 directly; the 2025 Erkenntnis defence of it was seen only as a search summary.

## 3. Science-of-science work on the structure and fragmentation of collective knowledge

### Takeaway
Quantitative science of science now treats the literature as a network or hypergraph of concepts, methods, people and claims. Several robust findings motivate a structured claim graph:
- growth produces canon ossification rather than turnover
- disruptiveness is declining, though this is contested
- research productivity is falling
- AI tools may narrow the collective focus
- models that exploit the *social* distribution of expertise predict discoveries much better, and can deliberately target "alien" hypotheses no expert community is near

### Cited Findings
**Reviews and programmatic statements**
- † Fortunato et al. 2018, "Science of science," *Science* 359:eaao0185 — [DOI](https://doi.org/10.1126/science.aao0185).
- Evans & Foster 2011, "Metaknowledge," *Science* 331:721–725: mining published claims to infer the beliefs and strategies behind them — [Science](https://www.science.org/doi/10.1126/science.1201765).

**Hypergraph and network models of science; collective strategy**
- † Shi, Foster & Evans 2015, "Weaving the fabric of science: Dynamic network models of science's unfolding structure," *Social Networks* 43:73–85. It models science as a hypergraph linking authors, chemicals, diseases and methods — [DOI](https://doi.org/10.1016/j.socnet.2015.02.006).
- † Rzhetsky, Foster, Foster & Evans 2015, "Choosing experiments to accelerate collective discovery," PNAS 112(47):14569–14574. On a knowledge graph of biomedical chemical relationships, the community's collective choice of experiments is more conservative than is optimal for discovery — [DOI](https://doi.org/10.1073/pnas.1509757112).
- † Danchev, Rzhetsky & Evans 2019, *eLife* 8:e43094. Claims about drug–gene interactions from centralized, overlapping research communities are less likely to replicate than claims supported by independent, decentralized communities — [DOI](https://doi.org/10.7554/eLife.43094).
  - Inference: the social structure behind a claim is evidence about the claim, and should be a graph attribute.
- † Belikov, Rzhetsky & Evans 2022, "Prediction of robust scientific facts from literature," *Nature Machine Intelligence* 4:445–454 — [DOI](https://doi.org/10.1038/s42256-022-00474-8).
- † Shi & Evans 2023, *Nature Communications* 14:1641. Surprising combinations of contents and contexts predict impact, and they tend to come from outsiders in distant disciplines — [DOI](https://doi.org/10.1038/s41467-023-36741-4).

**"Alien" discoveries outside expert networks**
- Sourati & Evans 2023, "Accelerating science with human-aware artificial intelligence," *Nature Human Behaviour* 7(10):1682–1696 — [DOI](https://doi.org/10.1038/s41562-023-01648-z); [RePEc](https://ideas.repec.org/a/nat/nathum/v7y2023i10d10.1038_s41562-023-01648-z.html).
  - The model includes the distribution of human expertise, meaning who has published on which concepts, in an unsupervised model of the literature.
  - Retrospectively, this improves prediction of future discoveries "by 50% (for biomedical fields where there is a lot of research) to 400%" in other fields — [UChicago News](https://news.uchicago.edu/story/human-aware-ai-helps-accelerate-scientific-discoveries-new-research-shows).
  - Inverting the model generates "alien" hypotheses that are unlikely to be reached by current expert communities. They are described as *cultural* rather than cognitive aliens.
  - An earlier preprint was titled "…human versus alien artificial intelligences" (arXiv 2104.05188).

**Growth, ossification, and declining disruption**
- Chu & Evans 2021, "Slowed canonical progress in large fields of science," PNAS 118(41):e2021636118 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8522281); [RePEc](https://ideas.repec.org/a/nas/journl/v118y2021pe2021636118.html).
  - The data are 1.8 billion citations among 90 million papers across 241 subjects.
  - When a field grows, citations flow disproportionately to already-cited papers, so new papers rarely become canonical. A "deluge" of papers ossifies the canon rather than turning it over.
  - Growth "may stymie fundamental progress" without structures that reward disruptive work.
  - Pushback: a Physics Today editorial reports all six predictions affirmed by significant correlations, but argues the proposed explanation does not hold up in physics — [Physics Today, "It's all too much"](https://physicstoday.aip.org/editorial/its-all-too-much).
- Park, Leahey & Funk 2023, "Papers and patents are becoming less disruptive over time," *Nature* 613:138–144 — [DOI](https://doi.org/10.1038/s41586-022-05543-x); [NSF PAR copy](https://par.nsf.gov/servlets/purl/10382242).
  - The data are 45 million papers and 3.9 million patents across six datasets.
  - The CD index (−1 consolidating to +1 disruptive), measured five years out, declines across fields.
  - Critiques cite truncation bias and exclusion bias, for example backward citations before 1976 being truncated in patent data — [arXiv 2306.10774, "The Illusive Slump of Disruptive Patents"](https://arxiv.org/html/2306.10774v1).
- † Bloom, Jones, Van Reenen & Webb 2020, "Are Ideas Getting Harder to Find?" AER 110(4):1104–1144. Research productivity is falling sharply across the economy and in case studies. Example: maintaining Moore's law now takes more than 18 times the researchers of the early 1970s — [DOI](https://doi.org/10.1257/aer.20180338).
- † Evans 2008, "Electronic publication and the narrowing of science and scholarship," *Science* 321:395–399. As journals went online, citations concentrated on fewer, more recent articles — [DOI](https://doi.org/10.1126/science.1150473).
- † Growth of the literature: Bornmann, Haunschild & Mutz 2021 (*Humanities & Social Sciences Communications* 8:224) estimate about 4.1% annual growth in publications, a doubling time of about 17 years — [DOI](https://doi.org/10.1057/s41599-021-00903-w).

**Recent (2025–26): AI and the contraction of collective attention**
- Hao, Xu, Li & Evans, "Artificial Intelligence Tools Expand Scientists' Impact but Contract Science's Focus," accepted in *Nature*, with online publication reported for January 2026 — [arXiv 2412.07727](https://arxiv.org/abs/2412.07727v4); [UChicago DSI](https://datascience.uchicago.edu/insights/new-research-shows-how-ai-tools-are-expanding-individual-capabilities-while-contracting-scientific-attention/).
  - The data are 41.3 million natural-science papers, 1980–2025.
  - AI-using scientists publish 3.02 times as many papers, receive about 4.85 times the citations, and become leaders about 1.4 years earlier.
  - But AI adoption shrinks the volume of topics studied by 4.63% and reduces engagement among scientists by 22%, creating "lonely crowds".
  - The figures differ slightly across preprint versions. NPR notes the analysis is observational and cannot establish causality — [NPR](https://www.npr.org/transcripts/nx-s1-5711344).

**Claim-level ("metaknowledge") studies of a single contested belief: the closest empirical precedents for a claim graph**
- Greenberg 2009, BMJ 339:b2680. He built a claim-specific citation network for the belief that β-amyloid is produced by and injures skeletal muscle in inclusion body myositis: 242 papers, 675 citations, 220,553 citation paths.
  - Distortions he documented: citation bias against refuting papers; amplification by papers presenting no data; and "invention", meaning citing content while claiming a different meaning.
  - The same patterns appeared in NIH grant text obtained under FOIA.
  - Sources: [PubMed 19622839](https://pubmed.ncbi.nlm.nih.gov/19622839/); [SIGMETRICS summary](https://asist-archive.ischool.illinois.edu/sigmetrics/2009-July/004716.html)
- Trinquart, Johns & Galea 2016, "Why do we think we know what we know? A metaknowledge analysis of the salt controversy," *Int J Epidemiol* 45(1):251–260 — [OUP](https://academic.oup.com/ije/article/45/1/251/2363485); [Columbia news](https://www.publichealth.columbia.edu/news/science-salt-polarized-study-finds).
  - The corpus was 269 reports from 1978–2014: 25% primary studies, 5% systematic reviews, 4% guidelines, and 66% comments, letters or reviews.
  - 54% supported the salt-reduction hypothesis, 33% contradicted it and 13% were inconclusive.
  - Reports were 1.51 times more likely to cite reports with the same conclusion (95% CI 1.38–1.65).
  - Ioannidis's companion commentary, "Salt and the assault of opinion on evidence", describes a clearly polarized literature. Neal's commentary calls the tools "fairly blunt" but the conclusions not far from reality.

### Inferences
- Greenberg and Trinquart et al. are, in effect, hand-built single-claim versions of the planned graph: claim nodes, support/contradict stances, and citation edges, with the evidence base separated from opinion pieces. Two lessons follow:
  - In a contested literature, *most* documents (66% in the salt case) carry no primary evidence.
  - Citation structure can manufacture apparent consensus.
- So the graph must separate "stance expressed" from "evidence contributed". It must also track whether a claim's support traces back to independent primary evidence, the "evidence lineage" problem.
- Chu & Evans, Park et al., and Hao et al. together suggest that collective attention is narrowing while the stock grows. This is the empirical case for why "buried" claims accumulate, and a measurable outcome (e.g., graph-coverage share of non-canonical claims) for the project.

### Gaps
- I could not retrieve the Sourati & Evans full text (arxiv.org was unreachable from this session's network). The 50%–400% figures come from the UChicago press release.
- The Park et al. decline is contested. I did not retrieve the 2024–26 replications, beyond noting that a 2026 review treats it as one of several seed studies in an ongoing debate.

## 4. Measuring and representing the beliefs of a scientific community

### Takeaway
There are four main families of approach:
- direct expert surveys: IGM/Clark Center panels, the AEA consensus surveys, Andre & Falk
- literature-based consensus coding, validated by author self-ratings: Oreskes, then Cook et al.
- structured aggregation protocols with calibrated confidence: Delphi, IPCC, GRADE
- formal models: epistemic network models and judgment-aggregation theory

Validation has mostly been *convergent*: abstract coding against author self-ratings, survey against survey, repeated waves over decades. It has rarely been against ground truth.

### Cited Findings
**Economists' beliefs: surveys**
- The Kearl et al. → Alston, Kearl & Vaughan → Fuller & Geide-Stevenson series on economists' agreement with policy propositions, with waves in 1976, 1990, 2000, 2011 and 2020:
  - the 2011 wave — [Fuller & Geide-Stevenson 2014, J Econ Educ 45(2):131–146](https://econpapers.repec.org/RePEc:taf:jeduce:v:45:y:2014:i:2:p:131-146)
  - the 2020 wave — [Geide-Stevenson & La Parra-Pérez 2024, "Consensus among economists 2020: A sharpening of the picture," J Econ Educ 55(4):461–478](https://ideas.repec.org/a/taf/jeduce/v55y2024i4p461-478.html)
- Details of the 2020 wave:
  - It was fielded online from December 2020 to April 2021 to about 8,100 AEA members, with 1,770 replies. Response options were agree, agree with provisos, or disagree.
  - Consensus rose overall, mainly because cases of "no consensus" fell.
  - There was new consensus on the role of fiscal policy, on policies to reduce inequality, and on climate policy.
  - Earlier waves were mailed surveys; this one was online. Draft and published figures may differ — [AEA 2022 conference paper](https://topcat.aeaweb.org/conference/2022/preliminary/paper/HBhGyFD7).
- † Earlier waves: [Kearl et al. 1979, "A Confusion of Economists?" AER 69(2):28–37](https://www.jstor.org/stable/1801612); [Alston, Kearl & Vaughan 1992, AER P&P 82(2):203–209](https://www.jstor.org/stable/2117401).
- † Gordon & Dahl 2013, "Views among Economists: Professional Consensus or Point-Counterpoint?" AER P&P 103(3):629–635. Using the IGM Economic Experts Panel, they find broad consensus and little evidence of a liberal/conservative split — [NBER w18728](https://www.nber.org/papers/w18728.pdf).
- † The IGM Forum panels, now the Kent A. Clark Center at Chicago Booth, are standing panels of senior economists in the US and Europe. They answer agree/disagree statements with a confidence rating on a 1–10 scale, which gives a reusable confidence-weighted record of expert belief over time — [Clark Center](https://www.kentclarkcenter.org/us-economic-experts-panel/).
- Andre & Falk, "What's Worth Knowing? Economists' Opinions about Economics" — [IZA DP 14527](https://docs.iza.org/dp14527.pdf); [VoxEU](https://cepr.org/voxeu/columns/whats-worth-knowing-economics-global-survey-among-economists); [2025 version](https://www.wiwi.uni-bonn.de/falk/wps/2025-07-17_whats_worth_knowing.pdf); [LSE Impact blog](https://blogs.lse.ac.uk/impactofsocialsciences/2021/09/24/policy-relevant-multidisciplinary-disruptive-what-kind-of-research-do-economists-want).
  - The global survey had almost 10,000 participants: about 8,000 academic economists in the main survey and about 1,100 in an additional survey.
  - Views are "vastly heterogeneous", yet economists are "unified in their dissatisfaction". A majority want more policy-relevant, risky, broader and multidisciplinary research.
  - The strongest predictor of the importance a respondent assigns to a topic is whether their own work is in that field.
  - The 2025 version documents a gap between what economists think is worth knowing and what they produce.
- † Eliciting priors before results: DellaVigna, Pope & Vivalt 2019, "Predict science to improve science," *Science* 366:428–429. They argue for routinely collecting forecasts of research results (the Social Science Prediction Platform) — [DOI](https://doi.org/10.1126/science.aaz1704). Prediction platforms are covered by another researcher.

**Consensus measurement from the literature itself (climate)**
- † Oreskes 2004, *Science* 306:1686. Of 928 abstracts (1993–2003) on "global climate change", none rejected the consensus position — [DOI](https://doi.org/10.1126/science.1103618).
- Cook et al. 2013, *Environmental Research Letters* 8:024024 — [DOAJ](https://doaj.org/article/17facdff851e4a32a8617b46f1e9c07d); [UQ news](https://news.uq.edu.au/node/49517).
  - They coded 11,944 abstracts (1991–2011). 66.4% expressed no position on the cause of warming and 32.6% endorsed human causation; of those taking a position, 97.1% endorsed it.
  - Validation: authors self-rated their own papers. In that self-rating, 35.5% took no position and 97.2% of those with a position endorsed the consensus.
  - The figures are consistent with independent surveys — [Cook et al. 2016, "Consensus on consensus," ERL 11:048002](https://www.research.ed.ac.uk/en/publications/consensus-on-consensus-a-synthesis-of-consensus-estimates-on-huma/).
  - The 2016 paper also answers a critique (Tol) that "no position" abstracts should count as non-endorsement.
- † Lynas, Houlton & Perry 2021, ERL 16:114005. In a random sample from 88,125 climate papers, more than 99% are consistent with human-caused warming, using keyword search for sceptical papers — [DOI](https://doi.org/10.1088/1748-9326/ac2966).

**Structured aggregation with calibrated confidence**
- † The Delphi method (RAND): iterated anonymous elicitation with feedback — [Dalkey & Helmer 1963, Management Science 9(3):458–467](https://doi.org/10.1287/mnsc.9.3.458).
- † The IPCC AR5 uncertainty guidance gives two scales:
  - "confidence" (very low to very high), from *evidence* (limited/medium/robust) × *agreement* (low/medium/high)
  - calibrated "likelihood" terms for probabilities
  - Source: [Mastrandrea et al. 2010](https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf)
  - Inference: evidence × agreement is a ready-made two-dimensional replacement for the belief cloud's binary fact/open split.
- † GRADE rates the certainty of a body of evidence for each outcome (high/moderate/low/very low) — [Guyatt et al. 2008, BMJ 336:924](https://doi.org/10.1136/bmj.39489.470347.AD).

**Claim and argument representations** (knowledge-graph infrastructure is covered by another researcher)
- † Micropublications: a model of claims, the support/challenge relations between them, and the evidence behind them — [Clark, Ciccarese & Goble 2014, J Biomed Semantics 5:28](https://doi.org/10.1186/2041-1480-5-28).
- † Nanopublications: the smallest publishable unit, an assertion plus provenance plus publication info — [Groth, Gibson & Velterop 2010, Inf Serv Use 30:51–56](https://doi.org/10.3233/ISU-2010-0613).

**Formal models of community belief**
- † The "Zollman effect": in network models of Bayesian scientists, sparser communication networks are more reliable at reaching true consensus than complete networks, because they preserve diversity longer — [Zollman 2007, Philosophy of Science 74(5):574–587](https://doi.org/10.1086/525605).
- † Industry "propaganda" models — [Weatherall, O'Connor & Bruner 2020, BJPS 71(4):1157–1186](https://doi.org/10.1093/bjps/axy062).
- † The discursive dilemma (judgment aggregation): proposition-wise majority voting over logically connected claims can yield an inconsistent collective judgment set, even when every individual is consistent. No aggregation rule meets all of a minimal set of conditions — [List & Pettit 2002, Economics & Philosophy 18(1):89–110](https://doi.org/10.1017/S0266267102001098).
- † Collective belief as joint commitment — [Gilbert 1987, Synthese 73:185–204](https://doi.org/10.1007/BF00485446). For an overview, see [SEP: Social Epistemology](https://plato.stanford.edu/entries/epistemology-social/).

### Inferences
- There are three distinct "belief" objects the graph could carry, and they should not be conflated:
  - what the *literature asserts*: stance counts, Cook-style coding
  - what the *evidence supports*: GRADE/IPCC-style evidence grading
  - what the *community believes*: surveys, panels, forecasts
- Trinquart et al. and Greenberg show the first two can diverge sharply. Andre & Falk show the third is shaped by the respondent's own field.
- Validation templates the project could borrow:
  - author self-rating of extracted claims and stances (Cook et al.)
  - agreement with standing expert panels on overlapping propositions (IGM/Clark, AEA surveys)
  - retrospective prediction of later findings (Sourati & Evans; Tshitoyan)
  - replication outcomes as ground truth (Danchev et al.; Belikov et al.)
- List & Pettit's impossibility result implies that any "consensus layer" over interlinked claims must either (a) aggregate on premises or on conclusions explicitly, or (b) store distributions over positions rather than a single collective verdict.

### Gaps
- I found no published project that has aggregated an *entire* field's beliefs into one validated structure. Existing work is either:
  - claim-specific: Greenberg, Trinquart, Cook
  - proposition-list surveys: the AEA series, IGM
  - topic- or concept-level networks without claim semantics: Shi/Evans hypergraphs
- That absence is itself a finding, but other researchers' KG-infrastructure notes (e.g., ORKG, SemOpenAlex) may qualify it.
- I did not verify the exact IGM/Clark confidence-scale wording this session.

## 5. Conceptual critiques: can claims be decontextualised into one global structure?

### Takeaway
STS and philosophy of science raise four objections to a single global claim structure. Together they argue for a graph that keeps context, provenance and disagreement as first-class data, rather than one that assumes a single commensurable "state of knowledge".
- Meanings shift across paradigms and communities (Kuhn, Fleck, Galison).
- "Facts" are claims whose context and qualifiers have been stripped away by a social process (Latour & Woolgar).
- Data and claims change meaning as they travel and are recontextualised (Leonelli).
- Causal claims are local to populations and settings (Cartwright).

### Cited Findings
- † Kuhn's incommensurability: successive paradigms can differ in standards and in the meaning of key terms, so claims cannot always be compared on a single scale — [SEP: Thomas Kuhn](https://plato.stanford.edu/entries/thomas-kuhn/).
- † Fleck's "thought collectives" and "thought styles": what counts as a fact depends on the community — [SEP: Ludwik Fleck](https://plato.stanford.edu/entries/fleck/).
- † Galison's "trading zones": subcultures of physics (theorists, experimenters, instrument makers) coordinate through local pidgins and creoles without sharing full meanings — [Wikipedia: Trading zone](https://en.wikipedia.org/wiki/Trading_zone) (Galison, *Image and Logic*, 1997).
  - Inference: a global graph is better seen as a trading zone, with shared minimal semantics, than as a common language.
- † Latour & Woolgar, *Laboratory Life* (1979), rank statements from speculation (Type 1) to taken-for-granted fact (Type 5). A statement becomes a "fact" as its modalities, qualifiers and authorship are stripped away — [Princeton UP](https://press.princeton.edu/books/paperback/9780691028323/laboratory-life).
  - Inference: this directly speaks to the belief cloud's fact/open partition. It warns that extracting a bare claim from a paper mimics the fact-making process, and can launder hedged claims into facts unless hedges and modality are preserved.
- † Leonelli and data journeys:
  - *Data-Centric Biology* (2016) studies how biological databases decontextualise data for sharing and then require *recontextualisation* (metadata, provenance, curators' judgment) for reuse — [Leonelli 2016, U Chicago Press](https://doi.org/10.7208/chicago/9780226416502.001.0001).
  - The open-access *Data Journeys in the Sciences* develops "data journeys": data change meaning and evidential value as they move across sites — [Leonelli & Tempini (eds.) 2020, Springer](https://doi.org/10.1007/978-3-030-37177-7).
- † Cartwright & Hardie: evidence that an intervention "worked there" does not license "it will work here" without evidence about the causal structure and support factors in the new setting — [Evidence-Based Policy (OUP 2012)](https://doi.org/10.1093/acprof:osobl/9780199841608.001.0001).
  - Inference: causal-claim nodes need scope and population qualifiers. Treating them as context-free edges is exactly what this critique targets.
- † Hutchins and Polanyi (see Q2): much know-how lives in practices and tools, not in text. So a corpus-derived graph is structurally blind to tacit knowledge — [Wikipedia: Tacit knowledge](https://en.wikipedia.org/wiki/Tacit_knowledge).
- Empirical support for the critique:
  - Greenberg's "invention" (citing content while claiming a different meaning) — [PubMed 19622839](https://pubmed.ncbi.nlm.nih.gov/19622839/)
  - Trinquart et al.'s finding that 66% of a contested literature is commentary — [OUP](https://academic.oup.com/ije/article/45/1/251/2363485)
  - Both show that claims cited out of their original context drift in meaning, so extracted claims cannot simply be taken at face value.
- Even sympathetic critics of computational metaknowledge call its tools "fairly blunt" — [Neal 2016 commentary, IJE (Warwick copy)](https://text.www2.warwick.ac.uk/fac/sci/med/staff/cappuccio/who/whl_video/int._j._epidemiol.-2016-neal-ije_dyw005.pdf).
- Physics Today reports that the canon-ossification mechanism does not hold in physics, which illustrates that field-specific practices limit global generalisations — [Physics Today](https://physicstoday.aip.org/editorial/its-all-too-much).

### Inferences
- The critiques do not imply that a global graph is incoherent. They imply it must be a *federated, pluralist* structure. Design implications:
  - store claims with their source wording, hedges/modality, population, setting and method
  - allow contradictory claims to coexist
  - represent community-specific ontologies with explicit cross-walks (a trading zone)
  - keep "fact" status as a computed, revisable attribute rather than a primitive
- This is also the most natural way to extend the belief cloud's binary partition into the "much more complete" version.

### Gaps
- I did not find a published critique aimed specifically at LLM-based claim extraction into global scientific knowledge graphs in 2024–26. That topic overlaps the LLM-methods researcher's scope and should be checked there.
- I did not retrieve the texts of Kuhn, Galison, Latour & Woolgar, Leonelli or Cartwright this session (all marked †). Their characterisations above are standard readings, but they should be confirmed before quoting them.
