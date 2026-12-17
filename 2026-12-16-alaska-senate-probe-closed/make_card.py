#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Alaska DPS closes state criminal probe into the Alaska U.S. Senate race (second Dan Sullivan); no evidence of
state-law violations, no charges. DOJ: federal probe ongoing. Sources: https://dps.alaska.gov/alaska-dps-statement-2/ (Dec 16, 2026),
https://dps.alaska.gov/alaska-dps-statement/ (Oct 29, 2026); DOJ comment via Bloomberg/Newsweek; Peltola office via Alaska Beacon. Illustration only."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-alaska-senate-probe-closed"
RED, YEL, PAPER, MUTE, GRN, BLU = "#ff2d2a", "#ffcc00", "#f4f0e6", "#8a867c", "#4fd18b", "#5aa9ff"
STEPS = [("OCT. 29", "PROBE OPENS", "State troopers open a criminal probe at then-Gov. Mike Dunleavy's request, after a New York Times report", BLU),
         ("NOV. 3", "PELTOLA WINS", "Peltola, who denied any role in recruiting the second Sullivan, beats Sen. Dan Sullivan", PAPER),
         ("DEC. 16", "PROBE CLOSED", "No evidence of violations of Alaska criminal law; no charges", GRN),
         ("FEDERAL", "STILL OPEN", "Justice Department says its own investigation is ongoing", RED)]
steps = "".join(f'<div class="s" style="border-top:5px solid {c}"><div class="sd" style="color:{c}">{d}</div><div class="sv">{v}</div><div class="ss">{t}</div></div>' for d,v,t,c in STEPS)
html = wrap(f"""
<div class="footer"><span>Sources: Alaska Department of Public Safety statements, Oct. 29 and Dec. 16, 2026; DOJ comment to Bloomberg, Newsweek</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; ELECTIONS</span></div>
<div class="h1">ALASKA CLOSES <span class="y">SENATE-RACE PROBE</span>: NO CHARGES</div>
<div class="quote">
  <div class="qk">ALASKA DEPT. OF PUBLIC SAFETY</div>
  <div class="qt">&ldquo;<span class="y">No evidence of violations</span> of Alaska&rsquo;s criminal laws was found.&rdquo;</div>
  <div class="qa">DEC. 16, 2026 &middot; ALASKA BUREAU OF INVESTIGATION, WITH THE ALASKA DEPT. OF LAW</div>
</div>
<div class="chart"><div class="ct">THE TWO-SULLIVAN BALLOT CASE</div><div class="row">{steps}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">No state charges over how a second Dan Sullivan got on the ballot. <b>The federal probe continues.</b> Peltola is set to take office <b>Jan. 3</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 40%,#2a1450 0%,#160a30 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl,.tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:380px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:29px;line-height:1.18;color:{PAPER}}}
.qa{{margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.08em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:448px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:10px}}
.row{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}
.s{{background:#15151b;height:196px;box-sizing:border-box;padding:10px 10px}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em}}
.sv{{font-family:'Anton',sans-serif;font-size:24px;line-height:1.05;color:{PAPER};margin-top:6px}}
.ss{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.25;color:{PAPER};margin-top:8px;opacity:.92}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.22;color:{PAPER}}}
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
