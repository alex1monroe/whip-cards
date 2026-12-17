#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): President Trump vetoed the Epstein Files Transparency Act II (H.R. 185); House override vote Dec 17.
Primary: White House veto message "Congressional Bill H.R. 185 Vetoed" (published 11:58 PM ET Dec 16, 2026: "patently UNCONSTITUTIONAL",
would harm victims by publicizing private information, burdens DOJ); Congress.gov H.R. 185 actions (House 419-4 Roll no. 333 Dec 1;
Senate UC Dec 2; Presented Dec 4); House Majority Leader schedule (Thu Dec 17: meets 9:00 AM, Veto Message to Accompany H.R. 185, votes 10:15 AM);
@RepThomasMassie X 2133443940363943936 (override motion Dec 17, 9 AM, one hour of debate). Override rule: U.S. Const. Art. I, Sec. 7. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-epstein-veto-override"
html = wrap(f"""
<div class="footer"><span>Sources: White House veto message, Dec. 16; Congress.gov, H.R. 185 actions; House Majority Leader floor schedule; @RepThomasMassie; U.S. Const., Art. I, Sec. 7</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS &middot; EPSTEIN FILES</span></div>
<div class="h1">TRUMP VETOES EPSTEIN FILES ACT II. <span class="y">OVERRIDE VOTE TODAY</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">HOW WE GOT HERE</div>
    <div class="tl2">
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 1</div><div class="sx">House passes it, 419-4</div></div></div>
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 2</div><div class="sx">Senate passes it by unanimous consent</div></div></div>
      <div class="step"><div class="dot veto"></div><div><div class="sd r">DEC. 16 &middot; LATE NIGHT</div><div class="sx">President vetoes it, calling it unconstitutional and harmful to victims&rsquo; privacy</div></div></div>
      <div class="step"><div class="dot on"></div><div><div class="sd">DEC. 17 &middot; 9:00 AM ET</div><div class="sx">House debates override; votes expected 10:15 AM ET</div></div></div>
    </div>
  </div>
  <div class="chg">
    <div class="dh">THE OVERRIDE PATH <span class="sub">TWO-THIRDS IN EACH CHAMBER</span></div>
    <div class="flow">
      <div class="box now"><div class="bk">STEP 1 &middot; TODAY</div><div class="bt">HOUSE</div><div class="bs">Needs two-thirds of members voting</div></div>
      <div class="arr">&#9654;</div>
      <div class="box"><div class="bk">STEP 2</div><div class="bt">SENATE</div><div class="bs">Votes only if the House overrides</div></div>
      <div class="arr">&#9654;</div>
      <div class="box law"><div class="bk">RESULT</div><div class="bt">LAW</div><div class="bs">No signature needed</div></div>
    </div>
    <div class="bar"><div class="bl">DEC. 1 HOUSE VOTE</div><div class="track"><div class="fill"></div><div class="mark"><span>2/3 LINE</span></div></div><div class="bv">419-4</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">If both chambers override, the bill becomes law and survivors, state attorneys general and members of Congress <b>can sue the Justice Department</b> over Epstein files it withholds.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#6a0a12 0%,#2e0714 42%,#09090b 84%)", YEL) + f"""
.h1{{font-size:52px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.dot.veto{{background:{RED};border-color:{RED};border-radius:3px}}
.sd.r{{color:{RED}}}
.step{{margin-bottom:7px}}
.flow{{display:flex;align-items:stretch;gap:8px;margin-top:6px}}
.box{{flex:1;background:#16161b;border:2px solid #34343c;padding:8px 12px 9px}}
.box.now{{border-color:{YEL};background:#2a2410}}
.box.law{{border-color:#c8c4ba}}
.bk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE}}}
.box.now .bk{{color:{YEL}}}
.bt{{font-family:'Anton',sans-serif;font-size:34px;line-height:1.05;color:{PAPER}}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{PAPER};opacity:.85}}
.arr{{align-self:center;color:{RED};font-size:20px}}
.bar{{display:flex;align-items:center;gap:12px;margin-top:22px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};width:96px;line-height:1.2}}
.track{{position:relative;flex:1;height:26px;background:#1c1c22;border:1px solid #34343c}}
.fill{{position:absolute;left:0;top:0;bottom:0;width:{419/423*100:.2f}%;background:linear-gradient(90deg,{YEL},#ffb000)}}
.mark{{position:absolute;left:66.67%;top:-8px;bottom:-8px;width:3px;background:{RED}}}
.mark span{{position:absolute;top:-16px;left:-22px;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.1em;color:{RED};white-space:nowrap}}
.bv{{font-family:'Anton',sans-serif;font-size:30px;color:{YEL}}}
.mt{{font-size:20px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
