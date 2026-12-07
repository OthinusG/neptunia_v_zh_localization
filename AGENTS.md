# Neptunia V Localization Guidelines

Read [README.md](README.md), [MEMORY.md](MEMORY.md), the [localization standards](localization_standards.md), and the [project plan](localization_project_plan.md) before editing. Use the frozen Japanese PS3 BLJM60492 baseline.

## Batch delivery

1. Pick a batch from [analysis/batches.tsv](analysis/batches.tsv) that has no accepted entry in the [modification index](localization_modification_index.md). Check existing open PRs or branches for the same batch ID before starting. Use one branch or worktree and one `tsv/<batch_id>.tsv` per batch.
2. Read the complete scene, neighboring lines, or related database row before translating. Use the [glossary](analysis/neptunia_glossary.json) and pinned first-game references. Raise ambiguous terms with Japanese text, source ID, and evidence in the review. Route changes to shared terminology through a separate review before applying them widely.
3. Submit only Chinese overlay entries for the batch in source order. Preserve corpus bytes, IDs, Japanese, control sequences, and all extraction metadata. Report technical strings deliberately preserved in Japanese by stable ID and reason. Leave rows with uncertain visibility or mapping unresolved and identify them in review.
4. Run `python3 scripts/verify_alignment.py` and review meaning, character voice, shared terms, context, and UI length. Identify the batch and source range, translated count, retained IDs or unresolved rows, and verification results in the PR.
5. During integration, add the acceptance evidence to the modification index and update the corresponding plan milestone when fulfilled. Each accepted batch must account for every position. Append the index entry after checking the latest main branch, so unrelated translation PRs do not contend over shared files.

Do not edit the original JSON or commit local scratch work. Use `tmp/` for experiments. Preserve versioned inputs and deliverables. Log lasting technical decisions in MEMORY.md and put game-related claims in the record only when the evidence supports them.
