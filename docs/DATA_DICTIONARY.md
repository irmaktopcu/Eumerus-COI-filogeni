# Data dictionary

| Path | Contents | Role |
|---|---|---|
| `data/raw/eumerus_coi_all_records.fasta` | Original NCBI sequence snapshot | Raw input |
| `data/raw/eumerus_coi_metadata.csv` | Accession, organism and available specimen/source metadata | Raw metadata |
| `data/raw/eumerus_2025_s3_genbank_records.gb` | Supplement-linked GenBank flatfile records | Provenance source |
| `data/processed/eumerus_coi_shared_550bp.fasta` | Records mapped to common reference window | Processed alignment |
| `data/processed/eumerus_coi_71_representatives.fasta` | One selected representative per organism label | Intermediate dataset |
| `data/processed/eumerus_coi_92_taxa.fasta` | 71 representatives plus 21 eligible supplement taxa | Tree input snapshot |
| `data/metadata/eumerus_coi_region_qc.csv` | Coordinate span, called sites, identity and region class | QC audit |
| `data/metadata/eumerus_coi_representative_selection.csv` | Candidate counts and representative choice | Selection audit |
| `data/metadata/eumerus_2025_s3_addition_region_audit.csv` | Added, excluded and alternative supplement candidates | Inclusion audit |
| `data/metadata/eumerus_2025_s3_vs_71_accession_crosswalk.csv` | Accession overlap/crosswalk | Literature comparison input |
| `data/metadata/eumerus_71_taxa_morphological_group_mapping.csv` | Morphology-group labels for the 71-taxon set | Group mapping |
| `results/tables/eumerus_92_group_reassessment.csv` | Current taxon/group interpretation | Result table |
