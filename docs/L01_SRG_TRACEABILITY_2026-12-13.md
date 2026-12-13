# L01 — Cotejo de manifiestos SRG / SRG manifest reconciliation

Date / Fecha: 2026-12-13 · L01-SRG-001 · supplemental record / registro complementario.
Evaluator / Evaluador: ChatGPT (GPT-6.2), documentary check, not independent scientific reviewer. Acceptance authority / Autoridad: owner of DATUM LAB. References: [SRG record](L01_SRG_RECORD_v0.1.md), [E04 acquisition](L01_ACQUISITION_RUN_2026-12-13.md), [R01 evidence](L01_R01_EVIDENCE_2026-12-13.md). SRG normative blob a0840b5c1dff7cd06a9ab6077ba82d9ec7ace293 on datum-lab- main rechecked.

## Evidence boundary / Límite de evidencia

ES: Tres manifiestos JSON suministrados por el responsable en la salida de terminal, analizados como objetos JSON. No se accedió directamente al VPS ni se recalculó ningún experimento. Se cotejaron huellas entre manifiestos y archivos locales, y blobs Git de los ejecutores. Conformidad documental y controles técnicos comunicados, no verificación física independiente de todos los archivos del VPS.
EN: Three JSON manifests supplied by the owner as terminal output, parsed as JSON objects. No direct VPS access or experiment rerun. Digests reconciled across manifests and local files, and runner Git blobs checked. Documentary conformity and reported technical checks, not independent physical verification of all VPS files.

- Acquisition / Adquisición: L01-fuentes-7i29k748/evidence.json, UTC 2026-12-13T16:33:40.322445+00:00, complete.
- R01: DATUM-L01-v0.2-20261213T205340415804Z/evidencia.json, REPRODUCCION_COMPUTACIONAL_VERIFICADA.
- Presentation / Presentación: same R01 identifier under work, presentation.json. Preserve originals in VPS; this is a documentary summary, not a replacement.

## Source and code identity / Identidad de fuentes y código

| File / Archivo | SHA-256 |
|---|---|
| bolzonella_calibration.zip | edac4043802495a6dd148b2ae1fb72fcb030c26340d4b8a7a903f9a090869afa |
| bolzonella_validation.zip | c43efd3808cfc2b04badf0762398c957f91cc48677a23fd8627128d1b33b05d4 |
| bolzonella_ideal_cycle.zip | 750a19a2db22ce848c069ecff0157355736fa7d9acd440f3bcdf76733bba61f8 |
| royer_7309038.zip | 1492ec8f094524c05a653cfe39beda4653f4362ec5d21f311ab6f5b89b85fcdd |
| Data_trout_Vandeputte_2022.xlsx | b891a32af219c83845d2cc36adaf989d61d8c838d04163a3390bd64a70abcc25 |
| DATUM_L01_recuperar_fuentes.py | 221f57f36aa9e4e3b103e8da16643e23e5d0b69895f71494bdc5694f851b09eb |
| DATUM_L01_bilingue.py | d4c362416cd5116fc79de349677ed5cd9441158ed9e543f9231db6fc38e99686 |

ES: Los cuatro ZIP figuran verified; tres anclados al commit de autores 78d3e885839751c4bce40dfe87111a5e227300c9 mediante Git SHA-1, Royer mediante MD5 de Zenodo f7571e6edc47bb8421205ce2161b0f20. No se verifica equivalencia del depósito Zenodo de Bolzonella. SHA-256 del Excel y ambos ejecutores coincide con copias locales. Git hash-object de las copias locales coincide con blobs de GitHub: bilingue 48ec6bac4bb9dfb47e4659df2915abfe9e29ff04; recuperador 81515c82ea764ce8929a379d834bce9268d3c2d1, incorporado con commit 510247e0bea7a75da344d14e74154afb6b5aa9a0. Lectura posterior confirmó identidad del blob. El hash del código piloto v0.1 declarado en manifiesto (7dd2bde3dfab57aab064915f9d12e87feeadb9a40e087310d4faed3213203df3) no se ha cotejado con el archivo original de ese código en este control.
EN: All four ZIPs report verified; three pinned to the authors' commit via Git SHA-1, Royer via Zenodo MD5. Equivalence of the Bolzonella Zenodo deposit is unverified. Workbook and both runner SHA-256 values match local copies. Local Git hash-object matches the GitHub blobs listed above; acquisition runner readback verified. The v0.1 pilot-code digest reported in the manifest has not been compared against the original pilot-code file in this check.

## Derived tables / Tablas derivadas

