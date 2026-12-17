#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): DOE Office of Energy Dominance Financing conditional loan commitment of up to $4.3B (Dec 16, 2026) to Fervo
Energy's Project Cape Expansion (Cape Station), Beaver County, Utah: 1 GW of new capacity (~400 MW in two phases + potential 600 MW);
DOE says hyperscalers will cover the full cost of contracted power; conditions before funding. Sources: energy.gov release Dec 16, 2026;
Fervo 8-K (SEC EDGAR, Dec 16, 2026); @GovCox X post 2133326270796910602. Illustration only."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-fervo-doe-geothermal-loan"
RED, YEL, PAPER, MUTE, GRN, BLU = "#ff2d2a", "#ffcc00", "#f4f0e6", "#8a867c", "#4fd18b", "#5aa9ff"
FACTS = [("LOAN", "Up to $4.3 billion, conditional"), ("TO", "Fervo Energy, Project Cape"), ("WHERE", "Beaver County, Utah"), ("FIRST", "DOE&rsquo;s first enhanced geothermal loan offer")]
facts = "".join(f'<div class="v"><span class="vb" style="background:{YEL}">{k}</span>{v}</div>' for k, v in FACTS)
html = wrap(f"""
<div class="footer"><span>Sources: U.S. Department of Energy release, Dec. 16, 2026; Fervo Energy Form 8-K, Dec. 16, 2026; @GovCox on X</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH-AI &middot; ENERGY</span></div>
<div class="h1">DOE OFFERS <span class="y">$4.3B</span> FOR UTAH GEOTHERMAL</div>
<div class="quote">
  <div class="qk">ENERGY DEPARTMENT &middot; CONDITIONAL LOAN</div>
  {facts}
  <div class="qa">DEC. 16, 2026 &middot; OFFICE OF ENERGY DOMINANCE FINANCING &middot; WORLD&rsquo;S LARGEST ENHANCED GEOTHERMAL PROJECT, PER DOE</div>
</div>
<div class="chart"><div class="ct">WHAT THE LOAN BACKS, AND WHO PAYS FOR THE POWER</div>
  <div class="row">
    <div class="s" style="border-top:5px solid {BLU}"><div class="sd" style="color:{BLU}">THE PROJECT</div><div class="sv">1 GW, AROUND THE CLOCK</div><div class="ss">About 400 MW in two phases, with a possible 600 MW more, per DOE</div></div>
    <div class="s" style="border-top:5px solid {GRN}"><div class="sd" style="color:{GRN}">WHO PAYS</div><div class="sv">HYPERSCALERS COVER THE POWER</div><div class="ss">DOE says big tech buyers cover the full cost of the contracted power</div></div>
    <div class="s" style="border-top:5px solid {RED}"><div class="sd" style="color:{RED}">NOT FINAL</div><div class="sv">CONDITIONS FIRST</div><div class="ss">Fervo must meet technical, legal, environmental and financial conditions before DOE funds it</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Federal money would back 24/7 geothermal power aimed at AI-era demand. <b>DOE says tech buyers pay for the contracted power.</b> No money flows until Fervo meets DOE&rsquo;s conditions.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 40%,#0d3a4a 0%,#0a1f30 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl,.tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:380px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 22px 12px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.v{{font-family:'Inter',sans-serif;font-weight:800;font-size:17px;line-height:1.2;color:{PAPER};display:flex;align-items:center;gap:12px;margin:3px 0}}
.vb{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.06em;color:#09090b;padding:3px 0 2px;width:58px;flex:0 0 58px;text-align:center}}
.qa{{margin-top:10px;font-family:'Archivo Black',sans-serif;font-size:10.5px;letter-spacing:.07em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:448px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:10px}}
.row{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.s{{background:#15151b;height:196px;box-sizing:border-box;padding:10px 12px}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em}}
.sv{{font-family:'Anton',sans-serif;font-size:25px;line-height:1.05;color:{PAPER};margin-top:6px}}
.ss{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;line-height:1.25;color:{PAPER};margin-top:8px;opacity:.92}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.22;color:{PAPER}}}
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
