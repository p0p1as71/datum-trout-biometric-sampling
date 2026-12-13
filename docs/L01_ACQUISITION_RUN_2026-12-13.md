# L01 — Adquisición en DATUM LAB / Acquisition in DATUM LAB

Date / Fecha: 2026-12-13. Evidence type: user-provided Jupyter terminal output / salida de terminal aportada por el responsable. The complete JSON manifest has not been independently inspected.

Run identifier: L01-fuentes-7i29k748. Reported status: complete.

| Source / Fuente | Readings or rows / Lecturas o filas | Days / Días | Days >=200 readings | Median CV (%) |
|---|---:|---:|---:|---:|
| Bolzonella calibration | 147226 | 79 | 74 | 28.08412265492927 |
| Bolzonella validation | 9469 | 10 | 6 | 23.52454222235093 |
| Royer IN.csv | 696 | — | — | — |
| Royer OUT.csv | 696 | — | — | — |

Bolzonella ideal cycle archive: retrieved; not analyzed. Royer tables: five columns (TIME, ODO.mg.L, Temp.C, VAKI_WEIGHT_g, LEO_BIOMASS_kg); zero reported nulls in each column. Royer structural inventory does not imply Parquet conversion. Bolzonella repeated timestamp/weight records: 61885 calibration, 295 validation.

ES: El recuperador revisado comprueba las huellas de origen, CRC, persistencia, equivalencia Arrow y multiconjunto DuckDB de cuatro tablas Parquet derivadas de Bolzonella antes de comunicar éxito. Los resultados coinciden con la auditoría previa salvo redondeo numérico. La salida aportada permite registrar la ejecución comunicada; falta revisar evidence.json para comprobar hashes y versiones efectivos. Las lecturas no equivalen a peces únicos. No se utilizaron datos de la granja.

EN: The reviewed acquisition runner checks source digests, CRC, persistence, Arrow round-trip and DuckDB multiset equivalence for four Bolzonella-derived Parquet tables before reporting success. Results agree with the prior audit apart from numerical rounding. The supplied output supports recording the reported execution; evidence.json still needs inspection for actual hashes and software versions. Readings are not unique fish. No farm data were used.

Next / Siguiente: reproduce original L01 pilot and generate bilingual views in VPS; subsequently inspect both execution manifests. No external publication.
