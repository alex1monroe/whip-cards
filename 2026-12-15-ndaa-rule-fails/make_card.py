#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House rejects NDAA rule 212-216 (Dec 15, 2026).
Sources:
  Jake Sherman / Punchbowl, X 2132957637952041326 (4:55 PM ET): rule for the NDAA defeated, held open 49 minutes, 212-216.
  Lisa Desjardins / PBS NewsHour, X 2132957718868590932 (4:55 PM ET): fails 212-216, four GOP rebels held, no Democrats swayed.
  Lisa Desjardins X 2132955246687048007 (4:45 PM ET): GOP no's Burchett, Davidson, Luna, Massie, Spartz; X 2132955719343198719 (4:47 PM ET): Luna now a yes.
  Manu Raju / CNN X 2132950340840353917 (4:26 PM ET): a version of the NDAA has passed each of the last 65 years.
  Our FISA UPDATE 3:30 PM ET X 2132936368032469193; Dec 10 card X 2131138897211965597 (combined rule failed 197-224).
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-ndaa-rule-fails"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3ddc84"
TL = [("DEC. 10", "Combined NDAA + FISA rule fails, 197&ndash;224", ""),
      ("DEC. 14", "Rules splits the defense and FISA rules", ""),
      ("1:52 PM", "FISA 702 vote pulled", ""),
      ("4:55 PM", "Defense bill rule fails, 212&ndash;216", "now"),
      ("JAN. 3", "119th Congress ends", "end")]
tl = "".join(f'<div class="ti {c}"><div class="td">{d}</div><div class="tk"></div><div class="tt">{t}</div></div>' for d, t, c in TL)
html = wrap(f"""
<div class="footer"><span>Sources: Punchbowl News; PBS NewsHour; CNN; Politico (Dec. 10). GOP no votes per floor reports, before official roll call.</span><span>Whip illustration &middot; Dec. 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">UPDATE</span><span class="tc">&middot; DEFENSE BILL</span></div>
<div class="h1">HOUSE REJECTS <span class="r">THE DEFENSE BILL RULE</span></div>
<div class="board">
  <div class="ct">NDAA RULE (H.RES. 1699) RULE FOR THE NDAA (H.RES. 1699) &middot; HOUSE FLOORmiddot; HOUSE VOTE</div>
  <div class="bar"><div class="bl">YES</div><div class="bt"><div class="bf y" style="width:{212/216*100:.1f}%"></div></div><div class="bn">212</div></div>
  <div class="bar"><div class="bl">NO</div><div class="bt"><div class="bf n" style="width:100%"></div></div><div class="bn n">216</div></div>
  <div class="note">Held open <b>49 minutes</b>. Four Republicans stayed no: Burchett, Davidson, Massie, Spartz.</div>
</div>
<div class="tlp">
  <div class="ct">HOW THE DEFENSE BILL GOT HERE</div>
  <div class="line"></div>
  <div class="tls">{tl}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The House can&rsquo;t start debate on the annual defense policy bill until it passes a rule. A version of the NDAA has passed <b>65 years in a row</b>. The FISA 702 vote is still off.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 22% 58%,#5a0a12 0%,#2a0a14 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .r{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:12px}}
.board{{position:absolute;left:48px;top:204px;width:500px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 18px 10px}}
.bar{{display:flex;align-items:center;gap:12px;height:62px}}
.bl{{width:52px;font-family:'Archivo Black',sans-serif;font-size:20px;color:{PAPER}}}
.bt{{flex:1;height:38px;background:#1c1c22}}
.bf{{height:100%}} .bf.y{{background:#6a6a72}} .bf.n{{background:{RED}}}
.bn{{width:70px;text-align:right;font-family:'Anton',sans-serif;font-size:40px;color:{PAPER}}} .bn.n{{color:{RED}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;color:{PAPER};margin-top:16px;line-height:1.35}}
.note b{{color:{YEL}}}
.tlp{{position:absolute;left:564px;right:48px;top:204px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.line{{position:absolute;left:30px;right:30px;top:118px;height:4px;background:linear-gradient(90deg,#4a4a52 0%,#4a4a52 62%,{RED} 74%,#4a4a52 86%)}}
.tls{{position:absolute;left:14px;right:14px;top:62px;display:flex;justify-content:space-between}}
.ti{{width:108px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.td{{font-family:'Anton',sans-serif;font-size:22px;color:{PAPER};height:40px;display:flex;align-items:flex-end;line-height:1}}
.ti.now .td{{color:{RED};font-size:28px}} .ti.end .td{{color:{YEL}}}
.tk{{width:18px;height:18px;border-radius:50%;background:#6a6a72;border:3px solid #09090b;margin-top:9px}}
.ti.now .tk{{background:{RED};width:26px;height:26px;margin-top:5px;box-shadow:0 0 0 5px rgba(255,45,42,.3)}}
.ti.end .tk{{background:{YEL}}}
.tt{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.28;color:{PAPER};margin-top:12px}}
.ti.now .tt{{color:{RED};font-weight:900}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:28px;padding:10px 26px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.25;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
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
