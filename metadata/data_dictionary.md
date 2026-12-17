# Data Dictionary

| Column name | Meaning | Units | Source table | Missing data |
| --- | --- | --- | --- | --- |
| patient_id | Unique TCGA patient identifier | None | patients | None missing |
| sex | Recorded patient sex | None | patients | NA |
| age_at_diagnosis | Age at diagnosis | Years | patients | NA |
| stage | Tumor stage (I, IA, IB, II, IIA, IIB, IIIA, IIIB, IV) | None | patients | NA |
| tissue_source_site | Tissue source site | None | samples | None missing |
| tmb_nonsynonymous | Nonsynonymous tumor mutation burden | Mutations/Mb (inferred) | samples | None missing |
| TP53 | Protein-altering TP53 mutation count | Count | mutations | 0 if none found |
| KRAS | Protein-altering KRAS mutation count | Count | mutations | 0 if none found |
| EGFR | Protein-altering EGFR mutation count | Count | mutations | 0 if none found |
| STK11 | Protein-altering STK11 mutation count | Count | mutations | 0 if none found |
| KEAP1 | Protein-altering KEAP1 mutation count | Count | mutations | 0 if none found |

## Mutation Count Definitions

The following mutation classifications are counted for TP53, KRAS, EGFR, STK11, and KEAP1:

- Missense_Mutation
- Nonsense_Mutation
- Frame_Shift_Ins
- Frame_Shift_Del
- Splice_Site
- In_Frame_Del
- In_Frame_Ins
- Nonstop_Mutation
- Translation_Start_Site

Silent mutations are excluded.

A count of 0 means no qualifying mutation records were found. This includes the four samples with no mutation records in the database. It does not prove the biological absence of mutations.
