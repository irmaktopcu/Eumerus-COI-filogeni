# Current analysis methods

## Dataset construction

The source snapshot contains public *Eumerus* COI records. A local pairwise alignment maps each record to PV800295.1. The shared reference-coordinate window is 51–600 (550 columns). Records spanning the full window and with at least 530 unambiguous A/C/G/T sites enter the initial shared-window collection. One record per organism label was selected by called-site count, gap/ambiguity count, and then specimen metadata traceability.

The 2025 Supplement S3 lists additional taxa/accessions. Candidate records were aligned to the same reference; candidates with at least 523 called sites and no more than 20 missing terminal window positions were eligible. The archived expanded FASTA retains 71 original representative sequences and adds 21 eligible records. Three S3-only taxa were not added because no accession was listed or coverage was inadequate. See the audit CSV for record-level decisions.

## Tree inference

The supplied caption reports MEGA12 maximum likelihood under GTR + G + I, five discrete gamma categories, 62.21% invariant sites, and 1,000 bootstrap replicates for 92 sequences. It says 549 positions were used. The exact final alignment, Newick tree, root/outgroup setting and run log were not present in the packaged inputs at the time this repository was assembled; this method summary is therefore an account of the supplied caption, not an independent rerun.

## Interpretation

Group assessments are conditional on sampled taxa and sequence labels. A singleton cannot test monophyly; incomplete group sampling cannot establish monophyly of the full named group. COI is one maternally inherited locus and does not alone resolve species trees or validate morphology-based taxonomy.
