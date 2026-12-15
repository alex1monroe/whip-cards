#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): November 2026 PPI — gasoline fell, circuit boards & modules surged (Dec 15, 2026).
Primary source only: BLS PPI news release, Nov 2026, released 8:30 AM ET Tue Dec 15, 2026
  https://www.bls.gov/news.release/ppi.nr0.htm
All monthly figures seasonally adjusted, Nov vs Oct. No cause asserted. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-november-ppi"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"
NEG, POS = SKY, YEL   # negatives blue (falling), positives yellow (rising)

# November % change, seasonally adjusted (BLS PPI release)
BARS = [
    ("GASOLINE", -15.6),
    ("ENERGY", -6.8),
    ("FOODS", -0.8),
    ("OVERALL PPI", -0.1),
    ("SERVICES", +0.5),
    ("CIRCUIT BOARDS &amp; MODULES", +31.2),
]
LO, HI = -16.0, 32.0          # axis domain (pct pts)
PLOT_W = 400                  # px for bar area
ZERO = PLOT_W * (-LO) / (HI - LO)
def px(v): return abs(v) * PLOT_W / (HI - LO)

rows = ""
for lab, v in BARS:
    w = max(px(v), 3)
    neg = v < 0
    left = ZERO - w if neg else ZERO
    col = NEG if neg else POS
    val = f"{v:+.1f}%".replace("-", "&minus;")
    # value label sits outside the bar end; for big negatives it would hit the label column, so put it inside
    if neg and w > 120:
        vstyle = f"left:{left+10:.1f}px;color:{INK}"
    elif neg:
        vstyle = f"right:{PLOT_W-left+8:.1f}px;color:{col}"
    elif w > 120:
        vstyle = f"right:{PLOT_W-(left+w)+10:.1f}px;color:{INK}"
    else:
        vstyle = f"left:{left+w+8:.1f}px;color:{col}"
    hl = " hl" if "CIRCUIT" in lab or "GASOLINE" in lab else ""
    rows += (f'<div class="crow{hl}"><div class="clab">{lab}</div><div class="plot">'
             f'<div class="cbar" style="left:{left:.1f}px;width:{w:.1f}px;background:{col}"></div>'
             f'<div class="cval" style="{vstyle}">{val}</div></div></div>')

html = wrap(f"""
<div class="footer"><span>Source: BLS Producer Price Index, Nov 2026 (seasonally adjusted) &middot; Whip illustration</span><span>Released 8:30 AM ET &middot; Tue Dec 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; PRICES</span></div>
<div class="h1">GAS FELL. <span class="y">CIRCUIT BOARDS SURGED.</span></div>
<div class="chart">
  <div class="ct">WHOLESALE PRICES &middot; NOVEMBER % CHANGE</div>
  <div class="rows"><div class="zero" style="left:{232+ZERO:.1f}px"></div>{rows}</div>
  <div class="cn">Circuit boards &amp; modules: printed circuit assemblies, boards, modules and modems &mdash; components used in phones, PCs and servers.</div>
</div>
<div class="facts">
  <div class="row"><div class="big">&minus;0.1%</div><div class="lab">OVERALL PPI, NOV.<br><i>after +0.1% Oct., +1.4% Sep.</i></div></div>
  <div class="row"><div class="big r">+5.7%</div><div class="lab">PPI, PAST 12 MONTHS<br><i>not seasonally adjusted</i></div></div>
  <div class="row"><div class="big">+0.4%</div><div class="lab">CORE PPI, NOV.<br><i>less food, energy, trade<br>+4.9% over 12 months</i></div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>Cheaper gas</b> pulled wholesale prices down &middot; <b>services and electronics parts</b> kept rising &middot; 12-month PPI still <b>+5.7%</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 22% 62%,#0b2a4a 0%,#0c1424 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:60px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.chart{{position:absolute;left:48px;top:206px;width:680px;height:396px;z-index:5;background:rgba(10,10,14,.88);border-top:4px solid {SKY};padding:14px 18px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.14em;color:{MUTE};margin-bottom:10px}}
.rows{{position:relative}}
.zero{{position:absolute;top:-4px;bottom:-4px;width:2px;background:{PAPER};opacity:.8;z-index:2}}
.crow{{display:flex;align-items:center;height:49px;gap:12px}}
.clab{{flex:0 0 220px;text-align:right;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.06em;color:#cfcbc1;line-height:1.1}}
.crow.hl .clab{{color:{PAPER};font-size:15px}}
.plot{{position:relative;width:{PLOT_W}px;height:38px}}
.cbar{{position:absolute;top:0;height:38px}}
.cval{{position:absolute;top:0;line-height:38px;font-family:'Anton',sans-serif;font-size:26px;white-space:nowrap;z-index:3}}
.cn{{margin-top:10px;font-family:'Inter',sans-serif;font-weight:600;font-size:13px;line-height:1.35;color:{MUTE}}}
.facts{{position:absolute;left:748px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:8px 20px;display:flex;flex-direction:column;justify-content:space-around}}
.row{{display:flex;align-items:center;gap:16px}}
.big{{flex:0 0 128px;white-space:nowrap;font-family:'Anton',sans-serif;font-size:42px;line-height:1;color:{YEL}}}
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
