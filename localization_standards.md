# Localization Standards

## Terminology

Use the [versioned glossary](analysis/neptunia_glossary.json) first. The first-game TSV and Japanese corpus at the pinned commit are the evidence for terms absent from the glossary. Join by the first game's own `stable_id`, then compare Japanese spelling, referent, and context. Use committed first-game wording when the referent matches. Treat upstream provisional entries as project defaults pending a supported correction. When references conflict, show both usages and their IDs for review. Record approved additions in the shared glossary with source and rationale. Apply accepted corrections across affected batches in a follow-up review.

A full-line match is a reuse candidate. Verify speaker, scene, adjacent lines, markup, enabled moves or items, and destination fit before using it. Independent review remains required at every destination. Watch for matching surface names that refer to a character, their transformed form, an in-game item, or a different entity.

## Simplified Chinese

- Dialogue should reflect the speaker, addressee, and emotional register in natural Simplified Chinese. Preserve intent, jokes, callbacks, interruptions, choices, and game-industry references. Read all lines in a choice set before translating it.
- Keep menus, notifications, and battle prompts concise. Maintain item and skill names across labels and descriptions. Verify numbers, units, affected targets, conditions, ranges, and whether an effect is an increase or reduction. Keep Chinese punctuation consistent while preserving syntax used by the renderer.
- Read short expressions, names, laughter, onomatopoeia, and technical-looking strings in context. Any deliberate source retention requires the stable ID, reason, and review evidence. Check residual kana, missing meaning, repeated phrases, and inconsistent names by reading against the source.

## Data contract

- The baseline root contains `meta` and an ordered `entries` array. The 1-based manifest position is a reading aid. `stable_id` is the identity for editing and integration. The full baseline and all fields, including `jp`, `speaker`, `controls`, `source_sha256`, `files`, and offsets where present, are immutable. A future merged export may change only `zh`.
- Use UTF-8 without BOM, tab delimiter, and headers `stable_id` and `zh`. Use standard CSV double quoting for fields containing quotes, real newlines, or tabs. Embed real line breaks where the source calls for them. Preserve literal text tokens such as `#n` and `%s` in order and with their original spelling and count. Keep escapes, unknown directives, and any syntax the scanner does not recognize under manual review.
- Include only nonblank Chinese overlay text. The verifier rejects unknown or out-of-batch IDs, duplicates, out-of-order rows, and changes to recognized controls. Omitted positions are still pending unless the modification index explicitly accepts source retention.
- Decode-aware verification must compare each destination after reinsertion. Check fonts, layouts, line breaks, text speed, and control expansion in game. For EBOOT, confirm writable capacity and encoding or relocation per destination before any binary edit. `byte_len` records the source span and the actual write budget needs independent verification.
