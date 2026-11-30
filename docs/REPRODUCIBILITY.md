# Reproducibility and validation boundary

## Available artifacts

- Raw NCBI sequence/metadata snapshot and the 2025 supplement GenBank records.
- 550-column reference-coordinate COI FASTA files, 71-representative and 92-taxon datasets.
- Region-QC, representative-selection, accession crosswalk and supplement-inclusion audit CSVs.
- Native MEGA project, ML caption, and tree PDFs supplied for this analysis.

## What the current validation command checks

It validates file readability, FASTA parsing, expected record counts, unique accessions, sequence lengths, and the supplement audit count. It does not compare PDF tree labels to accessions, rerun or verify MEGA's likelihood optimization, bootstrap values, or tree topology. A PDF image comparison is not a substitute for parsing an exported tree file.

## Needed to make the inference independently reproducible

1. Export from the exact MEGA project the final alignment and Newick tree, plus the full analysis settings/log. Confirm that tips/accessions map one-to-one to the 92-taxon FASTA.
2. Explain the 550 alignment columns versus the caption's 549 analyzed positions; identify the dropped site and why it was excluded.
3. Record the outgroup/rooting decision. The supplied caption does not establish it.
4. Save the exact MEGA version/build and a command/session record; ideally repeat with an independent command-line engine and compare topologies/support.
5. Freeze a manifest with SHA-256 checksums and software versions before release.

Do not imply these steps are complete until the artifacts have been added and reviewed.
