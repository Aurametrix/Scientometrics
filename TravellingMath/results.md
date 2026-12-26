# Cross-disciplinary trajectories of mathematical models

**Exploratory OpenAlex results | 1980–2026 | 50 model categories**

## 1. Scope and methods

The analysis uses 26 classified fields, excluding unknown field assignments. The source is `model_field_year_counts.csv`, checked for unique model–field–year rows, nonnegative counts and consistent baselines by the supplied computation script. Counts are query matches, not verified applications. The main comparison uses complete five-year windows 2010–2014, 2015–2019 and 2020–2024; 2025–2026 is retained in annual and period data but excluded from the main comparison. The 50-model pooled comparison combines the supplied 43-model report (rounded published metrics) and seven newly recomputed models. Raw field-year counts are available for 44 models (55,836 rows, 2,068 annual observations, 440 five-year observations). The remaining six original categories—Shannon entropy, Hidden Markov models, Ising model, Lotka–Volterra models, Percolation theory and Kuramoto model—are retained in all 50-model pooled tables but their raw annual counts were not supplied. Expected full coverage is 63,450 field-year rows, 2,350 annual observations and 500 five-year observations. No missing values were imputed.

For pooled counts $n_f$ and field baselines $N_f$, let $p_f=n_f/\sum_f n_f$. Shannon entropy $H=-\sum_f p_f\ln p_f$, normalized entropy $H/\ln(26)$, effective disciplines $D=\exp(H)$, breadth $B=\sum_f 1(n_f>0)$, and prevalence $10^4 n_f/N_f$. The normalized Jensen–Shannon divergence (JSD) is $[H((p+q)/2)-(H(p)+H(q))/2]/\ln 2$. Zero-count entropy is undefined. The equal-field sensitivity measure computes entropy after normalizing within-field prevalence across fields. Counts below 100 are flagged, not excluded.

## 2. Main findings

- 34 of 50 models increased in effective disciplinary diversity, 16 decreased, and 27 increased by more than 0.5 effective disciplines between 2015–2019 and 2020–2024.

- Aitchison geometry and Shapley value analysis have the largest normalized JSD in the sample. Their diversity changes are opposite in direction.

- These patterns support a distinction between publication growth, disciplinary broadening and redistribution. They do not establish actual transfer or AI-driven acceleration.

## 3. Publication volume and normalized prevalence

![Figure 1. Publication matches for all models in 2020–2024.](figures1/01_volume.png)

*Figure 1. Publication matches for all models in 2020–2024.*

![Figure 2. Overall normalized prevalence, 2020–2024.](figures1/02_prevalence.png)

*Figure 2. Overall normalized prevalence, 2020–2024.*

