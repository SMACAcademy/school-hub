"""The gate for a chapter:  py -3.10 tests/check.py c8-01 [c8-02 …] [--fast]
1 data + 120 generated questions per skill and level (node)  2 answers recomputed by tests/verify/<id>.py
3 the real page at 1280 and 390 px: every idea, toy, skill, game, quiz, book answer, cheat sheet.  Screenshots → tests/shots/<id>/"""
import importlib.util, json, pathlib, random, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8'); ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / 'tools'))
from build import serve, info, page, fonts
from playwright.sync_api import sync_playwright

TEXTS = '''(root)=>{const out=[];const S=[...root.querySelectorAll('svg.stage')];for(const s of S){const B=s.getBoundingClientRect();if(!B.width)continue;const k=B.width/s.viewBox.baseVal.width;const T=[...s.querySelectorAll('text')].filter(t=>t.textContent.trim()&&+getComputedStyle(t).opacity>.3);const R=T.map(t=>t.getBoundingClientRect());
for(let i=0;i<T.length;i++){const f=parseFloat(T[i].getAttribute('font-size'))*k;if(f<10.4)out.push('tiny text '+f.toFixed(1)+'px: "'+T[i].textContent+'"');const r=R[i];if(r.left<B.left-3||r.right>B.right+3||r.top<B.top-4||r.bottom>B.bottom+4)out.push('text leaves the picture: "'+T[i].textContent+'"');
for(let j=i+1;j<T.length;j++){const q=R[j],w=Math.min(r.right,q.right)-Math.max(r.left,q.left),h=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(w>4*k&&h>.45*Math.min(r.height,q.height))out.push('labels overlap: "'+T[i].textContent+'" and "'+T[j].textContent+'"')}}
if(/NaN|undefined|Infinity/.test(s.outerHTML))out.push('NaN/undefined in the drawing')}const x=root.innerText;if(/NaN|undefined|Infinity|\\[object/.test(x))out.push('NaN/undefined in the text');return [...new Set(out)]}'''

