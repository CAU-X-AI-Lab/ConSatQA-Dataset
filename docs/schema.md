# ConSatQA file format

Each of the three subsets has six structure directories. Each structure directory is the base for all file references in its normalized CSV.

```text
ConSatQA-Dataset/
  data/
    ConSatQA-FB/
      bridge_star/
        metadata.json
        queries/
          queries.csv
          parts/
        evidence/
```

Read only `data/ConSatQA-*/*/queries/queries.csv` when counting questions. The `queries/parts/` files preserve construction records and can have different schemas. Counting them again duplicates questions.

## Normalized columns

| Column | Meaning |
|---|---|
| `id` | Stable identifier such as `FB_bridge_star_000001`. Use it to join predictions after inference. |
| `dataset` | `ConSatQA-FB`, `ConSatQA-CM` or `ConSatQA-UD`. |
| `domain` | `freebase`, `medicine` or one of the [18 UltraDomain labels](../statistics/domain_statistics.csv). |
| `structure` | `bridge_star`, `single_edge`, `path_4`, `star_1hop`, `star_2hop` or `cycle`. |
| `query` | Input question in Chinese or English. |
| `answer` | Designated answer as provided by the source record. [Two entries](../dataset_card.md#coverage-and-limitations) are blank. |
| `evidence_graphml` | Relative path to the reference subgraph. |
| `evidence_text` | Relative path to the supporting passage, or an empty string when no passage is packaged. |
| `source_file` | Relative path to the source CSV under `queries/parts/`. Use for provenance only. |

Use a UTF-8 CSV reader with quoting enabled. Preserve the original answer string when importing. Some source answers contain literal quote marks. If you normalize answers for scoring, document the rule.

## Resolve a row

From the repository root after extracting the ConSatQA-FB ZIP, run the following code. It also works for the other subsets after changing the directory name.

```python
import csv
from pathlib import Path

for csv_file in sorted(Path("data/ConSatQA-FB").glob("*/queries/queries.csv")):
    base = csv_file.parent.parent
    with csv_file.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            graph = base / row["evidence_graphml"]
            passage = base / row["evidence_text"] if row["evidence_text"] else None
            source = base / row["source_file"]
            assert graph.is_file() and source.is_file()
            assert passage is None or passage.is_file()
```

Use the complete relative paths. Different UltraDomain domains and batches can reuse a basename. GraphML nodes represent entities and edges represent relations. Context edges may go beyond the conditions expressed in the question.

## Metadata

Each `metadata.json` describes the full partition, including copies in `samples/`. `num_qa` counts normalized rows. `num_graphml` and `num_txt` count physical files. `num_referenced_graphml` counts distinct graph paths actually used by normalized rows. `rows_with_text` and `rows_with_answer` count rows with a passage or a nonempty reference answer respectively. `num_unique_answers` counts distinct raw field values, including the empty string where present. `num_nonempty_unique_answers` excludes blanks.

The sample files contain the first 20 normalized rows of each partition. They are for inspection and parser tests. The evaluation sets described in [Tables 4 and 5](../results/README.md) have different sampling rules.
