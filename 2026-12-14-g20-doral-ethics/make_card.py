#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): G20 at Trump's Doral resort, leaders' dinner at Mar-a-Lago (Dec 14, 2026).
Sources: CNN (Liptak), Dec 14, 2026 (via CTV News): delegation official says Doral rooms US$400-$900 by size;
  White House statement: resort charges "at cost", no profit; Doral closed to other guests:
  https://www.ctvnews.ca/world/article/rooms-for-us400-900-at-trumps-luxury-resort-thats-what-some-world-leaders-are-getting-at-the-g20/
AFP, Dec 12, 2026: WH official statement "Trump Doral is hosting this event at-cost, and will receive no profit from either the
  State Department or a foreign government"; WH did not say how much it would charge: https://www.afp.com/en/white-house-defends-trump-hosting-g20-his-golf-club
Manu Raju (CNN) on X, Dec 14, 2026 7:52 PM ET, Speaker Johnson quote: https://x.com/mkraju/status/2132639958817272182
AP, Dec 14, 2026 (leaders drove to Palm Beach property for dinner): https://apnews.com/article/president-donald-trump-g20-democrats-congress-c8c425776213ff2c2cdde0eba92aeed1
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-g20-doral-ethics"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# simple property icons (illustrative)
DORAL = f'''<svg width="150" height="120" viewBox="0 0 150 120"><rect x="10" y="44" width="96" height="66" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/>
<rect x="30" y="24" width="56" height="20" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/>
{"".join(f'<rect x="{22+c*22}" y="{56+r*18}" width="12" height="10" fill="{YEL}"/>' for r in range(3) for c in range(4))}
<line x1="128" y1="110" x2="128" y2="20" stroke="{PAPER}" stroke-width="4"/><path d="M130 20 L148 29 L130 38 Z" fill="{RED}"/>
<ellipse cx="128" cy="111" rx="14" ry="4" fill="#2ee07a"/></svg>'''
MAL = f'''<svg width="150" height="120" viewBox="0 0 150 120"><rect x="14" y="56" width="104" height="54" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/>
<rect x="50" y="18" width="32" height="38" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/><path d="M46 18 L66 4 L86 18 Z" fill="{YEL}"/>
{"".join(f'<path d="M{26+c*20} 110 v-22 a6 6 0 0 1 12 0 v22 Z" fill="{YEL}"/>' for c in range(5))}
<line x1="136" y1="110" x2="134" y2="44" stroke="{PAPER}" stroke-width="4"/>
<path d="M134 44 q-16 -4 -22 8 M134 44 q16 -4 22 8 M134 44 q-8 -14 -20 -12 M134 44 q8 -14 20 -12" stroke="#2ee07a" stroke-width="4" fill="none"/></svg>'''

html = wrap(f"""
<div class="footer"><span>Sources: CNN (delegation official; White House statement), Dec. 14; AFP; @mkraju on X (Dec. 14); AP</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; ETHICS</span></div>
<div class="h1">G20 AT <span class="y">TRUMP&rsquo;S RESORTS</span></div>
<div class="props">
  <div class="pr">{DORAL}<div class="pn">DORAL</div><div class="ps">SUMMIT &middot; ROOMS UP TO <span class="y">$900</span>/NIGHT</div><div class="pk">PER DELEGATION OFFICIAL (CNN)</div></div>
  <div class="arw"><div class="al"></div><div class="ah"></div></div>
  <div class="pr">{MAL}<div class="pn">MAR-A-LAGO</div><div class="ps">LEADERS&rsquo; DINNER</div><div class="pk">MON. NIGHT</div></div>
</div>
<div class="said">
  <div class="sh">WHAT&rsquo;S BEEN SAID</div>
  <div class="q"><div class="qk">WHITE HOUSE</div><div class="qt">&ldquo;At-cost&rdquo; &hellip; &ldquo;no profit&rdquo;</div></div>
  <div class="q"><div class="qk">SPEAKER JOHNSON</div><div class="qt">&ldquo;I don&rsquo;t know anything about it.&rdquo;</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Delegations choose where to stay. The White House hasn&rsquo;t said what Doral charges.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 45%,#3a1466 0%,#1c0a33 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:74px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.props{{position:absolute;left:48px;top:236px;width:560px;height:240px;z-index:5;display:flex;align-items:flex-start;justify-content:space-between}}
.pr{{width:250px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.pn{{font-family:'Anton',sans-serif;font-size:40px;line-height:1;color:{PAPER};margin-top:8px;letter-spacing:.02em}}
.ps{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.06em;color:{PAPER};margin-top:8px}}
.pk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE};margin-top:6px}}
.arw{{flex:1;display:flex;align-items:center;margin-top:54px}}
.al{{flex:1;height:6px;background:{RED}}}
.ah{{width:0;height:0;border-top:16px solid transparent;border-bottom:16px solid transparent;border-left:24px solid {RED}}}
.said{{position:absolute;left:636px;right:48px;top:236px;height:240px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:18px 24px}}
.sh{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.16em;color:{YEL}}}
.q{{margin-top:20px}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE}}}
.qt{{font-family:'Anton',sans-serif;font-size:32px;line-height:1.05;color:{PAPER};margin-top:4px}}
.strip{{position:absolute;left:48px;right:48px;top:500px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:30px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:36px;line-height:.95;color:{YEL};flex:0 0 auto}}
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
