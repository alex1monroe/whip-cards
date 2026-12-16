#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): DOT fired six FAA air traffic controllers for timecard fraud; DOT OIG opened audit (Dec 15, 2026).
DOT OIG audit announcement, Dec 15, 2026: https://www1.oig.dot.gov/library-item/47455
  Mar 22, 2026 LaGuardia collision (Air Canada aircraft vs ARFF vehicle), captain and first officer killed; only two
  controllers on duty in LGA tower, four scheduled; two had left before end of shift. Requested by the Secretary.
Reuters (Shepardson), Dec 15: https://www.reuters.com/world/americas/us-fires-air-traffic-controllers-time-card-fraud-2026-12-15/
  six fired: the two LGA controllers + four others for timecard fraud; Sep 28 Duffy letter sought review at 20 busiest airports;
  audit covers fraud allegations, supervisors' ability to approve/alter timecards, handwritten timesheets, wrongful payments.
Gothamist (Dec 15, 6:52 PM ET): memo did not say whether the absences contributed to the crash.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-faa-controllers-fired"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"
PERSON = '<svg viewBox="0 0 40 52" width="56" height="72"><circle cx="20" cy="12" r="10" fill="{c}"/><path d="M2 52 C2 32 10 26 20 26 C30 26 38 32 38 52 Z" fill="{c}"/></svg>'
def person(c): return PERSON.format(c=c)
fired = "".join(f'<div class="ic">{person(RED if i < 2 else YEL)}</div>' for i in range(6))
tower = "".join(f'<div class="ic">{person(PAPER if i < 2 else "none")}</div>' if i < 2 else
                f'<div class="ic empty">{PERSON.format(c="none").replace("<circle", "<circle stroke=\"#8a867c\" stroke-width=\"2.5\" stroke-dasharray=\"4 3\"").replace("<path", "<path stroke=\"#8a867c\" stroke-width=\"2.5\" stroke-dasharray=\"4 3\"")}</div>'
                for i in range(4))
html = wrap(f"""
<div class="footer"><span>Sources: DOT Office of Inspector General audit notice, Dec. 15, 2026; Reuters; Gothamist</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; AIR SAFETY</span></div>
<div class="h1">6 FAA CONTROLLERS <span class="y">FIRED FOR TIMECARD FRAUD</span></div>
<div class="box b1">
  <div class="lbl">FIRED BY DOT</div>
  <div class="grid">{fired}</div>
  <div class="key"><span class="sw" style="background:{RED}"></span>2 left the LaGuardia tower early on March 22</div>
  <div class="key"><span class="sw" style="background:{YEL}"></span>4 more for timecard fraud</div>
</div>
<div class="box b2">
  <div class="lbl">LAGUARDIA TOWER &middot; MARCH 22 COLLISION</div>
  <div class="grid">{tower}</div>
  <div class="key"><span class="sw" style="background:{PAPER}"></span>2 controllers on duty</div>
  <div class="key"><span class="sw dash"></span>4 were scheduled</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">DOT&rsquo;s inspector general opened an audit of <b>how the FAA tracks controller hours</b>, at Sec. Duffy&rsquo;s request. The IG did not say the absences caused the crash.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 40%,#0b2a4a 0%,#0c1424 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {SKY};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.box{{position:absolute;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 22px}}
.b1{{left:48px;width:572px}} .b2{{left:640px;right:48px;border-top-color:#c8c4ba}}
.lbl{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.grid{{display:flex;gap:18px;margin:16px 0 14px;height:80px;align-items:flex-end}}
.ic{{width:56px}}
.key{{display:flex;align-items:center;gap:12px;font-family:'Inter',sans-serif;font-weight:800;font-size:21px;color:{PAPER};margin-top:8px;line-height:1.15}}
.sw{{width:18px;height:18px;flex:0 0 18px}}
.sw.dash{{border:2.5px dashed {MUTE}}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
