"""Shaping regression tests for Han Dialect PUA.

Usage: python tests/test_shaping.py ../HanDialectPUA.ttf
Requires: uharfbuzz, fonttools
"""
import sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont


def shape(font, text):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {})
    return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset)
            for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def main(path):
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob)
    font = hb.Font(face)
    font.scale = (face.upem, face.upem)

    tt = TTFont(path)
    gdef = tt["GDEF"].table
    cls = gdef.GlyphClassDef.classDefs

    # all glyphs are classified; PUA combining marks are GDEF marks
    unclassified = [g for g in tt.getGlyphOrder() if cls.get(g) is None]
    assert not unclassified, f"unclassified glyphs: {unclassified[:10]}"
    for g in ("uniE09B", "uniE1AC", "uniE1AB", "uniE1FF", "uniF17B"):
        assert cls.get(g) == 3, f"{g} should be GDEF mark, got {cls.get(g)}"
    sets = [len(c.glyphs) for c in gdef.MarkGlyphSetsDef.Coverage]
    assert sets == [126, 85], f"mark sets = {sets}"

    def check(text, want, label):
        got = shape(font, text)
        assert got == want, f"{label}: got {got}, want {want}"
        print("ok:", label)

    # top stacking: a + E09B + E0A4 (+ E1AC)
    check("a\ue09b\ue0a4", [(68, 910, 0, 0), (2396, 0, 47, 0), (2405, 0, 47, 435)], "top mark stack")
    check("a\ue09b\ue0a4\ue1ac",
          [(68, 910, 0, 0), (2396, 0, 47, 0), (2405, 0, 47, 435), (2669, 0, 47, 870)],
          "triple top stack")
    # bottom stacking
    check("a\ue1ab\ue1ad", [(68, 910, 0, 0), (2668, 0, 47, 0), (2670, 0, 47, -542)], "bottom mark stack")
    # PUA + Latin marks both directions
    check("a\ue09b\u0301", [(68, 910, 0, 0), (2396, 0, 47, 0), (706, 0, 47, 435)], "PUA then Latin mark")
    check("a\u0301\ue09b", [(163, 910, 0, 0), (2396, 0, 47, 435)], "Latin then PUA mark")
    # Latin reference behavior unchanged
    check("p\u0301\u0301", [(1421, 1025, 0, 0), (706, 0, -41, 435)], "Latin acute stack")
    print("all shaping tests passed")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../HanDialectPUA.ttf")