| Model                               |   N 2010–14 |   Rate 2010–14 |   N 2015–19 |   Rate 2015–19 |   N 2020–24 |   Rate 2020–24 |   Rate growth (latest/previous) |
|:------------------------------------|------------:|---------------:|------------:|---------------:|------------:|---------------:|--------------------------------:|
| Random forest                       |       15670 |          3.875 |       88649 |         19.017 |      391717 |         79.422 |                           4.176 |
| Structural equation modeling        |       68434 |         16.924 |      152888 |         32.798 |      373784 |         75.786 |                           2.311 |
| Dimensionality reduction            |       45856 |         11.340 |       89743 |         19.252 |      216643 |         43.925 |                           2.282 |
| Partial least squares               |       28947 |          7.159 |       64660 |         13.871 |      183977 |         37.302 |                           2.689 |
| Causal inference                    |       37922 |          9.378 |       69320 |         14.871 |      144432 |         29.284 |                           1.969 |
| Kalman filter                       |       49348 |         12.204 |       73700 |         15.810 |      110055 |         22.314 |                           1.411 |
| Extreme gradient boosting           |          98 |          0.024 |        5880 |          1.261 |      108741 |         22.048 |                          17.479 |
| Mediation analysis                  |        8350 |          2.065 |       27330 |          5.863 |       88662 |         17.976 |                           3.066 |
| Shannon entropy                     |       21625 |          5.348 |       41847 |          8.977 |       84899 |         17.214 |                           1.917 |
| Bayesian networks                   |       27099 |          6.702 |       45927 |          9.852 |       84540 |         17.141 |                           1.740 |
| Hidden markov models                |       37700 |          9.323 |       56877 |         12.202 |       76409 |         15.492 |                           1.270 |
| Graph/network dynamics              |       25343 |          6.267 |       44745 |          9.599 |       75242 |         15.256 |                           1.589 |
| Gradient boosted decision trees     |         957 |          0.237 |        9336 |          2.003 |       74285 |         15.062 |                           7.520 |
| Nonlinear regression                |       31071 |          7.684 |       48224 |         10.345 |       73519 |         14.906 |                           1.441 |
| LASSO regression                    |        5754 |          1.423 |       17077 |          3.663 |       64745 |         13.127 |                           3.583 |
| Agent-based models                  |       24123 |          5.966 |       36885 |          7.913 |       55286 |         11.209 |                           1.417 |
| Markov decision processes           |       11263 |          2.785 |       21269 |          4.563 |       53102 |         10.767 |                           2.360 |
| Directed acyclic graphs             |       13194 |          3.263 |       23648 |          5.073 |       44158 |          8.953 |                           1.765 |
| Network modularity                  |       12280 |          3.037 |       23573 |          5.057 |       36540 |          7.409 |                           1.465 |
| Diffusion–advection models          |       20225 |          5.002 |       26472 |          5.679 |       34587 |          7.013 |                           1.235 |
| Compositional data analysis         |       11273 |          2.788 |       20059 |          4.303 |       33548 |          6.802 |                           1.581 |
| Latent variable models              |        9251 |          2.288 |       19870 |          4.263 |       32557 |          6.601 |                           1.549 |
| Generalized additive models         |        6804 |          1.683 |       13511 |          2.898 |       29772 |          6.036 |                           2.083 |
| Shapley additive explanations       |          40 |          0.010 |         284 |          0.061 |       28559 |          5.790 |                          95.042 |
| SIR compartmental models            |        4493 |          1.111 |        7867 |          1.688 |       28053 |          5.688 |                           3.370 |
| Light gradient boosting             |          14 |          0.003 |         770 |          0.165 |       27760 |          5.628 |                          34.074 |
| Nonnegative matrix factorisation    |        5734 |          1.418 |       14124 |          3.030 |       23843 |          4.834 |                           1.595 |
| Co occurrence networks              |         626 |          0.155 |        3168 |          0.680 |       22040 |          4.469 |                           6.575 |
| Ising model                         |       10743 |          2.657 |       15407 |          3.305 |       21713 |          4.402 |                           1.332 |
| Weighted network analysis           |        1115 |          0.276 |        4959 |          1.064 |       20649 |          4.187 |                           3.935 |
| Markov random fields                |       11914 |          2.946 |       17813 |          3.821 |       19719 |          3.998 |                           1.046 |
| Canonical correlation analysis      |        6120 |          1.514 |       11255 |          2.414 |       18928 |          3.838 |                           1.589 |
| Shapley value analysis              |        2581 |          0.638 |        3820 |          0.819 |       18049 |          3.659 |                           4.466 |
| Bayesian hierarchical models        |        6650 |          1.645 |       11195 |          2.402 |       17123 |          3.472 |                           1.446 |
| Multi block data integration        |        1487 |          0.368 |        3915 |          0.840 |       13355 |          2.708 |                           3.224 |
| Lotka volterra models               |        6422 |          1.588 |        8373 |          1.796 |       11994 |          2.432 |                           1.354 |
| Percolation theory                  |        7641 |          1.890 |       10050 |          2.156 |       11817 |          2.396 |                           1.111 |
| Elastic net                         |         964 |          0.238 |        4024 |          0.863 |       10338 |          2.096 |                           2.428 |
| Gaussian graphical models           |        2250 |          0.556 |        4400 |          0.944 |        7190 |          1.458 |                           1.544 |
| Counterfactual causal models        |         967 |          0.239 |        2419 |          0.519 |        6439 |          1.306 |                           2.516 |
| Sparse inverse covariance           |         904 |          0.224 |        2572 |          0.552 |        4091 |          0.829 |                           1.503 |
| Kuramoto model                      |        1473 |          0.364 |        2693 |          0.578 |        3993 |          0.810 |                           1.401 |
| Centered log ratio                  |         163 |          0.040 |         794 |          0.170 |        3666 |          0.743 |                           4.364 |
| Log ratio analysis                  |         318 |          0.079 |         900 |          0.193 |        2039 |          0.413 |                           2.141 |
| Bayesian structural equation models |         287 |          0.071 |         768 |          0.165 |        2003 |          0.406 |                           2.465 |
| Aitchison geometry                  |         112 |          0.028 |         321 |          0.069 |        1355 |          0.275 |                           3.990 |
| Isometric log ratio                 |         174 |          0.043 |         527 |          0.113 |        1094 |          0.222 |                           1.962 |
| Dirichlet multinomial               |         240 |          0.059 |         677 |          0.145 |         963 |          0.195 |                           1.344 |
| Sparse network estimation           |         262 |          0.065 |         399 |          0.086 |         390 |          0.079 |                           0.924 |
| Supervised matrix factorisation     |          15 |          0.004 |          78 |          0.017 |          99 |          0.020 |                           1.200 |

Table 1. Classified matches and rates per 10,000 classified publications; growth is a ratio of pooled rates.

## 4. Entropy and effective disciplinary diversity

![Figure 3. Effective disciplinary diversity in three five-year periods.](figures1/03_diversity.png)

*Figure 3. Effective disciplinary diversity in three five-year periods.*

