#!/usr/bin/env python3
"""FACT CHECK card (v4, 16:9): USTR's China trade-deficit claim, X post Dec 16, 2026 8:02 AM ET.
Claim (@USTradeRep, https://x.com/USTradeRep/status/2133186072473682163): "The U.S. trade deficit with China has
  dropped from $400 billion to nearly $150 billion." Attached 13s video: Fox News interview of USTR Jamieson Greer, Doral, Fla.
Data: Census Bureau, U.S. trade in goods with China (c5700), https://www.census.gov/foreign-trade/balance/c5700.html
  Balance ($M): 2018 -418,232.9; 2024 -297,047.7; 2025 -202,674.1; 2026 Jan-Oct -152,060.9; 2025 Jan-Oct -176,198.7 (sum of months).
  Monthly 2026: Mar -9,756.1 ... Sep -21,871.0; Oct -20,569.1.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "factcheck-ustr-china-deficit"
RED, YEL, INK, PAPER, MUTE, ORG = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#ff8a1f"
DATA = [("2018", "FULL YEAR", 418.2, RED), ("2024", "FULL YEAR", 297.0, RED),
        ("2025", "FULL YEAR", 202.7, RED), ("2026", "JAN.&ndash;OCT. ONLY", 152.1, YEL)]
MAX = 440.0
PH = 150
cols = ""
for yr, sub, v, col in DATA:
    h = v * PH / MAX
    top = PH - h
    hatch = (f"background:repeating-linear-gradient(135deg,{col} 0 10px,#c9a000 10px 14px)" if yr == "2026"
             else f"background:{col}")
    cols += (f'<div class="col"><div class="val" style="top:{top-26:.1f}px;color:{col}">${v:.1f}B</div>'
             f'<div class="bar" style="top:{top:.1f}px;height:{h:.1f}px;{hatch}"></div>'
             f'<div class="yr{" hl" if yr == "2026" else ""}">{yr}<span class="sub">{sub}</span></div></div>')

html = wrap(f"""
<div class="footer"><span>Sources: @USTradeRep post on X, Dec. 16 &middot; Census Bureau, U.S. trade in goods with China (goods only; 2026 = Jan.&ndash;Oct., latest data)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">FACT CHECK</span><span class="tc">&middot; TRADE</span></div>
<div class="h1">CHINA GAP DOWN SHARPLY. <span class="y">&ldquo;$150B&rdquo; IS 10 MONTHS</span></div>
<div class="quote">
  <div class="ql">THE CLAIM</div>
  <div class="qt">&ldquo;The U.S. trade deficit with China has dropped from $400 billion to nearly $150 billion.&rdquo;</div>
  <div class="qa">OFFICE OF THE U.S. TRADE REPRESENTATIVE &middot; @USTRADEREP ON X &middot; DEC. 16</div>
</div>
<div class="chart">
  <div class="ctrow"><div class="ct">THE RECORD &middot; U.S. GOODS DEFICIT WITH CHINA</div>
  <div class="legend"><span class="sw" style="background:{RED}"></span>Full year <span class="sw" style="background:{YEL};margin-left:10px"></span>10 months</div></div>
  <div class="plotwrap">{cols}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The deficit fell from $418.2B in 2018 to $202.7B in 2025. The <b>$152.1B covers only Jan.&ndash;Oct. 2026</b>; the same months of 2025 were $176.2B. Monthly gaps rose from $9.8B in March to $20.6B in October.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 40%,#4a0f12 0%,#22090b 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{INK}}} .tc{{color:{INK}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:440px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:space-between}}
.ql{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{RED}}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.chart{{position:absolute;left:508px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.ctrow{{display:flex;justify-content:space-between;align-items:center}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{MUTE}}}
.plotwrap{{position:relative;margin-top:24px;height:{PH + 34}px;display:flex;gap:26px;padding:0 10px;border-bottom:0}}
.col{{position:relative;flex:1;height:{PH}px;border-bottom:2px solid #c8c4ba}}
.bar{{position:absolute;left:8px;right:8px}}
.val{{position:absolute;left:-6px;right:-6px;text-align:center;font-family:'Anton',sans-serif;font-size:21px;line-height:24px;white-space:nowrap;z-index:2}}
.yr{{position:absolute;left:-10px;right:-10px;top:{PH + 5}px;text-align:center;font-family:'Archivo Black',sans-serif;font-size:14px;color:#cfcbc1;line-height:1.1}}
.yr .sub{{display:block;font-size:9.5px;letter-spacing:.08em;color:{MUTE}}}
.yr.hl, .yr.hl .sub{{color:{YEL}}}
.legend{{display:flex;align-items:center;gap:6px;font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:#cfcbc1}}
.sw{{width:12px;height:12px;display:inline-block}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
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
