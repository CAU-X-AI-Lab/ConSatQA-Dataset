# Constructing ConSatQA

## From source graphs to questions

1. **Extract structures.** ConSatQA-FB uses FB15K-237 and ConSatQA-CM uses CPubMed-KG. For ConSatQA-UD, the paper describes using an LLM to extract entity–relation triples from UltraDomain texts to form UD-KG. The same six [graph patterns](../dataset_card.md#structure-and-constraint-distribution) are used across the three sources.
2. **Form the constraint set.** Hide the target entity and choose conditions from the selected nodes and relations. Aim for a single satisfying entity in the source graph. For Bridge-Star, choose two non-adjacent, high-degree nodes of the same type with at least one shared neighbor. Shared conditions keep both candidates plausible. Other conditions distinguish the target.
3. **Generate a question.** The manuscript reports GPT 5.6-sol with fixed templates. The question should express every selected condition, omit the target name and avoid unsupported facts. The [illustrative templates](prompts.md) cover structure selection, natural-language generation and the Bridge-Star case.

### Four conditions for one answer

The paper asks for **one food** that meets four conditions. The third condition includes the purpose of the calcium. All four must hold for the same food.

| Condition | What the explanation must establish |
|---|---|
| 1. Protein | The food is rich in protein. |
| 2. Vitamin D | The food contains vitamin D. |
| 3. Calcium for bone health | The food provides calcium that supports bone health. |
| 4. Weight management | The food helps with weight management. |

An explanation that covers only protein and vitamin D satisfies two of the four requirements. Its constraint coverage is 2/4, even if the answer itself is correct.

## Available tools

The scripts cover the five complementary structures. The Bridge-Star procedure is documented through examples and prompts. The repository does not contain a complete Bridge-Star extractor, an end-to-end UltraDomain graph builder or the original model runs.

| Script | Input relative to the repository root |
|---|---|
| [ConSatQA-FB](../scripts/generation/generate_fb_multi_structure_qa.py) | `resources/ConSatQA-FB/nodes.csv` and `edges_rewritten.csv` in the same folder |
| [ConSatQA-CM](../scripts/generation/generate_cm_multi_structure_qa.py) | `resources/ConSatQA-CM/structured_triples.csv` |
| [ConSatQA-UD](../scripts/generation/generate_ud_multi_structure_qa.py) | `resources/ConSatQA-UD/graphs/<domain>/graph_chunk_entity_relation.graphml` |
| [Additional FB diversity pass](../scripts/generation/regenerate_fb_single_cycle_diverse_qa.py) | The same FB files, for single edges and cycles |

The [resource ZIP](../downloads.md) includes CM and FB CSVs and 18 UD text files. To run the UD script, provide domain graphs separately using the path above or `--input-root`. The resource ZIP is for construction. The main RAG experiments use the shared passage corpus described in the [protocol](../results/README.md).

## Running the scripts

Only data generation needs external packages and model access. In a dedicated Python environment, install the dependencies and inspect the options first.

```sh
python -m pip install -r scripts/generation/requirements.txt
python scripts/generation/generate_fb_multi_structure_qa.py --help
python scripts/generation/generate_cm_multi_structure_qa.py --help
python scripts/generation/generate_ud_multi_structure_qa.py --help
python scripts/generation/regenerate_fb_single_cycle_diverse_qa.py --help
```

Supply `OPENAI_API_KEY` through your environment. The client uses its standard endpoint unless you set `OPENAI_BASE_URL` or pass `--base-url`. Check the destination and the data you are permitted to send before running generation. Model calls can incur charges. For the generator specified in the paper, pass `--model gpt-5.6-sol` and record the model identifier used in your run. The helper scripts default to `gpt-4o-mini` when no model is specified.

Generated files go under `generated/`. Use fresh `--output-root`, `--checkpoint-file` and `--error-log-file` paths for separate experiments. Keep credentials and generated files out of version control. The [release verifier](../scripts/verify_release.py) and [results analysis](../scripts/analyze_results.py) run offline using only the Python standard library.
