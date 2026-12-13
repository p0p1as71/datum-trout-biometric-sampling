# L01-C01 v0.1 — Resultados locales recuperados / Recovered local results
SRG v0.1. Owner authorization recorded before execution: [authorization](L01_C01_AUTHORIZATION_v0.1.md), commit 52f6463fe4992314a04c445a240068088594f69c. Protocol blob d54a8c3a1bfa7a8f449e74ff06a48d6f186d1a9f. Evaluator/executor: ChatGPT GPT-6.2. Human acceptance and independent review remain separate.

## ES
48 escenarios, 10000 réplicas por escenario, tres métodos. El límite temporal del entorno local interrumpió la ejecución sin manifiesto final: 44 NPZ íntegros, un NPZ truncado (escenario 44) conservado como evidencia. La recuperación comprobó y resumió los 44 íntegros; regeneró los escenarios 44–47 con las semillas del protocolo y cotejó sus repeticiones. No se modificaron criterios, diseño ni resultados históricos. No se dispone de las métricas de momentos originales de los primeros 44 escenarios en el manifiesto recuperado. El entorno local carece de Arrow y DuckDB; no se instalaron paquetes. El estado es resultado computacional recuperado, aceptación técnica completa pendiente de reproducción en DATUM LAB.

## EN
48 scenarios, 10000 replicates per scenario, three methods. A local execution time limit interrupted the run before the final manifest: 44 intact NPZ files, one truncated NPZ (scenario 44) retained as incident evidence. Recovery checked and summarized the 44 intact files, regenerated scenarios 44–47 using protocol seeds and compared their repeat calculations. Criteria, design and historical outputs unchanged. Original moment-check metrics for the first 44 scenarios are unavailable in the recovered manifest. Local environment lacks Arrow and DuckDB; no packages installed. Status: recovered computational result; full technical acceptance pending DATUM LAB reproduction.

## Criterios / Criteria
C01a: 8/12 unbiased adaptive scenarios pass; 4/12 fail (CV 30 and 40, both distributions). C01b: 4/4 pass (CV 10 and 15, both distributions). C01c: descriptive bias analysis; no success threshold. C01d: not evaluable.

| CV % | Mean total n lognormal | Mean total n gamma | P95 absolute error % lognormal | P95 absolute error % gamma | C01a |
|---:|---:|---:|---:|---:|---|
| 10 | 108.6514 | 108.7365 | 2.593393 | 2.584117 | PASS |
| 15 | 177.7469 | 177.7286 | 2.672996 | 2.666480 | PASS |
| 20 | 275.1006 | 275.5955 | 2.707134 | 2.713774 | PASS |
| 25 | 370.5643 | 372.2219 | 2.763822 | 2.784499 | PASS |
| 30 | 397.6542 | 398.4543 | 3.216064 | 3.146492 | FAIL |
| 40 | 399.9889 | 400 | 4.160223 | 4.145742 | FAIL |

ES: El criterio C01a exige simultáneamente límites inferiores Wilson >=0.94 para la proporción dentro del 3% y cobertura IC95. H1 encuentra apoyo condicionado en los cuatro casos de baja dispersión frente a 200 fijos; no demuestra superioridad global. Comparación descriptiva no prevista como criterio: con CV 10%, 100 fijos pesan menos y tienen menor P95 de error; con CV 15%, 100 fijos también alcanzan ambos umbrales, con menos esfuerzo. Con CV 20%, 200 fijos alcanzan ambos umbrales con menos esfuerzo. Con CV 25%, el adaptativo alcanza los umbrales y 200 fijos no alcanza el de precisión. Con CV 30/40%, el límite de 400 impide cumplir precisión en este diseño. Con sesgo multiplicativo +7%, el sesgo medio adaptativo permanece entre 6.97% y 7.02%; resultado condicionado por el modelo de sesgo introducido, no estimación empírica de captura. No recomendaciones de campo.
EN: C01a requires both Wilson lower bounds >=0.94 for 3% attainment and 95% CI coverage. H1 finds conditional support in the four low-dispersion cases versus fixed 200; no global superiority established. Descriptive comparison, not a new acceptance criterion: at CV 10%, fixed 100 handles fewer fish and achieves lower P95 error; at CV 15%, fixed 100 also meets both thresholds with less effort. At CV 20%, fixed 200 meets both thresholds with less effort. At CV 25%, adaptive meets both while fixed 200 fails precision. At CV 30/40%, the 400 cap prevents precision success under this design. With +7% multiplicative bias, adaptive mean bias remains 6.97%–7.02%; conditional on the imposed bias model, not an empirical estimate of capture. No field recommendation.

## Artifacts / Artefactos
- [Runner](../src/DATUM_L01_C01.py), commit 772e146e3f688b774d84eb9729a0ed8a666758e5; SHA-256 7606a5fe9595247d43ef93225a0d28149803f3bc5ae906833ab04c3e987b1d5f; Git blob matches local d138b918efd6288585d2e2ea1331debc80354b4b.
- [Summary](../results/C01-v0.1-local-recovered/summary.csv), 144 rows, SHA-256 3e7b1815a420b4e254abf5f2e60550a7277c9603b8419473257818eb2e81f244, Git blob 40936aba77534c88e3e1ae502620cb482d598d58.
- [Paired](../results/C01-v0.1-local-recovered/paired.csv), 96 rows, SHA-256 fea67c2af0a9cee0a7a5e00533ad6fa257862beaaa767348adc0bfbc5ef4873a, Git blob 06076dc47fa405eab813586a46b18f0f45caf781.
- Local evidence bundle DATUM_L01_C01_evidencia_local.zip, SHA-256 73d675f9b8e855af68e494865207e6065632a98ca3eac77377048310d50504f3; contains both scripts, partial run and recovered NPZ, summary, paired and manifest. Outer ZIP integrity checked; the intentionally retained truncated internal NPZ is not a valid data artifact. Bundle available as conversation deliverable, not stored in GitHub.
- Local recovery manifest SHA-256 efcc3046c3b075d946b7c7171aed674de4fb8b1d49e1d98880674be6b28cb70d. Versions NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0.

## SRG gate update / Controles
Authorization CONFORMING. Local recovered computation: PENDING full technical reproduction; criterion outcomes retained, not final scientific acceptance. Parquet/Arrow/DuckDB verification PENDING. Field transfer NOT EVALUABLE. Independent review, bilingual manuscript review and publication PENDING. No data from employer, no infrastructure changes, no release. AI intervention: code generation, execution, timeout recovery, summary and interpretation; author supplied authorization, not acceptance. Next: reproduce same runner in JupyterLab VPS with existing dependencies, preserve full manifest and compare results across versions. Do not rerun previous L01 pilots. No further model changes authorized by this record.
