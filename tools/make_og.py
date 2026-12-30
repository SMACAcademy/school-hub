"""Draws assets/og.png (link preview, 1200 x 630) and assets/icon-512.png.   py -3.10 tools/make_og.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from build import fonts, ROOT
from playwright.sync_api import sync_playwright
H = '''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Mukta:wght@400;500;600;700&display=swap">
<style>*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#1c1a4a;color:#fff;font-family:Mukta;display:grid;grid-template-columns:610px 1fr;align-items:center;padding-left:72px;overflow:hidden}
h1{font:800 98px/1 "Baloo 2"}p{font-size:36px;line-height:1.3;color:#d3d0f5;margin:26px 0 34px}b{display:inline-block;background:#ffb21a;color:#1c1a4a;font:700 30px "Baloo 2";border-radius:14px;padding:10px 24px}small{display:block;font-size:25px;color:#a9a5e0;margin-top:30px}</style>
<div><h1>Maths you can play with</h1><p>Class 7 and Class 8, with every NCERT chapter. Class 9 is coming next.</p><b>School Hub</b><small>Free · No sign-in · smacacademy.github.io/school-hub</small></div><div id="k"></div>'''
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(viewport={'width': 1200, 'height': 630}); fonts(p); p.goto('http://hub.test/404.html'); p.set_content(H); p.add_script_tag(path=str(ROOT / 'assets/core.js'))
    p.evaluate('''()=>{const C=['#ffb21a','#ff5c93','#35d58d','#5cb0ff','#b08cff','#ff8a5c'];let s=40,g,k;do{g=H.kolamGrid(7,++s,.74);k=H.kolamPaths(g,540,.75)}while(k.paths.length<3||k.paths.length>6);document.getElementById('k').innerHTML='<svg width="540" height="540" viewBox="0 0 540 540">'+k.paths.map((q,i)=>`<path d="${q.d}" fill="none" stroke="${C[i%6]}" stroke-width="6" stroke-linecap="round"/>`).join('')+k.dots.map(d=>`<circle cx="${d[0]}" cy="${d[1]}" r="6" fill="#fff"/>`).join('')+'</svg>'}''')
    p.evaluate('document.fonts.ready'); p.wait_for_timeout(300); p.screenshot(path=str(ROOT / 'assets/og.png'))
    p.set_viewport_size({'width': 512, 'height': 512}); p.set_content('<style>*{margin:0}body{background:#1c1a4a}svg{width:512px;height:512px;display:block}</style>' + (ROOT / 'assets/icon.svg').read_text(encoding='utf-8')); p.screenshot(path=str(ROOT / 'assets/icon-512.png')); b.close()
