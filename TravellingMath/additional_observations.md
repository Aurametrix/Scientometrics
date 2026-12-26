# Traveling mathematics and directed cognitive externalization

**Companion research discussion to `results.md` · 25 December 2026**

This note connects the 50-model OpenAlex analysis, the Dimensions.AI Aitchison comparison, *Scientific publication as directed cognitive externalization* (28 November), and the November 29 sensitivity analysis of *When Technology Outruns Science*. It separates descriptive findings from theoretical extensions and proposed tests. It does not claim that AI caused the observed changes.

## 1. Central synthesis: scientific productivity is not the same as scientific progress

The most interesting question is not whether AI makes scientists publish more, but whether it reduces the time and effort needed to find, transfer, adapt and validate useful knowledge. Mathematical abstractions are especially promising external cognitive artifacts because they can be reused across problems and disciplines, potentially long after their initial construction. A specific implementation or benchmark result may have a much shorter practical reuse horizon. This is a hypothesis about different timescales, not a measured universal distinction: mathematical assumptions can become inappropriate, and old technological evaluations can retain historical or methodological value.

The existing projects measure complementary aspects of this process:

| Project | Observable | Interpretation and limit |
|---|---|---|
| Traveling mathematics | Model-mention prevalence, effective diversity, JSD | Diffusion and redistribution proxies, not demonstrated applications or transfer |
| LLM scientometrics | Release-to-publication age and successor intervals | Responsiveness relative to technological turnover, not actual research duration |
| Directed externalization | Construction cost, reuse savings, termination hazard | Proposed payoff mechanism, requiring independent measurements |
| Dimensions comparison | Within-database normalized prevalence and rarefied field richness | Independent corroboration of Aitchison trends, not identical search cohorts |

## 2. What the expanded sample contributes

The current pooled comparison contains 50 search-defined categories across 26 classified fields. Between 2015–2019 and 2020–2024, 34 increased in effective diversity and 16 decreased; 27 increased by more than 0.5 effective disciplines. These are descriptive results for a selected set of overlapping methods, not a random sample of mathematics. They are not 50 statistically independent trials.

The new categories broaden the conceptual spectrum beyond statistical and machine-learning tools to dynamical systems, inference, control and decision processes.

| Case | Prevalence ratio | Change in effective disciplines | Normalized JSD | Interpretation to investigate |
|---|---:|---:|---:|---|
| Aitchison geometry | 3.990 | −1.402 | 0.164 | Redistribution toward biological research |
| Shapley value analysis | 4.466 | +2.673 | 0.170 | Redistribution and broadening toward computer science |
| SIR compartmental models | 3.370 | −1.125 | 0.034 | Problem-driven mobilization, potentially pandemic-related |
| Markov decision processes | 2.360 | −0.963 | 0.010 | Concentrated growth in established applications |
| Graph/network dynamics | 1.589 | +1.010 | 0.009 | Growth with broadening |
| Bayesian hierarchical models | 1.446 | +0.537 | 0.015 | Broadening and shift in leading field |
| Agent-based models | 1.417 | +0.438 | 0.009 | Moderate broadening |
| Kalman filter | 1.411 | −0.199 | 0.004 | Established framework, stable disciplinary profile |
| Diffusion–advection models | 1.235 | −0.313 | 0.003 | Growth with slight concentration |

Ratios use pooled prevalence per 10,000 classified works; JSD values are rounded. Source: `results.md`, sections 3–6 and 11. Dominant-field changes are not evidence of a causal transfer path. The SIR query is classified predominantly in Mathematics in this dataset; do not infer a medical-field shift without article-level validation.

Kalman filtering is particularly useful as a comparison case: 110,055 classified matches in 2020–2024, sixth by volume, but very little redistribution. Its equal-field diversity increases slightly (10.564 to 10.697) while ordinary diversity decreases (6.036 to 5.836). Aitchison offers a stronger version of this distinction: ordinary diversity falls from 10.758 to 9.356 while adjusted diversity rises from 8.142 to 12.712. A method can become relatively more evenly prevalent across fields while its absolute publication mass becomes concentrated in large or fast-growing application areas.

## 3. A taxonomy of traveling mathematics

Separate at least four axes: prevalence growth, effective disciplinary diversity, redistribution, and transfer latency. A fifth axis should capture verified reuse or performance benefit. The first three are available from current counts; the last two require new evidence.

Possible trajectories include growth with broadening (graph/network dynamics), growth with concentration (SIR), large redistribution with declining ordinary diversity (Aitchison), large redistribution with increasing diversity (Shapley), and growth with a stable disciplinary profile (Kalman). These categories are illustrative, not mutually exclusive clusters or empirically established mechanisms.

