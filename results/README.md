# ConSatQA evaluation and reported results

The five CSV files reproduce the manuscript tables. [Archive statistics](../statistics) are computed separately from the released files. Run `python scripts/analyze_results.py` from the repository root to recompute comparisons from the table values. The script requires only the standard library.

| Table | Scope | File |
|---|---|---|
| 1 | Subset sizes and manuscript averages | [Subsets](table1_subsets.csv) |
| 2 | Question shares, entity counts and answer uniqueness | [Constraints](table2_constraints.csv) |
| 3 | Five answer and explanation metrics for seven systems on three subsets | [Main results](table3_main.csv) |
| 4 | Six RAG methods on 1,000 questions per pattern | [Balanced structures](table4_structure.csv) |
| 5 | Candidate counts and six RAG methods on 100 extra questions per level | [Constraint cardinality](table5_cardinality.csv) |

## Main evaluation

The paper evaluates all 283,289 questions without training on ConSatQA. Within each subset, RAG systems search a common collection of supporting passages. Each system builds its own index. During inference, present the question and allow retrieval. Withhold gold answers, reference subgraphs, structural labels and mappings to supporting passages. A passage can support several questions. Keep question IDs and file paths out of the text indexed for retrieval.

NaiveRAG, RAPTOR, GraphRAG, KAG and LightRAG retrieve their respective top five results. MC-RAG matches query graphs against a graph it constructs from the same passage corpus. GPT 5.6-sol without retrieval provides the LLM-only comparison. The paper reports fixed generation prompts, GPT 5.6-sol, Ubuntu 22.04 and an RTX 4060 GPU.

**Answer quality.** Hit@1 measures top-answer correctness against the designated answer. Precision and recall are reported as percentages. F1 is reported on a 0–1 scale. Table 3 preserves the reported F1 values, including rounding. A correct answer alone cannot establish that the explanation addresses every constraint.

**Explanation quality.** Equation 1 defines the Empowerment Score for a question with explicit constraints.

$$
\mathrm{Emp.S} = L + \frac{C_{\mathrm{sat}}}{C_{\mathrm{all}}}, \qquad 0 \le L \le 2.
$$

A standardized LLM prompt scores logical coherence $L$. $C_{\mathrm{all}}$ counts the explicit semantic constraints and $C_{\mathrm{sat}}$ counts those correctly addressed in the explanation. Every requested condition counts, including a condition redundant for identifying the answer. With coherence 1.5 and three of four conditions correctly addressed, the score is 2.25 out of 3. On 1,000 sampled questions the paper reports Spearman’s ρ = 0.91 against human ratings (*p* < 10⁻⁶).

### Results by subset

#### ConSatQA-FB

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 19.1% | 17.8% | 19.2% | 0.18 | 0.41 |
| NaiveRAG | 14.8% | 14.5% | 15.1% | 0.15 | 0.78 |
| RAPTOR | 41.1% | 40.6% | 41.1% | 0.41 | 0.13 |
| GraphRAG | 31.8% | 31.7% | 31.8% | 0.32 | 1.43 |
| KAG | 40.8% | 40.7% | 40.8% | 0.41 | 1.13 |
| LightRAG | 20.3% | 20.0% | 20.4% | 0.20 | 0.93 |
| MC-RAG | 82.5% | 82.5% | 82.5% | 0.82 | 1.86 |

#### ConSatQA-CM

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 6.5% | 15.3% | 6.5% | 0.09 | 0.19 |
| NaiveRAG | 14.2% | 8.2% | 17.2% | 0.11 | 0.56 |
| RAPTOR | 9.5% | 8.7% | 9.5% | 0.09 | 0.10 |
| GraphRAG | 20.2% | 12.7% | 22.3% | 0.16 | 1.01 |
| KAG | 30.2% | 30.7% | 30.3% | 0.30 | 1.51 |
| LightRAG | 14.1% | 8.3% | 17.0% | 0.11 | 0.73 |
| MC-RAG | 61.1% | 60.5% | 61.2% | 0.61 | 1.64 |

