# ConSatQA: A Benchmark for Evaluating Joint Constraint Satisfaction in Retrieval-Augmented Generation

**Can a retrieval-augmented generation system find one answer that satisfies every condition in a question, and explain how it does so?** ConSatQA pairs factual questions with reference answers and evidence graphs so researchers can check each condition. The benchmark covers **283,289 questions** in Chinese and English across **20 domains**, **six graph patterns** and **2–6 explicit constraints** per question as reported in the paper.

[Download](#download) · [Try a question](#try-a-question) · [Evaluation](#evaluation) · [Results](#results) · [Dataset card](dataset_card.md) · [Schema](docs/schema.md) · [中文说明](README.zh-CN.md)

## Download

| Subset | Source | Language | Questions | ZIP |
|---|---|---|---:|---:|
| ConSatQA-FB | FB15K-237 | English | 176,972 | [164.58 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-FB.zip) |
| ConSatQA-CM | CPubMed-KG | Chinese | 93,871 | [67.76 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-CM.zip) |
| ConSatQA-UD | UD-KG from UltraDomain | English | 12,446 | [96.26 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-UD.zip) |

Extract any subset into the parent of `ConSatQA-Dataset/`. Each ZIP includes that top-level directory. The [download guide](downloads.md) covers verification, paths and the [separate construction resources](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/resource-data-v1). The [Croissant metadata](consatqa-croissant.json) maps the nine CSV columns to the three archives.

**Coverage.** All 283,289 rows resolve to GraphML files. Supporting TXT passages are available for 279,418 rows. The remaining 3,871 belong to the five complementary patterns in ConSatQA-CM. Two other rows have empty reference answers. See the [coverage audit](dataset_card.md#coverage-and-limitations) before comparing scores.

## Try a question

> Can you tell me which country is a republic, a member of the United Nations, participated in the 2008 Summer Olympics, and also won medals in the 2012 Summer Olympics?

The reference answer is **Dominican Republic**. An explanation that mentions only its government and UN membership leaves both Olympic conditions unchecked. Inspect the [question](samples/ConSatQA-FB/bridge_star/sample_queries.csv), [passage](samples/ConSatQA-FB/bridge_star/evidence/subgraphs_batch_001_textual_subgraph_0013.txt) and [graph](samples/ConSatQA-FB/bridge_star/evidence/subgraphs_batch_001_textual_subgraph_0013.graphml) together.

Run this example from the repository root with Python 3. It uses the sample files already in the repository.

```python
import csv
from pathlib import Path
from xml.etree import ElementTree

folder = Path("samples/ConSatQA-FB/bridge_star")
with (folder / "sample_queries.csv").open(encoding="utf-8", newline="") as stream:
    row = next(csv.DictReader(stream))

print(row["id"], row["query"])
print(row["answer"])
print((folder / row["evidence_text"]).read_text(encoding="utf-8"))
graph = ElementTree.parse(folder / row["evidence_graphml"])
print("Evidence edges:", len(graph.findall(".//{*}edge")))
```

The [samples](samples) contain 20 rows per subset and pattern, 360 in total. Only the example above includes its evidence in Git. The full ZIPs contain the rest.

## What makes a partial match?

For each condition, collect the entities that satisfy it. A valid answer lies in the intersection of all those sets. A **Bridge-Star** graph gives two candidates shared neighbors and adds distinguishing evidence for the target. In the paper’s example, both Magnesium and Zinc connect to Bone Formation and Thyroid Health. Only Magnesium also connects to Hormone Metabolism and Bone in this graph.

<p align="center"><img src="docs/assets/bridge_star.png" width="530" alt="Magnesium and Zinc with shared and distinguishing neighbors in a Bridge-Star graph"></p>

Bridge-Star accounts for **270,304 questions (95.42%)**. The other 12,985 cover single edges, paths, one-hop stars, two-hop stars and cycles. The [dataset card](dataset_card.md) explains construction, human validation, domain counts and answer uniqueness.

## Evaluation

1. **Build one passage corpus per subset.** Each RAG system receives the same questions and searches the same supporting passages within that subset. Keep answers, reference graphs, structural labels and question-to-passage mappings out of inference.
2. **Retrieve and generate.** The five conventional RAG systems use their top five results. MC-RAG constructs its own graph from the shared corpus and retrieves matching subgraphs. GPT 5.6-sol also runs without retrieval as a separate baseline.
3. **Score the answer and explanation separately.** Report Hit@1, precision, recall and F1. Hit@1 is a proxy for joint satisfaction. For explanations, the Empowerment Score adds logical coherence (0–2) to the fraction of explicit constraints correctly addressed (0–1).

The [evaluation guide](results/README.md) describes the full benchmark, balanced and additional evaluation sets, scoring and robustness checks. ConSatQA has no official training or development split.

## Results

On ConSatQA-FB, RAPTOR and KAG achieve similar Hit@1 (**41.1%** and **40.8%**) and identical reported F1 (**0.41**). Their Empowerment Scores differ by a full point (**0.13** and **1.13**). GraphRAG ranks below KAG on Hit@1 and above it on explanation quality.

<p align="center"><img src="docs/assets/fb_results.png" width="835" alt="Hit@1 and Empowerment Score for all seven systems on ConSatQA-FB"></p>

| Method | ConSatQA-FB Hit@1 | ConSatQA-CM Hit@1 | ConSatQA-UD Hit@1 |
|---|---:|---:|---:|
| GPT 5.6-sol without retrieval | 19.1% | 6.5% | 10.0% |
| NaiveRAG | 14.8% | 14.2% | 14.4% |
| RAPTOR | 41.1% | 9.5% | 10.7% |
| GraphRAG | 31.8% | 20.2% | 18.8% |
| KAG | 40.8% | 30.2% | 24.8% |
| LightRAG | 20.3% | 14.1% | 17.6% |
| MC-RAG | **82.5%** | **61.1%** | **61.8%** |

On **6,000 structure-balanced questions**, MC-RAG and KAG achieve macro Hit@1 of 70.2% and 42.7%. On **500 additional Bridge-Star questions**, the mean Hit@1 of five conventional baselines drops from 32.2% to 24.0% as the number of constraints rises from two to six.

Run `python scripts/analyze_results.py` to recompute these comparisons from the [paper tables](results). The script uses published aggregate values and makes no model calls.

## Construction and citation

See the [construction guide](docs/construction.md), [prompt templates](docs/prompts.md) and [generation scripts](scripts/generation). The original contributions to ConSatQA are licensed under [CC BY 4.0](LICENSE). Source materials retain their respective terms. The medical subset is unsuitable for clinical decisions.

Please cite the manuscript and identify the release and archive checksums used in your experiments.

```bibtex
@misc{zhang2026consatqa,
  author = {Zhang, Xiao and Lv, Chunli and Xie, Miao},
  title = {{ConSatQA}: A Benchmark for Evaluating Joint Constraint Satisfaction in Retrieval-Augmented Generation},
  year = {2026},
  howpublished = {Manuscript and dataset},
  url = {https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset}
}
```
