#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): AI attacks hit unemployment systems in at least 17 states over six days; at least 7 took portals offline.
Sources: AP (apnews.com/article/unemployment-systems-offline-cyberattacks-dcaa6e2515043c3442e8b0be5e305b6e) - a government official;
state officials told on Labor Dept call Wednesday. Washington Post (washingtonpost.com/business/2026/12/09/unemployment-sites-multiple-states-blocked-by-major-cyberattacks/)
- TX, NJ, KS, WI, MD unemployment websites indicated offline. Labor Dept did not immediately comment; link to other AI hacks unclear.
Copy-build of ../2026-12-09-senate-funding-package-fails/make_card.py (v4base). Two-tone chip, no dot.
Tile map: only the 5 WaPo-confirmed states are highlighted; all other states one neutral tone (no implication). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-state-unemployment-portals-ai-attacks"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
GRID = [
    "AK . . . . . . . . . ME",
    ". . . . . WI . . . VT NH",
    "WA ID MT ND MN IL MI . NY MA .",
    "OR NV WY SD IA IN OH PA NJ CT RI",
    "CA UT CO NE MO KY WV VA MD DE .",
    ". AZ NM KS AR TN NC SC DC . .",
    ". . . OK LA MS AL GA . . .",
    "HI . . TX . . . . FL . .",
]
OFF = {"TX", "NJ", "KS", "WI", "MD"}
T, G = 34, 4
tiles = []
for r, row in enumerate(GRID):
    for c, s in enumerate(row.split()):
        if s == ".": continue
        cls = "t off" if s in OFF else "t"
        tiles.append(f'<div class="{cls}" style="left:{c*(T+G)}px;top:{r*(T+G)}px">{s}</div>')
MAPW, MAPH = 11*(T+G)-G, 8*(T+G)-G

html = wrap(f"""
<div class="footer"><span>Source: AP, Washington Post &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">INFRASTRUCTURE</span></div>
<div class="left">
  <div class="h1">AI ATTACKS KNOCK<br><span class="y">JOBLESS PORTALS<br>OFFLINE</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>Labor Dept: no comment yet.<br>Link to other AI hacks unclear.</div>
</div>
<div class="panel">
  <div class="lg"><span class="big">17+</span><span class="lt">STATES HIT</span><span class="sep">&middot;</span><span class="big r">7+</span><span class="lt">OFFLINE</span></div>
  <div class="map" style="width:{MAPW}px;height:{MAPH}px">{''.join(tiles)}
    <div class="key"><span class="sw"></span>OFFLINE (CONFIRMED SITES)<br><span class="sw g"></span>OTHER STATES NOT NAMED</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Laid-off workers in some states can&rsquo;t file claims online right now.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#0d2a4a 0%,#0b1426 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:130px;width:620px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:70px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:100px;width:480px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 23px 0;box-sizing:border-box}}
.lg{{display:flex;align-items:baseline;gap:8px}}
.big{{font-family:'Anton',sans-serif;font-size:40px;line-height:1;color:{YEL}}}
.big.r{{color:{RED}}}
.lt{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER}}}
.sep{{font-family:'Archivo Black',sans-serif;font-size:22px;color:{MUTE};margin:0 6px}}
.map{{position:relative;margin-top:10px}}
.t{{position:absolute;width:{T}px;height:{T}px;background:#2a2a30;color:#77746c;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.04em;display:flex;align-items:center;justify-content:center}}
.t.off{{background:{RED};color:{PAPER};font-size:12px;box-shadow:0 0 14px rgba(255,45,42,.55)}}
.key{{position:absolute;left:52px;top:0;line-height:17px;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{PAPER}}}
.sw{{width:12px;height:12px;background:{RED};display:inline-block;margin-right:8px;vertical-align:-1px}}
.sw.g{{background:#2a2a30}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:114px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:34px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")

def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    out_html.unlink()
    return png

if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
