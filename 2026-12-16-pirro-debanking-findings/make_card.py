#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): U.S. Attorney for D.C. Jeanine Pirro releases debanking report (Dec 16, 2026, ~11:10 AM ET).
Primary: USAO-DC news conference (official livestream https://www.youtube.com/live/gWHBaSLbBqc, transcribed locally)
and USAO-DC release headline on https://www.justice.gov/usao-dc/pr. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-pirro-debanking-findings"
RED, YEL, INK, PAPER, MUTE, BLU = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#5aa9ff"
ROWS = [("JPMORGAN CHASE", "POLITICS", RED, "Denied a retailer staff called &ldquo;far right&rdquo;; ended Trump-linked accounts after 2020 election"),
        ("BANK OF AMERICA", "FAITH", YEL, "Christian ministries and faith-based groups debanked"),
        ("WELLS FARGO", "FAITH", YEL, "Christian ministries and faith-based groups debanked"),
        ("CAPITAL ONE", "POLITICS", RED, "Right-leaning groups refused; Trump debanked around 2020 election"),
        ("TD BANK", "POLITICS", RED, "Right-leaning groups refused as new customers")]
rows = ""
for bank, kind, c, what in ROWS:
    rows += (f'<div class="row"><div class="bk">{bank}</div><div class="kd" style="background:{c}">{kind}</div>'
             f'<div class="wh">{what}</div></div>')
html = wrap(f"""
<div class="footer"><span>Source: U.S. Attorney&rsquo;s Office for D.C. debanking report &amp; Pirro news conference, Dec. 16, 2026 &middot; Bank findings as Pirro described them</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; MARKETS &middot; BANKING</span></div>
<div class="h1">PIRRO: <span class="y">5 BIG BANKS</span> DEBANKED OVER POLITICS, FAITH</div>
<div class="quote">
  <div class="big">NO<br>CHARGES</div>
  <div class="qt">&ldquo;Did this behavior violate federal law? <span class="y">No.</span>&rdquo;</div>
  <div class="qa">JEANINE PIRRO, U.S. ATTORNEY FOR D.C. &middot; SHE SAYS THE BANKS DENIED IT</div>
</div>
<div class="chart">
  <div class="ct">WHAT PIRRO SAYS EACH BANK DID</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>Findings only:</b> no charges or lawsuits. Pirro says no federal law protects political or religious views in banking, so the report goes to <b>Congress</b>. JPMorgan has said it does not close accounts for political or religious reasons.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 74% 42%,#0e2a5c 0%,#0a1633 48%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:360px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid {RED};padding:14px 22px 14px;display:flex;flex-direction:column;justify-content:center}}
.big{{font-family:'Anton',sans-serif;font-size:62px;line-height:.92;color:{RED};letter-spacing:.01em}}
.qt{{margin-top:10px;font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:10px;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.08em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:428px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid {YEL};padding:10px 16px 10px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:6px}}
.row{{display:flex;align-items:center;gap:12px;height:41px;background:#15151b;margin-bottom:4px;padding:0 12px}}
.bk{{font-family:'Anton',sans-serif;font-size:23px;letter-spacing:.02em;color:{PAPER};width:176px;flex:0 0 auto}}
.kd{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{INK};padding:3px 7px 2px;width:74px;text-align:center;flex:0 0 auto}}
.wh{{font-family:'Inter',sans-serif;font-weight:700;font-size:13.5px;line-height:1.18;color:{PAPER}}}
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
