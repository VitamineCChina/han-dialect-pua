# Han Dialect PUA

A Doulos SIL-based font extended with PUA glyphs for Sinitic dialectological transcription.

基于 Doulos SIL 字体的扩展版字形，包含用于汉语方言转写的私用区位符号。

## Overview

Han Dialect PUA is based on the Doulos SIL font, with additional glyphs encoded in the Unicode Private Use Area (PUA, U+E000–).

The added glyphs are designed primarily for Sinitic dialectological research, including phonetic transcription and fieldwork notation that are not covered by standard Unicode.

本项目基于 Doulos SIL 字体，扩展了额外字形并将其编码于 Unicode 私有使用区（PUA，U+E000–）。新增字形主要服务于汉语方言学研究，涵盖标准 Unicode 未收录的音标转写与田野调查标记体系。

## PUA 码位

PUA 码位与方正国际音标（FZYB）一致，可用「语言所音标」输入法（李蓝《“语言所音标”4.0 版使用说明》）或「方正国际音标输入法」（《方正国际音标输入法 1.1 版说明》）输入。码位表见 [docs/PUA字符表.md](docs/PUA字符表.md)。

The PUA codepoints follow the layout of 方正国际音标 (FZYB), so the 语言所音标 and 方正国际音标 input methods can be used to enter them. See [docs/PUA字符表.md](docs/PUA字符表.md).

## Files

- `HanDialectPUA.ttf` — the font (family name "Han Dialect PUA")
- `OFL.txt` — license text
- `docs/PUA字符表.md` — PUA 码位表 (PUA codepoint table)

## License

This project is licensed under the SIL Open Font License 1.1 (OFL-1.1), as a derivative of Doulos SIL by SIL Global. See `OFL.txt` for the full license text.

本项目采用 SIL 开放字体许可证 1.1 版（OFL-1.1）授权，衍生自 SIL Global 的 Doulos SIL 字体。完整许可文本见 `OFL.txt`。

FontForge source (`.sfd`) and tests: `source` branch.
