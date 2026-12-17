import sqlite3
import pandas as pd

# Connect to the database
con = sqlite3.connect("file:data/raw/cohort.db?mode=ro", uri=True)

# Read mutation count from Query 1
with open("scripts/queries.sql") as f:
    queries = f.read().split(";")

counts = pd.read_sql(queries[0], con)

# Retrieve patient and sample information
clinical = pd.read_sql("""
    SELECT p.patient_id, p.sex, p.age_at_diagnosis, p.stage, s.tissue_source_site, s.tmb_nonsynonymous
    FROM patients p
    LEFT JOIN samples s ON p.patient_id = s.patient_id
""", con)

# Reshape mutation counts from long to wide format
wide = counts.pivot_table(
    index="patient_id",
    columns="gene_symbol",
    values="mutation_count",
    aggfunc="sum"
).reset_index()

# Arrange the gene columns
wide = wide[["patient_id", "TP53", "KRAS", "EGFR", "STK11", "KEAP1"]]

# Combine clinical information and mutation counts
feature = clinical.merge(wide, on="patient_id", how="left", validate="one_to_one")

# Verify the results
print("Mutation counts:", counts.shape)
print("Clinical information:", clinical.shape)
print("Wide mutation table:", wide.shape)
print("Final feature table:", feature.shape)

assert len(feature) == 566
assert feature["patient_id"].is_unique

# Save the final feature table
feature.to_csv("data/processed/feature_table.tsv", sep="\t", index=False, na_rep="NA")

con.close()