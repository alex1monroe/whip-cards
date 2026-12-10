#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Dec 10, 2026 closing bell. AP headline: "The S&P 500 sinks 2.9%, and the Dow drops 1,500 in a wipeout on Wall Street as inflation stays high" (same AP URL below, updated after 4 PM ET): S&P 500 -2.9%, 9.9% below all-time high; Dow -3.1%; Nasdaq -3%; 94% of S&P 500 stocks fell. CNBC 4:06 PM ET: worst day since early November.
EARLIER (copied from dow-cpi-selloff): Dow down 992 points (2%) at 10:30 AM ET Dec 10, 2026 after November CPI showed 3.7% annual inflation.
Sources: AP, Stan Choe, "Dow drops nearly 1,000 points following the latest reminder that inflation remains too high"
(apnews.com/article/stocks-markets-fed-ai-nvidia-2a6a615c765132b891b83eb692974919, updated 11:02 AM EST Dec 10, 2026;
full text via Newser AP mirror): Dow -992 pts / -2% as of 10:30 a.m. ET; S&P 500 -1.4%; Nasdaq -1.3%; Fed 2% target;
housing stocks weak on mortgage-rate worries; S&P 500 = index many workers' 401(k) accounts track.
BLS CPI release USDL-26-1764 (bls.gov/news.release/cpi.nr0.htm), 8:30 a.m. ET Dec 10: all items +3.7% over 12 months ending Nov.
Copy-build of ../2026-12-09-fed-rate-hike/make_card.py (v4base). Illustration only. Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-stocks-close-selloff"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
BARS = [("S&amp;P 500", 2.9, "401(K) INDEX"), ("DOW", 3.1, "&minus;1,500 PTS"), ("NASDAQ", 3.0, "")]
MAXH = 150
bars = "".join(f'''<div class="col"><div class="lb">{n}</div><div class="b" style="height:{int(v/3.1*MAXH)}px"></div><div class="val">&minus;{v:.1f}%</div><div class="sub">{s}</div></div>''' for n, v, s in BARS)
html = wrap(f"""
<div class="footer"><span>Source: AP (market close); BLS November CPI; Federal Reserve &middot; Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>UPDATE &middot; ECONOMY</div>
<div class="left">
  <div class="h1">S&amp;P 500<br><span class="y">SINKS 2.9%</span></div>
  <div class="q">94% of its stocks fell.<br>Inflation: 3.7%. Fed target: 2%.</div>
</div>
<div class="panel">
  <div class="ph">CLOSING BELL &middot; DEC 10</div>
  <div class="chart">{bars}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Many 401(k)s track the S&amp;P 500. Fed officials see more rate hikes in 2027: pricier mortgages and credit cards.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:138px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:104px;line-height:1;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:29px;line-height:1.2;letter-spacing:-.01em;color:{PAPER};margin-top:24px;border-left:6px solid {YEL};padding-left:14px}}
.panel{{position:absolute;right:48px;top:112px;width:500px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 20px 12px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};text-align:center}}
.chart{{display:flex;align-items:flex-start;justify-content:space-around;border-top:2px solid #3a3a42;margin-top:62px}}
.col{{display:flex;flex-direction:column;align-items:center;width:140px}}
.lb{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:#c8c4ba;margin:-26px 0 10px}}
.b{{width:96px;background:linear-gradient(180deg,#b3141a,{RED})}}
.col:first-child .b{{background:linear-gradient(180deg,#c99a00,{YEL})}}
.val{{font-family:'Anton',sans-serif;font-size:44px;line-height:1;color:{PAPER};margin-top:8px}}
.col:first-child .val{{color:{YEL}}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};margin-top:4px;min-height:16px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:31px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    out_html.unlink()
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
