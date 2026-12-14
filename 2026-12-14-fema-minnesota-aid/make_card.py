#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): FEMA halts all disaster aid to Minnesota (Dec 14, 2026).
Sources: The New York Times, Dec 14, 2026 (email from Fred Kaehler, acting FEMA Region 5 administrator,
  reviewed by NYT: all grants and disaster assistance obligated to MN halted "effective immediately"):
  https://www.nytimes.com/2026/12/14/climate/trump-minnesota-disaster-aid-halt.html  (fetch got a 403; facts via
  NYT X post https://x.com/nytimes/status/2132610788624146482 and Quartz https://qz.com/fema-halts-disaster-aid-minnesota-121426)
Russ Vought on X, Dec 12, 2026 7:04 PM ET: https://x.com/russvought/status/2131903022263398818
Star Tribune, Dec 14, 2026: https://www.startribune.com/russ-vought-says-major-actions-involving-minnesota-on-table/601944893
Map: PublicaMundi us-states.geojson (public domain outline). Illustration only. Does not post."""
import sys, json, math, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-fema-minnesota-aid"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# --- map: Minnesota + faint neighbors, simple cos-lat projection into a 420x330 box
geo = json.load(open(OUT / "us-states.geojson"))
want = ["Minnesota", "Wisconsin", "Iowa", "South Dakota", "North Dakota"]
feats = {f["properties"]["name"]: f["geometry"] for f in geo["features"] if f["properties"]["name"] in want}
def rings(g):
    if g["type"] == "Polygon": return g["coordinates"]
    return [r for poly in g["coordinates"] for r in poly]
mn = rings(feats["Minnesota"])
xs = [p[0] for r in mn for p in r]; ys = [p[1] for r in mn for p in r]
k = math.cos(math.radians(46.3))
W, H, PAD = 420, 340, 18
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
s = min((W - 2*PAD) / ((maxx - minx) * k), (H - 2*PAD) / (maxy - miny))
ox = (W - (maxx - minx) * k * s) / 2; oy = (H - (maxy - miny) * s) / 2
def path(g):
    d = ""
    for r in rings(g):
        pts = [((x - minx) * k * s + ox, (maxy - y) * s + oy) for x, y in r]
        d += "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z "
    return d
nb = "".join(f'<path d="{path(feats[n])}" fill="#1a1a20" stroke="#34343c" stroke-width="1.5"/>' for n in want[1:])
svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="c"><rect width="{W}" height="{H}"/></clipPath>
<pattern id="h" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="{RED}"/><rect width="5" height="14" fill="#c41c1a"/></pattern></defs>
<g clip-path="url(#c)">{nb}
<path d="{path(feats["Minnesota"])}" fill="url(#h)" stroke="{PAPER}" stroke-width="3" stroke-linejoin="round"/></g></svg>'''

def node(cls, date, kicker, title):
    return f'<div class="nd {cls}"><div class="dt">{date}</div><div class="k">{kicker}</div><div class="t">{title}</div></div>'

html = wrap(f"""
<div class="footer"><span>Sources: The New York Times (FEMA Region 5 email, Dec. 14); @russvought on X (Dec. 12); Star Tribune</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; DISASTER AID</span></div>
<div class="h1">FEMA HALTS <span class="y">ALL DISASTER AID</span> TO MINNESOTA</div>
<div class="map">{svg}<div class="stamp">AID HALTED</div></div>
<div class="tl-box">
  {node("p", "DEC 12", "OMB DIRECTOR RUSS VOUGHT", "&ldquo;Major actions will be announced in the coming days.&rdquo;")}
  <div class="arrow"></div>
  {node("x", "DEC 14", "FEMA EMAIL, PER NYT", "All grants &amp; disaster aid obligated to MN halted &ldquo;effective immediately&rdquo;")}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Disaster money already promised to Minnesota is frozen. FEMA and OMB gave no immediate comment.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 28% 50%,#5a0f14 0%,#2a0a0e 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.map{{position:absolute;left:40px;top:196px;width:420px;height:340px;z-index:5;-webkit-mask-image:radial-gradient(ellipse 62% 60% at 50% 50%,#000 70%,transparent 100%)}}
.stamp{{position:absolute;left:96px;top:150px;transform:rotate(-12deg);font-family:'Anton',sans-serif;font-size:46px;color:{PAPER};background:{INK};border:4px solid {PAPER};padding:2px 14px 0;letter-spacing:.04em;box-shadow:0 6px 24px rgba(0,0,0,.6)}}
.mlbl{{position:absolute;left:300px;bottom:40px;color:#c8c4ba;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.18em;color:{MUTE}}}
.tl-box{{position:absolute;left:488px;right:48px;top:212px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:20px 24px;display:flex;align-items:flex-start;gap:16px}}
.nd{{flex:1}}
.dt{{font-family:'Anton',sans-serif;font-size:40px;line-height:1;color:{PAPER}}}
.x .dt{{color:{RED}}} .p .dt{{color:{YEL}}}
.k{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{MUTE};margin-top:10px}}
.t{{font-family:'Anton',sans-serif;font-size:29px;line-height:1.08;color:{PAPER};margin-top:10px}}
.x .t{{color:{YEL}}}
.arrow{{width:0;height:0;margin-top:14px;border-top:16px solid transparent;border-bottom:16px solid transparent;border-left:22px solid {RED}}}
.strip{{position:absolute;left:488px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:26px;padding:12px 24px}}
.wt{{font-family:'Anton',sans-serif;font-size:36px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
