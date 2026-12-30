/* School Hub home page */
(function (G) {
'use strict';
const H = G.H, el = H.el, K = G.CATALOG.classes, $ = s => document.querySelector(s);

/* ---- the live kolam: tap between two dots to join or cut the line ---- */
const COL = ['#ffb21a', '#ff5c93', '#35d58d', '#5cb0ff', '#b08cff', '#ff8a5c', '#7de3e8', '#ffe08a'];
(function kolam() {
  const box = $('#kolam'), say = $('#ksay'), N = 7, Z = 560; let g, seed = 40, raf = 0, won = false;
  const paint = (grow, note) => {
    cancelAnimationFrame(raf); const k = H.kolamPaths(g, Z, 0.75), n = k.paths.length, u = k.u, c = v => (v + .75) * u; let s = '';
    k.paths.forEach((p, i) => { s += `<path class="ln" pathLength="100" stroke="${COL[i % 8]}" d="${p.d}"${grow ? ' style="stroke-dasharray:0 100"' : ''}/>`; });
    k.dots.forEach(d => { s += `<circle class="dt" cx="${d[0].toFixed(1)}" cy="${d[1].toFixed(1)}" r="5"/>`; });
    g.cells.forEach(q => { const [x, y] = q.split(',').map(Number); [[1, 0, 0], [0, 1, 1]].forEach(([a, b, d]) => { if (!g.cells.has((x + a) + ',' + (y + b))) return; const X = c(x + a / 2).toFixed(1), Y = c(y + b / 2).toFixed(1), key = g.key(x, y, d); s += `<circle class="lk0" tabindex="0" role="button" aria-label="link between dots" data-k="${key}" cx="${X}" cy="${Y}" r="${(u * .3).toFixed(1)}"/><circle class="lk1" cx="${X}" cy="${Y}" r="5"/>`; }); });
    box.innerHTML = s; const L = [...box.querySelectorAll('.ln')];
    say.innerHTML = n === 1 ? '<b>One single line!</b> You did it. That is how the best kolams are made.' : `${note || ''}This kolam uses <b>${n} lines</b>. Tap between two dots to join or cut. Can you make it <b>one single line</b>?`;
    if (n === 1 && !won && !grow) { won = true; H.cheerAt(box); } if (n > 1) won = false;
    if (grow) { if (H.calm()) { L.forEach(p => p.style.strokeDasharray = 'none'); return; } const t0 = performance.now(), T = 2600, f = t => { const q = Math.min(1, (t - t0) / T), e = 1 - Math.pow(1 - q, 2.2); L.forEach(p => p.style.strokeDasharray = q >= 1 ? 'none' : (e * 100).toFixed(1) + ' 100'); if (q < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); }
  };
  const fresh = () => { do { g = H.kolamGrid(N, ++seed, .74); } while (H.kolamPaths(g, Z).paths.length < 2 || H.kolamPaths(g, Z).paths.length > 7); paint(true); };
  const tog = e => { const k = e.target.dataset && e.target.dataset.k; if (!k) return; g.links.has(k) ? g.links.delete(k) : g.links.add(k); paint(); const n = box.querySelector(`[data-k="${k}"]`); if (n && e.type === 'keydown') n.focus(); };
  box.addEventListener('click', tog); box.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tog(e); } }); $('#knew').onclick = fresh; G.KOL = { get n() { return H.kolamPaths(g, Z).paths.length; } }; fresh();
})();

/* ---- continue where you stopped ---- */
const all = K.flatMap(k => k.chapters.map(x => ({ ...x, k }))), last = H.get('last', null), lx = last && all.find(x => x.id === last.id && x.ready), pct = x => H.pct(x.id, (x.ideas || []).length, x.skills || 0);
if (lx) $('#cont').append(el('a.cont.ac-' + lx.ac, { href: lx.url + (last.tab && last.tab !== 'learn' ? '#' + last.tab : '') }, el('span', { html: H.badge(lx.seed, pct(lx), 58) }), el('span', null, 'Carry on with', el('b', { html: H.M(lx.title) })), el('span.btn', null, 'Continue')));

