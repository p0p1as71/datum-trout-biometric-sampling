# L01-C01 v0.1 — Revisión editorial y científica / Scientific and editorial review

**Status / Estado:** private review candidate, not approved for publication / candidato privado, sin aprobación de publicación. Date: 2026-12-13 (study/conversation date). Evaluator: ChatGPT GPT-6.2; the AI also assisted the original study, so this is not independent peer review. Responsible author/authority: Ricardo Rubio Albacete.

## ES
Revisión asistida completada sin nuevas simulaciones, cambios de criterios, instalación ni modificación de infraestructura. Se consultó SRG v0.1 (blob a0840b5c1dff7cd06a9ab6077ba82d9ec7ace293), instrucciones maestras v1.1 y directrices v1.0. El manuscrito se limita a C01, evaluación computacional de la media con censo idealizado; no prueba un método de biomasa o frecuencia de muestreo en campo. A/B/C y E04 conservan carácter exploratorio.

Se cotejaron las 48 matrices derivadas locales válidas (44 de la ejecución parcial, 4 regeneradas) con los digests declarados en el manifiesto VPS: 48/48 coinciden. Ambos CSV coinciden byte a byte según SHA-256. Los 50 Parquet constan verificados por Arrow/DuckDB en el manifiesto aportado, no se copiaron ni se inspeccionaron físicamente desde este entorno. Se construyó una reconstrucción JSON identificada como tal a partir de los dos fragmentos comunicados; el original se conserva en VPS. No se repitió el experimento.

### Hallazgos críticos
| ID | Hallazgo | Disposición |
|---|---|---|
| CR01 | Piloto independiente de 50 no incorporado a estimación final | Su esfuerzo se contabiliza; limita eficiencia. |
| CR02 | Factor 1,15 y máximo 400 heurísticos | No presentar como óptimos; congelados. |
| CR03 | Comparadores de distinto coste | H1 solo apoyo condicionado frente a 200; fijos más eficientes en varios casos. |
| CR04 | CV 30 y 40 % | C01a falla en 4/12; conservar y comunicar. |
| CR05 | Cobertura y precisión diferentes | Cobertura supera umbral en 12/12; no garantía simultánea del 95 %. |
| CR06 | Sesgo multiplicativo conserva CV | Sensibilidad a supuesto, no mecanismo empírico; H2 no es descubrimiento. |
| CR07 | iid, media 1, ausencia de censo incierto, dependencia, bienestar, dinámica | No extrapolar a operaciones reales. |
| CR08 | Incertidumbre Monte Carlo | Suplemento retrospectivo MCSE para proporciones, error medio y MAE; P95 y diferencias pareadas sin IC MC. No cambiar criterio. |
| CR09 | Una semilla y dos entornos | Reproducción conforme; estabilidad con semilla nueva no probada. |
| CR10 | Datos externos | Vandeputte no es censo; Bolzonella lecturas no individuos, revisión no aprobada en versión indexada; Royer no es referencia de peso. |
| CR11 | Originalidad | Thorburn, Nilsson/Folkedal y O’Neill documentan precedentes; no afirmar descubrimiento del principio. |
| CR12 | Interrupción local | Conservar histórico; excluir NPZ truncado del candidato. |
| CR13 | Derechos, declaraciones y publicación | Revisión final humana pendiente. |
| CR14 | Independencia | Esta revisión no equivale a revisión científica independiente. |
| CR15 | Formato | Markdown ES/EN y HTML estáticos; fuentes QMD preparadas, Quarto no ejecutado. |

### Fuentes y derechos
Revisión bibliográfica dirigida, no sistemática. Thorburn 1992 DOI 10.1016/0044-8486(92)90041-I; Nilsson/Folkedal 2019 DOI 10.1016/j.aquaculture.2018.12.053; O’Neill 2022 DOI 10.1371/journal.pone.0262804; Morris et al. 2019 DOI 10.1002/sim.8086 (ADEMP); Wilson 1927 DOI 10.2307/2276774. Vandeputte DOI 10.15454/EDIKCU: Etalab 2.0 corroborada por metadatos indexados de Recherche Data Gouv y B2FIND; acceso directo fallido. Bolzonella DOI 10.12688/openreseurope.14740.1 y depósito 10.5281/zenodo.6538136: auditoría previa recoge CC BY 4.0 para datos y MPL 2.0 para código; equivalencia de archivos GitHub/Zenodo pendiente y depósito no inspeccionado directamente en esta revisión. Royer DOI 10.5281/zenodo.7309038: CC BY 4.0 comprobada directamente. No se redistribuyen originales externos. Licencias propias propuestas MIT y CC BY 4.0, no concedidas todavía. Autoría, afiliación, financiación y conflictos a confirmar.

## EN
AI-assisted review completed without new simulations, criterion changes, installation or infrastructure changes. SRG v0.1 and governing instructions reviewed. Manuscript scope is C01, computational mean estimation under an idealized count; no field biomass or sampling-frequency method validation. A/B/C and E04 remain exploratory.

All 48 valid local derived-array digests match those declared in the VPS manifest (44 recovered and 4 regenerated). Both CSV hashes match exactly. All 50 Parquet entries report Arrow/DuckDB success; no physical copying or independent VPS inspection. Reconstructed JSON clearly marked and based on two supplied excerpts; original preserved.

