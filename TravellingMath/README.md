# Travelling Mathematical Models: Mapping Interdisciplinary Diffusion of Scientific Knowledge

**Status:** Exploratory research proposal / pilot protocol  
**Study period:** 1980–2026  
**Primary data source:** OpenAlex; complementary source: Dimensions.ai; Other sources: arxiv.org and biorxiv.org

## 1. Background and motivation

Mathematical models are frequently reused and adapted across scientific disciplines. Existing research on computational templates, model templates, scientometrics and scientific innovation provides a foundation for investigating this phenomenon. However, cross-disciplinary citations, mathematical similarity, actual model adoption and documented intellectual transfer are distinct phenomena.

This project proposes a comparative longitudinal mapping of selected mathematical model families. It can be undertaken independently of the MetaScience platform, while providing empirical evidence relevant to its development.

The proposed research gap is provisional: a systematic literature review is needed to establish whether comparable longitudinal studies already exist.

## 2. Research questions

1. How has the disciplinary distribution of literature associated with selected mathematical models changed over time?
2. Is model-related research becoming more disciplinary diverse, after accounting for publication growth?
3. Which fields exhibit increasing normalized prevalence of particular models?
4. How do diffusion trajectories differ between model families?
5. To what extent do keyword searches and citation searches miss documented model applications and transfers?
6. Can AI-assisted or equation-based retrieval recover scientifically meaningful connections missed by conventional methods?

Questions 1–4 constitute the initial aggregate-data pilot; questions 5–6 require subsequent publication-level validation.

## 3. Model selection and search strategy

Start with Ising and Lotka–Volterra to validate the methodology, then expand to all four families.

| Model family | Narrow search | Expanded search |
|---|---|---|
| Ising | `"Ising model"` | `"Ising model" OR "Ising-type model" OR "kinetic Ising"` |
| Lotka–Volterra | `"Lotka-Volterra"` | `"Lotka-Volterra" OR "Lotka Volterra"` |
| Percolation | `"percolation theory"` | `"percolation theory" OR "bond percolation" OR "site percolation"` |
| Reaction–diffusion | `"reaction-diffusion"` | `"reaction-diffusion" OR "Turing instability" OR "Turing pattern"` |

These are candidate queries, not validated definitions of model families. Expanded queries should be tested for precision, spelling variants, punctuation handling and conceptual scope. Related formulations are not automatically equivalent.

Compare title-only, title/abstract/keyword and, where available, full-text retrieval. The primary analysis should use a consistent title/abstract/keyword search. Record exact queries, search dates, database versions or snapshots when available, and document-type filters.

## 4. Data sources and collection

