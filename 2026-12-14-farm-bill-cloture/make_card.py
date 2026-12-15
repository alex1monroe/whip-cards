#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Senate advances House-passed farm bill, 83-6 (Dec 14, 2026).
Sources: Senate roll call vote 307 (119th Congress, 2nd session), Dec 14, 2026, 5:22 PM ET, cloture on the motion to proceed
  to H.R. 11270, agreed 83-6, 11 not voting: https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00307.htm
Congress.gov actions (House passage 376-43, Roll no. 355, Dec 11, 2026): https://www.congress.gov/bill/119th-congress/house-bill/11270/all-actions
Bill text (Engrossed in House), Sec. 12808, Nationwide Consumer and Fuel Retailer Choice Act (RVP waiver extended to 10-15% ethanol):
  https://www.congress.gov/119/bills/hr11270/BILLS-119hr11270eh.htm
Agri-Pulse, Dec 14, 2026 6:42 PM ET (final passage could come as soon as Thursday): https://www.agri-pulse.com/articles/25666-farm-bill-clears-first-senate-hurdle-in-83-6-vote
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-farm-bill-cloture"
RED, YEL, GRN, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#2ee07a", "#09090b", "#f4f0e6", "#8a867c"
Y, N, NV = 83, 6, 11

def step(cls, mark, name, sub):
    return f'<div class="st {cls}"><div class="dot">{mark}</div><div class="sn">{name}</div><div class="ss">{sub}</div></div>'

html = wrap(f"""
<div class="footer"><span>Sources: Senate roll call vote 307 (Dec. 14); Congress.gov, H.R. 11270 actions &amp; text (Sec. 12808); Agri-Pulse</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; FARM BILL</span></div>
<div class="h1">SENATE ADVANCES FARM BILL <span class="y">83&ndash;6</span></div>
<div class="bar">
  <div class="seg yea" style="flex:{Y}">83 YEA</div><div class="seg nay" style="flex:{N}"></div><div class="seg nv" style="flex:{NV}"></div>
</div>
<div class="barlbl"><span>PROCEDURAL VOTE &middot; 60 NEEDED</span><span><b class="r">6 NAY</b> &nbsp; 11 NOT VOTING</span></div>
<div class="track">
  {step("done", "&#10003;", "HOUSE", "376&ndash;43 &middot; DEC 11")}
  <div class="ln done"></div>
  {step("done", "&#10003;", "SENATE CLOTURE", "83&ndash;6 &middot; DEC 14")}
  <div class="ln"></div>
  {step("next", "3", "FINAL PASSAGE", "AS SOON AS THU")}
  <div class="ln"></div>
  {step("todo", "4", "PRESIDENT", "IF UNCHANGED")}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Not final passage yet. The bill allows year-round E15 gas.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 40%,#0f4a2a 0%,#0a2416 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}} .r{{color:{RED}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:74px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.bar{{position:absolute;left:48px;right:48px;top:232px;height:64px;display:flex;gap:4px;z-index:5}}
.seg{{height:100%;display:flex;align-items:center;padding-left:18px;font-family:'Anton',sans-serif;font-size:38px;color:{INK}}}
.yea{{background:{GRN}}} .nay{{background:{RED}}} .nv{{background:#3a3a42}}
.barlbl{{position:absolute;left:48px;right:48px;top:304px;display:flex;justify-content:space-between;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};z-index:5}}
.barlbl b{{font-weight:400}}
.track{{position:absolute;left:48px;right:48px;top:352px;height:130px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;display:flex;align-items:center;padding:0 28px}}
.st{{flex:0 0 190px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.dot{{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black',sans-serif;font-size:22px;border:3px solid #55555e;color:{MUTE}}}
.done .dot{{background:{GRN};border-color:{GRN};color:{INK}}}
.next .dot{{border-color:{YEL};color:{YEL}}}
.sn{{font-family:'Anton',sans-serif;font-size:26px;color:{PAPER};margin-top:8px;letter-spacing:.02em}}
.todo .sn{{color:{MUTE}}} .next .sn{{color:{YEL}}}
.ss{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{MUTE};margin-top:4px}}
.ln{{flex:1;height:4px;background:#3a3a42;margin-bottom:46px}}
.ln.done{{background:{GRN}}}
.strip{{position:absolute;left:48px;right:48px;top:500px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:30px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:36px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
