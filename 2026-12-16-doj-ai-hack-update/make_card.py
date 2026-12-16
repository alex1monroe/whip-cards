#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): AI hacking wave (NemesIIS, Microsoft IIS/.NET CVE-2026-142748) reaches the Justice Department.
Source: Forbes (Thomas Brewster), Dec 16 2026 11:54 AM ET:
https://www.forbes.com/sites/thomasbrewster/2026/12/16/justice-department-hit-in-massive-ai-powered-cyberattack-wave/
Gambit Security researchers: attack on a federal crisis-comms (emergency alert) system; Forbes source: DOJ's, run by OCIO;
leaked hacker records show access to databases that appeared to hold govt employee phone numbers + text communications.
Server (AWS GovCloud, DOJ-managed) taken offline; Forbes verified offline as of Dec 13. Severity unclear.
DOJ: "continues to assess the impact" ... "taking immediate steps to remediate"; did not answer breach questions.
Grid ~80 = Infrawatch count (81 US govt servers, Dec 9-10). Update to Whip's Dec 14 post. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-doj-ai-hack"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

N = 80
PRIOR = {1, 2, 3, 4, 5}
grid = "".join(f'<i class="{"n" if k == 0 else ("h" if k in PRIOR else "")}"></i>' for k in range(N))
NAMED = ["NASA", "ENERGY DEPT.", "PATENT OFFICE", "OAK RIDGE LAB", "FEDERAL COURTS"]
names = "".join(f'<div class="nm"><b></b><span>{n}</span></div>' for n in NAMED)
FACTS = [("TARGET", "Emergency alert system for DOJ staff"),
         ("ACCESSED", "Databases that appeared to hold staff phone numbers and texts"),
         ("STATUS", "Server offline since at least Dec. 13"),
         ("DOJ", "&ldquo;Continues to assess the impact&rdquo;; no comment on a breach")]
facts = "".join(f'<div class="fr"><div class="fk">{k}</div><div class="fv">{v}</div></div>' for k, v in FACTS)

html = wrap(f"""
<div class="footer"><span>Sources: Forbes (Dec. 16), citing Gambit Security researchers and a source; DOJ statement; Infrawatch; Reuters (Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CYBER &middot; AI</span></div>
<div class="h1">AI HACKING WAVE REACHES THE <span class="r">JUSTICE DEPT.</span></div>
<div class="panel">
  <div class="gwrap">
    <div class="sk">~80 U.S. GOVERNMENT SERVERS HIT <span class="ap">(INFRAWATCH)</span></div>
    <div class="grid">{grid}</div>
    <div class="leg"><span><b class="ln"></b>NEW: JUSTICE DEPT.</span><span><b class="lh"></b>REPORTED DEC. 14</span></div>
    <div class="nl">{names}</div>
  </div>
  <div class="doj">
    <div class="dh"><span class="new">NEW</span>JUSTICE DEPARTMENT</div>
    {facts}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The same Microsoft flaw, patched Dec. 8, now reaches <b>a law enforcement agency&rsquo;s staff alert system.</b> DOJ has not confirmed a breach.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 40%,#5a0a14 0%,#2a0716 42%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .r{{color:{RED}}}
.h1{{position:absolute;left:48px;right:48px;top:112px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:196px;height:272px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE}}}
.ap{{color:#6a675f}}
.gwrap{{flex:0 0 auto;width:520px;border-right:2px solid #2a2a30;padding:14px 24px 0}}
.grid{{display:grid;grid-template-columns:repeat(16,22px);gap:6px;margin-top:10px}}
.grid i{{display:block;width:22px;height:22px;background:#4a4752;border-radius:2px}}
.grid i.h{{background:{YEL}}}
.grid i.n{{background:{RED};box-shadow:0 0 0 3px {PAPER},0 0 14px 4px {RED}}}
.leg{{display:flex;gap:22px;margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{PAPER}}}
.leg span{{display:flex;align-items:center;gap:8px}}
.leg b{{width:14px;height:14px;border-radius:2px;display:inline-block}}
.ln{{background:{RED};box-shadow:0 0 0 2px {PAPER}}} .lh{{background:{YEL}}}
.nl{{display:flex;flex-wrap:wrap;column-gap:16px;row-gap:4px;margin-top:9px}}
.nm{{display:flex;align-items:center;gap:6px}}
.nm b{{width:10px;height:10px;background:{YEL};border-radius:2px}}
.nm span{{font-family:'Anton',sans-serif;font-size:17px;line-height:1.1;color:#d8d3c6;letter-spacing:.02em}}
.doj{{flex:1;padding:14px 26px 0;border-left:5px solid {RED}}}
.dh{{display:flex;align-items:center;gap:12px;font-family:'Anton',sans-serif;font-size:32px;color:{PAPER};letter-spacing:.02em;margin-bottom:8px}}
.new{{background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;padding:5px 9px 4px}}
.fr{{display:flex;align-items:baseline;gap:14px;padding:6px 0;border-top:1px solid #26262c}}
.fk{{flex:0 0 96px;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{YEL}}}
.fv{{font-family:'Inter',sans-serif;font-weight:800;font-size:18.5px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:484px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
