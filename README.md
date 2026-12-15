<h1 align="center">MCQA: A Benchmark for Evaluating RAG under Multi-Constraint Question Answering</h1>

**MCQA** (Multi-Constraint Question Answering) tests whether retrieval-augmented generation (RAG) systems can satisfy all explicit semantic constraints in a factual question. It contains **283,289 Chinese and English QA pairs across 20 domains**. The benchmark measures answer correctness, the logical coherence of explanations, and how many required constraints each explanation covers.

Each record links a question and its gold answer to a GraphML evidence subgraph and names a supporting passage. These references let you compare retrievers on the same question and identify which conditions each one missed. See [evidence coverage](#data-layout-and-evidence) for the text files available in v1.0.0.

<p align="center"><a href="#download-the-data">Download</a> · <a href="#quickstart">Quickstart</a> · <a href="#dataset-overview">Dataset</a> · <a href="#evaluation-protocol">Evaluation</a> · <a href="#results">Results</a> · <a href="#construction-and-generation-code">Construction &amp; prompts</a> · <a href="#license-and-sources">License</a></p>

## Download the data

Download the three v1.0.0 archives from GitHub Releases. The directory names `FB`, `CM`, and `UD` correspond to FB-MCQA, CM-MCQA, and UD-MCQA.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Subset</th><th align="center">Versioned asset</th><th align="center">Approximate size</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">CM</td><td align="center"><a href="https://github.com/CAU-X-AI-Lab/MCQA-Dataset/releases/download/v1.0.0/mcqa-cm.zip">mcqa-cm.zip</a></td><td align="center">66.97 MiB</td></tr>
    <tr><td align="left">FB</td><td align="center"><a href="https://github.com/CAU-X-AI-Lab/MCQA-Dataset/releases/download/v1.0.0/mcqa-fb.zip">mcqa-fb.zip</a></td><td align="center">162.87 MiB</td></tr>
    <tr><td align="left">UD</td><td align="center"><a href="https://github.com/CAU-X-AI-Lab/MCQA-Dataset/releases/download/v1.0.0/mcqa-ud.zip">mcqa-ud.zip</a></td><td align="center">95.54 MiB</td></tr>
  </tbody>
</table>
</div>

See [all releases](https://github.com/CAU-X-AI-Lab/MCQA-Dataset/releases) and the separate [source data used for construction](https://github.com/CAU-X-AI-Lab/MCQA-Dataset/releases/tag/resource-data-v1). For the [main evaluation](#evaluation-protocol), the retrieval corpus consists of the supporting passages pooled within each subset.

Extract the ZIPs into a common parent directory. Each ZIP already includes `MCQA-Dataset/data/`. On Windows, use PowerShell to extract them.

```powershell
Expand-Archive mcqa-cm.zip -DestinationPath .
Expand-Archive mcqa-fb.zip -DestinationPath .
Expand-Archive mcqa-ud.zip -DestinationPath .
```

On Linux or macOS, run `unzip mcqa-cm.zip`, `unzip mcqa-fb.zip`, and `unzip mcqa-ud.zip` from the same directory.

<details>
<summary>SHA-256 checksums of the archive copies used in the coverage audit</summary>

```text
d96205703bf491d2a9891ba9c86c4e62ad5c1f9678adf897e3d00b80cc4389c9  mcqa-cm.zip
895e7e8f50d14233ab1d8cd4a4a7f752ecaf195e2239736e0ced0d734b1830c5  mcqa-fb.zip
3816dda03603eacc66b2a9b2dcf17d5fd39470e23c2cb64c0e8347936363f448  mcqa-ud.zip
```

Compare your download using `Get-FileHash` in PowerShell or `shasum -a 256` on Linux/macOS. A matching checksum identifies the same archive copy.

</details>

## Quickstart

**Try a real example before downloading the full archives.** The [FB Bridge-Star sample CSV](samples/FB/bridge_star/sample_queries.csv) contains `FB_bridge_star_000001`. It asks for a country that is a republic and a member of the United Nations, participated in the 2008 Summer Olympics, and won medals in the 2012 Summer Olympics. The reference answer is **Dominican Republic**.

Run this Python example from the repository root to read the sample. It uses only the standard library.

```python
import csv
from pathlib import Path

sample = Path("samples/FB/bridge_star/sample_queries.csv")
with sample.open(encoding="utf-8-sig", newline="") as stream:
    row = next(row for row in csv.DictReader(stream) if row["id"] == "FB_bridge_star_000001")

print(row["query"])
print("Reference answer:", row["answer"])
print("GraphML reference:", row["evidence_graphml"])
```

In the FB archive, this row is in `MCQA-Dataset/data/FB/bridge_star/queries/queries.csv`. Its reference graph is under `MCQA-Dataset/data/FB/bridge_star/evidence/evidence/subgraphs_batch_001_textual_subgraph_0013.graphml`. The graph links the reference country to the requested government form, UN membership, and the two Olympic events. It also contains contextual relations. The sample CSV can be read independently, and the full ZIP supplies the GraphML and text referenced by the row.

## Dataset overview

MCQA includes **93,871 Chinese** and **189,418 English** questions. The three source graphs cover general knowledge, cross-domain text, and medicine. UD-KG was built by prompting a language model to extract entity–relation triples from UltraDomain.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Subset</th><th align="left">Source graph</th><th align="center">Language</th><th align="center">QA pairs</th><th align="center">Avg. constraints</th><th align="center">Avg. entities</th><th align="center">Avg. evidence triples</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">FB-MCQA</td><td align="left">FB15K-237</td><td align="center">English</td><td align="center">176,972</td><td align="center">3.4</td><td align="center">5.4</td><td align="center">6.2</td></tr>
    <tr><td align="left">UD-MCQA</td><td align="left">UD-KG</td><td align="center">English</td><td align="center">12,446</td><td align="center">3.8</td><td align="center">4.7</td><td align="center">7.1</td></tr>
    <tr><td align="left">CM-MCQA</td><td align="left">CPubMed-KG</td><td align="center">Chinese</td><td align="center">93,871</td><td align="center">4.1</td><td align="center">6.1</td><td align="center">9.6</td></tr>
    <tr><td align="left"><strong>Total</strong></td><td align="left"><strong>—</strong></td><td align="center"><strong>Both</strong></td><td align="center"><strong>283,289</strong></td><td align="center"><strong>3.5</strong></td><td align="center"><strong>5.6</strong></td><td align="center"><strong>7.4</strong></td></tr>
  </tbody>
</table>
</div>

The averages are per question as reported in Table 1 of the paper. The released GraphML files can include additional context, so counting all nodes and edges in a file gives a different measure. Domain sizes vary widely. Cross-subset comparisons also reflect differences in language, source graph, and graph structure.

<details>
<summary>Show subset and domain counts</summary>

<p align="center">
  <a href="docs/assets/mcqa_domain_distribution.png"><img src="docs/assets/mcqa_domain_distribution.png" alt="Question counts for the FB, CM, and UD subsets and for the domains within UD" width="500"></a>
  <br><em>The upper panel compares FB, CM, and UD. The lower panel breaks down the 18 domains within UD.</em>
</p>

</details>

### Structural patterns

**Bridge-Star accounts for 95.42% of questions.** The other five patterns support comparisons across different graph structures. The table uses the directory names from the release.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Pattern</th><th align="center">QA rows</th><th align="left">What it represents</th></tr>
  </thead>
  <tbody>
    <tr><td align="left"><code>bridge_star</code></td><td align="center">270,304</td><td align="left">Shared conditions support plausible competing entities. Target-specific conditions distinguish the reference entity.</td></tr>
    <tr><td align="left"><code>single_edge</code></td><td align="center">2,972</td><td align="left">One factual relation, used as an atomic retrieval case.</td></tr>
    <tr><td align="left"><code>path_4</code></td><td align="center">3,000</td><td align="left">An ordered chain of relations.</td></tr>
    <tr><td align="left"><code>star_1hop</code></td><td align="center">3,000</td><td align="left">Several direct conditions around a common center.</td></tr>
    <tr><td align="left"><code>star_2hop</code></td><td align="center">2,094</td><td align="left">Conditions on branches that reach beyond the center's immediate neighbors.</td></tr>
    <tr><td align="left"><code>cycle</code></td><td align="center">1,919</td><td align="left">Conditions expressed as a closed relational chain.</td></tr>
  </tbody>
</table>
</div>

<details>
<summary>Show the six graph patterns</summary>

<p align="center">
  <a href="docs/assets/mcqa_structure_examples.png"><img src="docs/assets/mcqa_structure_examples.png" alt="Six structures: single edge, path, one-hop star, two-hop star, cycle, and Bridge-Star" width="490"></a>
  <br><em>Red arrows mark the answer targets. The Bridge-Star panel shows two cores that share neighbors.</em>
</p>

</details>

### Constraints and answer uniqueness

The paper groups questions by **2–6 explicit semantic constraints**. The answer uniqueness ratio (AUR) is the percentage of questions with exactly one answer in the source graph. Table 2 reports the following distribution. The CSV files record the structural pattern, with no separate constraint-count field.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Constraints</th><th align="center">Share of questions</th><th align="center">Avg. entities</th><th align="center">AUR</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">2</td><td align="center">28.1%</td><td align="center">4.1</td><td align="center">96.3%</td></tr>
    <tr><td align="left">3</td><td align="center">26.9%</td><td align="center">5.2</td><td align="center">97.5%</td></tr>
    <tr><td align="left">4</td><td align="center">23.7%</td><td align="center">6.4</td><td align="center">97.9%</td></tr>
    <tr><td align="left">5</td><td align="center">14.5%</td><td align="center">7.3</td><td align="center">98.8%</td></tr>
    <tr><td align="left">6</td><td align="center">6.8%</td><td align="center">8.1</td><td align="center">99.7%</td></tr>
  </tbody>
</table>
</div>

### Human validation

Three annotators with relevant expertise assessed **2,000 randomly sampled questions**. They rated fluency at **4.65/5** and reported **98.2%** answerability given the evidence, **98.2%** constraint correctness, and **1.8%** ambiguity. Inter-annotator agreement was **Fleiss’ κ = 0.81**. They identified alternative valid answers for **3 of 2,000** questions. The annotators participated voluntarily with informed consent and compensation.

In a separate constraint-removal audit, **4.7%** of audited questions retained the same unique answer after one condition was removed. Automatically generated questions can contain ambiguous wording or redundant conditions.

## Data layout and evidence

```text
MCQA-Dataset/data/<CM|FB|UD>/<structure>/
  queries/queries.csv
  evidence/
  metadata.json
```

The CSV fields are `id`, `dataset`, `domain`, `structure`, `query`, `answer`, `evidence_graphml`, `evidence_text`, and `source_file`. The `answer` field gives the gold answer. Use the GraphML subgraph to trace entities and relations that support the question.

**Coverage in v1.0.0.** All **283,289** questions have a GraphML file. **279,418** also have a matching TXT passage. The remaining **3,871** questions belong to the five complementary patterns in CM-MCQA. Their CSV rows name text files that are absent from the ZIP. This limits reconstruction of the paper’s full CM passage corpus from the released ZIP alone.

<details>
<summary>File counts and question-level coverage</summary>

Multiple questions can reference the same file. The first two numeric columns count files in each ZIP. The last two count questions whose references resolve to packaged files.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Subset</th><th align="center">GraphML files</th><th align="center">TXT files</th><th align="center">Questions with GraphML</th><th align="center">Questions with TXT</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">FB-MCQA</td><td align="center">90,972</td><td align="center">90,972</td><td align="center">176,972</td><td align="center">176,972</td></tr>
    <tr><td align="left">UD-MCQA</td><td align="center">13,322</td><td align="center">13,322</td><td align="center">12,446</td><td align="center">12,446</td></tr>
    <tr><td align="left">CM-MCQA</td><td align="center">33,871</td><td align="center">30,000</td><td align="center">93,871</td><td align="center">90,000</td></tr>
    <tr><td align="left"><strong>Total</strong></td><td align="center"><strong>138,165</strong></td><td align="center"><strong>134,294</strong></td><td align="center"><strong>283,289</strong></td><td align="center"><strong>279,418</strong></td></tr>
  </tbody>
</table>
</div>

</details>

Evidence references are basenames or relative suffixes scoped to the corresponding source and structure. In the complementary subsets, graphs generally live under `evidence/graphml/`, and packaged text under `evidence/text/`. In CM and FB Bridge-Star, paths can include a second `evidence/` directory. In UD Bridge-Star, use the domain and batch in `source_file` to distinguish repeated basenames. For example, `ultradomain/agriculture/query-1/output_queries_part_1.csv` corresponds to `evidence/ultradomain/agriculture/evidence-1/`. The UD archive uses both `evidence-N` and `evidenc-N` directory names.

## Evaluation protocol

The main experiment evaluates all **283,289** QA pairs. MCQA has no official training or development split. None of the evaluated systems was trained on MCQA.

1. **Build one corpus per subset.** Pool the supporting passages within each subset. All RAG systems receive the same questions and search the same passage collection for that subset.
2. **Withhold the reference data.** At inference time, give the system the question. Keep gold answers, reference subgraphs, structural labels, and question-to-passage links private for scoring and error analysis.
3. **Retrieve and generate.** NaiveRAG, RAPTOR, GraphRAG, KAG, and LightRAG retrieve their top five results. MC-RAG builds its own graph from the pooled passages and retrieves matching subgraphs using path-dominance embeddings and an R*-Tree index. The RAG systems use GPT 5.6-sol with fixed generation prompts. The experiments ran on Ubuntu 22.04 with an RTX 4060 GPU.
4. **Score answers and explanations separately.** Report Hit@1, precision, recall, and F1 for answers. Hit@1 measures whether the top answer matches the gold answer. Use the Empowerment Score (Emp.S) for explanations.

**Emp.S = L + C<sub>sat</sub> / C<sub>all</sub>** (Equation 1). A standardized LLM scoring prompt rates logical coherence *L* from 0 to 2. The second term is the fraction of required constraints correctly covered by the explanation. The total ranges from 0 to 3. On 1,000 sampled questions, its Spearman correlation with human explanation ratings was **ρ = 0.91** (*p* < 10<sup>−6</sup>).

## Results

### Main benchmark

The table shows Hit@1 from Table 3. Averaging the GPT 5.6-sol row and the five conventional RAG baselines within each subset gives the **15.8%–28.0%** range reported in the abstract.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Method</th><th align="center">FB-MCQA</th><th align="center">CM-MCQA</th><th align="center">UD-MCQA</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">GPT 5.6-sol</td><td align="center">19.1%</td><td align="center">6.5%</td><td align="center">10.0%</td></tr>
    <tr><td align="left">NaiveRAG</td><td align="center">14.8%</td><td align="center">14.2%</td><td align="center">14.4%</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">41.1%</td><td align="center">9.5%</td><td align="center">10.7%</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">31.8%</td><td align="center">20.2%</td><td align="center">18.8%</td></tr>
    <tr><td align="left">KAG</td><td align="center">40.8%</td><td align="center">30.2%</td><td align="center">24.8%</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">20.3%</td><td align="center">14.1%</td><td align="center">17.6%</td></tr>
    <tr><td align="left"><strong>MC-RAG</strong></td><td align="center"><strong>82.5%</strong></td><td align="center"><strong>61.1%</strong></td><td align="center"><strong>61.8%</strong></td></tr>
  </tbody>
</table>
</div>

RAPTOR leads the five conventional RAG baselines on FB-MCQA. KAG leads on CM-MCQA and UD-MCQA. On FB-MCQA, RAPTOR and KAG achieved similar Hit@1 scores (**41.1%** and **40.8%**) but differed in explanation quality (**0.13** and **1.13** Emp.S). MC-RAG scored **1.86**, **1.64**, and **1.61** on Emp.S for FB-MCQA, CM-MCQA, and UD-MCQA, respectively.

<details>
<summary>All five metrics for each subset (Table 3)</summary>

**FB-MCQA**

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Method</th><th align="center">Hit@1</th><th align="center">Precision</th><th align="center">Recall</th><th align="center">F1</th><th align="center">Emp.S</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">GPT 5.6-sol</td><td align="center">19.1%</td><td align="center">17.8%</td><td align="center">19.2%</td><td align="center">0.18</td><td align="center">0.41</td></tr>
    <tr><td align="left">NaiveRAG</td><td align="center">14.8%</td><td align="center">14.5%</td><td align="center">15.1%</td><td align="center">0.15</td><td align="center">0.78</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">41.1%</td><td align="center">40.6%</td><td align="center">41.1%</td><td align="center">0.41</td><td align="center">0.13</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">31.8%</td><td align="center">31.7%</td><td align="center">31.8%</td><td align="center">0.32</td><td align="center">1.43</td></tr>
    <tr><td align="left">KAG</td><td align="center">40.8%</td><td align="center">40.7%</td><td align="center">40.8%</td><td align="center">0.41</td><td align="center">1.13</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">20.3%</td><td align="center">20.0%</td><td align="center">20.4%</td><td align="center">0.20</td><td align="center">0.93</td></tr>
    <tr><td align="left"><strong>MC-RAG</strong></td><td align="center"><strong>82.5%</strong></td><td align="center"><strong>82.5%</strong></td><td align="center"><strong>82.5%</strong></td><td align="center"><strong>0.82</strong></td><td align="center"><strong>1.86</strong></td></tr>
  </tbody>
</table>
</div>

**CM-MCQA**

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Method</th><th align="center">Hit@1</th><th align="center">Precision</th><th align="center">Recall</th><th align="center">F1</th><th align="center">Emp.S</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">GPT 5.6-sol</td><td align="center">6.5%</td><td align="center">15.3%</td><td align="center">6.5%</td><td align="center">0.09</td><td align="center">0.19</td></tr>
    <tr><td align="left">NaiveRAG</td><td align="center">14.2%</td><td align="center">8.2%</td><td align="center">17.2%</td><td align="center">0.11</td><td align="center">0.56</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">9.5%</td><td align="center">8.7%</td><td align="center">9.5%</td><td align="center">0.09</td><td align="center">0.10</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">20.2%</td><td align="center">12.7%</td><td align="center">22.3%</td><td align="center">0.16</td><td align="center">1.01</td></tr>
    <tr><td align="left">KAG</td><td align="center">30.2%</td><td align="center">30.7%</td><td align="center">30.3%</td><td align="center">0.30</td><td align="center">1.51</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">14.1%</td><td align="center">8.3%</td><td align="center">17.0%</td><td align="center">0.11</td><td align="center">0.73</td></tr>
    <tr><td align="left"><strong>MC-RAG</strong></td><td align="center"><strong>61.1%</strong></td><td align="center"><strong>60.5%</strong></td><td align="center"><strong>61.2%</strong></td><td align="center"><strong>0.61</strong></td><td align="center"><strong>1.64</strong></td></tr>
  </tbody>
</table>
</div>

**UD-MCQA**

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Method</th><th align="center">Hit@1</th><th align="center">Precision</th><th align="center">Recall</th><th align="center">F1</th><th align="center">Emp.S</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">GPT 5.6-sol</td><td align="center">10.0%</td><td align="center">8.4%</td><td align="center">11.1%</td><td align="center">0.10</td><td align="center">0.28</td></tr>
    <tr><td align="left">NaiveRAG</td><td align="center">14.4%</td><td align="center">12.2%</td><td align="center">15.7%</td><td align="center">0.14</td><td align="center">0.68</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">10.7%</td><td align="center">9.7%</td><td align="center">11.4%</td><td align="center">0.10</td><td align="center">0.12</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">18.8%</td><td align="center">14.1%</td><td align="center">20.0%</td><td align="center">0.17</td><td align="center">1.20</td></tr>
    <tr><td align="left">KAG</td><td align="center">24.8%</td><td align="center">25.1%</td><td align="center">25.0%</td><td align="center">0.25</td><td align="center">1.30</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">17.6%</td><td align="center">14.0%</td><td align="center">18.8%</td><td align="center">0.16</td><td align="center">0.80</td></tr>
    <tr><td align="left"><strong>MC-RAG</strong></td><td align="center"><strong>61.8%</strong></td><td align="center"><strong>65.0%</strong></td><td align="center"><strong>67.5%</strong></td><td align="center"><strong>0.66</strong></td><td align="center"><strong>1.61</strong></td></tr>
  </tbody>
</table>
</div>

</details>

### Structure-balanced evaluation

Bridge-Star dominates the full dataset. To give all six patterns equal weight, the paper samples **1,000 questions per pattern** for a total of **6,000**. Macro-averaged Hit@1 across the six patterns is **70.2%** for MC-RAG and **42.7%** for KAG. Table 4 reports Hit@1 for each pattern.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Method</th><th align="center">Single edge</th><th align="center">Path</th><th align="center">One-hop star</th><th align="center">Two-hop star</th><th align="center">Cycle</th><th align="center">Bridge-Star</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">NaiveRAG</td><td align="center">80.0%</td><td align="center">17.7%</td><td align="center">16.2%</td><td align="center">15.3%</td><td align="center">14.4%</td><td align="center">16.0%</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">59.8%</td><td align="center">10.9%</td><td align="center">9.9%</td><td align="center">10.7%</td><td align="center">9.5%</td><td align="center">26.1%</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">84.2%</td><td align="center">26.4%</td><td align="center">23.1%</td><td align="center">25.0%</td><td align="center">22.8%</td><td align="center">24.5%</td></tr>
    <tr><td align="left">KAG</td><td align="center">85.1%</td><td align="center">36.5%</td><td align="center">34.8%</td><td align="center">33.1%</td><td align="center">35.3%</td><td align="center">31.4%</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">87.3%</td><td align="center">16.9%</td><td align="center">19.1%</td><td align="center">16.0%</td><td align="center">17.4%</td><td align="center">18.3%</td></tr>
    <tr><td align="left"><strong>MC-RAG</strong></td><td align="center"><strong>88.5%</strong></td><td align="center"><strong>72.3%</strong></td><td align="center"><strong>61.9%</strong></td><td align="center"><strong>61.7%</strong></td><td align="center"><strong>62.0%</strong></td><td align="center"><strong>74.9%</strong></td></tr>
  </tbody>
</table>
</div>

### Performance by constraint complexity

Table 5 uses **500 additional Bridge-Star questions from CPubMed-KG**, with 100 at each constraint level. Each question has one target-specific constraint. Both core entities share the remaining constraints. A candidate is a same-type entity that satisfies the specified constraints in the complete graph.

The first row gives the mean number of candidates after applying all constraints. The method rows show Hit@1. From two to six constraints, mean Hit@1 across the five conventional RAG baselines falls from **32.2% to 24.0%**, while mean candidate counts stay between **1.02 and 1.08**.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Measurement</th><th align="center">2C</th><th align="center">3C</th><th align="center">4C</th><th align="center">5C</th><th align="center">6C</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">Mean candidates</td><td align="center">1.07</td><td align="center">1.08</td><td align="center">1.03</td><td align="center">1.02</td><td align="center">1.02</td></tr>
    <tr><td align="left">NaiveRAG</td><td align="center">26%</td><td align="center">20%</td><td align="center">17%</td><td align="center">16%</td><td align="center">13%</td></tr>
    <tr><td align="left">RAPTOR</td><td align="center">31%</td><td align="center">31%</td><td align="center">30%</td><td align="center">30%</td><td align="center">29%</td></tr>
    <tr><td align="left">GraphRAG</td><td align="center">33%</td><td align="center">33%</td><td align="center">32%</td><td align="center">28%</td><td align="center">26%</td></tr>
    <tr><td align="left">KAG</td><td align="center">36%</td><td align="center">37%</td><td align="center">34%</td><td align="center">31%</td><td align="center">30%</td></tr>
    <tr><td align="left">LightRAG</td><td align="center">35%</td><td align="center">34%</td><td align="center">29%</td><td align="center">21%</td><td align="center">22%</td></tr>
    <tr><td align="left">MC-RAG</td><td align="center">70%</td><td align="center">67%</td><td align="center">68%</td><td align="center">63%</td><td align="center">63%</td></tr>
  </tbody>
</table>
</div>

<details>
<summary>Candidate counts under partial constraints</summary>

For the six-constraint questions, applying two, four, and six constraints leaves **109.37**, **5.23**, and **1.02** candidates on average. For each question, counts are averaged across all subsets of the specified size, then across the 100 questions in that group. The rightmost populated cell in each row uses all conditions.

<div align="center">
<table align="center">
  <thead>
    <tr><th align="left">Total conditions</th><th align="center">Apply 1</th><th align="center">Apply 2</th><th align="center">Apply 3</th><th align="center">Apply 4</th><th align="center">Apply 5</th><th align="center">Apply 6</th></tr>
  </thead>
  <tbody>
    <tr><td align="left">2</td><td align="center">1,760.55</td><td align="center">1.07</td><td align="center">—</td><td align="center">—</td><td align="center">—</td><td align="center">—</td></tr>
    <tr><td align="left">3</td><td align="center">1,593.41</td><td align="center">80.25</td><td align="center">1.08</td><td align="center">—</td><td align="center">—</td><td align="center">—</td></tr>
    <tr><td align="left">4</td><td align="center">1,295.73</td><td align="center">100.25</td><td align="center">23.55</td><td align="center">1.03</td><td align="center">—</td><td align="center">—</td></tr>
    <tr><td align="left">5</td><td align="center">1,241.16</td><td align="center">93.34</td><td align="center">19.95</td><td align="center">2.26</td><td align="center">1.02</td><td align="center">—</td></tr>
    <tr><td align="left">6</td><td align="center">1,826.33</td><td align="center">109.37</td><td align="center">26.38</td><td align="center">5.23</td><td align="center">1.17</td><td align="center">1.02</td></tr>
  </tbody>
</table>
</div>

</details>

### Robustness across evaluation settings

On **1,000 randomly sampled questions**, the relative ranking of NaiveRAG, GraphRAG, LightRAG, and MC-RAG remained the same across five generators. Each method used fixed retrieved evidence and prompts across generators.

Increasing the retrieval budget from **k = 5** to **k = 10** improved Hit@1 by **0.2–0.7 percentage points** for the conventional baselines. The comparison excludes MC-RAG because it retrieves subgraphs by structural matching.

## Construction and generation code

The construction pipeline has three stages.

1. **Structure extraction.** Extract Bridge-Star, single-edge, path, one-hop star, two-hop star, and cycle patterns from each source graph. A Bridge-Star subgraph contains two non-adjacent, high-degree core nodes of the same type, their one-hop neighborhoods, and at least one shared neighbor.
2. **Constraint set construction.** Hide the target and express selected nodes and relations as explicit conditions. In a Bridge-Star question, shared conditions make the other core a plausible answer. Target-specific conditions distinguish the gold answer.
3. **Natural-language question generation.** The paper uses GPT 5.6-sol with fixed prompt templates to express the conditions in a fluent question without revealing the answer.

<p align="center">
  <a href="docs/assets/bridge_star_example.png"><img src="docs/assets/bridge_star_example.png" alt="Illustrative Bridge-Star graph with shared and core-specific neighbors" width="365"></a>
  <br><em>In Figure 1, Magnesium and Zinc share Bone Formation and Thyroid Health. Hormone Metabolism and Bone distinguish Magnesium.</em>
</p>

The [CM](scripts/generation/generate_cm_multi_structure_qa.py), [FB](scripts/generation/generate_fb_multi_structure_qa.py), and [UD](scripts/generation/generate_ud_multi_structure_qa.py) scripts implement the five complementary patterns. They default to `gpt-4o-mini` and accept a `--model` argument. The Bridge-Star template appears below.

### Query construction prompts

These templates illustrate how to select a subgraph and generate a question. For the paper’s Bridge-Star pattern, select exactly two non-adjacent, high-degree cores of the same type in the general extraction template. Supply the gold answer during construction and keep it out of the question. Uniqueness is a construction goal. The [AUR measurements](#constraints-and-answer-uniqueness) quantify how often it holds in the source graph.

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
   Select one factual edge (u, r, v). The answer is one endpoint, and the other endpoint plus the relation is the visible constraint.

2. path_4:
   Select a four-node simple path v1 - v2 - v3 - v4. The answer must be an internal node whose identity can be determined only by combining the ordered path constraints. Preserve edge order.

3. star_1hop:
   Select a center node c and at least two one-hop neighbors. The answer is c. Each neighbor-relation pair must act as an independent constraint on c.

4. star_2hop:
   Select a center node c and at least two two-hop branches c - b_i - l_i. The answer is c. Each branch must contribute a hierarchical constraint through both b_i and l_i.

5. cycle:
   Select a simple cycle with 4 to 6 nodes. Hide one node as the answer. The remaining nodes and edge relations must form a closed relational dependency that determines the missing node.

6. bridge_star:
   Select two or more same-type core candidates that share bridge neighbors, then choose one target core c*. The evidence subgraph must include:
   - target core c*
   - shared bridge neighbors that also connect to competing same-type cores
   - unique neighbors or relations that distinguish c* from the competing cores
   The answer is c*. Shared bridge neighbors create ambiguity; unique neighbors resolve it.

Hard constraints:
1. The extracted subgraph must be connected.
2. The answer node must be unique within the original graph under the visible constraints.
3. Use 2 to 6 explicit semantic constraints whenever possible.
4. Keep the evidence compact: include only nodes and edges needed for answer uniqueness, plus minimal bridge evidence for ambiguity checking.
5. Do not include the answer label in any field intended to be visible to the question-generation model.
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
Your task is not to translate graph triples mechanically. Your task is to rewrite the provided structure-grounded evidence into one fluent human question.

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

## Further resources

- [Dataset card](dataset_card.md) and [schema](docs/schema.md)
- [Overall counts](statistics/overall_statistics.csv) and [structure counts](statistics/structure_statistics.csv)
- [Domain distribution figure](docs/assets/mcqa_domain_distribution.png)
- [Croissant metadata](mcqa-croissant.json)
- [Earlier supplementary experiments](https://github.com/CAU-X-AI-Lab/MCQA-Dataset/blob/5d890f2b0ce2659c3c4bf074a35bf2e3dd7dc2a7/README.md#robustness-efficiency-and-external-evaluation) retain their original method labels and settings, including perturbation, low-frequency domain, latency, indexing, and external benchmark results.

## License and sources

MCQA’s original contributions are licensed under [CC BY 4.0](LICENSE). The licenses of FB15K-237, UltraDomain, and CPubMed-KG continue to apply to the respective source materials.

MCQA is intended for controlled evaluation of factual QA. Its generated questions are unsuitable for modeling real-world queries or making clinical decisions.
