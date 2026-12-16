#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): NAHB/Wells Fargo HMI, December 2026 = 24, lowest since April 2012 (Dec 16, 2026).
Primary: NAHB press release "Housing Market in Deep Freeze as 2027 Approaches", 10:00 AM ET Wed Dec 16, 2026
  https://www.nahb.org/news-and-economics/press-releases/2026/12/housing-market-in-deep-freeze-as-2027-approaches
  NAHB HMI tables (2026-12): t1 national/regional, t2 national history (copies in this folder).
Mortgage rate: Freddie Mac PMMS, week of Dec 10, 2026 (https://www.freddiemac.com/pmms). Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-builder-confidence-15yr-low"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"

# National HMI, seasonally adjusted, Jan 2011 - Dec 2026 (NAHB Table 2 history; Dec 2026 prelim from Table 1)
HMI = {
2011:[16,16,17,16,16,13,15,15,14,17,19,21], 2012:[25,28,28,24,28,29,35,37,40,41,45,47],
2013:[47,46,44,41,44,51,56,58,57,54,54,57], 2014:[56,46,46,46,45,49,53,55,59,54,58,58],
2015:[57,55,52,56,54,60,60,61,61,65,62,60], 2016:[61,58,58,58,58,60,58,59,65,63,63,69],
2017:[67,65,71,68,69,66,64,67,64,68,69,74], 2018:[72,71,70,68,70,68,68,67,67,68,60,56],
2019:[58,62,62,63,66,64,65,67,68,71,71,76], 2020:[75,74,72,30,37,58,72,78,83,85,90,86],
2021:[83,84,82,83,83,81,80,75,76,80,83,84], 2022:[83,81,79,77,69,67,55,49,46,38,33,31],
2023:[35,42,44,45,50,55,56,50,44,40,34,37], 2024:[44,48,51,51,45,43,41,39,41,43,46,46],
2025:[47,42,39,40,34,32,33,32,32,37,38,39], 2026:[37,37,38,34,37,36,34,35,32,29,25,24],
}
SER = [v for y in sorted(HMI) for v in HMI[y]]
N = len(SER)
W, H, PL, PR, PT, PB = 644, 296, 34, 14, 12, 24
def X(i): return PL + i * (W - PL - PR) / (N - 1)
def Y(v): return PT + (100 - v) * (H - PT - PB) / 100
pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(SER))
area = f"{X(0):.1f},{Y(0):.1f} " + pts + f" {X(N-1):.1f},{Y(0):.1f}"
grid = ""
for g in (0, 25, 50, 75, 100):
    dash = "" if g == 50 else ' stroke-dasharray="2 5"'
    op = ".55" if g == 50 else ".22"
    grid += f'<line x1="{PL}" x2="{W-PR}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="{PAPER}" stroke-opacity="{op}" stroke-width="1"{dash}/>'
    grid += f'<text x="{PL-6}" y="{Y(g)+4:.1f}" text-anchor="end" class="ax">{g}</text>'
years = ""
for y in (2011, 2014, 2017, 2020, 2023, 2026):
    i = (y - 2011) * 12
    years += f'<text x="{X(i):.1f}" y="{H-6}" text-anchor="{"start" if y==2011 else ("end" if y==2026 else "middle")}" class="ax">{y}</text>'
