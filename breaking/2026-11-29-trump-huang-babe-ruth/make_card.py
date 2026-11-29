#!/usr/bin/env python3
"""Lean v5 UPDATE card: Hassett says chip export controls would be "tightened up" if top chips reached China
(Bloomberg, Nov 29, 2026); Himes (CNN via Politico) says Lutnick has been asked to appear; Huang testifies Dec. 3.
Builds on ../2026-11-27-nvidia-blackwell-shanghai-alice-huang/make_card.py (What-this-means strip) and
../2026-11-28-wlfi-token-plunge/make_card.py, using /home/box/whip/templates/make_card_lean_v5.py quote layout.
Quote hero = the only verbatim words in Bloomberg's report: "tightened up". Two-tone chip, no dot
(UPDATE yellow / NATIONAL SECURITY NEWS white). Renders card.png (2440x3092) + card-16x9.png (3840x2160).
Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, RED, PAPER = L.YEL, L.RED, L.PAPER

def means(d):
    return f'<div class="means"><div class="mlab">What\'s<br>next</div><div class="mtxt">{L.esc(d["means"])}</div></div>'

def extra(fmt):
    tall = fmt == "tall"
    return f"""
.headline{{font-size:{56 if tall else 52}px}}
.hero.quote{{margin-top:{56 if tall else 14}px}}
.qtext{{font-size:{230 if tall else 176}px;line-height:.95}}
.other.finding{{margin-top:{0 if tall else 22}px;margin-bottom:{18 if tall else 14}px}}
.qmark{{margin-bottom:{6 if tall else 0}px}}
.attr{{margin-top:{34 if tall else 26}px}}
.means{{display:flex;align-items:center;gap:28px;margin-top:{44 if tall else 30}px;border-top:4px solid {YEL};padding-top:{22 if tall else 16}px}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 36}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{42 if tall else 40}px;line-height:1.15;color:{PAPER}}}
"""

def build(d, fmt):
    h = L.build({**d, "layout": "quote"}, fmt)
    end = h.index('<div class="spacer"></div>')
    h = h[:end] + means(d) + "\n  " + h[end:]
    assert 'class="means"' in h and 'lk-rest' in h and 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

def words(d):
    return L.word_count(d) + L.words(d["means"]) + 2  # +2 for "What's next"

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/trumphuang-tall.html").write_text(build(d, "tall")); Path("/tmp/hassett-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = words(d)
    print("words (excl. brand/date/source/footer):", wc)
    if wc > 40:
        sys.exit(f"word count {wc} exceeds 40")
