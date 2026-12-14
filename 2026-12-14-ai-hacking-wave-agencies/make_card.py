#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): AI hacking wave hits NASA, Energy Dept., Patent Office and ~80 government agencies.
Source: Reuters exclusive (Raphael Satter), Dec 14 2026, via CNA:
https://www.channelnewsasia.com/business/exclusive-us-space-energy-and-patent-agencies-hit-new-ai-hacking-wave-data-shows-6714991
Facts: data reviewed by Reuters shows ~80 federal, state and local victims after a Microsoft IIS flaw disclosure;
named victims incl. NASA, DOE, Patent Office, National Park Service, Oak Ridge National Lab, Nevada National Security
Site, federal courts, Mississippi health dept., New Mexico environment dept., Kentucky state government.
Severity not ascertained. DOE: "actively assessing the reported activity". Grid is illustrative (approx. 80 squares).
Update to Dec 10 BREAKING on AI-driven attacks on state unemployment systems. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-ai-hacking-wave-agencies"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

N = 80
HOT = {0, 1, 2, 3, 4, 5}  # named victims shown at right (illustrative positions)
grid = "".join(f'<i class="{"h" if k in HOT else ""}"></i>' for k in range(N))
NAMED = ["NASA", "ENERGY DEPT.", "PATENT OFFICE", "OAK RIDGE LAB", "NEVADA NATL. SECURITY SITE", "FEDERAL COURTS"]
names = "".join(f'<div class="nm"><b></b><span>{n}</span></div>' for n in NAMED)

html = wrap(f"""
<div class="footer"><span>Sources: Reuters (Dec. 14); DOE statement</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">CYBER</span></div>
<div class="h1">AI HACKING WAVE HITS <span class="y">NASA, ENERGY DEPT.</span><br>AND ~80 AGENCIES</div>
<div class="panel">
  <div class="gwrap">
    <div class="sk">~80 GOVERNMENT VICTIMS <span class="ap">(APPROX.)</span></div>
    <div class="grid">{grid}</div>
  </div>
  <div class="named">
    <div class="sk">AMONG THEM</div>
    <div class="nl">{names}</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">One Microsoft flaw opened federal, state and local systems. Severity is still unknown.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#3a0d4a 0%,#1a0a26 44%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:114px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.02;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:236px;height:228px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.ap{{color:#6a675f}}
.gwrap{{flex:0 0 auto;width:500px;border-right:2px solid #2a2a30;padding:18px 24px 0}}
.grid{{display:grid;grid-template-columns:repeat(16,22px);gap:7px;margin-top:16px}}
.grid i{{display:block;width:22px;height:22px;background:#4a4752;border-radius:2px}}
.grid i.h{{background:{YEL};box-shadow:0 0 0 2px {RED}}}
.named{{flex:1;padding:18px 26px 0}}
.nl{{display:grid;grid-template-columns:1fr 1fr;column-gap:22px;row-gap:14px;margin-top:18px}}
.nm{{display:flex;align-items:center;gap:12px}}
.nm b{{flex:0 0 auto;width:18px;height:18px;background:{YEL};box-shadow:0 0 0 2px {RED};border-radius:2px}}
.nm span{{font-family:'Anton',sans-serif;font-size:27px;line-height:1.04;color:{PAPER};letter-spacing:.01em}}
.strip{{position:absolute;left:48px;right:48px;top:482px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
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