An important next step is to distinguish *horizontal* transfer between unrelated fields from *vertical* reuse across successive technologies within a field. For example, a reusable mathematical estimator can be adapted to new sensor systems without changing discipline. Both may amortize initial intellectual effort, but only the former is captured by cross-field redistribution. Conversely, a high JSD can arise without any transfer, simply because one existing application grows rapidly.

## 4. From externalization payoff to cross-disciplinary reuse

The November 28 note connects Chkareuli's directed externalization criterion $Kh<\Delta c$ (construction cost $K$, per-use termination hazard $h$, net saving per use $\Delta c$) with dissemination delay. In its simplified calendar-time formulation, conditional benefit per unit time is $b$, relevance decays at constant hazard $\eta$, and dissemination occurs after delay $D$:

$$B(D)=\int_D^\infty b e^{-\eta t}dt=\frac{b}{\eta}e^{-\eta D},\qquad B(D)>K.$$

This is an extension of the payoff mechanism, not a direct test of the thermodynamic entropy-flow mechanism. The per-use hazard and calendar-time hazard have different units and should not be equated without a use-rate model.

For a reusable mathematical method $m$, propose a field-specific extension:

$$V_m= -K_m+\sum_f\left[\frac{b_{mf}}{\eta_{mf}}e^{-\eta_{mf}\tau_{mf}}-C_{mf}\right].$$

Here $K_m$ is initial construction cost, $C_{mf}$ the incremental expected adaptation cost, $b_{mf}$ net benefit per unit time while useful, $\tau_{mf}$ delay from a specified origin to dissemination or usable adaptation, and $\eta_{mf}>0$ the field-specific obsolescence hazard. All costs and benefits must be expressed in common units. The expression assumes additive benefits, no financial discounting, no revival, and costs already expressed as expected values at the origin. It is a proposed model, not fitted to the bibliometric counts. Avoid double counting shared applications or savings.

Reducing an adaptation delay by $\delta$ multiplies that field's expected gross benefit by $e^{\eta_{mf}\delta}$, all else equal. This makes time savings especially consequential in rapidly changing environments, although absolute benefits depend on the other parameters. Lowering adaptation cost can also make previously uneconomic applications feasible. For durable abstractions with very low hazard, a finite horizon $T$ is more defensible: replace the benefit term with $b(e^{-\eta\tau}-e^{-\eta T})/\eta$ for $T>\tau$, which tends to $b(T-\tau)$ as $\eta$ tends to zero.

A further extension would allow uncertain success probabilities, maintenance costs, reusable software and interaction effects. AI assistance may reduce search and adaptation effort but increase validation costs through plausible yet invalid analogies. The relevant endpoint is net validated benefit, not number of suggestions.

## 5. Connecting to the LLM timescale mismatch

The November 28 note defines $R=(t_{publication}-t_{release})/(t_{successor}-t_{release})$. The median was 1.67, 2.32, 2.14 and 3.99 for 2023–2026 respectively (2026 through November 28); 1,809 of 1,845 events had qualifying successors. The 2026 increase occurred despite declining median calendar-time publication age in the full primary cohort. This motivates separating faster scientific dissemination from faster technological turnover. $R$ is not a generation count or an estimate of useful lifetime.

The November 29 sensitivity analysis further reports that the initial-age component accounts for 83.9–84.9% of the mean age gap across tested scenarios (primary 84.3%), and adjusted preprint differences range from about −104 to −109 days. These estimates are robust to the tested negative-receipt-age handling, not to every possible confounder. Release, receipt and online dates do not identify when experiments actually started, ended, or when a model entered a revision.

A useful joint research question is whether reusable mathematical methods, benchmark pipelines and modular evaluation protocols reduce the incremental time required to respond to new technologies. Compare otherwise similar projects using reusable versus bespoke pipelines, controlling for task complexity, lineage, team and calendar period. Measure actual labor and compute, not merely publication age. Link preprint and journal versions, account for selection and censoring, and use anticipated turnover known at decision time rather than future successor dates.

## 6. Database growth versus scientific growth

The supplied OpenAlex all-work baseline grows from 10.98 million in 2024 to 20.94 million in 2026 (+90.7%); Dimensions rises from 8.32 to 9.12 million (+9.6%). OpenAlex unknown-field share rises from 5.16% to 18.49%. Exploratory segmented regressions favor a post-2024 breakpoint for OpenAlex in recent windows, but not for Dimensions over 2000–2026 or 2010–2026. Longer historical windows yield different breakpoints; the recent break has only two post-break observations. Dimensions is not a matched control, and 2026 counts remain provisional.

