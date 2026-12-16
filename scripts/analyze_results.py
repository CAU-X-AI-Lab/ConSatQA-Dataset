"""Recompute comparisons from the rounded values in Tables 3–5 of ConSatQA."""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
BASELINES = ("NaiveRAG", "RAPTOR", "GraphRAG", "KAG", "LightRAG")


def table(name):
    with (RESULTS / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def mean(values):
    numbers = list(map(Decimal, values))
    return (sum(numbers) / len(numbers)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def main():
    print("Table 3 | ConSatQA-FB")
    for row in table("table3_main.csv"):
        if row["dataset"] == "ConSatQA-FB":
            print(f'{row["method"]:12} Hit@1 {row["hit_at_1_pct"]}%  F1 {row["f1"]}  Emp.S {row["emp_s"]}')

    print("\nTable 4 | Macro Hit@1 with equal weight for each structure")
    for row in table("table4_structure.csv"):
        method = row.pop("method")
        if len(row) != 6:
            raise ValueError("Expected six structures")
        print(f"{method:12} {mean(row.values())}%")

    print("\nTable 5 | Mean Hit@1 across the five conventional RAG systems")
    for row in table("table5_cardinality.csv"):
        avg = mean(row[m] for m in BASELINES)
        print(f'{row["constraints"]}C  {avg}%  mean full matches {row["mean_candidates"]}')


if __name__ == "__main__":
    main()
