#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): November 2026 advance retail sales — flat overall, gas stations down, most stores up (Dec 16, 2026).
Primary: Census Bureau Advance Monthly Retail Trade (MARTS), released 8:30 AM ET Wed Dec 16, 2026
  https://www.census.gov/retail/marts/www/marts_current.pdf  (Tables 1-2)
Context: BLS CPI Nov 2026 (https://www.bls.gov/news.release/cpi.nr0.htm).
Seasonally adjusted, NOT adjusted for price changes. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-november-retail-sales"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"
NEG, POS = SKY, YEL   # negatives blue (falling), positives yellow (rising)

# November % change from October, seasonally adjusted, not price-adjusted (Census MARTS Table 2)
BARS = [
    ("GAS STATIONS", -5.3),
    ("TOTAL RETAIL &amp; FOOD", 0.0),
    ("GENERAL MERCHANDISE", 0.0),
    ("RESTAURANTS &amp; BARS", +0.8),
    ("ONLINE / NONSTORE", +0.9),
    ("ELECTRONICS &amp; APPLIANCES", +1.1),
    ("CLOTHING", +1.8),
]
LO, HI = -6.0, 3.0
PLOT_W = 400
ZERO = PLOT_W * (-LO) / (HI - LO)
def px(v): return abs(v) * PLOT_W / (HI - LO)

rows = ""
for lab, v in BARS:
    w = max(px(v), 3)
    neg = v < 0
    left = ZERO - w if neg else ZERO
    col = NEG if neg else (MUTE if v == 0 else POS)
    val = ("0.0%" if v == 0 else f"{v:+.1f}%".replace("-", "&minus;"))
    if neg and w > 120:
        vstyle = f"left:{left+10:.1f}px;color:{INK}"
    elif neg:
        vstyle = f"right:{PLOT_W-left+8:.1f}px;color:{col}"
    else:
        vstyle = f"left:{left+w+8:.1f}px;color:{PAPER if v == 0 else col}"
    hl = " hl" if lab.startswith(("GAS", "TOTAL")) else ""
    rows += (f'<div class="crow{hl}"><div class="clab">{lab}</div><div class="plot">'
             f'<div class="cbar" style="left:{left:.1f}px;width:{w:.1f}px;background:{col}"></div>'
             f'<div class="cval" style="{vstyle}">{val}</div></div></div>')

html = wrap(f"""
<div class="footer"><span>Source: Census Bureau advance retail sales, Nov 2026 (seasonally adj., not adj. for prices); BLS CPI, Nov 2026 &middot; Whip illustration</span><span>Released 8:30 AM ET &middot; Wed Dec 16, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; MARKETS</span></div>
<div class="h1">HOLIDAY SALES FLAT. <span class="y">GAS DOWN, STORES UP.</span></div>
<div class="chart">
  <div class="ct">RETAIL SALES &middot; NOVEMBER % CHANGE FROM OCTOBER</div>
  <div class="rows"><div class="zero" style="left:{232+ZERO:.1f}px"></div>{rows}</div>
  <div class="cn">Advance estimate. Total change of 0.0% is within the margin of error (&plusmn;0.4%). Dollar sales, not adjusted for price changes.</div>
</div>
<div class="facts">
  <div class="row"><div class="big">$748.7B</div><div class="lab">NOVEMBER SALES<br><i>unchanged from Oct. (rev. +0.3%)</i></div></div>
  <div class="row"><div class="big">+0.7%</div><div class="lab">EX AUTOS &amp; GAS<br><i>November, from October</i></div></div>
  <div class="row"><div class="big r">+6.2%</div><div class="lab">FROM NOV. 2025<br><i>prices: CPI +3.7% over 12 months (BLS)</i></div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>$3.6B less</b> spent at gas stations as gas prices fell &middot; <b>$3.6B more</b> at other stores and restaurants &middot; figures are dollars, <b>not adjusted for prices</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 22% 62%,#4a0b1e 0%,#1f0c18 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:60px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.chart{{position:absolute;left:48px;top:206px;width:680px;height:396px;z-index:5;background:rgba(10,10,14,.88);border-top:4px solid {SKY};padding:14px 18px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.14em;color:{MUTE};margin-bottom:8px}}
.rows{{position:relative}}
.zero{{position:absolute;top:-4px;bottom:-4px;width:2px;background:{PAPER};opacity:.8;z-index:2}}
.crow{{display:flex;align-items:center;height:42px;gap:12px}}
.clab{{flex:0 0 220px;text-align:right;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.06em;color:#cfcbc1;line-height:1.1}}
.crow.hl .clab{{color:{PAPER};font-size:15px}}
.plot{{position:relative;width:{PLOT_W}px;height:32px}}
.cbar{{position:absolute;top:0;height:32px}}
.cval{{position:absolute;top:0;line-height:32px;font-family:'Anton',sans-serif;font-size:24px;white-space:nowrap;z-index:3}}
.cn{{margin-top:8px;font-family:'Inter',sans-serif;font-weight:600;font-size:13px;line-height:1.35;color:{MUTE}}}
.facts{{position:absolute;left:748px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:8px 20px;display:flex;flex-direction:column;justify-content:space-around}}
.row{{display:flex;align-items:center;gap:16px}}
.big{{flex:0 0 150px;white-space:nowrap;font-family:'Anton',sans-serif;font-size:42px;line-height:1;color:{YEL}}}
.big.r{{color:{RED}}}
.lab{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.06em;color:{PAPER};line-height:1.35}}
.lab i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:13px;letter-spacing:0;color:{MUTE}}}
.strip{{position:absolute;left:748px;right:48px;top:476px;height:126px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:16px;padding:10px 18px}}
.wt{{font-family:'Anton',sans-serif;font-size:28px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:700;font-size:16px;line-height:1.28;letter-spacing:-.01em;color:{PAPER}}}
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
    p = render(html); print(p, p.stat().st_size)
