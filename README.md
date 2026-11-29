# Scientometrics

## When Technology Outruns Science: A Scientometric Analysis of Large Language Model Evaluations

**Irene S. Gabashvili · [Aurametrix](https://aurametrix.com)**

This repository accompanies a retrospective scientometric study of the relationship between technological development and scientific dissemination. It examines how rapidly evolving large language models (LLMs) are evaluated and reported in scientific publications, how frequently newer models become available before publication, and how technological age accumulates across publication milestones.

The curated dataset contains 2,221 publication records. The primary analytical cohort comprises 1,845 comparative LLM publication events spanning 2023–2026, with observed publication dates through November 28, 2026. The 2026 cohort represents a partial observation year.

The unit of analysis is the **publication event**, rather than the underlying research investigation. Preprints, journal articles, conference proceedings, and book chapters may represent distinct dissemination events originating from the same study.

## Data and analytical code

| File | Description |
| :--- | :--- |
| [papers.csv](papers.csv) | Curated publication dataset, including bibliographic metadata, model identities and release dates, successor mappings, manuscript histories, research classifications, and methodological annotations. |
| [recompute.py](recompute.py) | Analysis and manuscript-revision script implementing cohort selection, temporal measures, descriptive statistics, regression models, sensitivity analyses, and figure generation. |

The curated dataset is the starting point for reproducing the reported analyses. Earlier acquisition and processing scripts are retained to document the development of the corpus.

### Papers from Systematic Reviews
| [GabashviliMedrXiv2025.csv.csv](GabashviliMedrXiv2025.csv.csv) | Gabashvili, 2025. |
| [Shool.csv.csv](Shool.csv.csv) | Shool et al, 2025. |
| [pRodrigues.csv](Rodrigues.csv) | Rodrigues et al, 2026. |
| [Yang.csv](Yang.csv) | Yang et al, 2026. |


## Temporal measures

All intervals are expressed in calendar days.

| Measure | Definition |
| :--- | :--- |
| Model age at publication | Online publication date − selected-model release date |
| Successor gap | Online publication date − successor release date |
| Model age at receipt | Manuscript receipt date − selected-model release date |
| Receipt-to-publication interval | Online publication date − manuscript receipt date |

For publications evaluating multiple models, the most recently released identifiable eligible model is selected for temporal analysis.

A publication is classified as appearing after successor release only when its publication date is **strictly later** than the successor release date. Same-day events are not classified as occurring after release because within-day ordering cannot be established. Records without a qualifying dated successor are excluded from successor-based denominators.

For chronologically consistent journal histories, model age at publication equals model age at receipt plus the receipt-to-publication interval. Records in which the selected model was released after manuscript receipt are excluded from the primary decomposition but may remain eligible for publication-age analyses.

Model age is not a direct measure of research duration, model adoption time, manuscript preparation time, or peer-review duration. Successor relationships represent operationally defined technological transitions, not necessarily formal replacement, superior performance, or scientific obsolescence.

## Analytical approach

The analyses include:

- Annual distributions of model age, including medians and upper-tail percentiles.
- Successor availability at publication and manuscript receipt.
- Decomposition of technological age before and after journal receipt.
- Comparison of preprint posting and journal receipt.
- Associations with publication format, research discipline, evaluation setting, retrieval source, assessor type, and evaluation complexity.
- Exploratory regression models with HC3 heteroskedasticity-robust covariance estimates and sensitivity analyses.

The primary cohort is selected from eligible comparative LLM records using documented model-identity, date, publication-format, and deduplication rules. Sparse categories are pooled as specified in the analysis script. Secondary research strata are summarized separately.

## Reproducibility

The analysis uses Python 3 and the following packages:

```bash
python -m pip install "pandas>=2.0" numpy scipy statsmodels matplotlib python-docx
```

The current version of `recompute.py` also generates a revised Word manuscript and therefore requires the original manuscript template (`paperNov27.docx`). It currently reads the dataset under its working filename, `datasetwithcorrections.csv`.

To run this version locally, place the manuscript template and script in the same directory as the dataset, save a copy of `papers.csv` as `datasetwithcorrections.csv`, and run:

```bash
python recompute.py
```

The script generates the analytical cohort (`recomputed_cohort.csv`), the updated temporal-trend figure (`updated_figure.png`), and the revised manuscript (`revised_manuscript_highlighted.docx`). These are generated outputs, not additional input datasets.

## Data acquisition and processing

The following scripts document earlier stages of bibliographic retrieval, metadata enrichment, and data processing. They are retained for provenance and are not required to repeat the statistical analysis from the curated dataset.

| Script | Purpose |
| :--- | :--- |
| [a500doi.py](a500doi.py) | Batch DOI-based retrieval, with up to 500 identifiers per request and retry handling for rate limits. |
| [abstractsdoi.py](abstractsdoi.py) | Retrieval of publication abstracts using DOI identifiers. |
| [harvest_history.py](harvest_history.py) | Retrieval of manuscript histories from Europe PMC and available full-text XML. |
| [compare_titles.py](compare_titles.py) | Publication title comparison. |
| [process_refs.py](process_refs.py) | Reference processing. |
| [process_papers.py](process_papers.py) | Publication data processing. |
| [analyze_v4.py](analyze_v4.py) | Earlier analytical workflow. |
| [package_analysis.py](package_analysis.py) | Preparation of analytical data packages. |

## Data provenance and limitations

The corpus combines records identified through existing systematic reviews with independently retrieved publications, including Dimensions database exports. Bibliographic and methodological annotations were supplemented using available abstracts, full texts, publisher metadata, and public scholarly APIs.

Relevant metadata resources include the [Semantic Scholar Academic Graph API](https://www.semanticscholar.org/product/api), [Europe PMC REST API](https://dev.europepmc.org/RestfulWebService), and [JATS article-history specification](https://jats.nlm.nih.gov/publishing/tag-library/1.3/element/history.html).

The dataset is a curated sample rather than an exhaustive census of LLM research. Retrieval coverage varies over time, model and successor annotations vary in precision, and manuscript histories are not available for all publications. Methodological classifications are provisional. Related publication versions and repeated evaluations of the same models may introduce statistical dependence. Findings should be interpreted as observational associations rather than causal estimates.

## Citation

Gabashvili, I. S. (2026). *When Technology Outruns Science: A Scientometric Analysis of Large Language Model Evaluations*. Manuscript.

Repository: [github.com/Aurametrix/Scientometrics](https://github.com/Aurametrix/Scientometrics)
