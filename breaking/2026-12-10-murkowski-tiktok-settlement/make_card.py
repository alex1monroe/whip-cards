#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Sen. Murkowski criticizes using $300M TikTok settlement money for Trump's D.C. projects, Dec 10, 2026.
Sources: AP (Dec 7, Dec 10), NPR (Dec 7), NYT via Philadelphia Inquirer (Dec 7), CNN/Manu Raju (Dec 10). Copy-build of ../2026-12-10-megaspeed-shao-records/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-murkowski-tiktok-settlement"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: AP, Dec. 7 &amp; 10; NPR, Dec. 7; The New York Times, Dec. 7; Sen. Murkowski to CNN&rsquo;s Manu Raju, Dec. 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ETHICS &middot; YOUR MONEY</span></div>
<div class="left">
  <div class="q">&ldquo;ASK YOURSELF<br>WHAT YOUR<br><span class="y">NEIGHBOR<br>WOULD SAY.&rdquo;</span></div>
  <div class="att">SEN. LISA MURKOWSKI (R-AK), ON $300M IN TIKTOK SETTLEMENT MONEY FOR TRUMP&rsquo;S D.C. PROJECTS</div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>White House: the Justice Department vetted the move and found it legal. Interior: &ldquo;at no cost to taxpayers.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">WHERE THE MONEY WENT</div>
  <div class="box"><div class="bn">TIKTOK SETTLEMENT</div><div class="bs">August case over children&rsquo;s privacy</div></div>
  <div class="arr">&darr; <span>$300 MILLION</span></div>
  <div class="box"><div class="bn">NATIONAL PARK SERVICE</div><div class="bs">Donation account, not the Treasury</div></div>
  <div class="arr">&darr; <span>NO VOTE IN CONGRESS</span></div>
  <div class="box hot"><div class="bn">TRUMP&rsquo;S D.C. PROJECTS</div><div class="bs">Triumphal arch &middot; ballroom &middot; golf course</div></div>
  <div class="note">Two federal judges have blocked the arch for now</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Settlement money often goes to the Treasury, where Congress decides how it&rsquo;s spent. This $300M went to projects Congress never funded.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#4a1216 0%,#220b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:128px;width:600px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.att{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#c8c4ba;margin-top:8px;width:540px;line-height:1.35}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.25;color:{PAPER};margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:12px}}
.box{{background:#16161b;border:2px solid #3a3a42;padding:9px 14px 8px;text-align:center}}
.box.hot{{border-color:{RED}}}
.bn{{font-family:'Archivo Black',sans-serif;font-size:19px;letter-spacing:.04em;color:{PAPER}}}
.box.hot .bn{{color:{YEL}}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;color:#c8c4ba;margin-top:2px}}
.arr{{text-align:center;font-family:'Archivo Black',sans-serif;font-size:22px;color:{YEL};line-height:1;padding:7px 0 6px}}
.arr span{{font-size:13px;letter-spacing:.12em;vertical-align:middle;color:{YEL}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:#8a867c;text-align:center;margin-top:12px}}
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
