#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Dec 10, 2026 Huang written statement to House Intelligence Committee (classified hearing):
"Recent reporting appears to confirm that, regrettably, NVIDIA chips have been diverted to China." Vera Rubin offered to regional
cloud providers "only under this framework" (Nvidia retains ownership of complete systems). Dec 1 statement: "Megaspeed did not divert
chips to China, to the best of my knowledge." Dec 9 10-Q: SEC/DOJ/Commerce/state probes. Nov 22 board reinstatement after WH staff assurances.
Trump Dec 10: "There are always limits, certainly." Sources: Business Insider full statement text
(businessinsider.com/jensen-huang-tells-congress-how-nvidia-will-track-ai-chips-2026-12), Semafor, NBC live blog, CNBC 12/01, The Independent.
Copy-build of ../2026-12-09-nvidia-10q-white-house-assurances/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-huang-house-intel"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

LENS = f'<svg width="18" height="18" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" fill="none" stroke="{YEL}" stroke-width="3"/><path d="M15.5 15.5L22 22" stroke="{YEL}" stroke-width="3.4" stroke-linecap="round"/></svg>'

html = wrap(f"""
<div class="footer"><span>Source: Huang statements to Congress, Dec 1 &amp; Dec 10; Nvidia 10-Q; Trump remarks Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">NVIDIA</span></div>
<div class="left">
  <div class="h1"><span class="qm">&ldquo;</span>NVIDIA CHIPS<br>HAVE BEEN<br><span class="y">DIVERTED<br>TO CHINA.&rdquo;</span></div>
  <div class="attr">&mdash; JENSEN HUANG, TO HOUSE INTEL &middot; DEC 10</div>
</div>
<div class="panel">
  <div class="ph">TIMELINE</div>
  <div class="tlr">
    <div class="st"><div class="d">NOV 22</div><div class="dt"></div><div class="ev">Reinstated after WH assurances</div></div>
    <div class="st"><div class="d">DEC 1</div><div class="dt"></div><div class="ev">Says Megaspeed didn&rsquo;t divert</div></div>
    <div class="st"><div class="d">DEC 9</div><div class="dt"></div><div class="ev">10-Q discloses federal probes</div></div>
    <div class="st now"><div class="d y">DEC 10</div><div class="dt"></div><div class="ev">Says chips were diverted</div></div>
  </div>
  <div class="other"><span class="ol">TRUMP, TODAY</span> &ldquo;There are always limits, certainly.&rdquo;</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Nvidia says it will keep ownership of Vera Rubin systems to track where they go.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:134px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:68px;line-height:.98;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.qm{{color:{YEL}}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:#c8c4ba;margin-top:12px}}
.other{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.32;color:#d6d2c8;margin-top:16px;border-left:6px solid #8a867c;padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-right:8px;vertical-align:3px}}
.panel{{position:absolute;right:48px;top:134px;width:500px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 22px 18px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};margin-bottom:10px;display:flex;align-items:center;gap:8px}}
.p2{{margin-top:14px;padding-top:12px;border-top:1px solid #24242a}}
.tlr{{position:relative;padding-left:4px}}
.tlr:before{{content:'';position:absolute;left:105px;top:14px;bottom:14px;width:3px;background:#3a3a42}}
.st{{display:flex;align-items:center;height:52px;position:relative}}
.d{{font-family:'Anton',sans-serif;font-size:28px;width:86px;color:#c8c4ba;letter-spacing:.02em}}
.dt{{width:16px;height:16px;border-radius:50%;background:#55525a;margin:0 18px 0 8px;position:relative;z-index:2;flex:0 0 16px}}
.now .dt{{background:{YEL};box-shadow:0 0 0 4px rgba(255,204,0,.25)}}
.ev{{font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:27px;color:{PAPER};white-space:nowrap}}
.now .ev{{color:{YEL}}}
.bodies{{display:flex;gap:10px}}
.bd{{flex:1;text-align:center;font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.05em;color:{INK};background:{YEL};padding:11px 4px 10px}}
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
