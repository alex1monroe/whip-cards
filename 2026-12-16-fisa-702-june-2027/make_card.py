#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): House posts new FISA bill (S. 1353 House amendment, suspension) renewing Section 702 through
June 17, 2027, effective only once DNI releases the March 17, 2026 FISC opinion and Treasury gives Congress a full Judgment Fund accounting.
Source: https://docs.house.gov/billsthisweek/20261214/S1353_SUS_xml.pdf (dated Dec 16, 2026 8:35 p.m.). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "update-fisa-702-june-2027"
RED, YEL, INK, PAPER, MUTE, GRN, BLU = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#4fd18b", "#5aa9ff"
TILES = [("NEW END DATE", "JUNE 17, 2027", "Section 702 authority renewed about six months, per the bill text", YEL, "&#9201;"),
         ("CONDITION 1", "FISA COURT OPINION", "Intelligence chief must declassify and release the March 17, 2026 court opinion within 45 days", BLU, "&#9878;"),
         ("CONDITION 2", "JUDGMENT FUND", "Treasury must give Judiciary and Appropriations a full, unredacted accounting", GRN, "&#9636;"),
         ("THE VOTE", "FAST-TRACK", "Under suspension of the rules, passage needs two-thirds; a vote could come tonight", RED, "&#9888;")]
grid = ""
for who, what, sub, c, ic in TILES:
    grid += (f'<div class="tile" style="border-left:6px solid {c}"><div class="ic" style="color:{c}">{ic}</div>'
             f'<div class="tw">{who}</div><div class="tv" style="color:{c}">{what}</div><div class="ts">{sub}</div></div>')
html = wrap(f"""
<div class="footer"><span>Source: House bill text, S. 1353 with House amendment, posted Dec. 16, 2026 (docs.house.gov); vote timing per Punchbowl News &middot; Tiles are an illustration, not a document</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS</span></div>
<div class="h1">NEW FISA BILL: <span class="y">702 RENEWED</span> TO JUNE 2027</div>
<div class="quote">
  <div class="qk">THE BILL TEXT</div>
  <div class="qt">Strikes &ldquo;June 12, 2026&rdquo; and inserts <span class="y">&ldquo;June 17, 2027&rdquo;</span></div>
  <div class="qa">S. 1353, HOUSE AMENDMENT &middot; SEC. 2, EXTENSION OF TITLE VII OF FISA &middot; DATED DEC. 16, 2026, 8:35 PM</div>
</div>
<div class="chart">
  <div class="ct">WHAT IT TAKES TO KICK IN</div>
  <div class="grid">{grid}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The renewal only takes effect after the intelligence chief <b>releases a secret FISA court opinion</b> and Treasury gives Congress <b>a full Judgment Fund accounting</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#0f2a4a 0%,#0a1630 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:400px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:29px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.08em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:468px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.tile{{position:relative;background:#15151b;height:98px;box-sizing:border-box;padding:7px 10px 6px 14px}}
.ic{{position:absolute;right:10px;top:4px;font-size:26px;line-height:1;opacity:.9}}
.tw{{font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.1em;color:{MUTE}}}
.tv{{font-family:'Anton',sans-serif;font-size:24px;line-height:1.05;letter-spacing:.02em;margin-top:1px}}
.ts{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{PAPER};margin-top:3px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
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
