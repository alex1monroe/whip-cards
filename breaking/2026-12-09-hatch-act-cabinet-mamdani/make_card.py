#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Office of Special Counsel found Lutnick (Commerce), Bessent (Treasury) and then-DHS Sec. Noem
violated the Hatch Act with official-capacity remarks against then-NYC mayoral candidate Zohran Mamdani. Complaints filed by CREW.
Sources: AP (apnews.com/article/trump-hatch-act-bessent-lutnick-noem-5a97a06b91dd80f59a469de8106d7cb6); CREW release on OSC findings.
Verbatim snippets: Lutnick (Fox Business) "get off their butts"; Bessent "American Peronist"; Noem NYC "would be a train wreck".
Copy-build of ../2026-12-09-senate-funding-package-fails/make_card.py (v4base). Two-tone chip, no dot.
Initials-in-silhouette badges only, no photos of real people. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-hatch-act-cabinet-mamdani"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
PEOPLE = [("HL", "LUTNICK", "COMMERCE", "get off their butts"),
          ("SB", "BESSENT", "TREASURY", "American Peronist"),
          ("KN", "NOEM", "THEN-DHS", "train wreck")]
def badge(ini):
    return (f'<svg width="74" height="74" viewBox="0 0 74 74"><circle cx="37" cy="37" r="35" fill="#1d1d23" stroke="{YEL}" stroke-width="3"/>'
            f'<circle cx="37" cy="28" r="12" fill="#3a3a44"/><path d="M13 62c3-13 13-19 24-19s21 6 24 19" fill="#3a3a44"/>'
            f'<text x="37" y="45" text-anchor="middle" font-family="Archivo Black" font-size="22" fill="{PAPER}">{ini}</text></svg>')
cols = "".join(f'''<div class="col"><div class="bd">{badge(i)}</div><div class="nm">{n}</div><div class="dp">{d}</div>
<div class="q">&ldquo;{q}&rdquo;</div></div>''' for i, n, d, q in PEOPLE)

html = wrap(f"""
<div class="footer"><span>Source: Office of Special Counsel via AP &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">WATCHDOG: 3 CABINET<br>MEMBERS <span class="y">BROKE<br>HATCH ACT</span></div>
  <div class="other"><span class="ol">BESSENT&rsquo;S STATED CONCERN</span><br>NYC &ldquo;will be coming to the federal government for the bailout.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">REMARKS AGAINST MAMDANI</div>
  <div class="cols">{cols}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The law bars officials from using their office to sway elections.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d2e 0%,#1a0a1c 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:130px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:66px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:118px;width:500px;height:354px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{MUTE};text-align:center}}
.cols{{display:flex;gap:10px;margin-top:14px}}
.col{{flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;background:#141419;padding:16px 8px 18px;height:272px;box-sizing:border-box}}
.nm{{font-family:'Anton',sans-serif;font-size:30px;line-height:1;color:{PAPER};margin-top:10px}}
.dp{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.14em;color:{YEL};margin-top:4px}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.15;color:{PAPER};margin-top:12px;flex:1;display:flex;align-items:center}}
.vio{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.14em;background:{RED};color:{PAPER};padding:3px 10px 2px}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:114px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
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
