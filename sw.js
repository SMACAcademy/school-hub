/* School Hub offline: newest copy when online, last seen copy when not */
const C = 'school-hub-1';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('school-hub-') && x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET') return; const font = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname); if (u.origin !== location.origin && !font) return;
  const put = x => { if (x.ok || x.type === 'opaque') { const y = x.clone(); caches.open(C).then(c => c.put(r, y)); } return x; };
  if (font || u.searchParams.has('v')) e.respondWith(caches.match(r).then(m => m || fetch(r).then(put)));
  else e.respondWith(fetch(r).then(put).catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || Response.error())));
});
