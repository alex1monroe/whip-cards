#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): DOJ condemnation suits for Big Bend-area border wall survey access, Dec 10, 2026.
Sources: Texas Tribune/ICN, Marfa Public Radio, Big Bend Sentinel, The Hill, Congress.gov. Copy-build of ../2026-12-10-cgi-state-payroll-outage/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-big-bend-land-suits"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Texas Tribune/Inside Climate News, Marfa Public Radio, Big Bend Sentinel, The Hill, Congress.gov, Dec. 3&ndash;10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">BORDER &middot; PRIVATE LAND</span></div>
<div class="left">
  <div class="h1">FEDS SUE<br>BIG BEND LANDOWNERS<br><span class="y">TO GET ON THEIR LAND<br>FOR A BORDER WALL</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>The suits seek survey access, not ownership yet. Officials say no wall inside the national park.</div>
</div>
<div class="panel">
  <div class="ph">HOW IT UNFOLDED</div>
  <div class="tl2"><div class="tr "><div class="dot"></div><div class="td">NOV. 9</div><div class="tx">Supreme Court lets Big Bend-area barrier work resume while the case goes on</div></div><div class="tr "><div class="dot"></div><div class="td">DEC. 3</div><div class="tx">First suit: one year of access to an 88-year-old&rsquo;s family land</div></div><div class="tr "><div class="dot"></div><div class="td">DEC. 8&ndash;9</div><div class="tx">More suits in Presidio and Hudspeth counties; Congress sends Trump a park bill that bars eminent domain</div></div><div class="tr hot"><div class="dot"></div><div class="td">DEC. 10</div><div class="tx">At least eight suits, about 5,700 acres of private land</div></div></div>
  <div class="note">Park bill covers separate land; donations and swaps only</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Ranch families are being taken to court to open their land to surveys. If they won&rsquo;t sell after that, the government can move to seize it by eminent domain.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a2a14 0%,#1a140f 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:520px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:12px}}
.tl2{{position:relative;border-left:3px solid #3a3a42;margin-left:10px;padding-left:0}}
.tr{{position:relative;padding:0 0 13px 22px}}
.dot{{position:absolute;left:-9px;top:3px;width:15px;height:15px;border-radius:50%;background:#6a675f}}
.tr.hot .dot{{background:{YEL};box-shadow:0 0 0 4px rgba(255,204,0,.25)}}
.td{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE}}}
.tr.hot .td{{color:{YEL}}}
.tx{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.2;color:{PAPER}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:{MUTE};text-align:center;margin-top:2px}}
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
