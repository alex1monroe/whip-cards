#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House passes stopgap funding bill (CR) 344-74, Dec 9, 2026 ~1:38 PM ET.
Sources: Punchbowl News (Jake Sherman, x.com/JakeSherman/status/2130733806147744254; Andrew Desiderio 12:58 PM ET
on Senate GOP postponing procedural vote on broader package); AP
(apnews.com/article/house-senate-government-shutdown-deadline-funding-5d2a74b96dc631f635f292c504b1c45b):
funds most of government through March 19 + full-year VA, military construction, legislative branch;
Senate favors broader package. Funding expires midnight Friday (Dec 11).
Copy-build of ../2026-12-09-hawley-data-center-moratorium/make_card.py (v4base). Illustration only. Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-house-cr"
RED, YEL, GRN, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#2fd28a", "#09090b", "#f4f0e6", "#8a867c"
YES, NO = 344, 74
yes_pct = YES / (YES + NO) * 100

CHECK = f'<svg width="30" height="30" viewBox="0 0 26 26"><path d="M5 13.5l5 5L21 7" fill="none" stroke="{INK}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = f'<svg class="arr" width="34" height="24" viewBox="0 0 34 24"><path d="M2 12h26M20 4l8 8-8 8" fill="none" stroke="{MUTE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

html = wrap(f"""
<div class="footer"><span>Source: AP; Punchbowl News, Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>BREAKING &middot; SHUTDOWN WATCH</div>
<div class="left">
  <div class="h1">HOUSE PASSES<br><span class="y">STOPGAP, 344-74</span></div>
  <div class="q">Funds most of the government through March&nbsp;19.</div>
  <div class="other"><span class="ol">SENATE</span>GOP postponed a vote on its broader package.</div>
</div>
<div class="panel">
  <div class="ph">HOUSE VOTE</div>
  <div class="bar"><div class="by" style="width:{yes_pct:.2f}%"><span>YES {YES}</span></div><div class="bn"><span>{NO}</span></div></div>
  <div class="ph p2">PATH TO AVOID A SHUTDOWN</div>
  <div class="path">
    <div class="st done"><div class="ic">{CHECK}</div><div class="sl">HOUSE</div></div>
    {ARROW}
    <div class="st open"><div class="ic">?</div><div class="sl">SENATE</div></div>
    {ARROW}
    <div class="st dl"><div class="ic clk"><svg width="30" height="30" viewBox="0 0 30 30"><circle cx="15" cy="15" r="11" fill="none" stroke="{PAPER}" stroke-width="3"/><path d="M15 8v7l5 3" fill="none" stroke="{PAPER}" stroke-width="3" stroke-linecap="round"/></svg></div><div class="sl">FRI MIDNIGHT</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Shutdown odds now hinge on the Senate before midnight Friday.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:132px;width:540px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:76px;line-height:1;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER};margin-top:22px;border-left:6px solid {YEL};padding-left:14px}}
.other{{font-family:'Inter',sans-serif;font-weight:600;font-size:17px;color:#c8c4ba;margin-top:22px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;margin-right:10px;vertical-align:2px}}
.panel{{position:absolute;right:48px;top:112px;width:520px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 20px 18px}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};margin-bottom:10px}}
.p2{{margin-top:22px;padding-top:14px;border-top:1px solid #24242a}}
.bar{{display:flex;height:58px;width:100%}}
.by{{background:{GRN};display:flex;align-items:center;padding-left:14px}}
.bn{{flex:1;background:{RED};display:flex;align-items:center;justify-content:center}}
.bar span{{font-family:'Anton',sans-serif;font-size:36px;color:{INK};line-height:1}}
.bn span{{color:{PAPER}}}
.path{{display:flex;align-items:flex-start;justify-content:space-between}}
.st{{display:flex;flex-direction:column;align-items:center;gap:8px;width:120px}}
.ic{{flex:0 0 52px;width:52px;height:52px;box-sizing:border-box;overflow:hidden;border-radius:6px;display:flex;align-items:center;justify-content:center;font-family:'Anton',sans-serif;font-size:36px;line-height:1}}
.done .ic{{background:{YEL}}}
.open .ic{{background:transparent;border:3px dashed {YEL};color:{YEL};box-sizing:border-box}}
.dl .ic{{background:{RED}}}
.sl{{font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:25px;letter-spacing:.02em;color:{PAPER};text-align:center;white-space:nowrap}}
.dl .sl{{color:{RED}}}
.arr{{flex:0 0 34px;margin-top:14px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:34px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
