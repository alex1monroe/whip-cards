#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): 8 states sue over $1.1B federal payment to RWE unit to drop NY Bight wind lease (Dec 14, 2026).
Sources: States' complaint, New York et al. v. U.S. Dept. of the Interior, No. 1:26-cv-08056 (E.D.N.Y., filed 12/14/26):
  https://ag.ny.gov/sites/default/files/court-filings/new-york-et-al-v-u.s-department-of-the-interior-complaint-2026.pdf
NY AG / Gov. Hochul release Dec 14, 2026: https://ag.ny.gov/press-release/2026/attorney-general-james-and-governor-hochul-announce-new-lawsuit-stop-trump
Reuters (Jan Wolfe) Dec 14, 2026 via The Guardian: https://www.theguardian.com/us-news/2026/dec/14/states-trump-administration-offshore-wind-lease-lawsuit
Map: PublicaMundi us-states.geojson (public domain). Lease marker position is approximate (complaint: ~56 nm off NY, ~32 nm off NJ).
Illustration only. Does not post."""
import sys, json, math, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-offshore-wind-lawsuit"
RED, YEL, INK, PAPER, MUTE, SEA = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"

geo = json.load(open(OUT / "us-states.geojson"))
SUE = {"New York": "NY", "New Jersey": "NJ", "Connecticut": "CT", "Delaware": "DE", "Maine": "ME",
       "Massachusetts": "MA", "Rhode Island": "RI", "Vermont": "VT"}
OTHER = ["Pennsylvania", "New Hampshire", "Maryland", "Ohio", "West Virginia", "Virginia", "District of Columbia"]
feats = {f["properties"]["name"]: f["geometry"] for f in geo["features"]}
def rings(g):
    return g["coordinates"] if g["type"] == "Polygon" else [r for p in g["coordinates"] for r in p]
minx, maxx, miny, maxy = -80.6, -66.6, 38.0, 47.6
k = math.cos(math.radians(43))
W, H = 460, 400
s = min(W / ((maxx - minx) * k), H / (maxy - miny))
ox = (W - (maxx - minx) * k * s) / 2; oy = (H - (maxy - miny) * s) / 2
def P(x, y): return ((x - minx) * k * s + ox, (maxy - y) * s + oy)
def path(g):
    d = ""
    for r in rings(g):
        d += "M" + " L".join("%.1f,%.1f" % P(x, y) for x, y in r) + " Z "
    return d
other = "".join(f'<path d="{path(feats[n])}" fill="#1c1c22" stroke="#3a3a44" stroke-width="1.2"/>' for n in OTHER)
sue = "".join(f'<path d="{path(feats[n])}" fill="{RED}" stroke="{PAPER}" stroke-width="1.6" stroke-linejoin="round"/>' for n in SUE)
# state labels (lon, lat) — small states labeled offshore with leader lines
LBL = {"NY": (-75.6, 42.9, None), "VT": (-72.75, 44.05, None), "ME": (-69.2, 45.3, None), "MA": (-71.9, 42.38, None),
       "NJ": (-74.55, 40.05, None), "CT": (-72.7, 41.0, (-72.7, 41.6)), "RI": (-70.9, 41.05, (-71.5, 41.6)), "DE": (-74.6, 38.65, (-75.45, 38.95))}
lbls = ""
for t, (x, y, lead) in LBL.items():
    px, py = P(x, y)
    if lead:
        lx, ly = P(*lead)
        lbls += f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{px:.1f}" y2="{py-6:.1f}" stroke="{PAPER}" stroke-width="1.2"/>'
    lbls += f'<text x="{px:.1f}" y="{py+6:.1f}" text-anchor="middle" class="sl">{t}</text>'
# lease area marker (approximate) in the New York Bight
lx, ly = P(-73.1, 39.75)
turb = f'''<g transform="translate({lx:.1f},{ly:.1f})">
<circle r="22" fill="none" stroke="{SEA}" stroke-width="2" stroke-dasharray="4 3"/>
<line x1="0" y1="2" x2="0" y2="16" stroke="{PAPER}" stroke-width="2.4"/>
<g stroke="{PAPER}" stroke-width="2.6" stroke-linecap="round"><line x1="0" y1="0" x2="0" y2="-13"/><line x1="0" y1="0" x2="11.3" y2="6.5"/><line x1="0" y1="0" x2="-11.3" y2="6.5"/></g>
<circle r="2.6" fill="{YEL}"/>
<line x1="-46" y1="-46" x2="-62" y2="56" stroke="none"/>
</g>
<text x="{lx+30:.1f}" y="{ly+4:.1f}" class="ll">CANCELED</text><text x="{lx+30:.1f}" y="{ly+22:.1f}" class="ll2">WIND LEASE</text>'''
svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<style>.sl{{font-family:'Archivo Black',sans-serif;font-size:15px;fill:{PAPER};paint-order:stroke;stroke:{INK};stroke-width:3px}}
.ll{{font-family:'Archivo Black',sans-serif;font-size:14px;fill:{SEA};letter-spacing:.08em}}.ll2{{font-family:'Archivo Black',sans-serif;font-size:14px;fill:{SEA};letter-spacing:.08em}}</style>
{other}{sue}{lbls}{turb}</svg>'''

html = wrap(f"""
<div class="footer"><span>Sources: States' complaint, N.Y. v. Interior (E.D.N.Y., filed Dec. 14); NY AG; Reuters. Lease marker approximate</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; ENERGY</span></div>
<div class="h1">8 STATES SUE OVER <span class="y">$1.1B PAYOUT</span> TO DROP NY WIND LEASE</div>
<div class="map">{svg}<div class="key"><span class="sw"></span>STATES SUING</div></div>
<div class="flow">
  <div class="box"><div class="k">FEDERAL JUDGMENT FUND</div><div class="t">U.S. TREASURY</div></div>
  <div class="mid"><div class="amt">$1.1B</div><div class="arr"></div></div>
  <div class="box"><div class="k">RWE UNIT, COMMUNITY OFFSHORE WIND</div><div class="t">GIVES UP NY BIGHT LEASE</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt"><b>States:</b> the deal breaks federal law. <b>Interior:</b> lease cancellations are lawful, voluntary and serve national security.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 26% 58%,#0d3a5c 0%,#0a1a2e 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:124px;font-family:'Anton',sans-serif;font-size:49px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.map{{position:absolute;left:28px;top:196px;width:{W}px;height:{H}px;z-index:5}}
