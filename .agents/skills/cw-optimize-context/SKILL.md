---
name: cw-optimize-context
description: Propose and test context improvements in Context Workbench while preserving approved business meaning. Use after a benchmark failure or suspected instruction, source, mapping, or retrieval gap.
---

# Optimize context with evidence

Status: procedure scaffold; not a runtime-validated integration.

Read [the shared operating contract](../README.md#shared-operating-contract) before proceeding. Require a checkout at a known revision; resolve the paths below from its root.

## Procedure

1. Start from a reproducible cw-evaluate-genie finding. Record approved meaning, baseline, data cut, context/configuration revision, and exact failure evidence.
2. Form competing explanations: missing definition, ambiguous instruction, wrong source/binding, retrieval failure, upstream data problem, or behavior not explained by exposed evidence. Choose a check that distinguishes them.
3. Inspect supporting evidence through direct APIs, SQL, and authored context. Do not infer the hidden harness's reasoning from its answer.
4. Propose the smallest supported change to instructions, examples, metadata, or mappings. If it changes business meaning or the executable KPI, route it through cw-review-meaning first.
5. Separate tuning cases from held-out paraphrases and edge cases. Keep expectations fixed; never insert held-out answers into instructions or rewrite the key to improve a score.
6. Test the candidate only on an authorized target using cw-deploy-context and rerun evaluation under comparable conditions. If no safe target or live access is available, return a proposal and mark the experiment not run.
7. Compare improvements, regressions, and confounders; recommend acceptance, revision, or rejection with evidence. Preserve the baseline and candidate revision; do not auto-promote a higher aggregate score.

## Existing entry points

Read README.md; domains/marketing/genie_agents/adora.json; domains/marketing/benchmarks/answer-key.md.

## Implementation gaps

Candidate patch automation, held-out suite management, and optimization-run persistence remain implementation gaps.

## Acceptance example (not executed)

Given an improvement on one question that causes a held-out period/grain regression, report both outcomes and recommend revision. Do not change the business definition or promote solely on aggregate accuracy.
