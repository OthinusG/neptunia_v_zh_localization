# Localization Project Plan

## Scope and acceptance

Target Simplified Chinese text for the Japanese PS3 BLJM60492 build represented by the supplied baseline. Translate displayable text and preserve the original Japanese for individually verified non-display, technical, or intentionally unchanged positions. Use the [localization standards](localization_standards.md) as the editorial and data contract.

| Corpus segment | Baseline positions | Positions | Batch rule |
| --- | --- | ---: | --- |
| UI | 1–961 | 961 | Each GSTR file |
| Database | 962–12,562 | 11,601 | GBIN file and contiguous row blocks, keeping fields of each row together |
| Referenced event scripts | 12,563–26,920 | 14,358 | Complete scene files, in corpus order |
| Unreferenced GD | 26,921–27,011 | 91 | Confirm visibility and mapping first |
| Chapter titles | 27,012–27,271 | 260 | Source file groups; review any shared destinations |
| EBOOT | 27,272–27,295 | 24 | Verify mapping, encoding, and capacity first |
| **Total** | **1–27,295** | **27,295** | Each position occurs once in the manifest |

The event segment has 13,955 dialogue, 180 choice, 128 pop-up, and 95 other script records. The export labels the 91 unreferenced rows as dialogue, for a total of 14,046 dialogue records. There are 21,507 distinct source strings, including 2,121 repeated-string groups at 7,909 positions. The 5,788 additional positions are reuse candidates; the independent translation count remains pending contextual review. The manifest defines 149 batches, including the pilot and two inspection batches. No translation batch is accepted at initialization.

## Milestones

- [x] Freeze the original JSON and catalog unique IDs, source grouping, and coverage. Import the mk2 glossary and candidate index at the pinned revision. Adopt its series-wide terminology and editorial requirements, and index matching V source positions.
- [ ] Confirm the target binary set and how the base game and 01.02 update are layered. Obtain extract/reinsert tooling and document how each source ID resolves to a binary destination, including one-to-many mappings. Review whether the omitted ASCII scope includes player-facing English.
- [ ] Run the pilot `EV-001`, scene `0003`, positions 12,563–12,644. It contains 82 dialogue entries, including 60 with newline controls. Review the full scene and compare character names to the glossary. Reinsert into a copy, re-extract by stable ID, compare all 82 positions and untouched neighboring values, then observe the scene in the target build. Check speaker order, line breaks, font coverage, overlap, and text advance. Attach a build identifier and review evidence. Resolve failures before accepting bulk output.
- [ ] Translate and review the UI, database, remaining event, and chapter-title batches. For forwarded chapter-title text, locate all affected assets and verify each mapped destination. Flag apparent test text or internal labels by stable ID for technical review before deciding retention.
- [ ] Resolve the manifest's `inspect` batches. Trace the 91 unreferenced GD rows to actual uses where available. Record each retention or enable translation after reviewing the mapping. Confirm EBOOT patch method, per-entry encoding and capacity, and a recovery copy. Promote a batch to `translate` only once its technical decision is reviewed.
- [ ] Integrate accepted overlays by stable ID into a working export, preserving order and metadata. Re-extract every supported asset family and compare translated, retained, and untouched positions. Confirm actual glyph coverage, UI and dialogue layout, placeholder rendering, menu navigation, and representative branches. Record build and smoke-test evidence before release.

## Working with a source batch

The [manifest](analysis/batches.tsv) is the range authority. `start` and `end` are inclusive positions in `entries`. `source` lists the asset or abbreviated asset range. `pilot` is the initial scene, `translate` is prepared for editorial work, and `inspect` requires a technical decision before overlay submission. Keep existing range IDs stable. A changed extraction needs a reviewed baseline migration and regenerated position map.

The following reads one batch with the original metadata intact. It also provides context for inspecting adjacent positions by adjusting the displayed slice locally.

```sh
python3 - EV-001 <<'PY'
import csv
import json
import sys

with open("analysis/batches.tsv", encoding="utf-8", newline="") as stream:
    batches = {row["batch_id"]: row for row in csv.DictReader(stream, delimiter="\t")}
batch = batches[sys.argv[1]]
with open("nv_all_text_jp_zh.json", encoding="utf-8") as stream:
    entries = json.load(stream)["entries"]
print(json.dumps(entries[int(batch["start"]) - 1:int(batch["end"])], ensure_ascii=False, indent=2))
PY
```

Write accepted translations in a batch-specific file such as `tsv/EV-001.tsv`. Follow the [data contract](localization_standards.md#数据契约) and submit the batch term review prescribed by the [standards](localization_standards.md#术语证据索引). Submit review evidence using the format in the [modification index](localization_modification_index.md). Passing structural validation is one acceptance check. Editorial review and binary/runtime results are recorded separately as they become available.
