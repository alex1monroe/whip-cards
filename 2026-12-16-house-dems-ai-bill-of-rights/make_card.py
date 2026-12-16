#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House Democrats (Speaker-Designate Jeffries' AI Commission) release a 10-point AI Bill of Rights, Dec 16 2026.
Primary: Jeffries press release Dec 16 2026 + "AI Bill of Rights: A Framework for the Future" PDF (democraticleader.house.gov).
House votes on the resolution early in the 120th Congress; legislation starting Jan 3. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-house-dems-ai-bill-of-rights"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

RIGHTS = [("SAFETY","AI that can be turned off; review before frontier models launch"),
          ("CIVIL RIGHTS","Notice and a human decision on jobs, housing, credit, health"),
          ("DATA CENTERS","Local say; lower utility and water bills; no tax breaks"),
          ("JOBS","Good-paying jobs, worker protections, job training"),
          ("KIDS","Parental tools; ban AI companions for minors"),
          ("PRIVACY","Protection from deepfakes, fraud and surveillance pricing"),
          ("SCHOOLS","AI skills and digital literacy; student data not sold"),
          ("WEALTH","AI token fees to lower payroll taxes, shore up Social Security"),
          ("HEALTH","Medical breakthroughs, humans in the loop on care"),
          ("GOVERNMENT","AI to cut red tape and speed up services")]
rights = "".join(f'<div class="t"><div class="n">{i+1}</div><div><div class="tk">{k}</div><div class="tv">{v}</div></div></div>' for i,(k,v) in enumerate(RIGHTS))

html = wrap(f"""
<div class="footer"><span>Sources: Office of Speaker-Designate Jeffries press release and &ldquo;AI Bill of Rights: A Framework for the Future&rdquo; (Dec. 16); @RepJeffries on X</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH &middot; AI &middot; CONGRESS</span></div>
<div class="h1">HOUSE DEMS RELEASE A <span class="y">10-POINT</span> AI BILL OF RIGHTS</div>
<div class="panel">
  <div class="pen">
    <div class="sk">WHAT HAPPENS NEXT</div>
    <div class="tl2">
      <div class="step"><div class="dot on"></div><div><div class="sd">TODAY &middot; DEC. 16</div><div class="sx">Jeffries&rsquo; AI Commission releases the framework</div></div></div>
      <div class="step"><div class="dot"></div><div><div class="sd">JAN. 3</div><div class="sx">House Democrats start advancing AI bills</div></div></div>
      <div class="step"><div class="dot"></div><div><div class="sd">EARLY 120TH CONGRESS</div><div class="sx">House vote on the AI Bill of Rights resolution</div></div></div>
    </div>
    <div class="st"><span>LIEU &middot; GOTTHEIMER &middot; FOUSHEE</span></div>
  </div>
  <div class="chg">
    <div class="dh">THE 10 RIGHTS</div>
    <div class="tg">{rights}</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The incoming House majority&rsquo;s 2027 AI agenda puts <b>data center costs, jobs and kids&rsquo; safety</b> up front. Communities would get the final say on new data centers.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 38%,#0f3a6e 0%,#0b1b3d 42%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:112px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:196px;height:272px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE}}}
.pen{{flex:0 0 auto;width:330px;border-right:5px solid {YEL};padding:14px 22px 0}}
.tl2{{position:relative;margin-top:10px}}
.tl2:before{{content:'';position:absolute;left:8px;top:10px;bottom:22px;width:3px;background:#3a3a44}}
.step{{position:relative;display:flex;gap:14px;align-items:flex-start;margin-bottom:12px}}
.dot{{flex:0 0 19px;height:19px;border-radius:50%;background:#141418;border:3px solid {YEL};z-index:2;margin-top:1px}}
.dot.on{{background:{RED};border-color:{RED}}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{YEL}}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:15px;line-height:1.18;color:{PAPER};margin-top:2px}}
.st{{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px}}
.st span{{font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.08em;color:{PAPER};border:1.5px solid #4a4752;padding:3px 6px 2px}}
.chg{{flex:1;padding:10px 22px 0}}
.dh{{font-family:'Anton',sans-serif;font-size:26px;color:{PAPER};letter-spacing:.02em;margin-bottom:2px}}
.tg{{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(5,auto);column-gap:18px;row-gap:2px}}
.t{{display:flex;gap:10px;align-items:flex-start;border-top:1px solid #26262c;padding-top:3px}}
.n{{flex:0 0 28px;height:28px;border-radius:5px;background:#12305a;color:{YEL};display:flex;align-items:center;justify-content:center;font-family:'Anton',sans-serif;font-size:17px}}
.tk{{font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.08em;color:{YEL}}}
.tv{{font-family:'Inter',sans-serif;font-weight:800;font-size:12.5px;line-height:1.15;color:{PAPER};margin-top:1px}}
.strip{{position:absolute;left:48px;right:48px;top:484px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
