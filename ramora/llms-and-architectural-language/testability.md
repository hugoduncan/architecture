# Testability

The conjecture is testable if it predicts different LLM performance under different levels of architectural language definition.

Let a task set contain comparable architecture tasks presented under three conditions:

- Unstructured condition: ordinary natural language project description.
- Defined-language condition: explicit architectural vocabulary, abstraction levels, and view meanings.
- Constrained-language condition: defined vocabulary plus required mappings among context, decisions, embodiment, and qualities.

The conjecture predicts:

- Outputs improve from unstructured to defined-language conditions.
- Outputs improve further when cross-level mappings and decision constraints are required.
- Improvements are larger for architecture tasks than for local code or test-writing tasks.
- The most reduced errors are level collapse, term drift, false decomposition, and non-operational decisions.

Candidate measures:

- Term consistency: the same term preserves the same meaning within and across views.
- Level separation: conceptual, logical, implementation, deployment, and operational claims are not conflated.
- Mapping completeness: claims at one level are connected to claims at adjacent levels.
- Decision quality: decisions include rationale, assumptions, scope, commitment, and affected qualities.
- Embodiment traceability: proposed structure can be traced to code, configuration, runtime topology, interfaces, or operational facts.
- Tradeoff explicitness: claimed quality improvements identify costs or qualities placed at risk.
- Expert agreement: independent reviewers converge on whether the architecture is coherent and actionable.

Possible experiment:

1. Select several real or realistic project briefs.
2. For each brief, create equivalent task prompts in the three conditions.
3. Ask multiple LLMs to produce architecture descriptions, decisions, or change plans.
4. Blind-review the outputs against a rubric based on the candidate measures.
5. Compare architecture scores with code-generation and test-generation scores under the same prompt conditions.

Evidence supporting the conjecture would show that explicit architectural language and cross-level constraints improve architectural outputs more than they improve local code or test outputs.

Evidence against the conjecture would include:

- No performance difference between unstructured and constrained architectural prompts.
- Similar gains across architecture, code, and test tasks.
- Architectural errors dominated by missing domain facts rather than language ambiguity or abstraction-level confusion.
- High-quality architectural outputs without explicit vocabulary, view separation, or mapping constraints.
