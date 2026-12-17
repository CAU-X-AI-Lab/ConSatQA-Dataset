# Supplementary experiments

[Partial constraint matches](#partial-constraint-matches) · [Generator sensitivity](#generator-sensitivity) · [Retrieval budget](#retrieval-budget) · [Graph perturbations](#graph-perturbations) · [Low-frequency domains](#low-frequency-domains) · [Online latency](#online-latency) · [Offline indexing](#offline-indexing) · [Natural Questions](#natural-questions)

The first table expands the candidate-count analysis in [Table 5](../table5_cardinality.csv). The other seven tables document runs with settings specific to each experiment, reported separately from the [main evaluation](../README.md). The results labeled **SgM-RAG** apply only to these runs. Compare them within each table. They do not provide additional measurements for **SG-RAG** in Tables 3–5 or enter the main averages.

Each CSV contains the original measurements. Hit@1 is expressed in percent, latency in seconds and indexing time in hours. The retrieval-budget change is computed from the two displayed columns. Empty candidate cells denote inapplicable combinations.

## Partial constraint matches

For each of the five groups of 100 additional CPubMed-KG questions, count same-type entities in the complete graph. For each question, average across all subsets of the indicated size, then average across the group. The diagonal reproduces the full-match row of Table 5. A dash marks a subset size larger than the question’s constraint count.

| Total constraints | Apply 1 | Apply 2 | Apply 3 | Apply 4 | Apply 5 | Apply 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1,760.55 | 1.07 | — | — | — | — |
| 3 | 1,593.41 | 80.25 | 1.08 | — | — | — |
| 4 | 1,295.73 | 100.25 | 23.55 | 1.03 | — | — |
| 5 | 1,241.16 | 93.34 | 19.95 | 2.26 | 1.02 | — |
| 6 | 1,826.33 | 109.37 | 26.38 | 5.23 | 1.17 | 1.02 |

For the same six-constraint questions, two conditions leave 109.37 candidates on average, four leave 5.23 and all six leave 1.02. The 1.07 in the first row comes from a different group of questions. [Source CSV](partial_candidates.csv)

## Generator sensitivity

Hit@1 on 1,000 sampled questions. Each method kept its own retrieved evidence and prompt fixed while the generator changed.

| Method | GPT-5.1 | GPT-4o-mini | GLM-4-Flash | Gemini-2.5 | Qwen-3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 15.0% | 15.5% | 14.5% | 15.1% | 14.5% |
| GraphRAG | 35.6% | 36.3% | 33.2% | 34.7% | 33.8% |
| LightRAG | 25.2% | 26.8% | 25.7% | 24.5% | 25.0% |
| SgM-RAG | 77.1% | 76.2% | 75.9% | 76.6% | 75.3% |

The four methods keep the same rank across all five generators. GraphRAG ranges from 33.2% to 36.3% on this sample. [Source CSV](generators.csv)

## Retrieval budget

Hit@1 on the same 1,000 questions using GPT-5.1. Each method retrieves its own top *k* results. The last column gives the change from *k* = 5 to *k* = 10 in percentage points.

| Method | k=1 | k=3 | k=5 | k=10 | Δ (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 10.2% | 13.2% | 15.0% | 15.4% | +0.4 |
| RAPTOR | 10.1% | 10.5% | 10.5% | 10.7% | +0.2 |
| GraphRAG | 31.6% | 34.9% | 35.6% | 35.8% | +0.2 |
| KAG | 30.1% | 32.1% | 33.4% | 34.1% | +0.7 |
| LightRAG | 24.9% | 25.3% | 25.2% | 25.7% | +0.5 |

All five methods gain 0.2–0.7 percentage points from the larger budget. KAG has the largest gain. A fixed top-k comparison excludes the subgraph-matching method. [Source CSV](retrieval_budget.csv)

## Graph perturbations

Hit@1 on 1,000 questions under three levels of graph edit distance (GED). These columns measure the extent of graph edits. The constraint counts in Table 5 measure a different property.

| Method | GED 1 | GED 2 | GED 3 |
| --- | ---: | ---: | ---: |
| GraphRAG | 25.9% | 23.6% | 23.2% |
| LightRAG | 15.2% | 14.0% | 13.3% |
| SubgraphRAG | 33.1% | 31.9% | 31.6% |
| HyperGraphRAG | 29.1% | 27.5% | 26.3% |
| SgM-RAG | 80.0% | 79.2% | 43.3% |

SgM-RAG changes from 80.0% to 79.2% between GED 1 and 2, then falls to 43.3% at GED 3. SubgraphRAG changes from 33.1% to 31.6% across the three levels. [Source CSV](graph_perturbations.csv)

## Low-frequency domains

Hit@1 for the five smallest domains in ConSatQA-UD. Parentheses give question counts. The column “Law” maps to the release label `legal`.

| Method | Cooking (129) | Biology (161) | Art (223) | Music (285) | Law (307) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 14.4% | 15.1% | 14.8% | 14.3% | 15.1% |
| RAPTOR | 12.5% | 12.2% | 10.8% | 13.1% | 11.6% |
| GraphRAG | 20.0% | 19.2% | 19.1% | 18.8% | 17.9% |
| KAG | 26.9% | 26.0% | 29.4% | 29.8% | 27.5% |
| LightRAG | 21.8% | 18.4% | 24.3% | 19.3% | 21.6% |
| SgM-RAG | 63.1% | 64.9% | 64.0% | 62.7% | 64.5% |

The five columns cover 1,105 questions. KAG leads the five general-purpose baselines in each domain, with Hit@1 between 26.0% and 29.8%. [Source CSV](low_frequency_domains.csv)

## Online latency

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
| SgM-RAG | 10.31 | 11.00 | 10.99 |

RAPTOR has the lowest latency at each level, ranging from 4.18 to 4.52 seconds. The recorded SgM-RAG times span 10.31–11.00 seconds. [Source CSV](online_latency.csv)

## Offline indexing

One-time indexing cost in hours by source. FB and CM refer to the sources for ConSatQA-FB and ConSatQA-CM. UltraDomain supplies the texts for ConSatQA-UD.

| Source | GraphRAG | LightRAG | SgM-RAG |
| --- | ---: | ---: | ---: |
| FB | 10 | 13 | 14 |
| UltraDomain | 21 | 23 | 28 |
| CM | 8 | 10 | 11 |

Compared with LightRAG, SgM-RAG takes one additional hour on FB, five on UltraDomain and one on CM. These costs are separate from per-question latency. [Source CSV](offline_indexing.csv)

## Natural Questions

This external evaluation uses the Natural Questions dataset and its own protocol. Compare methods within this table. Its scores do not enter the ConSatQA averages.

| Method | Hit@1 |
| --- | ---: |
| NaiveRAG | 79.51% |
| GraphRAG | 85.92% |
| LightRAG | 88.41% |
| SgM-RAG | 89.33% |

The gap between SgM-RAG and LightRAG is 0.92 percentage points on this external benchmark. [Source CSV](natural_questions.csv)

## Scope of the measurements

The diagonal of the partial-match matrix reproduces Table 5. For six-constraint questions, the paper reports the values for two, four and six applied conditions. The additional experiments retain their recorded method labels and precision. The CSVs contain aggregate measurements. Individual predictions and timings are unavailable.

[Current evaluation protocol](../README.md) · [Dataset card](../../dataset_card.md) · [Project home](../../README.md)
