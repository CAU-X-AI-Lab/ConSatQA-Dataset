# ConSatQA dataset card

**ConSatQA** stands for *Constraint Satisfaction in Question Answering*. It evaluates whether a system can identify a single entity that meets several explicit conditions and explain how the evidence supports that choice. The intended use is controlled research evaluation of factual QA and retrieval-augmented generation. There are no official training or development splits.

[Download archives](downloads.md) · [Field definitions](docs/schema.md) · [Evaluation protocol](results/README.md) · [Croissant](consatqa-croissant.json)

## Composition

| Subset | Source | Language | QA records | Mean constraints | Mean entities | Mean evidence triples |
|---|---|---|---:|---:|---:|---:|
| ConSatQA-FB | FB15K-237 | English | 176,972 | 3.4 | 5.4 | 6.2 |
| ConSatQA-UD | UltraDomain via UD-KG | English | 12,446 | 3.8 | 4.7 | 7.1 |
| ConSatQA-CM | CPubMed-KG | Chinese | 93,871 | 4.1 | 6.1 | 9.6 |
| **Total** | | | **283,289** | **3.5** | **5.6** | **7.4** |

Each row in a normalized `queries.csv` counts as one QA record. Multiple records can share a question or an evidence graph. Each record has a structural label and a GraphML reference. To check an explanation, identify the explicit constraints in the question and locate the facts that support each one in the reference graph.

**Interpreting the averages.** [Table 1](results/table1_subsets.csv) reports 3.5 constraints overall. Weighting its displayed subset means by record count gives about 3.65, while the shares in [Table 2](results/table2_constraints.csv) imply 3.45. The public CSVs do not contain the per-record counts needed to reconcile these figures. GraphML edge counts include contextual relations.

There are 189,418 English and 93,871 Chinese QA records. General knowledge and medicine each represent one domain, while ConSatQA-UD spans 18 more. The smallest UD domain has 129 questions and the largest has 1,957. See [all 20 counts](statistics/domain_statistics.csv).

<p align="center"><img src="docs/assets/domain_distribution.png" width="680" alt="Question counts for the three ConSatQA subsets and all 18 UltraDomain domains"></p>

## Structure and constraint distribution

The [construction pipeline](docs/construction.md) extracts six graph patterns, selects constraints around a hidden target and verbalizes the question. The most frequent pattern, Bridge-Star, gives an alternative candidate some of the same attributes as the target.

| Pattern | Folder | ConSatQA-FB | ConSatQA-CM | ConSatQA-UD | Total |
|---|---|---:|---:|---:|---:|
| Bridge-Star | `bridge_star` | 172,000 | 90,000 | 8,304 | 270,304 |
| Single edge | `single_edge` | 972 | 1,000 | 1,000 | 2,972 |
| Path | `path_4` | 1,000 | 1,000 | 1,000 | 3,000 |
| One-hop star | `star_1hop` | 1,000 | 1,000 | 1,000 | 3,000 |
| Two-hop star | `star_2hop` | 1,000 | 94 | 1,000 | 2,094 |
| Cycle | `cycle` | 1,000 | 777 | 142 | 1,919 |

<p align="center"><img src="docs/assets/structure_examples.png" width="750" alt="Six graph patterns with target, context and bridge nodes"></p>

The answer uniqueness ratio (AUR) is the fraction of questions for which exactly one entity in the underlying source graph satisfies **all** explicit constraints. Computing it requires the underlying candidate sets. Counting distinct strings in the answer column measures something else.

| Explicit constraints | Share of questions | Mean entities | AUR |
|---:|---:|---:|---:|
| 2 | 28.1% | 4.1 | 96.3% |
| 3 | 26.9% | 5.2 | 97.5% |
| 4 | 23.7% | 6.4 | 97.9% |
| 5 | 14.5% | 7.3 | 98.8% |
| 6 | 6.8% | 8.1 | 99.7% |

[Table 2](results/table2_constraints.csv) reports aggregate shares. There are no per-row constraint-count labels in the CSVs. Graph pattern, graph size and semantic constraint count are distinct attributes. For example, a [single-edge question](samples/ConSatQA-FB/single_edge/sample_queries.csv) can specify both an answer type and a relation. The aggregate distribution alone cannot establish how those elements were counted for an individual question.

## Human validation

Three expert annotators assessed 2,000 randomly sampled questions. **Answerability** asks whether the supplied evidence supports an answer. **Constraint correctness** requires at least one supporting evidence triple for every explicit constraint. Each criterion had a 98.2% question-level pass rate. Mean fluency was 4.65/5, ambiguity 1.8% and Fleiss’ κ 0.81.

The audit identified alternative valid answers for 3 of 2,000 questions. Removing individual constraints preserved the same unique answer in 4.7% of audited questions. An explanation should still address every condition. The paper reports voluntary participation with informed consent and no collection of personal or sensitive information from the annotators.

## Coverage and limitations

| Subset | Rows | GraphML files | TXT files | Rows with TXT | Nonempty answer fields |
|---|---:|---:|---:|---:|---:|
| ConSatQA-FB | 176,972 | 90,972 | 90,972 | 176,972 | 176,972 |
| ConSatQA-CM | 93,871 | 33,871 | 30,000 | 90,000 | 93,869 |
| ConSatQA-UD | 12,446 | 13,322 | 13,322 | 12,446 | 12,446 |
| **Total** | **283,289** | **138,165** | **134,294** | **279,418** | **283,287** |

- All normalized rows link to existing GraphML files. Several questions may reference the same graph. ConSatQA-UD also includes 876 graph files outside the normalized question references. File coverage alone does not establish semantic correctness.
- The five complementary ConSatQA-CM patterns have 3,871 GraphML references without matching TXT passages. Their `evidence_text` fields are empty. The archives alone cannot reconstruct the full passage corpus used in the manuscript.
- Two ConSatQA-CM Bridge-Star rows, `CM_bridge_star_027694` and `CM_bridge_star_087649`, have empty source answers. They retain their IDs and count toward the release size. For reference-based scoring, report how you handle them and the resulting denominator. Do not count empty predictions as correct answers.
- The source graph, language and domain vary together across subsets. Bridge-Star contributes 95.42% of rows. Report subset scores and structure-balanced results separately. Generated questions may contain ambiguity or redundant conditions and may differ from naturally occurring queries.

[Overall file counts](statistics/overall_statistics.csv) · [Counts for all 18 partitions](statistics/structure_statistics.csv) · [Verification script](scripts/verify_release.py)

## Responsible use

ConSatQA is unsuitable for clinical decisions. Its original contributions are available under [CC BY 4.0](LICENSE). The terms for FB15K-237, CPubMed-KG and UltraDomain continue to govern their respective content. See the [citation](README.md#construction-and-citation).