| ID | Finding | Disposition |
|---|---|---|
| CR01 | Independent 50-fish pilot excluded from final estimator | Effort counted; limits efficiency. |
| CR02 | Heuristic factor 1.15 and cap 400 | No optimality claim; frozen. |
| CR03 | Unequal comparator budgets | Conditional H1 support versus 200 only; fixed methods more efficient in several cases. |
| CR04 | CV 30 and 40% | C01a fails 4/12; retain and report. |
| CR05 | Coverage vs precision | Coverage threshold passes 12/12; no simultaneous 95% assurance. |
| CR06 | Multiplicative bias preserves CV | Sensitivity to an imposed assumption, not empirical capture mechanism; H2 is not a discovery. |
| CR07 | iid, mean 1, omitted count uncertainty, dependence, welfare, dynamics | No operational extrapolation. |
| CR08 | Monte Carlo uncertainty | Retrospective MCSE supplement for proportions, mean error and MAE; no P95/paired MC intervals. Criteria unchanged. |
| CR09 | One seed across environments | Reproduction conforms; fresh-seed stability untested. |
| CR10 | External sources | Vandeputte not census; Bolzonella readings not unique fish, indexed reviewed version not approved; Royer not weight ground truth. |
| CR11 | Originality | Prior work on fish sampling and pilot size determination; no novelty of principle. |
| CR12 | Local interruption | Preserve historical incident; exclude truncated NPZ from candidate. |
| CR13 | Rights, declarations and publication | Final human review pending. |
| CR14 | Independence | AI review is not independent scientific review. |
| CR15 | Format | ES/EN Markdown and static HTML; QMD prepared, Quarto not run. |

Targeted literature review, not systematic: Thorburn, Nilsson/Folkedal, O’Neill, Morris (ADEMP), Wilson; DOIs above and in manuscript. Vandeputte Etalab 2.0 corroborated by indexed publisher and B2FIND metadata, direct access failed. Bolzonella CC BY 4.0 data and MPL 2.0 code previously recorded; GitHub/Zenodo archive equivalence and direct deposit inspection remain unresolved. Royer CC BY 4.0 confirmed directly. No external original data redistributed. Proposed MIT and CC BY 4.0 for original materials, not granted. Human author must confirm declarations.

## Versioned editorial artifacts / Artefactos editoriales
- [Spanish manuscript](../manuscript/article_es.md), commit 025701d411f546092a957a82f9ed44b3fb6164e8, blob 2efc8a76ee45aceb0e81b7311cd20dd2c1e26a86, SHA-256 e0f571e50a02eca585152aaf79c4d8fea5eb022686fe1db29947025dff495ad2.
- [English manuscript](../manuscript/article_en.md), commit 04bd9ae4df7cc15b32d6a7135be947f417f76d13, blob 9c1f1c5b3eb6ec7c9f76427de250dbbbedde49dd, SHA-256 b3a1aaf10a4c69da6b70c361e55261fb0ba15f92aa2e79f93fd1ce192f4161a5.
- Both Git blobs read back and matched local Markdown files. Numeric table rows identical across languages. Figure files are included in the local candidate archive, not in GitHub; Markdown figure links resolve within the archive. Narrative bilingual review by human pending.
- Candidate archive: DATUM_L01_C01_candidato_editorial_v0.1.zip, 77 files, 36,935,210 bytes; SHA-256 c0733f178edbd9d46e2d25aad27132c08e279e096f7baa55e414325dd70a1378. Delivered in conversation, **not uploaded to GitHub or Zenodo**. Includes two HTML views, two QMD sources, six PNG figures, 48 valid NPZs, exact CSV tables, MCSE supplement, frozen runner, read-only verifier, reconstructed and local manifests, protocol snapshot, review, sources/rights, reproduction guide, Zenodo metadata draft/checklist and two LinkedIn drafts. ZIP integrity and package verifier passed; no new experiment. No third-party original data or private farm data.
- Archive documentation SHA-256: CRITICAL_REVIEW_SRG.md 6782adb6eb0af02cf3ab541effad4291a67048dd33739b0e8de5037b09c23c0c; SOURCES_RIGHTS.md 72a17afc5c81c62da690212a2d6107ae8920df5dbd3ee20b4cb21fa30e484be8; REPRODUCTION.md 5b9a3458f58bdc8cc5355763255410c5979ee4ac92f5efb72e5eaedd6a88a176; ZENODO_RELEASE_CHECKLIST.md 3e0894b787d64370e5069deccfd2eeadd7bafb368075377d458b75eca15eaade.

## Gates / Compuertas
Technical checks and table reproduction: CONFORMING within supplied evidence. C01a 8/12 pass, 4/12 fail; C01b 4/4 pass; C01c descriptive; C01d NOT EVALUABLE. Draft preparation CONFORMING for generated materials. Scientific acceptance, independent review, final human bilingual/rights review and publication authorization PENDING. No deposit, DOI or LinkedIn post created. User instruction authorized preparation, not external release. No prior findings erased. Next: human review of candidate and separate release decision; no additional VPS command required.

AI record: reference review, statistical critique, digest verification on existing arrays, supplemental descriptive MCSE, figures and bilingual manuscript drafting, package verification and GitHub registration. No new experiments or changes to criteria.