def answers(cid, items):
    f = ROOT / f'tests/verify/{cid}.py'; bad = []
    if not f.exists(): return ['tests/verify/%s.py is missing' % cid]
    sp = importlib.util.spec_from_file_location('v', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    norm = lambda s: re.sub(r'[\s,₹]', '', str(s)).replace('−', '-').lower()
    for it in items:
        try: v = m.solve(it['k'], it['p'])
        except Exception as e: bad.append(f"verify {it['k']} {it['p']}: {type(e).__name__} {e}"); continue
        a = it['a']; ok = False
        if v is None: bad.append(f"verify: kind {it['k']} not solved"); continue
        if it['ty'] == 'n': ok = abs(float(v) - a) <= max(1e-6, abs(a) * 1e-6) if not isinstance(v, str) else False
        elif it['ty'] == 'o': ok = norm(v) == norm(a) or v is True
        elif it['ty'] == 'x':
            ok = True
            for z in range(5):
                env = {c: random.uniform(1, 5) for c in set(re.findall('[a-z]', a))}; e = re.sub(r'(?<=[\da-z)])\s*(?=[a-z(])', '*', a.replace('^', '**'))
                try: ok = ok and abs(eval(e, {}, env) - v(**env)) < 1e-6
                except Exception as ex: ok = False; bad.append(f'verify expr {a}: {ex}'); break
        elif it['ty'] in 'lr': ok = [round(float(x), 9) for x in (sorted(v) if it['ty'] == 'l' else v)] == [round(float(x), 9) for x in (sorted(a) if it['ty'] == 'l' else a)]
        else: ok = norm(v) in [norm(x) for x in a]
        if not ok: bad.append(f"WRONG ANSWER? {it['s']} L{it['l']} [{it['k']}] {it['q'][:110]} → page says {a}, verify says {v if not callable(v) else 'something else'}")
    return bad

HOW = '''async (toy,how)=>{const up=()=>toy.dispatchEvent(new Event('pointerdown'));up();const f=(q,t)=>[...toy.querySelectorAll(q)].find(x=>(x.querySelector('span')||x).textContent.trim().startsWith(t))||[...toy.querySelectorAll(q)].find(x=>x.textContent.trim().startsWith(t));for(const [a,b,c,d] of how){
if(a==='press'){const x=f('button',b);if(!x)return'no button "'+b+'"';x.click()}else if(a==='tap'){const x=toy.querySelector('[data-k="'+b+'"]');if(!x)return'nothing to tap with id '+b;x.dispatchEvent(new MouseEvent('click',{bubbles:true}))}else if(a==='film'){const x=toy.querySelector('.film input');x.value=b*1000;x.dispatchEvent(new Event('input',{bubbles:true}))}else if(a==='wait')await new Promise(r=>setTimeout(r,b));
else if(a==='drag'){const s=[...toy.querySelectorAll('svg.stage')].find(s=>s.S&&s.S.hs[b]);if(!s)return'no handle '+b;s.S.hs[b].on(c,d);if(s.S.hs[b].end)s.S.hs[b].end()}else if(a==='set'){const x=f('.sl,.st',b);if(!x)return'no slider or stepper "'+b+'"';const i=x.querySelector('input');if(i){i.value=c;i.dispatchEvent(new Event('input',{bubbles:true}))}else{const n=()=>parseFloat(x.querySelector('output').textContent.replace(/[−]/g,'-').replace(/[^\\d.-]/g,'')),B=x.querySelectorAll('button');let k=0;while(n()!==c&&k++<400)B[n()<c?1:0].click()}}else return'unknown step '+a}return ''}'''

def browser(cid, url, fast, sizes, part):
    bad = []; shots = ROOT / 'tests/shots' / cid; shots.mkdir(parents=True, exist_ok=True); base = serve(); done_goals = {}; rnd = random.Random(5)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for w, h in sizes:
            c = b.new_context(viewport={'width': w, 'height': h}); p = c.new_page(); er = []; p.set_default_timeout(6000)
            fonts(p); p.on('pageerror', lambda e: er.append('page error: ' + str(e)[:200])); p.on('console', lambda m: er.append('console: ' + m.text[:160]) if m.type == 'error' and 'font' not in m.text.lower() and 'ERR_' not in m.text else None)
            def note(where):
                o = p.evaluate('document.documentElement.scrollWidth-innerWidth')
                if o > 0: bad.append(f'{w}px {where}: page is {o}px too wide: ' + str(p.evaluate('''()=>[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&!e.closest('.tb,.rail,.tabs')).slice(-1).map(e=>e.tagName+'.'+e.className+' "'+(e.textContent||'').slice(0,40)+'"')''')))
                bad.extend(f'{w}px {where}: {e}' for e in er); er.clear()
            p.goto(base + url); p.wait_for_selector('body[data-ready]'); ids = p.evaluate(f"H.chapters['{cid}'].learn.map(x=>x.id)")
            for i in ids if part == 'learn' else []:
                p.evaluate(f"H.go('learn','{i}')"); p.wait_for_timeout(120); n = p.locator('.toy').count()
                for t in range(n):
                    toy = p.locator('.toy').nth(t); bad.extend(f'{w}px {i} toy: {m}' for m in toy.evaluate(TEXTS)); p.locator('.toyw').nth(t).screenshot(path=str(shots / f'{i}{t or ""}_{w}.png'))
                    if w == 1280 or not fast:  # play with everything
                        toy.evaluate("t=>t.dispatchEvent(new Event('pointerdown'))"); seen = set()
                        for k in range(10 if fast else 26):
                            m = toy.evaluate('''(t,[a,b])=>{const C=[...t.querySelectorAll('input[type=range],.pk button,.st button:not(:disabled),.btn,svg [role=button],svg [data-h]')];if(!C.length)return'no controls';const c=C[Math.floor(a*C.length)];if(c.matches('input')){const n=+c.min+Math.round(b*(c.max-c.min)/(c.step||1))*(c.step||1);c.value=k===0?c.min:n;c.dispatchEvent(new Event('input',{bubbles:true}))}else if(c.dataset&&c.dataset.h!=null){for(let i=0;i<4;i++)t.querySelector('[data-h="'+c.dataset.h+'"]').dispatchEvent(new KeyboardEvent('keydown',{key:['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'][Math.floor(b*4)],bubbles:true}))}else c.dispatchEvent(new MouseEvent('click',{bubbles:true}));}'''.replace('k===0?c.min:n', 'n'), [rnd.random(), rnd.random()])
                            if m: bad.append(f'{i} toy: {m}'); break
                            if k % 4 == 3: p.wait_for_timeout(60); seen.update(toy.evaluate(TEXTS))
                        bad.extend(f'{w}px {i} toy while playing: {m}' for m in list(seen)[:4]); p.wait_for_timeout(60)
                        p.locator('.toyw').nth(t).screenshot(path=str(shots / f'{i}{t or ""}_{w}_played.png'))
                    g = toy.locator('.goals li'); done_goals.setdefault((i, t), set()).update(k for k in range(g.count()) if 'ok' in (g.nth(k).get_attribute('class') or '')); done_goals[(i, t, 'n')] = g.count()
                if w == 1280:
                    for t in range(n):  # goals that random play missed must have a recipe (how) that works
                        for g in range(done_goals[(i, t, 'n')]):
                            if g in done_goals[(i, t)]: continue
                            how = p.evaluate(f"(([].concat(H.chapters['{cid}'].learn.find(l=>l.id==='{i}').toy)[{t}].goals[{g}].how)||null)")
                            if not how: bad.append(f'{i} goal {g + 1}: random play did not reach it. Add how: [...] to prove it can be done'); continue
                            p.evaluate(f"H.go('learn','{i}')"); toy = p.locator('.toy').nth(t); m = toy.evaluate(HOW, how); p.wait_for_timeout(80)
                            if m or 'ok' not in (toy.locator('.goals li').nth(g).get_attribute('class') or ''): bad.append(f'{i} goal {g + 1}: the recipe does not reach it {m}')
                p.evaluate("document.querySelectorAll('.rv').forEach(r=>r.all());document.querySelectorAll('details').forEach(d=>d.open=true)"); note(i)
                bad.extend(f'{w}px {i} text: {m}' for m in p.locator('.con').evaluate(TEXTS) if 'toy' not in m) if not n else None
                if w == 1280:
                    k = p.evaluate(f"(()=>{{const x=H.chapters['{cid}'].learn.find(l=>l.id==='{i}');document.querySelectorAll('.cq').forEach((q,j)=>q.querySelector('.opt[data-i=\"'+(x.check[j].a||0)+'\"]').click());return document.querySelectorAll('.chk .star1').length}})()")
                    if k != 1: bad.append(f'{i}: right answers did not give the star')
            if part == 'learn': p.locator('main').screenshot(path=str(shots / f'_idea_{w}.png')); c.close(); continue
            sk = p.evaluate(f"H.chapters['{cid}'].skills.map(x=>x.id)")
            for s in sk:
                p.evaluate(f"H.go('practice','{s}')")
                for l in range(3):
                    p.locator('.prow .pk button').nth(l).click(); note(f'practice {s} L{l}')
                    p.get_by_role('button', name='Show me how').click(); p.evaluate("document.querySelectorAll('.rv').forEach(r=>r.all());document.querySelectorAll('.why').forEach(d=>d.open=true)"); note(f'practice {s} L{l} steps')
                    if p.locator('.zone .stage').count(): bad.extend(f'{w}px practice {s} L{l}: {m}' for m in p.locator('.zone').evaluate(TEXTS))
                    many = p.evaluate('''([cid,s,l,src])=>{const T=eval(src),k=H.chapters[cid].skills.find(x=>x.id===s),z=document.createElement('div'),out=new Set();z.className='zone';document.querySelector('.pz').append(z);for(let i=0;i<30;i++){const q=H.item(k,H.rng(i*37+l+1),l);if(!q||!q.fig)break;z.innerHTML=H.M(typeof q.fig==='function'?q.fig():q.fig);T(z).forEach(m=>out.add(m+' (seed '+(i*37+l+1)+')'))}z.remove();return[...out].slice(0,4)}''', [cid, s, l, TEXTS]); bad.extend(f'{w}px practice {s} L{l} figure: {m}' for m in many)
                    if l == 1: p.locator('.pz').screenshot(path=str(shots / f'_practice-{s}_{w}.png'))
            for g in range(p.evaluate(f"H.chapters['{cid}'].games.length")):
                p.evaluate(f"H.go('games','{g}')"); p.get_by_role('button', name='Start').click(); p.wait_for_timeout(150); note(f'game {g}'); p.locator('main').screenshot(path=str(shots / f'_game{g}_{w}.png'))
                if p.locator('.mc').count():
                    cut = p.evaluate("[...document.querySelectorAll('.mc span')].filter(s=>{const b=s.closest('.mc').getBoundingClientRect(),r=s.getBoundingClientRect();return r.width>b.width-6||r.height>b.height}).map(s=>s.textContent)")
                    if cut: bad.append(f'{w}px game {g}: text too long for the card: {cut}')
            p.evaluate("H.go('games')"); note('games'); p.evaluate("H.go('cards')"); p.locator('.fc').click(); note('cards')
            tall = p.evaluate(f"(()=>{{const m=[];H.chapters['{cid}'].cards.forEach(c=>{{const f=document.querySelector('.ff'),g=document.querySelector('.fb');f.innerHTML=H.M(c[0]);g.innerHTML=H.M(c[1]);if(Math.max(f.offsetHeight,g.offsetHeight)>(innerWidth<500?420:360)||g.scrollWidth>g.clientWidth+1)m.push(H.plain(c[0]))}});return m}})()")
            if tall: bad.append(f'{w}px flashcards too long: {tall}')
            p.evaluate("H.go('quiz')"); p.get_by_role('button', name='Start the quiz').click()
            for _ in range(10): p.locator('.qz .opt').first.click(); p.locator('.qz > .btn').last.click()
            if not p.locator('.gend').count(): bad.append(f'{w}px quiz did not finish')
            note('quiz'); p.evaluate("H.go('book')"); p.get_by_role('button', name='Open every answer').click(); p.evaluate("document.querySelectorAll('.why').forEach(d=>d.open=true)"); note('book answers'); bad.extend(f'{w}px book: {m}' for m in p.locator('main').evaluate(TEXTS)); p.locator('main').screenshot(path=str(shots / f'_book_{w}.png'))
            p.evaluate("H.go('sheet')"); note('cheat sheet'); bad.extend(f'{w}px sheet: {m}' for m in p.locator('main').evaluate(TEXTS) if 'tiny' not in m); p.locator('main').screenshot(path=str(shots / f'_sheet_{w}.png')); c.close()
        b.close()
    return bad

class Slot:  # at most 4 chapters are checked in a browser at the same time on this computer
    def __enter__(self):
        import msvcrt, tempfile, time; d = pathlib.Path(tempfile.gettempdir()) / 'school-hub-slots'; d.mkdir(exist_ok=True)
        while True:
            for i in range(4):
                f = open(d / str(i), 'w')
                try: msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); self.f = f; return self
                except OSError: f.close()
            time.sleep(1)
    def __exit__(self, *a): self.f.close()

