# Source branch

本分支存放 Han Dialect PUA 的 FontForge 工程文件与排版测试；字体与文档在主分支（`main`）。

- `HanDialectPUA.sfd` — FontForge 工程文件。用 FontForge 打开后「生成字体 → TTF」即得到 `HanDialectPUA.ttf`（FontForge 导出时会附加非标准 `FFTM` 表，主分支的 TTF 已移除该表）。
- `tests/test_shaping.py` — HarfBuzz 排版回归测试（需要 `uharfbuzz`、`fonttools`）：`python tests/test_shaping.py path/to/HanDialectPUA.ttf`

SFD 中 43 个 PUA 组合记号已设为 `GlyphClass: 4`（mark），并在 `MarkSet-0` / `MarkSet-1` 中列出，这是 mkmk 叠字生效所必需的。
