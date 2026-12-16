#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Google to pay record $1B civil penalty in FTC COPPA case over Gemini; schools/parents get Search Web Mode.
Primary: FTC press release Dec 16 2026 + proposed stipulated order (N.D. Cal.), vote 2-0.
https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law
Google blog (Chris Phillips) Dec 16 2026. Order: Google neither admits nor denies. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-google-ftc-child-privacy"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

ICONS = {
 "search": '<svg viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5"/><path d="M15 15l6 6"/></svg>',
 "toggle": '<svg viewBox="0 0 24 24"><rect x="2" y="7" width="20" height="10" rx="5"/><circle cx="7" cy="12" r="3" fill="currentColor"/></svg>',
 "trash": '<svg viewBox="0 0 24 24"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>',
 "shield": '<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
 "tag": '<svg viewBox="0 0 24 24"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5" fill="currentColor"/></svg>',
 "chat": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M4 5l16 11"/></svg>',
}
TILES = [("search","SEARCH WITHOUT AI CHAT","Schools and parents can pick &ldquo;Web Mode&rdquo; for kids under 13"),
         ("toggle","GEMINI ON / OFF","Parents get a control to turn Gemini on or off"),
         ("trash","DELETE KIDS&rsquo; DATA","Gemini data from children erased unless parents consent"),
         ("tag","NO PENALTY FOR OPTING OUT","No higher prices or retaliation against schools or parents"),
         ("chat","NO CHATBOT REQUIRED","Kids can&rsquo;t be made to use a Gemini chatbot to search"),
         ("shield","COPPA PROGRAM","Compliance program for Google&rsquo;s AI chat services")]
tiles = "".join(f'<div class="t"><div class="ic">{ICONS[i]}</div><div><div class="tk">{k}</div><div class="tv">{v}</div></div></div>' for i,k,v in TILES)

html = wrap(f"""
<div class="footer"><span>Sources: FTC press release and proposed stipulated order (Dec. 16); Google blog (Dec. 16); AP; NYT</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH &middot; AI &middot; KIDS&rsquo; PRIVACY</span></div>
<div class="h1">GOOGLE TO PAY <span class="y">$1 BILLION</span> OVER GEMINI AND KIDS</div>
<div class="panel">
  <div class="pen">
    <div class="sk">FTC CIVIL PENALTY</div>
    <div class="big">$1B</div>
    <div class="rec"><span class="rb">RECORD</span>Largest ever under the children&rsquo;s privacy rule (COPPA)</div>
    <div class="al"><b>FTC ALLEGES</b> Gemini turned on by default for kids under 13, no parental consent</div>
    <div class="st"><span>FTC VOTE 2&ndash;0</span><span>GOOGLE NEITHER ADMITS NOR DENIES</span></div>
  </div>
  <div class="chg">
    <div class="dh">WHAT CHANGES</div>
    <div class="tg">{tiles}</div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Schools and parents can give kids <b>Google Search with no AI Overviews, AI Mode or Lens.</b> Rollout in the coming months, Google says. A federal judge must sign off.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 38%,#0f3a6e 0%,#0b1b3d 42%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:112px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:196px;height:272px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE}}}
.pen{{flex:0 0 auto;width:400px;border-right:5px solid {YEL};padding:14px 24px 0}}
.big{{font-family:'Anton',sans-serif;font-size:84px;line-height:.95;color:{YEL};margin-top:2px}}
.rec{{display:flex;align-items:center;gap:10px;font-family:'Inter',sans-serif;font-weight:800;font-size:15px;line-height:1.15;color:{PAPER};margin-top:4px}}
.rb{{flex:0 0 auto;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.14em;padding:4px 7px 3px}}
.al{{font-family:'Inter',sans-serif;font-weight:700;font-size:14.5px;line-height:1.22;color:#d8d3c6;margin-top:10px}}
.al b{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{YEL};margin-right:6px}}
.st{{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}}
.st span{{font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.08em;color:{PAPER};border:1.5px solid #4a4752;padding:3px 6px 2px}}
.chg{{flex:1;padding:14px 24px 0}}
.dh{{font-family:'Anton',sans-serif;font-size:30px;color:{PAPER};letter-spacing:.02em;margin-bottom:8px}}
.tg{{display:grid;grid-template-columns:1fr 1fr;column-gap:18px;row-gap:9px}}
.t{{display:flex;gap:11px;align-items:flex-start;border-top:1px solid #26262c;padding-top:7px}}
.ic{{flex:0 0 38px;height:38px;border-radius:6px;background:#12305a;color:{YEL};display:flex;align-items:center;justify-content:center}}
.ic svg{{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}}
.tk{{font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.08em;color:{YEL}}}
.tv{{font-family:'Inter',sans-serif;font-weight:800;font-size:14.5px;line-height:1.18;color:{PAPER};margin-top:2px}}
.strip{{position:absolute;left:48px;right:48px;top:484px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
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
