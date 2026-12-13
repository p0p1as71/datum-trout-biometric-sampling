# Simulation-based evaluation of two-stage adaptive biometric sampling for rainbow trout

**DRAFT FOR REVIEW · Unpublished · SRG v0.1**

Ricardo Rubio Albacete · DATUM LAB · ORCID: 0009-0000-2425-584X (facilitado por el autor / author-provided).

Versión / Version 0.1 · 2026-12-13.

## Abstract

The number of fish needed to estimate mean body weight depends on dispersion and capture design. We evaluated a two-stage adaptive procedure against fixed samples of 100 and 200 fish. Lognormal and gamma distributions, six coefficients of variation (CV 10–40%) and four multiplicative biases (−3, 0, +3 and +7%) were simulated, with 10,000 replicates per scenario. The rule uses 50 initial observations and an independent final sample of 50–350, targeting absolute relative error ≤3%. Before execution, two criteria were specified per unbiased scenario: lower 95% Wilson bounds ≥0.94 for the probability of attaining the target and for coverage of the nominal 95% confidence interval. Eight of twelve adaptive scenarios met both; four failures occurred at CV 30 and 40%. All four CV 10 and 15% scenarios also met the criterion of mean effort below 200. However, descriptive comparison shows fixed 100 is sufficient at the low CVs studied. The method does not correct the imposed multiplicative bias. This is computational evidence, not validation of field biometrics.

## Introduction

Estimating mean weight is one component of biomass estimation: if the fish count N is exact, the relative error of N times mean weight equals the relative error of mean weight. With uncertain counts, both errors contribute. Representativeness has been studied in rainbow trout using dip-net methods [1] and in salmon through comparison with fully measured groups [2]. Pilot-based sample size determination is also established [3]. The limited contribution here is evaluation of a particular, capped, reproducible rule for an aquaculture problem; no novelty of the statistical principle or universal superiority is claimed.

The exploratory L01-E01–E04 pilot preceded C01. In Vandeputte [6], 600 published weights at 250 days (360 control, 240 selected) were treated as observed finite references, not pond censuses. In Bolzonella [7], 147,226 and 9,469 sensor readings characterized dispersion: median daily CVs of 28.08% and 23.52%, respectively, on days with ≥200 readings. The same fish may be recorded repeatedly. Publication [7] does not independently validate C01. Royer [8] provides environmental time series, not admissible weight ground truth; it was not used in C01. These sources contextualize CVs, but C01 data are entirely simulated and were not fitted to them.

## Methods — ADEMP framework [4]

**Aim and estimand.** Estimate true population mean μ=1 on a relative scale, comparing precision, coverage and effort. H1: the rule can satisfy precision with mean effort below 200 at low CV. H2: increasing n alone does not remove capture bias; the multiplicative scenario is a sensitivity check, not an empirical test of the mechanism.

**Data generation.** Positive independent and identically distributed (iid) observations, a large-population approximation. For fractional CV c, lognormal with σ²=ln(1+c²), log-mean −σ²/2; gamma with shape 1/c² and scale c². Both have mean 1 and standard deviation c. The captured distribution is multiplied by 1+b, with b ∈ {−0.03, 0, 0.03, 0.07}. This preserves CV and shifts the observed mean; it does not model spatial clustering, complex selection or recapture. Two distributions, six CVs (10, 15, 20, 25, 30, 40%) and four biases yield 48 scenarios with 10,000 replicates each.

**Methods.** Independent pilot of 50; estimated CV ĉ=s/μ̂. Final sample size n=clip(ceil((1.96×1.15×ĉ/0.03)²),50,350). The 1.15 factor is a heuristic frozen before C01, not a validated constant. Mean estimation uses the final sample only, with a two-sided Student interval: mean ± t(0.975; n−1)×s/√n. Total effort is 50+n. Fixed comparators use the first 100 or 200 values of the same final stream without paying pilot effort. Comparisons are paired, not three independent sets of replicates.

**Performance measures and prior rules.** Error e=100×(estimated mean−1), MAE, RMSE, P95 of |e|, proportion |e|≤3, Student interval coverage, effort and the proportion of uncapped sizes exceeding 350. Both proportions receive 95% Wilson intervals [5]. C01a requires both lower bounds ≥0.94 in each unbiased adaptive scenario. C01b additionally requires mean effort <200 at CV 10 and 15%. No success threshold was specified for biased scenarios; C01c is descriptive. C01d requires an independent field reference that is unavailable. Applying the two thresholds to fixed comparators is a subsequent descriptive interpretation, not an additional confirmatory criterion. Scenarios are not pooled to conceal failures.

