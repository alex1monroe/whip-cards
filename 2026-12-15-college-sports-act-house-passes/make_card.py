#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House passes amended Protect College Sports Act (S. 4668), 218-205, Dec 15, 2026.
House Clerk Roll Call 364, 8:38 PM ET Dec 15: https://clerk.house.gov/Votes/2026364 (XML evs/2026/roll364.xml)
  Yea 218 = R 191, D 26, I 1; Nay 205 = R 21, D 184; not voting 9 (R 6, D 3).
Rule: passed 213-211 Dec 15 after failing Dec 10 (Whip daily card; AP: chamber failed to advance Senate version last week).
Senate passed its version 77-22 in September (Senate Commerce release, Dec 15).
House changes (AP, CBS): 20% cap on international athletes on most rosters; fired-coach buyouts capped at one year's salary.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-college-sports-act-house-passes"
RED, YEL, INK, PAPER, MUTE, BLU, GRY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3f8cff", "#c8c4ba"
SCALE = 620 / 218.0
def seg(n, col, lab):
    w = n * SCALE
    txt = f'<span>{lab} {n}</span>' if w > 50 else ''
    return f'<div class="seg" style="width:{w:.1f}px;background:{col}">{txt}</div>'
yes = seg(191, RED, "R") + seg(26, BLU, "D") + seg(1, GRY, "")
no = seg(21, RED, "R") + seg(184, BLU, "D")
html = wrap(f"""
<div class="footer"><span>Sources: House Clerk, Roll Call 364 (S. 4668), Dec. 15, 2026 &middot; Senate Commerce Committee &middot; AP</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS</span></div>
<div class="h1">HOUSE PASSES COLLEGE SPORTS BILL <span class="y">218&ndash;205</span></div>
<div class="box b1">
  <div class="lbl">ROLL CALL 364 &middot; PROTECT COLLEGE SPORTS ACT (S. 4668)</div>
  <div class="vrow"><div class="vl y">YES 218</div><div class="bar">{yes}</div></div>
  <div class="vrow"><div class="vl">NO 205</div><div class="bar">{no}</div></div>
  <div class="keys">
    <span><i style="background:{RED}"></i>Republicans: 191 yes, 21 no</span>
    <span><i style="background:{BLU}"></i>Democrats: 26 yes, 184 no</span>
    <span><i style="background:{GRY}"></i>Independent: 1 yes</span>
  </div>
</div>
<div class="box b2">
  <div class="lbl">THE PATH</div>
  <div class="step"><b class="ok">&#10003;</b><div><em>SEPT.</em> Senate passes it 77&ndash;22</div></div>
  <div class="step"><b class="x">&#10007;</b><div><em>DEC. 10</em> House rule vote fails</div></div>
  <div class="step"><b class="ok">&#10003;</b><div><em>DEC. 15</em> Rule passes 213&ndash;211</div></div>
  <div class="step"><b class="ok">&#10003;</b><div><em>DEC. 15</em> House passes amended bill</div></div>
  <div class="step"><b class="nx">&#9654;</b><div><em>NEXT</em> Senate vote on House changes</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The House added a <b>20% cap on international athletes</b> and capped fired coaches&rsquo; buyouts at a year&rsquo;s salary. The Senate must pass those changes. No vote is set.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 40%,#1a1f6b 0%,#10123a 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {BLU};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.box{{position:absolute;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 22px}}
.b1{{left:48px;width:760px}} .b2{{left:828px;right:48px;border-top-color:{GRY}}}
.lbl{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.vrow{{display:flex;align-items:center;gap:14px;margin-top:18px}}
.vl{{flex:0 0 86px;font-family:'Anton',sans-serif;font-size:28px;color:{PAPER};white-space:nowrap}}
.bar{{display:flex;height:52px}}
.seg{{height:52px;display:flex;align-items:center;padding-left:12px;font-family:'Anton',sans-serif;font-size:22px;color:{PAPER};white-space:nowrap;overflow:hidden}}
.keys{{display:flex;gap:22px;margin-top:22px;font-family:'Inter',sans-serif;font-weight:800;font-size:16px;color:{PAPER}}}
.keys i{{display:inline-block;width:14px;height:14px;margin-right:7px;vertical-align:-1px}}
.step{{display:flex;align-items:center;gap:10px;margin-top:9px;font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.15;color:{PAPER}}}
.step em{{font-style:normal;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:{MUTE};display:block}}
.step b{{flex:0 0 26px;height:26px;display:flex;align-items:center;justify-content:center;font-size:15px;color:{INK}}}
.ok{{background:#2fe08a}} .x{{background:{RED};color:{PAPER}!important}} .nx{{background:{YEL}}}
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