def sheet(cid, url):  # the printed cheat sheet must be exactly one full page
    base = serve(); out = ROOT / 'tests/shots' / cid / '_sheet_print.pdf'; out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={'width': 900, 'height': 1200}); fonts(p); p.goto(base + url + '#sheet'); p.wait_for_selector('body[data-ready]'); p.wait_for_selector('body[data-sheet]'); size = float(p.evaluate('document.body.dataset.sheet')); p.pdf(path=str(out), format='A4', print_background=True, margin={'top': '10mm', 'bottom': '13mm', 'left': '10mm', 'right': '10mm'}); b.close()
    n = len(re.findall(rb'/Type\s*/Page[^s]', out.read_bytes())); subprocess.run([r'C:\ProgramData\Anaconda3\python.exe', '-c', f"import fitz;fitz.open(r'{out}')[0].get_pixmap(dpi=90).save(r'{out.with_suffix('.png')}')"]); return ([] if n == 1 else [f'cheat sheet prints on {n} pages, must be 1']) + ([f'cheat sheet text is only {size}pt when printed: shorten it'] if size < 9 else [])

def main():
    if '--part' in sys.argv:
        cid, a, w = sys.argv[1], sys.argv[3], int(sys.argv[4]); url = next(x['url'] for k in info()['classes'] for x in k['chapters'] if x['id'] == cid)
        return print(json.dumps(sheet(cid, url) if a == 'sheet' else browser(cid, url, '--fast' in sys.argv, [(w, 900 if w > 500 else 844)], a)))
    ids = [a for a in sys.argv[1:] if not a.startswith('--')]; cat = {x['id']: x for k in info()['classes'] for x in k['chapters']}; kl = {x['id']: k for k in info()['classes'] for x in k['chapters']}; fail = 0
    for cid in ids:
        r = subprocess.run(['node', 'tests/dump.js', cid], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
        if r.returncode: print(cid, 'FAILED TO LOAD\n', r.stderr[-1500:]); fail = 1; continue
        d = json.loads(r.stdout); bad = d['problems'] + answers(cid, d['items']); print(f'== {cid}', d.get('n'), f"· {len(d['items'])} generated questions recomputed")
        if '--data' not in sys.argv: 
            page(cat[cid], kl[cid])
            jobs = [('sheet', 0), ('learn', 1280), ('learn', 390), ('rest', 1280), ('rest', 390)]
            with Slot():  # each part is its own process
                ps = [subprocess.Popen([sys.executable, __file__, cid, '--part', a, str(w)] + (['--fast'] if '--fast' in sys.argv else []), cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for a, w in jobs]
                for (a, w), q in zip(jobs, ps):
                    o, e = q.communicate(timeout=400); o = o.decode('utf-8', 'replace').strip().splitlines()
                    bad += json.loads(o[-1]) if q.returncode == 0 and o else [f'{a} {w}: the check itself stopped: ' + ' | '.join(e.decode('utf-8', 'replace').strip().splitlines()[-6:])[:700]]
        for m in bad[:60]: print('  ✗', m)
        if len(bad) > 60: print(f'  … and {len(bad) - 60} more')
        print('  ALL OK' if not bad else f'  {len(bad)} problem(s)'); fail |= bool(bad)
    sys.exit(fail)
if __name__ == '__main__': main()
