/* School Hub toy kit: everything a hands-on toy needs. A toy is  make(T)  — see tools/WRITING-GUIDE.md. */
(function (G) {
'use strict';
const H = G.H, el = H.el, NS = 'http://www.w3.org/2000/svg';
const C = { ink: 'var(--ink)', ink2: 'var(--ink2)', ink3: 'var(--ink3)', line: 'var(--line)', grid: 'var(--grid)', card: 'var(--card)', ground: 'var(--ground)', ac: 'var(--ac)', acs: 'var(--ac-s)', act: 'var(--ac-t)' };
['sun', 'rose', 'leaf', 'sky', 'plum', 'clay'].forEach(c => { C[c] = `var(--${c})`; C[c + 's'] = `var(--${c}-s)`; C[c + 't'] = `var(--${c}-t)`; });
const LIST = ['sky', 'rose', 'leaf', 'sun', 'plum', 'clay'];

function Stage(w, h, o) {
  o = o || {}; const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.setAttribute('class', 'stage'); svg.setAttribute('role', 'img'); if (o.label) svg.setAttribute('aria-label', o.label);
  if (o.max) svg.style.maxWidth = o.max + 'px';
  const S = { svg, w, h, root: svg, hs: {}, focusId: null }; svg.S = S;
  const put = (tag, a, p) => { const n = document.createElementNS(NS, tag); for (const k in a) if (a[k] != null) n.setAttribute(k, a[k]); (p || S.root).appendChild(n); return n; };
  const st = o => { // {fill, stroke, w (line width), dash, op, cls, r, on (click), title}
    const a = { fill: o.fill, stroke: o.stroke, 'stroke-width': o.w, 'stroke-dasharray': o.dash, opacity: o.op, class: o.cls, rx: o.r, transform: o.tf, 'stroke-linecap': o.cap || 'round', 'stroke-linejoin': 'round' }; return a; };
  const fin = (n, o) => { if (o.on) { n.style.cursor = 'pointer'; n.setAttribute('tabindex', '0'); n.setAttribute('role', 'button'); if (o.title) n.setAttribute('aria-label', o.title); n.addEventListener('click', e => o.on(e)); n.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); o.on(e); } }); if (o.id) { n.dataset.k = o.id; if (S.focusId === o.id) n.focus({ preventScroll: true }); n.addEventListener('focus', () => S.focusId = o.id); } } else if (o.title) { const t = put('title', {}, n); t.textContent = o.title; } return n; };
  S.g = o => { o = o || {}; return put('g', st(o), o.in); };
  S.into = (g, fn) => { const r = S.root; S.root = g; fn(); S.root = r; return g; };
  S.rect = (x, y, w, h, o) => { o = o || {}; return fin(put('rect', { x, y, width: Math.max(0, w), height: Math.max(0, h), ...st(o) }, o.in), o); };
  S.circle = (cx, cy, r, o) => { o = o || {}; return fin(put('circle', { cx, cy, r, ...st(o) }, o.in), o); };
  S.line = (x1, y1, x2, y2, o) => { o = o || {}; return put('line', { x1, y1, x2, y2, ...st({ stroke: C.ink, w: 2, ...o }) }, o.in); };
  S.path = (d, o) => { o = o || {}; return fin(put('path', { d, ...st({ fill: 'none', ...o }) }, o.in), o); };
  S.poly = (pts, o) => { o = o || {}; return fin(put(o.open ? 'polyline' : 'polygon', { points: pts.map(p => p.map(v => +v.toFixed(2)).join(',')).join(' '), ...st({ fill: o.open ? 'none' : undefined, ...o }) }, o.in), o); };
  S.arrow = (x1, y1, x2, y2, o) => { o = { stroke: C.ink, w: 2.5, ...o }; const a = Math.atan2(y2 - y1, x2 - x1), k = o.head || 10; const g = S.g(); S.into(g, () => { S.line(x1, y1, x2 - Math.cos(a) * k * .6, y2 - Math.sin(a) * k * .6, o); S.poly([[x2, y2], [x2 - k * Math.cos(a - .45), y2 - k * Math.sin(a - .45)], [x2 - k * Math.cos(a + .45), y2 - k * Math.sin(a + .45)]], { fill: o.stroke }); }); return g; };
  /* text: size in stage units (keep ≥ 16) · anchor s|m|e · b bold · halo = outline in the card colour */
  S.text = (x, y, s, o) => { o = o || {}; if (typeof s === 'number') s = H.IN(s); const n = put('text', { x, y, 'font-size': o.size || 18, 'text-anchor': { s: 'start', m: 'middle', e: 'end' }[o.at || 'm'], 'dominant-baseline': o.base || 'central', class: 'tx' + (o.b ? ' b' : '') + (o.halo ? ' halo' : '') + (o.cls ? ' ' + o.cls : ''), fill: o.fill || C.ink, opacity: o.op, transform: o.tf }, o.in);
    String(s).split(/(\^\{[^}]*\}|\^-?\w|_\{[^}]*\}|_\w)/).forEach(t => { if (!t) return; const m = /^([\^_])\{?([^}]*)\}?$/.exec(t); if (m) { const u = document.createElementNS(NS, 'tspan'); const up = m[1] === '^'; u.setAttribute('dy', up ? '-.42em' : '.28em'); u.setAttribute('font-size', '.68em'); u.textContent = m[2]; n.append(u); const z = document.createElementNS(NS, 'tspan'); z.setAttribute('dy', up ? '.286em' : '-.19em'); z.textContent = '​'; n.append(z); } else n.append(t); }); return n; };
  S.frac = (x, y, a, b, o) => { o = o || {}; const s = o.size || 18, L = Math.max(String(a).length, String(b).length) * s * .56 + 6; S.text(x, y - s * .62, a, o); S.line(x - L / 2, y, x + L / 2, y, { stroke: o.fill || C.ink, w: 2 }); S.text(x, y + s * .68, b, o); };
  S.grid = (step, o) => { o = o || {}; for (let x = 0; x <= w; x += step) S.line(x, 0, x, h, { stroke: C.grid, w: 1, ...o }); for (let y = 0; y <= h; y += step) S.line(0, y, w, y, { stroke: C.grid, w: 1, ...o }); };
  S.clear = () => { while (svg.firstChild) svg.firstChild.remove(); S.root = svg; S.hs = {}; };
  S.at = e => { const b = svg.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * w, (e.clientY - b.top) / b.height * h]; };
  /* handle: draggable dot. on(x, y) gets stage coordinates; redraw freely inside it. Arrow keys move by step. */
  S.handle = (id, x, y, o) => {
    o = o || {}; const g = put('g', { class: 'hd', tabindex: 0, role: 'slider', 'aria-label': o.label || 'drag', 'aria-valuetext': o.value != null ? o.value : `${Math.round(x)}, ${Math.round(y)}`, 'data-h': id });
    put('circle', { cx: x, cy: y, r: Math.max(22, (o.r || 12) + 10), fill: 'transparent' }, g); put('circle', { cx: x, cy: y, r: o.r || 12, fill: o.fill || C.rose, stroke: C.card, 'stroke-width': 3, class: 'hc' }, g);
    if (o.text) { const t = S.text(x, y, o.text, { size: o.size || 16, b: 1, fill: '#fff', in: g }); t.style.pointerEvents = 'none'; }
    S.hs[id] = { x, y, on: o.on, step: o.step || 10, end: o.end }; if (S.focusId === 'h' + id) g.focus({ preventScroll: true }); return g;
  };
  let live = null;
  svg.addEventListener('pointerdown', e => { const g = e.target.closest && e.target.closest('[data-h]'); if (!g) return; e.preventDefault(); live = g.dataset.h; const q = S.at(e), hh = S.hs[live]; S.off = [hh.x - q[0], hh.y - q[1]]; S.focusId = 'h' + live; svg.setPointerCapture(e.pointerId); svg.classList.add('drag'); });
  svg.addEventListener('pointermove', e => { if (live == null || !S.hs[live]) return; const p = S.at(e); S.hs[live].on(Math.max(0, Math.min(w, p[0] + S.off[0])), Math.max(0, Math.min(h, p[1] + S.off[1]))); });
  const up = () => { if (live != null && S.hs[live] && S.hs[live].end) S.hs[live].end(); live = null; svg.classList.remove('drag'); };
  svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', up);
  svg.addEventListener('keydown', e => { const g = e.target.closest('[data-h]'); if (!g) return; const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return; e.preventDefault(); const hh = S.hs[g.dataset.h]; S.focusId = 'h' + g.dataset.h; hh.on(Math.max(0, Math.min(w, hh.x + d[0] * hh.step)), Math.max(0, Math.min(h, hh.y + d[1] * hh.step))); if (hh.end) hh.end(); });

  /* ready-made drawings */
  S.numline = o => { // {x0,x1,y,min,max,step,label:v=>text|null,minor} → {x(v), v(x)}
    const X = v => o.x0 + (v - o.min) / (o.max - o.min) * (o.x1 - o.x0); S.arrow(o.x0 - 14, o.y, o.x1 + 16, o.y, { w: 2.5, head: 11, stroke: o.stroke || C.ink });
    const n = Math.round((o.max - o.min) / o.step); if (o.minor) { const q = Math.round((o.max - o.min) / o.minor); for (let i = 0; i <= q; i++) { const x = X(o.min + i * o.minor); S.line(x, o.y - 5, x, o.y + 5, { w: 1.4, stroke: C.ink3 }); } }
    for (let i = 0; i <= n; i++) { const v = +(o.min + i * o.step).toFixed(9), x = X(v), t = o.label ? o.label(v, i) : H.IN(v); S.line(x, o.y - 9, x, o.y + 9, { w: 2.2 }); if (t != null) S.text(x, o.y + 26, t, { size: o.size || 16 }); }
    return { x: X, v: x => o.min + (x - o.x0) / (o.x1 - o.x0) * (o.max - o.min) };
  };
  S.angle = (x, y, r, a0, a1, o) => { // arc from direction a0 to a1 (degrees, anticlockwise from east, as in maths)
    o = { stroke: C.rose, w: 3, ...o }; const p = a => [x + r * Math.cos(a * Math.PI / 180), y - r * Math.sin(a * Math.PI / 180)], d = ((a1 - a0) % 360 + 360) % 360, s = p(a0), e = p(a1);
    if (o.square || (o.right !== false && Math.abs(d - 90) < .01)) { const k = r * .62, u = p2 => [(p2[0] - x) / r * k, (p2[1] - y) / r * k], A = u(s), B = u(e); S.path(`M${x + A[0]} ${y + A[1]}L${x + A[0] + B[0]} ${y + A[1] + B[1]}L${x + B[0]} ${y + B[1]}`, { ...o, fill: 'none' }); }
    else S.path(`M${x} ${y}L${s[0]} ${s[1]}A${r} ${r} 0 ${d > 180 ? 1 : 0} 0 ${e[0]} ${e[1]}Z`, { fill: o.fill || 'none', stroke: 'none', op: o.fill ? 1 : 0 }), S.path(`M${s[0]} ${s[1]}A${r} ${r} 0 ${d > 180 ? 1 : 0} 0 ${e[0]} ${e[1]}`, o);
    if (o.t) { const m = p(a0 + d / 2), q = o.tr || 1.75; S.text(x + (m[0] - x) * q, y + (m[1] - y) * q, o.t, { size: o.size || 17, b: 1, fill: o.tf2 || o.stroke, halo: 1 }); }
  };
  S.bar = (x, y, w, h, parts, o) => { // bar model: parts [{n, t, fill}] sized by n
    const tot = parts.reduce((a, p) => a + p.n, 0); let q = x; parts.forEach((p, i) => { const ww = p.n / tot * w; S.rect(q, y, ww, h, { fill: p.fill || C[LIST[i % 6] + 's'], stroke: p.stroke || C[LIST[i % 6]], w: 2, r: 4 }); if (p.t) S.text(q + ww / 2, y + h / 2, p.t, { size: (o && o.size) || 17, b: 1 }); q += ww; }); };
  S.pie = (x, y, r, n, k, o) => { // circle cut in n equal slices, k shaded
    o = o || {}; for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + i / n * 6.28319, b = -Math.PI / 2 + (i + 1) / n * 6.28319, f = i < k ? o.fill || C.ac : o.empty || C.card; if (n === 1) S.circle(x, y, r, { fill: f, stroke: C.ink, w: 2 }); else S.path(`M${x} ${y}L${x + r * Math.cos(a)} ${y + r * Math.sin(a)}A${r} ${r} 0 ${n < 2 ? 1 : 0} 1 ${x + r * Math.cos(b)} ${y + r * Math.sin(b)}Z`, { fill: f, stroke: C.ink, w: 2 }); } };
  /* isometric unit cube at grid (x,y,z), y = depth, z = up; draw back-to-front: for z, for y descending, for x */
  S.iso = (ox, oy, u) => { const P = (x, y, z) => [ox + (x - y) * u * .866, oy + (x + y) * u * .5 - z * u]; return { P, cube: (x, y, z, o) => { o = o || {}; const f = o.c || 'sky', k = { stroke: C.card, w: o.w == null ? 1.6 : o.w, op: o.op }; S.poly([P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], { fill: `color-mix(in srgb,var(--${f}) 55%,#fff)`, ...k }); S.poly([P(x, y + 1, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], { fill: `var(--${f})`, ...k }); S.poly([P(x + 1, y, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x + 1, y, z + 1)], { fill: `color-mix(in srgb,var(--${f}) 74%,#000)`, ...k }); } }; };
  return S;
}

