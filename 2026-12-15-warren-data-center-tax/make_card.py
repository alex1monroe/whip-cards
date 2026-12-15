#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Sen. Warren introduces the Tax AI Data Centers Act (Dec 15, 2026).
Primary sources:
  Bill text: https://www.warren.senate.gov/wp-content/uploads/2026/12/Tax-AI-Data-Centers-Act-TEXT.pdf
    (Sec. 5000E(b): 10 cents/kWh at 20-500 MW total peak power demand; 20 cents/kWh above 500 MW;
     effective for taxable years beginning after Dec 31, 2026)
  Press release: https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/
  Yale Budget Lab score (Dec 8, 2026): https://www.warren.senate.gov/wp-content/uploads/2026/12/Tax-AI-Data-Centers-Act-SCORE.pdf
    Table 1 totals ($B): 2027 24.8, 28 32.6, 29 35.6, 30 38.2, 31 41.4, 32 45.7, 33 50.0, 34 53.9, 35 57.4, 36 61.1; 27-36 440.8
  TIME (Nik Popli, Dec 15): no Republican co-sponsor.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-warren-data-center-tax"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# Yale Budget Lab, Table 1, total revenue by year ($ billions)
REV = [(2027, 24.8), (2028, 32.6), (2029, 35.6), (2030, 38.2), (2031, 41.4),
       (2032, 45.7), (2033, 50.0), (2034, 53.9), (2035, 57.4), (2036, 61.1)]
BAR_H = 190
bars = ""
for yr, v in REV:
    h = v / 61.1 * BAR_H
    lab = f"{v:.1f}" if yr in (2027, 2036) else ""
    hot = " hot" if yr in (2027, 2036) else ""
    bars += (f'<div class="bc{hot}"><div class="bv">{"$"+lab+"B" if lab else ""}</div>'
             f'<div class="bb" style="height:{h:.1f}px"></div><div class="by">{"&rsquo;"+str(yr)[2:]}</div></div>')

html = wrap(f"""
<div class="footer"><span>Sources: Tax AI Data Centers Act (bill text); Sen. Warren release; Yale Budget Lab score (Dec. 8); TIME</span><span>Whip illustration &middot; Dec. 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; DATA CENTERS</span></div>
<div class="h1">WARREN BILL WOULD <span class="y">TAX AI DATA CENTERS&rsquo; POWER</span></div>
<div class="tiers">
  <div class="ct">TAX PER KWH &middot; BY PEAK POWER DEMAND</div>
  <div class="steps">
    <div class="sc"><div class="sv mute">0&cent;</div><div class="sb" style="height:10px;background:#3a3a40"></div><div class="sl">UNDER 20 MW<br><i>exempt</i></div></div>
    <div class="sc"><div class="sv">10&cent;</div><div class="sb" style="height:100px;background:{YEL}"></div><div class="sl">20&ndash;500 MW<br><i>&ldquo;large&rdquo;</i></div></div>
    <div class="sc"><div class="sv r">20&cent;</div><div class="sb" style="height:200px;background:{RED}"></div><div class="sl">OVER 500 MW<br><i>&ldquo;mega&rdquo;</i></div></div>
  </div>
</div>
<div class="rev">
  <div class="ct">PROJECTED REVENUE, $ BILLIONS PER YEAR</div>
  <div class="tot"><span class="tn">$441B</span><span class="tl2">over 10 years<br>(2027&ndash;2036), Yale Budget Lab</span></div>
  <div class="bars">{bars}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Introduced, not law. Rate rises with inflation; university, government and tribal sites exempt. Yale&rsquo;s score says <b>some planned data centers may not get built</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 24% 60%,#7a2400 0%,#3a0e06 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.tiers{{position:absolute;left:48px;top:204px;width:470px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.steps{{display:flex;align-items:flex-end;justify-content:space-around;height:222px;padding-top:6px}}
.sc{{width:120px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}}
.sv{{font-family:'Anton',sans-serif;font-size:44px;line-height:1;color:{YEL};margin-bottom:4px}}
.sv.r{{color:{RED};font-size:52px}} .sv.mute{{color:#6c6a64;font-size:34px}}
.sb{{width:96px}}
.sl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.06em;color:{PAPER};margin-top:7px;line-height:1.25;height:34px}}
.sl i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:12px;letter-spacing:0;color:{MUTE}}}
.rev{{position:absolute;left:534px;right:48px;top:204px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 18px 10px}}
.tot{{position:absolute;left:18px;top:42px;display:flex;align-items:center;gap:10px;z-index:6}}
.tn{{font-family:'Anton',sans-serif;font-size:52px;line-height:1;color:{YEL}}}
.tl2{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.3;color:{PAPER}}}
.bars{{position:absolute;left:18px;right:18px;bottom:10px;height:220px;display:flex;align-items:flex-end;gap:10px}}
.bc{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}}
.bb{{width:100%;background:linear-gradient(180deg,#ff6a3a,#c4331c)}}
.bc.hot .bb{{background:linear-gradient(180deg,{YEL},#e0a800)}}
.bv{{font-family:'Anton',sans-serif;font-size:20px;color:{YEL};margin-bottom:3px;height:24px}}
.by{{font-family:'Archivo Black',sans-serif;font-size:12px;color:{MUTE};margin-top:5px}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:28px;padding:10px 26px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;letter-spacing:-.01em;color:{PAPER}}}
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