i_apr12 = 15; i_dec26 = N - 1; i_nov20 = (2020 - 2011) * 12 + 10
svg = f"""<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY}" stop-opacity=".35"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/></linearGradient></defs>
{grid}{years}
<text x="{W-PR}" y="{Y(50)-7:.1f}" text-anchor="end" class="lab50">50 = NEUTRAL</text>
<polygon points="{area}" fill="url(#fa)"/>
<polyline points="{pts}" fill="none" stroke="{SKY}" stroke-width="3" stroke-linejoin="round"/>
<line x1="{X(i_apr12):.1f}" x2="{X(i_dec26):.1f}" y1="{Y(24):.1f}" y2="{Y(24):.1f}" stroke="{YEL}" stroke-width="2" stroke-dasharray="6 5"/>
<circle cx="{X(i_apr12):.1f}" cy="{Y(24):.1f}" r="6" fill="{YEL}"/>
<text x="{X(i_apr12)+10:.1f}" y="{Y(24)+22:.1f}" class="pt">APR. 2012: 24</text>
<circle cx="{X(i_nov20):.1f}" cy="{Y(90):.1f}" r="5" fill="{PAPER}"/>
<text x="{X(i_nov20)+10:.1f}" y="{Y(90)+5:.1f}" class="pk">NOV. 2020: 90 (RECORD HIGH)</text>
<circle cx="{X(i_dec26):.1f}" cy="{Y(24):.1f}" r="9" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>
<text x="{X(i_dec26)-14:.1f}" y="{Y(24)+30:.1f}" text-anchor="end" class="pt r">DEC. 2026: 24</text>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Source: NAHB/Wells Fargo Housing Market Index, Dec 2026 (seasonally adj.; Dec. preliminary); Freddie Mac PMMS, Dec 10, 2026 &middot; Whip illustration</span><span>Released 10:00 AM ET &middot; Wed Dec 16, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; HOUSING</span></div>
<div class="h1">BUILDER CONFIDENCE: <span class="y">LOWEST SINCE 2012.</span></div>
<div class="chart">
  <div class="ct">BUILDER CONFIDENCE INDEX (NAHB/WELLS FARGO) &middot; 2011&ndash;2026</div>
  {svg}
  <div class="comp"><span>DEC. PARTS:</span> CURRENT SALES <b>26</b> <i>(&minus;2)</i> &middot; NEXT 6 MONTHS <b>30</b> <i>(even)</i> &middot; BUYER TRAFFIC <b>16</b> <i>(even)</i></div>
</div>
<div class="facts">
  <div class="row"><div class="big r">24</div><div class="lab">DECEMBER INDEX<br><i>from 25 in Nov.; 4th straight drop</i></div></div>
  <div class="row"><div class="big">7%</div><div class="lab">AVERAGE PRICE CUT<br><i>largest since Dec. 2022; 42% of builders cut</i></div></div>
  <div class="row"><div class="big">7.23%</div><div class="lab">30-YR MORTGAGE<br><i>Freddie Mac avg., week of Dec. 10; 6.22% a year ago</i></div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>64%</b> of builders offer incentives &middot; buyer traffic <b>16</b>, tied for a 15-year low (ex-2020) &middot; Nov. housing starts: <b>Thu. 8:30 AM ET</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 22% 62%,#0b2a4a 0%,#0c1422 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:60px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.chart{{position:absolute;left:48px;top:206px;width:680px;height:396px;z-index:5;background:rgba(10,10,14,.88);border-top:4px solid {SKY};padding:12px 18px 10px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:4px}}
svg .ax{{font-family:'Inter',sans-serif;font-weight:600;font-size:12px;fill:{MUTE}}}
svg .lab50{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.08em;fill:#cfcbc1}}
svg .pt{{font-family:'Anton',sans-serif;font-size:22px;fill:{YEL}}}
svg .pt.r{{fill:{RED}}}
svg .pk{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.06em;fill:{PAPER}}}
.comp{{margin-top:4px;border-top:1px solid #26262c;padding-top:6px;font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.04em;color:{PAPER};white-space:nowrap}}
.comp span{{color:{MUTE}}} .comp b{{font-family:'Anton',sans-serif;font-weight:400;font-size:22px;color:{YEL};letter-spacing:0}}
.comp i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:12px;color:{MUTE};letter-spacing:0}}
.facts{{position:absolute;left:748px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:8px 20px;display:flex;flex-direction:column;justify-content:space-around}}
.row{{display:flex;align-items:center;gap:16px}}
.big{{flex:0 0 120px;white-space:nowrap;font-family:'Anton',sans-serif;font-size:42px;line-height:1;color:{YEL}}}
.big.r{{color:{RED}}}
.lab{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.06em;color:{PAPER};line-height:1.35}}
.lab i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:13px;letter-spacing:0;color:{MUTE}}}
.strip{{position:absolute;left:748px;right:48px;top:476px;height:126px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:16px;padding:10px 18px}}
.wt{{font-family:'Anton',sans-serif;font-size:28px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.28;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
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
    assert SER[-1] == 24 and SER[-2] == 25 and SER[15] == 24
    assert min(SER[16:]) >= 24  # nothing below 24 since Apr 2012
    p = render(html); print(p, p.stat().st_size)