| Model                               |   2010–14 |   2015–19 |   2020–24 |   H (latest) |   H normalized |   Delta D |   Breadth |   Breadth ≥5 |
|:------------------------------------|----------:|----------:|----------:|-------------:|---------------:|----------:|----------:|-------------:|
| Nonlinear regression                |    15.111 |    15.009 |    15.010 |        2.709 |          0.831 |     0.001 |        26 |           26 |
| Bayesian hierarchical models        |    12.584 |    13.692 |    14.229 |        2.655 |          0.815 |     0.537 |        26 |           25 |
| Compositional data analysis         |    12.975 |    13.559 |    14.036 |        2.642 |          0.811 |     0.476 |        26 |           26 |
| Elastic net                         |     7.242 |    11.417 |    13.190 |        2.579 |          0.792 |     1.774 |        26 |           26 |
| Graph/network dynamics              |    10.784 |    12.141 |    13.151 |        2.576 |          0.791 |     1.010 |        26 |           26 |
| Gradient boosted decision trees     |     9.485 |    11.454 |    13.068 |        2.570 |          0.789 |     1.613 |        26 |           26 |
| Agent-based models                  |    11.859 |    12.539 |    12.977 |        2.563 |          0.787 |     0.438 |        26 |           26 |
| Canonical correlation analysis      |    13.675 |    11.970 |    12.827 |        2.552 |          0.783 |     0.858 |        26 |           26 |
| Causal inference                    |    12.229 |    12.403 |    12.524 |        2.528 |          0.776 |     0.120 |        26 |           26 |
| Shannon entropy                     |    12.074 |    12.835 |    12.425 |        2.520 |          0.773 |    -0.410 |        26 |           26 |
| Random forest                       |    10.372 |    10.898 |    12.418 |        2.519 |          0.773 |     1.520 |        26 |           26 |
| Extreme gradient boosting           |    15.102 |    10.576 |    12.244 |        2.505 |          0.769 |     1.667 |        26 |           26 |
| Light gradient boosting             |    10.402 |     8.737 |    11.791 |        2.467 |          0.757 |     3.054 |        26 |           25 |
| Gaussian graphical models           |     7.240 |     9.577 |    11.739 |        2.463 |          0.756 |     2.162 |        26 |           24 |
| Isometric log ratio                 |     8.540 |    10.692 |    11.545 |        2.446 |          0.751 |     0.853 |        24 |           21 |
| Co occurrence networks              |    10.301 |    11.764 |    11.412 |        2.435 |          0.747 |    -0.352 |        26 |           25 |
| Shapley additive explanations       |    15.833 |     9.331 |    11.239 |        2.419 |          0.743 |     1.908 |        26 |           25 |
| Network modularity                  |     8.346 |     9.571 |    11.206 |        2.416 |          0.742 |     1.634 |        26 |           25 |
| Dimensionality reduction            |     7.437 |     8.887 |    11.005 |        2.398 |          0.736 |     2.118 |        26 |           26 |
| Sparse inverse covariance           |     5.143 |     7.842 |    11.003 |        2.398 |          0.736 |     3.162 |        25 |           21 |
| Log ratio analysis                  |     9.969 |    10.972 |    10.866 |        2.386 |          0.732 |    -0.105 |        25 |           21 |
| Bayesian networks                   |     7.491 |     9.605 |    10.798 |        2.379 |          0.730 |     1.193 |        26 |           26 |
| Latent variable models              |    10.973 |    10.208 |    10.717 |        2.372 |          0.728 |     0.509 |        26 |           25 |
| Percolation theory                  |    10.502 |    10.431 |    10.641 |        2.365 |          0.726 |     0.210 |        25 |           23 |
| Partial least squares               |    13.876 |    13.251 |    10.547 |        2.356 |          0.723 |    -2.704 |        26 |           26 |
| Generalized additive models         |     9.211 |     9.694 |    10.247 |        2.327 |          0.714 |     0.553 |        26 |           26 |
| Shapley value analysis              |     6.022 |     7.561 |    10.234 |        2.326 |          0.714 |     2.673 |        26 |           25 |
| Bayesian structural equation models |    11.233 |    10.155 |    10.175 |        2.320 |          0.712 |     0.020 |        22 |           17 |
| LASSO regression                    |     7.778 |    11.085 |    10.116 |        2.314 |          0.710 |    -0.969 |        26 |           26 |
| Hidden markov models                |     7.184 |     8.406 |     9.885 |        2.291 |          0.703 |     1.479 |        26 |           26 |
| Aitchison geometry                  |     8.215 |    10.758 |     9.356 |        2.236 |          0.686 |    -1.402 |        24 |           20 |
| Dirichlet multinomial               |     7.588 |     7.441 |     9.155 |        2.214 |          0.680 |     1.715 |        23 |           17 |
| Mediation analysis                  |     8.405 |     8.397 |     8.783 |        2.173 |          0.667 |     0.386 |        26 |           26 |
| Centered log ratio                  |     9.939 |     9.942 |     8.665 |        2.159 |          0.663 |    -1.277 |        25 |           22 |
| Structural equation modeling        |     8.709 |     8.470 |     8.435 |        2.132 |          0.654 |    -0.035 |        26 |           26 |
| Counterfactual causal models        |     8.072 |     9.152 |     8.431 |        2.132 |          0.654 |    -0.721 |        25 |           22 |
| Diffusion–advection models          |     8.661 |     8.672 |     8.359 |        2.123 |          0.652 |    -0.313 |        25 |           25 |
| Nonnegative matrix factorisation    |     4.258 |     5.830 |     8.339 |        2.121 |          0.651 |     2.509 |        26 |           26 |
| Directed acyclic graphs             |     5.445 |     6.641 |     7.853 |        2.061 |          0.633 |     1.212 |        26 |           26 |
| Markov random fields                |     4.481 |     5.447 |     7.160 |        1.969 |          0.604 |     1.713 |        26 |           24 |
| Sparse network estimation           |     4.686 |     5.375 |     6.400 |        1.856 |          0.570 |     1.026 |        15 |           11 |
| Kuramoto model                      |     5.877 |     5.288 |     6.159 |        1.818 |          0.558 |     0.871 |        22 |           20 |
| Kalman filter                       |     6.033 |     6.036 |     5.836 |        1.764 |          0.541 |    -0.199 |        26 |           25 |
| Weighted network analysis           |     7.132 |     6.157 |     5.312 |        1.670 |          0.513 |    -0.846 |        26 |           24 |
| Multi block data integration        |     4.445 |     4.517 |     5.158 |        1.641 |          0.504 |     0.641 |        26 |           25 |
| Lotka volterra models               |     4.181 |     5.002 |     4.989 |        1.607 |          0.493 |    -0.013 |        26 |           21 |
| Markov decision processes           |     5.782 |     5.490 |     4.527 |        1.510 |          0.463 |    -0.963 |        25 |           24 |
| Ising model                         |     4.356 |     4.670 |     4.501 |        1.504 |          0.462 |    -0.169 |        25 |           23 |
| SIR compartmental models            |     4.797 |     5.090 |     3.965 |        1.377 |          0.423 |    -1.125 |        25 |           24 |
| Supervised matrix factorisation     |     1.624 |     2.215 |     2.989 |        1.095 |          0.336 |     0.774 |        11 |            3 |

