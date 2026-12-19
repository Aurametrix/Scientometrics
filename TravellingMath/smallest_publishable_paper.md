# Traveling Mathematics: Publication-Adjusted Disciplinary Diversity of 43 Mathematical Models and Methods

**Target:** arXiv stat.AP (possible physics.soc-ph cross-list)  
**Format:** Short applied statistical paper, approximately 5–7 pages plus supplement  
**Status:** Research plan and prospective manuscript outline; descriptive results verified, inferential results not yet fitted.

## 1. Motivation and contribution

Science may be slowed not only by the absence of knowledge, but also by the failure to recognize the applicability of knowledge that already exists elsewhere.

Mathematical methods provide reusable representations of scientific problems. Their apparent spread across disciplines, however, depends both on their field-specific prevalence and on changes in the disciplinary composition of publishing. We ask whether the disciplinary diversity of named mathematical methods increases after standardizing for publication volume.

The minimum contribution is a reproducible comparison of conventional and publication-standardized effective disciplinary diversity, accompanied by a simple generative count model and uncertainty analysis. The paper does not claim to reconstruct historical transfer pathways or identify causal drivers of diffusion.

## 2. Data and preliminary results

Use the existing OpenAlex archive `mathematical_model_results_expanded.zip`, specifically `model_report/data/model_field_year_counts.csv` and `model_entropy_summary.csv`. The archive contains 43 selected model/method query categories, 26 classified fields plus unknown, and annual counts from 1980–2026. The main contrast is 2015–2019 versus 2020–2024; 2010–2014 provides a sensitivity comparison. Exclude unknown from the primary analysis and report its frequency. Do not pool Dimensions data with OpenAlex.

The following results were recalculated from the archive summary, using its pooled-period equal-field-weighted diversity metric. They are descriptive, not fitted posterior estimates.

| Quantity | Raw | Equal-field standardized |
|---|---:|---:|
| Models increasing | 31/43 (72.1%) | 39/43 (90.7%) |
| Models decreasing | 12/43 | 4/43 |
| Median change in effective disciplines | +0.774 | +2.071 |
| Increase greater than 0.5 effective disciplines | 25/43 | 36/43 |

Ten models reverse the sign of their diversity change after standardization (nine negative to positive, one positive to negative).

| Method | Raw change | Standardized change |
|---|---:|---:|
| Aitchison geometry | -1.402 | +4.570 |
| LASSO regression | -0.969 | +5.331 |
| Log-ratio analysis | -0.105 | +2.245 |
| Weighted network analysis | -0.846 | +1.514 |
| Shannon entropy | -0.410 | +0.866 |
| Percolation theory | +0.210 | -0.402 |

## 3. Single hypothesis and estimand

**H1:** Across the selected methods, publication-standardized effective disciplinary diversity tends to increase between the two periods.

For model $m$, field $f$ and period $k$, let $Y_{mfk}$ denote classified query matches and $B_{fk}$ denote total classified publications in that field. Pool annual counts and exposures within each period. Define

$$p_{mfk}=Y_{mfk}/\sum_jY_{mjk},\qquad r_{mfk}=Y_{mfk}/B_{fk}.$$

For fixed reference field weights $w_f$, define

$$q_{mfk}=\frac{w_f r_{mfk}}{\sum_j w_j r_{mjk}},\qquad D(q)=\exp\left(-\sum_f q_f\log q_f\right).$$

Equal weights are the primary specification, with fixed pooled historical field shares as a sensitivity analysis. The equal-weight estimand is diversity of relative prevalence across fields, not the expected diversity of actual publications. Define $\Delta_m=D(q_{m,2})-D(q_{m,1})$. Report the median and proportion positive over the 43 selected methods, not a population estimate for all mathematics.

## 4. Smallest defensible generative analysis

The full hierarchical logistic-normal state-space model is unnecessary for this two-period question. Start with a conditional multinomial with publication exposure offsets:

$$\mathbf Y_{mk}\mid N_{mk}\sim\mathrm{Multinomial}(N_{mk},\mathbf p_{mk}),$$

$$p_{mfk}=\frac{B_{fk}\exp(\alpha_{mf}+I[k=2]\delta_{mf})}{\sum_j B_{jk}\exp(\alpha_{mj}+I[k=2]\delta_{mj})}.$$

Here $N_{mk}=\sum_fY_{mfk}$. Use sum-to-zero constraints over fields for both coefficient vectors. Regularize baseline affinities and period changes with weakly informative, centered Gaussian priors, optionally pooling their scales across methods. For each posterior draw, calculate standardized probabilities with fixed reference weights and then $D$ and $\Delta_m$. Report median changes, credible intervals and posterior probabilities of positive change. This is a two-period logistic-normal mixed-effects model, not a state-space model.

Compare against a constant-affinity null ($\delta_{mf}=0$). Its predicted later composition is proportional to the later field exposure multiplied by the earlier estimated relative prevalence. This shows how much observed diversity could change without a shift in relative affinities.

The multinomial assumes exclusive field assignments; confirm primary-topic field classification, complete query status, positive exposures and counts not exceeding baselines. It conditions on total matches, so it does not estimate overall adoption growth. If annual variability or clustering is material, use annual data with a regularized field-by-year random effect or Dirichlet–multinomial sensitivity model. Do not estimate unrestricted field covariance matrices.

