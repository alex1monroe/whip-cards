#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): U.S.-Colombia Framework for an Agreement on Reciprocal Trade, Dec 16 2026.
Primary: White House joint statement (Dec 16 2026); USTR fact sheet (two-way trade >$54B in 2025; final text "in the coming weeks");
USTR X post 2133347595779178721 (6:44 PM ET). Statement names no specific Colombian goods (coffee/flowers not mentioned). Illustration only. Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "breaking-us-colombia-trade-framework"
CO = ["Eliminate remaining tariffs and quotas on U.S. farm goods", "Remove barriers to U.S. ethanol and dairy", "Accept U.S. auto standards", "No digital services taxes"]
US = ["Preferential or most-favored-nation treatment for <b>certain</b> Colombian exports", "Take Colombia&rsquo;s commitments into account in some tariff actions"]
li = lambda xs: "".join(f'<div class="li"><span class="bx"></span><span>{x}</span></div>' for x in xs)
html = wrap(f"""
<div class="footer"><span>Sources: White House joint statement and USTR fact sheet, Dec. 16, 2026; @USTradeRep on X</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; GLOBAL TRADE &middot; COLOMBIA</span></div>
<div class="h1">U.S.&ndash;COLOMBIA DEAL: <span class="y">FARM TARIFFS</span> GO TO ZERO</div>
<div class="panel">
  <div class="side co">
    <div class="hd"><span class="arrow">COLOMBIA</span> COMMITS TO</div>
    {li(CO)}
  </div>
  <div class="side us">
    <div class="hd"><span class="arrow">U.S.</span> COMMITS TO</div>
    {li(US)}
    <div class="nb">No specific Colombian goods named</div>
  </div>
  <div class="stat">
    <div class="sk">TWO-WAY TRADE, 2025</div>
    <div class="big">$54B+</div>
    <div class="sk2">GOODS AND SERVICES (USTR)</div>
    <div class="st2"><span class="ok">DEC. 16</span> FRAMEWORK<br><span class="nx">COMING WEEKS</span> FINAL TEXT</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">U.S. farm exports to Colombia would face <b>no tariffs or quotas.</b> The deal names no tariff cuts on Colombian goods like coffee or flowers, and it isn&rsquo;t final yet.</div>
</div>
""", css("radial-gradient(ellipse at 70% 38%,#0a4a3a 0%,#0b2a2a 42%,#09090b 84%)") + f"""
.side{{flex:1;padding:14px 22px 0;border-right:2px solid #2a2a30}}
.side.co{{border-left:6px solid {YEL}}}
.hd{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{MUTE};margin-bottom:10px}}
.arrow{{font-family:'Anton',sans-serif;font-size:28px;letter-spacing:.02em;color:{PAPER};margin-right:6px}}
.li{{display:flex;gap:10px;align-items:flex-start;font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.2;color:{PAPER};margin-bottom:10px}}
.li b{{color:{YEL}}}
.bx{{flex:0 0 12px;height:12px;background:{YEL};margin-top:4px}}
.us .bx{{background:#6fd3ff}}
.nb{{display:inline-block;margin-top:6px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:{RED};border:2px solid {RED};padding:4px 8px 3px}}
.stat{{flex:0 0 250px;padding:16px 22px 0}}
.big{{font-family:'Anton',sans-serif;font-size:76px;line-height:1;color:{YEL};margin-top:4px}}
.sk2{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};margin-top:2px}}
.st2{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.06em;color:{PAPER};margin-top:22px;line-height:1.8}}
.ok{{color:{YEL}}} .nx{{color:#6fd3ff}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
