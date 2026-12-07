# Neptunia V Simplified Chinese Localization

This project targets the Japanese PS3 release of 神次元ゲイム ネプテューヌV (BLJM60492, 神次元游戏 海王星 V). The supplied extraction identifies base-game and update data, including the 01.02 EBOOT. The original packages, extraction tools, and reinsertion tools are unavailable in this workspace.

[nv_all_text_jp_zh.json](nv_all_text_jp_zh.json) is the byte-preserved source baseline. It contains 27,295 positions and zero populated Chinese fields. It includes dialogue, choices, pop-ups, UI, database strings, chapter titles, and EBOOT text. According to the extraction metadata, trophy text, 979 ASCII records, and four EBOOT debug records are outside this Japanese export.

| File | Use |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Contribution rules and batch delivery |
| [Localization standards](localization_standards.md) | Terminology, translation, and data contract |
| [Project plan](localization_project_plan.md) | Pilot, engineering prerequisites, and release gates |
| [Batch manifest](analysis/batches.tsv) | Exact source ranges and counts |
| [Shared glossary](analysis/neptunia_glossary.json) | Reviewed names and terms imported directly from mk2 |
| [V term evidence](analysis/terminology_candidates.tsv) | V source IDs and first-game translation candidates |
| [mk2 term evidence](analysis/mk2_terminology_candidates.tsv) | Original sibling-project evidence and mk2 source IDs |
| [Modification index](localization_modification_index.md) | Accepted batches and validation evidence |
| [MEMORY.md](MEMORY.md) | Durable technical decisions |

Run `python3 scripts/verify_alignment.py` from the repository root to verify the source, batch map, and all submitted TSV files. The [project plan](localization_project_plan.md) includes the command for looking up a batch in context.

Shared terminology and editorial rules follow [the mk2 sibling project at 44b0b35](https://github.com/OthinusG/neptunia_mk_zh_localization/tree/44b0b350ddd8d66b942b4a08d3ca8cbfec71e44f). The first-game reference is pinned to [OthinusG/neptunia_zh_localization at c54ddae](https://github.com/OthinusG/neptunia_zh_localization/tree/c54ddae1cab888b58fc8791243ea9c7b44120cb3).
