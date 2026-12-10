#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House passes Iran war powers resolution H.Con.Res. 126, Dec 10, 2026.
Source: House Clerk Roll Call 354 https://clerk.house.gov/votes/2026354 ; CBS News https://www.cbsnews.com/news/house-war-powers-iran-resolution-vote/
Copy-build of ../2026-12-10-dol-h1b-wage-rule/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-house-iran-war-powers"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: House Clerk Roll Call 354, H.Con.Res. 126 (Dec. 10, 2026, 5:38 PM ET); CBS News</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">WAR POWERS &middot; IRAN</span></div>
<div class="left">
  <div class="h1">HOUSE VOTES TO<br>PULL U.S. FORCES<br><span class="y">OUT OF THE<br>IRAN WAR</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>The White House says the 1973 War Powers law is unconstitutional.</div>
</div>
<div class="panel">
  <div class="ph">HOUSE VOTE, H.CON.RES. 126</div>
  <div class="vrow"><div class="vl">YEA</div><div class="vt"><div class="vd" style="width:{209/213*100:.1f}%"></div><div class="vr" style="width:{4/213*100:.1f}%"></div></div><div class="vn y">213</div></div>
  <div class="vrow"><div class="vl">NAY</div><div class="vt"><div class="vg" style="width:{207/213*100:.1f}%"></div><div class="vi" style="width:{1/213*100:.1f}%"></div></div><div class="vn">208</div></div>
  <div class="legend"><span><i class="k kd"></i>DEMOCRATS</span><span><i class="k kr"></i>REPUBLICANS</span><span><i class="k ki"></i>IND.</span></div>
  <div class="path">
    <div class="st done">HOUSE<br><b>PASSED</b></div><div class="ar">&rarr;</div>
    <div class="st next">SENATE<br><b>NOT SCHEDULED</b></div>
  </div>
  <div class="note">4 Republicans joined 209 Democrats &middot; Senate rejected the last House-passed version in Nov.</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">It directs U.S. forces out of hostilities with Iran unless Congress declares war or authorizes force. The Senate has to act next.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a1414 0%,#1c0f0f 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:520px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:14px}}
.vrow{{display:flex;align-items:center;gap:10px;margin-bottom:12px}}
.vl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{PAPER};width:42px}}
.vt{{flex:1;height:34px;background:#1c1c22;display:flex}}
.vd{{height:100%;background:#3b82f6}} .vr{{height:100%;background:{RED}}} .vg{{height:100%;background:{RED}}} .vi{{height:100%;background:#c8c4ba}}
.vn{{font-family:'Anton',sans-serif;font-size:32px;color:{PAPER};width:60px;text-align:right}}
.legend{{display:flex;gap:22px;justify-content:center;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{PAPER};margin:4px 0 16px}}
.k{{display:inline-block;width:14px;height:10px;margin-right:6px;vertical-align:middle}} .kd{{background:#3b82f6}} .kr{{background:{RED}}} .ki{{background:#c8c4ba}}
.path{{display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:12px}}
.st{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};text-align:center;padding:10px 16px;border:2px solid #3a3a42;width:150px}}
.st b{{font-size:15px;color:{PAPER}}}
.st.done{{border-color:{YEL}}} .st.done b{{color:{YEL}}}
.st.next{{border-style:dashed}}
.ar{{font-family:'Anton',sans-serif;font-size:30px;color:{YEL}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:{MUTE};text-align:center}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
