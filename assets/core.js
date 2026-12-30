/* School Hub core: markup, storage, random numbers, answer checking, kolam drawing. No dependencies. Runs in browser and node. */
(function (G) {
'use strict';
const H = G.H = {};
const esc = H.esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/* ---------- maths markup: $...$ ----------
   a//b fraction (use {…} for longer parts) · ^2 ^{n+1} · _1 _{ab} · √{…} ∛{…} · ~{27} a bar on top (repeating decimals) · "cm" upright text · * → × · - → − */
function grp(s, i) { // read a {…} group, a number or one letter starting at i → [content, next]
  if (s[i] === '{') { let d = 0, j = i; for (; j < s.length; j++) { if (s[j] === '{') d++; else if (s[j] === '}' && !--d) break; } return [s.slice(i + 1, j), j + 1]; }
  const m = /^-?(\d[\d,.]*\d|\d|[a-zA-Zπθ?□])/.exec(s.slice(i)); return m ? [m[0], i + m[0].length] : ['', i];
}
function mth(s) {
  let out = '', i = 0;
  while (i < s.length) {
    const c = s[i];
    // fraction look-ahead
    if (c === '{' || /[\dA-Za-zπθ?□]/.test(c)) {
      const [a, j] = grp(s, i);
      if (s.substr(j, 2) === '//') {
        const [b, k] = grp(s, j + 2);
        out += `<span class="fr"><span>${mth(a)}</span><span class="vh">/</span><span>${mth(b)}</span></span>`; i = k; continue;
      }
      if (c === '{') { out += mth(a); i = j; continue; }
      if (/\d/.test(c)) { out += /^\d{4,}$/.test(a) ? H.IN(BigInt(a)) : esc(a); i = j; continue; }
      out += `<i>${c}</i>`; i++; continue;
    }
    if (c === '^' || c === '_') { const [a, j] = grp(s, i + 1); const t = c === '^' ? 'sup' : 'sub'; out += `<${t}>${mth(a)}</${t}>`; i = j; continue; }
    if (c === '√' || c === '∛') { const [a, j] = grp(s, i + 1); out += `<span class="rt" role="img" aria-label="${c === '∛' ? 'cube' : 'square'} root of ${esc(a)}">${c === '∛' ? '<span class="r3">3</span>' : ''}<svg class="rs" viewBox="0 0 10 20" preserveAspectRatio="none" aria-hidden="true"><path d="M.5 12.5 2.8 11l3 7.6L9.9.9"/></svg><span class="ro">${mth(a)}</span></span>`; i = j; continue; }
    if (c === '~') { const [a, j] = grp(s, i + 1); out += `<span class="ol">${/^\d+$/.test(a) ? `<span class="nb">${a}</span>` : mth(a)}</span>`; i = j; continue; }
    if (c === '"') { const j = s.indexOf('"', i + 1); out += esc(s.slice(i + 1, j)); i = j + 1; continue; }
    if (s.substr(i, 2) === '<=') { out += '≤'; i += 2; continue; }
    if (s.substr(i, 2) === '>=') { out += '≥'; i += 2; continue; }
    out += c === '-' ? '−' : c === '*' ? '×' : c === '<' ? '&lt;' : c === '>' ? '&gt;' : c === '&' ? '&amp;' : c; i++;
  }
  return out;
}
/* commas for bare numbers of 4+ digits in running text: 1521 → 1,521. Years ("in 1918", "499 CE") and <span class="nb"> stay as they are. */
const commas = t => t.replace(/<span class="nb">[^<]*<\/span>|<[^>]*>|((?:\b(?:in|year|since|around|about|born|died|until)\s+)?)(?<![\d.,#\w])(\d{4,})(?![\d\w]|,\d)(?!\s*(?:CE|BCE|AD|BC)\b)/gi, (m, w, n) => !n ? m : w && n.length === 4 && +n >= 1000 && +n <= 2100 ? m : w + H.IN(BigInt(n)));
/* the heading font draws the bar of ā ī ū in the wrong place, so those letters use the text font */
const macron = t => t.replace(/<[^>]*>|[āīūĀĪŪ]/g, m => m[0] === '<' ? m : `<span class="mu">${m}</span>`);
H.M = s => s == null ? '' : macron(commas(String(s)
  .replace(/\$([^$]+)\$/g, (_, m) => `<span class="m">${mth(m)}</span>`)
  .replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>')
  .replace(/_{3,}/g, '<span class="blank" aria-label="blank"></span>')));
/* plain text of a marked-up string (tests, titles, speech) */
H.plain = s => String(s == null ? '' : s).replace(/\$([^$]+)\$/g, (_, m) => m.replace(/~\{([^{}]*)\}/g, '($1)').replace(/\{([^{}]*)\}\/\/\{([^{}]*)\}/g, '($1)/($2)').replace(/\/\//g, '/').replace(/["{}]/g, '').replace(/-/g, '−').replace(/\*/g, '×')).replace(/\*\*/g, '').replace(/<[a-zA-Z\/][^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

/* ---------- numbers ---------- */
H.IN = (n, d) => { // Indian grouping: 12,34,567
  if (typeof n === 'bigint') { const s = n.toString(), neg = s[0] === '-' ? '−' : '', t = s.replace('-', ''); return neg + (t.length <= 3 ? t : t.slice(0, -3).replace(/\B(?=(\d\d)+$)/g, ',') + ',' + t.slice(-3)); }
  const v = +(+n).toFixed(d == null ? 6 : d), a = Math.abs(v), [w, f] = (d == null ? String(a) : a.toFixed(d)).split('.');
  const g = w.length <= 3 ? w : w.slice(0, -3).replace(/\B(?=(\d\d)+$)/g, ',') + ',' + w.slice(-3);
  return (v < 0 ? '−' : '') + g + (f ? '.' + f : '');
};
H.INT = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); // international grouping
H.gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };
H.lcm = (a, b) => a / H.gcd(a, b) * b;
H.fr = (a, b) => { const g = H.gcd(a, b) * (b < 0 ? -1 : 1); a /= g; b /= g; return b === 1 ? `$${a}$` : a < 0 ? `$-{${-a}}//{${b}}$` : `$${a}//${b}$`; }; // simplest form
H.mix = (a, b) => { const g = H.gcd(a, b); a /= g; b /= g; const w = Math.floor(a / b); return b === 1 || !w ? H.fr(a, b) : `$${w} ${a - w * b}//${b}$`; };
H.primes = n => { const o = []; for (let p = 2; p * p <= n; p++) while (n % p === 0) { o.push(p); n /= p; } if (n > 1) o.push(n); return o; };
H.factors = n => { const o = []; for (let i = 1; i <= n; i++) if (n % i === 0) o.push(i); return o; };

/* ---------- seeded random ---------- */
H.rng = seed => {
  let s = (seed == null ? Math.floor(Math.random() * 4294967296) : seed) >>> 0;
  const r = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  r.int = (a, b) => a + Math.floor(r() * (b - a + 1));
  r.pick = a => a[Math.floor(r() * a.length)];
  r.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  r.sample = (a, n) => r.shuffle(a).slice(0, n);
  return r;
};

/* ---------- expression evaluator (answers typed as algebra) ---------- */
H.evalx = (src, env) => {
  const s = String(src).toLowerCase().replace(/[−–]/g, '-').replace(/[×·]/g, '*').replace(/÷/g, '/').replace(/²/g, '^2').replace(/³/g, '^3').replace(/\s+/g, '').replace(/,(?=\d{2,3}(\D|$))/g, '');
  let i = 0;
  const fail = () => { throw new Error('bad'); };
  const E = () => { let v = P(); while (s[i] === '+' || s[i] === '-') { const o = s[i++], w = P(); v = o === '+' ? v + w : v - w; } return v; };
  const P = () => { let v = U(); for (;;) { if (s[i] === '*') { i++; v *= U(); } else if (s[i] === '/') { i++; v /= U(); } else if (i < s.length && /[\da-z(]/.test(s[i])) v *= W(); else return v; } };
  const U = () => { if (s[i] === '-') { i++; return -U(); } if (s[i] === '+') { i++; return U(); } return W(); };
  const W = () => { const b = A(); if (s[i] === '^') { i++; return Math.pow(b, U()); } return b; };
  const A = () => {
    if (s[i] === '(') { i++; const v = E(); if (s[i++] !== ')') fail(); return v; }
    const m = /^(\d+\.?\d*|\.\d+)/.exec(s.slice(i)); if (m) { i += m[0].length; return +m[0]; }
    if (/[a-z]/.test(s[i] || '')) { const c = s[i++]; if (!env || !(c in env)) fail(); return env[c]; }
    return fail();
  };
  const v = E(); if (i < s.length) fail(); return v;
};

/* ---------- answers ----------
   {n:36, u:'cm²', tol, low}  number (fractions, mixed numbers, decimals, commas, ₹, % and units accepted; low = simplest form asked)
   {o:['right','wrong',…], i:0}  options (the page shuffles them; {keep:true} keeps the order)
   {x:'3n+2'}  algebraic expression · {l:[1,2,3], ordered}  list · {r:[2,3]}  ratio, simplest form · {t:['yes','true']}  words */
const num = H.num = raw => {
  let s = String(raw).trim().toLowerCase().replace(/[−–]/g, '-').replace(/^.*=/, '').replace(/₹|rs\.?|%|°/g, '').trim();
  s = s.replace(/(\d),(?=\d)/g, '$1');
  s = s.replace(/sqrt\s*\(?|root\s*(?:of\s*)?|√\s*\(?/g, '√').replace(/pi(?![a-z])/g, 'π');
  if (/[√π]/.test(s)) { // surds and multiples of π: 5√2, √50/2, 6π cm, π/3
    const q = /^(-?)\s*(\d+\.?\d*|\.\d+)?(?:\s*\/\s*(\d+))?\s*\*?\s*(?:√(\d+\.?\d*)\)?)?\s*(π)?\s*(?:\/\s*(\d+))?\s*(?:[a-z][a-z.²³\s^\d]*)?$/.exec(s.replace(/×/g, '*'));
    return q && (q[4] || q[5]) ? { v: (q[1] ? -1 : 1) * (q[2] == null ? 1 : +q[2]) / (q[3] || 1) * Math.sqrt(q[4] == null ? 1 : +q[4]) * (q[5] ? Math.PI : 1) / (q[6] || 1) } : null;
  }
  s = s.replace(/([\d.])\s*([a-z][a-z.²³\s\/^\d]*)$/i, (m, d) => d).trim();
  let m;
  if ((m = /^(-?)(\d+)\s+(\d+)\s*\/\s*(\d+)$/.exec(s))) return { v: (m[1] ? -1 : 1) * (+m[2] + m[3] / m[4]), a: +m[3], b: +m[4], mixed: +m[2] };
  if ((m = /^(-?\d+)\s*\/\s*(-?\d+)$/.exec(s))) return +m[2] ? { v: m[1] / m[2], a: +m[1], b: +m[2] } : null;
  if (/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return { v: +s };
  return null;
};
const words = s => String(s).toLowerCase().replace(/[^a-z0-9₹%.:\/-]+/g, ' ').trim();
H.judge = (ans, raw) => { // → {ok, msg}
  if (ans.o) return { ok: raw === ans.i };
  const s = String(raw == null ? '' : raw).trim(); if (!s) return { ok: false, blank: true, msg: 'Type your answer first.' };
  if ('n' in ans) {
    const q = num(s); if (!q) return { ok: false, blank: true, msg: 'Write a number, like 12, 3.5, 3/4 or 1 1/2.' };
    const tol = ans.tol != null ? ans.tol : Math.max(1e-9, Math.abs(ans.n) * 1e-9);
    if (Math.abs(q.v - ans.n) > tol) return { ok: false };
    if (ans.low && q.b && (H.gcd(q.a, q.b) > 1)) return { ok: false, near: true, msg: 'The value is right. Now write it in its simplest form.' };
    return { ok: true };
  }
  if (ans.x) {
    const vs = [...new Set((ans.x.match(/[a-z]/g) || []))]; const body = s.replace(/^[^=]*=/, '');
    try {
      const r = H.rng(7);
      for (let k = 0; k < 6; k++) { const env = {}; 'abcdefghijklmnopqrstuvwxyz'.split('').forEach(c => { if (vs.includes(c)) env[c] = r.int(2, 9) + k / 4; }); const a = H.evalx(ans.x, env), b = H.evalx(body, env); if (!(Math.abs(a - b) <= 1e-7 * Math.max(1, Math.abs(a)))) return { ok: false }; }
      if (ans.open && /\(/.test(body)) return { ok: false, near: true, msg: 'That is equal. Now open the brackets and collect like terms.' };
      return { ok: true };
    } catch (e) { return { ok: false, blank: true, msg: `Write an expression using ${vs.join(', ') || 'numbers'}, like ${ans.x.length > 8 ? '3' + (vs[0] || 'n') + ' + 2' : '2' + (vs[0] || 'n') + ' − 5'}.` }; }
  }
  if (ans.l) {
    const parts = s.replace(/[()]/g, ' ').replace(/\band\b/gi, ',').split(/[,;\s]+/).filter(Boolean).map(num); if (parts.some(p => !p)) return { ok: false, blank: true, msg: 'Write the numbers with commas between them.' };
    const a = parts.map(p => p.v), b = ans.l.slice(); if (a.length !== b.length) return { ok: false, msg: a.length < b.length ? 'Some are missing.' : 'There are too many.' };
    const f = ans.ordered ? x => x : x => x.sort((p, q) => p - q); const A = f(a), B = f(b); return { ok: A.every((v, i) => Math.abs(v - B[i]) < 1e-9) };
  }
  if (ans.r) {
    const m = s.replace(/\s+/g, '').split(/:|to/).map(Number); if (m.length !== ans.r.length || m.some(x => !isFinite(x) || x <= 0)) return { ok: false, blank: true, msg: `Write a ratio like ${ans.r.map((_, i) => i + 2).join(' : ')}.` };
    const k = m[0] / ans.r[0]; if (!m.every((v, i) => Math.abs(v - k * ans.r[i]) < 1e-9)) return { ok: false };
    return Math.abs(k - 1) < 1e-9 ? { ok: true } : { ok: false, near: true, msg: 'The ratio is right. Now write it in its simplest form.' };
  }
  if (ans.t) return { ok: ans.t.some(t => words(t) === words(s)) };
  return { ok: false };
};
H.ansText = ans => ans.show != null ? ans.show : ans.o ? ans.o[ans.i] : 'n' in ans ? (ans.u === '₹' ? '₹' : '') + H.IN(ans.n) + (ans.u && ans.u !== '₹' ? (ans.u === '%' || ans.u === '°' ? '' : ' ') + ans.u : '') : ans.x ? `$${ans.x}$` : ans.l ? ans.l.map(v => H.IN(v)).join(', ') : ans.r ? ans.r.join(' : ') : ans.t[0];

/* ---------- kolam: one continuous line looping round a grid of dots ----------
   cells: '#row,col' set · link(a,b) open = the line crosses between two neighbouring dots */
const DX = [1, 0, -1, 0], DY = [0, 1, 0, -1];
H.kolamGrid = (n, seed, dens) => { // diamond of dots n wide (n odd), links symmetrical under quarter turns
  const c = (n - 1) / 2, cells = new Set(), links = new Set(), r = H.rng(seed);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (Math.abs(x - c) + Math.abs(y - c) <= c) cells.add(x + ',' + y);
  const key = (x, y, s) => s === 0 ? `${x},${y},h` : s === 1 ? `${x},${y},v` : s === 2 ? `${x - 1},${y},h` : `${x},${y - 1},v`;
  const done = new Set();
  cells.forEach(k => { const [x, y] = k.split(',').map(Number); [0, 1].forEach(s => {
    if (!cells.has((x + DX[s]) + ',' + (y + DY[s])) || done.has(key(x, y, s))) return;
    const open = r() < (dens || 0.78); let X = x - c, Y = y - c, S = s;
    for (let t = 0; t < 4; t++) { const kk = key(X + c, Y + c, S); done.add(kk); if (open) links.add(kk); [X, Y] = [-Y, X]; S = (S + 1) % 4; }
  }); });
  return { n, cells, links, key };
};
H.kolamPaths = (g, size, pad) => { // → [{d, len}] one entry per closed line
  pad = pad == null ? 0.9 : pad; const u = size / (g.n - 1 + 2 * pad), h = u / 2, r0 = u * 0.36, cx = x => (x + pad) * u, seen = new Set(), out = [];
  const open = (x, y, s) => g.links.has(g.key(x, y, s)) && g.cells.has((x + DX[s]) + ',' + (y + DY[s]));
  const F = v => v.toFixed(1);
  g.cells.forEach(k0 => { for (let c0 = 0; c0 < 4; c0++) {
    let [x, y] = k0.split(',').map(Number), c = c0, cw = 1; if (seen.has(x + ',' + y + ',' + c)) continue;
    let d = '', len = 0, guard = 0;
    while (!seen.has(x + ',' + y + ',' + c) && guard++ < 5000) {
      seen.add(x + ',' + y + ',' + c);
      const a = cw ? c : (c + 1) % 4, b = cw ? (c + 1) % 4 : c, tn = cw ? 1 : 3; // from side a to side b, turning tn
      const pt = s => { const o = open(x, y, s), q = o ? h : r0; return [cx(x) + DX[s] * q, cx(y) + DY[s] * q, o]; };
      const [x1, y1, oa] = pt(a), [x2, y2, ob] = pt(b), t = (a + tn) % 4, t2 = (b + tn) % 4, q = Math.SQRT1_2;
      const v1 = oa ? [q * (DX[t] - DX[a]), q * (DY[t] - DY[a])] : [DX[t], DY[t]], v2 = ob ? [q * (DX[b] + DX[t2]), q * (DY[b] + DY[t2])] : [DX[t2], DY[t2]];
      const k1 = oa ? h * 0.55 : r0 * 0.56, k2 = ob ? h * 0.55 : r0 * 0.56;
      if (!d) d = `M${F(x1)} ${F(y1)}`;
      d += `C${F(x1 + v1[0] * k1)} ${F(y1 + v1[1] * k1)} ${F(x2 - v2[0] * k2)} ${F(y2 - v2[1] * k2)} ${F(x2)} ${F(y2)}`; len += Math.hypot(x2 - x1, y2 - y1) * 1.09;
      if (!ob) c = cw ? b : (b + 3) % 4; else { x += DX[b]; y += DY[b]; c = cw ? (b + 1) % 4 : (b + 2) % 4; cw = cw ? 0 : 1; }
    }
    if (d) out.push({ d: d + 'Z', len });
  } });
  return { paths: out.sort((a, b) => b.len - a.len), dots: [...g.cells].map(k => k.split(',').map(v => cx(+v))), u };
};
/* badge: the chapter's own kolam, drawn up to pct (0–1) */
H.badge = (seed, pct, size, n) => {
  size = size || 96; const k = H.kolamPaths(H.kolamGrid(n || 5, seed), size), tot = k.paths.reduce((a, p) => a + p.len, 0); let left = tot * Math.max(0, Math.min(1, pct || 0));
  return `<svg class="kol" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}" aria-hidden="true">${k.paths.map(p => { const f = Math.max(0, Math.min(1, left / p.len)); left -= p.len; return `<path class="k0" d="${p.d}"/>` + (f > 0 ? `<path class="k1" pathLength="100" d="${p.d}" style="stroke-dasharray:${f >= 1 ? 'none' : (f * 100).toFixed(1) + ' 100'}"/>` : ''); }).join('')}${k.dots.map(d => `<circle class="kd" cx="${d[0].toFixed(1)}" cy="${d[1].toFixed(1)}" r="${(k.u * .075).toFixed(1)}"/>`).join('')}</svg>`;
};

/* one practice question from a skill (gen may return null to ask for another try) */
H.item = (sk, r, lvl) => { let q; for (let t = 0; t < 20; t++) { q = sk.gen(r, lvl); if (q) break; } if (q && typeof q.fig === 'function') q.fig = q.fig(); if (q && q.slips && 'n' in q.ans) q.slips = q.slips.filter(z => Math.abs(z[0] - q.ans.n) > 1e-9); return q; };

/* ---------- content registry ---------- */
H.chapters = {};
G.CH = c => { H.chapters[c.id] = c; };
if (typeof document === 'undefined') { if (typeof module !== 'undefined') module.exports = H; return; }

/* ---------- browser only ---------- */
H.get = (k, d) => { try { const v = localStorage.getItem('sh:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
H.set = (k, v) => { try { localStorage.setItem('sh:' + k, JSON.stringify(v)); } catch (e) { /* private window */ } };
H.calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
H.el = (tag, a, ...kids) => { // el('button.big', {onclick}, 'text' | node | html via {html})
  const [t, ...cl] = tag.split('.'), n = document.createElement(t); if (cl.length) n.className = cl.join(' ');
  for (const k in a || {}) { const v = a[k]; if (v == null || v === false) continue; if (k === 'html') n.innerHTML = H.M(v); else if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (k === 'style' && typeof v === 'object') for (const p in v) n.style.setProperty(p, v[p]); else n.setAttribute(k, v === true ? '' : v); }
  kids.flat().forEach(c => c != null && c !== false && n.append(c)); return n;
};
/* progress of one chapter: {c:{concept:1}, s:{skill:level 0–3}, q:best %, f:cards known} */
H.prog = id => H.get('p:' + id, { c: {}, s: {}, q: 0, f: {} });
H.setProg = (id, fn) => { const p = H.prog(id); fn(p); H.set('p:' + id, p); document.dispatchEvent(new CustomEvent('sh:progress', { detail: id })); return p; };
H.pct = (id, nC, nS) => { const p = H.prog(id); const c = Object.keys(p.c).length, s = Object.values(p.s).reduce((a, v) => a + Math.min(3, v) / 3, 0); return nC + nS ? Math.min(1, (0.5 * Math.min(1, c / (nC || 1)) + 0.35 * Math.min(1, s / (nS || 1)) + 0.15 * Math.min(1, p.q / 80))) : 0; };
H.theme = t => { if (t) H.set('theme', t); const v = H.get('theme', null) || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'); document.documentElement.dataset.theme = v; return v; };
H.theme();
H.themeBtn = () => { const b = H.el('button.icon', { type: 'button', 'aria-label': 'Switch between day and night colours' }); const s = () => { b.innerHTML = document.documentElement.dataset.theme === 'dark' ? '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M5 5l1.7 1.7M17.3 17.3 19 19M19 5l-1.7 1.7M6.7 17.3 5 19"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg>'; }; b.onclick = () => { H.theme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'); s(); document.dispatchEvent(new Event('sh:theme')); }; s(); return b; };
H.cheer = (x, y) => { // a burst of dots (kolam powder)
  if (H.calm()) return; const w = H.el('div.cheer', { 'aria-hidden': 'true', style: `left:${x}px;top:${y}px` }), cs = ['--sun', '--rose', '--leaf', '--sky', '--plum', '--clay'];
  for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283, d = 40 + Math.random() * 70; w.append(H.el('i', { style: `--x:${(Math.cos(a) * d).toFixed(0)}px;--y:${(Math.sin(a) * d).toFixed(0)}px;background:var(${cs[i % 6]})` })); }
  document.body.append(w); setTimeout(() => w.remove(), 900);
};
H.cheerAt = n => { const b = n.getBoundingClientRect(); H.cheer(b.left + b.width / 2, b.top + b.height / 2); };
if ('serviceWorker' in navigator && location.protocol === 'https:') addEventListener('load', () => navigator.serviceWorker.register((document.documentElement.dataset.root || '') + 'sw.js').catch(() => {}));
})(typeof window !== 'undefined' ? window : globalThis);
