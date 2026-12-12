#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Senate passes House stopgap (H.R.1520 CR + MilCon/VA + Leg Branch) 82-14, Fri Dec 11, 2026 ~8:56 PM ET;
shutdown averted, heads to Trump. Funds most of government through March 19. House passed it 344-74 Wed Dec 9.
Sources: Senate Periodical Press Gallery (@SenatePress) vote result; AP breaking post x.com/AP/status/2131572418997031262; C-SPAN.
Follows our UPDATE x.com/whipcampaigns/status/2131022427329044616. Copy-build of ../2026-12-09-senate-funding-package-fails/make_card.py.
Bars: yes share of yes+no. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-senate-passes-stopgap"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
S_YES, S_NO = 82, 14
H_YES, H_NO = 344, 74
s_pct = S_YES / (S_YES + S_NO) * 100
h_pct = H_YES / (H_YES + H_NO) * 100
CAL = f'<svg width="34" height="34" viewBox="0 0 30 30"><rect x="4" y="6" width="22" height="20" rx="3" fill="none" stroke="{INK}" stroke-width="3"/><path d="M4 12h22M10 3v6M20 3v6" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></svg>'
html = wrap(f"""
<div class="footer"><span>Source: Senate and House roll calls; AP &middot; Dec 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">SHUTDOWN WATCH</span></div>
<div class="left">
  <div class="h1">SHUTDOWN<br><span class="y">AVERTED</span></div>
  <div class="other">Stopgap heads to President Trump&rsquo;s desk.</div>
  <div class="dl"><div class="dic">{CAL}</div><div class="dtx"><div class="dk">FUNDED THROUGH</div><div class="dv">MARCH 19</div></div></div>
</div>
<div class="panel">
  <div class="row">
    <div class="rh"><span class="nm">SENATE &middot; FRI</span><span class="res pass">PASSED</span></div>
    <div class="rv"><span class="vt y">{S_YES}&ndash;{S_NO}</span></div>
    <div class="track"><div class="fill hy" style="width:{s_pct:.2f}%"></div></div>
  </div>
  <div class="row r2">
    <div class="rh"><span class="nm">HOUSE &middot; WED</span><span class="res pass">PASSED</span></div>
    <div class="rv"><span class="vt y">{H_YES}&ndash;{H_NO}</span></div>
    <div class="track"><div class="fill hy" style="width:{h_pct:.2f}%"></div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Once Trump signs, most agencies stay open. VA, military construction and Congress get full-year funding.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:134px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:104px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.dl{{margin-top:18px;display:inline-flex;align-items:center;gap:14px;background:{YEL};padding:8px 16px 8px 12px}}
.dic{{display:flex}}
.dk{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK}}}
.dv{{font-family:'Anton',sans-serif;font-size:30px;line-height:1;color:{INK}}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:22px 24px 0;box-sizing:border-box}}
.row{{position:relative}}
.r2{{margin-top:26px;padding-top:20px;border-top:1px solid #24242a}}
.rh{{display:flex;align-items:center;justify-content:space-between}}
.nm{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.14em;color:{PAPER}}}
.res{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;padding:3px 10px 2px}}
.pass{{background:{YEL};color:{INK}}}
.rv{{display:flex;align-items:baseline;gap:14px;margin-top:4px}}
.vt{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.05;color:{PAPER}}}
.track{{position:relative;height:40px;background:#2a2a30;margin-top:8px}}
.fill{{position:absolute;left:0;top:0;bottom:0}}
.hy{{background:{YEL}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
