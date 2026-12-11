#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Sens. Murray, Reed, Merkley, Van Hollen (D) open probe into how $300M TikTok child-privacy settlement
reached the NPS Donations account funding Trump's triumphal arch; letters Dec 11, 2026 to DOJ (Blanche), Treasury (Bessent),
Interior (Burgum) and TikTok CEO Shou Zi Chew, answers due Dec 21, 2026. Sources: Reuters (Shepardson, Dec 11), Sen. Murray press
release + four letters on appropriations.senate.gov. Copy-build of ../2026-12-10-murkowski-tiktok-settlement/make_card.py (v4base).
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-senate-dems-tiktok-settlement-probe"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Reuters, Dec. 11, 2026; letters from Sens. Murray, Reed, Merkley &amp; Van Hollen, Dec. 11, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">ETHICS &middot; YOUR MONEY</span></div>
<div class="left">
  <div class="h1">SENATE DEMOCRATS<br>OPEN A PROBE INTO<br><span class="y">THE TIKTOK<br>MONEY TRAIL</span></div>
  <div class="att">SENS. MURRAY, REED, MERKLEY &amp; VAN HOLLEN (D)</div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>White House: DOJ &ldquo;thoroughly vetted and found to be legal&rdquo; the use of the funds. Interior: no cost to taxpayers.</div>
</div>
<div class="panel">
  <div class="ph">THE MONEY TRAIL THEY WANT TRACED</div>
  <div class="box"><div class="bn">TIKTOK SETTLEMENT</div><div class="bs">Children&rsquo;s privacy case &middot; $300M paid</div></div>
  <div class="arr">&darr; <span>SETTLEMENT SAYS: &ldquo;TREASURER OF THE U.S.&rdquo;</span></div>
  <div class="box q"><div class="bn">? &nbsp;HOW, WHO, ON WHAT AUTHORITY</div></div>
  <div class="arr">&darr;</div>
  <div class="box hot"><div class="bn">NPS DONATIONS ACCOUNT</div><div class="bs">National Park Service &middot; pays for Trump&rsquo;s arch</div></div>
  <div class="due"><span>ANSWERS DUE DEC. 21</span><br><b>DOJ &middot; TREASURY &middot; INTERIOR &middot; TIKTOK</b></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The senators asked for every transfer, the legal basis for each, and any other settlements moved the same way. TikTok is asked what it knew.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#4a1216 0%,#220b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:128px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:54px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.att{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:#c8c4ba;margin-top:8px;width:540px;line-height:1.35}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:18px;line-height:1.25;color:{PAPER};margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:10px}}
.box{{background:#16161b;border:2px solid #3a3a42;padding:8px 14px 7px;text-align:center}}
.box.hot{{border-color:{RED}}} .box.q{{border:2px dashed {YEL};background:#1d1a0c}}
.bn{{font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.04em;color:{PAPER}}}
.box.hot .bn{{color:{YEL}}} .box.q .bn{{color:{YEL};font-size:16px}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;color:#c8c4ba;margin-top:2px}}
.arr{{text-align:center;font-family:'Archivo Black',sans-serif;font-size:20px;color:{YEL};line-height:1;padding:6px 0 5px}}
.arr span{{font-size:12px;letter-spacing:.1em;vertical-align:middle;color:{YEL}}}
.due{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;color:#c8c4ba;text-align:center;margin-top:12px}}
.due b{{font-family:'Archivo Black',sans-serif;font-weight:400;font-size:12px;letter-spacing:.1em;color:{PAPER};display:inline-block;margin-top:7px}}
.due span{{font-family:'Archivo Black',sans-serif;background:{RED};color:{PAPER};letter-spacing:.1em;padding:3px 8px 2px}}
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
