#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): White House counsel review finds Habba Mildon's claim against Grenell unsubstantiated.
Sources: NYT (via dnyuz repost, Dec 13 2026); Axios, Marc Caputo, Dec 14 2026 UTC https://www.axios.com/2026/12/14/grenell-habba-kennedy-center-case
Thread: our Dec 11 Kennedy Center post https://x.com/whipcampaigns/status/2131373643959554274
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-grenell-kennedy-center-cleared"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Sources: The New York Times; Axios (Dec. 13)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">ETHICS &middot; KENNEDY CENTER</span></div>
<div class="h1">WHITE HOUSE REVIEW <span class="y">CLEARS GRENELL</span></div>
<div class="side irgc">
  <div class="who">HABBA MILDON SAID</div>
  <div class="q">Grenell diverted money meant for the Kennedy Center</div>
  <div class="meta">Oval Office meeting &middot; Oct. 9</div>
</div>
<div class="vs">VS</div>
<div class="side cent">
  <div class="who">WH COUNSEL FOUND</div>
  <div class="q big"><span class="y">UNSUBSTANTIATED</span></div>
  <div class="meta">Review led by Will Scharf &middot; per NYT, Axios</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The $17.6M wire came from Congo&rsquo;s government for a defense contract, investigators found. The report isn&rsquo;t final.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.side{{position:absolute;top:208px;width:500px;height:250px;z-index:5;background:rgba(10,10,14,.9);padding:22px 28px;box-sizing:border-box;display:flex;flex-direction:column}}
.irgc{{left:48px;border-top:4px solid #c8c4ba}}
.cent{{right:48px;border-top:4px solid {YEL}}}
.who{{font-family:'Archivo Black',sans-serif;font-size:16px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:4px 9px 3px;align-self:flex-start}}
.cent .who{{background:{YEL}}}
.q{{font-family:'Anton',sans-serif;font-size:42px;line-height:1.04;color:{PAPER};margin-top:18px;flex:1}}
.q.big{{font-size:60px;display:flex;align-items:center}}
.meta{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;letter-spacing:.04em;color:{MUTE}}}
.vs{{position:absolute;left:50%;top:300px;transform:translateX(-50%);width:76px;height:76px;border-radius:50%;background:{RED};color:{PAPER};font-family:'Anton',sans-serif;font-size:32px;display:flex;align-items:center;justify-content:center;z-index:6;border:4px solid #09090b}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
