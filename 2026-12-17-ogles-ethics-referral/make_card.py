#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House Ethics Committee report on Rep. Andy Ogles (R-Tenn.), released Dec 17, 2026; refers evidence to DOJ.
Primary: https://ethics.house.gov/wp-content/uploads/2026/12/Committee-Report-Rep.-Ogles.pdf (copy in src/). Other side: Ogles' Jan. 27, 2025
letter to the Committee (Appendix B) and May 23, 2024 statement quoted in the report. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "breaking-ogles-ethics-referral"
FIND = [
  ("LOAN", "Reported an inflated campaign loan to draw donors, then tried to conceal it"),
  ("DONORS", "Steered over-limit donations to an unregistered committee; $15,000 moved to his personal account"),
  ("DISCLOSURE", "Left items off his financial disclosures, including a $20,000 &ldquo;consulting fee&rdquo;"),
  ("TESTIMONY", "Invoked the Fifth Amendment and did not testify"),
]
rows = "".join(f'<div class="row"><div class="kd">{k}</div><div class="wh">{w}</div></div>' for k, w in FIND)
html = wrap(f"""
<div class="footer"><span>Source: House Committee on Ethics, &ldquo;In the Matter of Allegations Relating to Representative Andy Ogles,&rdquo; Dec. 17, 2026; Appendix B (Ogles letter)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; CONGRESS &middot; ETHICS</span></div>
<div class="h1">HOUSE ETHICS SENDS OGLES CASE TO <span class="y">THE JUSTICE DEPT.</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">2022 LOAN 2022 CAMPAIGN LOAN &middot; FEC REPORTmiddot; FEC REPORT</div>
    <div class="lb">REPORTED</div>
    <div class="bar"><div class="fill r" style="width:100%"></div></div>
    <div class="amt r">$320,000</div>
    <div class="lb">ACTUALLY TRANSFERRED</div>
    <div class="bar"><div class="fill y" style="width:6.25%"></div></div>
    <div class="amt y">$20,000</div>
  </div>
  <div class="chg">
    <div class="dh">WHAT THE COMMITTEE FOUND <span class="sub">REP. ANDY OGLES (R-TENN.)</span></div>
    {rows}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The committee closed its case and <b>referred evidence of possible federal crimes to DOJ</b>, which decides on charges. Ogles has called the $320,000 figure a reporting mistake.</div>
</div>
""", css("radial-gradient(ellipse at 70% 38%,#7a0a14 0%,#330717 44%,#09090b 86%)") + f"""
.h1{{font-size:52px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.pen{{width:330px}}
.lb{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{PAPER};margin-top:16px}}
.bar{{height:20px;background:#1c1c22;border:1px solid #34343c;margin-top:6px;position:relative}}
.fill{{position:absolute;left:0;top:0;bottom:0}}
.fill.r{{background:linear-gradient(90deg,{RED},#ff6a3d)}} .fill.y{{background:{YEL}}}
.amt{{font-family:'Anton',sans-serif;font-size:44px;line-height:1;margin-top:4px}}
.amt.r{{color:{RED}}} .amt.y{{color:{YEL}}}
.row{{display:flex;align-items:center;gap:14px;margin-top:9px}}
.kd{{flex:0 0 118px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#09090b;background:{YEL};padding:6px 8px 5px;text-align:center}}
.wh{{font-family:'Inter',sans-serif;font-weight:800;font-size:17px;line-height:1.2;color:{PAPER}}}
.mt{{font-size:20px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
