# Scientific publication as directed cognitive externalization

**Research discussion note · 28 November 2026**

Connecting George Chkareuli’s *Directed Externalization and Internal World-Modeling: A Thermodynamic Framework for Advanced Cognition* with Irene S. Gabashvili’s *When Technology Outruns Science: A Scientometric Analysis of Large Language Model Evaluations*.

## 1. Common ground

Scientific publications, datasets, code and benchmarks are durable external structures that can preserve knowledge and reduce repeated intellectual work. Their construction takes time and resources, while the environment in which they are useful continues to change. This suggests a question common to both papers:

**What happens when the useful lifetime of an externalized cognitive artifact becomes comparable to the time required to produce it?**

Chkareuli’s Section 3.3 provides a payoff criterion, $Kh<\Delta c$, where $K$ is construction cost, $h$ is a per-use termination hazard and $\Delta c$ is net saving per use. Environmental change and obsolescence are explicitly included among termination hazards. Scientific dissemination offers a domain in which the timing of externalization and technological change can be measured at scale.

This is an extension of the payoff mechanism, not a direct test of the physical dissipation mechanism in Box 1. A paper is an external cognitive artifact; publication dates alone do not demonstrate model-guided control of entropy flows.

## 2. Preliminary empirical result: technological timescale mismatch

Define the technological timescale ratio as

$$R=\frac{t_{publication}-t_{release}}{t_{successor}-t_{release}}.$$

A ratio of 1 denotes publication on the successor release date; values greater than 1 indicate publication after that date. The denominator is an observed release-to-successor interval, not a measured useful lifetime. The ratio is neither a count of generations nor a measure of scientific value.

The corrected scientometric cohort contains 1,845 publication events, of which 1,809 have qualifying dated successors. Recalculation from the event-level cohort gives:

| Publication year | Events | Median successor interval (days) | Median R |
|---|---:|---:|---:|
| 2023 | 190 | 104 | 1.67 |
| 2024 | 489 | 237 | 2.32 |
| 2025 | 419 | 237 | 2.14 |
| 2026* | 711 | 141 | 3.99 |

![Annual median technological timescale ratio](figures/timescale_ratio.png)

*Figure 1. Event-weighted medians; 2026 is partial, through 28 November. The dashed line denotes successor release. Descriptive results, without inferential confidence intervals.*

The median ratio rose by approximately 86% between 2025 and 2026, even though median publication age declined in the full primary cohort. Within search-derived records alone the ratio rose from 1.76 (n=292) to 3.96 (n=703). This suggests that calendar-time age and relative technological age capture different aspects of dissemination.

| Format | Events | Median R |
|---|---:|---:|
| Journal article | 1,593 | 3.04 |
| Conference proceeding | 76 | 2.71 |
| Preprint | 137 | 1.35 |
| Book chapter | 3 | 1.22 |

The lower ratio for preprints motivates a test of adaptive dissemination choices; it does not establish that faster turnover causes preprinting.

## 3. Extend the payoff model to include construction time

Suppose relevance begins to decay at the start of a project (or another explicitly defined origin), with constant hazard $\eta$ per unit calendar time. Let $D$ be the time before dissemination and $b$ the benefit per unit time conditional on continued usefulness. In a simplified irreversible-loss model with fixed upfront cost $K$ and no financial discounting,

$$B(D)=\int_D^\infty b e^{-\eta t}\,dt=\frac{b}{\eta}e^{-\eta D}.$$

The expected payoff is positive when

$$K<\frac{b}{\eta}e^{-\eta D}.$$

![Theoretical payoff decay](figures/payoff_decay.png)

*Figure 2. Illustrative benefit retained relative to immediate dissemination, for three hypothetical useful-life half-lives. These curves are not fitted to the publication data.*

The exponential factor is a survival penalty during construction. The model suggests that early, lightweight dissemination may outperform slower, more elaborate externalization when relevance decays quickly. For example, compare an early artifact and a conventional paper using their own costs, delays, and reuse benefits; early release is not automatically optimal if certification improves reliability or reuse sufficiently.

The assumptions matter: scientific artifacts can retain historical value, improve through revision, or become useful again. Successor release is not equivalent to irreversible loss of usefulness, and the observed release-to-publication interval is not necessarily construction duration. Estimating this model requires independent measures of benefit and cost.

## 4. Testable research directions

