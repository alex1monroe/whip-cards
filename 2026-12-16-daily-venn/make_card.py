#!/usr/bin/env python3
"""Daily three-circle card, Dec 16, 2026. Thread: who sets the rules for AI."""
import shutil, sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap, render, HERE
R = 158
A = (700, 262); B = (880, 262); C = (790, 418)
svg = f"""
<svg class="venn" width="1200" height="675" viewBox="0 0 1200 675">
 <circle cx="{A[0]}" cy="{A[1]}" r="{R}" fill="#ff2d2a" fill-opacity=".20" stroke="#ff2d2a" stroke-width="4"/>
 <circle cx="{B[0]}" cy="{B[1]}" r="{R}" fill="#ffcc00" fill-opacity=".16" stroke="#ffcc00" stroke-width="4"/>
 <circle cx="{C[0]}" cy="{C[1]}" r="{R}" fill="#4aa8ff" fill-opacity=".18" stroke="#4aa8ff" stroke-width="4"/>
</svg>"""
html = wrap(svg + """
<div class="tag"><span class="dot"></span>TODAY IN THREE STORIES</div>
<div class="left">
  <div class="h1">WHO SETS THE<br><span class="y">RULES FOR AI.</span></div>
  <div class="it"><div class="n r">01</div><div><b>Google's $1B FTC settlement</b><br>Google will pay $1 billion, the largest COPPA penalty ever, to settle FTC charges it turned Gemini on by default for children without parental consent.</div></div>
  <div class="it"><div class="n y">02</div><div><b>Four states sue AI labs</b><br>Two Republican and two Democratic attorneys general sued OpenAI, Anthropic, Google, Meta and others in federal court to halt new frontier model training until it is proven safe.</div></div>
  <div class="it"><div class="n bl">03</div><div><b>House Dems' AI Bill of Rights</b><br>Hakeem Jeffries' AI commission released 10 rights, including AI that can be shut off and a ban on AI companions for minors. A House vote is set for early next Congress.</div></div>
</div>
<div class="lab la" style="left:628px;top:196px"><span class="r">GOOGLE<br>PAYS FTC<br>$1 BILLION</span></div>
<div class="lab la" style="left:952px;top:196px"><span class="y">FOUR STATES<br>SUE AI<br>LABS</span></div>
<div class="lab la" style="left:790px;top:512px"><span class="bl">HOUSE DEMS'<br>AI BILL<br>OF RIGHTS</span></div>
<div class="lab ov" style="left:790px;top:212px">BOTH CITE<br>FEDERAL CHILD<br>PRIVACY LAW</div>
<div class="lab ov" style="left:706px;top:372px">BOTH TARGET<br>AI USE BY<br>CHILDREN</div>
<div class="lab ov" style="left:874px;top:372px">BOTH SEEK<br>SAFETY CHECKS<br>ON NEW MODELS</div>
<div class="lab ctr" style="left:790px;top:312px">WHO SETS THE<br>RULES FOR AI</div>
<div class="footer"><span>Dec. 16, 2026. Sources: Google settlement: FTC press release and proposed order &middot; State lawsuit: Axios, The New York Times &middot; AI Bill of Rights: Office of Hakeem Jeffries, House Democratic framework &middot; Overlaps: child privacy law (COPPA): FTC, The New York Times; AI use by children: FTC, House Democratic framework; safety checks on new models: Axios, The New York Times, House Democratic framework</span></div>
""", """
body{background:radial-gradient(ellipse at 66% 50%,#1c1220 0%,#100c12 45%,#09090b 80%)}
.venn{position:absolute;left:0;top:0;z-index:2}
.tag{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:#ff2d2a;color:#f4f0e6;font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.16em;padding:7px 14px 6px;z-index:5}
.dot{width:10px;height:10px;border-radius:50%;background:#ffcc00;display:inline-block}
.left{position:absolute;left:48px;top:128px;width:450px;z-index:5}
.h1{font-family:'Anton',sans-serif;font-size:46px;line-height:.98;color:#f4f0e6;margin-bottom:22px}
.y{color:#ffcc00}.r{color:#ff4a47}.bl{color:#6cb8ff}
.it{display:flex;gap:12px;margin-bottom:14px;font-family:'Inter',sans-serif;font-size:14.5px;line-height:1.3;color:#c8c4ba;width:420px}
.it b{font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:22px;color:#f4f0e6;letter-spacing:.01em}
.n{font-family:'Anton',sans-serif;font-size:30px;line-height:1}
.lab{position:absolute;transform:translate(-50%,-50%);text-align:center;z-index:6}
.la{font-family:'Barlow Condensed',sans-serif;font-weight:900;font-size:22px;line-height:1.0;letter-spacing:.02em}
.ov{font-family:'Barlow Condensed',sans-serif;font-size:14px;font-weight:800;letter-spacing:.04em;color:#ffffff;line-height:1.05}
.ctr{font-family:'Anton',sans-serif;font-size:15px;line-height:1.05;color:#f4f0e6;background:rgba(9,9,11,.8);padding:6px 9px;border:1px solid #3a3a40}
.footer span{line-height:1.35}.footer{font-size:12px}
""")
out_html = HERE/"cards"/"html"/"daily-venn-2026-12-16.html"; out_html.parent.mkdir(parents=True, exist_ok=True)
out_html.write_text(html)
png = HERE/"cards"/"daily-venn-2026-12-16.png"
r = subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=1200,675",f"--screenshot={png}","file://"+str(out_html)],capture_output=True,text=True)
print("chrome rc", r.returncode)
repo = Path("/workspace/whip-cards/2026-12-16-daily-venn")
for dest in [Path("/home/box/whip/daily-venn/2026-12-16/card.png"), repo/"card.png"]:
    dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy(png, dest); print("copied", dest)
src = Path("/home/box/whip/daily-venn/2026-12-16")
for name in ("make_card.py", "post.txt", "alt.txt"):
    f = src / name
    if f.exists():
        shutil.copy(f, repo / name)