- **OpenAlex:** primary automated aggregate retrieval via the [API](https://docs.openalex.org/). Group works by primary topic field, repeating queries for each model and year. Subfield analysis may be added as a sensitivity check.
- **Dimensions.ai:** independent comparison using Fields of Research (FoR) annotations; consider applying for [scientometric research access](https://www.dimensions.ai/scientometric-research/) to obtain API access. Limited UI exports can support validation rather than bulk collection.
- **Google Scholar:** supplementary manual historical searches; not a primary automated collection source.
- **Full-text publications:** validation of substantive model use, mathematical structure, assumptions and historical relationships.

OpenAlex and Dimensions use different classification systems. Cross-database comparisons require a documented category crosswalk and consistent counting rules. API access, query syntax, limits and costs must be confirmed before execution.

### 4.1 Aggregate data extraction

For each model and publication year, retrieve counts grouped by `primary_topic.field.id`. Retrieve corresponding counts of all works by year and field using identical eligibility filters, omitting only the model query.

For four models and 46 years, one search specification requires 184 model queries plus 46 baseline queries (230 total), excluding retries, pagination and validation queries.

Suggested data structure:

| Column | Description |
|---|---|
| `model_id` | Model family identifier |
| `query_id` | Search specification identifier |
| `year` | Publication year |
| `field_id` | Stable database field identifier |
| `field_name` | Field label |
| `model_count` | Number of matching eligible works |
| `field_total` | Number of all eligible works in field and year |
| `retrieved_at` | Retrieval timestamp |
| `source` | Bibliometric database |
| `status` | Successful, incomplete or failed retrieval |

Save raw JSON responses, processed CSV files, query parameters and error logs. Check grouping completeness and compare grouped counts against returned totals. Preserve unclassified works separately. Distinguish genuine zero counts from missing or failed queries; do not silently replace missing data with zeros.

### 4.2 Counting rules

Use one primary field per publication for the main OpenAlex analysis to avoid double-counting. For a sensitivity analysis using multiple assignments, fractional counting can allocate a work with $k$ distinct fields a weight of $1/k$ in each field. Apply identical rules to numerators and denominators.

Use a fixed set of $K$ eligible fields throughout. Exclude unclassified works from disciplinary diversity calculations and report their share separately. Include zero-count eligible fields in the fixed taxonomy.

## 5. Quantitative methods and formulas

Let $m$ denote a model family, $f$ a research field, $t$ a publication year or period, and $K$ the fixed number of eligible fields.

- $n_{mft}$: number of eligible publications matching model $m$ in field $f$ and period $t$.
- $N_{ft}$: total eligible publications in field $f$ and period $t$.
- $n_{mt}=\sum_{f=1}^{K}n_{mft}$: total classified model-related publications.

### 5.1 Publication volume and disciplinary shares

$$
p_{mft}=\frac{n_{mft}}{n_{mt}}
$$

The share of model-related publications assigned to each field measures disciplinary composition. Calculate only when $n_{mt}>0$.

### 5.2 Disciplinary breadth

$$
B_{mt}=\sum_{f=1}^{K}\mathbf{1}(n_{mft}>0)
$$

Optionally use a prespecified minimum count threshold to reduce sensitivity to isolated matches. Breadth is sensitive to sample size and publication growth.

### 5.3 Share outside the original scientific context

Define a historically justified set of source fields $O_m$ for each model, allowing multiple origins.

$$
S_{mt}=1-\sum_{f\in O_m}p_{mft}
$$

This measures representation outside the chosen source fields, not proven transfer. Report sensitivity to alternative source-field definitions.

### 5.4 Shannon disciplinary entropy

$$
H_{mt}=-\sum_{f=1}^{K}p_{mft}\ln(p_{mft})
$$

Use the convention $0\ln 0=0$. Higher entropy indicates a more even distribution across fields.

Normalized Shannon entropy:

$$
H^{\mathrm{norm}}_{mt}=\frac{H_{mt}}{\ln K}
$$

The normalized measure ranges from 0 to 1 for $K>1$. Use the same fixed taxonomy across periods and models. Normalization by $\ln K$ does not correct small-sample bias or changing field sizes.

### 5.5 Effective number of disciplines

$$
D_{mt}=\exp(H_{mt})
$$

This is the equivalent number of equally represented fields. For example, $D=4$ represents the diversity of four equally represented fields.

### 5.6 Field-normalized model prevalence

$$
A_{mft}=10^4\frac{n_{mft}}{N_{ft}}
$$

This is the number of model-related publications per 10,000 eligible publications in field $f$ and period $t$. It controls for growth in the overall publication volume of the field. It is undefined when $N_{ft}=0$.

For example, 50 matches among 20,000 publications and 250 matches among 100,000 publications both yield 25 matches per 10,000, despite a fivefold increase in absolute counts.

### 5.7 Optional: relative disciplinary specialization

An additional proposed indicator compares a model's prevalence in a field with its prevalence across all classified fields:

$$
R_{mft}=\frac{n_{mft}/N_{ft}}{n_{mt}/\sum_{j=1}^{K}N_{jt}}
$$

Values above 1 indicate overrepresentation relative to the overall publication baseline; values below 1 indicate underrepresentation. Undefined denominators must be handled explicitly.

### 5.8 Optional: Rao–Stirling diversity

$$
Q_{mt}=\sum_{i=1}^{K}\sum_{j=1}^{K}p_{mit}p_{mjt}d_{ij}
$$

Here $d_{ij}$ is a documented cognitive distance between fields, with $d_{ii}=0$. For example, distances could be estimated from citation-profile similarities. A fixed distance matrix supports longitudinal comparability. This extension requires additional data and is not necessary for the first pilot.

### 5.9 Temporal aggregation and comparison

Collect annual counts and present five-year periods where annual counts are sparse. For each period, sum model counts and baseline counts before calculating shares, prevalence and diversity. Do not average annual ratios without a justified weighting scheme. Clearly label partial periods (e.g., 2025 if using calendar-aligned five-year bins beginning in 1980).

Compare absolute growth, disciplinary composition, diversity and normalized prevalence together. Use descriptive trends initially; formal trend models and uncertainty estimates can follow after evaluating search and classification error. An increase in entropy alone does not establish increasing intellectual transfer.

## 6. Validation and model genealogy

Select a stratified sample of approximately 100–200 full-text papers, covering models, fields, periods and retrieval strategies. This is an exploratory target, not a statistical power calculation.

Code substantive model use separately from historical provenance:

| Dimension | Example coding categories |
|---|---|
| Type of use | Incidental mention; review/comparison; substantive application; methodological development; unclear |
| Mathematical relationship | Original formulation; variant; demonstrated equivalence; superficial similarity; unclear |
| Historical provenance | Documented borrowing; plausible but unconfirmed connection; evidence of independent development; unknown |

Record evidence, citations, relevant equations, changes in assumptions and the rationale for each classification. Where practical, use independent reviewers and report agreement and adjudication procedures.

Compare keyword, founding-citation and AI-assisted/structural retrieval against a manually validated reference set. Precision can be estimated from sampled retrieved records; recall requires an independently constructed reference set and cannot be inferred from retrieved hits alone.

$$
\mathrm{Precision}=\frac{TP}{TP+FP}
$$

$$
\mathrm{Recall}=\frac{TP}{TP+FN}
$$

Any recall estimate is relative to the reference set unless the complete population of relevant applications is known.

Reconstruct selected genealogies only where evidence supports relationships. Distinguish dated publication sequences from documented transmission pathways. Aggregate field counts alone cannot identify who transferred a model, how it changed, or whether borrowing occurred.

## 7. Planned outputs

1. Annual publication-count trajectories by model and discipline.
2. Stacked area or bar charts of changing disciplinary shares.
3. Comparative Shannon entropy and effective-discipline trajectories.
4. Field-by-period heatmaps of normalized model prevalence.
5. Selected evidence-backed citation networks and model genealogies (second stage).
6. Reusable dataset, search protocol, analysis scripts and validation codebook.

## 8. Limitations and sensitivity analyses

- Keyword matching measures model-related literature, not necessarily actual applications.
- Models may be used without their original names or founding citations (obliteration by incorporation).
- Historical database and abstract coverage vary over time and between disciplines.
- Automated field annotations are imperfect; taxonomies differ across databases.
- Small counts inflate uncertainty and can affect observed breadth and entropy.
- Model identity and boundaries require explicit definitions; mathematical equivalence does not imply historical transmission.
- Publication growth and changing disciplinary sizes must be considered alongside diversity indicators.
- Repeat analyses using narrow/expanded searches, alternative classification levels, consistent document types and periods with adequate metadata coverage.

## 9. Relation to MetaScience

The pilot tests whether conventional bibliometric methods can describe disciplinary distributions of selected model families. A subsequent validated retrieval comparison can investigate whether model-centred or AI-assisted approaches recover meaningful connections missed by these methods. Predicting new, scientifically valid transfers is a separate and more demanding research objective.

## 10. Indicative literature and resources

The following are starting points from the preceding proposal discussion, not an exhaustive or newly verified bibliography.

- Porter, A. L., & Rafols, I. (2009). *Is science becoming more interdisciplinary? Measuring and mapping six research fields over time*. Scientometrics.
- Herfeld, C., & Doehne, M. (2019). *The diffusion of scientific innovations: A role typology*. Studies in History and Philosophy of Science Part A.
- Knuuttila, T., & Loettgers, A. (2016). *Model templates within and between disciplines: from magnets to gases – and socio-economic systems*. European Journal for Philosophy of Science.
- Noichl, M. (2023). *How localized are computational templates? A machine learning approach*. Synthese.
   - https://github.com/MNoichl/comp_templates
- Knuuttila, T., & Loettgers, A. (2023). *Model templates: transdisciplinary application and entanglement*. Synthese.
- Zhou, H., & Jia, G. (2026). *Mechanism-centric cross-domain retrieval for scientific discovery: LLM agents for structural isomorphism beyond semantic similarity*. Knowledge-Based Systems. https://doi.org/10.1016/j.knosys.2026.116667 
- [OpenAlex documentation](https://docs.openalex.org/)
- [Dimensions DSL documentation](https://docs.dimensions.ai/dsl/)
- [Dimensions scientometric research access](https://www.dimensions.ai/scientometric-research/)

## 11. Other studies on interdisciplinary and knowledge diffusion, scientific knowledge graphs and mathematical model transfer.

Zhou, H. & Jia, G. (2026). Mechanism-centric cross-domain retrieval for scientific discovery: LLM agents for structural isomorphism beyond semantic similarity. Knowledge-Based Systems, 351, 116667. Publication.


Ding K, Zhu Z, Tang Y, Feng K, Zhuang X, Wang H, Yang Y, Du H, Ni Z, Wang S, Fan X, Xing H, Bai L, Liu Q, Wang H, Zhang Q, Chen H. Bridging data and discovery: a survey on knowledge graphs in AI for science. Natl Sci Rev. 2026 Mar 5;13(8):nwag140. doi: 10.1093/nsr/nwag140. PMID: 42109305; PMCID: PMC13154823.

Zhuang X, Zhou C, Feng K, Zhu Z, Gao Y, Zhong Y, Zhang Y, Huang J, Ding K, Bai L, Wang H. Embodied Science: Closing the Discovery Loop with Agentic Embodied AI. arXiv preprint arXiv:2603.19782. 2026 Mar 20.

Obayashi S, Kawagoe Y, Komatsu K, Okabe T. Knowledge Manifold Optimization for Scientific Discovery. arXiv preprint arXiv:2610.25662. 2026 Oct 19.


Hakkak AA, Wiberg A, Tarkian M. From Natural Language to Executable Optimization Workflows: A Knowledge-Graph-Driven Framework for Multidisciplinary Optimization. InMATEC Web of Conferences 2026 (Vol. 422, p. 03013). EDP Sciences.

Researchers can now use AI to identify mathematical methods and approaches from neighbouring disciplines that they might not otherwise have encountered. 
The recent example of mathematician [Ernest Ryu using GPT-5 in mathematical research](https://openai.com/index/gpt-5-mathematical-discovery/) illustrates this possibility.


## 12. Pilot completion criteria

The initial pilot is complete when the aggregate dataset can be reproduced, query failures and missing classifications are documented, at least two model families have been compared, and the principal trends have been evaluated against search and normalization choices. Expansion to four models and publication-level validation should follow if the pilot is informative.

**Status of evidence:** This document specifies proposed methods; API queries are yet to be validated.