.key{{position:absolute;left:22px;top:6px;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{PAPER};display:flex;align-items:center;gap:8px}}
.sw{{display:inline-block;width:16px;height:16px;background:{RED};border:1.5px solid {PAPER}}}
.flow{{position:absolute;left:510px;right:48px;top:214px;height:236px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:22px 22px;display:flex;align-items:center;gap:12px}}
.box{{flex:1;border:2px solid #34343c;padding:16px 16px 18px;background:#121217;height:150px}}
.k{{font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.1em;color:{MUTE};line-height:1.3}}
.t{{font-family:'Anton',sans-serif;font-size:31px;line-height:1.05;color:{PAPER};margin-top:12px}}
.mid{{flex:0 0 140px;display:flex;flex-direction:column;align-items:center}}
.amt{{font-family:'Anton',sans-serif;font-size:58px;line-height:1;color:{YEL}}}
.arr{{margin-top:8px;width:120px;height:8px;background:{RED};position:relative}}
.arr:after{{content:'';position:absolute;right:-18px;top:-10px;border-top:14px solid transparent;border-bottom:14px solid transparent;border-left:20px solid {RED}}}
.strip{{position:absolute;left:510px;right:48px;top:468px;height:132px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:24px;padding:12px 24px}}
.wt{{font-family:'Anton',sans-serif;font-size:36px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:700;font-size:22px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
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
