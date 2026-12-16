#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Trump on affordability at G20 closing press conference, Doral, Dec 15, 2026.
Quote: Aaron Rupar video transcription (X 2132966988448206895, 5:32 PM ET) + Acyn video (X 2132967245538279870);
  White House travel pool report #12 (synoptic, Dec 15): "his team solved the affordability problem, but
  'unfortunately, people didn't see that for the election.'"; The Independent (Feinberg, Doral).
Data: BLS CPI news release, Nov 2026 (released Dec 10, 2026) https://www.bls.gov/news.release/cpi.nr0.htm
  12-month, not seasonally adjusted: all items 3.7, food at home 3.1, shelter 3.7, electricity 3.7, gasoline 22.2.
  Nov monthly SA: all items -0.1, gasoline -8.6.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-trump-affordability-solved"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
BARS = [("ALL ITEMS (CPI-U)", 3.7, True), ("GROCERIES", 3.1, False),
        ("SHELTER", 3.7, False), ("ELECTRICITY", 3.7, False), ("GASOLINE", 22.2, False)]
PLOT_W = 300; HI = 24.0
rows = ""
for lab, v, hl in BARS:
    w = max(v * PLOT_W / HI, 4)
    col = YEL if hl else "#e8e3d6"
    if lab == "GASOLINE": col = RED
    rows += (f'<div class="crow{" hl" if hl else ""}"><div class="clab">{lab}</div><div class="plot">'
             f'<div class="cbar" style="width:{w:.1f}px;background:{col}"></div>'
             f'<div class="cval" style="left:{w+10:.1f}px;color:{col}">+{v:.1f}%</div></div></div>')

html = wrap(f"""
<div class="footer"><span>Sources: Trump remarks, G20 press conference, Doral, Dec. 15 (video; White House pool report) &middot; BLS CPI, Nov. 2026, 12-month change, not seasonally adjusted</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; COST OF LIVING</span></div>
<div class="h1">TRUMP ON AFFORDABILITY: <span class="y">&ldquo;WE SOLVED THAT PROBLEM&rdquo;</span></div>
<div class="quote">
  <div class="qm">&ldquo;</div>
  <div class="qt">It&rsquo;s a word that was put in your head by Democrats &hellip; we solved that problem.</div>
  <div class="qa">PRESIDENT TRUMP &middot; G20 CLOSING PRESS CONFERENCE &middot; DORAL, FLA. &middot; DEC. 15</div>
</div>
<div class="chart">
  <div class="ct">BLS: PRICES VS. A YEAR AGO &middot; NOVEMBER 2026</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Prices <b>dipped 0.1%</b> in November as gas fell, per BLS. They were still <b>3.7% higher</b> than a year earlier, with groceries up 3.1%.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#5a0f14 0%,#2a0a0e 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:470px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:6px 26px 18px;display:flex;flex-direction:column;justify-content:center}}
.qm{{font-family:'Anton',sans-serif;font-size:96px;line-height:.7;color:{YEL};height:46px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:30px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:16px;font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.chart{{position:absolute;left:538px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:14px 18px 10px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.crow{{display:flex;align-items:center;height:40px;gap:12px}}
.clab{{flex:0 0 190px;text-align:right;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.05em;color:#cfcbc1;line-height:1.1}}
.crow.hl .clab{{color:{YEL};font-size:14px}}
.plot{{position:relative;width:{PLOT_W}px;height:30px}}
.cbar{{position:absolute;left:0;top:0;height:30px}}
.cval{{position:absolute;top:0;line-height:30px;font-family:'Anton',sans-serif;font-size:24px;white-space:nowrap}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
