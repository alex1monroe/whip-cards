#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): State Department takes some systems offline after a "potential security incident" (Reuters, internal memo, Dec 17 2026).
Primary: Reuters (Raphael Satter, Humeyra Pamuk), Dec 17 2026 ~1:10 PM ET:
https://www.reuters.com/world/us/us-state-department-takes-some-systems-offline-following-potential-security-2026-12-17/
Missouri: governor.mo.gov press release Dec 15 2026 + Executive Order 26-23 (sos.mo.gov), expires March 31, 2027.
Timeline = Whip's ai-cyberattacks thread context. State Dept item NOT linked to the wave (Reuters could not establish cause). Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, "/home/box/whip/breaking/2026-12-17-ogles-ethics-referral")
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-state-dept-systems-offline"
STEPS = [("DEC. 14", "~80 government bodies hit, incl. NASA, Energy Dept., Patent Office", "done"),
         ("DEC. 15", "Missouri declares a cyber state of emergency, through March 31, 2027", "done"),
         ("DEC. 16", "Justice Department confirms it was hit", "done"),
         ("DEC. 17", "State Dept. takes some systems offline", "on")]
steps = "".join(f'<div class="step"><div class="dot {c}"></div><div><div class="sd">{d}</div><div class="st">{t}</div></div></div>' for d, t, c in STEPS)
FACTS = [("ACTION", "Some systems taken offline"),
         ("TRIGGER", "A &ldquo;potential security incident,&rdquo; per an internal memo"),
         ("PROBE", "Cyber Incident Response Team is investigating"),
         ("UNKNOWN", "Severity, impact and cause not established"),
         ("STATE DEPT.", "No public comment yet")]
rows = "".join(f'<div class="row"><div class="kd">{k}</div><div class="wh">{v}</div></div>' for k, v in FACTS)
html = wrap(f"""
<div class="footer"><span>Sources: Reuters (Dec. 17), citing an internal State Department memo; Reuters (Dec. 14); Missouri Executive Order 26-23 (Dec. 15)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CYBER &middot; AI HACKING WAVE</span></div>
<div class="h1">STATE DEPT. TAKES <span class="y">SYSTEMS OFFLINE</span></div>
<div class="panel">
  <div class="pen">
    <div class="sk">THE WEEK SO FAR</div>
    <div class="tl2">{steps}</div>
  </div>
  <div class="chg">
    <div class="dh"><span class="new">NEW</span>STATE DEPARTMENT</div>
    {rows}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The department is investigating <b>a potential incident, not a confirmed hack.</b> No official has tied it to the hacking wave hitting other agencies.</div>
</div>
""", css("radial-gradient(ellipse at 70% 38%,#0a2a6a 0%,#0b1636 44%,#09090b 86%)", YEL) + f"""
.h1{{font-size:62px}}
.pen{{width:420px}}
.st{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.2;color:{PAPER};margin-top:1px}}
.chg{{flex:1;padding:14px 24px 0}}
.dh{{display:flex;align-items:center;gap:12px;font-family:'Anton',sans-serif;font-size:30px;color:{PAPER};letter-spacing:.02em;margin-bottom:4px}}
.new{{background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;padding:5px 9px 4px}}
.row{{display:flex;align-items:center;gap:14px;margin-top:8px}}
.kd{{flex:0 0 118px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#09090b;background:{YEL};padding:6px 8px 5px;text-align:center}}
.wh{{font-family:'Inter',sans-serif;font-weight:800;font-size:17.5px;line-height:1.2;color:{PAPER}}}
.mt{{font-size:22px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
