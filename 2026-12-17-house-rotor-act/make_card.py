#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House passes ROTOR Act (H.R. 7613, Senate amendment) 413-9, Roll no. 367, 10:41 PM ET Dec 16, 2026; heads to President.
Primary: clerk.house.gov/evs/2026/roll367.xml (413-9, 2/3 yea-and-nay, 16-Dec-2026 10:41 PM); Congress.gov API H.R. 7613 actions
(Passed Senate with an amendment by voice vote Dec 10); engrossed Senate amendment text BILLS-119hr7613eas: Sec. 101 ADS-B In by Dec 31, 2031;
Sec. 106 'sensitive government mission' excludes routine/proficiency flights; Sec. 201 (10 USC 2656) FAA-DoD memorandum updated by Dec 31, 2027;
Sec. 3 findings: Jan 29, 2025 midair collision near DCA, 67 lives. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-house-rotor-act"
html = wrap(f"""
<div class="footer"><span>Sources: clerk.house.gov, Roll Call 367, Dec. 16; Congress.gov, H.R. 7613 actions and Senate amendment text</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; INFRASTRUCTURE &middot; AIR SAFETY</span></div>
<div class="h1">HOUSE PASSES ROTOR ACT. <span class="y">AIR SAFETY BILL HEADS TO TRUMP</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">HOW WE GOT HERE</div>
    <div class="tl2">
      <div class="step"><div class="dot veto"></div><div><div class="sd r">JAN. 29, 2025</div><div class="sx">Army helicopter and American Airlines jet collide near Reagan National; 67 killed</div></div></div>
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 10, 2026</div><div class="sx">Senate passes the final deal by voice vote</div></div></div>
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 16 &middot; 10:41 PM ET</div><div class="sx">House agrees, 413-9</div></div></div>
      <div class="step"><div class="dot on"></div><div><div class="sd">NEXT</div><div class="sx">President Trump&rsquo;s desk</div></div></div>
    </div>
  </div>
  <div class="chg">
    <div class="dh">WHAT THE BILL REQUIRES</div>
    <div class="flow">
      <div class="box now"><div class="bk">COCKPITS</div><div class="bt">ADS-B IN</div><div class="bs">Traffic alerts for pilots, required by Dec. 31, 2031</div></div>
      <div class="box"><div class="bk">MILITARY FLIGHTS</div><div class="bt">BROADCAST</div><div class="bs">Routine and proficiency flights lose the ADS-B Out exemption</div></div>
      <div class="box"><div class="bk">FAA + PENTAGON</div><div class="bt">NEW PACT</div><div class="bs">Updated airspace safety agreement due by end of 2027</div></div>
    </div>
    <div class="bar"><div class="bl">HOUSE VOTE DEC. 16</div><div class="track"><div class="fill"></div><div class="mark"><span>2/3 LINE</span></div></div><div class="bv">413-9</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">If signed, more aircraft must <b>show pilots nearby traffic</b>, and fewer military flights can fly dark near busy airports like Reagan National.</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#0f3a66 0%,#0b1a33 44%,#09090b 84%)", YEL) + f"""
.h1{{font-size:47px}}
.dot.veto{{background:{RED};border-color:{RED};border-radius:3px}}
.sd.r{{color:{RED}}}
.step{{margin-bottom:8px}}
.flow{{display:flex;align-items:stretch;gap:10px;margin-top:6px}}
.box{{flex:1;background:#16161b;border:2px solid #34343c;padding:8px 12px 10px}}
.box.now{{border-color:{YEL};background:#2a2410}}
.bk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE}}}
.box.now .bk{{color:{YEL}}}
.bt{{font-family:'Anton',sans-serif;font-size:32px;line-height:1.05;color:{PAPER}}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{PAPER};opacity:.88}}
.bar{{display:flex;align-items:center;gap:12px;margin-top:24px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};width:96px;line-height:1.2}}
.track{{position:relative;flex:1;height:26px;background:#1c1c22;border:1px solid #34343c}}
.fill{{position:absolute;left:0;top:0;bottom:0;width:{413/422*100:.2f}%;background:linear-gradient(90deg,{YEL},#ffb000)}}
.mark{{position:absolute;left:66.67%;top:-8px;bottom:-8px;width:3px;background:{RED}}}
.mark span{{position:absolute;top:-16px;left:-22px;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.1em;color:{RED};white-space:nowrap}}
.bv{{font-family:'Anton',sans-serif;font-size:30px;color:{YEL}}}
.mt{{font-size:21px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
