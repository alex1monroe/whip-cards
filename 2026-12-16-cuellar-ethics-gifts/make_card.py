#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House Ethics investigative subcommittee finds substantial reason to believe Rep. Henry Cuellar (D-TX)
accepted >$600,000 in impermissible gifts (compensation to his wife from foreign entities); 4 counts; recommends censure + fine >$600,000;
sanctions left to 120th Congress. Primary: Ethics Committee statement Dec 16 2026, SAV, Cuellar response. Illustration only. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "breaking-cuellar-ethics-gifts"
html = wrap(f"""
<div class="footer"><span>Sources: House Committee on Ethics statement, Statement of Alleged Violations and Rep. Cuellar&rsquo;s response, Dec. 16, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; CONGRESS &middot; ETHICS</span></div>
<div class="h1">ETHICS PANEL CITES CUELLAR OVER <span class="y">$600K+</span> IN GIFTS</div>
<div class="panel">
  <div class="pen">
    <div class="sk">THE FOUR COUNTS</div>
    <div class="cnt"><div class="num">3</div><div class="ct">House Gift Rule and/or conflict-of-interest standards</div></div>
    <div class="cnt"><div class="num">1</div><div class="ct">Incomplete, inaccurate financial disclosure statements</div></div>
    <div class="nf"><b>NOT FOUND:</b> substantial evidence of federal bribery (no quid pro quo)</div>
  </div>
  <div class="chg">
    <div class="sk">WHAT HAPPENS NEXT</div>
    <div class="tl2">
      <div class="step"><div class="dot done"></div><div><div class="sd">DEC. 16</div><div class="sx">Subcommittee sends findings; recommends censure and a fine over $600,000</div></div></div>
      <div class="step"><div class="dot on"></div><div><div class="sd">120TH CONGRESS (2027)</div><div class="sx">Ethics Committee decides on sanctions after an adjudicatory process</div></div></div>
    </div>
    <div class="q"><span class="qk">CUELLAR:</span> &ldquo;Did my family receive impermissible gifts because I was a Member of Congress? My answer is absolutely not.&rdquo;</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The panel says the gifts came as <b>pay to his wife from foreign entities.</b> Cuellar says it was for her consulting work. No sanction this Congress.</div>
</div>
""", css("radial-gradient(ellipse at 70% 38%,#3d1466 0%,#1d0b3a 42%,#09090b 84%)") + f"""
.pen{{width:390px}}
.cnt{{display:flex;gap:14px;align-items:center;margin-top:12px;border-top:1px solid #26262c;padding-top:8px}}
.num{{flex:0 0 56px;height:56px;background:{YEL};color:#09090b;font-family:'Anton',sans-serif;font-size:40px;display:flex;align-items:center;justify-content:center}}
.ct{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.2;color:{PAPER}}}
.nf{{margin-top:14px;font-family:'Inter',sans-serif;font-weight:700;font-size:13.5px;line-height:1.25;color:{PAPER};border-left:4px solid {RED};padding-left:10px}}
.nf b{{color:{RED};font-family:'Archivo Black',sans-serif;font-weight:400;letter-spacing:.06em}}
.chg{{padding:14px 24px 0}}
.q{{margin-top:6px;font-family:'Inter',sans-serif;font-weight:800;font-style:italic;font-size:15px;line-height:1.25;color:{PAPER};background:#17171d;border-left:5px solid #6fd3ff;padding:8px 12px}}
.qk{{font-style:normal;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#6fd3ff}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
