#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Trump EO establishing the National Compact to Defeat Violent Crime, signed Dec 10, 2026.
Sources: White House order text (whitehouse.gov/presidential-actions/2026/12/establishing-the-national-compact-to-defeat-violent-crime/):
Sec.2(b) AG works with "every willing Governor and State legislature" to enact legislation; Sec.3(a) model state legislation
within 45 days: (i) 30-yr mandatory minimum for drive-by shooting, armed robbery, armed carjacking, armed home invasion,
attempted murder, aggravated assault; (ii) life without parole on third serious felony; (iii) pretrial detention for those
charged with serious offenses with multiple prior felonies; (vi) minors who commit serious violent offenses treated as adults;
Sec.5 priority assistance to States who implement the Compact: discretionary grants, federal LE deployments, training.
WH fact sheet (Dec 10, 2026) same. Copy-build of ../2026-12-10-dow-cpi-selloff/make_card.py (v4base). Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-crime-compact-eo"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
ITEMS = [("30 YRS", "Minimum for armed violent crimes"),
         ("LIFE", "No parole after a 3rd serious felony"),
         ("JAIL", "Repeat felons held pending new charges"),
         ("ADULT", "Minors tried as adults: serious violence")]
rows = "".join(f'<div class="row"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in ITEMS)
html = wrap(f"""
<div class="footer"><span>Source: White House executive order &amp; fact sheet &middot; Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>BREAKING &middot; PUBLIC SAFETY</div>
<div class="left">
  <div class="h1">TRUMP SIGNS<br><span class="y">CRIME COMPACT</span></div>
  <div class="q">Model state laws due in 45 days.</div>
</div>
<div class="panel">
  <div class="ph">THE MODEL STATE LAWS</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">States must pass the laws. States that join get priority for federal grants and agents.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#0f2a5c 0%,#0b1430 45%,#09090b 85%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:142px;width:590px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:80px;line-height:1;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:29px;line-height:1.2;letter-spacing:-.01em;color:{PAPER};margin-top:24px;border-left:6px solid {YEL};padding-left:14px;width:500px}}
.panel{{position:absolute;right:48px;top:112px;width:500px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 20px 12px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};text-align:center;margin-bottom:10px}}
.row{{display:flex;align-items:center;gap:16px;border-top:2px solid #2a2a34;padding:12px 0 11px}}
.k{{flex:0 0 132px;font-family:'Anton',sans-serif;font-size:44px;line-height:1;color:{YEL};text-align:center}}
.v{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.15;color:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:31px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
