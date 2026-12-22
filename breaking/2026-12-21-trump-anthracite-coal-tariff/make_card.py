#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Trump imposes 100% Section 232 tariff on anthracite coal imports (Dec. 21, 2026)."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
sys.path.insert(0, "/home/box/whip/breaking/2026-12-18-us-current-account-q3")
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE

OUT = Path(__file__).resolve().parent
NAME = "breaking-trump-anthracite-coal-tariff"

ROWS = [
  ("STEELMAKING", "Anthracite coal is used in electric arc furnace steelmaking for U.S. infrastructure, grid equipment, and defense"),
  ("ALLY CAPS", "Combined duties capped at 15% for the EU, Japan, South Korea, Taiwan, Switzerland, and Liechtenstein, and 10% for the U.K."),
  ("TALKS", "Directs Commerce and USTR to negotiate with trading partners; further action possible after 180 days"),
  ("U.S. SUPPLY", "The U.S. is a net exporter: Pennsylvania mines all domestic anthracite (~4.5M tons in 2025 vs. 215,000 tons imported)"),
]
rows = "".join(f'<div class="row"><div class="kd">{k}</div><div class="wh">{w}</div></div>' for k, w in ROWS)

extra = f"""
.row{{display:flex;align-items:baseline;gap:12px;padding:7px 0;border-top:1px solid rgba(255,255,255,.12)}}
.row:first-of-type{{border-top:none}}
.kd{{flex:0 0 116px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.06em;color:{YEL}}}
.wh{{flex:1;font-family:'Inter',sans-serif;font-weight:700;font-size:13.5px;line-height:1.24;color:{PAPER}}}
.h1{{font-size:42px}}
.bigstat{{margin-top:10px;font-family:'Anton',sans-serif;font-size:96px;line-height:.92;color:{YEL};letter-spacing:.01em}}
.substat{{margin-top:12px;font-family:'Inter',sans-serif;font-weight:800;font-size:15px;line-height:1.3;color:{PAPER}}}
.substat b{{color:{YEL}}}
"""

html = wrap(f"""
<div class="footer"><span>Sources: White House Proclamation, Dec. 21, 2026; U.S. Census Bureau and Pennsylvania data via Reuters</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; GLOBAL TRADE</span></div>
<div class="h1">TRUMP IMPOSES <span class="y">100% TARIFF</span> ON ANTHRACITE COAL IMPORTS</div>
<div class="panel">
  <div class="pen">
    <div class="sk">SECTION 232 AD VALOREM DUTY</div>
    <div class="bigstat">100%</div>
    <div class="substat">Takes effect <b>12:01 a.m. ET, Jan. 11, 2027</b> on anthracite coal imports, following a Commerce Department national security review.</div>
  </div>
  <div class="chg">
    <div class="dh">WHAT THE PROCLAMATION DOES</div>
    {rows}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The White House is using Section 232 national security tariffs to shield Pennsylvania's specialty coal mines and U.S. steelmaking inputs, while keeping lower duty caps for trading partners with U.S. trade agreements.</div>
</div>
""", css("radial-gradient(ellipse at 18% 20%,#1b1630 0%,#100e1e 55%,#09090b 100%)") + extra)

render(OUT, NAME, html)

