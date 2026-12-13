#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Sen. Thom Tillis (R-N.C.) on Meet the Press, Sun Dec 13, 2026: "It looks like all leads or all roads lead to
Lutnick"; said he doesn't think Commerce Sec. Howard Lutnick should keep his job over the Nvidia chip scandal. Lutnick testifies before
Senate Banking Thu Dec 17, 9 AM ET (C-SPAN3). Timeline: Dec 1 Lutnick pulled out of Dec 10 public hearing (The Hill, CNBC, Axios);
Dec 2 Tillis on X: show up "or he should immediately resign"; Lutnick: "See you on the 17th" (CNBC). See sources.md.
Copy-build of ../2026-12-10-megaspeed-shao-records/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-tillis-lutnick-nvidia"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Sen. Thom Tillis on Meet the Press, Dec. 13, 2026; Tillis on X, Dec. 2; The Hill; CNBC; C-SPAN</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="kick">SEN. THOM TILLIS (R-N.C.), SENATE BANKING</div>
  <div class="h1">&ldquo;ALL ROADS<br>LEAD TO<br><span class="y">LUTNICK.&rdquo;</span></div>
  <div class="sub">Tillis says the Commerce secretary should not keep his job over the Nvidia chip scandal.</div>
</div>
<div class="panel">
  <div class="ph">THE ROAD TO THURSDAY</div>
  <div class="tl-row"><div class="d">DEC 1</div><div class="dot"></div><div class="e">Lutnick pulls out of a Dec. 10 public hearing</div></div>
  <div class="tl-row"><div class="d">DEC 2</div><div class="dot"></div><div class="e">Tillis: testify or &ldquo;immediately resign.&rdquo; Lutnick agrees to Dec. 17</div></div>
  <div class="tl-row hot"><div class="d">DEC 13</div><div class="dot"></div><div class="e">Tillis: &ldquo;all roads lead to Lutnick&rdquo;</div></div>
  <div class="tl-row next"><div class="d">DEC 17</div><div class="dot"></div><div class="e">Lutnick testifies before Senate Banking, <span class="nw">9 AM ET</span></div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Lutnick answers in public, under oath, Thursday. A Republican on the panel questioning him says he should go.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:136px;width:600px;z-index:5}}
.kick{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:#c8c4ba;margin-bottom:8px}}
.h1{{font-family:'Anton',sans-serif;font-size:82px;line-height:.98;color:{PAPER};letter-spacing:.01em}}
.sub{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:10px}}
.tl-row{{display:flex;align-items:center;gap:14px;position:relative;padding:17px 0;border-left:3px solid #3a3a42;margin-left:86px;padding-left:0}}
.tl-row .d{{position:absolute;left:-90px;width:76px;text-align:right;font-family:'Archivo Black',sans-serif;font-size:18px;color:{PAPER};letter-spacing:.04em}}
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
