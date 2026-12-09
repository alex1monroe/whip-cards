#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Fed raises federal funds rate 0.25 pt to 4.00-4.25%, Dec 9, 2026 ~2:00 PM ET.
Sources: CBS News (cbsnews.com/news/fomc-meeting-fed-interest-rate-decision-december-2026/): highest since Oct 2025,
second hike this year (first in September); AP (apnews.com/article/inflation-federal-reserve-rates-trump-0fc218e17a32a2ec3a4d9d17aee0137b):
Trump wrote to Fed board members urging cuts; projections signal more hikes to come. Fed statement:
"Economic activity is expanding at a strong pace." Before range 3.75-4.00% implied by a 0.25-pt hike.
Copy-build of ../2026-12-09-house-cr-shutdown/make_card.py (v4base). Illustration only. Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-fed-rate-hike"
RED, YEL, GRN, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#2fd28a", "#09090b", "#f4f0e6", "#8a867c"

UP = f'<svg width="44" height="44" viewBox="0 0 44 44"><path d="M22 38V8M10 20l12-12 12 12" fill="none" stroke="{YEL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = f'<svg class="arr" width="34" height="24" viewBox="0 0 34 24"><path d="M2 12h26M20 4l8 8-8 8" fill="none" stroke="{MUTE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

html = wrap(f"""
<div class="footer"><span>Source: Federal Reserve; AP; CBS News, Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>BREAKING &middot; FEDERAL RESERVE</div>
<div class="left">
  <div class="h1">FED RAISES RATES<br><span class="y">TO 4.00&ndash;4.25%</span></div>
  <div class="q">Highest since October 2025.<br>Second hike this year.</div>
  <div class="other"><span class="ol">FED</span>&ldquo;Economic activity is expanding at a strong pace.&rdquo; Projections signal more hikes to come.</div>
</div>
<div class="panel">
  <div class="ph">FEDERAL FUNDS RATE RANGE</div>
  <div class="chart">
    <div class="col"><div class="val m">3.75&ndash;4.00%</div><div class="b before"></div><div class="lb">BEFORE</div></div>
    <div class="mid">{UP}<div class="hk">HIKE</div></div>
    <div class="col"><div class="val y">4.00&ndash;4.25%</div><div class="b after"></div><div class="lb y">NOW</div></div>
  </div>
  <div class="ph p2">PRESSURE VS. DECISION</div>
  <div class="vs">
    <div class="c tr"><span class="cl">TRUMP</span>Urged cuts</div>
    {ARROW}
    <div class="c fd"><span class="cl">FED</span>Hiked</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Borrowing costs on credit cards and loans tend to follow this rate up.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:132px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:76px;line-height:1;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.m{{color:#c8c4ba}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER};margin-top:22px;border-left:6px solid {YEL};padding-left:14px}}
.other{{font-family:'Inter',sans-serif;font-weight:600;font-size:17px;line-height:1.35;color:#c8c4ba;margin-top:22px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;margin-right:10px;vertical-align:2px}}
.panel{{position:absolute;right:48px;top:112px;width:520px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 20px 18px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};margin-bottom:10px}}
.p2{{margin-top:16px;padding-top:12px;border-top:1px solid #24242a}}
.chart{{display:flex;align-items:flex-end;justify-content:space-between;height:168px;border-bottom:2px solid #3a3a42;padding:0 10px}}
.col{{display:flex;flex-direction:column;align-items:center;width:170px;position:relative}}
.val{{font-family:'Anton',sans-serif;font-size:32px;line-height:1;margin-bottom:8px;white-space:nowrap}}
.b{{width:150px}}
.before{{height:72px;background:#55525a}}
.after{{height:108px;background:{YEL}}}
.lb{{position:absolute;bottom:-0px;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{INK};padding-bottom:8px}}
.before + .lb{{color:{PAPER}}}
.mid{{display:flex;flex-direction:column;align-items:center;margin-bottom:30px}}
.hk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{YEL};margin-top:4px}}
.vs{{display:flex;align-items:center;justify-content:space-between;gap:12px}}
.c{{flex:1;display:flex;align-items:center;gap:10px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:28px;color:{PAPER};padding:8px 12px;border:2px solid #3a3a42;white-space:nowrap}}
.fd{{border-color:{YEL}}}
.cl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{INK};background:#c8c4ba;padding:3px 7px 2px}}
.fd .cl{{background:{YEL}}}
.arr{{flex:0 0 34px}}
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
    p = render(html); print(p, p.stat().st_size)
