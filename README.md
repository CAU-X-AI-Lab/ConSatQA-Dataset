# ConSatQA: A Benchmark for Evaluating Joint Constraint Satisfaction in Retrieval-Augmented Generation

**Can a retrieval-augmented generation system identify one answer that satisfies every condition and explain the evidence for each?** ConSatQA evaluates joint constraint satisfaction across **283,289 Chinese and English QA records**, **20 domains** and **six graph patterns**. Each question has **2–6 explicit semantic constraints**. Each record links to a reference subgraph, and multiple records can share a graph.

[Download](#download) · [Try a question](#try-a-question) · [Dataset](#dataset-overview) · [Evaluation](#evaluation) · [Results](#results) · [Supplementary experiments](#supplementary-experiments) · [Construction and citation](#construction-and-citation) · [Dataset card](dataset_card.md) · [Schema](docs/schema.md) · [中文说明](README.zh-CN.md)

## Download

**[Full dataset on GitHub Releases · 283,289 QA records](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/v1.0.0)**. Download all three ZIPs for the full benchmark, or choose one subset below. The repository and GitHub’s automatic source archives contain only 360 sample rows. [Construction resources](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/resource-data-v1) are optional.

| Subset | Source | Language | QA records | ZIP |
|---|---|---|---:|---:|
| ConSatQA-FB | FB15K-237 | English | 176,972 | [164.58 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-FB.zip) |
| ConSatQA-CM | CPubMed-KG | Chinese | 93,871 | [67.76 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-CM.zip) |
| ConSatQA-UD | UD-KG from UltraDomain | English | 12,446 | [96.26 MiB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-UD.zip) |

Extract each ZIP into the parent of `ConSatQA-Dataset/`. Each ZIP includes that top-level directory. The [download guide](downloads.md) covers verification, paths and extraction. The [Croissant metadata](consatqa-croissant.json) maps the nine CSV columns to the three archives.

**Evidence.** Each question links to a GraphML subgraph. Check the [data card](dataset_card.md#coverage-and-limitations) for passage and answer availability in ConSatQA-CM and report the number of questions scored.

<details>
<summary>Verify downloads, extract archives and view SHA-256 checksums</summary>

From the repository root, check each downloaded file against the [manifest](statistics/archives_manifest.csv). Each ZIP includes the `ConSatQA-Dataset/` directory. Extract to the parent directory of a clone with that name. Use a fresh location if the destination files already exist.

```sh
python scripts/verify_release.py ConSatQA-FB.zip ConSatQA-CM.zip ConSatQA-UD.zip
```

**Windows PowerShell**

```powershell
Expand-Archive -LiteralPath ConSatQA-FB.zip -DestinationPath ..
Expand-Archive -LiteralPath ConSatQA-CM.zip -DestinationPath ..
Expand-Archive -LiteralPath ConSatQA-UD.zip -DestinationPath ..
```

**Linux / macOS**

```sh
unzip ConSatQA-FB.zip -d ..
unzip ConSatQA-CM.zip -d ..
unzip ConSatQA-UD.zip -d ..
```

**SHA-256**

```text
74d40996cc8845eb54939098e3cd299acef7c6a41c56e2f6bf95e7355ea3b054  ConSatQA-FB.zip
f17359f24ec420cb7d3f627487444d1fd8a48d10c544422aff5cf0450b5cab64  ConSatQA-CM.zip
60e0b76905c4aa82342aee1f073e85260833c3452cc479a729f34ff2716957b5  ConSatQA-UD.zip
0ce990e3c00f6dfc682c41303ab67bf25d81cbabb044b6e75cdb38110c8eed87  ConSatQA-Resources.zip
```

The optional [construction inputs](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/resource-data-v1/ConSatQA-Resources.zip) have their own digest on the last line. To check a single ZIP, use `Get-FileHash -Algorithm SHA256 ConSatQA-FB.zip` in PowerShell or `shasum -a 256 ConSatQA-FB.zip` on macOS.

</details>

<details>
<summary>Repository layout, CSV fields and evidence paths</summary>

The repository contains the [samples](samples), [statistics](statistics), [results](results) and [scripts](scripts). Extracting the ZIPs adds `data/` for evaluation and, optionally, `resources/` for construction. Each subset uses the six pattern folders shown below.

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
    ConSatQA-CM/
    ConSatQA-UD/
  resources/
  samples/
  statistics/
  results/
    supplementary/
  scripts/
    generation/
  docs/
```

Read `queries/queries.csv` for each structure. The records under `queries/parts/` are source copies. Resolve all three path columns relative to the structure directory, including the domain and batch in ConSatQA-UD. For example, `FB_bridge_star_000001` is in `data/ConSatQA-FB/bridge_star/queries/queries.csv`. Its graph path starts with `evidence/`.

```csv
id,dataset,domain,structure,query,answer,evidence_graphml,evidence_text,source_file
```

Multiple questions can share the same evidence. See the [schema](docs/schema.md) for path resolution, the [data card](dataset_card.md#coverage-and-limitations) for coverage by subset and the [file counts](statistics/structure_statistics.csv) for each graph pattern.

</details>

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

To verify an explanation, locate the graph facts supporting each of the four conditions and check which ones the explanation addresses. The reference graph is for evaluation only.

The [samples](samples) contain 20 rows per subset and pattern, 360 in total. Only the example above includes its evidence in Git. The ZIPs provide the remaining records and all available evidence files.

## What makes a partial match?

For each condition, collect the entities that satisfy it. A valid answer lies in the intersection of all those sets. A **partial match** satisfies at least one condition but fails at least one other. A **Bridge-Star** graph gives two candidates shared neighbors and adds distinguishing evidence for the target. In the paper’s example, both Magnesium and Zinc connect to Bone Formation and Thyroid Health. Only Magnesium also connects to Hormone Metabolism and Bone in this graph.

<p align="center"><img src="docs/assets/bridge_star.png" width="530" alt="Magnesium and Zinc with shared and distinguishing neighbors in a Bridge-Star graph"></p>

**270,304 records (95.42%)** carry the Bridge-Star label. The other 12,985 cover single edges, paths, one-hop stars, two-hop stars and cycles. The [dataset card](dataset_card.md) explains construction, human validation, domain counts and answer uniqueness.

<details>
<summary>How one question breaks down into explicit conditions</summary>

The paper asks for **one food** that meets four conditions. The third condition includes the purpose of the calcium. All four must hold for the same food.

| Condition | What the explanation must establish |
|---|---|
| 1. Protein | The food is rich in protein. |
| 2. Vitamin D | The food contains vitamin D. |
| 3. Calcium for bone health | The food provides calcium that supports bone health. |
| 4. Weight management | The food helps with weight management. |

An explanation that covers only protein and vitamin D satisfies two of the four requirements. Its constraint coverage is 2/4, even if the answer itself is correct.

</details>

## Dataset overview

The 189,418 English and 93,871 Chinese QA records span general knowledge, medicine and 18 UltraDomain domains. ConSatQA-UD ranges from 129 questions in cooking to 1,957 in philosophy. Comparisons between subsets reflect language, knowledge source and graph structure together.

<details>
<summary>Table 1 · Subset statistics and all 20 domains</summary>

| Subset | Source | Language | QA records | Mean constraints | Mean entities | Mean evidence triples |
|---|---|---|---:|---:|---:|---:|
| ConSatQA-FB | FB15K-237 | English | 176,972 | 3.4 | 5.4 | 6.2 |
| ConSatQA-UD | UltraDomain via UD-KG | English | 12,446 | 3.8 | 4.7 | 7.1 |
| ConSatQA-CM | CPubMed-KG | Chinese | 93,871 | 4.1 | 6.1 | 9.6 |
| **Total** | | | **283,289** | **3.5** | **5.6** | **7.4** |

The figures follow [Table 1](results/table1_subsets.csv). See the [data card](dataset_card.md#composition) for how to interpret the reported means. GraphML edges include contextual relations, so edge counts cannot substitute for semantic constraint counts.

<p align="center"><img src="docs/assets/domain_distribution.png" width="660" alt="Question counts across three subsets and the 18 domains in ConSatQA-UD"></p>

[All domain counts](statistics/domain_statistics.csv) · [File counts by subset](statistics/overall_statistics.csv)

</details>

<details>
<summary>Six graph patterns · Examples and question counts by subset</summary>

A **single edge** represents one factual relation. A **path** links conditions in order. A **one-hop star** places several conditions directly around a center, while a **two-hop star** extends the branches through intermediate nodes. A **cycle** closes the chain. **Bridge-Star** gives competing entities shared neighbors and adds evidence that distinguishes the target.

<p align="center"><img src="docs/assets/structure_examples.png" width="750" alt="Red arrows identify the answer targets across six graph patterns"></p>

| Pattern | Folder | ConSatQA-FB | ConSatQA-CM | ConSatQA-UD | Total |
|---|---|---:|---:|---:|---:|
| Bridge-Star | `bridge_star` | 172,000 | 90,000 | 8,304 | 270,304 |
| Single edge | `single_edge` | 972 | 1,000 | 1,000 | 2,972 |
| Path | `path_4` | 1,000 | 1,000 | 1,000 | 3,000 |
| One-hop star | `star_1hop` | 1,000 | 1,000 | 1,000 | 3,000 |
| Two-hop star | `star_2hop` | 1,000 | 94 | 1,000 | 2,094 |
| Cycle | `cycle` | 1,000 | 777 | 142 | 1,919 |

[Counts by subset and structure](statistics/structure_statistics.csv)

</details>

### Constraints and human validation

The **answer uniqueness ratio (AUR)** is the share of questions for which exactly one entity in the underlying graph satisfies all explicit conditions. It rises from 96.3% with two conditions to 99.7% with six.

<details>
<summary>Table 2 · Constraint distribution and answer uniqueness</summary>

| Explicit constraints | Share of questions | Mean entities | AUR |
|---:|---:|---:|---:|
| 2 | 28.1% | 4.1 | 96.3% |
| 3 | 26.9% | 5.2 | 97.5% |
| 4 | 23.7% | 6.4 | 97.9% |
| 5 | 14.5% | 7.3 | 98.8% |
| 6 | 6.8% | 8.1 | 99.7% |

[Table 2](results/table2_constraints.csv) groups questions by semantic constraint count. The release records graph patterns but omits per-question constraint counts. AUR requires matching candidates against the source graph.

</details>

Three experts assessed **2,000 randomly sampled questions**. They found 98.2% answerable given the evidence and verified every explicit condition in 98.2%. These are separate question-level checks. Mean fluency was **4.65/5**, ambiguity **1.8%** and Fleiss’ **κ = 0.81**. The annotators participated voluntarily with informed consent. The researchers collected no personal or sensitive information from the annotators.

The annotators identified alternative valid answers for **3 of 2,000** questions. Removing an individual condition preserved the unique answer in **4.7%** of audited questions. A condition can be redundant for identification and still require explanation.

## Evaluation

1. **Build one passage corpus per subset.** Each RAG system receives the same questions and searches the same supporting passages within that subset. Keep answers, reference graphs, structural labels and question-to-passage mappings out of inference.
2. **Retrieve and generate.** The five general-purpose RAG baselines each retrieve their top five results. SG-RAG, the task-specific reference system, represents the question’s constraints as a graph and retrieves matching subgraphs from a knowledge graph it builds from the shared passages. GPT 5.6-sol without retrieval serves as the LLM-only baseline.
3. **Score the answer and explanation separately.** Compute **F1 = 2PR/(P + R)** separately for each system and subset, using precision P and recall R as proportions. Report F1 to two decimals. Hit@1 checks whether the top answer matches the reference and serves as a proxy for joint satisfaction. For explanations, the Empowerment Score adds logical coherence (0–2) to the fraction of explicit constraints correctly addressed (0–1).

The [evaluation guide](results/README.md) describes the full benchmark, balanced and additional evaluation sets, scoring and robustness checks. ConSatQA has no official training or development split.

<details>
<summary>Experimental setup, Emp.S formula and human agreement</summary>

The systems received no training on ConSatQA. The general-purpose baselines are NaiveRAG, RAPTOR, GraphRAG, KAG and LightRAG. Each uses its own retrieval units. The main evaluation uses GPT 5.6-sol with fixed generation prompts on Ubuntu 22.04 with an RTX 4060 GPU.

**Emp.S = L + C<sub>sat</sub> / C<sub>all</sub>** (Equation 1). A standardized LLM prompt scores coherence *L* from 0 to 2. Divide the number of correctly addressed conditions by the total number of explicit conditions. In Figure 1, two responses that rank Magnesium first both receive Hit@1 = 1. At equal coherence, explaining all four constraints instead of just the two shared with Zinc raises Emp.S by 4/4 − 2/4 = 0.5 on the 0–3 scale. On 1,000 sampled questions, Spearman’s correlation with human ratings was **ρ = 0.91** (*p* < 10⁻⁶).

The release omits individual predictions and the original sample IDs. See [reproducibility limits](results/README.md#reproducibility-boundary). Report any exclusions, answer normalization, retrieval settings and sample sizes with new runs.

</details>

## Results

The paper reports results for **283,289 QA records**. The balanced comparison samples **6,000** of them. The cardinality study adds **500 separate questions**. [Table 3](#main-benchmark) · [Table 4](#structure-balanced-evaluation) · [Table 5](#performance-by-constraint-cardinality) · [Robustness](#robustness-across-evaluation-settings)

### Main benchmark

On **ConSatQA-UD**, GraphRAG and LightRAG have similar Hit@1 scores (18.9% vs. 18.5%) and the same rounded F1 (0.17). Their explanation scores differ (1.21 vs. 0.82). On **ConSatQA-FB**, RAPTOR ranks above KAG on Hit@1 (43.6% vs. 41.0%) but below it on Emp.S (0.15 vs. 1.13). Ranking systems by answer accuracy alone can obscure differences in explanation quality.

<p align="center"><img src="docs/assets/table3_comparison.png" width="835" alt="Table 3 comparisons on UD and FB. GraphRAG and LightRAG have the same rounded F1 on UD. RAPTOR and KAG reverse rank across metrics on FB."></p>

| Method | ConSatQA-FB Hit@1 | ConSatQA-CM Hit@1 | ConSatQA-UD Hit@1 |
|---|---:|---:|---:|
| GPT 5.6-sol without retrieval | 18.9% | 7.1% | 11.1% |
| NaiveRAG | 16.7% | 15.2% | 16.4% |
| RAPTOR | 43.6% | 10.0% | 11.7% |
| GraphRAG | 33.1% | 21.4% | 18.9% |
| KAG | 41.0% | 30.3% | 25.8% |
| LightRAG | 21.3% | 15.3% | 18.5% |
| SG-RAG | **83.5%** | **62.7%** | **62.4%** |

#### Table 3 · Hit@1, precision, recall, F1 and Emp.S for all three subsets

[Download Table 3](results/table3_main.csv). The first row uses GPT 5.6-sol without retrieval. Hit@1, precision and recall are percentages. F1 ranges from 0 to 1 and Emp.S from 0 to 3.

**ConSatQA-FB**

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 18.9% | 20.8% | 20.2% | 0.20 | 0.44 |
| NaiveRAG | 16.7% | 15.5% | 17.1% | 0.16 | 0.83 |
| RAPTOR | 43.6% | 42.6% | 44.1% | 0.43 | 0.15 |
| GraphRAG | 33.1% | 30.7% | 33.6% | 0.32 | 1.44 |
| KAG | 41.0% | 40.9% | 41.7% | 0.41 | 1.13 |
| LightRAG | 21.3% | 22.0% | 22.1% | 0.22 | 0.96 |
| SG-RAG | 83.5% | 83.6% | 83.6% | 0.84 | 1.89 |

**ConSatQA-CM**

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 7.1% | 17.2% | 7.1% | 0.10 | 0.20 |
| NaiveRAG | 15.2% | 9.3% | 18.4% | 0.12 | 0.59 |
| RAPTOR | 10.0% | 9.5% | 11.6% | 0.10 | 0.11 |
| GraphRAG | 21.4% | 14.7% | 22.7% | 0.18 | 1.11 |
| KAG | 30.3% | 30.4% | 30.9% | 0.31 | 1.51 |
| LightRAG | 15.3% | 9.4% | 17.2% | 0.12 | 0.76 |
| SG-RAG | 62.7% | 62.3% | 62.9% | 0.63 | 1.65 |

**ConSatQA-UD**

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 11.1% | 9.4% | 12.3% | 0.11 | 0.29 |
| NaiveRAG | 16.4% | 14.3% | 17.5% | 0.16 | 0.70 |
| RAPTOR | 11.7% | 10.7% | 12.3% | 0.11 | 0.14 |
| GraphRAG | 18.9% | 14.6% | 20.1% | 0.17 | 1.21 |
| KAG | 25.8% | 26.1% | 26.7% | 0.26 | 1.31 |
| LightRAG | 18.5% | 16.2% | 18.9% | 0.17 | 0.82 |
| SG-RAG | 62.4% | 66.1% | 66.2% | 0.66 | 1.63 |

Among the five general-purpose systems, RAPTOR leads on ConSatQA-FB Hit@1, while KAG leads on ConSatQA-CM and ConSatQA-UD. SG-RAG has the highest Hit@1 and Emp.S on each subset.

Table 3 compares **seven systems**. Tables 4 and 5 evaluate the **six RAG systems**. The mean in Table 5 covers the **five general-purpose baselines** only.

### Structure-balanced evaluation

Bridge-Star makes up 95.42% of the full set. [Table 4](results/table4_structure.csv) gives each of the six patterns equal weight by sampling 1,000 questions per pattern (**6,000 in total**). Each cell shows Hit@1. The macro column averages the six percentages in the row.

| Method | Edge | Path | 1-Star | 2-Star | Cycle | Bridge-Star | Macro |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 80.0% | 17.7% | 16.2% | 15.3% | 14.4% | 16.0% | 26.6% |
| RAPTOR | 59.8% | 10.9% | 9.9% | 10.7% | 9.5% | 26.1% | 21.2% |
| GraphRAG | 84.2% | 26.4% | 23.1% | 25.0% | 22.8% | 24.5% | 34.3% |
| KAG | 85.1% | 36.5% | 34.8% | 33.1% | 35.3% | 31.4% | 42.7% |
| LightRAG | 87.3% | 16.9% | 19.1% | 16.0% | 17.4% | 18.3% | 29.2% |
| SG-RAG | 88.5% | 72.3% | 61.9% | 61.7% | 62.0% | 74.9% | 70.2% |

LightRAG leads KAG on single edges (87.3% vs. 85.1%) but trails it on Bridge-Star (18.3% vs. 31.4%). Across all six patterns, SG-RAG reaches **70.2%** macro Hit@1 and KAG **42.7%**. The Hit@1 gap between SG-RAG and KAG widens from **3.4 percentage points** on single edges (88.5% vs. 85.1%) to **43.5 points** on Bridge-Star (74.9% vs. 31.4%). The gap ranges from 26.7 to 35.8 points across the other four patterns.

### Performance by constraint cardinality

[Table 5](results/table5_cardinality.csv) uses **500 additional Bridge-Star questions** from CPubMed-KG, with 100 at each constraint level. They are separate from the 283,289 main QA records. Each has one target-specific condition and one to five shared conditions. The first row counts same-type entities in the complete graph satisfying all conditions. The remaining rows report Hit@1.

| Measure | 2C | 3C | 4C | 5C | 6C |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mean full matches | 1.07 | 1.08 | 1.03 | 1.02 | 1.02 |
| NaiveRAG | 26% | 20% | 17% | 16% | 13% |
| RAPTOR | 31% | 31% | 30% | 30% | 29% |
| GraphRAG | 33% | 33% | 32% | 28% | 26% |
| KAG | 36% | 37% | 34% | 31% | 30% |
| LightRAG | 35% | 34% | 29% | 21% | 22% |
| SG-RAG | 70% | 67% | 68% | 63% | 63% |
| General-purpose mean | 32.2% | 31.0% | 28.4% | 25.2% | 24.0% |

Mean Hit@1 across the five general-purpose RAG methods falls from **32.2% to 24.0%** as the number of constraints rises from two to six. Each group has about one full match on average (1.02–1.08). SG-RAG leads at every level, with 70% at 2C and 63% at 6C. Counts for any subset of constraints include candidates satisfying all conditions.

#### Mean candidate counts by number of constraints applied

For each of the five groups of 100 additional CPubMed-KG questions, count same-type entities in the complete graph. For each question, average across all subsets of the indicated size, then average across the group. The diagonal reproduces the full-match row of Table 5. A dash marks a subset size larger than the question’s constraint count.

| Total constraints | Apply 1 | Apply 2 | Apply 3 | Apply 4 | Apply 5 | Apply 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1,760.55 | 1.07 | — | — | — | — |
| 3 | 1,593.41 | 80.25 | 1.08 | — | — | — |
| 4 | 1,295.73 | 100.25 | 23.55 | 1.03 | — | — |
| 5 | 1,241.16 | 93.34 | 19.95 | 2.26 | 1.02 | — |
| 6 | 1,826.33 | 109.37 | 26.38 | 5.23 | 1.17 | 1.02 |

For the same six-constraint questions, two conditions leave 109.37 candidates on average, four leave 5.23 and all six leave 1.02. The 1.07 in the first row comes from a different group of questions. [Source CSV](results/supplementary/partial_candidates.csv)

Run `python scripts/analyze_results.py` to recalculate the comparisons in Tables 3–5 from the [aggregate results](results/README.md). This script uses no model calls.

### Robustness across evaluation settings

On **1,000 sampled questions**, the paper reports that NaiveRAG, GraphRAG, LightRAG and SG-RAG retain their relative rankings across five generators when evidence and prompts are fixed within each method. Increasing the retrieval budget from five to ten improves general-purpose baselines by **0.2–0.7 percentage points**. SG-RAG is excluded from the budget comparison because it retrieves matching subgraphs without a fixed top-k budget.

## Supplementary experiments

[Read all eight supplementary tables together or download the CSVs](results/supplementary/README.md). The partial-match matrix appears above with Table 5. Expand any experiment below to inspect its measurements.

Compare systems within each supplementary table. The generator and budget studies use a sample of 1,000 questions. Table 3 uses GPT 5.6-sol for the main evaluation. Supplementary scores are excluded from the averages in Tables 3–5.

<details>
<summary>Generator sensitivity · Hit@1 across five generators</summary>

Hit@1 on 1,000 sampled questions. Each method kept its own retrieved evidence and prompt fixed while the generator changed.

| Method | GPT-5.1 | GPT-4o-mini | GLM-4-Flash | Gemini-2.5 | Qwen-3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 15.0% | 15.5% | 14.5% | 15.1% | 14.5% |
| GraphRAG | 35.6% | 36.3% | 33.2% | 34.7% | 33.8% |
| LightRAG | 25.2% | 26.8% | 25.7% | 24.5% | 25.0% |
| SG-RAG | 77.1% | 76.2% | 75.9% | 76.6% | 75.3% |

The four methods keep the same rank across all five generators. GraphRAG ranges from 33.2% to 36.3% on this sample. [Source CSV](results/supplementary/generators.csv)

</details>

<details>
<summary>Retrieval budget · Hit@1 at k = 1, 3, 5 and 10</summary>

Hit@1 on the same 1,000 questions using GPT-5.1. Each method retrieves its own top *k* results. The last column gives the change from *k* = 5 to *k* = 10 in percentage points.

| Method | k=1 | k=3 | k=5 | k=10 | Δ (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 10.2% | 13.2% | 15.0% | 15.4% | +0.4 |
| RAPTOR | 10.1% | 10.5% | 10.5% | 10.7% | +0.2 |
| GraphRAG | 31.6% | 34.9% | 35.6% | 35.8% | +0.2 |
| KAG | 30.1% | 32.1% | 33.4% | 34.1% | +0.7 |
| LightRAG | 24.9% | 25.3% | 25.2% | 25.7% | +0.5 |

All five methods gain 0.2–0.7 percentage points from the larger budget. KAG has the largest gain. A fixed top-k comparison excludes the subgraph-matching method. [Source CSV](results/supplementary/retrieval_budget.csv)

</details>

<details>
<summary>Graph perturbations · Hit@1 at three graph edit distances</summary>

Hit@1 on 1,000 questions under three levels of graph edit distance (GED). These columns measure the extent of graph edits. The constraint counts in Table 5 measure a different property.

| Method | GED 1 | GED 2 | GED 3 |
| --- | ---: | ---: | ---: |
| GraphRAG | 25.9% | 23.6% | 23.2% |
| LightRAG | 15.2% | 14.0% | 13.3% |
| SubgraphRAG | 33.1% | 31.9% | 31.6% |
| HyperGraphRAG | 29.1% | 27.5% | 26.3% |
| SG-RAG | 80.0% | 79.2% | 43.3% |

SG-RAG changes from 80.0% to 79.2% between GED 1 and 2, then falls to 43.3% at GED 3. SubgraphRAG changes from 33.1% to 31.6% across the three levels. [Source CSV](results/supplementary/graph_perturbations.csv)

</details>

<details>
<summary>Low-frequency domains · Hit@1 in the five smallest domains</summary>

Hit@1 for the five smallest domains in ConSatQA-UD. Parentheses give question counts. The column “Law” maps to the release label `legal`.

| Method | Cooking (129) | Biology (161) | Art (223) | Music (285) | Law (307) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 14.4% | 15.1% | 14.8% | 14.3% | 15.1% |
| RAPTOR | 12.5% | 12.2% | 10.8% | 13.1% | 11.6% |
| GraphRAG | 20.0% | 19.2% | 19.1% | 18.8% | 17.9% |
| KAG | 26.9% | 26.0% | 29.4% | 29.8% | 27.5% |
| LightRAG | 21.8% | 18.4% | 24.3% | 19.3% | 21.6% |
| SG-RAG | 63.1% | 64.9% | 64.0% | 62.7% | 64.5% |

The five columns cover 1,105 questions. KAG leads the five general-purpose baselines in each domain, with Hit@1 between 26.0% and 29.8%. [Source CSV](results/supplementary/low_frequency_domains.csv)

</details>

<details>
<summary>Online latency · End-to-end latency for ten methods</summary>

End-to-end time in seconds for four, five and six constraints. Timing includes question parsing, retrieval, subgraph assembly where applicable and answer generation. Configuration and hardware affect these measurements.

| Method | 4C (s) | 5C (s) | 6C (s) |
| --- | ---: | ---: | ---: |
| NaiveRAG | 10.56 | 10.59 | 10.41 |
| RAPTOR | 4.20 | 4.18 | 4.52 |
| GraphRAG | 16.95 | 17.77 | 17.65 |
| LightRAG | 8.94 | 9.48 | 9.56 |
| SubgraphRAG | 17.42 | 17.95 | 18.21 |
| HyperGraphRAG | 17.93 | 18.10 | 18.54 |
| LinearRAG | 7.36 | 7.74 | 7.92 |
| DyPRAG | 11.86 | 11.34 | 11.71 |
| KAG | 13.15 | 13.92 | 14.38 |
| SG-RAG | 10.31 | 11.00 | 10.99 |

RAPTOR has the lowest latency at each level, ranging from 4.18 to 4.52 seconds. The recorded SG-RAG times span 10.31–11.00 seconds. [Source CSV](results/supplementary/online_latency.csv)

</details>

<details>
<summary>Offline indexing · Indexing hours by source</summary>

One-time indexing cost in hours by source. FB and CM refer to the sources for ConSatQA-FB and ConSatQA-CM. UltraDomain supplies the texts for ConSatQA-UD.

| Source | GraphRAG | LightRAG | SG-RAG |
| --- | ---: | ---: | ---: |
| FB | 10 | 13 | 14 |
| UltraDomain | 21 | 23 | 28 |
| CM | 8 | 10 | 11 |

Compared with LightRAG, SG-RAG takes one additional hour on FB, five on UltraDomain and one on CM. These costs are separate from per-question latency. [Source CSV](results/supplementary/offline_indexing.csv)

</details>

<details>
<summary>Natural Questions · Hit@1 on an external benchmark</summary>

This external evaluation uses the Natural Questions dataset and its own protocol. Compare methods within this table. Its scores do not enter the ConSatQA averages.

| Method | Hit@1 |
| --- | ---: |
| NaiveRAG | 79.51% |
| GraphRAG | 85.92% |
| LightRAG | 88.41% |
| SG-RAG | 89.33% |

The gap between SG-RAG and LightRAG is 0.92 percentage points on this external benchmark. [Source CSV](results/supplementary/natural_questions.csv)

</details>

## Construction and citation

### Construction and prompt templates

1. **Extract a structure.** For ConSatQA-UD, first extract entity–relation triples from UltraDomain texts with an LLM. For Bridge-Star, choose two non-adjacent, high-degree nodes of the same type and their one-hop neighborhoods. The two nodes must share at least one neighbor.
2. **Choose conditions.** Hide the target. Shared conditions make both nodes plausible, and target-specific conditions distinguish the reference answer. The [AUR results](#constraints-and-human-validation) measure how often the graph admits a unique answer.
3. **Write the question.** Use a fixed template to express all selected conditions in natural language without naming the target. The paper reports GPT 5.6-sol for this step.

The [ConSatQA-FB](scripts/generation/generate_fb_multi_structure_qa.py), [ConSatQA-CM](scripts/generation/generate_cm_multi_structure_qa.py) and [ConSatQA-UD](scripts/generation/generate_ud_multi_structure_qa.py) scripts implement the five complementary patterns. Select the paper’s generator explicitly with `--model gpt-5.6-sol`. The helper scripts default to `gpt-4o-mini`. The [construction guide](docs/construction.md) lists the inputs, dependencies and [extra FB generation pass](scripts/generation/regenerate_fb_single_cycle_diverse_qa.py).

For Bridge-Star, the repository provides examples and [illustrative prompts](docs/prompts.md). A complete extractor is unavailable. Each template below uses the target during construction and keeps its name out of the question.

<details>
<summary>Extract a structure-grounded evidence subgraph</summary>

```text
Graph: G = (V, E)
Node fields: node_id, label, type, optional_description
Edge fields: source, target, relation_label, optional_relation_description
Candidate structure type: {STRUCTURE_TYPE}
Target sample count: {N}
Minimum constraints: {MIN_CONSTRAINTS}
Maximum constraints: {MAX_CONSTRAINTS}

You are constructing structure-grounded evidence subgraphs for a multi-constraint QA benchmark.

Given a knowledge graph and a requested structure type, extract compact subgraphs that satisfy all requirements below.

Structure types:
1. single_edge:
   Select one factual edge (u, r, v). The answer is one endpoint, and the other endpoint and the relation provide the visible clues.

2. path_4:
   Select a four-node simple path v1 - v2 - v3 - v4. The answer must be an internal node whose identity can be determined only by combining the ordered path constraints. Preserve edge order.

3. star_1hop:
   Select a center node c and at least two one-hop neighbors. The answer is c. Each neighbor-relation pair must act as an independent constraint on c.

4. star_2hop:
   Select a center node c and at least two two-hop branches c - b_i - l_i. The answer is c. Each branch must contribute a hierarchical constraint through both b_i and l_i.

5. cycle:
   Select a simple cycle with 4 to 6 nodes. Hide one node as the answer. The remaining nodes and edge relations must form a closed relational dependency that determines the missing node.

6. bridge_star:
   Select exactly two non-adjacent, high-degree core candidates of the same type that share bridge neighbors, then choose one target core c*. The evidence subgraph must include:
   - target core c*
   - shared bridge neighbors that also connect to competing same-type cores
   - unique neighbors or relations that distinguish c* from the competing cores
   The answer is c*. Shared bridge neighbors create ambiguity; unique neighbors resolve it.

Hard constraints:
1. The extracted subgraph must be connected.
2. The answer node must be unique within the original graph under the visible constraints.
3. Use 2 to 6 explicit semantic constraints whenever possible.
4. Keep the evidence compact: include only nodes and edges needed for answer uniqueness, plus minimal bridge evidence for ambiguity checking.
5. Do not include the answer label in the question shown to the evaluated system.
6. Avoid degenerate samples where one constraint alone identifies the answer unless the requested type is single_edge.
7. Prefer relation descriptions that are understandable as natural-language constraints.
8. Remove duplicate, near-identical, self-loop, noisy, or type-only edges.
9. Preserve all node labels and relation labels exactly as they appear in the source graph.
10. For bridge_star, include at least one shared bridge constraint and at least one target-specific distinguishing constraint.

For each accepted subgraph, return JSON only:
{
  "structure_type": "{STRUCTURE_TYPE}",
  "answer_node_id": "...",
  "answer_label": "...",
  "visible_nodes": [
    {"node_id": "...", "label": "...", "type": "...", "role": "constraint|bridge|competitor|intermediate"}
  ],
  "hidden_nodes": [
    {"node_id": "...", "label": "...", "type": "...", "role": "answer"}
  ],
  "edges": [
    {"source": "...", "target": "...", "relation": "...", "description": "..."}
  ],
  "constraints": [
    {"text": "natural-language constraint without revealing the answer", "supporting_edge_ids": ["..."]}
  ],
  "uniqueness_check": {
    "candidate_answer_type": "...",
    "num_matching_candidates": 1,
    "rejected_competitors": ["..."],
    "reason": "why the visible constraints uniquely identify the answer"
  }
}
```

</details>

<details>
<summary>Generate a natural-language question</summary>

```text
You are a natural-language QA construction assistant.
Rewrite the provided structure-grounded evidence into one fluent human question.

Input:
Domain: {DOMAIN}
Language: {LANGUAGE}
Structure type: {STRUCTURE_TYPE}
Gold answer: {ANSWER}
Entities that must appear verbatim in the question: {REQUIRED_ENTITIES}
Structure-specific requirement: {STRUCTURE_GUIDANCE}
Readable relation constraints: {RELATION_CONSTRAINTS}
Evidence triples: {TRIPLES}

Hard rules:
1. Return JSON only.
2. Generate exactly one natural-language question.
3. The question must have exactly one entity answer, and that answer must be {ANSWER}.
4. The question must not contain {ANSWER}.
5. Every entity in {REQUIRED_ENTITIES} must appear verbatim in the question.
6. Express all relation constraints needed to identify the answer; do not omit a main constraint.
7. Do not add facts, background knowledge, synonyms, dates, types, or relations that are not supported by the evidence.
8. Do not ask for a list, multiple answers, comparison, explanation, advice, or a yes/no judgment.
9. Do not use graph-construction terms such as path, star, center node, two-hop, cycle, loop, graph, triple, evidence, subgraph, entity, constraint set, or shared bridge.
10. Avoid vague wording such as "associated with", "related to", "connected to", "linked to", "corresponds to", "what does this indicate", "the answer", or "the entity"; verbalize the concrete relation meaning instead.
11. Prefer a plain, answer-directed question over stylistic variety.
12. The question should read like a person asking about a real fact, clinical case, domain fact, or knowledge lookup, not like a database query.

Structure-specific rules:
1. single_edge:
   Ask for one endpoint using the other endpoint and the relation as the visible clue.
2. path_4:
   Preserve the ordered dependency among path nodes. The question must make the intermediate relational chain clear.
3. star_1hop:
   Use every branch as a parallel condition that jointly identifies the hidden center answer.
4. star_2hop:
   Use every two-hop branch as a hierarchical condition; do not ask about an intermediate or leaf node.
5. cycle:
   Use a stable chain style that states each visible cycle relation in order, then asks for the missing/shared answer entity.
6. bridge_star:
   Mention both target-specific distinguishing constraints and shared bridge context. The shared bridge context alone must not be enough to answer the question; the distinguishing constraints must resolve ambiguity.

Output format:
{
  "query": "...",
  "answer": "{ANSWER}",
  "used_evidence_indices": [1, 2, 3]
}
```

</details>

<details>
<summary>Generate a Bridge-Star question</summary>

```text
Generate one fluent question from a Bridge-Star evidence subgraph.

Gold answer: {ANSWER}
Answer type: {CORE_TYPE}
Required visible entities: {REQUIRED_ENTITIES}
Target-specific distinguishing constraints:
{UNIQUE_DESC}
Shared bridge context:
{COMMON_DESC}
Readable evidence triples:
{TRIPLES}

Requirements:
1. The question must ask for exactly one {CORE_TYPE}.
2. The answer must be {ANSWER}, but {ANSWER} must not appear in the question.
3. Include every required visible entity verbatim.
4. Express both the target-specific distinguishing constraints and the shared bridge context.
5. The shared bridge context should create the natural setting or ambiguity, while the distinguishing constraints should identify the answer.
6. Do not use graph terms such as bridge, core node, shared neighbor, unique neighbor, subgraph, edge, triple, or evidence.
7. Do not ask for a list, explanation, comparison, or yes/no answer.
8. Return only JSON.

Output:
{
  "query": "...",
  "answer": "{ANSWER}",
  "used_evidence_indices": [1, 2, 3]
}
```

</details>

### Citation and license

The original contributions to ConSatQA are licensed under [CC BY 4.0](LICENSE). The terms for FB15K-237, CPubMed-KG and UltraDomain apply to their respective source materials. ConSatQA is designed for controlled factual QA evaluation. Generated questions may differ from real search queries. The medical subset is unsuitable for clinical decisions.

Please cite the manuscript and identify the release and archive checksums used in your experiments.

```bibtex
@misc{zhang2026consatqa,
  author = {Zhang, Xiao and Zhu, Ruixin and Lv, Chunli and Xie, Miao},
  title = {{ConSatQA}: A Benchmark for Evaluating Joint Constraint Satisfaction in Retrieval-Augmented Generation},
  year = {2026},
  howpublished = {Manuscript and dataset},
  url = {https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset}
}
```
