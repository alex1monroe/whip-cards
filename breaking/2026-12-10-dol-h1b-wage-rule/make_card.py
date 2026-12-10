#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): DOL final rule raising H-1B/PERM prevailing wage levels, Dec 10, 2026.
Source: DOL/ETA final rule, Federal Register public inspection 2026-25225 (filed 4:15 PM ET Dec 10; publishes Dec 11):
https://public-inspection.federalregister.gov/2026-25225.pdf
Copy-build of ../2026-12-10-wright-gas-prices/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-dol-h1b-wage-rule"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
# Prevailing wage level percentiles of OEWS pay distribution: (level, old, new) — rule Sec. I.A
lv = [("I",17,34),("II",34,52),("III",50,70),("IV",67,88)]
rows = "".join(f'''<div class="row {'last' if n=='IV' else ''}"><div class="lv">LEVEL {n}</div><div class="track">
 <div class="old" style="width:{o}%"></div><div class="new" style="width:{w}%"></div>
 <span class="nv" style="left:calc({w}% + 8px)">{o}th &rarr; <b>{w}th</b></span></div></div>''' for n,o,w in lv)
html = wrap(f"""
<div class="footer"><span>Source: U.S. Labor Dept. final rule, Federal Register doc. 2026-25225 (public inspection Dec. 10, 2026)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">JOBS &middot; WAGES</span></div>
<div class="left">
  <div class="h1">H-1B WAGE FLOORS<br>GO UP<br><span class="y">ENTRY LEVEL NOW<br>MUST PAY MORE</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>Employers warned the higher floors could cut hiring and visa sponsorship.</div>
</div>
<div class="panel">
  <div class="ph">REQUIRED PAY, PERCENTILE OF U.S. WAGES<br>FOR THE SAME JOB AND AREA</div>
  <div class="legend"><span><i class="k ko"></i>OLD</span><span><i class="k kn"></i>NEW RULE</span></div>
  {rows}
  <div class="note">H-1B, H-1B1, E-3 and PERM green-card jobs &middot; BLS OEWS pay data</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Labor says old floors ran nearly $19,000 below what U.S. workers in the same jobs earn. The rule takes effect 60 days after Friday's publication.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#2a1a3a 0%,#140f1c 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:520px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:8px;line-height:1.35}}
.legend{{display:flex;gap:22px;justify-content:center;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{PAPER};margin-bottom:12px}}
.k{{display:inline-block;width:14px;height:10px;margin-right:6px;vertical-align:middle}} .ko{{background:#6a675f}} .kn{{background:{YEL}}}
.row{{display:flex;align-items:center;gap:12px;margin-bottom:16px}}
.lv{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{PAPER};width:78px;white-space:nowrap;flex:0 0 auto}}
.track{{position:relative;flex:1;height:44px;background:#1c1c22;margin-right:0}}
.old{{position:absolute;left:0;top:0;height:20px;background:#6a675f}}
.new{{position:absolute;left:0;top:24px;height:20px;background:{YEL}}}
.nv{{position:absolute;top:12px;font-family:'Archivo Black',sans-serif;font-size:13px;color:{MUTE};white-space:nowrap}}
.nv b{{color:{YEL};font-size:16px}}
.row.last .nv{{left:auto !important;right:6px;top:0px}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:{MUTE};text-align:center;margin-top:2px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    out_html.unlink()
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