| Parquet | Rows / Filas | SHA-256 |
|---|---:|---|
| bolzonella_calibration_readings | 147226 | 2b79e1789c76af024749a469d53fa79e5e9676c4405bc3151b8904afde8eb7c0 |
| bolzonella_calibration_daily | 79 | 38a097a0b033c9f936478cd6286ec97545c09c91892c6f9cfd8c08d0c89ee268 |
| bolzonella_validation_readings | 9469 | b789d21cb1705c429e4c1da0f2c719410b362c32d93eae43e225ea5f875982d1 |
| bolzonella_validation_daily | 10 | 12aef1cc4655b23fef7ed21062da3d99b8189e3b75947d63787ea35dcccb1e11 |
| pesos_publicados_250d | 600 | 0a6e57230caf8b53f0ebefb65aecc2bede28a4e2aa1b8553c335e4d7447cd002 |
| A_montecarlo | 420 | 47b344983949e3dd360af2ebadcb935f8a987c7c6a5dfb405af6b99692d0c3be |
| B_descriptivos | 2 | d5b8b7ba2388a998f3a6b80b85d5a5641870371d1d171c17d32add8fd518b0fe |
| B_remuestreo | 13 | a2ac2cca148715de14aa7bad3541d499e4f8bbca038848ce0ce827655eab34be |
| C_frecuencia | 112 | 7ebd6fc5da4a8605fa5f6de188001ef62cedb56ee56babdba09477b5f5eb68d5 |

All nine report Arrow and DuckDB checks passed; no new promotion to datasets/validados. / Los nueve comunican controles Arrow y DuckDB superados; no se promocionan al almacén de validados.

## CSV lineage / Linaje CSV

| CSV | Common SHA-256 / SHA-256 común: pilot, R01, presentation |
|---|---|
| A_montecarlo.csv | 8df06429c209966aa172a4ddc1d1ab500b4fdece09a6b44bd538a8aba8ccbace |
| B_descriptivos.csv | dd08f89f27c8d37b2525e90d3dd67945d00775c884fbeb6b3bd69bdd16de34fe |
| B_remuestreo.csv | 667fbdae35241a9a7c35c4e199517d3c98967e2481ca167717540996c0f6bed3 |
| C_frecuencia.csv | 7394faa2e72d7835250ae14b2ad45afb1b0aa72ebb142d436ebb314f9f8e5532 |

Parsed comparison: four baseline/current digest pairs equal, four presentation/current pairs equal. R01 comparison atol=rtol=1e-8, byte identity reported true. / Cotejo de cuatro pares de cada tipo correcto; identidad de bytes comunicada.

## Environment / Entorno
Python 3.13.18, pandas 3.1.0, PyArrow 25.0.0, DuckDB 2.0.0 in both runs. R01 additionally NumPy 2.5.4, openpyxl 3.1.5, matplotlib 3.11.2. Seed 20261213, 10000 replicates. No nbformat version in manifest; do not infer. Pandas float_precision deprecation retained as nonblocking maintenance issue.

## Presentation / Presentación
ES: 11 artefactos declarados, 6 gráficos, 2 HTML, 2 QMD y un IPYNB. La inspección del código confirma que las dos vistas usan los mismos conjuntos de tablas y series, con traducción de etiquetas. No se inspeccionaron los HTML efectivos del VPS. No se declara equivalencia semántica/numeral completa de las vistas finales, ejecución de notebook ni render Quarto. Los QMD son fuentes preparadas; Quarto no ejecutado. Los grupos Control/Selected conservan sus identificadores originales. 
EN: 11 artifacts reported, six figures, two HTML, two QMD and one IPYNB. Code review confirms both views use the same table sets and series with translated labels. Actual VPS HTML files were not inspected. Full semantic/numerical parity, notebook execution and Quarto rendering not claimed. QMD sources prepared, Quarto not run. Control/Selected group identifiers preserved.

## SRG gate update / Actualización de controles SRG
| Control | Finding / Dictamen | Limit / Límite |
|---|---|---|
| E04 acquisition | CONFORME / CONFORMING | Reported checks and manifests reconciled; rights final review separate |
| R01 computational reproduction | CONFORME / CONFORMING | Reported checks and manifest; runner identity matched |
| ES/EN input lineage | CONFORME / CONFORMING | Same CSV digests |
| ES/EN final output parity | PENDIENTE / PENDING | Inspect actual reports, not just hashes |
| Quarto and notebook | PENDIENTE / PENDING | Manifest explicitly says not run |
| Scientific field validation | NO EVALUABLE / NOT EVALUABLE | No suitable independent pond reference |
| C01 prospective design | PENDIENTE / PENDING | Owner approval before confirmatory execution |
| Publication | PENDIENTE / PENDING | Specific human authorization, source and rights review |

ES: No repetir experimentos superados. C01 no se ha ejecutado. Decisión propuesta: pasar a revisión humana de los criterios candidatos C01 v0.1 de la ficha SRG, antes de generar resultados. Las deficiencias de presentación son controles separados, no bloquean la preparación del diseño C01. No se declara aceptación científica ni se autoriza difusión.
EN: Do not repeat successful experiments. C01 has not run. Proposed decision: proceed to owner review of candidate C01 v0.1 criteria in the SRG record before producing results. Presentation gaps are separate controls and do not block preparation of the C01 design. No scientific acceptance or release authorization claimed.

AI record / Registro IA: ChatGPT parsed the supplied logs, compared digests with local files and GitHub, reviewed presentation code and recorded this supplement. Human execution evidence supplied by owner; independent review and acceptance remain separate. No experiment rerun, infrastructure change, publication or historical evidence overwrite.
