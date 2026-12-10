// Service worker do ATO Tour de Verão (gerado pelo build.py: não editar sw.js, editar sw.modelo.js)
// Jogo abre offline depois da 1ª visita. Ranking (/api) sempre pela rede. Telão sempre pela rede.
const V = 'ato-f3cbbe5471';
const BASE = ['/', '/manifest.webmanifest', '/icones/icon-192.png', '/icones/icon-512.png', '/icones/apple-180.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(BASE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET') return;
  const meu = u.origin === location.origin, fonte = /(^|\.)fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (meu && (u.pathname.startsWith('/api/') || u.pathname.startsWith('/telao'))) return;
  if (!meu && !fonte) return;
  // rede primeiro (pega versão nova), cache se estiver sem internet
  e.respondWith(fetch(r).then(res => { if (res && (res.ok || res.type === 'opaque')) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); } return res; })
    .catch(() => caches.match(r, { ignoreSearch: meu }).then(h => h || (r.mode === 'navigate' ? caches.match('/') : Response.error()))));
});
