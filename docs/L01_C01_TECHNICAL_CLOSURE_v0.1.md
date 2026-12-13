# L01-C01 v0.1 — Cierre de comprobaciones técnicas / Technical-check closure

SRG DL-SRG-001 v0.1. Run L01-C01-v01-jyxbhxk1. Evaluator: ChatGPT GPT-6.2 (documentary evaluation). Acceptance authority: DATUM LAB owner.

Evidence: [manifest reconciliation](L01_C01_MANIFEST_RECONCILIATION_v0.1.md), [prior authorization](L01_C01_AUTHORIZATION_v0.1.md), and owner-provided output of head -n 8 on the same manifest.

| Field / Campo | Value / Valor |
|---|---|
| status | technical_checks_passed |
| utc | 2026-12-13T21:10:53.964746+00:00 |
| seed | 20261214 |
| reps | 10000 |
| code_sha256 | 7606a5fe9595247d43ef93225a0d28149803f3bc5ae906833ab04c3e987b1d5f |
| summary.csv SHA-256 | 3e7b1815a420b4e254abf5f2e60550a7277c9603b8419473257818eb2e81f244 |
| paired.csv SHA-256 | fea67c2af0a9cee0a7a5e00533ad6fa257862beaaa767348adc0bfbc5ef4873a |

ES: Los campos que faltaban del encabezado se recuperaron mediante lectura de ocho líneas; concuerdan con la ejecución comunicada y el protocolo previo. Se volvió a cotejar documentalmente el texto del manifiesto: 48 identificadores consecutivos, 50 entradas Parquet con controles positivos y huellas concordantes entre secciones; máximo mean_z 3.046641858411639 y desviación relativa SD 0.0012536238992910675. SHA-256 del ejecutor local comprobado y coincidente. No se repitió ningún cálculo experimental. Se considera CONFORME la reproducción computacional de las tablas y su trazabilidad documental en el alcance acreditado por las salidas aportadas. No se dispone de inspección física independiente del VPS ni se afirma identidad binaria de todas las réplicas entre entornos. Se conserva el manifiesto original en el VPS.

EN: Missing header fields were retrieved by reading eight lines; they match the reported execution and prior protocol. The supplied manifest text was rechecked: 48 consecutive identifiers, 50 Parquet entries with positive checks and matching hashes across sections; maximum mean_z 3.046641858411639 and relative SD deviation 0.0012536238992910675. Local runner SHA-256 checked and matching. No experimental calculations repeated. Table-level computational reproduction and documentary traceability are CONFORMING within the scope of supplied evidence. No independent physical VPS inspection or claim of byte identity of all replicate data across environments. Original manifest preserved on VPS.

## Scientific status / Estado científico
C01a: 8/12 pass, 4/12 fail. C01b: 4/4 pass. C01c descriptive only. C01d NOT EVALUABLE. The results are conditional on iid synthetic assumptions; scientific acceptance, independent review, final bilingual manuscript review, rights checks and release authorization remain separate and pending. No new experiment, infrastructure change, publication or historical finding closure. The next phase is critical review of assumptions, claims and manuscript scope, not tuning the already evaluated protocol.

AI intervention: documentary reconciliation and record creation; owner provided execution and header evidence. No further terminal command required for this technical phase.
