#!/usr/bin/env python3
"""Convenience wrapper; equivalent to `eumerus-coi validate --verbose`."""
from eumerus_coi.cli import validate

if __name__ == "__main__":
    raise SystemExit(validate())
