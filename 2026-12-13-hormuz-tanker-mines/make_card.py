#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Iran's IRGC navy says five tankers hit naval mines and caught fire in the Strait of Hormuz since early
Sun Dec 13, 2026, some despite U.S. military air escort (two statements, via Reuters; Reuters could not independently verify; no ships named).
Named areas: eastern part of the strait; north of Ghannam Island (off Oman's Musandam); north of Qeshm Island.
Other side: CENTCOM commander Adm. Brad Cooper, video on @CENTCOM Thu Dec 10: primary transit routes "remain clear of sea mines".
What this means: EIA, 1H25 (pre-war): Hormuz oil flows = about 20% of global petroleum liquids consumption.
Map is a stylized, approximate illustration; marker positions are approximate areas named by the IRGC, not confirmed locations.
Copy-build of ../2026-12-10-house-iran-war-powers/make_card.py (v4base). Illustration only. Does not post. See sources.md."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-hormuz-tanker-mines"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

def marker(x, y, label, lx, ly, anchor="start"):
    return f"""<g><circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3" opacity=".9"/>
<circle cx="{x}" cy="{y}" r="7" fill="{RED}"/><circle cx="{x}" cy="{y}" r="2.6" fill="{YEL}"/>
<text x="{lx}" y="{ly}" text-anchor="{anchor}" class="ml">{label}</text></g>"""

MAP = f"""<svg viewBox="0 0 470 300" width="470" height="300" xmlns="http://www.w3.org/2000/svg">
<style>.ln{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.18em;fill:#6f6a60}}
.wn{{font-family:'Inter',sans-serif;font-weight:700;font-style:italic;font-size:12px;letter-spacing:.06em;fill:#4f7fa0}}
.il{{font-family:'Inter',sans-serif;font-weight:700;font-size:11.5px;fill:#b9b4a8}}
.ml{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.06em;fill:{YEL}}}</style>
<rect width="470" height="300" fill="#0b1a26"/>
<!-- Iran (north shore) -->
<path d="M0,0 H470 V196 L430,178 L392,150 L360,104 L322,74 L282,58 L246,62 L200,80 L150,94 L90,108 L0,126 Z" fill="#2a2620" stroke="#4a443a" stroke-width="1.5"/>
<!-- Qeshm Island -->
<path d="M150,112 L190,100 L238,86 L262,84 L258,96 L226,108 L182,120 L154,124 Z" fill="#2a2620" stroke="#4a443a" stroke-width="1.5"/>
<!-- Oman Musandam + UAE (south shore) -->
<path d="M0,300 V262 L90,252 L170,238 L230,214 L262,186 L280,160 L292,142 L302,146 L304,170 L314,196 L326,232 L344,270 L360,300 Z" fill="#2a2620" stroke="#4a443a" stroke-width="1.5"/>
<!-- Ghannam Island -->
<ellipse cx="300" cy="136" rx="7" ry="4.5" fill="#2a2620" stroke="#4a443a" stroke-width="1.5"/>
<text x="40" y="40" class="ln">IRAN</text>
<text x="200" y="285" class="ln">OMAN (MUSANDAM)</text>
<text x="40" y="200" class="wn">PERSIAN GULF</text>
<text x="404" y="270" text-anchor="middle" class="wn">GULF OF OMAN</text>
<text x="398" y="236" text-anchor="middle" class="wn" font-size="11">STRAIT OF HORMUZ</text>
<text x="170" y="138" class="il">Qeshm I.</text>
<text x="250" y="139" class="il">Ghannam I.</text>
{marker(208, 90, "N. OF QESHM", 208, 64, "middle")}
{marker(306, 112, "N. OF GHANNAM", 306, 86, "middle")}
{marker(378, 158, "EASTERN STRAIT", 378, 196, "middle")}
</svg>"""

TANKER = """<svg viewBox="0 0 64 30" width="58" height="27"><path d="M2,16 H62 L56,27 H8 Z" fill="#f4f0e6"/><rect x="44" y="7" width="10" height="9" fill="#f4f0e6"/>
<path d="M22,15 C20,8 26,6 25,1 C31,5 33,10 30,15 Z" fill="#ff2d2a"/><path d="M24,15 C24,11 27,10 27,7 C30,10 30,13 28,15 Z" fill="#ffcc00"/></svg>"""

html = wrap(f"""
<div class="footer"><span>Source: IRGC statements via Reuters (unverified), Dec. 13, 2026; CENTCOM, Dec. 10; EIA (2025 data). Map approximate.</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">IRAN &middot; STRAIT OF HORMUZ</span></div>
<div class="left">
  <div class="h1">IRAN SAYS FIVE<br>TANKERS HIT MINES<br><span class="y">IN HORMUZ</span></div>
  <div class="tankers">{TANKER * 5}<span class="tk">IRGC CLAIM &middot; UNVERIFIED</span></div>
  <div class="sub">Revolutionary Guards say some were under U.S. air escort. Reuters could not verify it. No ships named.</div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>CENTCOM, Thursday: lanes &ldquo;remain clear of sea mines.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">AREAS THE IRGC NAMED (APPROXIMATE)</div>
  {MAP}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Before the war, about 1 in 5 barrels of the world&rsquo;s oil use passed through this strait (EIA).</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:124px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.tankers{{display:flex;align-items:center;gap:8px;margin-top:10px}}
.tk{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.14em;color:{RED};margin-left:8px}}
.sub{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.25;color:{PAPER};margin-top:12px;width:540px}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:18px;line-height:1.25;color:{PAPER};margin-top:10px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:96px;width:510px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 20px 0;box-sizing:border-box}}
.panel svg{{display:block;margin:0 auto}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:10px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
