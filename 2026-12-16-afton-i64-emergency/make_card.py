#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Va. Gov. Spanberger declares State of Emergency to reopen I-64 on Afton Mountain after Dec 15 rockslide.
Sources: VDOT release Dec 16, 2026 https://www.vdot.virginia.gov/news-events/news/statewide/i-64-to-remain-closed-on-afton-mountain-in-central-virginia-for-an-extended-period-.php ;
@GovernorVA https://x.com/GovernorVA/status/2133378322629296549 . Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-afton-i64-emergency"
RED, YEL, PAPER, MUTE, GRN, ORG = "#ff2d2a", "#ffcc00", "#f4f0e6", "#8a867c", "#4fd18b", "#ff8a1f"
FACTS = [("THE SLIDE", "3,500 CU. YD.", "of rock fell Tue. Dec. 15 about 3 PM; 1,000+ more unstable on the slope", RED),
         ("INJURIES", "5 HOSPITALIZED", "Three vehicles hit; injuries not life-threatening", ORG),
         ("NEXT STEP", "THURSDAY", "Experts rappel the slope to assess stability", YEL),
         ("BEST CASE", "FRI. EVENING", "Eastbound could reopen; long-term westbound detours expected", GRN)]
facts = "".join(f'<div class="f" style="border-left:5px solid {c}"><div class="fw">{a}</div><div class="fv" style="color:{c}">{b}</div><div class="fs">{s}</div></div>' for a,b,s,c in FACTS)
svg = f"""<svg width="452" height="214" viewBox="0 0 452 214">
 <path d="M10 170 L90 120 L150 140 L226 54 L300 128 L360 108 L442 170 Z" fill="#1b2a22" stroke="#2f4a3a" stroke-width="2"/>
 <path d="M26 150 C120 40 330 40 426 150" fill="none" stroke="{GRN}" stroke-width="5" stroke-dasharray="10 7"/>
 <text x="226" y="34" fill="{GRN}" font-family="Archivo Black" font-size="13" text-anchor="middle" letter-spacing="1.5">DETOUR: ROUTE 250</text>
 <line x1="26" y1="150" x2="426" y2="150" stroke="{PAPER}" stroke-width="9"/>
 <line x1="160" y1="150" x2="292" y2="150" stroke="{RED}" stroke-width="11"/>
 <circle cx="226" cy="150" r="17" fill="{RED}"/><text x="226" y="157" fill="#09090b" font-family="Anton" font-size="20" text-anchor="middle">!</text>
 <text x="226" y="192" fill="{RED}" font-family="Archivo Black" font-size="13" text-anchor="middle" letter-spacing="1">ROCKSLIDE &#183; MILE 101</text>
 <circle cx="26" cy="150" r="8" fill="{YEL}"/><circle cx="426" cy="150" r="8" fill="{YEL}"/>
 <text x="26" y="180" fill="{PAPER}" font-family="Archivo Black" font-size="12" text-anchor="start">EXIT 99</text>
 <text x="26" y="196" fill="{MUTE}" font-family="Archivo Black" font-size="10.5" text-anchor="start">AFTON &#183; EB OFF</text>
 <text x="426" y="180" fill="{PAPER}" font-family="Archivo Black" font-size="12" text-anchor="end">EXIT 107</text>
 <text x="426" y="196" fill="{MUTE}" font-family="Archivo Black" font-size="10.5" text-anchor="end">CROZET &#183; WB OFF</text>
 <text x="226" y="128" fill="{PAPER}" font-family="Anton" font-size="22" text-anchor="middle" letter-spacing="1">I-64 CLOSED BOTH WAYS</text>
</svg>"""
html = wrap(f"""
<div class="footer"><span>Sources: VDOT news release, Dec. 16, 2026; Gov. Abigail Spanberger (@GovernorVA), Dec. 16, 2026 &middot; Map is a schematic illustration, not to scale</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; INFRASTRUCTURE</span></div>
<div class="h1">VIRGINIA DECLARES <span class="y">EMERGENCY</span> OVER I-64 ROCKSLIDE</div>
<div class="map"><div class="ct">AFTON MOUNTAIN, NELSON COUNTY</div>{svg}</div>
<div class="chart"><div class="ct">WHAT VDOT SAYS</div><div class="grid">{facts}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The main interstate between Charlottesville and the Shenandoah Valley is shut <b>for an extended period</b>. Traffic shifts to Route 250 and other mountain crossings; <b>check 511 Virginia</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 50%,#4a1a0f 0%,#2a0f0a 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:#fff}} .tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.map{{position:absolute;left:48px;top:206px;width:500px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 24px}}
.chart{{position:absolute;left:568px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:6px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.f{{background:#15151b;height:100px;box-sizing:border-box;padding:7px 10px 6px 12px}}
.fw{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE}}}
.fv{{font-family:'Anton',sans-serif;font-size:23px;line-height:1.05;margin-top:2px}}
.fs{{font-family:'Inter',sans-serif;font-weight:700;font-size:12.5px;line-height:1.2;color:{PAPER};margin-top:3px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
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