Table 2. Diversity indicators for all 50 models. H and breadth refer to 2020–2024.

![Figure 4. Diversity change, 2015–2019 to 2020–2024.](1/04_change.png)

*Figure 4. Diversity change, 2015–2019 to 2020–2024.*

## 5. Disciplinary redistribution

![Figure 5. Redistribution across all models, ranked by JSD.](figures1/05_jsd.png)

*Figure 5. Redistribution across all models, ranked by JSD.*

![Figure 6. Diversity change versus redistribution; all 50 models.](figures1/06_redistribution_scatter.png)

*Figure 6. Diversity change versus redistribution; all 50 models.*

| Model                               |   Delta D |   JSD | Dominant 2015–19                             | Dominant 2020–24                             |   Adjusted D previous |   Adjusted D latest |
|:------------------------------------|----------:|------:|:---------------------------------------------|:---------------------------------------------|----------------------:|--------------------:|
| Shapley value analysis              |     2.673 | 0.170 | Economics, Econometrics and Finance          | Computer Science                             |                 5.296 |              12.762 |
| Aitchison geometry                  |    -1.402 | 0.164 | Earth and Planetary Sciences                 | Biochemistry, Genetics and Molecular Biology |                 8.142 |              12.712 |
| LASSO regression                    |    -0.969 | 0.070 | Computer Science                             | Medicine                                     |                11.591 |              16.922 |
| Shapley additive explanations       |     1.908 | 0.069 | Computer Science                             | Computer Science                             |                11.054 |              16.219 |
| Supervised matrix factorisation     |     0.774 | 0.069 | Computer Science                             | Computer Science                             |                 2.519 |               4.545 |
| Isometric log ratio                 |     0.853 | 0.061 | Earth and Planetary Sciences                 | Medicine                                     |                 9.332 |              14.121 |
| Light gradient boosting             |     3.054 | 0.053 | Computer Science                             | Computer Science                             |                11.291 |              14.376 |
| Centered log ratio                  |    -1.277 | 0.052 | Biochemistry, Genetics and Molecular Biology | Biochemistry, Genetics and Molecular Biology |                10.778 |              11.299 |
| Sparse inverse covariance           |     3.162 | 0.048 | Mathematics                                  | Mathematics                                  |                 5.834 |               8.981 |
| Co occurrence networks              |    -0.352 | 0.048 | Environmental Science                        | Social Sciences                              |                16.175 |              17.605 |
| Gaussian graphical models           |     2.162 | 0.043 | Mathematics                                  | Mathematics                                  |                 7.447 |              10.123 |
| Sparse network estimation           |     1.026 | 0.039 | Mathematics                                  | Mathematics                                  |                 4.473 |               4.974 |
| Extreme gradient boosting           |     1.667 | 0.036 | Computer Science                             | Computer Science                             |                12.948 |              15.327 |
| Counterfactual causal models        |    -0.721 | 0.036 | Mathematics                                  | Mathematics                                  |                 5.727 |               5.539 |
| Log ratio analysis                  |    -0.105 | 0.035 | Earth and Planetary Sciences                 | Biochemistry, Genetics and Molecular Biology |                 9.562 |              11.807 |
| SIR compartmental models            |    -1.125 | 0.034 | Mathematics                                  | Mathematics                                  |                 3.013 |               2.350 |
| Weighted network analysis           |    -0.846 | 0.034 | Biochemistry, Genetics and Molecular Biology | Medicine                                     |                 7.704 |               9.218 |
| Bayesian structural equation models |     0.020 | 0.030 | Decision Sciences                            | Business, Management and Accounting          |                 5.948 |               7.383 |
| Partial least squares               |    -2.704 | 0.027 | Business, Management and Accounting          | Business, Management and Accounting          |                13.901 |              12.181 |
| Elastic net                         |     1.774 | 0.027 | Computer Science                             | Medicine                                     |                10.570 |              15.283 |
| Gradient boosted decision trees     |     1.613 | 0.027 | Computer Science                             | Computer Science                             |                13.966 |              16.037 |
| Nonnegative matrix factorisation    |     2.509 | 0.025 | Computer Science                             | Computer Science                             |                 8.217 |              11.940 |
| Dimensionality reduction            |     2.118 | 0.022 | Computer Science                             | Computer Science                             |                11.780 |              15.572 |
| Network modularity                  |     1.634 | 0.022 | Physics and Astronomy                        | Computer Science                             |                 9.460 |              11.778 |
| Multi block data integration        |     0.641 | 0.018 | Biochemistry, Genetics and Molecular Biology | Biochemistry, Genetics and Molecular Biology |                 6.623 |               8.610 |
| Dirichlet multinomial               |     1.715 | 0.017 | Computer Science                             | Biochemistry, Genetics and Molecular Biology |                 7.022 |               9.450 |
| Bayesian networks                   |     1.193 | 0.016 | Computer Science                             | Computer Science                             |                13.646 |              16.121 |
| Random forest                       |     1.520 | 0.016 | Computer Science                             | Computer Science                             |                14.531 |              16.799 |
| Canonical correlation analysis      |     0.858 | 0.015 | Computer Science                             | Computer Science                             |                12.121 |              12.672 |
| Bayesian hierarchical models        |     0.537 | 0.015 | Computer Science                             | Medicine                                     |                13.435 |              14.024 |
| Directed acyclic graphs             |     1.212 | 0.013 | Computer Science                             | Computer Science                             |                 9.035 |              11.779 |
| Causal inference                    |     0.120 | 0.011 | Social Sciences                              | Medicine                                     |                13.900 |              15.172 |
| Markov decision processes           |    -0.963 | 0.010 | Computer Science                             | Computer Science                             |                 6.094 |               6.101 |
| Graph/network dynamics              |     1.010 | 0.009 | Computer Science                             | Computer Science                             |                14.105 |              15.242 |
| Markov random fields                |     1.713 | 0.009 | Computer Science                             | Computer Science                             |                 7.368 |              10.034 |
| Agent-based models                  |     0.438 | 0.009 | Social Sciences                              | Social Sciences                              |                12.529 |              13.243 |
| Generalized additive models         |     0.553 | 0.008 | Environmental Science                        | Environmental Science                        |                11.471 |              13.567 |
| Shannon entropy                     |    -0.410 | 0.008 | Environmental Science                        | Agricultural and Biological Sciences         |                16.215 |              17.081 |
| Mediation analysis                  |     0.386 | 0.008 | Medicine                                     | Medicine                                     |                10.967 |              11.516 |
| Compositional data analysis         |     0.476 | 0.007 | Agricultural and Biological Sciences         | Agricultural and Biological Sciences         |                14.883 |              16.292 |
| Hidden markov models                |     1.479 | 0.007 | Computer Science                             | Computer Science                             |                11.256 |              13.646 |
| Kuramoto model                      |     0.871 | 0.005 | Physics and Astronomy                        | Physics and Astronomy                        |                 4.628 |               5.099 |
| Percolation theory                  |     0.210 | 0.004 | Engineering                                  | Engineering                                  |                11.064 |              10.662 |
| Kalman filter                       |    -0.199 | 0.004 | Engineering                                  | Engineering                                  |                10.564 |              10.697 |
| Latent variable models              |     0.509 | 0.003 | Computer Science                             | Computer Science                             |                 9.691 |              11.027 |
| Ising model                         |    -0.169 | 0.003 | Physics and Astronomy                        | Physics and Astronomy                        |                 4.512 |               3.879 |
| Nonlinear regression                |     0.001 | 0.003 | Medicine                                     | Medicine                                     |                18.559 |              19.936 |
| Structural equation modeling        |    -0.035 | 0.003 | Business, Management and Accounting          | Business, Management and Accounting          |                 8.650 |               8.876 |
| Diffusion–advection models          |    -0.313 | 0.003 | Mathematics                                  | Mathematics                                  |                 6.961 |               6.428 |
| Lotka volterra models               |    -0.013 | 0.002 | Mathematics                                  | Mathematics                                  |                 2.786 |               2.874 |

