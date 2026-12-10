#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Energy Sec. Wright gas-price claim vs EIA weekly data, Dec 10, 2026.
Sources: @SecretaryWright X post 5:08 PM ET (https://x.com/SecretaryWright/status/2131149128738513382);
EIA weekly U.S. regular gasoline retail price (EMM_EPMR_PTE_NUS_DPG), release 12/8/2026.
Copy-build of ../2026-12-10-ellison-va-contract-hearing/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-wright-gas-prices"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
# EIA weekly regular gasoline, $/gal, Sep 7 - Dec 7, 2026
wk = [("9/7",4.157),("9/14",4.319),("9/21",4.478),("9/28",4.465),("10/5",4.354),("10/12",4.331),("10/19",4.284),
      ("10/26",4.269),("11/2",4.153),("11/9",3.995),("11/16",3.805),("11/23",3.642),("11/30",3.505),("12/7",3.464)]
YA = 2.940  # week of Dec 8, 2025
lo, hi = 2.6, 4.6
def h(v): return (v-lo)/(hi-lo)*100
bars = "".join(f'<div class="c"><div class="b {"hl" if d in ("11/2","12/7") else ""}" style="height:{h(v):.1f}%"></div><span class="d">{d if d in ("9/7","11/2","12/7") else ""}</span></div>' for d,v in wk)
html = wrap(f"""
<div class="footer"><span>Source: EIA weekly U.S. regular gasoline price (week of Dec. 7, released Dec. 8); @SecretaryWright on X &middot; Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ENERGY &middot; COST OF LIVING</span></div>
<div class="left">
  <div class="h1">GAS IS DOWN 68&cent;<br>SINCE NOVEMBER<br><span class="y">STILL 52&cent; ABOVE<br>A YEAR AGO</span></div>
  <div class="other"><span class="ol">HIS SIDE</span><br>Energy Sec. Chris Wright credits Trump and the new permitting law.</div>
</div>
<div class="panel">
  <div class="ph">U.S. REGULAR GAS, $/GALLON (EIA WEEKLY)</div>
  <div class="chart">
    <div class="ya" style="bottom:{h(YA):.1f}%"><span>DEC. 2025: $2.94</span></div>
    {bars}
  </div>
  <div class="lab"><span>NOV. 2<br><b>$4.15</b></span><span>DEC. 7<br><b class="y">$3.46</b></span></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The pump is cheaper than a month ago. A 15-gallon fill-up still costs about $7.86 more than last December.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a2a0d 0%,#1c140a 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:10px}}
.chart{{position:relative;height:210px;display:flex;align-items:flex-end;gap:6px;border-bottom:2px solid #55555c}}
.c{{flex:1;height:100%;position:relative;display:flex;align-items:flex-end}}
.b{{width:100%;background:#6a675f}} .b.hl{{background:{YEL}}}
.d{{position:absolute;bottom:-20px;left:50%;transform:translateX(-50%);font-family:'Archivo Black',sans-serif;font-size:11px;color:{MUTE};white-space:nowrap}}
.ya{{position:absolute;left:0;right:0;border-top:3px dashed {RED};z-index:3}}
.ya span{{position:absolute;right:0;top:4px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:{PAPER};background:{RED};padding:2px 6px}}
.lab{{display:flex;justify-content:space-between;margin-top:28px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{PAPER}}}
.lab b{{font-family:'Anton',sans-serif;font-size:34px;letter-spacing:0;font-weight:400}}
.lab span:last-child{{text-align:right}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