| Hypothesis | Prediction and proposed analysis | Data needed |
|---|---|---|
| Adaptive externalization | Faster **anticipated** turnover increases probability of preprint-first dissemination; logistic or event-history model | Linked preprint/journal versions, release history known at study time |
| Durability and payoff | Task-specific reuse declines more rapidly after successor release; compare age-adjusted citation/reuse trajectories | Citation dates, citing contexts, reuse indicators |
| Amortization | Reusable evaluation infrastructure lowers incremental effort or time for evaluating subsequent models | Benchmark repositories, model evaluation logs, labor/compute estimates |
| Physical feasibility | Binding local thermal constraints favor shifting load when remote capacity is available, even at higher total energy | Workload, power, temperature, cooling capacity and task performance measurements |

### Recommended first study: adaptive dissemination

Link versions of the same investigation and define whether its first public appearance was a preprint. Estimate turnover using only releases known before the dissemination decision, not the eventual successor date. Fit a logistic model with year, discipline, model family, retrieval source and methodological characteristics. A positive turnover coefficient would support the proposed adaptation, subject to confounding and selection. A null or negative association would challenge this particular prediction. A representative sampling frame is needed for estimating format choice; the existing corpus is not a census.

### Recommended second study: quantify reuse and amortization

Use DOI-linked citation histories to compare changes in reuse around successor release with similarly aged papers whose successor has not yet appeared. Model citation counts with exposure time, publication age, calendar time and lineage; where possible, distinguish current model-selection use from methodological or historical citation. Test whether code, datasets and reusable protocols moderate the association. An important alternative explanation is that successor releases attract renewed attention to earlier work.

For a more direct payoff test, study recurring benchmark evaluations: estimate the upfront cost of creating a reusable pipeline, incremental cost per evaluation, maintenance cost and reuse horizon independently. Predict the crossover at which the pipeline pays off, then compare with held-out evaluations. Compare against ordinary investment/payback models to establish whether the proposed framework adds explanatory value.

### Direct test of the thermodynamic mechanism

Data-center or robotic workload traces may be suitable if they include independently measured local and environmental cooling capacity, relocation decisions, total power and equivalent task performance. Test whether binding local limits predict relocation, and whether limiting outer capacity removes the feasibility advantage. Compare against standard thermal-aware scheduling and constrained optimization. Observational traces may be insufficient if the binding constraints or alternative strategies are unobserved; controlled experiments would then be necessary.

## 5. Statistical safeguards

- The 1,809 events represent 177 distinct selected-model/release/successor-date combinations. Account for repeated lineages and linked study versions, rather than treating all observations as independent.
- Repeat the ratio analysis with equal weighting of distinct model transitions, alternative lineage definitions and common sampling windows; very short successor intervals can produce large ratios.
- Account for incomplete follow-up and selection into the subset with resolved successors. Use right-censoring for unreleased successors in prospective survival analyses.
- Separate time since model release from research duration and publication delay. Evaluation start/end dates are largely unavailable in the present dataset.
- Do not interpret citations as direct utility, or successor availability as loss of validity. Estimate construction costs, reuse benefits and hazards independently of the behavior being explained.

## 6. Data and resources

- [Scientometrics repository](https://github.com/Aurametrix/Scientometrics) — curated publication dataset and analytical scripts; planned public filenames: [papers.csv](https://github.com/Aurametrix/Scientometrics/blob/main/papers.csv) and [recompute.py](https://github.com/Aurametrix/Scientometrics/blob/main/recompute.py).
- [OpenAlex](https://openalex.org/) — candidate source for DOI-linked bibliographic and citation data.
- [Semantic Scholar API](https://www.semanticscholar.org/product/api) — candidate source for citation relationships and metadata.
- [Cognitive offloading study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9288568/) — candidate experimental evidence for the cognitive payoff component.

The external resources are proposed starting points; their suitability and coverage have not been independently audited for this note.

The two figures can be regenerated with [reproduce_figures.py](reproduce_figures.py), using the analytical cohort CSV produced in the previous manuscript reanalysis (columns `r`, `o`, `s`, `succ`). Run `python reproduce_figures.py path/to/recomputed_cohort.csv` with Python, pandas, NumPy and Matplotlib installed. The raw publication dataset is not bundled here.

## Proposed joint research direction

**The Shrinking Payoff Horizon of Scientific Communication: Technological Turnover and Cognitive Externalization**

The empirical contribution would be to quantify the mismatch between dissemination and technological turnover, then test whether externalization choices and subsequent reuse respond to independently measured changes in expected payoff. The theoretical contribution would be to account explicitly for environmental change during construction of an external artifact. This would test a domain-specific extension of the framework rather than claim proof of its general thermodynamic hypothesis.
