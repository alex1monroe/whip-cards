#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): NY AG Letitia James civil probe into what Nvidia's board knew about CEO Jensen Huang's
ties to Alice Huang (no relation), a former Megaspeed executive, and his dealings with Megaspeed.
ABC News, Dec 16 2026 10:34 AM ET (WSJ first reported): https://abcnews.com/US/new-york-attorney-general-investigating-nvidias-jensen-huang/story?id=138972119
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "update-ny-ag-nvidia-probe"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#4fd18b"
TILES = [("NY ATTORNEY GENERAL", "CIVIL PROBE", "What Nvidia&rsquo;s board knew; civil subpoena issued in Nov., sources say", YEL, "&#9878;"),
         ("NVIDIA 10-Q FILING", "STATE PROBES", "Under investigation by &ldquo;multiple state authorities&rdquo;", PAPER, "&#9636;"),
         ("SDNY PROSECUTORS", "MEGASPEED CASE", "Say Megaspeed was involved in diverting Nvidia AI chips to China; Chinese exec charged last week", RED, "&#9888;"),
         ("JUSTICE DEPT.", "NO EVIDENCE", "AG Todd Blanche: &ldquo;absolutely&rdquo; no evidence of a crime by Huang or Nvidia", GRN, "&#10003;")]
grid = ""
for who, what, sub, c, ic in TILES:
    grid += (f'<div class="tile" style="border-left:6px solid {c}"><div class="ic" style="color:{c}">{ic}</div>'
             f'<div class="tw">{who}</div><div class="tv" style="color:{c}">{what}</div><div class="ts">{sub}</div></div>')
html = wrap(f"""
<div class="footer"><span>Sources: ABC News, Dec. 16, 2026 (WSJ first reported); Nvidia 10-Q; SDNY &middot; Who-is-probing grid is an illustration, not a document</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; TECH &amp; AI</span></div>
<div class="h1">NY AG PROBES WHAT <span class="y">NVIDIA&rsquo;S BOARD KNEW</span></div>
<div class="quote">
  <div class="qk">THE QUESTION</div>
  <div class="qt">What did Nvidia&rsquo;s board know about CEO <span class="y">Jensen Huang&rsquo;s</span> ties to a former Megaspeed executive?</div>
  <div class="qa">ALICE HUANG (NO RELATION) &middot; U.S. OFFICIALS SUSPECT SHE IS A CHINESE INTELLIGENCE ASSET. HUANG TOLD CONGRESS HE DID NOT BELIEVE SHE WAS.</div>
</div>
<div class="chart">
  <div class="ct">WHO&rsquo;S LOOKING AT NVIDIA &amp; MEGASPEED</div>
  <div class="grid">{grid}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">A <b>state civil probe</b> tests whether Nvidia&rsquo;s board knew of CEO conflicts tied to <b>alleged chip diversion</b>. DOJ says it has <b>no evidence of a crime</b>. Huang says Nvidia complied with export laws; Nvidia has not commented.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#0f3a2a 0%,#0a1f1a 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:400px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 16px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.08em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:468px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.tile{{position:relative;background:#15151b;height:98px;box-sizing:border-box;padding:7px 10px 6px 14px}}
.ic{{position:absolute;right:10px;top:4px;font-size:28px;line-height:1;opacity:.9}}
.tw{{font-family:'Archivo Black',sans-serif;font-size:11.5px;letter-spacing:.1em;color:{MUTE}}}
.tv{{font-family:'Anton',sans-serif;font-size:25px;line-height:1.05;letter-spacing:.02em;margin-top:1px}}
.ts{{font-family:'Inter',sans-serif;font-weight:700;font-size:13.5px;line-height:1.2;color:{PAPER};margin-top:3px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:19.5px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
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
