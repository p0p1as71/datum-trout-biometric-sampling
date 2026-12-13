# L01 — Auditoría de fuentes externas / External-source audit

## Evidencia / Evidence — 2026-12-13

Bolzonella et al. (2022), Open Research Europe 2:63, https://doi.org/10.12688/openreseurope.14740.1. Data: https://doi.org/10.5281/zenodo.6538136. The article declares CC BY 4.0 for data and MPL 2.0 for code; the inspected article version has a non-approved peer-review report. Zenodo archive itself inaccessible in this session. Alternative source: authors' public GitHub repository https://github.com/matteobolzonella/IBM-PD, inspected main commit 78d3e885839751c4bce40dfe87111a5e227300c9. Equivalence with the archived Zenodo release remains unverified.

| Archive | Git blob SHA-1 | Bytes |
|---|---|---:|
| calibration.zip | d748b974058ceaa8056449a03638b47efd822051 | 498753 |
| validation.zip | 46484f88a17a7a6f5f18fd5012b7ac06c4273979 | 104495 |
| Simulation_ideal_cycle.zip | a796188dda14a2ac60186179202e21f889e61866 | 228816 |

ZIP directories inspected in all three archives. Both Biomass_daily_original_data.CSV files decompressed via connector-based analysis; member CRC verified. Daily statistics use all positive finite weights with parseable timestamps, without removing repeated timestamp/weight records. No unique fish identifiers available in these CSVs. The 200-reading threshold below is an exploratory descriptive restriction, not a sampling recommendation.

| Metric / Métrica | 2019 validation | 2020 calibration |
|---|---:|---:|
| Positive readings / Lecturas positivas | 9469 | 147226 |
| Days with readings / Días con lecturas | 10 | 79 |
| Days with >=200 readings / Días con >=200 lecturas | 6 | 74 |
| Median daily CV (%) / Mediana diaria del CV (%) | 23.524542 | 28.084123 |
| P10 daily CV (%) | 22.190761 | 26.717941 |
| P90 daily CV (%) | 24.239017 | 34.709106 |
| Exact repeated raw records / Registros brutos repetidos exactos | 295 | 61885 |

CV = 100 * sample SD / arithmetic mean. P10/P90 use linear interpolation across eligible days. Repeated raw records may be legitimate same-minute equal-weight readings; no deletion justified. Results describe sensor readings rather than a known census. Headers have export date ranges inconsistent with observation timestamps; grouping used observation timestamps. No individual manual 50/200-fish weights identified in the inspected archives. The article describes manual samples of 50 fish in 2019 and 200 in 2020; year, size and conditions are confounded. MAweight.csv contains time series of mean weights, not individual manual weights. The 5000-fish trajectories in Weight_pop_withmort_divided are simulated according to the article and remain uninspected.

Royer & Pastres: https://doi.org/10.5281/zenodo.7309038, CC BY 4.0 confirmed on Zenodo. Archive MD5 f7571e6edc47bb8421205ce2161b0f20. Current download blocked. The internal report dated 2026-11-14 documents IN.csv and OUT.csv (696 hourly rows each), with temperature, dissolved oxygen, VAKI weight and biomass. Weight appears smoothed; use temperature as a candidate forcing, not independent weight ground truth. These details are historical report evidence, not a fresh inspection. Potential shared site/campaign with Bolzonella requires checking before claiming independence.

## Castellano — interpretación

Los datos italianos permiten caracterizar la dispersión de lecturas reales del sensor y diseñar escenarios de remuestreo. No demuestran la precisión de biometrías manuales, ni permiten identificar peces distintos o conocer el peso medio de todo un estanque. Los tamaños 50 y 200 pertenecen a campañas diferentes: no constituyen una comparación controlada. Las trayectorias simuladas publicadas serán útiles para evaluar el método con verdad simulada, no como observaciones de campo.

## English — interpretation

The Italian data characterize dispersion in actual sensor readings and support resampling scenario design. They do not establish the precision of manual biometrics, identify unique fish or provide a whole-pond mean ground truth. The 50- and 200-fish samples are from different campaigns, not a controlled comparison. Published simulated trajectories may provide a synthetic ground truth, not field observations.

## Pending / Pendiente

Acquire and preserve original archives in DATUM LAB, repeat daily statistics in Python, verify Parquet equivalence using Arrow and DuckDB, and compare the results with this audit. A standalone acquisition runner has been prepared as a local deliverable, SHA-256 221f57f36aa9e4e3b103e8da16643e23e5d0b69895f71494bdc5694f851b09eb; syntax and synthetic checksum/parser tests passed, live VPS execution pending. The runner does not retrieve the large trajectory archive. No raw third-party data uploaded here. No farm data or production intervention. No public release authorized.
