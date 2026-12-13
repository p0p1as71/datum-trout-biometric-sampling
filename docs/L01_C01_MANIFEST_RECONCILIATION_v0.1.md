# L01-C01 v0.1 — Cotejo de manifiesto / Manifest reconciliation
SRG DL-SRG-001 v0.1 · Fecha / Date: 2026-12-13 (conversation date) · Evaluador / Evaluator: ChatGPT GPT-6.2 · Acceptance authority: DATUM LAB owner.
Run: L01-C01-v01-jyxbhxk1. References: [prior authorization](L01_C01_AUTHORIZATION_v0.1.md), [local recovered results](L01_C01_LOCAL_RESULTS_v0.1.md), [VPS execution](L01_C01_VPS_EXECUTION_v0.1.md).

## Evidence boundary / Límite de evidencia
ES: Se inspeccionó el texto adjunto por el responsable, que empieza en el campo reps debido al truncamiento de la salida de terminal. Para leerlo como JSON se añadió únicamente una llave inicial en memoria y se excluyó el prompt final; no se reconstruyeron valores ausentes. Estado, fecha UTC y semilla del encabezado no están en esta copia. Estado technical_checks_passed consta en la salida de ejecución anterior. No hay acceso directo al VPS. El manifiesto original permanece en su ubicación.
EN: The owner-supplied text starts at the reps field due to terminal output truncation. For parsing, only an opening brace was added in memory and the trailing shell prompt excluded; no missing values reconstructed. Header status, UTC time and seed are absent from this copy. Status technical_checks_passed appears in earlier terminal evidence. No direct VPS access. Original manifest remains in place.

## Reconciled checks / Controles cotejados
- 48 moment records; maximum absolute standardized mean deviation 3.046641858411639 (limit 6); maximum relative SD deviation 0.0012536238992910675 (limit 0.01).
- 50 Parquet entries: 48 replicate tables (480000 total rows), summary 144 rows, paired 96 rows. All Arrow and DuckDB flags true, all 50 digests agree with corresponding files_sha256 entries.
- code_sha256 7606a5fe9595247d43ef93225a0d28149803f3bc5ae906833ab04c3e987b1d5f agrees with recorded local runner.
- protocol_blob d54a8c3a1bfa7a8f449e74ff06a48d6f186d1a9f; authorization_commit 52f6463fe4992314a04c445a240068088594f69c: match prior records.
- reps 10000; C01a 8 pass/4 fail; C01b 4 pass/0 fail.
- Python 3.13.18, NumPy 2.5.4, pandas 3.1.0, SciPy 1.18.1, PyArrow 25.0.0, DuckDB 2.0.0.

| Output / Salida | Common local/VPS SHA-256 |
|---|---|
| summary.csv | 3e7b1815a420b4e254abf5f2e60550a7277c9603b8419473257818eb2e81f244 |
| paired.csv | fea67c2af0a9cee0a7a5e00533ad6fa257862beaaa767348adc0bfbc5ef4873a |

ES: Identidad de huellas declaradas de ambas tablas completas entre local y VPS, incluidos escenarios sesgados. No implica identidad binaria de todas las réplicas entre entornos ni recalculación física de los hashes del VPS. Compuerta de reproducción de tablas: CONFORME según evidencia aportada; encabezado completo pendiente de recuperar, sin repetir experimento. Validación científica y autorización de publicación separadas. C01d NO EVALUABLE. 
EN: Reported hashes of both complete tables match across local and VPS runs, including biased scenarios. This does not imply byte identity of all replicate data across environments or physical rehashing of VPS files. Table reproduction gate: CONFORMING within supplied evidence; full header pending retrieval without rerun. Scientific validation and publication authorization remain separate. C01d NOT EVALUABLE.

AI record: parsed supplied partial manifest, checked counts, extrema, flags and digest consistency; compared summary digests against previously recorded local values. No experiment rerun, source modification or publication. For future evidence transfer prefer original JSON file or a compact read-only projection rather than full terminal cat.
