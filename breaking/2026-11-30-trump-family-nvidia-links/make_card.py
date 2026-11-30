#!/usr/bin/env python3
"""Lean v5 UPDATE card: NYT (Eric Lipton, Nov. 30, 2026) review of financial filings finds nearly a dozen financial
links between the Trump family and Nvidia. Hero = simple link diagram of two verified links only:
Eric Trump (American Bitcoin chief strategy officer; Hut 8 majority owner, Hut 8 has Nvidia Texas data-center deal) and
Donald Trump Jr. (partner, 1789 Capital, co-investor with Nvidia in Skild AI, Reflection AI, Crusoe, Ayar Labs, SpaceX).
Other side: 1789 Capital spokeswoman Alexa Henning ("overlap among these investments is expected").
Adapted from ../2026-11-30-iran-rezaei-data-centers/make_card.py (What-this-means strip) using
/home/box/whip/templates/make_card_lean_v5.py; quote hero swapped for the link diagram. Two-tone chip, no dot
(UPDATE yellow / GOVERNMENT CORRUPTION & ETHICS white). Renders card.png (2440x3092) + card-16x9.png (3840x2160).
Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER, MUTE = L.YEL, L.PAPER, L.MUTE
E = L.esc

def diagram(d, fmt):
    tall = fmt == "tall"
    W = 1076 if tall else 1744
    rowh = 290 if tall else 185
    gap = 80 if tall else 44
    H = rowh * 2 + gap
    pw, cw, nw = (280, 420, 236) if tall else (380, 640, 340)
    cx = pw + (70 if tall else 110)           # company x
    nx = W - nw                                 # nvidia x
    rows, lines = [], []
    for i, k in enumerate(d["links"]):
        y = i * (rowh + gap)
        mid = y + rowh / 2
        rows.append(f'''<div class="node person" style="left:0;top:{y}px;width:{pw}px;height:{rowh}px">
  <div class="nt">{E(k["who"])}</div><div class="ns">{E(k["role"])}</div></div>
<div class="node co" style="left:{cx}px;top:{y}px;width:{cw}px;height:{rowh}px">
  <div class="nt">{E(k["co"])}</div><div class="ns">{E(k["co_sub"])}</div></div>''')
        lines.append(f'<path d="M{pw} {mid} H{cx}" class="ln"/>')
        x0, x1 = cx + cw, nx
        lines.append(f'<path d="M{x0} {mid} C{x0+60} {mid} {x1-60} {H/2} {x1} {H/2}" class="ln y"/>')
        ly = y - 4 if i == 0 else y + rowh + 4
        if k.get("edge"): rows.append(f'<div class="edge" style="left:{cx}px;width:{W-cx}px;top:{ly}px;transform:translateY({"-100%" if i == 0 else "0"})">{E(k["edge"])}</div>')
    nv = f'''<div class="node nv" style="left:{nx}px;top:{H/2 - (110 if tall else 100)}px;width:{nw}px;height:{220 if tall else 200}px"><div class="nt">NVIDIA</div></div>'''
    svg = f'<svg class="lines" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(lines)}</svg>'
    return f'<div class="hero diag" style="width:{W}px;height:{H}px">{svg}{"".join(rows)}{nv}</div>'

def means(d):
    lab = E(d["means_label"]).replace(" ", "<br>", 1)
    return f'<div class="means"><div class="mlab">{lab}</div><div class="mtxt">{E(d["means"])}</div></div>'

def extra(fmt):
    tall = fmt == "tall"
    return f"""
.headline{{font-size:{76 if tall else 64}px;line-height:1.04;max-width:{1076 if tall else 1744}px}}
.hero.diag{{position:relative;margin-top:{110 if tall else 56}px}}
.lines{{position:absolute;left:0;top:0;overflow:visible}}
.ln{{fill:none;stroke:#5a615d;stroke-width:10}} .ln.y{{stroke:{YEL}}}
.node{{position:absolute;display:flex;flex-direction:column;justify-content:center;padding:0 26px;border-radius:14px}}
.person{{background:{PAPER};color:#08090a}}
.co{{background:#14231e;border:4px solid #3a4d45}}
.nv{{background:{YEL};color:#08090a;align-items:center}}
.nt{{font-family:'Anton',sans-serif;font-size:{58 if tall else 52}px;line-height:1;text-transform:uppercase;letter-spacing:.01em}}
.nv .nt{{font-size:{66 if tall else 64}px}}
.ns{{font-family:'Inter',sans-serif;font-weight:700;font-size:{30 if tall else 28}px;line-height:1.2;margin-top:14px;opacity:.85}} .co .ns{{color:{YEL};opacity:1}}
.edge{{position:absolute;font-family:'Inter',sans-serif;font-weight:700;font-size:{30 if tall else 28}px;color:{YEL};padding:6px 0;text-align:left}}
.means{{display:flex;align-items:center;gap:28px;margin-top:{70 if tall else 40}px;border-top:4px solid {YEL};padding-top:{22 if tall else 16}px}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 36}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{42 if tall else 40}px;line-height:1.15;color:{PAPER}}}
"""

def build(d, fmt):
    L.hero_quote = lambda dd, f: diagram(dd, f)
    h = L.build({**d, "layout": "quote", "quote": "", "attribution": ""}, fmt)
    end = h.index('<div class="spacer"></div>')
    h = h[:end] + means(d) + "\n  " + h[end:]
    assert 'class="means"' in h and 'lk-rest' in h and 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

def words(d):
    n = sum(L.words(d.get(k)) for k in ("kicker", "headline", "other_side", "means", "means_label"))
    for k in d["links"]:
        n += sum(L.words(k[x]) for x in ("who", "role", "co", "co_sub", "edge"))
    return n + 1  # NVIDIA

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/nvfam-tall.html").write_text(build(d, "tall")); Path("/tmp/nvfam-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = words(d)
    print("words (excl. brand/date/source/footer):", wc)
    if wc > 65:
        sys.exit(f"word count {wc} exceeds 65")
