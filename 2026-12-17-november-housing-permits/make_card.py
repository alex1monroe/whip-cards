#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): November 2026 building permits 1,191,000 SAAR, lowest since April 2020 (1,079,000).
Primary: Census Bureau New Residential Construction, November 2026 (CB26-201, Dec 17, 2026 8:30 AM ET): permits 1,191,000, -8.2% vs revised Oct 1,297,000,
-15.8% vs Nov 2025 1,414,000; starts 1,191,000 (-7.1% vs Oct); single-family permits 743,000. History: Census permits series via FRED PERMIT (Oct 2026 = 1,297 matches
the revised Census figure); last month at or below 1,191 was April 2020 (1,079). Does not post."""
import sys, csv
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "breaking-november-housing-permits"
rows=[(a,float(b)) for a,b in list(csv.reader(open(OUT/'permit-history-fred.csv')))[1:] if b not in ('.','') and a>='2019-01-01' and a<'2026-11-01']
rows.append(('2026-11-01',1191.0))
W,H=560,190; lo,hi=1000,1900
xs=lambda i: 10+i*(W-20)/(len(rows)-1); ys=lambda v: H-10-(v-lo)/(hi-lo)*(H-20)
pts=" ".join(f"{xs(i):.1f},{ys(v):.1f}" for i,(a,v) in enumerate(rows))
ia=[i for i,(a,v) in enumerate(rows) if a=='2020-04-01'][0]; il=len(rows)-1
yr=''.join(f'<text x="{xs(i):.0f}" y="{H+16}" class="ax">{a[:4]}</text>' for i,(a,v) in enumerate(rows) if a.endswith('-01-01') and a[:4] in ('2019','2021','2023','2025'))
grid=''.join(f'<line x1="0" x2="{W}" y1="{ys(v):.0f}" y2="{ys(v):.0f}" class="gr"/><text x="{W+6}" y="{ys(v)+4:.0f}" class="ax">{v/1000:.1f}M</text>' for v in (1200,1500,1800))
svg=f'''<svg width="{W+40}" height="{H+22}" viewBox="0 0 {W+40} {H+22}">{grid}
<line x1="0" x2="{W}" y1="{ys(1191):.0f}" y2="{ys(1191):.0f}" class="ref"/>
<polyline points="{pts}" fill="none" stroke="{YEL}" stroke-width="3.2" stroke-linejoin="round"/>
<circle cx="{xs(ia):.1f}" cy="{ys(1079):.1f}" r="6" fill="#16161b" stroke="{PAPER}" stroke-width="2.5"/>
<text x="{xs(ia)+12:.0f}" y="{ys(1079)+5:.0f}" class="lb">APR. 2020 &middot; 1.08M</text>
<circle cx="{xs(il):.1f}" cy="{ys(1191):.1f}" r="8" fill="{RED}"/>
<text x="{xs(il)-10:.0f}" y="{ys(1191)+26:.0f}" class="lb r" text-anchor="end">NOV. 2026 &middot; 1.19M</text>{yr}</svg>'''
html = wrap(f"""
<div class="footer"><span>Sources: Census Bureau, New Residential Construction, November 2026 (Dec. 17); Census permits series via FRED. Seasonally adjusted annual rates.</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; HOUSING &middot; NEW HOMES</span></div>
<div class="h1">HOME PERMITS FALL TO <span class="y">LOWEST PACE SINCE APRIL 2020</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">NOVEMBER, BY THE NUMBERS</div>
    <div class="big">1.19M</div>
    <div class="bc">homes authorized by permits, annual rate</div>
    <div class="rowx"><span class="k">VS. OCTOBER</span><span class="v r">&minus;8.2%</span></div>
    <div class="rowx"><span class="k">VS. NOV. 2025</span><span class="v r">&minus;15.8%</span></div>
    <div class="rowx"><span class="k">HOUSING STARTS</span><span class="v">1.19M &middot; &minus;7.1%</span></div>
  </div>
  <div class="chg">
    <div class="dh">BUILDING PERMITS, MONTHLY <span class="sub">2019&ndash;2026</span></div>
    {svg}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Permits are the first step before construction. Fewer permits now point to <b>fewer new homes</b> for buyers and renters down the road.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#5a3a06 0%,#2a1a08 44%,#09090b 84%)", YEL) + f"""
.h1{{font-size:50px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.big{{font-family:'Anton',sans-serif;font-size:76px;line-height:1;color:{YEL};margin-top:8px}}
.bc{{font-family:'Inter',sans-serif;font-weight:800;font-size:15px;color:{PAPER};margin:2px 0 10px}}
.rowx{{display:flex;justify-content:space-between;border-top:1px solid #34343c;padding:6px 0 5px;font-family:'Archivo Black',sans-serif}}
.rowx .k{{font-size:12px;letter-spacing:.1em;color:{MUTE}}} .rowx .v{{font-size:17px;color:{PAPER}}} .rowx .v.r{{color:{RED}}}
.ax{{font-family:'Archivo Black',sans-serif;font-size:11px;fill:{MUTE};letter-spacing:.06em}}
.gr{{stroke:#2c2c34;stroke-width:1}}
.ref{{stroke:{RED};stroke-width:1.5;stroke-dasharray:5 5}}
.lb{{font-family:'Archivo Black',sans-serif;font-size:13px;fill:{PAPER};letter-spacing:.06em}}
.lb.r{{fill:{RED}}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
