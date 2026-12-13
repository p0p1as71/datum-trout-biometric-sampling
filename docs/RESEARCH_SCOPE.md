# DATUM LAB — L01: Rainbow trout biometric sampling

Status: exploratory research in progress. This document is a scope record prepared after the initial pilot, not a preregistration.

## Research question
How do weight dispersion, sample size, sampling frequency, capture bias and uncertainty in fish counts affect estimates of mean body weight and biomass in rainbow trout (Oncorhynchus mykiss)?

## Scope and safeguards
Only published scientific literature, public third-party datasets with documented reuse conditions, and explicitly labelled simulations. No operational farm data, measurements or production interventions. Preserve originals and record provenance, licenses, SHA-256, software versions, parameters and random seeds. Keep observed and simulated results separate.

## Research stages
1. Audit data sources, schema, units, population structure and reuse terms.
2. Reproduce the existing exploratory pilot in DATUM LAB; verify CSV–Parquet equivalence using DuckDB.
3. Specify an adaptive sampling method using a pilot estimate of dispersion and a predefined precision target; assess actual interval coverage, bias, sampling effort and failure cases using independent simulated populations and, when available, external published data.
4. Evaluate sampling frequency separately with explicit growth assumptions and external longitudinal data when available.
5. Review the evidence, code and licenses before preparing a manuscript and an authorized public release.

## Initial candidate source
Vandeputte et al. (2022), Aquaculture Reports 27, 101363. Article: https://doi.org/10.1016/j.aqrep.2022.101363. Candidate dataset: https://doi.org/10.15454/EDIKCU. Published individual measurements are not a complete commercial pond census.

## Publication boundary
This repository is private during research. Public dissemination, Zenodo deposit and DOI assignment are separate steps, subject to review and authorization. Author ORCID and software/data licenses must be confirmed before release.

## Current status
Initial pilot reported in the project conversation; independent VPS reproduction and scientific validation pending. This file records scope only and does not attest execution.
