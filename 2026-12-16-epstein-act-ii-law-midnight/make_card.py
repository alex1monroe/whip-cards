#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Epstein Files Transparency Act II (H.R. 185) becomes law at 12:01 AM ET Dec 17 without signature unless vetoed.
Primary: Congress.gov H.R. 185 actions (House 419-4 Roll no. 333 Dec 1; Senate UC Dec 2; Presented to President Dec 4; no later action)
and enrolled text (state AG / victim suits, victim access to unredacted records, Member of Congress access + suits).
10-day clock: U.S. Const. Art. I, Sec. 7 (Sundays excepted): Dec 5 = day 1 ... Dec 16 = day 10. Illustration only. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-epstein-act-ii-law-midnight"
days = [(5,"FRI",1),(6,"SUN",None),(7,"MON",2),(8,"TUE",3),(9,"WED",4),(10,"THU",5),(11,"FRI",6),(12,"SAT",7),(13,"SUN",None),(14,"MON",8),(15,"TUE",9),(16,"WED",10)]
cells = "".join(f'<div class="c {"sun" if n is None else ("last" if n==10 else "")}"><div class="cd">{w}</div><div class="cn">DEC. {d}</div><div class="cc">{"SKIP" if n is None else "DAY "+str(n)}</div></div>' for d,w,n in days)
html = wrap(f"""
<div class="footer"><span>Sources: Congress.gov, H.R. 185 actions and enrolled bill text; U.S. Constitution, Art. I, Sec. 7</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS &middot; EPSTEIN FILES</span></div>
<div class="h1">EPSTEIN FILES ACT II: LAW AT <span class="y">MIDNIGHT</span> UNLESS VETOED</div>
<div class="panel">
  <div class="pen">
    <div class="sk">HOW WE GOT HERE</div>
    <div class="tl2">
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 1</div><div class="sx">House passes it, 419-4</div></div></div>
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 2</div><div class="sx">Senate passes it by unanimous consent</div></div></div>
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 4</div><div class="sx">Presented to the President</div></div></div>
      <div class="step"><div class="dot on"></div><div><div class="sd">12:01 AM ET &middot; DEC. 17</div><div class="sx">Law without his signature, unless he vetoes it first</div></div></div>
    </div>
  </div>
  <div class="chg">
    <div class="dh">THE 10-DAY CLOCK <span class="sub">SUNDAYS DON&rsquo;T COUNT</span></div>
    <div class="cal">{cells}</div>
    <div class="note">No signature or veto on record at Congress.gov as of 7:30 PM ET Dec. 16</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Survivors, state attorneys general and members of Congress <b>could sue the Justice Department</b> over Epstein files it withholds or redacts.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#5a0a14 0%,#2a0716 42%,#09090b 84%)", YEL) + f"""
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.cal{{display:grid;grid-template-columns:repeat(6,1fr);gap:7px}}
.c{{background:#16161b;border:2px solid #34343c;padding:6px 8px 7px;height:82px}}
.c .cd{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE}}}
.c .cn{{font-family:'Anton',sans-serif;font-size:21px;color:{PAPER};margin-top:2px}}
.c .cc{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:{YEL};margin-top:2px}}
.c.sun{{opacity:.38;border-style:dashed}} .c.sun .cc{{color:{MUTE}}}
.c.last{{border-color:{RED};background:#3a0c12}} .c.last .cc{{color:{RED}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;color:{MUTE};margin-top:9px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
