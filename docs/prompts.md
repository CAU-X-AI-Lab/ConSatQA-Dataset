# Query construction prompts

These templates illustrate how to select a subgraph and generate a question. For the paper’s Bridge-Star pattern, select exactly two non-adjacent, high-degree cores of the same type in the general extraction template. Supply the gold answer during construction and keep it out of the question. Uniqueness is a construction goal. The [AUR measurements](../results/table2_constraints.csv) quantify how often it holds in the source graph.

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
