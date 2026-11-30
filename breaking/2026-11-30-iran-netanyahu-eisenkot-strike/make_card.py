#!/usr/bin/env python3
"""Lean v5 UPDATE card: CNN (Nov. 30, 2026, citing two sources) - Netanyahu sought rival Gadi Eisenkot's backing
for an attack on Iran as early as this week in a two-hour Sunday meeting; Eisenkot reiterated no urgent need and
opposed a unilateral Israeli strike without the U.S. Trump told Axios Israel should wait for a new government.
Other side: Netanyahu's office called the account "completely false."
Copy-build of ../2026-11-30-iran-rezaei-data-centers/make_card.py (What-this-means strip), swapping the quote hero
for a three-row "who wants what" stance graphic (stacked on tall, three columns on 16:9). Two-tone chip, no dot
(UPDATE yellow / NATIONAL SECURITY NEWS white). No photos, no map. Renders card.png (2440x3092) + card-16x9.png
(3840x2160). Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER, MUTE = L.YEL, L.PAPER, L.MUTE

def stances(d, fmt):
    rows = "".join(
        f'<div class="st{" hot" if s.get("hot") else ""}"><div class="who">{L.esc(s["who"])}</div>'
        f'<div class="what">{L.mark(s["what"])}</div></div>' for s in d["stances"])
    return f'<div class="hero stances {fmt}">{rows}</div>'

def means(d):
    lab = L.esc(d["means_label"]).replace(" ", "<br>", 1)
    return f'<div class="means"><div class="mlab">{lab}</div><div class="mtxt">{L.esc(d["means"])}</div></div>'

def extra(fmt):
    tall = fmt == "tall"
    grid = ("display:flex;flex-direction:column;gap:30px;margin-top:70px" if tall
            else "display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:56px")
    return f"""
.headline{{font-size:{76 if tall else 64}px;line-height:1.04;max-width:{1076 if tall else 1700}px}}
.hero.stances{{{grid}}}
.st{{background:rgba(244,240,230,.05);border-left:12px solid #4a504c;padding:{'28px 34px 30px' if tall else '30px 32px 34px'}}}
.st.hot{{border-left-color:{YEL}}}
.who{{font-family:'Anton',sans-serif;font-size:{48 if tall else 44}px;letter-spacing:.05em;text-transform:uppercase;color:{MUTE};line-height:1}}
.st.hot .who{{color:{YEL}}}
.what{{font-family:'Inter',sans-serif;font-weight:800;font-size:{76 if tall else 64}px;line-height:1.04;letter-spacing:-.02em;color:{PAPER};margin-top:14px}}
.other{{margin-top:{30 if tall else 0}px}}
.means{{display:flex;align-items:center;gap:28px;margin-top:{56 if tall else 48}px;border-top:4px solid {YEL};padding-top:{22 if tall else 16}px}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 36}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{46 if tall else 42}px;line-height:1.15;color:{PAPER}}}
"""

def build(d, fmt):
    hd = d["headline"].replace("|", " ") if fmt == "tall" else d["headline"]
    h = L.build({**d, "headline": hd, "layout": "quote", "quote": "x", "attribution": "x"}, fmt)
    a = h.index('<div class="hero quote">'); b = h.index('<div class="spacer"></div>')
    h = h[:a] + stances(d, fmt) + "\n  " + means(d) + "\n  " + h[b:]
    assert 'class="means"' in h and 'lk-rest' in h and 'qtext' not in h.split('</style>', 1)[1]
    assert 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

def words(d):
    parts = [d["kicker"], d["headline"], d["other_side"], d["means"], d["means_label"]]
    parts += [s["who"] + " " + s["what"] for s in d["stances"]]
    return sum(L.words(p) for p in parts)

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/eis-tall.html").write_text(build(d, "tall")); Path("/tmp/eis-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = words(d)
    print("words (excl. brand/date/source/footer):", wc)
    if wc > 44:
        sys.exit(f"word count {wc} exceeds 44")