#### ConSatQA-UD

| Method | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 10.0% | 8.4% | 11.1% | 0.10 | 0.28 |
| NaiveRAG | 14.4% | 12.2% | 15.7% | 0.14 | 0.68 |
| RAPTOR | 10.7% | 9.7% | 11.4% | 0.10 | 0.12 |
| GraphRAG | 18.8% | 14.1% | 20.0% | 0.17 | 1.20 |
| KAG | 24.8% | 25.1% | 25.0% | 0.25 | 1.30 |
| LightRAG | 17.6% | 14.0% | 18.8% | 0.16 | 0.80 |
| MC-RAG | 61.8% | 65.0% | 67.5% | 0.66 | 1.61 |

On ConSatQA-FB, RAPTOR leads the five conventional baselines on Hit@1. GraphRAG has the highest Emp.S among those five despite trailing both RAPTOR and KAG in answer accuracy. KAG leads those five in both metrics on ConSatQA-CM and ConSatQA-UD. MC-RAG leads all systems in both metrics on all three subsets.

## Structure-balanced evaluation

The full benchmark is dominated by Bridge-Star. Table 4 samples 1,000 questions per pattern, for 6,000 questions in total. Each percentage is Hit@1. The final column is the unweighted mean of the six displayed percentages, rounded to one decimal place.

| Method | Edge | Path | 1-Star | 2-Star | Cycle | Bridge-Star | Macro |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 80.0% | 17.7% | 16.2% | 15.3% | 14.4% | 16.0% | 26.6% |
| RAPTOR | 59.8% | 10.9% | 9.9% | 10.7% | 9.5% | 26.1% | 21.2% |
| GraphRAG | 84.2% | 26.4% | 23.1% | 25.0% | 22.8% | 24.5% | 34.3% |
| KAG | 85.1% | 36.5% | 34.8% | 33.1% | 35.3% | 31.4% | 42.7% |
| LightRAG | 87.3% | 16.9% | 19.1% | 16.0% | 17.4% | 18.3% | 29.2% |
| MC-RAG | 88.5% | 72.3% | 61.9% | 61.7% | 62.0% | 74.9% | 70.2% |

The ordering of LightRAG and KAG reverses between single-edge (87.3% vs. 85.1%) and Bridge-Star questions (18.3% vs. 31.4%). A macro average gives each structure equal weight. It answers a different question from the naturally distributed full evaluation.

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
| MC-RAG | 70% | 67% | 68% | 63% | 63% |
| Conventional mean | 32.2% | 31.0% | 28.4% | 25.2% | 24.0% |

The conventional mean weights the first five RAG methods equally and excludes MC-RAG. It falls **8.2 percentage points** between two and six constraints while the full-match means stay within 1.02–1.08. The trend in the mean need not hold at every step for every method.

For the **same 100 six-constraint questions**, applying two, four and six constraints leaves **109.37**, **5.23** and **1.02** candidates on average. For each question, average the counts over all subsets of the specified size, then average across questions. The 109.37 figure therefore measures partial matches within the six-constraint group. The 1.07 figure measures full matches in the separate two-constraint group.

## Robustness

- **Generator choice.** On 1,000 sampled questions, NaiveRAG, GraphRAG, LightRAG and MC-RAG retained their relative rankings across five generators with each method’s evidence and prompts fixed.
- **Retrieval budget.** Moving from five to ten results improved conventional baselines by 0.2–0.7 percentage points. MC-RAG was excluded because it retrieves matching subgraphs without a fixed top-k budget.

## Reproducibility boundary

The tables give aggregate results. The release does not include run-level predictions, the original scoring prompt and answer-normalization rules, human rating records, the exact balanced-sample IDs or the 500 additional questions. The [coverage audit](../dataset_card.md#coverage-and-limitations) records the missing passages and answers. Exact end-to-end scores cannot be reconstructed from the archives alone. For a new run, record the archive digests, sample IDs, passage selection, matching policy, prompts, retrieval units and budget, generator version and scoring denominator.