**Governance and computation.** Design and criteria were frozen after exploratory work but before C01 outcomes; human authorization was recorded before execution. Seed 20261214; PCG64, 48 substreams ordered by distribution, CV and bias, each split into pilot and final streams. Checks included moments of the 3.5 million final values per scenario, deterministic results, bounds, completeness and Arrow/DuckDB equivalence. Both language versions share the numerical results. Supplemental Monte Carlo uncertainty was calculated subsequently from existing outputs, without new simulations.

## Results

Table 1 presents all unbiased adaptive scenarios. Coverage met its threshold in all twelve, whereas the probability of attaining the 3% error target failed in the four CV 30 and 40% cases. At CV 25%, approximately 47% of replicates hit the upper size cap through truncation (requested more than 350 final observations). At CV 30% this proportion was 93–95%, and at CV 40% virtually 100%. C01a: 8/12; C01b: 4/4.

Comparators are presented in Figure 1 and the full CSV. At CV 10 and 15%, fixed 100 descriptively meets both thresholds at lower mean effort than adaptive. At CV 20%, fixed 200 does so at lower effort. At CV 25%, fixed 200 fails the precision criterion while adaptive succeeds. At CV 15%, adaptive effort P95 is 224–225 despite mean effort below 200. Thus lower mean effort is not a guarantee of a 200-fish maximum for every sample.

With +7% bias, adaptive mean error remains between 6.974 and 7.017%. This is expected when the distribution mean is shifted; it does not quantify actual capture bias. All 144 scenario-method rows and 96 paired comparisons are retained, including unfavorable outcomes.

**Table 1.** Unbiased adaptive scenarios; LB: lower bound, cap hit: uncapped size >350.

| Distribution | CV (%) | Mean effort | P95 error (%) | Attain. (%) | Wilson LB (%) | Coverage (%) | Wilson LB (%) | Cap hit (%) | C01a | C01b |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| lognormal | 10 | 108.65 | 2.593 | 97.60 | 97.28 | 94.89 | 94.44 | 0.00 | PASS | PASS |
| lognormal | 15 | 177.75 | 2.673 | 97.14 | 96.79 | 95.03 | 94.59 | 0.00 | PASS | PASS |
| lognormal | 20 | 275.10 | 2.707 | 96.61 | 96.24 | 94.67 | 94.21 | 1.31 | PASS | NA |
| lognormal | 25 | 370.56 | 2.764 | 96.83 | 96.47 | 94.98 | 94.53 | 47.25 | PASS | NA |
| lognormal | 30 | 397.65 | 3.216 | 93.37 | 92.87 | 94.62 | 94.16 | 93.06 | FAIL | NA |
| lognormal | 40 | 399.99 | 4.160 | 84.25 | 83.52 | 95.09 | 94.65 | 99.99 | FAIL | NA |
| gamma | 10 | 108.74 | 2.584 | 97.64 | 97.32 | 94.80 | 94.35 | 0.00 | PASS | PASS |
| gamma | 15 | 177.73 | 2.666 | 97.47 | 97.14 | 95.20 | 94.76 | 0.00 | PASS | PASS |
| gamma | 20 | 275.60 | 2.714 | 97.01 | 96.66 | 94.75 | 94.30 | 0.87 | PASS | NA |
| gamma | 25 | 372.22 | 2.784 | 96.61 | 96.24 | 94.86 | 94.41 | 47.63 | PASS | NA |
| gamma | 30 | 398.45 | 3.146 | 93.69 | 93.20 | 94.94 | 94.49 | 94.95 | FAIL | NA |
| gamma | 40 | 400.00 | 4.146 | 83.88 | 83.15 | 95.25 | 94.82 | 100.00 | FAIL | NA |

**Figure 1.** P95 absolute error; lines: maximum across distributions, bands: min–max.

![Precision](../figures/precision_en.png)

**Figure 2.** Mean effort, same descriptive bands.

![Effort](../figures/effort_en.png)

**Figure 3.** Mean signed error by imposed bias.

![Bias](../figures/bias_en.png)

## Discussion

The rule is useful only under specific conditions. Its low-CV cost is penalized because 50 pilot fish inform size but not final estimation. Keeping stages independent avoids reusing observations that determined n; it does not guarantee exact Student intervals for arbitrary distributions. The 1.15 factor and 400 maximum are design choices, not production parameters. A known-CV normal approximation gives n≈(1.96c/0.03)²: 385 final observations at CV 30% and 683 at CV 40%, approximately explaining failure under the 350-final cap. This explanation follows the results and is not another experiment.

