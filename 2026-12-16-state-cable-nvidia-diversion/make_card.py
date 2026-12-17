#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): June 2026 State Dept. cable (AIT Taiwan) warned of a "systemic, industrial-scale diversion network"
moving Nvidia chips to China via Taiwan; at least $1.2B over 18 months. Commerce: "toughest export enforcement record".
CBS News exclusive, updated Dec 16 2026 7:32 PM EST: https://www.cbsnews.com/news/state-department-warning-nvidia-chips-industrial-scale-diversion/
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "update-state-cable-nvidia-diversion"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#4fd18b"
TILES = [("STATE DEPT. CABLE", "JUNE 2026", "From U.S. officials in Taiwan; section titled &ldquo;No U.S. Export Control Enforcement, No Fear&rdquo;", YEL, "&#9993;"),
         ("SMUGGLED TO CHINA", "$1.2B+", "Chips and hardware over 18 months, via networks in and around Taiwan", RED, "&#9888;"),
         ("COMMERCE DEPT.", "&ldquo;TOUGHEST RECORD&rdquo;", "18 people charged across six investigations, including Super Micro", GRN, "&#10003;"),
         ("SENATE BANKING", "THU 9 AM ET", "Commerce Secretary Howard Lutnick testifies on export controls, Dec. 17", PAPER, "&#9636;")]
grid = ""
for who, what, sub, c, ic in TILES:
    grid += (f'<div class="tile" style="border-left:6px solid {c}"><div class="ic" style="color:{c}">{ic}</div>'
             f'<div class="tw">{who}</div><div class="tv" style="color:{c}">{what}</div><div class="ts">{sub}</div></div>')
html = wrap(f"""
<div class="footer"><span>Sources: CBS News, Dec. 16, 2026 (cable excerpts reviewed by CBS); Commerce Dept. statement; Senate Banking Committee &middot; Tiles are an illustration, not a document</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; TECH &amp; AI</span></div>
<div class="h1">STATE CABLE: <span class="y">NVIDIA CHIPS</span> DIVERTED VIA TAIWAN</div>
<div class="quote">
  <div class="qk">THE CABLE SAID</div>
  <div class="qt">&ldquo;Taiwan has become the epicenter of a <span class="y">systemic, industrial-scale diversion network</span>&rdquo;</div>
  <div class="qa">JUNE 2026 &middot; AMERICAN INSTITUTE IN TAIWAN &middot; MARKED SENSITIVE BUT UNCLASSIFIED &middot; EXCERPTS REVIEWED BY CBS NEWS</div>
</div>
<div class="chart">
  <div class="ct">THE CABLE VS. COMMERCE</div>
  <div class="grid">{grid}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Diplomats flagged <b>at least $1.2 billion</b> in smuggled chips and hardware reaching China. Commerce says it has done more to stop AI chip smuggling than any prior administration. <b>Lutnick answers to Senate Banking Thursday.</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#0f3a2a 0%,#0a1f1a 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:400px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.08em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:468px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.tile{{position:relative;background:#15151b;height:98px;box-sizing:border-box;padding:7px 10px 6px 14px}}
.ic{{position:absolute;right:10px;top:4px;font-size:28px;line-height:1;opacity:.9}}
.tw{{font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.1em;color:{MUTE}}}
.tv{{font-family:'Anton',sans-serif;font-size:25px;line-height:1.05;letter-spacing:.02em;margin-top:1px}}
.ts{{font-family:'Inter',sans-serif;font-weight:700;font-size:13.5px;line-height:1.2;color:{PAPER};margin-top:3px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:19.5px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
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