/* T = what make(T) receives */
H.Toy = function (box, def, onGoal) {
  const stageBox = el('div.stg'), side = el('div.side'), T = { box, C, H, el, LIST, r: H.rng(), side, area: stageBox, w: Math.min(480, box.clientWidth || 480) };
  box.append(el('div.toyg', null, stageBox, side)); T.goalsDone = {}; let dead = false; T.alive = () => !dead && box.isConnected; T.kill = () => { dead = true; };
  T.svg = (w, h, o) => { const S = Stage(w, h, o); stageBox.append(S.svg); return S; };
  T.add = (...n) => { side.append(...n); return n[0]; };
  T.row = (...n) => T.add(el('div.row', null, ...n));
  T.under = (...n) => { stageBox.append(el('div.row', null, ...n)); };
  T.slider = o => { // {label,min,max,step,val,fmt,on} → {val, set(v), node}
    const out = el('output'), i = el('input', { type: 'range', min: o.min, max: o.max, step: o.step || 1, 'aria-label': H.plain(o.label) }), n = el('label.sl', null, el('span', null, el('span', { html: o.label }), out), i), me = { node: n, get val() { return +i.value; }, set(v, quiet) { i.value = v; sh(); if (!quiet) o.on && o.on(+i.value); } };
    const sh = () => { out.innerHTML = H.M(o.fmt ? o.fmt(+i.value) : H.IN(+i.value)); i.style.setProperty('--p', ((i.value - o.min) / (o.max - o.min) * 100) + '%'); };
    i.value = o.val == null ? o.min : o.val; sh(); i.addEventListener('input', () => { sh(); o.on && o.on(+i.value); }); if (!o.loose) T.add(n); return me; };
  T.step = o => { // − 5 + stepper
    let v = o.val == null ? o.min : o.val; const out = el('output'), mk = (t, d, l) => el('button', { type: 'button', 'aria-label': l, onclick: () => me.set(v + d * (o.step || 1)) }, t), a = mk('−', -1, 'less'), b = mk('+', 1, 'more'), n = el('div.st', null, el('span', { html: o.label }), el('div', null, a, out, b)), sh = () => { out.innerHTML = H.M(o.fmt ? o.fmt(v) : H.IN(v)); a.disabled = v <= o.min; b.disabled = v >= o.max; }, me = { node: n, get val() { return v; }, set(x, quiet) { v = Math.max(o.min, Math.min(o.max, x)); sh(); if (!quiet) o.on && o.on(v); } }; sh(); if (!o.loose) T.add(n); return me; };
  T.btn = (t, on, kind) => el('button.btn' + (kind ? '.' + kind : '.soft'), { type: 'button', onclick: on, html: t });
  T.pick = o => { // {label, opts:[[value,label],…], val, on} choose one
    let v = o.val == null ? o.opts[0][0] : o.val; const bs = o.opts.map(([x, l]) => el('button', { type: 'button', html: l, onclick: () => me.set(x) })), n = el('div.pk', { role: 'group', 'aria-label': H.plain(o.label || 'choose') }, o.label ? el('span', { html: o.label }) : null, el('div', null, ...bs)), sh = () => bs.forEach((b, i) => b.setAttribute('aria-pressed', o.opts[i][0] === v)), me = { node: n, get val() { return v; }, set(x, quiet) { v = x; sh(); if (!quiet) o.on && o.on(v); } }; sh(); if (!o.loose) T.add(n); return me; };
  T.out = () => { const n = el('div.out', { 'aria-live': 'polite' }); T.add(n); return h => { n.innerHTML = H.M(h); }; }; // live readout → set(html)
  T.big = () => { const n = el('div.bigout', { 'aria-live': 'polite' }); T.add(n); return h => { n.innerHTML = H.M(h); }; };
  T.tween = (ms, fn, done) => { if (H.calm() || T.fast) { fn(1); done && done(); return () => {}; } const t0 = performance.now(); let stop = false; const f = t => { if (stop || !T.alive()) return; const k = Math.max(0, Math.min(1, (t - t0) / ms)); fn(k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2); if (k < 1) requestAnimationFrame(f); else done && done(); }; requestAnimationFrame(f); return () => { stop = true; }; };
  /* film: play / pause / drag. draw(t) with t from 0 to 1; steps = names shown as it passes them */
  T.film = o => { let t = 0, on = false, last = 0; const bar = el('input', { type: 'range', min: 0, max: 1000, value: 0, 'aria-label': 'position' }), cap = el('div.cap', { 'aria-live': 'polite' }), b = el('button.btn', { type: 'button' }), sh = () => { b.textContent = on ? 'Pause' : t >= 1 ? 'Play again' : 'Play'; bar.value = t * 1000; bar.style.setProperty('--p', t * 100 + '%'); if (o.steps) cap.innerHTML = H.M(o.steps[Math.min(o.steps.length - 1, Math.floor(t * o.steps.length))]); };
    const go = v => { t = Math.max(0, Math.min(1, v)); o.draw(t); sh(); }, loop = n => { if (!on || !T.alive()) return; const d = Math.min(.05, (n - last) / 1000); last = n; go(t + d / (o.secs || 5)); if (t >= 1) { on = false; sh(); o.end && o.end(); } else requestAnimationFrame(loop); };
    b.onclick = () => { if (H.calm()) { go(t >= 1 ? 0 : Math.min(1, (Math.floor(t * (o.steps ? o.steps.length : 4) + 1e-6) + 1) / (o.steps ? o.steps.length : 4))); if (t >= 1 && o.end) o.end(); return; } if (!on && t >= 1) t = 0; on = !on; sh(); if (on) { last = performance.now(); requestAnimationFrame(loop); } }; bar.oninput = () => { on = false; go(bar.value / 1000); if (t >= 1 && o.end) o.end(); };
    stageBox.append(el('div.film', null, b, bar)); if (o.steps) stageBox.append(cap); go(o.at || 0); return { set: go, get t() { return t; }, stop() { on = false; sh(); }, play() { if (!on) b.click(); } }; };
  /* goals: call T.state({…}) whenever something changes; each goal's ok(state) is tried */
  const gl = (def.goals || []).map((g, i) => { const n = el('li', { html: g.t }); return { g, n, i }; });
  if (gl.length) box.append(el('div.goals', null, el('b', null, gl.length > 1 ? 'Can you do these?' : 'Can you do this?'), el('ol', null, ...gl.map(x => x.n))));
  T.touched = false; ['pointerdown', 'keydown', 'click'].forEach(ev => box.addEventListener(ev, () => { T.touched = true; }, true));
  T.state = s => { T.last = s; if (!T.touched) return; gl.forEach(x => { if (T.goalsDone[x.i]) return; let ok = false; try { ok = x.g.ok(s); } catch (e) { ok = false; } if (ok) { T.goalsDone[x.i] = 1; x.n.classList.add('ok'); H.cheerAt(x.n); onGoal && onGoal(x.i); } }); };
  def.make(T); return T;
};
H.Stage = Stage; H.C = C;
/* static picture for text, examples and book answers: fig(w, h, S => {…}) → html string */
G.fig = (w, h, draw, cap, max) => { if (typeof document === 'undefined') return '<svg class="figs"></svg>'; const S = Stage(w, h, { label: cap || 'figure', max: max || w }); draw(S, C); S.svg.setAttribute('class', 'stage'); return `<figure class="fg">${S.svg.outerHTML}${cap ? `<figcaption>${H.M(cap)}</figcaption>` : ''}</figure>`; };
})(window);
