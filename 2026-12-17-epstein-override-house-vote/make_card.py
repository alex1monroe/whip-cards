#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House overrides President Trump's veto of the Epstein Files Transparency Act II (H.R. 185), Dec 17, 2026.
Primary: clerk.house.gov roll call (vote.json beside this file, parsed from clerk EVS XML); Congress.gov H.R. 185 actions; U.S. Const. Art. I, Sec. 7.
Senate step: no time set when built (Senate floor schedule, senate.gov). Does not post."""
import sys, json
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-epstein-override-house-vote"
v = json.load(open(OUT / "vote.json"))
Y, N, P, NV, ROLL, TM = v["yea"], v["nay"], v.get("present", 0), v.get("not_voting", 0), v["roll"], v["time_et"]
voting = Y + N
need = -(-2 * voting // 3)  # ceil(2/3 of yea+nay)
fillpct = Y / voting * 100
SENATE = v.get("senate_note", "No time set yet")
html = wrap(f"""
<div class="footer"><span>Sources: clerk.house.gov, Roll Call {ROLL}, Dec. 17; Congress.gov, H.R. 185 actions; senate.gov floor schedule; U.S. Const., Art. I, Sec. 7</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS &middot; EPSTEIN FILES</span></div>
<div class="h1">HOUSE OVERRIDES EPSTEIN FILES VETO. <span class="y">SENATE IS NEXT</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">THE HOUSE VOTE &middot; ROLL CALL {ROLL}</div>
    <div class="big"><span class="yv">{Y}</span><span class="dash">-</span><span class="nv">{N}</span></div>
    <div class="cap">Dec. 17 &middot; {TM} ET</div>
    <div class="need">Two-thirds of members voting: <b>{need}</b> needed</div>
  </div>
  <div class="chg">
    <div class="dh">THE OVERRIDE PATH <span class="sub">TWO-THIRDS IN EACH CHAMBER</span></div>
    <div class="flow">
      <div class="box done"><div class="bk">STEP 1 &middot; DONE</div><div class="bt">HOUSE &#10003;</div><div class="bs">Overrode, {Y}-{N}</div></div>
      <div class="arr">&#9654;</div>
      <div class="box now"><div class="bk">STEP 2 &middot; NEXT</div><div class="bt">SENATE</div><div class="bs">Own roll call; {SENATE}</div></div>
      <div class="arr">&#9654;</div>
      <div class="box law"><div class="bk">RESULT</div><div class="bt">LAW</div><div class="bs">If two-thirds of senators agree</div></div>
    </div>
    <div class="bar"><div class="bl">HOUSE YEAS VS. 2/3 LINE</div><div class="track"><div class="fill"></div><div class="mark"><span>2/3 LINE</span></div></div><div class="bv">{Y}</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The veto now goes to the Senate. If two-thirds of senators vote to override, H.R. 185 <b>becomes law without the President&rsquo;s signature</b>.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#6a0a12 0%,#2e0714 42%,#09090b 84%)", YEL) + f"""
.h1{{font-size:50px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.pen{{width:360px}}
.big{{font-family:'Anton',sans-serif;font-size:100px;line-height:1;margin-top:10px;white-space:nowrap}}
.yv{{color:{YEL}}} .nv{{color:{PAPER}}} .dash{{color:{MUTE};margin:0 6px}}
.cap{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{PAPER};margin-top:8px}}
.need{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;color:{PAPER};margin-top:12px;opacity:.9}}
.need b{{color:{RED}}}
.flow{{display:flex;align-items:stretch;gap:8px;margin-top:6px}}
.box{{flex:1;background:#16161b;border:2px solid #34343c;padding:8px 12px 9px}}
.box.done{{border-color:#c8c4ba;background:#1d1d22}}
.box.now{{border-color:{YEL};background:#2a2410}}
.box.law{{border-color:#34343c}}
.bk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE}}}
.box.now .bk{{color:{YEL}}}
.bt{{font-family:'Anton',sans-serif;font-size:34px;line-height:1.05;color:{PAPER}}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{PAPER};opacity:.85}}
.arr{{align-self:center;color:{RED};font-size:20px}}
.bar{{display:flex;align-items:center;gap:12px;margin-top:24px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};width:110px;line-height:1.2}}
.track{{position:relative;flex:1;height:26px;background:#1c1c22;border:1px solid #34343c}}
.fill{{position:absolute;left:0;top:0;bottom:0;width:{fillpct:.2f}%;background:linear-gradient(90deg,{YEL},#ffb000)}}
.mark{{position:absolute;left:66.67%;top:-8px;bottom:-8px;width:3px;background:{RED}}}
.mark span{{position:absolute;top:-16px;left:-22px;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.1em;color:{RED};white-space:nowrap}}
.bv{{font-family:'Anton',sans-serif;font-size:30px;color:{YEL}}}
.mt{{font-size:21px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
