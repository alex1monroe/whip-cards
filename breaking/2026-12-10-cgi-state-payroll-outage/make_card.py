#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): CGI Advantage outage hits state payroll, Dec 10, 2026.
Sources: AP, Axios, Iowa governor release, CBS Chicago (Mendoza), GovTech. Copy-build of ../2026-12-10-senate-rotor-act/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-cgi-state-payroll-outage"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: AP, Axios, Iowa Gov. Reynolds, Illinois Comptroller Mendoza via CBS Chicago, GovTech, Dec. 9&ndash;10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">INFRASTRUCTURE &middot; CYBER</span></div>
<div class="left">
  <div class="h1">NOW IT&rsquo;S<br>STATE PAYCHECKS<br><span class="y">VENDOR PULLS<br>PAYROLL SYSTEMS<br>OFFLINE</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>CGI and Illinois: no evidence data was taken. Link to the jobless-site attacks is unclear.</div>
</div>
<div class="panel">
  <div class="ph">HOW IT UNFOLDED</div>
  <div class="tl2"><div class="tr "><div class="dot"></div><div class="td">LATE LAST WEEK</div><div class="tx">Attacks begin hitting state unemployment sites (AP)</div></div><div class="tr "><div class="dot"></div><div class="td">DEC. 8</div><div class="tx">CGI spots an intruder trying to reach its Phoenix databases; pulls all hosted Advantage systems</div></div><div class="tr "><div class="dot"></div><div class="td">DEC. 9</div><div class="tx">Illinois payroll and payment system goes dark</div></div><div class="tr hot"><div class="dot"></div><div class="td">DEC. 10</div><div class="tx">IL, IA, AZ, CO warn pay may be late; Illinois says fix expected tonight</div></div></div>
  <div class="note">Also hit, per officials: Maine, Utah, Wyoming, Michigan</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Some state workers, retirees and contractors could be paid late. Illinois says its worst case is a one-business-day delay.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#14283a 0%,#0f141c 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:520px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:12px}}
.tl2{{position:relative;border-left:3px solid #3a3a42;margin-left:10px;padding-left:0}}
.tr{{position:relative;padding:0 0 13px 22px}}
.dot{{position:absolute;left:-9px;top:3px;width:15px;height:15px;border-radius:50%;background:#6a675f}}
.tr.hot .dot{{background:{YEL};box-shadow:0 0 0 4px rgba(255,204,0,.25)}}
.td{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE}}}
.tr.hot .td{{color:{YEL}}}
.tx{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;line-height:1.2;color:{PAPER}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:{MUTE};text-align:center;margin-top:2px}}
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
