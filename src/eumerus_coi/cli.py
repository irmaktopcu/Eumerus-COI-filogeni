from __future__ import annotations

import argparse
import csv
import logging
import sys
from pathlib import Path

from Bio import SeqIO

ROOT = Path(__file__).resolve().parents[2]
LOG = logging.getLogger("eumerus_coi")


def validate(root: Path = ROOT) -> int:
    """Validate core FASTA snapshots and their basic provenance invariants."""
    checks = [
        ("raw", root / "data/raw/eumerus_coi_all_records.fasta", None, None),
        ("shared_window", root / "data/processed/eumerus_coi_shared_550bp.fasta", None, 550),
        ("representatives_71", root / "data/processed/eumerus_coi_71_representatives.fasta", 71, 550),
        ("expanded_92", root / "data/processed/eumerus_coi_92_taxa.fasta", 92, 550),
    ]
    errors: list[str] = []
    for label, path, expected_count, expected_length in checks:
        if not path.is_file():
            errors.append(f"Missing required input: {path.relative_to(root)}")
            continue
        try:
            records = list(SeqIO.parse(path, "fasta"))
        except Exception as exc:  # Biopython provides useful parser detail
            errors.append(f"Could not parse {path.relative_to(root)}: {exc}")
            continue
        if not records:
            errors.append(f"No FASTA records found in {path.relative_to(root)}")
            continue
        accessions = [record.id.split("|")[0] for record in records]
        if len(set(accessions)) != len(accessions):
            errors.append(f"Duplicate accession IDs in {path.relative_to(root)}")
        lengths = {len(record.seq) for record in records}
        if expected_count is not None and len(records) != expected_count:
            errors.append(f"{label}: expected {expected_count} records, observed {len(records)}")
        if expected_length is not None and lengths != {expected_length}:
            errors.append(f"{label}: expected all sequences {expected_length} bp; observed lengths {sorted(lengths)}")
        LOG.info("%s: %d records; sequence lengths=%s", label, len(records), sorted(lengths))

    audit = root / "data/metadata/eumerus_2025_s3_addition_region_audit.csv"
    if audit.is_file():
        with audit.open(newline="", encoding="utf-8-sig") as handle:
            rows = list(csv.DictReader(handle))
        included = sum(row.get("status") == "added_selected" for row in rows)
        if included != 21:
            errors.append(f"Supplement audit: expected 21 selected additions, observed {included}")
        LOG.info("Supplement audit: %d rows, %d selected additions", len(rows), included)
    else:
        errors.append(f"Missing audit table: {audit.relative_to(root)}")

    if errors:
        for error in errors:
            LOG.error(error)
        LOG.error("Validation failed with %d issue(s).", len(errors))
        return 1
    LOG.info("Validation passed. This checks data structure only; it does not reproduce MEGA inference.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="eumerus-coi", description="Validate the archived Eumerus COI analysis inputs")
    parser.add_argument("command", choices=["validate"], help="validation action")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: detected automatically)")
    parser.add_argument("--verbose", action="store_true", help="show informational progress")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO if args.verbose else logging.WARNING, format="%(levelname)s %(message)s")
    sys.exit(validate(args.root.resolve()))


if __name__ == "__main__":
    main()
