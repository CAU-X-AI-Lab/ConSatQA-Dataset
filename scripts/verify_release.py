"""Check the published archives in place, without extracting them or calling a service."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "id dataset domain structure query answer evidence_graphml evidence_text source_file".split()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def verify_subset(archive, subset):
    stats = read_csv(ROOT / "statistics/structure_statistics.csv")
    patterns = [row for row in stats if row["dataset"] == subset]
    check(len(patterns) == 6, subset)
    seen = set()
    missing_answers = []
    n_text = 0
    for spec in patterns:
        pattern = spec["structure"]
        base = f"ConSatQA-Dataset/data/{subset}/{pattern}/"
        info = json.loads(archive.read(base + "metadata.json"))
        check({k: str(v) for k, v in info.items()} == spec, base + "metadata.json")
        sample_dir = ROOT / "samples" / subset / pattern
        check(json.loads((sample_dir / "metadata.json").read_bytes()) == info, base)
        sample = read_csv(sample_dir / "sample_queries.csv")
        check(len(sample) == 20, base + "sample size")
        answers = set()
        graphs = set()
        rows = text = gold = 0
        with archive.open(base + spec["query_file"]) as binary:
            reader = csv.DictReader(io.TextIOWrapper(binary, encoding="utf-8-sig", newline=""))
            check(reader.fieldnames == FIELDS, base + "header")
            for row in reader:
                key = row["id"]
                check(key and key not in seen and row["query"].strip(), key)
                check(row["dataset"] == subset and row["structure"] == pattern, key)
                if rows < len(sample):
                    check(row == sample[rows], "Sample mismatch at " + key)
                seen.add(key)
                rows += 1
                answers.add(row["answer"])
                if row["answer"].strip():
                    gold += 1
                else:
                    missing_answers.append(key)
                for field in ("source_file", "evidence_graphml", "evidence_text"):
                    rel = row[field]
                    if field == "evidence_text" and not rel:
                        check(subset == "ConSatQA-CM" and pattern != "bridge_star", key)
                        continue
                    check(rel and archive.getinfo(base + rel).file_size > 0, key + " " + field)
                graphs.add(row["evidence_graphml"])
                text += bool(row["evidence_text"])
        n_text += text
        check(rows == info["num_qa"] and gold == info["rows_with_answer"], base + "rows")
        check(len(answers) == info["num_unique_answers"], base + "answers")
        check(len(graphs) == info["num_referenced_graphml"], base + "graphs")
        check(text == info["rows_with_text"], base + "passages")
        for ext, field in ((".graphml", "num_graphml"), (".txt", "num_txt")):
            count = sum(n.startswith(base) and n.endswith(ext) for n in archive.namelist())
            check(count == info[field], base + ext)
    print(f"  {len(seen):,} rows with graph references | {n_text:,} with passages")
    if missing_answers:
        print("  Empty answer fields:", ", ".join(missing_answers))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", type=Path, help="One or more unmodified ZIPs")
    args = parser.parse_args()
    manifest = {r["archive"]: r for r in read_csv(ROOT / "statistics/archives_manifest.csv")}
    for path in args.archives:
        check(path.name in manifest, "Unknown archive " + path.name)
        spec = manifest[path.name]
        check(path.stat().st_size == int(spec["size_bytes"]), "Size mismatch for " + path.name)
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        check(digest.hexdigest() == spec["sha256"], "SHA-256 mismatch for " + path.name)
        print(path.name, "SHA-256 OK")
        with ZipFile(path) as archive:
            names = archive.namelist()
            check(len(names) == len(set(names)) == int(spec["num_files"]), path.name)
            check(all(n.startswith("ConSatQA-Dataset/") and ".." not in n.split("/")
                      for n in names), path.name)
            if spec["dataset"] == "ConSatQA-Resources":
                check(all(n.startswith("ConSatQA-Dataset/resources/ConSatQA-") for n in names),
                      "Unexpected resource path")
            else:
                verify_subset(archive, spec["dataset"])


if __name__ == "__main__":
    main()
