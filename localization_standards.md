# 《神次元游戏 海王星 V》汉化规范

## 术语与译文

本节沿用 [mk2 兄弟工程汉化规范](https://github.com/OthinusG/neptunia_mk_zh_localization/blob/44b0b350ddd8d66b942b4a08d3ca8cbfec71e44f/localization_standards.md)的通用术语及译文规则。

- 所有共享专名与固定游戏术语都须沿用初代已验收的对应译名。人物、别名、变身形态、称号、势力、组织、国家、设施、地点、怪物、道具、装备、技能、任务、机制和叙事设定都在范围内。逐条检查 UI、对白、选项、标题、说明及复合名称中的出现位置，单次出现的专名也要核对。
- 先查[术语表](analysis/neptunia_glossary.json)，再查[术语证据索引](analysis/terminology_candidates.tsv)、[mk2 术语证据索引](analysis/mk2_terminology_candidates.tsv)和[初代已验收语料](https://github.com/OthinusG/neptunia_zh_localization/blob/c54ddae1cab888b58fc8791243ea9c7b44120cb3/all_text_cn.json)。核对原文、名称类别、同一指代与语义，检查全半角、旧称、音译变体和复合词。术语表的 `reference_id` 对应初代日中记录，带 `reference_span` 的条目从该记录的上下文取证。索引整理机器匹配线索，使用前须人工确认对应实体。未命中时仍须查初代对白、描述和别名。
- 初代有多种译法时，优先同一实体的专门名称栏和同类用途。保留本来就代表不同实体或语义的已有译法，例如角色名和装备名。较长的完整名称有同类直接证据时优先确认全称，简称和首次出现的派生词沿用该实体的定名。对同一实体的译名冲突，记录各候选、初代证据、采用形式与理由，复核本作受影响位置。
- 每个批次列出出现的专名或义项，给出 V `stable_id` 和最终译名。共享词附初代证据，V 自定词附本作来源和说明。仅查不到同形记录时标为待确认，核对别名和初代上下文后仍无同一实体的译例，才确定本作译法。不同义项分条处理；上下文仍不足的条目继续待查。
- 完整句子复用还需核对说话人、前后文和目标位置控制符。
- 对白按说话人和关系处理口吻，保留行业梗、话轮、反问、否定与省略。采用自然简体中文。区分角色本体与变身形态，声优或语音线索用作辅助。
- 菜单、选项和战斗提示优先保证动作和结果清楚。数值、单位、对象、触发条件、持续时间及选择分支须逐项校对。章标题保留章名语气，按对应脚本验证展示。

### 术语证据索引

[本作索引](analysis/terminology_candidates.tsv)以 V 的数据库名称或短标签字段、说话人、章标题、40 字以内且无控制符的界面和脚本标签建立候选。对全部源文本，还检索初代名称栏及 mk2 索引中至少有三个日文字的已匹配词，并检索共用术语表的所有词。检索用 Unicode NFKC 统一兼容形式。回查时使用原始记录和稳定 ID。索引里的 `\n`、`\r` 和 `\t` 是展示转义。

| 索引状态 | 含义 |
| --- | --- |
| `exact_single` | V 的名称或标签与初代原文匹配，有一种候选译名 |
| `exact_multiple` | 同形记录有多个候选译法，须核对词义及用途 |
| `embedded_single` | 在 V 的文本中发现嵌入词，有一种候选译名 |
| `embedded_multiple` | 嵌入词有多个候选译法，须核对完整名称及上下文 |
| `needs_context` | 初代索引无同形译例，继续查别名、上下文和本作资料 |

`structured_records` 和 `text_matches` 统计可重叠的 V 记录，`v_evidence` 给出各来源的代表 ID，`first_game_evidence` 给出候选译名、初代来源表及代表 ID，`—` 表示待查。导入的 mk2 索引保留其原始 `mk2_evidence`，用于查兄弟工程的对应词和证据。每个词都要核对所指，例如作为角色名的「がすと」用「加斯特」，作为国家机制的「シェア」用「信仰份额」。继续捕捉索引没有命中的短称、派生词、复合名及只在语境中可辨认的专名。

每批将术语核对表提交到 `analysis/terms/<batch_id>.tsv`。列为 `jp`、`sense`、`zh`、`status`、`v_stable_id`、`evidence`。同一术语的不同指代或义项分行，给出该批的代表 ID，并核对同义项的全部出现位置。共享词标 `shared`，附初代证据 ID 或带证据的术语表条目；本作专有词标 `v_specific`，附本作来源和定名依据；待查词标 `pending`。验收前解决所有待查词。确实无专名或固定术语的批次可仅提交表头并在审核中注明。

## 数据契约

[原始 JSON](nv_all_text_jp_zh.json)作为只读基线。保留 UTF-8、CRLF、`meta`、源记录顺序、`stable_id`、`jp`、`source_sha256`、`controls` 和所有提取元数据。记录号采用一基定位，合并与校验使用稳定 ID。将 V 的译文写入各批次的 `tsv/<batch_id>.tsv`，生成合并 JSON 时只写 `entries[].zh`。

| 类型 | 额外保护字段（如存在） |
| --- | --- |
| `ui` | `source_file`、`entry_id`、`key` |
| `db` | `source_file`、`row`、`field` |
| 对白、选项、弹窗和其他脚本 | 完整脚本路径、`loc`、`cell_off`、`callee`、`param_idx`、`string_id`、`gd_row`、`speaker_id`、`speaker`、`voice_id`、`unreferenced`、`files` |
| `chapter_title` | `source_file`、`loc`、`files` |
| `eboot` | 补丁来源、`loc`、`vaddr`、`encoding`、`byte_len` |

译文 TSV 使用无 BOM 的 UTF-8、Tab 分隔和 `stable_id`、`zh` 表头。字段含 Tab、引号或实际换行时使用标准 CSV 双引号规则。逐条保留 `#n`、实际换行、`#Icon[%u]`、字体控制指令和 printf 占位符的类型、数量、顺序与参数。括号指令整体核对。实际换行与字面反斜杠加 n 是不同内容。未知指令和转义须人工复核。

相同 `jp` 可能出现于独立的资产、语音或场景。只在功能、说话人、指代和标记相容时复用，每个目标位置都须通过检查。无法确认显示语义的技术字符串按稳定 ID 记录调查结果。未在 TSV 提交的条目视为待处理，只有记录了依据并已验收的例外可以原样保留。

## 验收

1. 运行 `python3 scripts/verify_alignment.py`，检查原始基线、27,295 个位置、批次范围、TSV 顺序及控制符。其他保留标记结合源语境复核。
2. 将译文数、原样保留数和剩余数与[批次清单](analysis/batches.tsv)对账。译文与术语表均使用当前批次的 V 稳定 ID。
3. 逐项复读原文和译文，检查遗漏、人设、条件、数字、术语、日文残留及选项指向。逐义项核对批次术语表和全部出现位置，查证后才接受本作定名，并将验收证据写入[修改索引](localization_modification_index.md)。
4. 回填后检查重新提取的 ID、完整文本和控制序列。在 PS3 或 RPCS3 验证换行、字形、图标、菜单宽度、选项及语音演出。EBOOT 的容量、终止符、编码、地址移动规则和字形覆盖由实测确定。
