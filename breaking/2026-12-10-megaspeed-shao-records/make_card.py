#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Reuters exclusive, Megaspeed records show dealings with indicted exec Shuwei Shao's company, Dec 10, 2026.
Sources: Reuters (via Investing.com / Euronext), CBS News. Copy-build of ../2026-12-10-big-bend-land-suits/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-megaspeed-shao-records"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Reuters exclusive, Dec. 10, 2026; CBS News, Dec. 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">NVIDIA &middot; CHIPS TO CHINA</span></div>
<div class="left">
  <div class="h1">MEGASPEED DISOWNED<br>AN INDICTED EXEC.<br><span class="y">RECORDS SHOW A $190M<br>DEAL WITH HIS FIRM&rsquo;S UNIT.</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>Megaspeed says his activity was &ldquo;unrelated to the company.&rdquo; It is not charged. The records don&rsquo;t show chip smuggling.</div>
</div>
<div class="panel">
  <div class="ph">WHAT THE RECORDS SHOW</div>
  <div class="box hot"><div class="bn">SHUWEI SHAO</div><div class="bs">Indicted Dec. 8 in a $2.5B Nvidia server case</div></div>
  <div class="arr">&darr; <span>CONTROLS 36%</span></div>
  <div class="box"><div class="bn">LETTALL &rarr; LETACT CLOUD</div><div class="bs">Shao&rsquo;s Chinese company and its Singapore unit</div></div>
  <div class="arr">&darr; <span>$190M CLOUD DEAL, JUNE 2024</span></div>
  <div class="box"><div class="bn">MEGASPEED</div><div class="bs">Ex-executive Alice Huang approved a 2024 Letact deal</div></div>
  <div class="note">Seven record entries, May 2024 to Feb. 2025, reviewed by Reuters</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Records tie Megaspeed to the indicted exec&rsquo;s network. After hours with Jensen Huang today, House Intel&rsquo;s top Democrat sees &ldquo;far more questions now than answers.&rdquo;</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#123a2a 0%,#0d1a14 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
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