Wilson bounds quantify Monte Carlo uncertainty in proportions. They are neither biological uncertainty nor a simultaneous 95% guarantee across all scenarios. A well-calibrated 95% interval can be too wide for the ±3% target. With 10,000 replicates, a proportion of 0.95 has a Monte Carlo standard error of approximately 0.218 percentage points. The supplemental table provides standard errors for coverage, attainment, mean signed error and MAE; uncertainty intervals for P95 and paired differences have not been quantified. A new seed would offer an additional stability check, distinct from reproducing the frozen seed.

Limitations: dependence between fish, pond heterogeneity, finite population sizes, welfare or operating time, count error, measurement error and longitudinal dynamics were not modeled. Both distributions are idealizations. Capture bias was imposed as a uniform shift that leaves relative dispersion unchanged; real selection may change both. The earlier published data do not provide external validation. Optimality is not claimed. A future variant could use a reliable historical CV, compare equal budgets or assess combining pilot and final samples with appropriate inference; it would require a new prospective protocol rather than retrospective tuning of C01.

## Conclusions

Under the simulated iid conditions, the two-stage adaptive method met specified criteria at CV 10–25% and failed at CV 30–40% under a 400-fish cap. At low CV it reduced mean effort versus fixed 200, but simpler comparators were preferable according to the stated criteria and costs in several scenarios. Increasing sample size does not correct systematic bias. No production protocol or recommended sample size for an actual farm follows from these results. Transfer requires an independent reference and a design addressing capture representativeness.

## Availability, declarations and reproducibility

No animal or company data were collected for C01. Data are synthetic; the runner, tables, derived replicate arrays and manifest reconstructed from two owner-supplied outputs are preserved. All 48 derived-array digests and both CSV SHA-256 digests match between the local environment and the VPS manifest. The VPS was not independently physically inspected. The first local run was interrupted: 44 intact scenarios were retained, one truncated NPZ was retained in the historical archive, and four remaining scenarios were regenerated; the later VPS run completed with 50 verified Parquet tables. The truncated file is excluded from the deposit candidate. Prior authorization, protocol and SRG audit remain versioned in the private repository. Licenses for original work, funding, conflicts, contributions and affiliation must be confirmed by the author before release. No third-party original data are redistributed.

**AI:** ChatGPT assisted with design, code generation, interruption recovery, analysis, documentation and drafting/translation; the owner authorized the protocol and ran scripts in DATUM LAB. Deterministic checks and evidence review do not constitute independent scientific review. The human author must review and approve text and declarations before dissemination.

## References

1. Thorburn MA (1992). The randomness of samples collected by dip-net methods from rainbow trout in tanks. Aquaculture 101:385–390. https://doi.org/10.1016/0044-8486(92)90041-I
2. Nilsson J, Folkedal O (2019). Sampling of Atlantic salmon Salmo salar from tanks and sea cages is size-biased. Aquaculture 502:272–279. https://doi.org/10.1016/j.aquaculture.2018.12.053
3. O’Neill B (2022). Sample size determination with a pilot study. PLOS ONE. https://doi.org/10.1371/journal.pone.0262804
4. Morris TP, White IR, Crowther MJ (2019). Using simulation studies to evaluate statistical methods. Statistics in Medicine 38:2074–2102. https://doi.org/10.1002/sim.8086
5. Wilson EB (1927). Probable inference, the law of succession, and statistical inference. JASA 22:209–212. https://doi.org/10.2307/2276774
6. Vandeputte M et al. (2022). Realised genetic gains on growth, survival, feed conversion ratio and quality traits after ten generations of multi-trait selection in rainbow trout Oncorhynchus mykiss, fed a standard diet or a “future” fish-free and soy-free diet. Aquaculture Reports 27:101363. https://doi.org/10.1016/j.aqrep.2022.101363. Dataset V1: https://doi.org/10.15454/EDIKCU
7. Bolzonella M, Royer E, Lima AC, Pastres R (2022). Predicting farmed rainbow trout weight distribution to improve feeding practice: an individual-based model approach. Open Research Europe 2:63, version 1 (review status in indexed version: one not approved). https://doi.org/10.12688/openreseurope.14740.1. Data and code: https://doi.org/10.5281/zenodo.6538136; https://github.com/matteobolzonella/IBM-PD
8. Royer E (2022). Royer & Pastres, Kalman Filter applied to Oxygen estimation in Land-based Aquaculture (dataset v1). Zenodo. https://doi.org/10.5281/zenodo.7309038
