#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Sen. Josh Hawley (R-Mo.) rolling out the "Moratorium on AI Data Centers Act" -
1-year nationwide ban on building new AI data centers or upgrading existing ones unless 5 conditions are met.
Source: NBC News exclusive, Dec 9, 2026 12:12 PM ET
(nbcnews.com/politics/trump-administration/live-blog/trump-supreme-court-deportations-congress-shutdown-live-updates-rcna613652/rcrd125171).
Context: NBC calls it a hard line rare among Republicans; bill not yet formally introduced.
Copy-build of ../2026-11-22-house-258-seats/make_card.py (v4base). Illustration only. Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-hawley-moratorium"
RED, YEL, GRN, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#2fd28a", "#09090b", "#f4f0e6", "#8a867c"

S = f'fill="none" stroke="{PAPER}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
ICONS = [
    # bolt: utility costs
    f'<path d="M20 4L9 20h8l-3 12 13-17h-8l3-11z" fill="{YEL}" stroke="{YEL}" stroke-width="1.5" stroke-linejoin="round"/>',
    # house + land: landowners
    f'<path d="M6 17L18 7l12 10" {S}/><path d="M9.5 15v12h17V15" {S}/><path d="M3 31h30" stroke="{YEL}" stroke-width="2.6" stroke-linecap="round"/>',
    # people: public forums
    f'<circle cx="11" cy="12" r="4" {S}/><circle cx="25" cy="12" r="4" {S}/><path d="M3.5 29c0-5 3.4-8.5 7.5-8.5s7.5 3.5 7.5 8.5M17.5 29c0-5 3.4-8.5 7.5-8.5s7.5 3.5 7.5 8.5" {S}/><circle cx="18" cy="6" r="2.2" fill="{YEL}"/>',
    # magnifier over $: disclose incentives
    f'<circle cx="15" cy="15" r="10" {S}/><path d="M22.5 22.5L31 31" stroke="{PAPER}" stroke-width="3" stroke-linecap="round"/><text x="15" y="20.5" text-anchor="middle" font-family="Archivo Black" font-size="14" fill="{YEL}">$</text>',
    # document crossed: no NDAs
    f'<path d="M9 4h13l6 6v22H9z" {S}/><path d="M13 15h10M13 20h10M13 25h6" stroke="{MUTE}" stroke-width="2" stroke-linecap="round"/><path d="M4 32L32 4" stroke="{RED}" stroke-width="3.2" stroke-linecap="round"/>',
]
ITEMS = ["Cover utility costs", "Compensate landowners", "Hold public forums", "Disclose all incentives", "No NDA<span class=\"lc\">s</span>"]
rows = "".join(
    f'<div class="row"><div class="num">{i+1}</div><svg class="ic" width="44" height="44" viewBox="0 0 36 36">{ic}</svg>'
    f'<div class="lbl">{t}</div><div class="chk"><svg width="26" height="26" viewBox="0 0 26 26"><path d="M5 13.5l5 5L21 7" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>'
    for i, (ic, t) in enumerate(zip(ICONS, ITEMS)))

html = wrap(f"""
<div class="footer"><span>Source: NBC News, Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>BREAKING &middot; AI &amp; ENERGY</div>
<div class="left">
  <div class="h1">1-YEAR BAN ON<br><span class="y">NEW AI DATA CENTERS</span></div>
  <div class="q">&ldquo;American families bear the burden of high utility bills.&rdquo;</div>
  <div class="att">Sen. Josh Hawley (R-Mo.)</div>
  <div class="other"><span class="ol">CONTEXT</span>Rare GOP hard line, per NBC. Bill not yet introduced.</div>
</div>
<div class="panel">
  <div class="ph">MORATORIUM ON AI DATA CENTERS ACT</div>
  <div class="ps">Projects proceed only if all 5 are met</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">New AI data centers and upgrades would pause 1 year unless they meet all 5.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:126px;width:520px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:66px;line-height:1;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.18;letter-spacing:-.01em;color:{PAPER};margin-top:18px;border-left:6px solid {YEL};padding-left:14px}}
.att{{font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:19px;letter-spacing:.08em;text-transform:uppercase;color:{MUTE};margin-top:8px;padding-left:20px}}
.other{{font-family:'Inter',sans-serif;font-weight:600;font-size:16px;color:#c8c4ba;margin-top:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;margin-right:10px;vertical-align:2px}}
.panel{{position:absolute;right:48px;top:112px;width:560px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 18px 10px}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER}}}
.ps{{font-family:'Inter',sans-serif;font-size:14px;font-weight:600;color:{MUTE};margin:3px 0 6px}}
.row{{display:flex;align-items:center;gap:14px;height:50px;border-top:1px solid #24242a}}
.num{{font-family:'Anton',sans-serif;font-size:26px;color:{RED};width:18px;text-align:center}}
.ic{{flex:0 0 44px}}
.lbl{{flex:1;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:30px;letter-spacing:.01em;text-transform:uppercase;color:{PAPER}}}
.lc{{text-transform:none}}
.chk{{width:34px;height:34px;background:{YEL};display:flex;align-items:center;justify-content:center;border-radius:4px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:32px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
