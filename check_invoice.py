"""Compare one synthetic portal export with the five-row acceptance fixture."""
import argparse
import csv
from collections import Counter

HEADER = "account record invoice issued cents".split()
EXPECTED = {
    ("A", "03"): ["A,A1,007,2026-03-01,4000", "A,A2,008,2026-03-31,6000"],
    ("A", "04"): ["A,A3,009,2026-04-01,1200"],
    ("B", "03"): ["B,B1,007,2026-03-01,4000", "B,B2,010,2026-03-20,7500"],
    ("B", "04"): [],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("account", choices=["A", "B"])
    parser.add_argument("month", choices=["03", "04"])
    parser.add_argument("file")
    args = parser.parse_args()
    expected = Counter(tuple(s.split(",")) for s in EXPECTED[args.account, args.month])
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as source:
            rows = csv.reader(source, strict=True)
            if next(rows, None) != HEADER:
                parser.error("Expected columns " + ",".join(HEADER))
            actual = Counter(map(tuple, rows))
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(str(error))
    if actual != expected:
        print("Missing rows", sum((expected - actual).values()))
        print("Unexpected rows", sum((actual - expected).values()))
        return 1
    print("PASS", args.account, args.month, "rows", sum(actual.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