Table 3. Redistribution, leading fields and equal-field sensitivity analysis.

## 6. Aitchison geometry and Shapley values: contrasting cases

| Indicator           |   Aitchison geometry |   Shapley value analysis |
|:--------------------|---------------------:|-------------------------:|
| Matches previous    |              321.000 |                 3820.000 |
| Matches latest      |             1355.000 |                18049.000 |
| D previous          |               10.758 |                    7.561 |
| D latest            |                9.356 |                   10.234 |
| Delta D             |               -1.402 |                    2.673 |
| JSD                 |                0.164 |                    0.170 |
| Adjusted D previous |                8.142 |                    5.296 |
| Adjusted D latest   |               12.712 |                   12.762 |

Table 4. Both cases grow and redistribute, but their ordinary diversity changes in opposite directions. Aitchison also increases in equal-field-adjusted diversity. This is consistent with targeted expansion rather than necessarily a loss of applicability elsewhere.

![Aitchison geometry annual matches for five leading fields, 2010–2025 (2025 shown descriptively).](figures1/07_aitchison.png)

*Aitchison geometry annual matches for five leading fields, 2010–2025 (2025 shown descriptively).*




![Aitchison geometry disciplinary shares for six leading fields.](figures1/07_aitchison_shares.png)



*Aitchison geometry disciplinary shares for six leading fields.*

| field_name                                   |   2015–19 |   2020–24 |
|:---------------------------------------------|----------:|----------:|
| Agricultural and Biological Sciences         |     0.085 |     0.600 |
| Biochemistry, Genetics and Molecular Biology |     0.267 |     2.247 |
| Earth and Planetary Sciences                 |     0.699 |     0.927 |
| Environmental Science                        |     0.212 |     0.771 |
| Mathematics                                  |     0.865 |     0.971 |
| Medicine                                     |     0.018 |     0.158 |

Field-normalized prevalence per 10,000 for the leading fields of Aitchison geometry.

![Shapley value analysis annual matches for five leading fields, 2010–2025 (2025 shown descriptively).](figures1/08_shapley.png)

*Shapley value analysis annual matches for five leading fields, 2010–2025 (2025 shown descriptively).*

![Shapley value analysis disciplinary shares for six leading fields.](figures1/08_shapley_shares.png)

*Shapley value analysis disciplinary shares for six leading fields.*

| field_name                          |   2015–19 |   2020–24 |
|:------------------------------------|----------:|----------:|
| Computer Science                    |     2.353 |    24.398 |
| Decision Sciences                   |    14.989 |    24.798 |
| Economics, Econometrics and Finance |     9.764 |    13.404 |
| Engineering                         |     1.187 |     4.864 |
| Medicine                            |     0.049 |     2.046 |
| Social Sciences                     |     0.440 |     1.110 |

Field-normalized prevalence per 10,000 for the leading fields of Shapley value analysis.

Aitchison geometry is consistent with a transition toward biological applications, including the plausible microbiome case discussed earlier. Shapley values show a shift from economics toward computer science, consistent with their reuse for machine learning explanation. These historical explanations require independent publication-level validation; no causal attribution is made here.

