/* CERT//TERMINAL service worker: lets the app open offline.
   - App files: network first (so updates arrive), cached copy when offline or slow.
   - Google Fonts: cached after first use.
   - The Python runtime (Pyodide) is cached by the app itself in the 'pyodide-cdn-v1' cache; this file never touches it.
   - API calls (POST, other origins) are never intercepted. */
const VER = 'cert-terminal-v14-63';
const FONTS = 'ct-fonts-v1';
const SHELL = ['./', './index.html', './js/00-lock-guard.js', './js/00-profile.js', './css/app.css', './css/ui.css', './js/01-util.js', './js/02-syllabus.js', './js/03-bank.js', './js/04-ai.js', './js/05-ui-helpers.js', './js/06-drills-content.js', './js/07-pyodide.js', './js/08-pbq.js', './js/09-packs-sync.js', './js/10-app.js', './js/11-app-cli-writing.js', './js/12-app-sync.js', './js/13-app-content-plan.js', './js/14-app-pbq-packs.js', './js/15-app-exam.js', './js/16-app-sims.js', './js/17-app-misc.js', './js/18-app-levels.js', './js/19-events.js', './js/20-app-comfort.js', './js/21-ios-sim.js', './js/22-ios-labs.js', './js/23-app-ios.js', './js/24-pbq-secplus.js', './js/25-certs-extra.js', './js/26-hard-ramp.js', './js/27-exam-skills.js', './js/28-confidence.js', './js/29-readiness-gate.js', './js/30-ui-refresh.js', './js/31-data-safety.js', './js/32-diagnostics.js', './js/33-native.js', './js/34-native-features.js', './js/35-ui-shell.js', './js/36-exam-style.js', './js/37-multi-select.js', './js/38-profiles.js', './js/39-pbq-more.js', './js/40-mock-blueprint.js', './manifest.webmanifest', './content/manifest.json', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png'];

// manifest v1 lists file names, v2 lists {file, cert, ...}; accept both, keep only safe names (same rule as app.parseManifest)
function manifestFiles(m) {
  return (Array.isArray(m && m.files) ? m.files : []).slice(0, 60)
    .map(e => typeof e === 'string' ? e : (e && typeof e === 'object' ? e.file : ''))
    .filter(f => typeof f === 'string' && /^[a-z0-9][a-z0-9._-]*\.json$/i.test(f));
}
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VER).then(async c => {
    await c.addAll(SHELL);
    // also store every question file listed in the manifest, so the first offline start works
    // The shell above must succeed (install fails otherwise). Question files are best effort: a failure here does not block install,
    // and the app reports what is missing (Settings -> Offline) and can retry, by comparing the manifest with this cache.
    try {
      const m = await (await fetch('./content/manifest.json', { cache: 'no-cache' })).json();
      await Promise.allSettled(manifestFiles(m).map(f => c.add('./content/' + f)));
    } catch (e) {}
  }).then(() => self.registration.active ? null : self.skipWaiting()));  // first install takes over at once; updates wait for the app to ask
});
self.addEventListener('message', e => { if (e.data === 'skip') self.skipWaiting(); });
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
