"""Reconcile recorded walkthrough steps with an agreed role and revision matrix."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path


def read_rows(source, *, actual):
    keys = ["role", "revision", "action"]
    columns = keys + (["observed", "evidence"] if actual else ["expected"])
    records = csv.reader(source, strict=True)
    if next(records, []) != columns:
        raise ValueError("Expected columns " + ",".join(columns))
    for row in records:
        values = [v.strip() for v in row]
        if len(values) != len(columns) or not all(values[:3]):
            raise ValueError(f"Line {records.line_num}: missing key or wrong column count")
        if values[3] not in ("allow", "deny"):
            raise ValueError(f"Line {records.line_num}: record allow or deny")
        yield tuple(values[:3]), values[3], values[4] if actual else ""


def audit(plan, log):
    expected = {}
    for key, outcome, _ in read_rows(plan, actual=False):
        if key in expected:
            raise ValueError("Duplicate agreed step: " + " / ".join(key))
        expected[key] = outcome
    if not expected:
        raise ValueError("Agree at least one step before a walkthrough")

    issues = []
    observed = defaultdict(list)
    references = set()
    for key, outcome, proof in read_rows(log, actual=True):
        label = " / ".join(key)
        if not proof:
            issues.append(f"Missing evidence: {label}")
        elif proof in references:
            issues.append(f"Repeated evidence reference: {proof}")
        references.add(proof)
        observed[key].append(outcome)
        if key not in expected:
            issues.append(f"Outside the agreed matrix: {label}")
        elif expected[key] != outcome:
            issues.append(f"Mismatch: {label} expected {expected[key]}, recorded {outcome}")
    for key in expected:
        if key not in observed:
            issues.append("Missing step: " + " / ".join(key))
        elif len(observed[key]) > 1:
            issues.append("Repeated step: " + " / ".join(key))
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix", type=Path)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        with args.matrix.open(encoding="utf-8-sig", newline="") as plan, \
                args.record.open(encoding="utf-8-sig", newline="") as log:
            issues = audit(plan, log)
    except (OSError, csv.Error, ValueError) as error:
        parser.error(str(error))
    if issues:
        print("\n".join(issues))
        raise SystemExit(1)
    print("Each agreed step has one matching observation and a distinct evidence reference.")