Bibliographic counts are not random survey samples. Intervals describe uncertainty under the working generative model, not uncertainty about the exact database counts or all retrieval errors. Overlapping model queries induce dependence; avoid treating 43 categories as independent Bernoulli trials or reporting an unqualified sign-test p-value. Any pooled posterior summaries relying on cross-model independence must be labeled conditional on that assumption; check robustness by grouping related method families or use model-wise summaries instead.

## 5. Minimum validation and optional secondary result

- Audit exact search strings, field assignment, missingness, and overlapping query families. Manually review a small stratified sample of matched papers for relevance, if records can be retrieved; this checks precision, not recall.
- Compare equal-field weights against a fixed historical publication mix and the earlier time window. Flag sparse methods rather than silently dropping them; repeat with at least 100 matches per period.
- Check posterior predictive field counts, concentration, and annual variability; simulate a constant-affinity scenario with changing field sizes and one with actual affinity changes. Verify the procedure distinguishes the two under its stated assumptions.
- Optional one-paragraph H2 result: describe redistribution using Jensen–Shannon divergence and established-domain breadth. If adding an entropy decomposition, define entry using a prespecified sustained prevalence threshold and retain below-threshold mass explicitly. Do not infer genuine first adoption from a zero query count. H2 is not necessary for the minimum paper.

## 6. Three figures and one table

1. Raw versus standardized diversity change, with a zero line and labeled sign reversals.
2. Observed diversity change versus constant-affinity counterfactual, showing the effect of changing field exposure.
3. Posterior standardized diversity changes and intervals for all 43 methods (or a supplement for the complete figure).
4. One table with aggregate descriptive results, posterior summaries and sensitivity comparisons.

## 7. A concrete collaborative contribution

George Chkareuli's framework of durable externalization and reuse motivates the interpretation of mathematics as a representation that can retain structure across changing domain-specific carriers. Use this as motivation, not as a claim that the bibliometric data test a thermodynamic theory.

Need a compact methodological audit: define and independently code the 43 categories using a written distinction between general mathematical/statistical tools and mechanism-specific models, with ambiguous or mixed cases explicitly marked. For six illustrative models (Ising, Kuramoto, Lotka–Volterra, percolation, hidden Markov models, Shannon entropy), document the mathematical core, assumptions and at least one literature-supported application in a contrasting field. Check the search terminology against these cases and identify potential false matches and renamed applications. Jointly reconcile disagreements and publish the coding table. If useful, compare descriptive standardized changes by the prespecified categories, labeling this exploratory rather than fitting a high-dimensional regression to 43 observations.

This work can materially improve construct validity, interpretation and reproducibility without requiring a full model ontology or retrieval system. He should also contribute to interpreting results and writing/revising the paper; authorship depends on actual substantive contributions and agreement on the final manuscript. The statistical lead develops and validates the estimands and count model. Both approve the final claims.

## 8. Prospective abstract

Mathematical models and methods are reusable across scientific disciplines, yet their observed disciplinary diversity depends on both their relative prevalence and the changing composition of scientific publishing. We examine 43 selected mathematical model and method categories across 26 OpenAlex fields, comparing 2015–2019 with 2020–2024. We contrast conventional Shannon effective diversity with a measure standardized to fixed disciplinary publication weights. Preliminary descriptive analysis identifies increasing diversity in 31 of 43 categories before adjustment and 39 of 43 after adjustment, with ten reversals in the direction of change. We propose an exposure-adjusted multinomial model to quantify uncertainty and a constant-affinity counterfactual to distinguish changes in publication composition from shifts in relative model prevalence. The analysis addresses the measurement of name-based interdisciplinary diffusion rather than establishing historical model transfer. [Replace this prospective wording with fitted results and validation findings before submission.]

## 9. Manuscript structure

- Introduction: one page, including knowledge reuse and measurement problem.
- Data and estimands: one page.
- Statistical model and validation: one to two pages.
- Results: two pages.
- Discussion and limitations: one page.
- Supplement: queries, coding rubric, complete model results, sensitivity analyses and reproducible code.

## 10. Scope exclusions and submission gate

Defer structural retrieval (H3), assumption-aware retrieval (H4), full model passports, historical transfer networks, economic reuse models, dynamic state-space models and cross-database harmonization to later work. Do not claim generalization beyond the selected query categories, actual adoption, causal transfer, or reliable detection of renamed methods. The observed patterns may reflect indexing changes, terminology, query precision or changing disciplinary classification.

Before submitting, complete a focused literature review of field normalization, bibliometric diversity and diffusion (including Duede et al., *Oil & Water? Diffusion of AI Within and Across Scientific Fields*, https://arxiv.org/abs/2405.15828), fit and validate the model, and release reproducible queries and code. Novelty and journal acceptance are not established by this plan. arXiv is a preprint repository, not a peer-reviewed journal.

**Minimum viable claim:** In this selected OpenAlex dataset, the direction and magnitude of measured interdisciplinary broadening depend materially on whether disciplinary publication volume is standardized. The generative analysis should establish how robust that claim is under an explicit model of count variation.
