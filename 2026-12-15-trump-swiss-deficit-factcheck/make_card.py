#!/usr/bin/env python3
"""FACT CHECK card (v4, 16:9): Trump's Switzerland trade-deficit claim, G20 closing press conference, Doral, Dec 15, 2026.
Claim (White House YouTube "President Trump Hosts a Press Conference", Dec 15, 2026, ~37:14,
  https://www.youtube.com/watch?v=IYJnEVPvAz4): "we have a trade deficit with Switzerland of $35 billion. Used to be
  50 billion ... It's a small country. They sell us watches."
Data: Census Bureau, U.S. trade in goods with Switzerland (c4419), https://www.census.gov/foreign-trade/balance/c4419.html
  Balance ($M): 2019 -26,665.2; 2020 -56,864.9; 2021 -39,880.2; 2022 -22,744.7; 2023 -24,526.1; 2024 -38,492.3;
  2025 -32,491.9; 2026 Jan-Oct +14,386.9 (exports 56,926.3, imports 42,539.4).
  2025 imports by HS chapter (US-reported, UN Comtrade): total 106.52B; ch.71 precious metals/gold 59.04B (55%);
  ch.30 pharma 19.49B (18%); ch.91 clocks & watches 5.52B (5%).
  2026 monthly US exports to Switzerland mostly ch.71 (Feb 9.44 of 10.65B; Jun 4.70 of 6.09B).
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "factcheck-trump-swiss-deficit"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#2fe08a"
DATA = [("2019", -26.7), ("2020", -56.9), ("2021", -39.9), ("2022", -22.7), ("2023", -24.5),
        ("2024", -38.5), ("2025", -32.5), ("2026*", 14.4)]
TOP, BOT = 16.0, -60.0
PH = 140  # plot height px
zero = PH * TOP / (TOP - BOT)
cols = ""
for yr, v in DATA:
    h = abs(v) * PH / (TOP - BOT)
    if v >= 0:
        col, top = GRN, zero - h
        lab_top = top - 26
    else:
        col, top = (RED if yr != "2025" else "#ff6b5e"), zero
        lab_top = zero + h - 24
    sign = "+" if v > 0 else "&minus;"
    cols += (f'<div class="col"><div class="bar" style="top:{top:.1f}px;height:{h:.1f}px;background:{col}"></div>'
             f'<div class="val{" in" if v < 0 else ""}" style="top:{lab_top:.1f}px;color:{col if v >= 0 else INK}">{sign}{abs(v):.1f}</div>'
             f'<div class="yr{" hl" if yr.startswith("2026") else ""}">{yr}</div></div>')

html = wrap(f"""
<div class="footer"><span>Sources: Trump remarks, White House video, Dec. 15 &middot; Census Bureau, U.S. goods trade with Switzerland (*2026 = Jan.&ndash;Oct.) &middot; 2025 import mix: U.S. data via UN Comtrade</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">FACT CHECK</span><span class="tc">&middot; TRADE</span></div>
<div class="h1">A $35B DEFICIT WITH SWITZERLAND? <span class="y">NOT IN 2026</span></div>
<div class="quote">
  <div class="ql">THE CLAIM</div>
  <div class="qt">&ldquo;We have a trade deficit with Switzerland of $35 billion. Used to be 50 billion &hellip; They sell us watches.&rdquo;</div>
  <div class="qa">PRESIDENT TRUMP &middot; G20 CLOSING PRESS CONFERENCE &middot; DORAL, FLA. &middot; DEC. 15</div>
</div>
<div class="chart">
  <div class="ctrow"><div class="ct">THE RECORD &middot; U.S. GOODS BALANCE, $ BILLIONS</div>
  <div class="legend"><span class="sw" style="background:{RED}"></span>Deficit <span class="sw" style="background:{GRN};margin-left:10px"></span>Surplus</div></div>
  <div class="plotwrap"><div class="zero" style="top:{zero:.1f}px"></div>{cols}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Through October, the U.S. ran a <b>$14.4B goods surplus</b> with Switzerland, mostly gold shipped there. The 2025 gap was $32.5B. Watches were about 5% of 2025 imports.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 40%,#123a2a 0%,#0b1d17 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{INK}}} .tc{{color:{INK}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:440px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:space-between}}
.ql{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{RED}}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.chart{{position:absolute;left:508px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {GRN};padding:14px 18px 10px}}
.ctrow{{display:flex;justify-content:space-between;align-items:center}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{MUTE}}}
.plotwrap{{position:relative;margin-top:30px;height:{PH + 24}px;display:flex;gap:10px;padding:0 4px}}
.zero{{position:absolute;left:0;right:0;height:2px;background:#c8c4ba;z-index:1}}
.col{{position:relative;flex:1;height:{PH}px}}
.bar{{position:absolute;left:3px;right:3px}}
.val{{position:absolute;left:-6px;right:-6px;text-align:center;font-family:'Anton',sans-serif;font-size:17px;line-height:22px;white-space:nowrap;z-index:2}}
.yr{{position:absolute;left:0;right:0;top:{PH + 4}px;text-align:center;font-family:'Archivo Black',sans-serif;font-size:13px;color:#cfcbc1}}
.yr.hl{{color:{GRN}}}
.legend{{display:flex;align-items:center;gap:6px;font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:#cfcbc1}}
.val.in{{font-size:16px;left:0;right:0}}
.sw{{width:12px;height:12px;display:inline-block}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
