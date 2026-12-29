"""py -3.10 tests/shot.py <page#hash> <out-prefix> [selector] [--dark] [--full] — screenshots at 1280 and 390 px"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'tools')); from build import serve, fonts
from playwright.sync_api import sync_playwright
a = [x for x in sys.argv[1:] if not x.startswith('--')]; base = serve()
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for w, h in ((1280, 900), (390, 844)):
        c = b.new_context(viewport={'width': w, 'height': h}, color_scheme='dark' if '--dark' in sys.argv else 'light', device_scale_factor=1); p = c.new_page(); fonts(p); er = []
        p.on('pageerror', lambda e: er.append(str(e))); p.goto(base + a[0]); p.wait_for_timeout(3200 if a[0].startswith("index") else 700)
        if len(a) > 2: p.locator(a[2]).first.screenshot(path=f'{a[1]}_{w}.png')
        else: p.screenshot(path=f'{a[1]}_{w}.png', full_page='--full' in sys.argv)
        print(w, 'overflow', p.evaluate('document.documentElement.scrollWidth-innerWidth'), er)
    b.close()
