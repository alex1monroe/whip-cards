#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Trump-chaired Kennedy Center sponsorship packages touted access to administration officials, Dec 10, 2026.
Sources: The Washington Post (Dec 10, 9:24 PM ET); EPW Democrats' letter + 52-page appendix (12.7.26-Appendix.pdf, p.35 sponsorship one-pager;
p.10 Donlon email; p.29-32 Kazakhstan wire). Copy-build of ../2026-12-10-ercot-data-center-audit/make_card.py (v4base). Illustration only;
no document or WaPo imagery reproduced. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-kennedy-center-sponsorships"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: The Washington Post, Dec. 10, 2026; Kennedy Center records released by Sen. Whitehouse, Sen. Warner, Rep. Beatty &amp; Rep. Larsen</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ETHICS &middot; ACCESS</span></div>
<div class="left">
  <div class="h">&ldquo;UNPARALLELED<br>ACCESS&rdquo; TO<br><span class="y">&ldquo;ADMINISTRATION<br>CONTACTS&rdquo;</span></div>
  <div class="att">KENNEDY CENTER SPONSORSHIP PITCH, JAN. 2026 &middot; TRUMP IS THE CENTER&rsquo;S CHAIRMAN</div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>The White House and Kennedy Center did not immediately respond, per The Post. The records don&rsquo;t show anyone bought a package.</div>
</div>
<div class="panel">
  <div class="ph">WHAT THE PITCH OFFERED</div>
  <div class="bar"><div class="bl">SPONSOR &middot; 1 AVAILABLE, EXCLUSIVE</div>
    <div class="track"><div class="fill y" style="width:100%"></div></div><div class="bv y">$3 MILLION</div></div>
  <div class="bar"><div class="bl">CO-SPONSOR &middot; 2 AVAILABLE</div>
    <div class="track"><div class="fill w" style="width:50%"></div></div><div class="bv">$1.5 MILLION</div></div>
  <div class="perks"><div>&#9656; Lounge opening with invites to the administration and Congress</div><div>&#9656; VIP receptions &middot; private dinner with center president</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Staff also offered Qatar&rsquo;s embassy help inviting Cabinet secretaries to a dinner. Four lawmaker trustees want answers on foreign gifts by Dec. 21.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#3a1550 0%,#1a0b26 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}} .r{{color:{RED}}}
.left{{position:absolute;left:48px;top:122px;width:610px;z-index:5}}
.h{{font-family:'Anton',sans-serif;font-size:48px;line-height:.98;color:{PAPER};letter-spacing:.01em}}
.att{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#c8c4ba;margin-top:8px;width:600px;line-height:1.35}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:17px;line-height:1.22;color:{PAPER};margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:452px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:14px}}
.bar{{margin-bottom:14px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:#c8c4ba;margin-bottom:5px}}
.track{{height:30px;background:#1b1b21;width:100%}}
.fill{{height:100%}} .fill.y{{background:{YEL}}} .fill.w{{background:{PAPER}}}
.bv{{font-family:'Anton',sans-serif;font-size:26px;color:{PAPER};margin-top:2px;line-height:1.05}} .bv.y{{color:{YEL}}}
.perks{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;line-height:1.3;color:{PAPER};border-top:1px solid #33333a;padding-top:10px}}
.perks div{{margin-bottom:5px}}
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
