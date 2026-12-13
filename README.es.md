# DATUM LAB — Muestreo biométrico de trucha arcoíris

Castellano | [English](README.md)

**Autor:** Ricardo Rubio Albacete · [ORCID 0009-0000-2425-584X](https://orcid.org/0009-0000-2425-584X)

Investigación reproducible sobre tamaño de muestra, dispersión, frecuencia de muestreo e incertidumbre en la estimación del peso y la biomasa de trucha arcoíris (*Oncorhynchus mykiss*).

## Estado

Piloto exploratorio reproducido en el entorno de análisis; las cuatro tablas CSV coinciden byte por byte con el piloto anterior. Pendientes: ejecución en el VPS privado de DATUM LAB, verificación Parquet/DuckDB allí, renderización Quarto y validación científica externa.

## Reproducción

- [Alcance de la investigación](docs/RESEARCH_SCOPE.md)
- [Política de publicación bilingüe](docs/PUBLICATION_POLICY.md)
- [Ejecutor del piloto (conservado)](src/DATUM_L01_ejecutar.py)
- [Ejecutor bilingüe](src/DATUM_L01_bilingue.py)

En el entorno JupyterLab existente de DATUM LAB, subir el ejecutor bilingüe al directorio de trabajo y ejecutar:

```bash
python DATUM_L01_bilingue.py
```

El ejecutor requiere el Excel original existente, Python, NumPy, pandas, openpyxl, matplotlib, PyArrow, DuckDB y nbformat. Crea un directorio nuevo por ejecución, comprueba la integridad del origen y la equivalencia CSV/Parquet, compara resultados con el piloto conservado y genera informes HTML en castellano e inglés, fuentes Quarto y un cuaderno común para consultar los informes. La renderización Quarto es una comprobación separada pendiente.

## Datos y limitaciones

Vandeputte et al. (2022): [artículo](https://doi.org/10.1016/j.aqrep.2022.101363) · [dataset](https://doi.org/10.15454/EDIKCU). El Excel original no se distribuye en este repositorio. Los escenarios simulados y el remuestreo de observaciones publicadas no son mediciones de un estanque comercial. No se utilizan datos de la granja ni se interviene en producción.

Trabajo privado y exploratorio. La publicación y el depósito en Zenodo requieren revisar evidencias, licencias y autorización de publicación. No se declara revisión por pares.
