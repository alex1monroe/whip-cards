#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House votes on congressional stock-trading bans, Wed Dec 9, 2026.
Steil (R-Wis.) Stop Insider Trading Act passed 296-126 under suspension (2/3 of those voting needed): bars members,
president, VP and SCOTUS justices from buying new individual stocks; existing holdings may be sold, no divestment.
Goes to the Senate. Luna (R-Fla.) broader ban (no buy/sell, spouses, crypto, prediction markets, divestment) got
242-177 (1 present): majority but short of 2/3, failed. Many House Democrats criticized lack of divestment (Politico via DCNF).
Sources: Bloomberg Government (news.bgov.com/bloomberg-government-news/house-passes-bill-barring-stock-trades-by-government-officials),
Daily Caller News Foundation (dailycallernewsfoundation.org/2026/12/09/house-passes-legislation-restricting-lawmakers-from-purchasing-new-stock/).
Follows our Morelle stock-ban floor clip x.com/whipcampaigns/status/2130759202435993839.
Copy-build of ../2026-12-09-nvidia-10q-white-house-assurances/make_card.py (v4base). Two-tone chip, no dot.
Bars: yes share of yes+no votes (present excluded), drawn to scale; 2/3 line at 66.7%. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-house-stock-trading-ban-vote"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

BAR_H = 200          # px for 100% of yes+no votes
TH = 2 / 3
def share(y, n): return y / (y + n)
S = share(296, 126)  # 0.701
L = share(242, 177)  # 0.578
def px(f): return round(f * BAR_H)

html = wrap(f"""
<div class="footer"><span>Source: House votes via Bloomberg Government &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">HOUSE PASSES BAN<br><span class="y">ON NEW STOCK BUYS</span></div>
  <div class="sub">Broader ban on all trading falls short.</div>
  <div class="other"><span class="ol">CRITICS</span><br>It doesn't require selling current stocks.</div>
</div>
<div class="panel">
  <div class="ph">HOUSE VOTES &middot; YES SHARE</div>
  <div class="chart">
    <div class="th" style="bottom:{px(TH)}px"><span>2/3<br>NEEDED</span></div>
    <div class="col">
      <div class="bar"><div class="yes ys" style="height:{px(S)}px"></div></div>
      <div class="nm">STEIL BILL</div>
      <div class="vt y">296&ndash;126</div>
      <div class="res pass">PASSED</div>
    </div>
    <div class="col">
      <div class="bar"><div class="yes yl" style="height:{px(L)}px"></div></div>
      <div class="nm">LUNA BILL</div>
      <div class="vt">242&ndash;177</div>
      <div class="res fail">FAILED</div>
    </div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">A ban on new stock buys heads to the Senate. Existing holdings stay.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:134px;width:590px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:74px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.sub{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.2;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.other{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.32;color:#d6d2c8;margin-top:18px;border-left:6px solid #8a867c;padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 22px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER}}}
.chart{{position:absolute;left:22px;right:22px;top:{356-14-BAR_H-92}px;height:{BAR_H}px;display:flex;justify-content:space-around}}
.col{{width:150px;position:relative;height:{BAR_H}px}}
.bar{{position:absolute;bottom:0;left:25px;width:100px;height:{BAR_H}px;background:#2a2a30}}
.yes{{position:absolute;bottom:0;left:0;right:0}}
.ys{{background:{YEL}}}
.yl{{background:#8a867c}}
.th{{position:absolute;left:-6px;right:-6px;height:0;border-top:3px dashed {RED};z-index:3}}
.th span{{position:absolute;left:50%;transform:translateX(-50%);top:-40px;text-align:center;line-height:1.15;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{RED};background:rgba(10,10,14,.95);padding:2px 4px}}
.nm{{position:absolute;top:{BAR_H+8}px;width:100%;text-align:center;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:#c8c4ba}}
.vt{{position:absolute;top:{BAR_H+26}px;width:100%;text-align:center;font-family:'Anton',sans-serif;font-size:34px;line-height:1;color:{PAPER}}}
.res{{position:absolute;top:{BAR_H+66}px;left:28px;right:28px;text-align:center;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;padding:3px 0 2px}}
.pass{{background:{YEL};color:{INK}}}
.fail{{background:{RED};color:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:34px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
    print("steil", round(S,4), px(S), "luna", round(L,4), px(L), "2/3", px(TH))
    p = render(html); print(p, p.stat().st_size)
