# L01 — Zenodo draft upload evidence / Evidencia de subida a borrador

Date / Fecha: 2026-12-13 (conversation date). SRG v0.1. Draft / Borrador: 25167461. Owner / Responsable: Ricardo Rubio Albacete.

References: [draft creation](L01_ZENODO_DRAFT_2026-12-13.md), [PDF candidate](L01_C01_PDF_ZENODO_CANDIDATE_v0.1.md).

## ES
La primera ejecución del cargador v0.1 se detuvo por una comprobación demasiado restrictiva del campo access_right. El responsable ejecutó la corrección v0.2, conservando el paquete original y validando su SHA-256 antes de modificar exclusivamente el predicado de visibilidad del cargador. Se admitieron closed, restricted, open y embargoed como valores de metadatos; esto no modifica el acceso del depósito ni autoriza publicarlo. Se mantuvo la comprobación de borrador sin publicar. No se modificaron los documentos científicos.

La salida aportada por el responsable confirma SUBIDO Y VERIFICADO para los cuatro archivos, ARCHIVOS VERIFICADOS: 4/4, DEPOSITO: 25167461 y PUBLICADO: False. Evidencia local del cargador: L01-Zenodo-25167461-fghetxdb.json, conservada en el VPS; su contenido todavía no se ha inspeccionado en ChatGPT. No se accedió directamente a la cuenta ni se recalcularon huellas remotas desde este entorno.

## EN
The first v0.1 uploader execution stopped at an overly restrictive access_right metadata check. The owner executed the v0.2 correction, preserving the original bundle and checking its SHA-256 before changing only the visibility predicate. Accepted metadata values were closed, restricted, open and embargoed; this neither changes deposition access nor authorizes release. The unpublished-draft guard remained in place. Scientific documents were unchanged.

Owner-provided terminal output reports successful upload and verification for all four files, 4/4 verified, draft ID 25167461, and PUBLICADO: False. The uploader evidence file L01-Zenodo-25167461-fghetxdb.json is retained on the VPS; its content has not yet been inspected by ChatGPT. No direct account access or independent remote rehashing from this environment.

| File / Archivo | Expected SHA-256 (PDF candidate record) / SHA-256 esperado | Reported upload verification |
|---|---|---|
| L01_C01_Article_EN_v0.1.pdf | ea6fd5df05635a06a621c67ab9eed5bd5ea52ebe1130e0d8e8fcd6eb6e333d96 | PASS |
| L01_C01_Article_ES_v0.1.pdf | 138a775f2ce000846eae9095a73e7910e14538e3501783897e4240b5237ad298 | PASS |
| L01_C01_Supplement_ES_EN_v0.1.pdf | 1966abe0a4936ec67c3ce7219c80ed60836759783f9ef55466241610f218ed50 | PASS |
| L01_C01_Reproducibility_v0.1.zip | 9640d7962f3750cb7165bda013b19af24aaba2f6b8a9deabe2ac3c95999b9d76 | PASS |

Draft URL: https://zenodo.org/deposit/25167461

## Gates / Compuertas
Upload and reported integrity checks: CONFORMING within terminal evidence. Actual manifest review: PENDING. Publication: not performed. DOI assignment/public availability: not established. Final human review of files, metadata, visibility, licenses, declarations and scientific limitations, independent scientific review, and specific release authorization remain separate. No credentials recorded; no new deposition; no infrastructure changes. AI intervention: prepared uploader, corrected visibility check, recorded evidence. Owner executed it.