The [Walden launch announcement](https://blog.openalex.org/openalex-rewrite-walden-launch/) and [OpenAlex corpus documentation](https://help.openalex.org/data/works/corpus/) are useful starting points for investigating coverage changes. The previous report notes that expansion records are excluded by default; the supplied cached baselines cannot establish the cause or magnitude of any specific coverage mechanism. These links are retained from `results.md`, not newly audited for this note.

A simplified measurement model is $N^{obs}_{d,m,t}=q_{d,m,t}N^{true}_{m,t}$, giving $P^{obs}_{d,m,t}=P^{true}_{m,t}q_{d,m,t}/q_{d,t}$. Here $q$ is retrieval/coverage probability; this formulation assumes negligible false positives and consistent definitions. In practice an additive false-positive component and classification error may also matter. Ordinary normalization removes only common proportional changes.

Recommended audit: compare snapshots for identical publication years, match document types and stable journals, restrict to DOI-bearing articles/reviews and title/abstract matches, and apply identical eligibility to numerator and denominator. Record corpus selection, retrieval timestamps and exact queries. Distinguish additions of older works, newly published works, metadata recovery, reclassification and duplicate handling. Fit alternative breakpoint models including no break, multiple breaks and predefined intervention dates; use residual diagnostics, uncertainty intervals and sensitivity to partial years. A database-specific discontinuity is not a causal estimate of AI productivity.

## 7. Aitchison: independent corroboration and sample-size adjustment

Dimensions Aitchison-related prevalence rises from 21.17 per million publications in 2019 to 151.08 in 2026, a 7.14-fold increase. Its specialized field richness rises from 38 in 2015 to 130 in 2026, but expected richness in a sample of 63 publications is 38.00 and 38.26 respectively. Broad-field effective diversity falls from 9.68 in 2019 to 6.63 in 2024, then recovers to 7.56 in 2026. These observations corroborate increasing relative prominence and concentration in some applications, not necessarily a growing diversity of the typical small sample.

The rarefaction formula is $E[B_m]=\sum_f[1-\binom{N-n_f}{m}/\binom{N}{m}]$, valid for marginal counts of distinct publications assigned to each field, even with overlapping assignments. It estimates expected richness, not its variance (which requires joint assignments). Repeat at multiple common sample sizes, separate broad and specialized taxonomies and assess missing classifications. Dimensions and OpenAlex search cohorts and classifications differ; their diversity values should not be directly pooled.

The biological/microbiome interpretation is a plausible historical explanation requiring article-level evidence. Aitchison geometry, compositional data analysis, centered and isometric log-ratio transformations may overlap, but their different growth rates motivate studying selective adoption of components of a mathematical framework. Cite verified transfer papers rather than attributing the change to a particular discipline or AI without evidence.

## 8. Testable hypotheses and falsification criteria

| Hypothesis | Primary observable | What would weaken it? |
|---|---|---|
| H1: AI assists cross-domain mathematical discovery | Time to first validated match, precision of proposed matches | No improvement or more invalid matches at equivalent effort |
| H2: AI reduces adaptation costs | Labor/compute to reach predefined performance and correctness | Savings vanish after validation and debugging costs |
| H3: reusable artifacts amortize work across technologies | Incremental cost and delay per subsequent evaluation | Maintenance costs offset reuse savings |
| H4: anticipated turnover favors earlier dissemination | Probability of preprint-first release in linked studies | Null or negative association after credible controls |
| H5: model diffusion accelerates beyond database growth | Sustained field-normalized adoption and validated transfer events in stable cohorts | Apparent change disappears after coverage and query controls |
| H6: durable abstractions have longer reuse horizons than specific implementations | Context-validated reuse survival, age-adjusted | Similar or reversed reuse trajectories |

These predictions distinguish the theory from a generic story that all changes are beneficial. Predefine effect sizes and endpoints. Bibliometric analysis can identify candidate cases, but causal inference requires credible comparison groups or experimental assignment.

## 9. Recommended experimental design: AI-assisted analogical matching

Create a benchmark of scientific problems from multiple fields with independently validated mathematical solutions. Hold out known pairings and include hard negatives (similar terminology but incompatible assumptions). Compare conventional literature search, AI-assisted search, and AI-assisted reasoning under matched time budgets. Optionally include a no-retrieval condition to separate retrieval from reasoning. Randomize problem assignment or use counterbalanced crossover with washout and distinct tasks; stratify by expertise and problem difficulty. Blind expert adjudicators to condition.

Primary endpoints: time to first correct and justified cross-domain match; proportion of problems with validated solutions within budget. Secondary endpoints: precision/recall, incorrect analogies, adaptation time, empirical performance, total labor/compute and reproducibility. Define success before the experiment and track censored tasks. Report uncertainty with participant- and task-level clustering or hierarchical models. Avoid contamination from known benchmark answers by constructing held-out or prospective tasks, documenting model versions and checking memorization. No need to claim AI invented the underlying mathematics.

A useful scoring rubric asks whether the suggested model preserves relevant variables, mathematical structure, assumptions, boundary conditions and identifiable parameters, and whether it improves performance against an appropriate baseline. A plausible analogy alone is insufficient.

## 10. Measuring transfer speed with longitudinal bibliometrics

Build a publication-level sample for Aitchison, Shapley, Kalman, SIR and graph/network dynamics, then broaden to other models. Classify matches as substantive applications, methodological extensions, background mentions or false positives. Extract dates, disciplines, citation paths, problem descriptions and validation evidence. Estimate time from a documented source application to a sustained target-field application; treat first observed mentions as interval-censored proxies, not invention dates. Define sustained appearance (e.g., minimum counts or rates over successive years) in advance and repeat with alternative thresholds.

For aggregate data, compute rolling-window prevalence, diversity, and JSD between adjacent equal-length windows; JSD per elapsed year is a descriptive redistribution-rate index, not a physical velocity or a direct transfer time. Use fixed-count or rarefied windows as a sensitivity check. Add a field-standardized baseline using fixed reference field weights to separate changing field sizes from within-field prevalence. Consider source-to-target citation flows and semantic evidence; no source-field direction is identifiable from JSD alone. Rao–Stirling diversity would require a defensible independent field-distance matrix.

For regression, model counts with field-year publication exposure (log offset), model and field effects, calendar trends and prespecified interactions; consider overdispersion, serial dependence, shared publications and query-specific error. Avoid treating post-2022 as synonymous with AI adoption; measure actual use, and use pretrend checks and plausible comparison groups where available. The 2025–2026 coverage break should be audited before inclusion in confirmatory trend tests.

## 11. Priority work plan and manuscript framing

1. Rebuild `results.md` and all figures using the now-supplied `model_counts_raw_50.csv` and validated matching field baselines. Confirm sparse zero handling, query success, duplicate keys, model IDs, baseline equality and retrieval-time mismatches. Verify the prior pooled results against the recalculation. The existing results report still has 44-model annual figures; this companion does not regenerate them.
2. Complete the OpenAlex coverage and document-type audit. Keep 2010–2024 as the primary pooled comparison until recent coverage is resolved; preserve 2025–2026 as descriptive data.
3. Validate a stratified article-level sample of the contrasting mathematical cases, including early low-count matches for modern methods. Establish query precision and investigate sensitivity to search wording.
4. Conduct a focused AI-assisted matching pilot with blinded validation and actual time/cost logs. This provides a direct test of the payoff extension rather than relying on publication proxies.
5. Link reusable evaluation infrastructure with the LLM timing study; compare incremental effort across successor evaluations and distinguish historical value from current applicability.

Suggested empirical manuscript title: **Cross-disciplinary diffusion of mathematical methods: longitudinal evidence from OpenAlex and Dimensions.** A broader conceptual companion could be titled **Traveling mathematics: directed cognitive externalization and scientific responsiveness in the age of AI.** Keep the empirical paper's claims descriptive and the theoretical extension explicitly labeled as such; the two can be integrated once direct validation is available.

Suggested discussion paragraph:

> Mathematical methods may function as durable external cognitive artifacts whose construction costs are amortized through reuse across problems, disciplines and technological generations. The observed heterogeneity in prevalence, diversity and disciplinary redistribution suggests that knowledge diffusion cannot be reduced to publication volume alone. Cross-database comparisons and sample-size-adjusted richness further distinguish bibliographic growth from changing patterns of mathematical application. A natural extension of directed externalization theory is to examine whether AI-assisted reasoning reduces the time and cost of identifying, adapting and validating useful abstractions. The present bibliometric evidence provides a descriptive baseline for such tests but does not establish AI-driven acceleration, causal transfer or the physical thermodynamic mechanism.

## 12. Source notes and limitations

- `results.md` (50-model pooled comparisons, sections 3–6, 9–14); `model_counts_raw_50.csv` (subsequently consolidated raw input; not recomputed in this companion).
- `scientific_externalization.zip` → `scientific_externalization/README.md`, sections 1–5: original payoff extension, technological ratio and proposed tests.
- `sensitivity_reproducibility_Nov29.zip` → `README.md`: receipt milestone sensitivity and limitations.
- `Pasted markdown.md`: prior 43-model report, including the six intermediate categories.
- Previously supplied Dimensions AIT tables and annual publication baselines, as summarized in `results.md`.

This note preserves the prior empirical results at report precision and adds theoretical reasoning, methodological suggestions and proposed experiments. No new statistical estimates, external literature review, or causal tests were performed for this companion. Publication counts are query matches; overlapping categories cannot be summed as unique publications. The selected methods are not representative of all mathematics. The new master raw dataset enables a complete recalculation but does not by itself update the existing figures. The strongest defensible conclusion is that prevalence, disciplinary diversification, redistribution and scientific responsiveness are distinct phenomena; the hypothesis that AI reduces validated knowledge-transfer costs remains to be tested.
