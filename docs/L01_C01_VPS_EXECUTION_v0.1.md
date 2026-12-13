# L01-C01 v0.1 — Ejecución VPS / VPS execution
SRG DL-SRG-001 v0.1. Evidence date: 2026-12-13 (conversation date). Run ID: L01-C01-v01-jyxbhxk1. Evaluator: ChatGPT GPT-6.2 (documentary review, not independent review). Acceptance authority: DATUM LAB owner.

References: [prior authorization](L01_C01_AUTHORIZATION_v0.1.md), [protocol](L01_SRG_RECORD_v0.1.md), [local recovered results](L01_C01_LOCAL_RESULTS_v0.1.md), [versioned runner](../src/DATUM_L01_C01.py). Normative SRG main blob a0840b5c1dff7cd06a9ab6077ba82d9ec7ace293 rechecked.

## ES
Evidencia aportada por el responsable: salida de terminal JupyterLab con estado technical_checks_passed. La revisión del ejecutor local (SHA-256 7606a5fe9595247d43ef93225a0d28149803f3bc5ae906833ab04c3e987b1d5f) muestra que dicho estado requiere completar los 48 escenarios, comprobaciones de momentos, repetición determinista, controles Arrow/DuckDB y 144/96 filas resumen/pareadas. Se registra conformidad técnica comunicada; falta cotejar el manifiesto efectivo evidence.json, huella de código, versiones y hashes de salidas. No se accedió directamente al VPS. No se han repetido cálculos ni alterado criterios o evidencias.

## EN
Evidence supplied by the owner: JupyterLab terminal output with technical_checks_passed status. Review of the local runner (SHA-256 above) shows this status requires all 48 scenarios, moment checks, deterministic repeat, Arrow/DuckDB checks and 144/96 summary/paired rows. Reported technical conformity is recorded; actual evidence.json manifest, executed-code digest, versions and output hashes remain to be reconciled. No direct VPS access. No calculations repeated or criteria/evidence changed.

## Results / Resultados
480000 independent synthetic replicates across 48 scenarios; three paired methods (not 1.44 million independent observations). All below are unbiased adaptive cases, transcribed from terminal and consistent with local summary at displayed precision.

| Distribution | CV % | Mean total effort | P95 absolute error % | Attainment | Coverage | C01a | C01b |
|---|---:|---:|---:|---:|---:|---|---|
| lognormal | 10 | 108.6514 | 2.593393 | .9760 | .9489 | PASS | PASS |
| lognormal | 15 | 177.7469 | 2.672996 | .9714 | .9503 | PASS | PASS |
| lognormal | 20 | 275.1006 | 2.707134 | .9661 | .9467 | PASS | NA |
| lognormal | 25 | 370.5643 | 2.763822 | .9683 | .9498 | PASS | NA |
| lognormal | 30 | 397.6542 | 3.216064 | .9337 | .9462 | FAIL | NA |
| lognormal | 40 | 399.9889 | 4.160223 | .8425 | .9509 | FAIL | NA |
| gamma | 10 | 108.7365 | 2.584117 | .9764 | .9480 | PASS | PASS |
| gamma | 15 | 177.7286 | 2.666480 | .9747 | .9520 | PASS | PASS |
| gamma | 20 | 275.5955 | 2.713774 | .9701 | .9475 | PASS | NA |
| gamma | 25 | 372.2219 | 2.784499 | .9661 | .9486 | PASS | NA |
| gamma | 30 | 398.4543 | 3.146492 | .9369 | .9494 | FAIL | NA |
| gamma | 40 | 400.0000 | 4.145742 | .8388 | .9525 | FAIL | NA |

ES: C01a 8/12 superados; C01b 4/4. Los cuatro fallos de C01a corresponden a precisión, no a cobertura: los límites inferiores Wilson de cobertura superan .94 en las doce filas. Apoyo condicionado a H1 en CV bajos frente a 200 fijos, no superioridad universal. C01c descriptivo: resultados sesgados completos pendientes de cotejo en VPS. C01d NO EVALUABLE. Los criterios son por escenario, sin garantía simultánea global ni validez biológica. No extrapolar a operaciones reales.

EN: C01a 8/12 passed; C01b 4/4. All four C01a failures concern precision, not coverage: coverage Wilson lower bounds exceed .94 in all twelve rows. Conditional support for H1 at low CV versus fixed 200, not universal superiority. C01c descriptive: complete biased-case VPS outputs remain to be reconciled. C01d NOT EVALUABLE. Criteria are per scenario, not simultaneous global guarantees or biological validity. No extrapolation to field operations.

## Gates / Compuertas
- Execution authorization: CONFORMING.
- Reported technical checks: CONFORMING within supplied terminal evidence.
- Full output lineage and local/VPS reconciliation: PENDING manifest review. Local summary SHA-256 3e7b1815a420b4e254abf5f2e60550a7277c9603b8419473257818eb2e81f244; paired SHA-256 fea67c2af0a9cee0a7a5e00533ad6fa257862beaaa767348adc0bfbc5ef4873a. Different serialization/software versions need numerical comparison, not automatic scientific failure.
- Scientific acceptance by owner and independent review: PENDING; field transfer NOT EVALUABLE.
- Publication and final bilingual report equivalence: PENDING.

AI record: reviewed supplied terminal results and local runner/summary, created this bilingual record; owner executed the runner. No new experiment, installation, infrastructure changes, data promotion or publication. Next: read existing manifest and reconcile hashes, without rerun.
