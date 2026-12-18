# ConSatQA evaluation and reported results

The five numbered CSVs report the paper’s tables. Table 1 lists the [reported means](../dataset_card.md#composition). [Supplementary tables](supplementary/README.md) cover partial matches, generator and budget sensitivity, graph perturbations, low-frequency domains, timing and Natural Questions. [Archive statistics](../statistics) are computed separately from the released files. Run `python scripts/analyze_results.py` from the repository root to recompute comparisons from the table values. It checks all 21 F1 scores against subset-level precision and recall and uses only the Python standard library.

| Table | Scope | File |
|---|---|---|
| 1 | Subset sizes and manuscript averages | [Subsets](table1_subsets.csv) |
| 2 | Question shares, entity counts and answer uniqueness | [Constraints](table2_constraints.csv) |
| 3 | Five answer and explanation metrics for seven systems on three subsets | [Main results](table3_main.csv) |
| 4 | Six RAG methods on 1,000 questions per pattern | [Balanced structures](table4_structure.csv) |
| 5 | Candidate counts and six RAG methods on 100 extra questions per level | [Constraint cardinality](table5_cardinality.csv) |

## Main evaluation

The paper evaluates all 283,289 QA records without training on ConSatQA. Within each subset, RAG systems search a common collection of supporting passages. Each system builds its own index. During inference, present the question and allow retrieval. Withhold gold answers, reference subgraphs, structural labels and mappings to supporting passages. A passage can support several questions. Keep question IDs and file paths out of the text indexed for retrieval.

The evaluation distinguishes three groups of systems.

| Role | System | Information used for generation |
|---|---|---|
| LLM-only baseline | GPT 5.6-sol | Parametric knowledge without retrieval |
| Five general-purpose RAG baselines | NaiveRAG, RAPTOR, GraphRAG, KAG, LightRAG | Each retrieves its top five results in its own retrieval units |
| Constraint-aware reference system | SG-RAG | Represents the constraints as a query graph and retrieves matching subgraphs from a graph built on the shared passages |

SG-RAG is a task-specific reference for studying explicit constraint modeling. The five-baseline averages include only the general-purpose RAG systems. The main evaluation uses GPT 5.6-sol with fixed generation prompts on Ubuntu 22.04 with an RTX 4060 GPU.

**Answer quality.** Hit@1 checks whether the top answer matches the reference. It serves as an answer-level proxy for joint satisfaction. For each method and subset, convert precision and recall from percentages to proportions and compute $F_1 = 2PR/(P+R)$. Table 3 reports F1 to two decimals. For example, GraphRAG and LightRAG on ConSatQA-UD give approximately 0.1691 and 0.1745 from the displayed inputs. Both round to 0.17.

**Explanation quality.** Identify the question’s explicit constraints and locate supporting triples in the reference graph. Use these facts to check retrieved passages and generated explanations after inference. Equation 1 defines the Empowerment Score for a question with explicit constraints.

$$
\mathrm{Emp.S} = L + \frac{C_{\mathrm{sat}}}{C_{\mathrm{all}}}, \qquad 0 \le L \le 2.
$$

A standardized LLM prompt scores logical coherence $L$. $C_{\mathrm{all}}$ counts the explicit semantic constraints and $C_{\mathrm{sat}}$ counts those correctly addressed in the explanation. Every requested condition counts, including a condition redundant for identifying the answer. In Figure 1, two responses that rank Magnesium first both receive Hit@1 = 1. One explains only the two conditions shared with Zinc, while the other explains all four. At equal coherence, the difference in Emp.S is 4/4 − 2/4 = 0.5. Emp.S ranges from 0 to 3. On 1,000 sampled questions the paper reports Spearman’s ρ = 0.91 against human ratings (*p* < 10⁻⁶).

### Results by subset

#### ConSatQA-FB

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 18.9% | 20.8% | 20.2% | 0.20 | 0.44 |
| NaiveRAG | 16.7% | 15.5% | 17.1% | 0.16 | 0.83 |
| RAPTOR | 43.6% | 42.6% | 44.1% | 0.43 | 0.15 |
| GraphRAG | 33.1% | 30.7% | 33.6% | 0.32 | 1.44 |
| KAG | 41.0% | 40.9% | 41.7% | 0.41 | 1.13 |
| LightRAG | 21.3% | 22.0% | 22.1% | 0.22 | 0.96 |
| SG-RAG | 83.5% | 83.6% | 83.6% | 0.84 | 1.89 |

#### ConSatQA-CM

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 7.1% | 17.2% | 7.1% | 0.10 | 0.20 |
| NaiveRAG | 15.2% | 9.3% | 18.4% | 0.12 | 0.59 |
| RAPTOR | 10.0% | 9.5% | 11.6% | 0.10 | 0.11 |
| GraphRAG | 21.4% | 14.7% | 22.7% | 0.18 | 1.11 |
| KAG | 30.3% | 30.4% | 30.9% | 0.31 | 1.51 |
| LightRAG | 15.3% | 9.4% | 17.2% | 0.12 | 0.76 |
| SG-RAG | 62.7% | 62.3% | 62.9% | 0.63 | 1.65 |

#### ConSatQA-UD

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 11.1% | 9.4% | 12.3% | 0.11 | 0.29 |
| NaiveRAG | 16.4% | 14.3% | 17.5% | 0.16 | 0.70 |
| RAPTOR | 11.7% | 10.7% | 12.3% | 0.11 | 0.14 |
| GraphRAG | 18.9% | 14.6% | 20.1% | 0.17 | 1.21 |
| KAG | 25.8% | 26.1% | 26.7% | 0.26 | 1.31 |
| LightRAG | 18.5% | 16.2% | 18.9% | 0.17 | 0.82 |
| SG-RAG | 62.4% | 66.1% | 66.2% | 0.66 | 1.63 |

SG-RAG has the highest Hit@1 and Emp.S across all three subsets. Among the five general-purpose systems, RAPTOR leads on FB Hit@1 and KAG leads on CM and UD Hit@1.

On **ConSatQA-UD**, GraphRAG and LightRAG have similar Hit@1 scores (18.9% vs. 18.5%) and the same rounded F1 (0.17). Their explanation scores differ (1.21 vs. 0.82). On **ConSatQA-FB**, RAPTOR ranks above KAG on Hit@1 (43.6% vs. 41.0%) but below it on Emp.S (0.15 vs. 1.13). Ranking systems by answer accuracy alone can obscure differences in explanation quality.

## Structure-balanced evaluation

The full benchmark is dominated by Bridge-Star. Table 4 samples 1,000 questions per pattern, for 6,000 questions in total. Each percentage is Hit@1. The final column is the unweighted mean of the six displayed percentages, rounded to one decimal place.

| Method | Edge | Path | 1-Star | 2-Star | Cycle | Bridge-Star | Macro |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 80.0% | 17.7% | 16.2% | 15.3% | 14.4% | 16.0% | 26.6% |
| RAPTOR | 59.8% | 10.9% | 9.9% | 10.7% | 9.5% | 26.1% | 21.2% |
| GraphRAG | 84.2% | 26.4% | 23.1% | 25.0% | 22.8% | 24.5% | 34.3% |
| KAG | 85.1% | 36.5% | 34.8% | 33.1% | 35.3% | 31.4% | 42.7% |
| LightRAG | 87.3% | 16.9% | 19.1% | 16.0% | 17.4% | 18.3% | 29.2% |
| SG-RAG | 88.5% | 72.3% | 61.9% | 61.7% | 62.0% | 74.9% | 70.2% |

The ordering of LightRAG and KAG reverses between single-edge (87.3% vs. 85.1%) and Bridge-Star questions (18.3% vs. 31.4%). SG-RAG and KAG reach 70.2% and 42.7% macro Hit@1 when the six patterns carry equal weight. The Hit@1 gap between SG-RAG and KAG widens from **3.4 percentage points** on single edges (88.5% vs. 85.1%) to **43.5 points** on Bridge-Star (74.9% vs. 31.4%). The gap ranges from 26.7 to 35.8 points across the other four patterns.

## Constraint cardinality

Table 5 uses **500 additional** Bridge-Star questions drawn from CPubMed-KG. These are separate from the 283,289 main rows. Each group has 100 questions with one target-specific condition and one to five shared conditions. A candidate is a same-type entity satisfying all applied constraints in the complete source graph.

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

Mean Hit@1 across NaiveRAG, RAPTOR, GraphRAG, KAG and LightRAG falls from 32.2% (2C) to 24.0% (6C), a drop of **8.2 percentage points**. Mean full-match counts range from 1.02 to 1.08. SG-RAG leads at every level and drops **7.0 points**, from 70% to 63%.

### Candidate counts for every subset size

For each of the five groups of 100 additional CPubMed-KG questions, count same-type entities in the complete graph. For each question, average across all subsets of the indicated size, then average across the group. These counts include entities satisfying all constraints. The diagonal reproduces the full-match row of Table 5. A dash marks a subset size larger than the question’s constraint count.

| Total constraints | Apply 1 | Apply 2 | Apply 3 | Apply 4 | Apply 5 | Apply 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1,760.55 | 1.07 | — | — | — | — |
| 3 | 1,593.41 | 80.25 | 1.08 | — | — | — |
| 4 | 1,295.73 | 100.25 | 23.55 | 1.03 | — | — |
| 5 | 1,241.16 | 93.34 | 19.95 | 2.26 | 1.02 | — |
| 6 | 1,826.33 | 109.37 | 26.38 | 5.23 | 1.17 | 1.02 |

For the same six-constraint questions, two conditions leave 109.37 candidates on average, four leave 5.23 and all six leave 1.02. The 1.07 in the first row comes from a different group of questions. [Source CSV](supplementary/partial_candidates.csv)

## Robustness

The generator and budget checks use 1,000 sampled questions. The budget comparison fixes the generator at GPT-5.1. The main evaluation in Table 3 uses GPT 5.6-sol.

- **Generator choice.** On 1,000 sampled questions, NaiveRAG, GraphRAG, LightRAG and SG-RAG retained their relative rankings across five generators with each method’s evidence and prompts fixed.
- **Retrieval budget.** Moving from five to ten results improved general-purpose baselines by 0.2–0.7 percentage points. SG-RAG was excluded because it retrieves matching subgraphs without a fixed top-k budget.

## Supplementary experiments

Compare systems within each supplementary table. Supplementary scores are excluded from the averages in Tables 3–5.

[Open all eight tables and their CSV files](supplementary/README.md)

<details>
<summary>Generator sensitivity · Hit@1 across five generators</summary>

Hit@1 on 1,000 sampled questions. Each method kept its own retrieved evidence and prompt fixed while the generator changed.

| Method | GPT-5.1 | GPT-4o-mini | GLM-4-Flash | Gemini-2.5 | Qwen-3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 15.0% | 15.5% | 14.5% | 15.1% | 14.5% |
| GraphRAG | 35.6% | 36.3% | 33.2% | 34.7% | 33.8% |
| LightRAG | 25.2% | 26.8% | 25.7% | 24.5% | 25.0% |
| SG-RAG | 77.1% | 76.2% | 75.9% | 76.6% | 75.3% |

The four methods keep the same rank across all five generators. GraphRAG ranges from 33.2% to 36.3% on this sample. [Source CSV](supplementary/generators.csv)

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

All five methods gain 0.2–0.7 percentage points from the larger budget. KAG has the largest gain. A fixed top-k comparison excludes the subgraph-matching method. [Source CSV](supplementary/retrieval_budget.csv)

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

SG-RAG changes from 80.0% to 79.2% between GED 1 and 2, then falls to 43.3% at GED 3. SubgraphRAG changes from 33.1% to 31.6% across the three levels. [Source CSV](supplementary/graph_perturbations.csv)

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

The five columns cover 1,105 questions. KAG leads the five general-purpose baselines in each domain, with Hit@1 between 26.0% and 29.8%. [Source CSV](supplementary/low_frequency_domains.csv)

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

RAPTOR has the lowest latency at each level, ranging from 4.18 to 4.52 seconds. The recorded SG-RAG times span 10.31–11.00 seconds. [Source CSV](supplementary/online_latency.csv)

</details>

<details>
<summary>Offline indexing · Indexing hours by source</summary>

One-time indexing cost in hours by source. FB and CM refer to the sources for ConSatQA-FB and ConSatQA-CM. UltraDomain supplies the texts for ConSatQA-UD.

| Source | GraphRAG | LightRAG | SG-RAG |
| --- | ---: | ---: | ---: |
| FB | 10 | 13 | 14 |
| UltraDomain | 21 | 23 | 28 |
| CM | 8 | 10 | 11 |

Compared with LightRAG, SG-RAG takes one additional hour on FB, five on UltraDomain and one on CM. These costs are separate from per-question latency. [Source CSV](supplementary/offline_indexing.csv)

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

The gap between SG-RAG and LightRAG is 0.92 percentage points on this external benchmark. [Source CSV](supplementary/natural_questions.csv)

</details>

## Reproducibility boundary

The tables give aggregate results. The release does not include run-level predictions, the original scoring prompt and answer-normalization rules, human rating records, the exact balanced-sample IDs or the 500 additional questions. The [coverage audit](../dataset_card.md#coverage-and-limitations) records the missing passages and answers. Exact end-to-end scores cannot be reconstructed from the archives alone. For a new run, record the archive digests, sample IDs, passage selection, matching policy, prompts, retrieval units and budget, generator version and scoring denominator.