/* ---- classes ---- */
const chap = x => { const n = (x.ideas || []).length; const inn = [el('div.hd', null, el('div', null, el('small', null, (x.part ? x.part + ' · ' : '') + 'Chapter'), el('span.n', null, String(x.n))), el('span', { html: H.badge(x.seed, x.ready ? pct(x) : 0, 100) })), el('div.bd', null, el('h3', { html: H.M(x.title) }), el('p', null, x.sub), el('div.mt', null, x.ready ? (pct(x) > 0 ? Math.round(pct(x) * 100) + '% of your kolam drawn' : `${n} ideas · ${x.toys} toys · ${x.book} book answers`) : 'Coming soon'))]; return x.ready ? el('a.cc.ac-' + x.ac, { href: x.url }, ...inn) : el('div.cc.off', null, ...inn); };
function show(id, keep) {
  const k = K.find(c => c.id === id) || K[1]; H.set('class', k.id); [...$('#pick').children].forEach(b => b.setAttribute('aria-pressed', b.dataset.c === k.id)); const z = $('#cls'); z.innerHTML = '';
  if (k.soon) z.append(el('h2', null, k.name), el('p.muted', null, `${k.name} mathematics comes after Class 9.`));
  else { const parts = [...new Set(k.chapters.map(x => x.part || ''))]; z.append(el('h2', null, k.name + ' Mathematics'), el('p.muted', { html: `Goes with your NCERT book, <i>${k.book}</i>.` + (k.chapters.some(x => x.ready) ? '' : ` These are its ${k.chapters.length} chapters. The lessons are coming next.`) })); parts.forEach(p => { if (p) z.append(el('h3.part', null, p)); z.append(el('div.trail', null, ...k.chapters.filter(x => (x.part || '') === p).map(chap))); }); }
  if (!keep) history.replaceState(null, '', '#' + k.id);
}
K.forEach(k => $('#pick').append(el('button', { type: 'button', 'data-c': k.id, onclick: () => show(k.id) }, k.name, el('small', null, k.soon ? 'Coming later' : k.chapters.some(x => x.ready) ? `${k.chapters.filter(x => x.ready).length} chapters` : 'Coming next'))));
const hs = location.hash.slice(1); show(K.some(k => k.id === hs) ? hs : H.get('class', 'class-8'), true); if (K.some(k => k.id === hs)) $('#pick').scrollIntoView();
addEventListener('hashchange', () => { const h = location.hash.slice(1); if (K.some(k => k.id === h)) show(h, true); });

/* ---- search every idea and skill ---- */
const IX = all.filter(x => x.ready).flatMap(x => [{ t: x.title, w: x.k.name + ' · Chapter ' + x.n, u: x.url, s: x.title + ' ' + x.sub }, ...x.ideas.map(i => ({ t: i[1], w: x.k.name + ' · ' + x.title, u: x.url + '#learn/' + i[0], s: i[1] })), ...x.sk.map(i => ({ t: 'Practise: ' + i[1], w: x.k.name + ' · ' + x.title, u: x.url + '#practice/' + i[0], s: i[1] }))]);
$('#q').addEventListener('input', e => { const w = e.target.value.toLowerCase().split(/\s+/).filter(Boolean), z = $('#res'); z.innerHTML = ''; if (!w.length) return; const r = IX.filter(x => w.every(t => (x.s + ' ' + x.w).toLowerCase().includes(t))).slice(0, 8); z.append(...(r.length ? r.map(x => el('a', { href: x.u }, x.t + ' ', el('small', null, x.w))) : [el('p.muted', null, 'Nothing found. Try one word, like “cube” or “percent”.')])); });
$('#theme').replaceWith(H.themeBtn());
})(window);
