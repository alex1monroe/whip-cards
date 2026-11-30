#!/usr/bin/env python3
"""Lean v5 UPDATE card: CENTCOM (Nov. 29, 2026) said U.S. forces destroyed an IRGC unmanned
surface vessel in the Strait of Hormuz before any sea mines were laid, and that primary transit
routes remain clear. Reuters (via NTD reprint, 11:58 p.m. ET Nov. 29) restated the claim but
could not verify the video's exact location or date, so the map marks no strike point.
Other side: Iranian Army, via Tasnim (Nov. 29), said a U.S. drone hit a fishing boat off Sirik
County; the link to this strike is unconfirmed.
Copy-build of ../2026-11-30-iran-rezaei-data-centers/make_card.py (What-this-means strip),
swapping the quote hero for a wordless-style stylized Hormuz map (Whip illustration, no photos,
no pinpoint). Two-tone chip, no dot (UPDATE yellow / NATIONAL SECURITY NEWS white).
Renders card.png (2440x3092) + card-16x9.png (3840x2160). Does not post or schedule anything."""
import importlib.util, json, sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else Path(__file__).resolve().parent
spec_ = importlib.util.spec_from_file_location("lean", "/home/box/whip/templates/make_card_lean_v5.py")
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)
YEL, PAPER, MUTE = L.YEL, L.PAPER, L.MUTE
LAND = "#16241f"
LAND_STROKE = "#3a4d45"
WATER = "#0b1210"
WATER_EDGE = "#1c2e28"


def hormuz_svg():
    # Stylized north-up locator, not a surveyed chart. No strike pinpoint:
    # Reuters could not verify the video's exact location.
    # viewBox 0 0 860 520. Water is the framed field; land in two masses.
    # Iran's coast drops toward the narrows; Musandam juts north from Oman.
    iran = (
        "M16,16 H844 V200 "
        "C800,188 770,200 745,230 "
        "C720,258 700,278 670,292 "
        "C640,306 615,322 585,328 "
        "C555,334 528,328 505,312 "
        "C470,290 430,268 385,255 "
        "C330,240 270,238 205,245 "
        "C130,254 70,248 16,228 Z"
    )
    arabia = (
        "M16,504 H844 V400 "
        "C800,412 760,418 725,405 "
        "C690,392 668,365 652,338 "
        "C640,318 628,298 612,288 "
        "C596,278 582,286 576,308 "
        "C568,338 548,365 520,382 "
        "C480,402 425,412 355,412 "
        "C280,412 190,418 110,414 "
        "C60,412 16,408 16,408 Z"
    )
    # Yellow highlight along the narrows only (a channel, not a target X)
    channel = "M500,322 C530,334 565,336 600,324 C630,314 652,300 675,285"
    return f'''<svg class="map" viewBox="0 0 860 520" aria-hidden="true">
  <rect x="8" y="8" width="844" height="504" rx="18" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="4"/>
  <path d="{iran}" fill="{LAND}" stroke="{LAND_STROKE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="{arabia}" fill="{LAND}" stroke="{LAND_STROKE}" stroke-width="5" stroke-linejoin="round"/>
  <path d="{channel}" fill="none" stroke="{YEL}" stroke-width="16" stroke-linecap="round" opacity=".95"/>
  <path d="{channel}" fill="none" stroke="{WATER}" stroke-width="6" stroke-linecap="round" opacity=".45"/>
  <text x="430" y="115" text-anchor="middle" fill="{PAPER}" font-family="Anton, sans-serif" font-size="44" letter-spacing=".14em">IRAN</text>
  <text x="250" y="460" text-anchor="middle" fill="{PAPER}" font-family="Anton, sans-serif" font-size="34" letter-spacing=".12em">UAE</text>
  <text x="760" y="460" text-anchor="middle" fill="{PAPER}" font-family="Anton, sans-serif" font-size="34" letter-spacing=".12em">OMAN</text>
  <text x="250" y="330" text-anchor="middle" fill="{MUTE}" font-family="Inter, sans-serif" font-weight="700" font-size="22" letter-spacing=".10em">PERSIAN GULF</text>
  <text x="790" y="300" text-anchor="middle" fill="{MUTE}" font-family="Inter, sans-serif" font-weight="700" font-size="20" letter-spacing=".08em">GULF OF</text>
  <text x="790" y="324" text-anchor="middle" fill="{MUTE}" font-family="Inter, sans-serif" font-weight="700" font-size="20" letter-spacing=".08em">OMAN</text>
  <text x="590" y="250" text-anchor="middle" fill="{YEL}" font-family="Anton, sans-serif" font-size="26" letter-spacing=".08em">STRAIT OF HORMUZ</text>
</svg>'''


