#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Washington Post-Ipsos poll (2,473 U.S. adults, Dec 4-8, 2026, +/-2 pts), Q25: Trump encouraging
Nvidia's board to reinstate Huang: 71% inappropriate (43 totally, 28 mostly), 24% appropriate (6 totally, 18 mostly), 6% no answer.
Q26d: 47% say reinstatement reflects desire for U.S. to lead China in AI. Source: Ipsos topline
https://www.ipsos.com/sites/default/files/ct/news/documents/2026-12/Washington%20Post-Ipsos%20December%202026%20Poll%20Topline%2012.9%20release%20v2.pdf
Copy-build of ../2026-12-09-hatch-act-cabinet-mamdani/make_card.py (v4base). Two-tone chip, no dot. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-nvidia-huang-post-ipsos-poll"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"


BARS = [("INAPPROPRIATE", 71, RED), ("APPROPRIATE", 24, "#8a867c")]
bars = "".join(f'<div class="br"><div class="bl">{l}</div><div class="bt"><div class="bf" style="width:{v}%;background:{c}"></div></div><div class="bv">{v}%</div></div>' for l, v, c in BARS)
html = wrap(f"""
<div class="footer"><span>Source: Washington Post-Ipsos poll, 2,473 U.S. adults, Dec 4&ndash;8, 2026 &plusmn;2 pts</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">POLL: MOST CALL<br>TRUMP&rsquo;S HUANG PUSH<br><span class="y">INAPPROPRIATE</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>47% say the reinstatement reflects a desire for the U.S. to stay ahead of China in AI.</div>
</div>
<div class="panel">
  <div class="ph">TRUMP ENCOURAGING NVIDIA&rsquo;S BOARD TO REINSTATE HUANG WAS&hellip;</div>
  <div class="bars">{bars}</div>
  <div class="nt">6% no answer</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">57% call the reinstatement an example of special treatment for the powerful.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d2e 0%,#1a0a1c 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:130px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:118px;width:500px;height:354px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 22px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;line-height:1.35;letter-spacing:.12em;color:{MUTE};text-align:center}}
.bars{{display:flex;flex-direction:column;gap:26px;margin-top:30px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:{PAPER};margin-bottom:8px}}
.br{{position:relative}}
.bt{{height:58px;background:#1d1d23;width:340px}}
.bf{{height:100%}}
.bv{{position:absolute;right:0;bottom:2px;font-family:'Anton',sans-serif;font-size:56px;line-height:1;color:{YEL}}}
.nt{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;color:{MUTE};margin-top:18px}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:114px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
