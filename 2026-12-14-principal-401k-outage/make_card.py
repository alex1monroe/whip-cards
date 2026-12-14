#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Principal Financial 401(k) outage hits day 12.
Sources: Principal service update (last updated Dec 12) https://www.principal.com/service-update
Newsweek Dec 14 https://www.newsweek.com/principal-401k-outage-11-days-retirement-savings-12820579 ; NPR Dec 11
Facts: suspicious activity identified late Dec 2; customer-facing systems taken offline Dec 3; as of Dec 13-14 some
customers still can't access online retirement accounts; no date for full restoration; ~42,000 DC plans covering
11.3M eligible participants (number affected not disclosed); Principal: "Your retirement savings are secure and remain
invested"; no confirmed data compromise; investigation ongoing.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-principal-401k-outage"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

def cell(d):
    if d == 2: cls = "c warn"
    elif d == 14: cls = "c down now"
    else: cls = "c down"
    return f'<div class="{cls}"><div class="m">DEC</div><div class="d">{d}</div></div>'

cells = "".join(cell(d) for d in range(2, 15))
html = wrap(f"""
<div class="footer"><span>Sources: Principal service update (Dec. 12), Newsweek (Dec. 14), NPR (Dec. 11)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">RETIREMENT</span></div>
<div class="h1">PRINCIPAL 401(K) OUTAGE HITS <span class="y">DAY 12</span></div>
<div class="flow">
  <div class="cal">
    <div class="cells">{cells}</div>
    <div class="bar"><span>12-DAY OUTAGE</span></div>
    <div class="lab l1"><div class="k">DEC 2</div><div class="t">Suspicious activity found</div></div>
    <div class="lab l2"><div class="k">DEC 3</div><div class="t">Systems taken offline</div></div>
    <div class="lab l3"><div class="k">TODAY</div><div class="t">Still down for some</div></div>
  </div>
  <div class="stat"><div class="n">11.3M</div><div class="s">eligible participants on its plans</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Savings stay invested, per Principal, but some savers still can&rsquo;t get into online accounts. No restore date yet.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.flow{{position:absolute;left:48px;right:48px;top:210px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.cal{{position:relative;width:812px;padding:26px 0 0 24px}}
.cells{{display:flex;gap:6px}}
.c{{width:52px;height:64px;background:#1c1c22;border:2px solid #2c2c34;text-align:center;padding-top:6px}}
.c .m{{font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.12em;color:{MUTE}}}
.c .d{{font-family:'Anton',sans-serif;font-size:30px;line-height:1.1;color:{PAPER}}}
.warn{{border-color:{YEL};background:#2a2410}} .warn .m{{color:{YEL}}}
.down{{background:#5a1216;border-color:#8a1c20}} .down .m{{color:#ffb3b0}}
.now{{background:{RED};border-color:{YEL};box-shadow:0 0 0 2px {YEL}}} .now .m{{color:{INK}}} .now .d{{color:{INK}}}
.bar{{position:absolute;left:{24+58}px;top:98px;width:{12*58-6}px;height:22px;border-left:3px solid {RED};border-right:3px solid {RED};display:flex;align-items:center;justify-content:center}}
.bar:before{{content:"";position:absolute;left:0;right:0;top:10px;height:2px;background:{RED}}}
.bar span{{position:relative;background:#0c0c10;padding:0 12px;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:#ff6b68}}
.lab{{position:absolute;top:134px;width:210px}}
.lab .k{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:{MUTE}}}
.lab .t{{font-family:'Anton',sans-serif;font-size:28px;line-height:1.05;color:{PAPER};margin-top:6px}}
.l1{{left:24px;width:170px}} .l1 .k{{color:{YEL}}}
.l2{{left:250px;width:200px}} .l2 .k{{color:#ff6b68}}
.l3{{right:{812-(24+13*58-6)}px;text-align:right}} .l3 .k,.l3 .t{{color:{YEL}}} .l3 .t{{font-size:31px}}
.stat{{flex:1;border-left:2px solid #2c2c34;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 18px}}
.stat .n{{font-family:'Anton',sans-serif;font-size:92px;line-height:1;color:{YEL}}}
.stat .s{{font-family:'Anton',sans-serif;font-size:28px;line-height:1.05;color:{PAPER};margin-top:8px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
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
