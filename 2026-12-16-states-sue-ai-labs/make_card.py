#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): 4 state AGs (RI, NM, KY, NH) sue frontier AI companies in federal court, seek halt to new-model training (Dec 16, 2026).
Sources: Axios (Madison Mills), Dec 16, 2026: https://www.axios.com/2026/12/16/state-lawsuit-openai-anthropic-ai
NYT (Cecilia Kang), Dec 16, 2026: https://www.nytimes.com/2026/12/16/technology/ai-lawsuit-states-new-mexico.html
AG press releases / complaint not yet posted on riag.ri.gov or nmdoj.gov as of ~7:50 AM ET.
Map: PublicaMundi us-states.geojson (public domain). Party: Neronha (D-RI), Torrez (D-NM), Coleman (R-KY), Formella (R-NH).
Illustration only. Does not post."""
import sys, json, math, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-states-sue-ai-labs"
RED, YEL, INK, PAPER, MUTE, BLUE, GOP = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#2f7dff", "#e8322f"

geo = json.load(open(OUT / "us-states.geojson"))
feats = {f["properties"]["name"]: f["geometry"] for f in geo["features"]}
SUE = {"Rhode Island": ("RI", "D"), "New Mexico": ("NM", "D"), "Kentucky": ("KY", "R"), "New Hampshire": ("NH", "R")}
SKIP = {"Alaska", "Hawaii", "Puerto Rico"}
def rings(g):
    return g["coordinates"] if g["type"] == "Polygon" else [r for p in g["coordinates"] for r in p]
minx, maxx, miny, maxy = -124.8, -66.9, 24.5, 49.4
k = math.cos(math.radians(38))
W, H = 560, 278
s = min((W - 70) / ((maxx - minx) * k), H / (maxy - miny))
ox = 10; oy = (H - (maxy - miny) * s) / 2
def P(x, y): return ((x - minx) * k * s + ox, (maxy - y) * s + oy)
def path(g):
    return "".join("M" + " L".join("%.1f,%.1f" % P(x, y) for x, y in r) + " Z " for r in rings(g))
base = "".join(f'<path d="{path(g)}" fill="#1a1a22" stroke="#3a3a46" stroke-width="0.9"/>' for n, g in feats.items() if n not in SKIP and n not in SUE)
sue = "".join(f'<path d="{path(feats[n])}" fill="{YEL}" stroke="{PAPER}" stroke-width="1.4" stroke-linejoin="round"/>' for n in SUE)
# labels: (anchor lon/lat, label lon/lat offset)
LBL = {"NM": ((-106.1, 34.4), (-112.5, 30.2)), "KY": ((-85.3, 37.6), (-82.2, 34.3)),
       "NH": ((-71.6, 43.6), (-69.6, 46.6)), "RI": ((-71.5, 41.65), (-68.6, 39.6))}
party = {v[0]: v[1] for v in SUE.values()}
lbls = ""
for t, (a, lead) in LBL.items():
    ax, ay = P(*a)
    if lead:
        lx, ly = P(*lead)
        lbls += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{PAPER}" stroke-width="1.4"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.5" fill="{PAPER}"/>'
        cx, cy = (lx - 62, ly) if lx < ax - 20 else (lx + 4, ly)
    else:
        cx, cy = ax - 18, ay
    c = BLUE if party[t] == "D" else GOP
    lbls += (f'<g transform="translate({cx:.1f},{cy:.1f})"><rect x="0" y="-13" width="58" height="26" rx="3" fill="{INK}" stroke="{PAPER}" stroke-width="1.2"/>'
             f'<text x="8" y="6" class="sl">{t}</text><circle cx="44" cy="0" r="9" fill="{c}"/><text x="44" y="4.5" text-anchor="middle" class="pt">{party[t]}</text></g>')
svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<style>.sl{{font-family:'Archivo Black',sans-serif;font-size:15px;fill:{PAPER}}}.pt{{font-family:'Archivo Black',sans-serif;font-size:12px;fill:#fff}}</style>
{base}{sue}{lbls}</svg>'''

def ic(inner): return f'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="{YEL}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
ICONS = {
 "pause": ic('<rect x="9" y="7" width="7" height="26" fill="#ffcc00" stroke="none"/><rect x="24" y="7" width="7" height="26" fill="#ffcc00" stroke="none"/>'),
 "eye": ic('<path d="M3 20 Q20 4 37 20 Q20 36 3 20 Z"/><circle cx="20" cy="20" r="5" fill="#ffcc00"/>'),
 "alert": ic('<path d="M20 5 L36 34 L4 34 Z"/><line x1="20" y1="15" x2="20" y2="24"/><circle cx="20" cy="29" r="1.2" fill="#ffcc00"/>'),
 "voice": ic('<path d="M6 15 L14 15 L24 7 L24 33 L14 25 L6 25 Z"/><path d="M29 14 Q33 20 29 26"/>'),
 "loop": ic('<path d="M30 12 A12 12 0 1 0 32 22"/><path d="M30 4 L30 12 L22 12"/><line x1="6" y1="34" x2="34" y2="6" stroke="#ff2d2a"/>'),
 "chip": ic('<rect x="10" y="10" width="20" height="20" rx="2"/><line x1="15" y1="4" x2="15" y2="10"/><line x1="25" y1="4" x2="25" y2="10"/><line x1="15" y1="30" x2="15" y2="36"/><line x1="25" y1="30" x2="25" y2="36"/><line x1="4" y1="15" x2="10" y2="15"/><line x1="4" y1="25" x2="10" y2="25"/><line x1="30" y1="15" x2="36" y2="15"/><line x1="30" y1="25" x2="36" y2="25"/>'),
}
ASKS = [("pause", "PAUSE NEW-MODEL TRAINING", "until proven safe"),
        ("eye", "COURT-APPOINTED MONITORS", "safety oversight"),
        ("alert", "MANDATORY INCIDENT REPORTS", "disclose safety incidents"),
        ("voice", "NO WHISTLEBLOWER GAG DEALS", "bar blocking NDAs"),
        ("loop", "NO AUTONOMOUS SELF-IMPROVEMENT", "AI can't improve itself"),
        ("chip", "10%+ OF COMPUTE TO SAFETY", "research minimum")]
grid = "".join(f'<div class="ask">{ICONS[i]}<div><div class="at">{t}</div><div class="as">{d}</div></div></div>' for i, t, d in ASKS)

html = wrap(f"""
<div class="footer"><span>Sources: Axios; New York Times, Dec. 16, 2026. Suit filed in U.S. District Court, District of Rhode Island</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH / AI</span></div>
<div class="h1">4 STATES SUE TO <span class="y">HALT NEW FRONTIER AI</span></div>
<div class="map"><div class="sh">THE AGs SUING &middot; <span class="d">D</span> 2 &nbsp;<span class="r">R</span> 2</div>{svg}
<div class="def">NAMED: OPENAI &middot; ANTHROPIC &middot; GOOGLE &middot; META &middot; SPACEX &middot; DEEPSEEK &middot; ALIBABA + MORE</div></div>
<div class="side"><div class="sh">WHAT THEY&rsquo;RE ASKING THE COURT</div><div class="grid">{grid}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Targets frontier models still in development, not everyday chatbots. <b>No money sought.</b> Companies hadn&rsquo;t commented as of Wednesday morning.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 28% 50%,#3a0f4d 0%,#1d0a2e 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:68px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.sh{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.16em;color:{YEL}}}
.sh .d,.sh .r{{display:inline-block;width:20px;height:20px;border-radius:50%;color:#fff;text-align:center;line-height:20px;font-size:11px;letter-spacing:0}}
.sh .d{{background:{BLUE}}} .sh .r{{background:{GOP}}}
.map{{position:absolute;left:48px;top:206px;width:{W}px;z-index:5}}
.map svg{{display:block;margin-top:4px}}
.def{{margin-top:2px !important;font-family:'Archivo Black',sans-serif;font-size:10.5px;letter-spacing:.05em;white-space:nowrap;color:{MUTE}}}
.side{{position:absolute;left:640px;right:48px;top:212px;height:300px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:16px 18px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px 14px;margin-top:16px}}
.ask{{display:flex;align-items:center;gap:14px;border-left:3px solid {RED};padding:2px 0 2px 10px}}
.ask svg{{flex:0 0 34px;width:34px;height:34px}}
.at{{font-family:'Anton',sans-serif;font-size:21px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.as{{font-family:'Inter',sans-serif;font-weight:600;font-size:12px;color:{MUTE};margin-top:1px}}
.strip{{position:absolute;left:48px;right:48px;top:528px;height:100px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:30px;padding:10px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:34px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
