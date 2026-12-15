#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Border Patrol agent charged with murder in Alex Pretti's Jan. 24 shooting death (Dec 15, 2026).
Sources:
  AP (Tim Sullivan), via PBS NewsHour syndication, 2:45 PM ET Dec 15: Jesus Ochoa, 44, charged in Hennepin County with
    second-degree murder; Pretti, 37, ICU nurse at a VA hospital; shot Jan. 24; state sued in March for evidence;
    DOJ civil rights probe opened; Trump administration has suggested state prosecutors lack jurisdiction.
  CBS Minnesota (complaint): two counts of second-degree murder in Hennepin County District Court (with intent, not
    premeditated; without intent while committing a felony, second-degree assault with a firearm); max 40 years each;
    nationwide warrant, $1M bail; not in custody; Nicollet Ave. near 26th St.; Ochoa June 29 statement ("reaching motion").
  Star Tribune (Jeff Day): Ochoa a CBP agent since 2018, from McAllen, Texas; second agent Raymundo Gutierrez not charged,
    investigation ongoing; requests for comment sent to DHS, DOJ, White House.
  CBS News national; MPR News; Fox News; CNBC; NBC; NYT.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-pretti-agent-charged"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

TL = [("JAN. 24", "Pretti shot on Nicollet Ave. in Minneapolis", ""),
      ("MARCH", "Minnesota sues federal government for evidence", ""),
      ("JULY", "Some federal evidence handed over; state says it later stopped", ""),
      ("TODAY", "Hennepin County charges agent Jesus Ochoa", "now"),
      ("NEXT", "Arrest and first court appearance", "end")]
tl = "".join(f'<div class="ti {c}"><div class="td">{d}</div><div class="tk"></div><div class="tt">{t}</div></div>' for d, t, c in TL)

# simple Minnesota outline (stylized, not to scale) with a Minneapolis pin
MAP = f"""<svg viewBox="0 0 200 230" width="150" height="172">
<path d="M22 8 L104 8 L108 20 L128 22 L150 34 L192 30 L150 70 L124 92 L124 128 L138 150 L140 222 L22 222 L22 120 L14 70 Z"
 fill="#1a2a5e" stroke="{YEL}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="102" cy="168" r="16" fill="rgba(255,45,42,.3)"/>
<circle cx="102" cy="168" r="8" fill="{RED}" stroke="{PAPER}" stroke-width="2.5"/>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Sources: AP; Hennepin County criminal complaint, as reported by CBS Minnesota and the Minnesota Star Tribune; MPR News; CBS News</span><span>Whip illustration &middot; Dec. 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; MINNEAPOLIS</span></div>
<div class="h1">BORDER PATROL AGENT <span class="r">CHARGED WITH MURDER</span></div>
<div class="board">
  <div class="ct">THE CHARGES &middot; HENNEPIN COUNTY</div>
  <div class="who"><div class="nm">JESUS OCHOA, 44</div><div class="ag">U.S. Border Patrol agent &middot; with CBP since 2018</div></div>
  <div class="cnt"><span class="cn">COUNT 1</span><span class="cx">Second-degree murder, with intent</span></div>
  <div class="cnt"><span class="cn">COUNT 2</span><span class="cx">Second-degree murder, without intent, during a felony</span></div>
  <div class="note">Filed by County Attorney Mary Moriarty. Nationwide arrest warrant; not in custody.</div>
</div>
<div class="tlp">
  <div class="ct">ALEX PRETTI CASE</div>
  <div class="mapw">{MAP}<div class="pin">MINNEAPOLIS<br><span>Nicollet Ave. &amp; 26th St.</span></div></div>
  <div class="line"></div>
  <div class="tls">{tl}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">A charge, not a conviction. A state is prosecuting a federal agent. Ochoa told federal investigators he saw a <b>&ldquo;reaching motion.&rdquo;</b> A second agent who fired was not charged. No comment yet from DHS, DOJ or the White House.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 40%,#5a0a2a 0%,#2a0820 42%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .r{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.board{{position:absolute;left:48px;top:204px;width:440px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 18px 10px}}
.who{{border-left:6px solid {RED};padding-left:12px;margin-bottom:10px}}
.nm{{font-family:'Anton',sans-serif;font-size:34px;color:{PAPER};letter-spacing:.02em;line-height:1.05}}
.ag{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;color:{YEL}}}
.cnt{{display:flex;align-items:center;gap:12px;height:44px;border-bottom:1px solid #26262c}}
.cn{{flex:0 0 auto;font-family:'Anton',sans-serif;font-size:18px;letter-spacing:.05em;color:{INK};background:{YEL};padding:2px 8px 1px}}
.cx{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;color:{PAPER};line-height:1.15}}
.note{{font-family:'Inter',sans-serif;font-weight:600;font-size:13px;color:#c9c5bb;margin-top:12px;line-height:1.3}}
.tlp{{position:absolute;left:504px;right:48px;top:204px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.mapw{{position:absolute;right:16px;top:10px;display:flex;align-items:flex-start;gap:6px;opacity:.95}}
.mapw svg{{width:62px;height:72px}}
.pin{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em;color:{RED};margin-top:30px;line-height:1.2}}
.pin span{{font-family:'Inter',sans-serif;font-weight:700;font-size:11px;letter-spacing:0;color:{MUTE}}}
.line{{position:absolute;left:30px;right:30px;top:140px;height:4px;background:linear-gradient(90deg,#4a4a52 0%,#4a4a52 64%,{RED} 76%,#4a4a52 90%)}}
.tls{{position:absolute;left:12px;right:12px;top:84px;display:flex;justify-content:space-between}}
.ti{{width:116px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.td{{font-family:'Anton',sans-serif;font-size:22px;color:{PAPER};height:40px;display:flex;align-items:flex-end;line-height:1}}
.ti.now .td{{color:{RED};font-size:30px}} .ti.end .td{{color:{YEL}}}
.tk{{width:18px;height:18px;border-radius:50%;background:#6a6a72;border:3px solid #09090b;margin-top:9px}}
.ti.now .tk{{background:{RED};width:26px;height:26px;margin-top:5px;box-shadow:0 0 0 5px rgba(255,45,42,.3)}}
.ti.end .tk{{background:{YEL}}}
.tt{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.28;color:{PAPER};margin-top:12px}}
.ti.now .tt{{color:{RED};font-weight:900}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:28px;padding:10px 26px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.27;letter-spacing:-.01em;color:{PAPER}}}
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
