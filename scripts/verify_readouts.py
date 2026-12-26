#!/usr/bin/env python3
"""Zero-dependency CLI to inspect NewScience's 306 announced clinical trial readouts."""
import argparse
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "clinical_trial_readouts.csv"


def main():
    p = argparse.ArgumentParser(description="Query NewScience clinical trial readouts CSV")
    p.add_argument("--summary", action="store_true", help="Print dataset counts by main_goal")
    p.add_argument("--drug", help="Filter by drug_slug substring")
    p.add_argument("--goal", help="Filter by main_goal (met, missed, none_set, not_said, update)")
    p.add_argument("--limit", type=int, default=20, help="Max rows to print")
    args = p.parse_args()

    with DATA.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if args.summary:
        drugs = {r["drug_slug"] for r in rows}
        print(f"Drugs: {len(drugs)} | Trial results: {len(rows)}")
        for k, v in Counter(r["main_goal"] for r in rows).most_common():
            print(f"  {k:12s}: {v}")
        return

    filtered = rows
    if args.drug:
        q = args.drug.lower()
        filtered = [r for r in filtered if q in r["drug_slug"].lower()]
    if args.goal:
        filtered = [r for r in filtered if r["main_goal"] == args.goal]

    for r in filtered[: args.limit]:
        print(f"[{r['date']}] {r['drug_slug']} | {r['main_goal']} | {r['what']}")
        print(f"  Summary: {r['summary']}")
        print(f'  Quote:   "{r["verbatim_quote"]}" ({r["source_name"]})')
        print(f"  Page:    {r['newscience_url']}")
        print()


if __name__ == "__main__":
    main()
