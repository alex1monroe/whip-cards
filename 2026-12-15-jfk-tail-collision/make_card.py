#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): El Al LY8 and Delta Connection 5264 clip tails on a JFK taxiway (Dec 15, 2026).
Sources (Port Authority of NY & NJ via):
  AP:  https://apnews.com/article/jfk-airport-planes-collide-new-york-d8b5a120990f054a3068c2cf3c04264b
  CNN: https://www.cnn.com/2026/12/15/us/jfk-airport-plane-collision-hnk
  CBS: https://www.cbsnews.com/news/plane-collision-jfk-airport-el-al-endeavor-tail-strike/
Schematic is a Whip illustration, not to scale, not an actual airport layout. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-jfk-tail-collision"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"

# top-down plane silhouette, nose at (0,-50), tail at (0,50)
PLANE = ("M0,-50 C5,-48 6,-40 6,-30 L6,-8 L48,10 L48,16 L6,6 L5,32 L20,42 L20,47 L3,45 L0,50 "
         "L-3,45 L-20,47 L-20,42 L-5,32 L-6,6 L-48,16 L-48,10 L-6,-8 L-6,-30 C-6,-40 -5,-48 0,-50 Z")
W, H = 500, 390
CX, CY = 262, 196          # contact point (tails touch)
def plane(tail_x, rot, scale, fill, label, sub, lx, ly, anchor):
    # rot=-90: nose left, tail right; rot=90: nose right, tail left. tail end sits 50*scale from center
    cx = tail_x - 50 * scale if rot == -90 else tail_x + 50 * scale
    return (f'<g transform="translate({cx:.1f},{CY}) rotate({rot}) scale({scale})">'
            f'<path d="{PLANE}" fill="{fill}" stroke="{INK}" stroke-width="{2/scale:.2f}" stroke-linejoin="round"/></g>'
            f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" class="pl">{label}</text>'
            f'<text x="{lx}" y="{ly+20}" text-anchor="{anchor}" class="ps">{sub}</text>')
svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<style>
.pl{{font-family:'Archivo Black',sans-serif;font-size:16px;fill:{PAPER};letter-spacing:.06em}}
.ps{{font-family:'Archivo Black',sans-serif;font-size:12px;fill:{SKY};letter-spacing:.1em}}
.tm{{font-family:'Archivo Black',sans-serif;font-size:15px;fill:{INK};letter-spacing:.14em}}
.tw{{font-family:'Archivo Black',sans-serif;font-size:11px;fill:{MUTE};letter-spacing:.16em}}
.hit{{font-family:'Anton',sans-serif;font-size:22px;fill:{YEL};letter-spacing:.04em}}
</style>
<!-- terminal block -->
<rect x="20" y="14" width="460" height="54" fill="#c8c4ba"/>
<text x="250" y="47" text-anchor="middle" class="tm">JFK TERMINAL 4</text>
<g stroke="#c8c4ba" stroke-width="6">{''.join(f'<line x1="{x}" y1="68" x2="{x}" y2="98"/>' for x in (80,170,330,420))}</g>
<!-- taxiway -->
<rect x="0" y="150" width="{W}" height="92" fill="#1b1d24"/>
<line x1="0" y1="150" x2="{W}" y2="150" stroke="{YEL}" stroke-width="2" opacity=".55"/>
<line x1="0" y1="242" x2="{W}" y2="242" stroke="{YEL}" stroke-width="2" opacity=".55"/>
<line x1="0" y1="196" x2="{W}" y2="196" stroke="{YEL}" stroke-width="2.5" stroke-dasharray="16 12"/>
<text x="16" y="266" class="tw">TAXIWAY</text>
{plane(CX+4, -90, 1.55, PAPER, "EL AL LY8", "BOEING 787 &#8594; TEL AVIV", 30, 300, "start")}
{plane(CX-4, 90, 0.95, SKY, "DELTA CONNECTION 5264", "CRJ-900 &#8594; BUFFALO", 480, 112, "end")}
<!-- contact burst -->
<g transform="translate({CX},{CY})">
<circle r="26" fill="none" stroke="{RED}" stroke-width="3.5"/>
<circle r="40" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 5"/>
<g stroke="{RED}" stroke-width="3" stroke-linecap="round">{"".join(f'<line x1="0" y1="-48" x2="0" y2="-60" transform="rotate({a})"/>' for a in (-60,-30,0,30,60,120,150,180,210,240))}</g>
</g>
<text x="{CX}" y="{CY+92}" text-anchor="middle" class="hit">TAILS MAKE CONTACT</text>
<text x="{W-6}" y="{H-6}" text-anchor="end" class="tw">ILLUSTRATION · NOT TO SCALE</text>
</svg>'''

html = wrap(f"""
<div class="footer"><span>Sources: Port Authority of NY &amp; NJ via AP, CNN, CBS &middot; Tue Dec 15, 2026</span><span>Whip illustration &middot; not to scale</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; AVIATION</span></div>
<div class="h1">TWO JETS <span class="y">CLIP TAILS</span> ON A JFK TAXIWAY</div>
<div class="map">{svg}</div>
<div class="facts">
  <div class="row"><div class="big">12:11<small>AM ET</small></div><div class="lab">TUESDAY, DEC. 15<br><i>both jets leaving Terminal 4</i></div></div>
  <div class="row"><div class="big">~310</div><div class="lab">PASSENGERS ON BOTH FLIGHTS<br><i>returned to the terminal</i></div></div>
  <div class="row"><div class="big r">3</div><div class="lab">MINOR INJURIES<br><i>non-life-threatening; declined treatment</i></div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>3 minor injuries</b> &middot; <b>JFK operating normally</b> &middot; El Al flight canceled &middot; <b>cause under investigation</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 24% 60%,#3a0d12 0%,#1a0a10 42%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.map{{position:absolute;left:30px;top:200px;width:{W}px;height:{H}px;z-index:5}}
.facts{{position:absolute;left:566px;right:48px;top:204px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:10px 24px;display:flex;flex-direction:column;justify-content:space-around}}
.row{{display:flex;align-items:center;gap:20px}}
.big{{flex:0 0 172px;white-space:nowrap;font-family:'Anton',sans-serif;font-size:48px;line-height:1;color:{YEL}}}
.big small{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.08em;margin-left:6px;color:{YEL}}}
.big.r{{color:{RED}}}
.lab{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.08em;color:{PAPER};line-height:1.35}}
.lab i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:14px;letter-spacing:0;color:{MUTE}}}
.strip{{position:absolute;left:566px;right:48px;top:470px;height:132px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:22px;padding:12px 22px}}
.wt{{font-family:'Anton',sans-serif;font-size:34px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.25;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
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