def means(d):
    lab = L.esc(d["means_label"]).replace(" ", "<br>", 1)
    body = L.esc(d["means"])
    # Break after "laid." only (not after "Nov.") so the mines clause stays on one line.
    needle = "laid. "
    if needle in d["means"]:
        a, _, b = d["means"].partition(needle)
        body = f"{L.esc(a)}laid.<br>{L.esc(b)}"
    return f'<div class="means"><div class="mlab">{lab}</div><div class="mtxt">{body}</div></div>'


def other(d):
    # Keep "link unconfirmed." on its own line so it does not orphan a single word.
    s = d["other_side"]
    if ";" in s:
        left, _, right = s.partition(";")
        body = f"{L.esc(left.strip())};<br>{L.esc(right.strip())}"
    else:
        body = L.esc(s)
    if body.startswith("Iranian Army:"):
        body = "<b>Iranian Army:</b>" + body[len("Iranian Army:"):]
    return f'<div class="other">{body}</div>'


def extra(fmt):
    tall = fmt == "tall"
    if tall:
        map_pos = "margin-top:36px;position:relative;z-index:2"
        means_pos = "margin-top:28px;max-width:1076px"
        other_pos = "margin-top:22px"
        hl = "68px;max-width:1076px"
        map_w, map_m = "1076px", "0 auto"
    else:
        # Map sits on the right under the headline; means + other stay left and
        # do not run under the map. Spacer clears the map before the footer.
        map_pos = "position:absolute;right:64px;top:188px;margin:0;z-index:2;width:920px"
        means_pos = "margin-top:28px;max-width:820px;position:relative;z-index:3"
        other_pos = "margin-top:18px;max-width:820px;width:auto"
        hl = "56px;max-width:980px"
        map_w, map_m = "920px", "0"
    return f"""
.headline{{font-size:{hl};line-height:1.04}}
.hero.mapwrap{{{map_pos}}}
.map{{width:{map_w};height:auto;display:block;margin:{map_m}}}
.means{{display:flex;align-items:flex-start;gap:28px;border-top:4px solid {YEL};padding-top:16px;{means_pos}}}
.mlab{{font-family:'Anton',sans-serif;font-size:{40 if tall else 34}px;line-height:.95;color:{YEL};text-transform:uppercase;flex:0 0 auto;padding-top:4px}}
.mtxt{{font-family:'Inter',sans-serif;font-weight:700;font-size:{38 if tall else 36}px;line-height:1.15;color:{PAPER}}}
.other{{{other_pos}}}
"""


def build(d, fmt):
    h = L.build({**d, "layout": "quote", "quote": "x", "attribution": "x"}, fmt)
    a = h.index('<div class="hero quote">')
    b = h.index('<div class="spacer"></div>')
    hero = f'<div class="hero mapwrap">{hormuz_svg()}</div>\n  '
    h = h[:a] + hero + means(d) + "\n  " + h[b:]
    # Replace the default one-line other_side with a clean two-line version
    start = h.index('<div class="other')
    end = h.index('</div>', start) + len('</div>')
    h = h[:start] + other(d) + h[end:]
    assert 'class="means"' in h and 'lk-rest' in h
    assert 'lk-dot' not in h.split('</style>', 1)[1]
    assert 'qtext' not in h.split('</style>', 1)[1]
    return h.replace("</style>", extra(fmt) + "</style>", 1)


def words(d):
    parts = [d["headline"], d["other_side"], d["means"], d["means_label"]]
    return sum(L.words(p) for p in parts)


if __name__ == "__main__":
    d = json.loads((OUT / "card.json").read_text())
    if "--debug" in sys.argv:
        Path("/tmp/hormuz-tall.html").write_text(build(d, "tall"))
        Path("/tmp/hormuz-wide.html").write_text(build(d, "wide"))
    print(L.chrome(build(d, "tall"), OUT / "card.png", *L.SIZES["tall"]))
    print(L.chrome(build(d, "wide"), OUT / "card-16x9.png", *L.SIZES["wide"]))
    wc = words(d)
    print("words (excl. brand/date/source/footer/kicker):", wc)
    if wc > 44:
        sys.exit(f"word count {wc} exceeds 44")
