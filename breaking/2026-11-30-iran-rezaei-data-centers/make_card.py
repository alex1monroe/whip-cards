#!/usr/bin/env python3
"""Lean v5 BREAKING card: Iran's Supreme National Security Council secretary Mohsen Rezaei told CNN (exclusive,
Nov. 30, 2026) Tehran would target U.S. companies' AI data centers under construction in the region if the war resumes.
Other side: Trump told Axios (Nov. 29 evening, published Nov. 30) Israel should hold off on new Iran strikes until its
new government is formed; U.S. officials say no strike order given yet.
Adapted from ../2026-11-29-trump-huang-babe-ruth/make_card.py (What-this-means strip) and
../2026-11-29-iran-starlink-himes/make_card.py (wordless SVG art), using /home/box/whip/templates/make_card_lean_v5.py
quote layout. Two-tone chip, no dot (BREAKING yellow / NATIONAL SECURITY NEWS white). Wordless stylized server-rack
SVG (Whip illustration, no photos, no map: locations not verified). Renders card.png (2440x3092) + card-16x9.png
(3840x2160). Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER = L.YEL, L.PAPER

def racks():
    # three stylized server racks with status lights; one yellow light, wordless
    out = []
    for i, x in enumerate((0, 150, 300)):
        rows = "".join(
            f'<rect x="{x+14}" y="{30+r*58}" width="102" height="40" rx="4" fill="#16241f" stroke="#2c3b35" stroke-width="4"/>'
            f'<circle cx="{x+100}" cy="{50+r*58}" r="7" fill="{YEL if (i == 1 and r == 2) else "#3a4d45"}"/>'
            f'<path d="M{x+28} {50+r*58} H{x+72}" stroke="#2c3b35" stroke-width="6" stroke-linecap="round"/>'
            for r in range(6))
        out.append(f'<rect x="{x}" y="10" width="130" height="380" rx="10" fill="#101a17" stroke="#3a4d45" stroke-width="6"/>{rows}')
    return f'<svg class="racks" viewBox="-6 0 442 400" aria-hidden="true">{"".join(out)}</svg>'

def means(d):
    lab = L.esc(d["means_label"]).replace(" ", "<br>", 1)
    return f'<div class="means"><div class="mlab">{lab}</div><div class="mtxt">{L.esc(d["means"])}</div></div>'

def extra(fmt):
    tall = fmt == "tall"
    return f"""
.headline{{font-size:{60 if tall else 52}px}}
.hero.quote{{margin-top:{64 if tall else 20}px;max-width:{1076 if tall else 1330}px}}
.qtext{{font-size:{140 if tall else 104}px;line-height:.98}}
.qmark{{font-size:{340 if tall else 300}px;height:{104 if tall else 90}px;margin-bottom:{4 if tall else 0}px}}
.attr{{margin-top:{30 if tall else 24}px}}
.means{{display:flex;align-items:center;gap:28px;margin-top:{44 if tall else 28}px;border-top:4px solid {YEL};padding-top:{22 if tall else 16}px}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 36}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{42 if tall else 40}px;line-height:1.15;color:{PAPER}}}
.racks{{position:absolute;z-index:1;opacity:.9;{'right:80px;top:340px;width:230px' if tall else 'right:90px;top:170px;width:380px'}}}
"""

def build(d, fmt):
    h = L.build({**d, "layout": "quote"}, fmt)
    end = h.index('<div class="spacer"></div>')
    h = h[:end] + means(d) + "\n  " + h[end:]
    h = h.replace('<div class="page">', racks() + '\n<div class="page">', 1)
    assert 'class="means"' in h and 'lk-rest' in h and 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

def words(d):
    return L.word_count(d) + L.words(d["means"]) + L.words(d["means_label"])

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/rezaei-tall.html").write_text(build(d, "tall")); Path("/tmp/rezaei-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = words(d)
    print("words (excl. brand/date/source/footer):", wc)
    if wc > 56:
        sys.exit(f"word count {wc} exceeds 56")