## 7. Related methods: compositional data analysis

![Figure 9. Diversity trajectories of related compositional methods.](figures1/09_compositional_family.png)

*Figure 9. Diversity trajectories of related compositional methods.*

| Model                       |   2010–14 |   2015–19 |   2020–24 |   Growth latest/earliest |
|:----------------------------|----------:|----------:|----------:|-------------------------:|
| Aitchison geometry          |     0.028 |     0.069 |     0.275 |                    9.919 |
| Centered log ratio          |     0.040 |     0.170 |     0.743 |                   18.439 |
| Compositional data analysis |     2.788 |     4.303 |     6.802 |                    2.440 |
| Isometric log ratio         |     0.043 |     0.113 |     0.222 |                    5.155 |

Table 5. Prevalence per 10,000 for related methods. Differences motivate a hypothesis of selective mathematical diffusion, not proof of it.

## 8. Longitudinal mapping (44 models with raw counts)

![Annual classified publication matches for the 44 models with available raw counts; shaded region 2025–2026. Counts use a symmetric log axis; diversity uses a common 0–26 scale.](figures1/10_annual_counts.png)

*Annual classified publication matches for the 44 models with available raw counts; shaded region 2025–2026. Counts use a symmetric log axis; diversity uses a common 0–26 scale.*

![Annual effective disciplinary diversity for the 44 models with available raw counts; shaded region 2025–2026. Counts use a symmetric log axis; diversity uses a common 0–26 scale.](figures1/11_annual_diversity.png)

*Annual effective disciplinary diversity for the 44 models with available raw counts; shaded region 2025–2026. Counts use a symmetric log axis; diversity uses a common 0–26 scale.*

![Figure 12. Field-normalized prevalence heatmap for 2020–2024 (44 models with raw counts).](figures/12_field_heatmap.png)

*Figure 12. Field-normalized prevalence heatmap for 2020–2024 (44 models with raw counts).*

## 9. Baseline and limitations

![Figure 13. Classified OpenAlex publication baseline. See below about the recent changes.](figures1/13_baseline.png)

*Figure 13. Classified OpenAlex publication baseline. See below about the recent changes in coverage.*

The classified baseline totals for 2024–2026 are 2024: 10,415,525, 2025: 13,033,731, 2026: 17,067,773. The sharp recent increase merits investigation before interpreting normalized rates. Automated classification, changing coverage, heterogeneous query specificity, overlapping model categories, false positives and low counts may influence all results. Early matches for SHAP and other recently introduced methods warrant inspection. The seven new query expressions are available in the supplied manifest; article-level evidence is not available. Exploratory change-point regression is reported below; no confirmatory testing or manual publication validation was performed. Source-field shares and Rao–Stirling diversity were not computed because their required historical and distance definitions are absent.

## 10. Relevance to AI-assisted scientific discovery

The results establish a historical descriptive baseline for studying how mathematical knowledge appears across scientific fields. A future study can separately map AI-assisted scientific reasoning, literature-based discovery, hypothesis generation, analogical matching, mathematical discovery and scientific problem-solving, distinguishing those uses from coding, writing and routine data analysis. A direct test of the acceleration hypothesis would compare AI-assisted and conventional discovery on validated cross-domain matching accuracy, time to identify a useful method, adaptation effort and time to empirical validation. Neither entropy nor JSD alone measures scientific problem-solving speed or proves AI involvement.


## 11. Seven newly added model categories

| Model                        |   N 2010–14 |   Rate 2010–14 |   N 2015–19 |   Rate 2015–19 |   N 2020–24 |   Rate 2020–24 |   Rate growth (latest/previous) |
|:-----------------------------|------------:|---------------:|------------:|---------------:|------------:|---------------:|--------------------------------:|
| Kalman filter                |       49348 |         12.204 |       73700 |         15.810 |      110055 |         22.314 |                           1.411 |
| Graph/network dynamics       |       25343 |          6.267 |       44745 |          9.599 |       75242 |         15.256 |                           1.589 |
| Agent-based models           |       24123 |          5.966 |       36885 |          7.913 |       55286 |         11.209 |                           1.417 |
| Markov decision processes    |       11263 |          2.785 |       21269 |          4.563 |       53102 |         10.767 |                           2.360 |
| Diffusion–advection models   |       20225 |          5.002 |       26472 |          5.679 |       34587 |          7.013 |                           1.235 |
| SIR compartmental models     |        4493 |          1.111 |        7867 |          1.688 |       28053 |          5.688 |                           3.370 |
| Bayesian hierarchical models |        6650 |          1.645 |       11195 |          2.402 |       17123 |          3.472 |                           1.446 |

| Model                        |   Delta D |   JSD | Dominant 2015–19   | Dominant 2020–24   |   Adjusted D previous |   Adjusted D latest |
|:-----------------------------|----------:|------:|:-------------------|:-------------------|----------------------:|--------------------:|
| SIR compartmental models     |    -1.125 | 0.034 | Mathematics        | Mathematics        |                 3.013 |               2.350 |
| Bayesian hierarchical models |     0.537 | 0.015 | Computer Science   | Medicine           |                13.435 |              14.024 |
| Markov decision processes    |    -0.963 | 0.010 | Computer Science   | Computer Science   |                 6.094 |               6.101 |
| Graph/network dynamics       |     1.010 | 0.009 | Computer Science   | Computer Science   |                14.105 |              15.242 |
| Agent-based models           |     0.438 | 0.009 | Social Sciences    | Social Sciences    |                12.529 |              13.243 |
| Kalman filter                |    -0.199 | 0.004 | Engineering        | Engineering        |                10.564 |              10.697 |
| Diffusion–advection models   |    -0.313 | 0.003 | Mathematics        | Mathematics        |                 6.961 |               6.428 |

