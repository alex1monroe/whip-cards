#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Senate fails 45-50 to advance year-end package (funding + NDAA + Farm Bill), Wed Dec 9, 2026.
60 votes needed. Democrats blocked it until they see final deal text; some Republicans also voted no (Kennedy, Rick Scott).
House passed narrower stopgap 344-74 earlier Wednesday; both plans fund most of government through March 19.
Funding runs out end of Friday, Dec. 11. Thune has not said what's next.
Sources: Bloomberg Government (news.bgov.com/bloomberg-government-news/senate-fails-to-advance-megabill-after-house-passes-own-stopgap);
Andrew Desiderio/Punchbowl on X; Manu Raju/CNN on X.
Follows our House stopgap post x.com/whipcampaigns/status/2130740579126436119 (card ../2026-12-09-house-cr-shutdown).
Copy-build of ../2026-12-09-house-stock-trading-ban-vote/make_card.py (v4base). Two-tone chip, no dot.
Senate bar: yes votes out of 100 seats, 60 line drawn to scale. House bar: yes share of yes+no. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-senate-funding-package-fails"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
S_YES, S_NO, NEED = 45, 50, 60
H_YES, H_NO = 344, 74
h_pct = H_YES / (H_YES + H_NO) * 100
CLOCK = f'<svg width="34" height="34" viewBox="0 0 30 30"><circle cx="15" cy="15" r="11" fill="none" stroke="{PAPER}" stroke-width="3"/><path d="M15 8v7l5 3" fill="none" stroke="{PAPER}" stroke-width="3" stroke-linecap="round"/></svg>'

html = wrap(f"""
<div class="footer"><span>Source: Senate and House votes via Bloomberg Government &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">SHUTDOWN WATCH</span></div>
<div class="left">
  <div class="h1">SENATE STALLS<br><span class="y">FUNDING PACKAGE</span></div>
  <div class="other"><span class="ol">DEMOCRATS</span><br>Want final text before voting.</div>
  <div class="dl"><div class="dic">{CLOCK}</div><div class="dtx"><div class="dk">DEADLINE</div><div class="dv">FRI, DEC. 11</div></div><div class="dn"><span>2</span>DAYS</div></div>
</div>
<div class="panel">
  <div class="row">
    <div class="rh"><span class="nm">SENATE PACKAGE</span><span class="res fail">FAILED</span></div>
    <div class="rv"><span class="vt">{S_YES}&ndash;{S_NO}</span><span class="note">15 SHORT</span></div>
    <div class="track">
      <div class="fill sy" style="width:{S_YES}%"></div>
      <div class="gap" style="left:{S_YES}%;width:{NEED-S_YES}%"></div>
      <div class="line" style="left:{NEED}%"><span>60 NEEDED</span></div>
    </div>
  </div>
  <div class="row r2">
    <div class="rh"><span class="nm">HOUSE STOPGAP</span><span class="res pass">PASSED</span></div>
    <div class="rv"><span class="vt y">{H_YES}&ndash;{H_NO}</span></div>
    <div class="track"><div class="fill hy" style="width:{h_pct:.2f}%"></div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The House stopgap is the bill still moving. Funding runs out Friday.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:134px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:74px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.25;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.dl{{margin-top:18px;display:inline-flex;align-items:center;gap:14px;background:{RED};padding:8px 10px 8px 12px}}
.dic{{display:flex}}
.dk{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK}}}
.dv{{font-family:'Anton',sans-serif;font-size:30px;line-height:1;color:{PAPER}}}
.dn{{display:flex;align-items:baseline;gap:6px;background:{INK};padding:4px 10px 3px;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{PAPER}}}
.dn span{{font-family:'Anton',sans-serif;font-size:30px;letter-spacing:0;color:{YEL};line-height:1}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:18px 24px 0;box-sizing:border-box}}
.row{{position:relative}}
.r2{{margin-top:26px;padding-top:20px;border-top:1px solid #24242a}}
.rh{{display:flex;align-items:center;justify-content:space-between}}
.nm{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.14em;color:{PAPER}}}
.res{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;padding:3px 10px 2px}}
.pass{{background:{YEL};color:{INK}}}
.fail{{background:{RED};color:{PAPER}}}
.rv{{display:flex;align-items:baseline;gap:14px;margin-top:4px}}
.vt{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.05;color:{PAPER}}}
.note{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{RED}}}
.track{{position:relative;height:40px;background:#2a2a30;margin-top:8px}}
.fill{{position:absolute;left:0;top:0;bottom:0}}
.sy{{background:#8a867c}}
.hy{{background:{YEL}}}
.gap{{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(135deg,rgba(255,45,42,.55) 0 6px,transparent 6px 12px)}}
.line{{position:absolute;top:-30px;bottom:-6px;width:0;border-left:3px dashed {RED}}}
.line span{{position:absolute;top:0;left:8px;white-space:nowrap;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{RED}}}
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
