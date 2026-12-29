"""py -3.10 tests/home.py  → home page: kolam can always be finished, search, class switch, links, both sizes, light and dark"""
import sys, pathlib; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / 'tools')); from build import serve, fonts
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8'); bad = []; S = ROOT / 'tests/shots'; S.mkdir(exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for w, h, sc in ((1280, 900, 'light'), (390, 844, 'dark')):
        c = b.new_context(viewport={'width': w, 'height': h}, color_scheme=sc, reduced_motion='reduce'); p = c.new_page(); fonts(p); er = []; p.on('pageerror', lambda e: er.append(str(e))); p.goto(serve())
        for k in range(12):  # greedy: keep any tap that lowers the number of lines
            n = p.evaluate('''()=>{let n=KOL.n,go=1;while(n>1&&go){go=0;for(const k of [...document.querySelectorAll('.lk0')].map(x=>x.dataset.k)){const t=()=>document.querySelector('[data-k="'+k+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));t();if(KOL.n<n){n=KOL.n;go=1;if(n===1)break}else t()}}return n}''')
            if n != 1: bad.append(f'{w}: kolam {k} stuck at {n} lines')
            if 'One single line' not in p.locator('#ksay').inner_text(): bad.append('no praise for one line')
            p.locator('#knew').click()
        for k in range(p.locator('#pick button').count()):
            p.locator('#pick button').nth(k).click(); t = p.locator('#cls').inner_text()
            if 'undefined' in t or 'NaN' in t: bad.append('broken text in class list')
            o = p.evaluate('document.documentElement.scrollWidth-innerWidth'); bad += [f'{w}: class {k} is {o}px too wide'] if o > 0 else []
            for u in p.evaluate("[...document.querySelectorAll('a.cc')].map(a=>a.getAttribute('href'))"):
                if not (ROOT / u).is_file(): bad.append('dead link ' + u)
            p.screenshot(path=str(S / f'home_{w}_{k}.png'), full_page=True)
        for q in ('square', 'cube root', 'zzzz'): p.locator('#q').fill(q); r = p.locator('#res').inner_text(); bad += [f'search {q}: {r[:60]}'] if (q == 'zzzz') != ('Nothing found' in r) else []
        bad += er; c.close()
    b.close()
print('home OK' if not bad else '\n'.join(bad)); sys.exit(bool(bad))