Kalman filtering is a high-volume, relatively concentrated method: 110,055 classified matches in 2020–2024, prevalence 22.314 per 10,000, and a 1.411-fold prevalence change. Effective diversity moved from 6.036 to 5.836; normalized JSD is 0.0038. Its dominant field is Engineering. Ordinary and equal-field diversity must be interpreted separately. Graph/network dynamics and Bayesian hierarchical models combine growth with broadening, while SIR and Markov decision processes grow with concentration. These are mention patterns, not demonstrated transfers.

Recent rates (descriptive, per 10,000):

| Model                        |   2024 |   2025 |   2026 |   2024–26 change (%) |
|:-----------------------------|-------:|-------:|-------:|---------------------:|
| Agent-based models           | 12.310 | 13.158 | 13.683 |               11.159 |
| Bayesian hierarchical models |  3.698 |  3.936 |  4.325 |               16.948 |
| Diffusion–advection models   |  7.448 |  7.217 |  8.730 |               17.204 |
| Graph/network dynamics       | 17.904 | 20.840 | 21.696 |               21.182 |
| Kalman filter                | 24.454 | 23.452 | 21.522 |              -11.988 |
| Markov decision processes    | 13.619 | 13.945 | 15.481 |               13.669 |
| SIR compartmental models     |  4.584 |  3.805 |  3.268 |              -28.711 |

## 12. Publication baselines and exploratory inflection points

|    year |   OpenAlex all |   OpenAlex classified |   Dimensions |   Unknown share (%) |
|--------:|---------------:|----------------------:|-------------:|--------------------:|
| 2019.00 |    10184545.00 |            9627557.00 |   6045502.00 |                5.47 |
| 2020.00 |    10704096.00 |            9957818.00 |   6871478.00 |                6.97 |
| 2021.00 |    10200080.00 |            9558577.00 |   7075604.00 |                6.29 |
| 2022.00 |     9997133.00 |            9394870.00 |   7364361.00 |                6.02 |
| 2023.00 |    10557505.00 |            9994286.00 |   8035417.00 |                5.33 |
| 2024.00 |    10981917.00 |           10415525.00 |   8324529.00 |                5.16 |
| 2025.00 |    14624268.00 |           13033731.00 |   9115700.00 |               10.88 |
| 2026.00 |    20938618.00 |           17067773.00 |   9120919.00 |               18.49 |

| Database            | Window    |   Breakpoint |   Delta BIC |   Before %/yr |   After %/yr |
|:--------------------|:----------|-------------:|------------:|--------------:|-------------:|
| OpenAlex all        | 1980–2024 |         2015 |      -31.38 |          6.38 |         1.49 |
| OpenAlex all        | 1990–2024 |         2013 |      -67.92 |          7.33 |         1.68 |
| OpenAlex all        | 2000–2024 |         2012 |      -65.62 |          7.85 |         1.85 |
| OpenAlex all        | 2010–2024 |         2015 |      -12.19 |          4.66 |         1.34 |
| OpenAlex all        | 2000–2026 |         2009 |       -3.19 |          8.26 |         4.01 |
| OpenAlex all        | 2010–2026 |         2024 |      -37.23 |          2.30 |        36.24 |
| OpenAlex all        | 2015–2026 |         2024 |      -39.17 |          1.36 |        39.03 |
| OpenAlex classified | 1980–2024 |         2015 |      -36.11 |          6.46 |         1.08 |
| OpenAlex classified | 1990–2024 |         2013 |      -74.26 |          7.43 |         1.34 |
| OpenAlex classified | 2000–2024 |         2012 |      -69.62 |          7.92 |         1.57 |
| OpenAlex classified | 2010–2024 |         2014 |      -14.78 |          5.23 |         1.23 |
| OpenAlex classified | 2000–2026 |         2010 |      -12.37 |          8.15 |         3.32 |
| OpenAlex classified | 2010–2026 |         2024 |      -30.03 |          2.05 |        27.34 |
| OpenAlex classified | 2015–2026 |         2024 |      -36.58 |          1.15 |        29.88 |
| Dimensions          | 1980–2024 |         2001 |     -113.92 |          4.03 |         6.62 |
| Dimensions          | 1990–2024 |         1999 |      -62.14 |          3.33 |         6.54 |
| Dimensions          | 2000–2024 |         2017 |        4.43 |          6.44 |         6.98 |
| Dimensions          | 2010–2024 |         2016 |        0.16 |          5.79 |         7.18 |
| Dimensions          | 2000–2026 |         2024 |        5.23 |          6.57 |         4.96 |
| Dimensions          | 2010–2026 |         2015 |        3.58 |          5.83 |         6.78 |
| Dimensions          | 2015–2026 |         2020 |       -4.62 |          8.29 |         5.77 |

