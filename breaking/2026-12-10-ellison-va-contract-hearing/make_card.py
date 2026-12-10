#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Larry Ellison at House Veterans' Affairs hearing, Dec 10, 2026.
Sources: hearing video (Acyn clip, 3:09 PM ET): Takano asks about WSJ-reported $45M to pro-Trump group -> Ellison "Yes";
Bloomberg (Brody Ford, 4:18 PM ET): Ellison denied friendship with Trump influenced the increase; ceiling $10B -> $27B;
Military Times Nov 19: modification awarded Aug 18, 2026, ceiling $26.94B; live at 19 of 170 VA medical centers; House VA Dems release Nov 19.
Copy-build of ../2026-12-10-house-ndaa-fisa-rule-fails/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-ellison-va-contract-hearing"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
dots = "".join(f'<i class="{"on" if k < 19 else ""}"></i>' for k in range(170))
html = wrap(f"""
<div class="footer"><span>Source: House Veterans' Affairs hearing video; Bloomberg; Military Times; House VA Committee &middot; Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ETHICS &middot; VETERANS</span></div>
<div class="left">
  <div class="h1">ELLISON: &ldquo;YES&rdquo;<br><span class="y">HE GAVE $45M TO A<br>PRO-TRUMP GROUP</span></div>
  <div class="other"><span class="ol">HIS SIDE</span><br>Ellison denied any role in raising Oracle's VA contract.</div>
</div>
<div class="panel">
  <div class="ph">VA HEALTH-RECORDS CONTRACT CAP</div>
  <div class="bl">2018 DEAL</div><div class="bar"><div class="f g" style="width:37%"></div><span class="bv">$10B</span></div>
  <div class="bl">AFTER AUG. 2026 RAISE</div><div class="bar"><div class="f y2" style="width:100%"></div><span class="bv dk">$27B</span></div>
  <div class="ph2">LIVE AT <span class="y">19</span> OF 170 VA MEDICAL CENTERS</div>
  <div class="grid">{dots}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Taxpayers' cap on the veterans' records system nearly tripled. It runs at 19 of 170 VA medical centers.</div>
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
.ph,.ph2{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{MUTE};text-align:center;margin-bottom:10px}}
.ph2{{margin-top:18px;color:{PAPER}}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{PAPER};margin:8px 0 4px}}
.bar{{position:relative;height:40px;background:#2a2a30}}
.f{{position:absolute;left:0;top:0;bottom:0}} .g{{background:#8a867c}} .y2{{background:{YEL}}}
.bv{{position:absolute;left:12px;top:2px;font-family:'Anton',sans-serif;font-size:32px;line-height:36px;color:{INK}}}
.grid{{display:grid;grid-template-columns:repeat(34,1fr);gap:3px}}
.grid i{{display:block;height:9px;background:#34343a;border-radius:1px}} .grid i.on{{background:{RED}}}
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
