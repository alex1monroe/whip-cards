#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Senate passes H.R. 8730, Connected Vehicle Security Act of 2026 (Chinese car ban), with two amendments
raising Chinese-ownership thresholds (20->25% through 2029; 15->20% from 2030), after Sen. Rand Paul's objections; back to the House.
Sources: Senate amendments to H.R. 8730 dated Dec 16, 2026 (https://docs.house.gov/billsthisweek/20261214/h8730_eas.pdf);
H.R. 8730 engrossed text (govinfo BILLS-119hr8730eh: sec. 4 from Jan 1 2027, sec. 12 sunset 15 yrs, 5-yr extensions);
House Clerk floor log Dec 16, 2026 (debate on Senate amendments 8:57 PM ET, vote postponed). Illustration only."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-senate-chinese-car-ban"
RED, YEL, PAPER, MUTE, GRN, BLU = "#ff2d2a", "#ffcc00", "#f4f0e6", "#8a867c", "#4fd18b", "#5aa9ff"
STEPS = [("DEC. 9", "HOUSE PASSES", "The House passes H.R. 8730, the Connected Vehicle Security Act", BLU),
         ("DEC. 16", "SENATE PASSES", "Unanimous consent, after a change on Chinese ownership limits sought by Sen. Rand Paul", GRN),
         ("NEXT", "HOUSE VOTE", "The House must agree to the Senate changes before the bill can go to the President", YEL),
         ("THEN", "PRESIDENT", "Signed into law, the ban runs 15 years; Commerce can extend it 5 years at a time", RED)]
steps = "".join(f'<div class="s" style="border-top:5px solid {c}"><div class="sd" style="color:{c}">{d}</div><div class="sv">{v}</div><div class="ss">{t}</div></div>' for d,v,t,c in STEPS)
html = wrap(f"""
<div class="footer"><span>Sources: Senate amendments to H.R. 8730, Dec. 16, 2026; H.R. 8730 as passed by the House; House Clerk floor record</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; GLOBAL TRADE</span></div>
<div class="h1">SENATE PASSES <span class="y">CHINESE CAR BAN</span>, BACK TO HOUSE</div>
<div class="quote">
  <div class="qk">THE SENATE CHANGE</div>
  <div class="qs">Most Chinese ownership a carmaker can have</div>
  <div class="cmp">
    <div class="cl">THROUGH 2029</div><div class="cv"><span class="old">20%</span> &rarr; <span class="y">25%</span></div>
    <div class="cl">FROM 2030</div><div class="cv"><span class="old">15%</span> &rarr; <span class="y">20%</span></div>
  </div>
  <div class="qa">ALSO COVERS RUSSIA, IRAN AND NORTH KOREA</div>
</div>
<div class="chart"><div class="ct">H.R. 8730 &middot; CONNECTED VEHICLE SECURITY ACT OF 2026</div><div class="row">{steps}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Cars designed or built in China stay off U.S. lots for at least <b>15 years</b> once it is law. <b>One more House vote</b>, then the President.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 40%,#4a0f12 0%,#260a10 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl,.tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:380px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 22px 12px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:6px}}
.qs{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.25;color:{PAPER};opacity:.9;margin-bottom:10px}}
.cmp{{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;align-items:center}}
.cl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.08em;color:{MUTE}}}
.cv{{font-family:'Anton',sans-serif;font-size:40px;line-height:1.05;color:{PAPER};white-space:nowrap}}
.old{{color:{MUTE};text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px}}
.qa{{margin-top:8px;font-family:'Archivo Black',sans-serif;font-size:10.5px;letter-spacing:.07em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:448px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:10px}}
.row{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}
.s{{background:#15151b;height:196px;box-sizing:border-box;padding:10px 10px}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em}}
.sv{{font-family:'Anton',sans-serif;font-size:24px;line-height:1.05;color:{PAPER};margin-top:6px}}
.ss{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.25;color:{PAPER};margin-top:8px;opacity:.92}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.22;color:{PAPER}}}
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