Continuous segmented log-linear regressions compare a single slope (2 parameters) with a hinge model (4 parameters including breakpoint selection). Candidate breakpoints have at least two observations on either side; negative ΔBIC favors the hinge. These are exploratory fits, sensitive to endpoints and serial dependence. OpenAlex acceleration after 2024 is not evidence of a causal AI effect. Dimensions is a different coverage universe, not a matched control. OpenAlex announced major coverage and metadata changes in its [Walden launch](https://blog.openalex.org/openalex-rewrite-walden-launch/); its [current corpus documentation](https://help.openalex.org/data/works/corpus/) clarifies that expansion records are excluded by default. The cached baselines do not establish which changes produced the surge. Six new-run model queries and all baselines are cached; Kalman queries are fresh, introducing a possible retrieval-time mismatch. Requery matched article/review, DOI, stable-source and title/abstract cohorts before causal interpretation.

## 13. Dimensions.AI Aitchison comparison

The previously supplied Dimensions files are retained as a separate comparator, not as part of the seven-model OpenAlex replacement. Aitchison-related counts are normalized against annual Dimensions publication totals; the search definitions and taxonomies differ from OpenAlex.

|     year |   publications |   broad_disciplines |   specialized_disciplines |   publications_without_broad_classification |   publication_change_yoy |   broad_change_yoy |   specialized_change_yoy |    rate |
|---------:|---------------:|--------------------:|--------------------------:|--------------------------------------------:|-------------------------:|-------------------:|-------------------------:|--------:|
| 2015.000 |         63.000 |              13.000 |                    38.000 |                                       3.000 |                   23.000 |              3.000 |                   12.000 |  13.766 |
| 2016.000 |         83.000 |              16.000 |                    38.000 |                                       0.000 |                   20.000 |              3.000 |                    0.000 |  17.182 |
| 2017.000 |         85.000 |              15.000 |                    45.000 |                                       0.000 |                    2.000 |             -1.000 |                    7.000 |  16.274 |
| 2018.000 |        129.000 |              16.000 |                    52.000 |                                       4.000 |                   44.000 |              1.000 |                    7.000 |  23.043 |
| 2019.000 |        128.000 |              18.000 |                    51.000 |                                       1.000 |                   -1.000 |              2.000 |                   -1.000 |  21.173 |
| 2020.000 |        238.000 |              19.000 |                    81.000 |                                       2.000 |                  110.000 |              1.000 |                   30.000 |  34.636 |
| 2021.000 |        352.000 |              18.000 |                    76.000 |                                       5.000 |                  114.000 |             -1.000 |                   -5.000 |  49.748 |
| 2022.000 |        451.000 |              20.000 |                    92.000 |                                      10.000 |                   99.000 |              2.000 |                   16.000 |  61.241 |
| 2023.000 |        551.000 |              17.000 |                    87.000 |                                      60.000 |                  100.000 |             -3.000 |                   -5.000 |  68.571 |
| 2024.000 |        620.000 |              19.000 |                    88.000 |                                       0.000 |                   69.000 |              2.000 |                    1.000 |  74.479 |
| 2025.000 |        750.000 |              17.000 |                    97.000 |                                       0.000 |                  130.000 |             -2.000 |                    9.000 |  82.276 |
| 2026.000 |       1378.000 |              21.000 |                   130.000 |                                       7.000 |                  628.000 |              4.000 |                   33.000 | 151.081 |

|     year |   code_digits |        N |   breadth |   effective_fields |   rarefied_63 |
|---------:|--------------:|---------:|----------:|-------------------:|--------------:|
| 2015.000 |         2.000 |   63.000 |    13.000 |              9.452 |        13.000 |
| 2015.000 |         4.000 |   63.000 |    38.000 |             25.112 |        38.000 |
| 2019.000 |         2.000 |  128.000 |    18.000 |              9.676 |        14.743 |
| 2019.000 |         4.000 |  128.000 |    51.000 |             28.302 |        34.870 |
| 2020.000 |         2.000 |  238.000 |    19.000 |              9.317 |        14.447 |
| 2020.000 |         4.000 |  238.000 |    81.000 |             37.121 |        41.224 |
| 2024.000 |         2.000 |  620.000 |    19.000 |              6.627 |        11.837 |
| 2024.000 |         4.000 |  620.000 |    88.000 |             26.410 |        35.590 |
| 2025.000 |         2.000 |  750.000 |    17.000 |              6.944 |        12.129 |
| 2025.000 |         4.000 |  750.000 |    97.000 |             27.340 |        35.480 |
| 2026.000 |         2.000 | 1378.000 |    21.000 |              7.556 |        13.173 |
| 2026.000 |         4.000 | 1378.000 |   130.000 |             34.181 |        38.258 |

The rarefaction reference is 63 publications. Expected field richness is the sum of field-specific probabilities of at least one appearance in a sample drawn without replacement. The rise in observed specialized field richness is much larger than the change in rarefied richness; effective diversity measures assignment shares rather than unique papers. Multiple field assignments are permitted in Dimensions. Independent cross-database agreement on increasing prevalence does not establish identical search cohorts or causal diffusion.

![Dimensions field richness and rarefaction](figures1/14_dimensions_richness.png)

## 14. Reproducibility and limitations

- `data/prevalence_50.csv`, `diversity_50.csv`, `redistribution_50.csv`: complete 50-category pooled comparisons; original 43 values retain report precision.
- `data/model_field_year_counts_44.csv` and `model_entropy_*.csv`: raw and recomputed metrics for 44 categories only. The other six categories require the missing intermediate Travelmath raw archive.
- `data/previous_43_results.md`: original report used as the authoritative pooled baseline.
- `data/query_manifest.csv` and `run_config.json`: new seven-model provenance.
- `data/publication_baselines.csv`, `breakpoints.csv`: annual baseline and exploratory fits.
- `compute_model_entropy.py`: original metrics script. `build.py`: integration and figure code (requires source archives and prior Dimensions files at the paths specified).

Figures 1–6 show all 50 categories; orange bars/points denote the seven additions. Annual and field heatmap figures explicitly cover 44 only. The 2025–2026 period is provisional; query matches overlap and cannot be summed as unique works. No causal attribution to AI, no publication-level validation, and no inferred missing annual series.
