-- Query 1: Mutation counts per patient per gene

SELECT p.patient_id, g.gene_symbol,
        COUNT(m.mutation_id) AS mutation_count
FROM patients p
CROSS JOIN genes g
LEFT JOIN samples s ON p.patient_id = s.patient_id
LEFT JOIN mutations m ON s.sample_id = m.sample_id
    AND g.gene_symbol = m.gene_symbol
    AND m.variant_classification != 'Silent'
WHERE g.gene_symbol IN ('TP53', 'KRAS', 'EGFR', 'STK11', 'KEAP1')
GROUP BY p.patient_id, g.gene_symbol
ORDER BY p.patient_id, g.gene_symbol;

-- Query 2: Patient counts per tissue source site and tumor stage

SELECT s.tissue_source_site, p.stage,
        COUNT(DISTINCT p.patient_id) AS patient_count
FROM patients p
LEFT JOIN samples s ON p.patient_id = s.patient_id
GROUP BY s.tissue_source_site, p.stage
ORDER BY s.tissue_source_site, p.stage;