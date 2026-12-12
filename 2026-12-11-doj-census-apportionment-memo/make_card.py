#!/usr/bin/env python3
"""BREAKING card (v4, 16:9, 1600x900): DOJ Office of Legal Counsel withdrew its May 16, 1988 memo on applying the
14th Amendment Apportionment Clause to illegal aliens (Dec 11, 2026). The 1988 memo had advised they must be counted
for apportionment. AAG T. Elliot Gaiser: "you should not continue to rely upon the 1988 Memorandum as reflecting the
current views of this Office" (Reuters). Next census 2030. Copy-build of ../2026-12-11-aca-marketplace-outage/make_card.py
(v4base). No seat estimates. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-doj-census-apportionment-memo"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# Vertical timeline: 1988 memo (gray) -> Dec 11, 2026 withdrawn (red) -> 2030 census (yellow).
def node(y, color, year, label, sub, struck=False, sub2=''):
    sub2 = f'<text x="232" y="{y+22}" class="ts" fill="#c8c4ba">{sub2}</text>' if sub2 else ''
    strike = f'<line x1="96" y1="{y+2}" x2="196" y2="{y-34}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>' if struck else ""
    return f"""
<circle cx="44" cy="{y-14}" r="16" fill="{color}"/>
<text x="84" y="{y}" class="ty" fill="{color if not struck else '#77746c'}">{year}</text>{strike}
<text x="232" y="{y-22}" class="tl" fill="{PAPER}">{label}</text>
<text x="232" y="{y+2}" class="ts" fill="#c8c4ba">{sub}</text>{sub2}"""
svg = f"""<svg width="470" height="330" viewBox="0 0 470 330">
<line x1="44" y1="50" x2="44" y2="270" stroke="#3a3a40" stroke-width="6"/>
{node(64, '#77746c', '1988', 'OLC MEMO', 'Count immigrants here', struck=True, sub2='illegally for seats')}
{node(170, RED, 'DEC. 11', 'WITHDRAWN', 'DOJ, 2026')}
{node(276, YEL, '2030', 'NEXT CENSUS', 'Sets House seats per state')}
</svg>"""

html = wrap(f"""
<div class="footer"><span>Source: DOJ Office of Legal Counsel, Dec. 11, 2026; Reuters</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">CENSUS &middot; HOUSE SEATS</span></div>
<div class="left">
  <div class="h1">DOJ DROPS 1988<br><span class="y">CENSUS MEMO</span></div>
  <div class="other"><span class="ok">14TH AMENDMENT</span>&ldquo;the whole number of persons in each State&rdquo;</div>
</div>
<div class="panel">
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">DOJ no longer backs counting immigrants here illegally for House seats. Lawsuits could follow when the Census Bureau acts.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0f12 0%,#1c0b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tag .tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:640px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:94px;line-height:1.02;color:{PAPER};letter-spacing:.01em;margin-left:-3px}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.25;color:{PAPER};margin-top:26px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.ok{{display:block;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{YEL};margin-bottom:4px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:22px 0 0;box-sizing:border-box}}
.ty{{font-family:'Anton',sans-serif;font-size:46px}}
svg .tl{{font-family:'Archivo Black',sans-serif;font-size:20px;letter-spacing:.08em}}
.ts{{font-family:'Inter',sans-serif;font-weight:700;font-size:16px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    # 1200x675 CSS layout at 4/3 scale -> 1600x900 PNG
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1.3333333", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    out_html.unlink()
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
