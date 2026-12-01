# Scientometrics

## When Technology Outruns Science: A Scientometric Analysis of Large Language Model Evaluations

**Irene S. Gabashvili · [Aurametrix](https://aurametrix.com)**

This repository supports a retrospective observational study of the timing of comparative large language model (LLM) evaluations relative to model releases, successor releases, and scientific dissemination. The analytical data snapshot is 2,221 curated records, of which 1,845 publication events enter the primary analysis (2023–2026, through November 28, 2026). The final year is incomplete. Separate dissemination events arising from one investigation can be retained; the publication event is the unit of analysis.

## Data and analytical code

| File | Description |
| --- | --- |
| [papers.csv](papers.csv) | Curated bibliographic records, model and successor dates, publication histories, and evaluation annotations. Use the latest data snapshot (`papers.csv` in the working files). |
| [recompute.py](recompute.py) | Main analysis and Word manuscript generation workflow. |
| [receipt_sensitivity.py](receipt_sensitivity.py) | Standalone robustness analysis for negative model ages at receipt; no Word template required. |
| [receipt_sensitivity_results.csv](receipt_sensitivity_results.csv) | Primary analysis and five alternative-milestone scenarios, including decomposition, successor availability, adjusted preprint contrasts, and methodological regressions. |
| [negative_receipt_age_audit.csv](negative_receipt_age_audit.csv) | Date and age audit for the 11 affected events. |
| [publication_age_date_check.csv](publication_age_date_check.csv) | Annual and overall publication-age and successor summaries from the sensitivity script. |

The three CSV outputs are derived from the curated input, not additional input datasets.

### Papers from Systematic Reviews

| Source file | Review |
| --- | --- |
| [GabashviliMedrXiv2025.csv](GabashviliMedrXiv2025.csv) | [Gabashvili, 2025](https://www.medrxiv.org/content/10.1101/2025.08.11.25333149v1) |
| [Shool.csv](Shool.csv) | [Shool et al., 2025](https://link.springer.com/article/10.1186/s12911-025-02954-4) |
| [Rodrigues.csv](Rodrigues.csv) | [Rodrigues et al., 2026](https://www.scitepress.org/Link.aspx?doi=10.5220/0014225800004021) |
| [Yang.csv](Yang.csv) | [Yang et al., 2026](https://www.jmir.org/2026/1/e98184) |


### Versioned Research Artifacts from Foundational AI Models

- [OpenAI Math – Preprints](https://github.com/openai/math/tree/main/preprints)
- [Anthropic Formal Math – Lattice Papers](https://github.com/anthropics/formal-math/tree/main/lattices/papers)


## Temporal measures

Intervals are computed in calendar days using the newest identifiable eligible evaluated model in each event.

| Measure | Calculation |
| --- | --- |
| Model age at publication | First-online date minus model release date |
| Successor gap | First-online date minus successor release date |
| Model age at receipt | Receipt date minus model release date |
| Receipt-to-publication interval | First-online date minus receipt date |

The successor analysis counts a milestone as after successor release only if the milestone is strictly later than that release. Its denominator excludes unresolved or ineligible successor mappings. For valid journal histories, publication age is the sum of age at receipt and the subsequent interval. The dates measure elapsed time, not the duration of experiments, writing, or peer review; successor availability does not establish loss of scientific validity.

## Analytical approach

The principal workflow uses documented eligibility, selected-model exclusions, publication-format and date restrictions, DOI/online-date deduplication, and sparse-category pooling. It produces annual age distributions, successor proportions, journal-history decomposition (including within-year age quartiles), preprint comparisons, and exploratory multivariable regressions. Regression inference uses HC3 robust covariance estimates. Secondary strata are described separately.

### Sensitivity to negative model ages at receipt

Of 1,622 journal events, 556 have identifiable receipt dates; 545 meet the primary receipt-analysis criteria and 11 have model releases after initial receipt (2.0% of 556). These 11 remain in the 1,845-event publication-age cohort. Five have chronologically usable last-revision dates and all 11 have usable acceptance dates. Negative ages may reflect model additions during revision or metadata discrepancies; the available dates do not establish when the model was incorporated.

The standalone script keeps all primary observations and publication-age quartile thresholds fixed. It changes the analytical milestone for the affected journal articles only, recomputing age as milestone minus model release and the subsequent interval as online publication minus milestone. Their sum must equal publication age. Valid substitute dates must fall between release and online publication. Milestone year is recomputed for the preprint comparison; the methodological log-age regression retains publication year, as in the primary script. The original cohort screening, successor criteria, covariates, and category-pooling rules are retained. The input CSV is not modified.

| Scenario | Reintroduced | Journal n | Initial-age share of mean age gap | Already superseded at milestone¹ | Adjusted preprint difference (days) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primary exclusion | 0 | 545 | 84.28% | 80.57% | −109.4 |
| Release date (zero age) | 11 | 556 | 84.94% | 79.13% | −104.4 |
| Revision only | 5 | 550 | 84.25% | 80.36% | −107.1 |
| Revision + release date for missing revisions | 11 | 556 | 84.68% | 79.72% | −103.6 |
| Revision + acceptance for missing revisions | 11 | 556 | 83.94% | 80.12% | −104.3 |
| Acceptance for all 11 | 11 | 556 | 83.89% | 80.32% | −104.6 |

¹ Denominator: journal articles in the relevant analytical cohort published after a qualifying successor release.

Across all five alternatives, the initial-age share is 83.9–84.9% (primary: 84.3%), and the preprint comparison remains significant (all p < 0.001). Adjusted omnibus tests for assessor and complexity remain nonsignificant. These results support robustness to the tested exclusions; the alternate milestones are not observed receipt dates or verified evaluation dates. Zero ages are deliberately hypothetical and can materially affect log-age model fit. The main receipt-based estimates remain those of the primary exclusion analysis.

## Reproducibility

Install the Python dependencies:

```bash
python -m pip install "pandas>=2.0" numpy scipy statsmodels matplotlib python-docx
```

The existing `recompute.py` expects `paperNov27.docx` and a working dataset named `datasetwithcorrections.csv` beside the script. Make a copy of the newest data under that working filename before running:

```bash
python recompute.py
```

This generates `recomputed_cohort.csv`, `updated_figure.png`, and `revised_manuscript_highlighted.docx`. The standalone sensitivity script is separate from the manuscript-generation workflow. To reproduce the added sensitivity results with the repository data, first verify that `papers.csv` is the latest snapshot, then run:

```bash
python receipt_sensitivity.py papers.csv
```

Alternatively, use the original working filename:

```bash
python receipt_sensitivity.py datatNov29.csv
```

The sensitivity script writes `receipt_sensitivity_results.csv`, `negative_receipt_age_audit.csv`, and `publication_age_date_check.csv` beside the script, replacing those generated outputs on rerun. No manuscript template or network access is needed for this step. The final sensitivity paragraph is a manuscript edit, not an automatic output of the original `recompute.py`.

## Data acquisition and processing

Earlier scripts document corpus construction and are not prerequisites for reanalysis of the curated snapshot.

| Script | Role |
| --- | --- |
| [a500doi.py](a500doi.py) | Batched DOI metadata retrieval |
| [abstractsdoi.py](abstractsdoi.py) | DOI-based abstract retrieval |
| [harvest_history.py](harvest_history.py) | Article-history extraction |
| [compare_titles.py](compare_titles.py) | Title matching |
| [process_refs.py](process_refs.py) | Reference processing |
| [process_papers.py](process_papers.py) | Record processing |
| [analyze_v4.py](analyze_v4.py) | Prior analysis workflow |
| [package_analysis.py](package_analysis.py) | Preparation of data packages |

## Data provenance and limitations

Records come from source reviews and independent searches, including Dimensions exports. Annotations draw on abstracts, accessible articles, publisher records, and scholarly metadata services such as the [Semantic Scholar Academic Graph API](https://www.semanticscholar.org/product/api), [Europe PMC REST API](https://dev.europepmc.org/RestfulWebService), and [JATS article-history specification](https://jats.nlm.nih.gov/publishing/tag-library/1.3/element/history.html). Coverage is not exhaustive and varies over time. Release dates and successor relationships have varying precision, history metadata can be missing or inconsistent, and evaluation classifications are provisional. Related publication events and recurring models may violate independence. The results describe observational associations rather than causal effects.

## Citation

Gabashvili, I. S. (2026). *When Technology Outruns Science: A Scientometric Analysis of Large Language Model Evaluations*. [arXiv:2611.40002](https://arxiv.org/abs/2611.40002) 29 Nov 2026 doi: 10.48550/arXiv.2611.40002

Repository: [github.com/Aurametrix/Scientometrics](https://github.com/Aurametrix/Scientometrics)
