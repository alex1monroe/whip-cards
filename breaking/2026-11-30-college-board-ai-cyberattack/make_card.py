#!/usr/bin/env python3
"""Lean v5 BREAKING card: College Board possible AI-assisted cyberattack (security update Nov. 27, updated Nov. 29, 2026).
Hero: status board (what was hit vs. what wasn't), only College Board-verified items: new account creation disabled,
CSS Profile temporarily unavailable, "no evidence of improper access to our repository of test scores and content".
Adapted from ../2026-11-30-iran-rezaei-data-centers/make_card.py (What-this-means strip) on
/home/box/whip/templates/make_card_lean_v5.py. Two-tone chip, no dot (BREAKING yellow / EDUCATION NEWS white).
Wordless SVG icons (pause bars, shield check) = Whip illustration. Renders card.png (2440x3092) + card-16x9.png (3840x2160).
Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER, MUTE = L.YEL, L.PAPER, L.MUTE

def icon(kind):
    if kind == "pause":
        return (f'<svg class="ic" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44" fill="none" stroke="{YEL}" stroke-width="8"/>'
                f'<rect x="34" y="30" width="11" height="40" rx="3" fill="{YEL}"/><rect x="55" y="30" width="11" height="40" rx="3" fill="{YEL}"/></svg>')
    return (f'<svg class="ic" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 6 L88 20 V48 C88 72 70 88 50 95 C30 88 12 72 12 48 V20 Z" fill="none" stroke="{PAPER}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M32 50 L45 63 L69 38" fill="none" stroke="{PAPER}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def board(d):
    rows = "".join(
        f'<div class="row {r["icon"]}">{icon(r["icon"])}<div class="lab">{L.esc(r["label"])}</div>'
        f'<div class="st">{L.esc(r["status"])}</div></div>' for r in d["rows"])
    return f'<div class="hero board">{rows}</div>'

def means(d):
    lab = L.esc(d["means_label"]).replace(" ", "<br>", 1)
    return f'<div class="means"><div class="mlab">{lab}</div><div class="mtxt">{L.esc(d["means"])}</div></div>'

def extra(fmt):
    tall = fmt == "tall"
    return f"""
.headline{{font-size:{92 if tall else 70}px;line-height:1.02;letter-spacing:-.025em;max-width:{1076 if tall else 1700}px}}
.hero.board{{margin-top:{70 if tall else 28}px;display:flex;flex-direction:{'column' if tall else 'row'};gap:{30 if tall else 40}px;max-width:{1076 if tall else 1744}px}}
.hero.board .row{{{'' if tall else 'flex:1;grid-template-columns:1fr;row-gap:14px;align-content:start'}}}
.row{{display:grid;grid-template-columns:{110 if tall else 86}px 1fr;column-gap:30px;align-items:center;border-top:3px solid #2c3b35;padding-top:{26 if tall else 16}px}}
.row .ic{{width:{110 if tall else 80}px;height:{110 if tall else 80}px;{'grid-row:span 2' if tall else ''}}}
.lab{{font-family:'Inter',sans-serif;font-weight:700;font-size:{40 if tall else 34}px;color:#d8d4ca;line-height:1.1}}
.st{{font-family:'Anton',sans-serif;font-size:{108 if tall else 88}px;line-height:1;letter-spacing:.005em;color:{YEL};margin-top:6px}}
.row.shield .st{{color:{PAPER};font-size:{84 if tall else 88}px}}
.means{{display:flex;align-items:center;gap:28px;margin-top:{44 if tall else 18}px;border-top:4px solid {YEL};padding-top:{22 if tall else 14}px}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 34}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto}}

.other{{{'' if tall else 'margin-top:22px'}}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{44 if tall else 38}px;line-height:1.15;color:{PAPER}}}
"""

def build(d, fmt):
    dd = {**d, "layout": "quote", "quote": "Q", "attribution": "A"}
    h = L.build(dd, fmt)
    q = L.hero_quote(dd, fmt)
    assert q in h
    h = h.replace(q, board(d), 1)
    end = h.index('<div class="spacer"></div>')
    h = h[:end] + means(d) + "\n  " + h[end:]
    assert 'class="means"' in h and 'lk-rest' in h and 'lk-dot' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)

def words(d):
    n = sum(L.words(d[k]) for k in ("kicker", "headline", "other_side", "means", "means_label"))
    return n + sum(L.words(r["label"]) + L.words(r["status"]) for r in d["rows"])

if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    print("words (excl. brand/date/source/footer):", words(d))
