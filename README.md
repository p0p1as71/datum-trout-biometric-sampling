# DATUM LAB — Rainbow trout biometric sampling

[Castellano](README.es.md) | English

**Author:** Ricardo Rubio Albacete · [ORCID 0009-0000-2425-584X](https://orcid.org/0009-0000-2425-584X)

Reproducible research into sample size, dispersion, sampling frequency and uncertainty in rainbow trout (*Oncorhynchus mykiss*) weight and biomass estimation.

## Status

Exploratory pilot reproduced in the analysis environment; all four CSV tables match the earlier pilot byte for byte. Execution in the private DATUM LAB VPS, Parquet/DuckDB verification there, Quarto rendering and external scientific validation remain pending.

## Reproduction

- [Research scope](docs/RESEARCH_SCOPE.md)
- [Bilingual publication policy](docs/PUBLICATION_POLICY.md)
- [Pilot runner (preserved)](src/DATUM_L01_ejecutar.py)
- [Bilingual runner](src/DATUM_L01_bilingue.py)

In the existing DATUM LAB JupyterLab environment, upload the bilingual runner to the working directory and execute:

```bash
python DATUM_L01_bilingue.py
```

The runner requires the existing original workbook, Python, NumPy, pandas, openpyxl, matplotlib, PyArrow, DuckDB and nbformat. It creates a new run directory, checks input integrity and CSV/Parquet equivalence, compares results with the stored pilot, and generates English and Spanish HTML reports, Quarto source documents and a single notebook for viewing the reports. Quarto rendering is a separate pending check.

## Data and limits

Vandeputte et al. (2022): [article](https://doi.org/10.1016/j.aqrep.2022.101363) · [dataset](https://doi.org/10.15454/EDIKCU). The original workbook is not distributed in this repository. Simulated scenarios and resampling of published observations are not measurements of a commercial pond. No farm data or production intervention.

This work is private and exploratory. Public release and Zenodo deposit require review of evidence, licenses and publication authorization. No peer-review status is claimed.
