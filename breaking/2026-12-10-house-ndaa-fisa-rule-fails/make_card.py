#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House rejects rule for NDAA + FISA Section 702 renewal, 197-224 (14 Republicans against), Dec 10, 2026 ~3:35 PM ET.
Sources: Politico (O'Brien/Ng, 3:38 PM ET): 197-224, 14 House Republicans, $1.15T Pentagon policy bill, "has become law every year for over six decades";
Reuters via Devdiscourse (197-224); Jake Sherman/Punchbowl X posts 3:01 PM (college sports rule 205-220, 12 R no) and 3:35/3:39 PM ET (GOP to rework the rules);
Brennan Center / CRS LSB11444: statute lapsed June 12, 2026; FISC certifications run to March 17, 2027.
Copy-build of ../2026-12-09-senate-funding-package-fails/make_card.py (v4base). Bars = yes share of yes+no. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-house-ndaa-fisa-rule-fails"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
ROWS = [("DEFENSE BILL + FISA RULE", 197, 224, "3:35 PM"), ("COLLEGE SPORTS RULE", 205, 220, "3:01 PM")]
def row(nm, y, n, t, k):
    pct = y / (y + n) * 100
    return f'''<div class="row{' r2' if k else ''}"><div class="rh"><span class="nm">{nm}</span><span class="res fail">FAILED</span></div>
    <div class="rv"><span class="vt{' y' if not k else ''}">{y}&ndash;{n}</span><span class="note">{t} ET</span></div>
    <div class="track"><div class="fill {'hy' if not k else 'sy'}" style="width:{pct:.2f}%"></div><div class="line" style="left:50%"><span>HALF</span></div></div></div>'''
rows = "".join(row(*r, k) for k, r in enumerate(ROWS))
html = wrap(f"""
<div class="footer"><span>Source: House votes via Politico, Reuters, Punchbowl News &middot; Dec 10, 2026. 702 dates: CRS; Brennan Center</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">CONGRESS &middot; DEFENSE &amp; PRIVACY</span></div>
<div class="left">
  <div class="h1">HOUSE BLOCKS<br><span class="y">DEFENSE BILL AND<br>SURVEILLANCE RENEWAL</span></div>
  <div class="other"><span class="ol">WHAT'S NEXT</span><br>GOP leaders plan to rework the rule and try again.</div>
</div>
<div class="panel">
  <div class="ph">HOUSE RULE VOTES TODAY</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The yearly Pentagon bill is stuck. Section 702 surveillance runs on court orders until March 17, 2027.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:64px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.25;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{MUTE};text-align:center;margin-bottom:10px}}
.row{{position:relative}}
.r2{{margin-top:22px;padding-top:16px;border-top:1px solid #24242a}}
.rh{{display:flex;align-items:center;justify-content:space-between}}
.nm{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:{PAPER}}}
.res{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;padding:3px 10px 2px}}
.fail{{background:{RED};color:{PAPER}}}
.rv{{display:flex;align-items:baseline;gap:14px;margin-top:4px}}
.vt{{font-family:'Anton',sans-serif;font-size:46px;line-height:1.05;color:{PAPER}}}
.note{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{MUTE}}}
.track{{position:relative;height:36px;background:#2a2a30;margin-top:22px}}
.fill{{position:absolute;left:0;top:0;bottom:0}}
.sy{{background:#8a867c}} .hy{{background:{YEL}}}
.line{{position:absolute;top:-22px;bottom:-6px;width:0;border-left:3px dashed {RED}}}
.line span{{position:absolute;top:0;left:8px;white-space:nowrap;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{RED}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
