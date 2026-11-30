#!/usr/bin/env python3
"""Lean v5 1-DAY face-off card for the Nov 30 @America Schumer vs. Van Hollen post.

Renders card.png (2440x3092) and card-16x9.png (3840x2160).
Uses /home/box/whip/templates/make_card_lean_v5.py. Chip has no dot
(NEW yellow, Congress white). Hero is the word 1 DAY plus
SECRET BALLOT — TUESDAY, with typographic name plates (no photos).
Does not post or schedule anything.
"""
import importlib.util
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(L)


def lockup_nodot(kicker):
    k = L.esc(kicker)
    first, _, rest = k.partition(" · ")
    rest_h = f'<span class="lk-rest">{rest}</span>' if rest else ""
    return f'<div class="lockup"><span class="lk-main">{first}</span>{rest_h}</div>'


L.lockup = lockup_nodot


def plates_html(d):
    cells = []
    for pl in d.get("plates") or []:
        cells.append(
            f'<div class="plate"><div class="pname">{L.esc(pl["name"])}</div>'
            f'<div class="prole">{L.esc(pl["role"])}</div></div>'
        )
    return f'<div class="plates">{"".join(cells)}</div>'


def hero_faceoff(d, fmt):
    g = d["gap"]
    sub = f'<div class="big-sub">{L.mark(g.get("big_sub") or "")}</div>'
    big = f'<div class="bigwrap"><div class="big">{L.mark(g["big"])}</div>{sub}</div>'
    plates = d.get("plates") or []
    if fmt == "wide" and len(plates) == 2:
        left = (
            f'<div class="plate"><div class="pname">{L.esc(plates[0]["name"])}</div>'
            f'<div class="prole">{L.esc(plates[0]["role"])}</div></div>'
        )
        right = (
            f'<div class="plate"><div class="pname">{L.esc(plates[1]["name"])}</div>'
            f'<div class="prole">{L.esc(plates[1]["role"])}</div></div>'
        )
        return f'<div class="hero faceoff wide">{left}{big}{right}</div>'
    return f'<div class="hero faceoff tall">{big}{plates_html(d)}</div>'


def extra(fmt):
    tall = fmt == "tall"
    if tall:
        return """
.hero.faceoff{margin-top:36px}
.hero.faceoff .big{font-family:'Anton',sans-serif;font-size:320px;line-height:.88;color:#ffcc00;letter-spacing:-.01em;margin-left:-4px}
.hero.faceoff .big .y{color:#ffcc00}
.hero.faceoff .big-sub{font-family:'Inter',sans-serif;font-weight:700;font-size:34px;line-height:1.25;color:#ffcc00;margin-top:16px;letter-spacing:.04em}
.plates{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:56px}
.plate{background:rgba(8,9,10,.92);border-top:8px solid #ffcc00;padding:28px 28px 24px}
.pname{font-family:'Inter',sans-serif;font-weight:800;font-size:40px;line-height:1.15;letter-spacing:-.015em;color:#f4f0e6}
.prole{font-family:'Anton',sans-serif;font-size:28px;letter-spacing:.08em;color:#9a968c;margin-top:12px;text-transform:uppercase}
.page{bottom:160px}
.other{margin-top:8px}
.footer{align-items:center}
.source,.footr{font-size:24px;white-space:nowrap}
"""
    return """
.headline{font-size:50px;max-width:1744px}
.hero.faceoff.wide{display:grid;grid-template-columns:1fr auto 1fr;align-items:stretch;gap:48px;margin-top:28px;flex:1}
.hero.faceoff .big{font-family:'Anton',sans-serif;font-size:260px;line-height:.88;color:#ffcc00;letter-spacing:-.01em;white-space:nowrap;text-align:center}
.hero.faceoff .big .y{color:#ffcc00}
.hero.faceoff .big-sub{font-family:'Inter',sans-serif;font-weight:700;font-size:30px;line-height:1.25;color:#ffcc00;margin-top:12px;letter-spacing:.04em;text-align:center;white-space:nowrap}
.hero.faceoff .bigwrap{text-align:center;padding-bottom:4px}
.plate{background:rgba(8,9,10,.92);border-top:8px solid #ffcc00;padding:28px 28px 24px;display:flex;flex-direction:column;justify-content:center}
.pname{font-family:'Inter',sans-serif;font-weight:800;font-size:40px;line-height:1.15;letter-spacing:-.015em;color:#f4f0e6}
.prole{font-family:'Anton',sans-serif;font-size:28px;letter-spacing:.08em;color:#9a968c;margin-top:12px;text-transform:uppercase}
.page{bottom:140px}
.other{margin-top:8px;max-width:1744px}
"""


def build(d, fmt):
    dd = dict(d)
    # Force a two-line headline on tall only; wide can sit on one line.
    if fmt == "wide":
        dd["headline"] = "Senate Democrats pick their *leader* tomorrow"
    h = L.build(dd, fmt)
    # Replace the default gap hero with the face-off.
    a = h.index('<div class="hero')
    b = h.index('<div class="spacer"></div>')
    h = h[:a] + hero_faceoff(d, fmt) + "\n  " + h[b:]
    # Drop leftover default gap CSS collisions by overriding after.
    assert "lk-rest" in h
    assert "lk-dot" not in h.split("</style>", 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)


def word_count(d):
    parts = [
        d.get("kicker"),
        d.get("headline"),
        (d.get("gap") or {}).get("big"),
        (d.get("gap") or {}).get("big_sub"),
        d.get("other_side"),
    ]
    for pl in d.get("plates") or []:
        parts += [pl.get("name"), pl.get("role")]
    return sum(L.words(p) for p in parts if p)


if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/schumer-vh-tall.html").write_text(build(d, "tall"))
        Path("/tmp/schumer-vh-wide.html").write_text(build(d, "wide"))
        print("wrote /tmp/schumer-vh-tall.html /tmp/schumer-vh-wide.html")
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = word_count(d)
    print("words (excl. brand/date/source/footer):", wc)
    if wc > 40:
        sys.exit(f"word count {wc} exceeds 40")
