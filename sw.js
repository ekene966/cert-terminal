/* CERT//TERMINAL service worker: lets the app open offline.
   - App files: network first (so updates arrive), cached copy when offline or slow.
   - Google Fonts: cached after first use.
   - The Python runtime (Pyodide) is cached by the app itself in the 'pyodide-cdn-v1' cache; this file never touches it.
   - API calls (POST, other origins) are never intercepted. */
const VER = 'cert-terminal-v11.7';
const FONTS = 'ct-fonts-v1';
const SHELL = ['./', './index.html', './js/util.js', './js/syllabus.js', './js/offline-content.js', './js/ai.js', './js/helpers.js', './js/content-v5.js', './js/python.js', './js/pbq.js', './js/packs.js', './js/sync.js', './js/app.js', './js/events.js', './styles.css', './manifest.webmanifest', './content/manifest.json', './icon-192.png', './icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VER).then(async c => {
    await c.addAll(SHELL);
    // also store every question file listed in the manifest, so the first offline start works
    try {
      const m = await (await fetch('./content/manifest.json', { cache: 'no-cache' })).json();
      await Promise.all((m.files || []).filter(f => /^[a-z0-9][a-z0-9._-]*\.json$/i.test(f)).map(f => c.add('./content/' + f)));
    } catch (e) {}
  }).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith('cert-terminal-') && k !== VER).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === self.location.origin) {
    e.respondWith(networkFirst(req));
  } else if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(staleWhileRevalidate(req));
  }
});

async function networkFirst(req) {
  const cache = await caches.open(VER);
  try {
    const res = await Promise.race([
      fetch(req),
      new Promise((_, rej) => setTimeout(() => rej(new Error('slow')), 4000)),
    ]);
    if (res && res.ok) cache.put(req, res.clone());
    return res;
  } catch (err) {
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit) return hit;
    if (req.mode === 'navigate') {
      const shell = await cache.match('./index.html');
      if (shell) return shell;
    }
    // slow network and nothing cached: wait for the real response
    return fetch(req);
  }
}
async function staleWhileRevalidate(req) {
  const cache = await caches.open(FONTS);
  const hit = await cache.match(req);
  const net = fetch(req).then(res => { if (res && (res.ok || res.type === 'opaque')) cache.put(req, res.clone()); return res; }).catch(() => null);
  return hit || (await net) || new Response('', { status: 504 });
}
