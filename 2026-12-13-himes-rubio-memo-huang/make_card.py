#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Rep. Jim Himes (D-Conn.) on CBS Face the Nation, Sun Dec 13, 2026, on Rubio's March memo re Jensen Huang:
"If it's not forthcoming, we will subpoena it." Timeline: Mar 30 memo (NYT, cited in HPSCI Dems Dec 4 letter); Dec 4 HPSCI Dems letter;
Dec 10 Huang classified House Intel hearing; Dec 13 Himes. No NBC/CNBC sourcing. Copy-build of ../2026-12-13-banks-lutnick-nvidia/make_card.py.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-himes-rubio-memo-huang"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Rep. Jim Himes on CBS's Face the Nation, Dec. 13, 2026; House Intelligence Democrats' letter, Dec. 4; The New York Times</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="kick">REP. JIM HIMES (D-CONN.), TOP HOUSE INTEL DEMOCRAT</div>
  <div class="h1">&ldquo;IF IT&rsquo;S NOT<br>FORTHCOMING, WE<br>WILL <span class="y">SUBPOENA IT</span>&rdquo;</div>
  <div class="sub">&ldquo;We need to understand what the government knew in March.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">THE MEMO TRAIL</div>
  <div class="tl-row"><div class="d">MAR&nbsp;30</div><div class="dot"></div><div class="e">Rubio memo warns senior officials, NYT reports</div></div>
  <div class="tl-row"><div class="d">DEC 4</div><div class="dot"></div><div class="e">Intel Democrats request the memo</div></div>
  <div class="tl-row"><div class="d">DEC 10</div><div class="dot"></div><div class="e">Huang testifies in classified House Intel session</div></div>
  <div class="tl-row hot"><div class="d">DEC 13</div><div class="dot"></div><div class="e">Himes: &ldquo;we will subpoena it&rdquo;</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Democrats take the House in January. Himes says he will ask for the memo first.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:136px;width:600px;z-index:5}}
.kick{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:#c8c4ba;margin-bottom:8px}}
.h1{{font-family:'Anton',sans-serif;font-size:78px;line-height:.98;color:{PAPER};letter-spacing:.01em}}
.sub{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:10px}}
.tl-row{{display:flex;align-items:center;gap:14px;position:relative;padding:17px 0;border-left:3px solid #3a3a42;margin-left:96px;padding-left:0}}
.tl-row .d{{position:absolute;left:-98px;width:84px;white-space:nowrap;text-align:right;font-family:'Archivo Black',sans-serif;font-size:18px;color:{PAPER};letter-spacing:.04em}}
.tl-row .dot{{width:16px;height:16px;border-radius:50%;background:#3a3a42;margin-left:-9.5px;flex:0 0 auto;border:2px solid #09090b}}
.tl-row .e{{font-family:'Inter',sans-serif;font-weight:700;font-size:18px;line-height:1.22;color:#d8d4ca}}
.tl-row.hot .dot{{background:{RED}}} .tl-row.hot .e{{color:{YEL};font-weight:800}} .tl-row.hot .d{{color:{YEL}}}
.nw{{white-space:nowrap}} .tl-row.next .dot{{background:{YEL}}} .tl-row.next .e{{color:{PAPER};font-weight:800}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
