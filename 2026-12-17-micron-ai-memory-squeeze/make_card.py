#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Micron Q1 FY2027 revenue $63.61B (+366% YoY), 87.0% gross margin, HBM sold out for 2027, PC & smartphone shipments forecast to fall through 2027.
Primary: Micron Technology SEC Form 8-K Exhibit 99.1 (Dec. 17, 2026) and Q1 FY2027 Prepared Remarks PDF (Dec. 17, 2026). Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE

OUT = Path(__file__).resolve().parent
NAME = "breaking-micron-ai-memory-squeeze"

bars = [
    ("Q1 FY26", 13.64, "56.8% margin", "#52525b"),
    ("Q4 FY26", 54.23, "87.0% margin", "#eab308"),
    ("Q1 FY27", 63.61, "87.0% margin", RED),
]
W, H = 560, 196
max_v = 72.0
bar_w = 112
xs = [68, 224, 380]
y_base = 162

grid = "".join(
    f'<line x1="36" x2="{W-10}" y1="{y_base - v/max_v*132:.0f}" y2="{y_base - v/max_v*132:.0f}" class="gr"/>'
    f'<text x="30" y="{y_base - v/max_v*132 + 4:.0f}" class="ax" text-anchor="end">${v}B</text>'
    for v in (20, 40, 60)
)
bar_svg = []
for (lbl, val, sub, col), x in zip(bars, xs):
    bh = val / max_v * 132
    y = y_base - bh
    bar_svg.append(f'<rect x="{x}" y="{y:.1f}" width="{bar_w}" height="{bh:.1f}" rx="4" fill="{col}"/>')
    bar_svg.append(f'<text x="{x + bar_w/2:.1f}" y="{y - 9:.1f}" class="bv" text-anchor="middle">${val:.2f}B</text>')
    bar_svg.append(f'<text x="{x + bar_w/2:.1f}" y="{y_base + 18}" class="bl" text-anchor="middle">{lbl}</text>')
    bar_svg.append(f'<text x="{x + bar_w/2:.1f}" y="{y_base + 32}" class="bs" text-anchor="middle">{sub}</text>')

svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {grid}
  <line x1="36" x2="{W-10}" y1="{y_base}" y2="{y_base}" stroke="#52525b" stroke-width="1.5"/>
  {"".join(bar_svg)}
</svg>'''

html = wrap(f"""
<div class="footer"><span>Sources: Micron Technology SEC Form 8-K (Exhibit 99.1) and Q1 FY2027 Prepared Remarks, Dec. 17, 2026. Non-GAAP gross margins shown.</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH &amp; AI &middot; MEMORY CHIPS</span></div>
<div class="h1">MICRON SURGES <span class="y">366%</span> AS AI SQUEEZES PC &amp; PHONE SUPPLY</div>
<div class="panel">
  <div class="pen">
    <div class="sk">Q1 FISCAL 2027 &middot; SEC FORM 8-K</div>
    <div class="big">+366%</div>
    <div class="bc">revenue jump to $63.61B vs. $13.64B a year ago</div>
    <div class="rowx"><span class="k">GROSS MARGIN</span><span class="v y">87.0%</span></div>
    <div class="rowx"><span class="k">2027 HBM SUPPLY</span><span class="v r">SOLD OUT</span></div>
    <div class="rowx"><span class="k">PC &amp; PHONE UNITS</span><span class="v r">FALLING &rsquo;26&ndash;&rsquo;27</span></div>
  </div>
  <div class="chg">
    <div class="dh">QUARTERLY REVENUE <span class="sub">DRAM +10% &middot; NAND +20%+ IN Q1</span></div>
    {svg}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">AI data centers have booked Micron&rsquo;s 2027 high-bandwidth memory. Tighter supply through 2028 is weighing on consumer electronics, with Micron forecasting <b>lower PC and smartphone shipments</b> through 2027.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#4c1d95 0%,#1e1038 44%,#09090b 84%)", YEL) + f"""
.h1{{font-size:48px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};margin-left:8px;vertical-align:middle}}
.big{{font-family:'Anton',sans-serif;font-size:76px;line-height:1;color:{YEL};margin-top:8px}}
.bc{{font-family:'Inter',sans-serif;font-weight:800;font-size:14.5px;color:{PAPER};margin:2px 0 10px}}
.rowx{{display:flex;justify-content:space-between;border-top:1px solid #34343c;padding:6px 0 5px;font-family:'Archivo Black',sans-serif}}
.rowx .k{{font-size:11.5px;letter-spacing:.1em;color:{MUTE}}} .rowx .v{{font-size:16px;color:{PAPER}}} .rowx .v.r{{color:{RED}}} .rowx .v.y{{color:{YEL}}}
.ax{{font-family:'Archivo Black',sans-serif;font-size:10.5px;fill:{MUTE};letter-spacing:.04em}}
.gr{{stroke:#2c2c34;stroke-width:1}}
.bv{{font-family:'Anton',sans-serif;font-size:21px;fill:{PAPER};letter-spacing:.02em}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:12px;fill:{PAPER};letter-spacing:.08em}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:11px;fill:{MUTE}}}
""")

if __name__ == "__main__":
    render(OUT, NAME, html)
