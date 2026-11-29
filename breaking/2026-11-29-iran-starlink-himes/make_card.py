#!/usr/bin/env python3
"""Lean v5 BREAKING card: Washington Post reports Iran used Starlink against U.S. forces (Nov. 28, 2026); Rep. Jim Himes on
CNN's State of the Union (Nov. 29): it's "sort of on the list of things that SpaceX needs to answer for."
Other side: SpaceX on X ("patently false"), Pentagon spokesman Sean Parnell on X (no record of the cited CENTCOM report).
Adapted from ../2026-11-29-hassett-chip-controls-himes/make_card.py using /home/box/whip/templates/make_card_lean_v5.py
quote layout. Two-tone chip, no dot (BREAKING yellow / NATIONAL SECURITY NEWS white). Adds a wordless stylized
satellite -> signal SVG (Whip illustration, no photos). Renders card.png (2440x3092) + card-16x9.png (3840x2160).
Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER = L.YEL, L.PAPER

def satellite():
    # stylized satellite with solar panels + signal arcs beaming down; one yellow element
    panel = lambda x: (f'<rect x="{x}" y="60" width="150" height="70" rx="4" fill="#16241f" stroke="#2c3b35" stroke-width="6"/>'
                       + "".join(f'<path d="M{x+i*37.5} 60 V130" stroke="#2c3b35" stroke-width="4"/>' for i in range(1, 4)))
    arcs = "".join(f'<path d="M{230-r} {200+r*0.55} A{r} {r} 0 0 0 {230+r} {200+r*0.55}" fill="none" stroke="#2c3b35" '
                   f'stroke-width="10" stroke-linecap="round" opacity="{1-i*0.2:.2f}"/>' for i, r in enumerate((50, 95, 140, 185)))
    return f'''<svg class="sat" viewBox="0 0 460 420" aria-hidden="true">
  {panel(10)}{panel(300)}
  <path d="M160 95 H190 M270 95 H300" stroke="#2c3b35" stroke-width="8"/>
  <rect x="190" y="55" width="80" height="90" rx="10" fill="#1d2e28" stroke="#3a4d45" stroke-width="6"/>
  <path d="M230 145 V180" stroke="#3a4d45" stroke-width="8"/>
  <circle cx="230" cy="190" r="16" fill="{YEL}"/>
  {arcs}
</svg>'''

def extra(fmt):
    tall = fmt == "tall"
    return f"""
.headline{{font-size:{62 if tall else 54}px}}
.hero.quote{{margin-top:{60 if tall else 56}px;max-width:{1076 if tall else 1330}px}}
.qtext{{font-size:{140 if tall else 100}px;line-height:.98}}
.qmark{{font-size:{360 if tall else 320}px;height:{108 if tall else 96}px;margin-bottom:{4 if tall else 0}px}}
.attr{{margin-top:{32 if tall else 34}px}}
.sat{{position:absolute;z-index:1;opacity:.95;{'right:80px;top:330px;width:240px' if tall else 'right:90px;top:150px;width:440px'}}}
"""

def build(d, fmt):
    h = L.build({**d, "layout": "quote"}, fmt)
    h = h.replace('<div class="page">', satellite() + '\n<div class="page">', 1)
    assert 'lk-rest' in h and 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/starlink-tall.html").write_text(build(d, "tall")); Path("/tmp/starlink-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = L.word_count(d)
    print("words (excl. brand/date/source/footer):", wc)
    # 40 is the target; required Approver wording lands at 43 (headline + "Sort of").
    if wc > 45:
        sys.exit(f"word count {wc} exceeds 45")
