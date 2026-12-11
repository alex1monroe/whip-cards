#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): ERCOT disqualifies 18 large loads (mostly data centers) from Batch Zero after Gov. Abbott-ordered audit, Dec 10, 2026.
Sources: ERCOT news release + Batch Zero Eligibility Verification and Audit Report (Table 1) + Data Center State and Community Impact Report, Dec 10, 2026; Reuters; Texas Tribune.
Copy-build of ../2026-12-10-murkowski-tiktok-settlement/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-ercot-data-center-audit"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
# 362 Batch Zero large loads: 344 qualified, 18 disqualified (ERCOT Table 1)
cells = "".join('<i class="d"></i>' if i >= 344 else '<i></i>' for i in range(362))
html = wrap(f"""
<div class="footer"><span>Source: ERCOT Batch Zero Eligibility Verification and Audit Report &amp; Data Center State and Community Impact Report, Dec. 10, 2026; Reuters</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ENERGY &middot; YOUR POWER BILL</span></div>
<div class="left">
  <div class="h">TEXAS CUTS <span class="r">18</span><br>POWER-HUNGRY<br>PROJECTS</div>
  <div class="att">ERCOT AUDIT ORDERED BY GOV. GREG ABBOTT &middot; MOSTLY DATA CENTERS SEEKING 75 MW OR MORE</div>
  <div class="gridwrap"><div class="grid">{cells}</div>
    <div class="leg"><span><i></i> 344 PASSED</span><span><i class="d"></i> 18 DISQUALIFIED &middot; 11.2 GW</span></div></div>
</div>
<div class="panel">
  <div class="ph">STILL IN LINE vs. THE GRID&rsquo;S RECORD</div>
  <div class="bar"><div class="bl">REQUESTED BY PROJECTS THAT PASSED</div>
    <div class="track"><div class="fill y" style="width:100%"></div></div><div class="bv y">180.1 GW</div></div>
  <div class="bar"><div class="bl">ALL-TIME TEXAS GRID PEAK (JULY 22, 2026)</div>
    <div class="track"><div class="fill w" style="width:50.6%"></div></div><div class="bv">91.1 GW</div></div>
  <div class="bar"><div class="bl">DISQUALIFIED TODAY</div>
    <div class="track"><div class="fill r" style="width:6.2%"></div></div><div class="bv r">11.2 GW</div></div>
  <div class="note">Requested demand is the most a site asks the grid for; actual use often runs lower</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The 18 couldn&rsquo;t prove land, equipment orders, customer deals or posted security. They can reapply later. Texas regulators take up the reports Dec. 17.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a1a10 0%,#2a0d0b 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}} .r{{color:{RED}}}
.left{{position:absolute;left:48px;top:126px;width:610px;z-index:5}}
.h{{font-family:'Anton',sans-serif;font-size:58px;line-height:.98;color:{PAPER};letter-spacing:.01em}}
.att{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#c8c4ba;margin-top:8px;width:600px;line-height:1.35}}
.gridwrap{{margin-top:12px}}
.grid{{display:grid;grid-template-columns:repeat(46,10px);gap:3px;width:595px}}
.grid i{{display:block;width:10px;height:10px;background:#5b5a60;border-radius:2px}}
.grid i.d{{background:{RED};box-shadow:0 0 6px {RED}}}
.leg{{display:flex;gap:22px;margin-top:8px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{PAPER}}}
.leg i{{display:inline-block;width:11px;height:11px;background:#5b5a60;border-radius:2px;vertical-align:-1px;margin-right:4px}}
.leg i.d{{background:{RED}}}
.panel{{position:absolute;right:48px;top:112px;width:452px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:14px}}
.bar{{margin-bottom:16px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:#c8c4ba;margin-bottom:5px}}
.track{{height:30px;background:#1b1b21;width:100%}}
.fill{{height:100%}} .fill.y{{background:{YEL}}} .fill.w{{background:{PAPER}}} .fill.r{{background:{RED}}}
.bv{{font-family:'Anton',sans-serif;font-size:26px;color:{PAPER};margin-top:2px;line-height:1.05}} .bv.y{{color:{YEL}}} .bv.r{{color:{RED}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:#8a867c;text-align:center;margin-top:2px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
