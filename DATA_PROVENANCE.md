# Data provenance and reuse

## Sequence records

The raw FASTA and metadata snapshot in `data/raw/` was assembled from NCBI GenBank. Accession identifiers, organism labels and available collection metadata are retained in `data/metadata/`. Processed files are derived datasets, not new sequence submissions.

The 2025 supplement-only records were obtained from the GenBank accessions listed in Supplement S3 of Aguado-Aranda et al. (2025). The GenBank flatfile and record-level audit are provided. The source spreadsheet is linked in `docs/REFERENCES.md` and is not redistributed in this repository. Some records are deposited under provisional `Eumerus sp.` labels; the processed FASTA records supplement assignment and original GenBank organism separately. Consult the audit table before treating such assignments as independently verified taxonomy.

## Coordinate and filtering rules

- Shared window: COI 5′ reference coordinates 51–600 on PV800295.1 (550 columns; zero-based half-open indices 50:600).
- Original snapshot records: alignment spans the full reference window and at least 530/550 positions are A/C/G/T.
- One representative per organism label: maximize called bases, then minimize gaps/ambiguous sites; ties prefer voucher/isolate and country metadata.
- Supplement additions: alignment spans the window with up to 20 terminal positions missing and at least 523/550 called positions. The 71 existing representatives are retained; 21 records are added. Three S3-only taxa lack an accession or fail the coverage criterion.

These rules describe the archived processing. Taxonomic labels are source labels and are not new taxonomic determinations.

## Licensing

The code license does not apply to GenBank sequences, the article supplement, or third-party MEGA outputs. Attribute the underlying article and individual records in downstream work. Check the source publication's terms before redistributing its supplement beyond this research archive.
