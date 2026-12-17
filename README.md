# Lab 4: Database-Driven Feature Table

## Overview

This lab uses SQL and Python with pandas to construct a feature table containing clinical information, sample information, and mutation counts for 566 patients. 

## Data Source

The provided `cohort.db` database contains de-identified public data from the TCGA Lung Adenocarcinoma PanCancer Atlas study on cBioPortal.

## Task 1: Database Schema

| Table | Row count | Grain | Primary key |
| --- | --- | --- | --- |
| patients | 566 | One patient | patient_id |
| samples | 566 | One tumor sample | sample_id |
| mutations | 200,789 | One mutation in one sample | mutation_id |
| genes | 17,756 | One gene | gene_symbol |

### Columns

- patients: patient_id, sex, age_at_diagnosis, stage, vital_status, followup_months.
- samples: sample_id, patient_id, tissue_source_site, tmb_nonsynonymous, aneuploidy_score, msi_mantis_score.
- mutations: mutation_id, sample_id, gene_symbol, variant_classification, variant_type, protein_change, chromosome, start_pos, end_pos, t_ref_count, t_alt_count.
- genes: gene_symbol, entrez_gene_id, chromosome. 

### Foreign Key Relationships

- samples.patient_id references patients.patient_id.
- mutations.sample_id references samples.sample_id.
- mutations.gene_symbol references genes.gene_symbol

Each patient has one sample in this dataset. Samples can have multiple mutation records. Four samples have no mutation records, and all mutation records have matching genes. 

## Task 2: SQL Queries

Both queries are stored in `scripts/queries.sql`. Both queries returned their expected row counts.

| Query | Expected rows | Actual rows |
| --- | --- | --- |
| Mutation counts per patient per gene | 2,830 | 2,830 |
| Patient counts per tissue source site and tumor stage | 142 | 142 |

Query 1: 566 patients x 5 genes = 2,830 rows.
Query 2: 142 distinct tissue source sites and stage combinations, including missing stages.

## Missing Data Handling


| Column | Missing values |
| --- | --- |
| sex | 52 |
| age_at_diagnosis | 71 |
| stage | 54 |

LEFT JOIN was used to retain all patients.

Missing clinical information is represented as NA because the original values were unknown. Mutation counts of 0 indicate that no qualifying mutation records were found, including the four samples without mutation records. 

Zero does not prove the biological absence of mutations.

| Step | Patient count |
| --- | --- |
| Before joins | 566 |
| After joining patients and samples | 566 |
| After final merge | 566 |

No patients were dropped.

## Project Files 

| File | Description |
| --- | --- |
| `README.md` | Project overview, database schema, and usage instructions |
| `environment.yml` | Conda environment and dependencies |
| `scripts/queries.sql` | SQL queries for Task 2 |
| `scripts/build_feature_table.py` | Python script that builds the final feature table |
| `data/raw/cohort.db` | Original SQLite database |
| `data/processed/feature_table.tsv` | Final feature table |
| `metadata/data_dictionary.md` | Definitions of the feature table columns |
| `AI_USAGE.md` | AI assistance and verification methods |
| `.gitignore` | Specifies files excluded from Git tracking |

## Reproducibility

From the project root, create and activate the Conda environment:

```bash
conda env create -f environment.yml
conda activate lab4
```

Generate the feature table:

```bash
python scripts/build_feature_table.py
```

The script reads `data/raw/cohort.db` and `scripts/queries.sql` and produces `data/processed/feature_table.tsv`, containing 566 patient rows and 11 columns. The database is opened in read-only mode. 