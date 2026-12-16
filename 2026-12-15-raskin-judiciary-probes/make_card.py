#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Rep. Jamie Raskin lays out House Judiciary Democrats' 2027 investigation priorities (Dec 15, 2026).
Source: Reuters (Richard Cowan), Dec 15, 2026 5:54 PM ET, via StreetInsider:
  https://www.streetinsider.com/Reuters/Democrats+gear+up+for+confrontation+with+Trump+over+pardons%2C+corruption/27480266.html
Develops @whipcampaigns G20/Doral ethics UPDATE: https://x.com/whipcampaigns/status/2132660746659987886
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-raskin-judiciary-probes"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

GAVEL = f'<svg width="64" height="64" viewBox="0 0 64 64"><rect x="10" y="14" width="30" height="14" rx="3" transform="rotate(-35 25 21)" fill="{YEL}"/><rect x="26" y="26" width="8" height="30" rx="3" transform="rotate(-35 30 41)" fill="{PAPER}"/><rect x="34" y="52" width="26" height="7" fill="{PAPER}"/></svg>'
HANDSHAKE = f'<svg width="64" height="64" viewBox="0 0 64 64"><path d="M4 30 L18 18 L30 26 L42 18 L60 30 L44 46 Q38 52 32 46 L20 40 Z" fill="none" stroke="{YEL}" stroke-width="5" stroke-linejoin="round"/><text x="32" y="38" text-anchor="middle" font-family="Anton" font-size="20" fill="{PAPER}">$</text></svg>'
COINS = f'<svg width="64" height="64" viewBox="0 0 64 64">{"".join(f"<ellipse cx=\"32\" cy=\"{52-i*9}\" rx=\"20\" ry=\"6\" fill=\"{YEL if i%2==0 else PAPER}\" stroke=\"#09090b\" stroke-width=\"2\"/>" for i in range(5))}</svg>'

rows = [(GAVEL, "PARDON POWERS", "Alleged abuse of clemency"),
        (HANDSHAKE, "&ldquo;PAY-TO-PLAY&rdquo;", "Incl. DOJ merger approvals"),
        (COINS, "ENRICHMENT", "Incl. hosting the G20 at Doral")]
rows_html = "".join(f'<div class="r"><div class="ic">{i}</div><div><div class="rn">{n}</div><div class="rs">{s}</div></div></div>' for i, n, s in rows)

html = wrap(f"""
<div class="footer"><span>Source: Reuters, Dec. 15, 2026 (Rep. Raskin remarks to reporters)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; ETHICS</span></div>
<div class="h1">RASKIN&rsquo;S <span class="y">FIRST TARGETS</span></div>
<div class="list"><div class="sh">HOUSE JUDICIARY PROBES, EARLY 2027</div>{rows_html}</div>
<div class="side">
  <div class="sh">TOOLS HE NAMED</div>
  <div class="t">SUBPOENAS</div><div class="t">ETHICS BILLS</div><div class="t">LAWSUITS</div>
  <div class="date"><span class="y">JAN. 3</span> &middot; DEMOCRATS TAKE THE HOUSE</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The new majority can compel testimony. Trump says he has acted within powers the Supreme Court has backed.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 45%,#3a1466 0%,#1c0a33 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:74px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.sh{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.16em;color:{YEL}}}
.list{{position:absolute;left:48px;top:228px;width:600px;height:252px;z-index:5}}
.r{{display:flex;align-items:center;gap:18px;margin-top:12px}}
.ic{{width:64px;height:64px;flex:none}}
.rn{{font-family:'Anton',sans-serif;font-size:36px;line-height:1;color:{PAPER};letter-spacing:.02em}}
.rs{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.06em;color:{MUTE};margin-top:4px;text-transform:uppercase}}
.side{{position:absolute;left:680px;right:48px;top:236px;height:240px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:18px 24px}}
.t{{font-family:'Anton',sans-serif;font-size:34px;line-height:1.15;color:{PAPER};margin-top:6px}}
.date{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.08em;color:{PAPER};margin-top:18px}}
.strip{{position:absolute;left:48px;right:48px;top:500px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:30px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:30px;line-height:1.0;color:{YEL};letter-spacing:.03em;flex:none}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
