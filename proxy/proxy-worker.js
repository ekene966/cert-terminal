// CERT//TERMINAL AI proxy (Cloudflare Workers, ES module). The real provider key lives ONLY here.
// The browser app sends an access code you hand out; you can revoke codes without rotating the real key.
//
// Required secrets/vars (wrangler secret put NAME  /  [vars] in wrangler.toml):
//   UPSTREAM_KEY     real provider API key (secret)
//   ACCESS_CODES     comma-separated access codes, e.g. "ekene-laptop,friend-ada"
// Optional vars:
//   UPSTREAM_BASE    OpenAI-compatible base URL (default https://api.openai.com/v1)
//   ALLOWED_ORIGINS  comma-separated origins allowed to call (default "*", set this in production!)
//   ALLOWED_MODELS   comma-separated model whitelist (default: any)
//   MAX_TOKENS       cap on max_tokens per request (default 4096)
//   MAX_BODY_BYTES   request size cap for AI requests (default 60000)
//   SYNC_MAX_BYTES   cap for one synced backup (default 5000000)
// Optional cloud sync of your progress: bind a Workers KV namespace named SYNC. The app encrypts the data in the browser,
// so this Worker only ever stores ciphertext. Each access code gets its own private slot.
//   RATE_PER_MIN     requests per minute per access code, per isolate (default 20)
// For hard daily spend caps also set a budget on the provider key itself; this proxy limits abuse, the provider limits money.

const buckets = new Map();

function csv(v) { return String(v || '').split(',').map(x => x.trim()).filter(Boolean); }

function cors(origin, env) {
  const allowed = csv(env.ALLOWED_ORIGINS);
  const any = !allowed.length || allowed.includes('*');
  const okOrigin = any || allowed.includes(origin);
  return {
    ok: okOrigin,
    headers: {
      'Access-Control-Allow-Origin': any ? '*' : (okOrigin ? origin : 'null'),
      'Access-Control-Allow-Headers': 'Authorization, Content-Type',
      'Access-Control-Allow-Methods': 'GET, PUT, POST, OPTIONS',
      'Access-Control-Max-Age': '86400',
      'Vary': 'Origin',
    },
  };
}

function json(status, obj, headers) {
  return new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json', ...headers } });
}

function timingSafeEqual(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

function rateLimited(code, limit, now = Date.now()) {
  const b = buckets.get(code) || { t: now, n: 0 };
  if (now - b.t > 60000) { b.t = now; b.n = 0; }
  b.n++; buckets.set(code, b);
  return b.n > limit;
}

async function sha256hex(s) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('');
}

// GET -> {rev, updatedAt, blob} or 404.  PUT {expectRev, blob} -> {rev}; 409 if expectRev is stale.
async function handleSync(req, env, code, headers) {
  if (!env.SYNC) return json(501, { error: { message: 'Sync storage is not configured (bind a KV namespace named SYNC)' } }, headers);
  const key = 'u:' + await sha256hex(code);
  const cur = await env.SYNC.get(key, 'json');
  if (req.method === 'GET') {
    if (!cur) return json(404, { error: { message: 'Nothing stored yet' } }, headers);
    return json(200, cur, headers);
  }
  const max = Number(env.SYNC_MAX_BYTES) || 5000000;
  const raw = await req.text();
  if (raw.length > max) return json(413, { error: { message: 'Backup too large' } }, headers);
  let body;
  try { body = JSON.parse(raw); } catch { return json(400, { error: { message: 'Invalid JSON' } }, headers); }
  if (!body || typeof body !== 'object' || !body.blob || typeof body.blob !== 'object' || body.blob.format !== 'cert-terminal-backup' || body.blob.enc !== 'aes-gcm-pbkdf2')
    return json(400, { error: { message: 'Only encrypted backups are accepted' } }, headers);
  const curRev = cur ? cur.rev : 0;
  if (body.expectRev !== curRev) return json(409, { rev: curRev, updatedAt: cur ? cur.updatedAt : null, error: { message: 'Stale revision' } }, headers);
  const next = { rev: curRev + 1, updatedAt: new Date().toISOString(), blob: body.blob };
  await env.SYNC.put(key, JSON.stringify(next));
  return json(200, { rev: next.rev, updatedAt: next.updatedAt }, headers);
}

export default {
  async fetch(req, env) {
    const origin = req.headers.get('Origin') || '';
    const c = cors(origin, env);
    if (req.method === 'OPTIONS') return new Response(null, { status: c.ok ? 204 : 403, headers: c.headers });
    if (!c.ok) return json(403, { error: { message: 'Origin not allowed' } }, c.headers);

    const url = new URL(req.url);
    const isSync = url.pathname.endsWith('/sync') && (req.method === 'GET' || req.method === 'PUT');
    if (!isSync && (req.method !== 'POST' || !url.pathname.endsWith('/chat/completions')))
      return json(404, { error: { message: 'Not found' } }, c.headers);

    const given = (req.headers.get('Authorization') || '').replace(/^Bearer\s+/i, '');
    const code = csv(env.ACCESS_CODES).find(x => timingSafeEqual(x, given));
    if (!given || !code) return json(401, { error: { message: 'Invalid access code' } }, c.headers);
    if (!isSync && !env.UPSTREAM_KEY) return json(500, { error: { message: 'Proxy is missing UPSTREAM_KEY' } }, c.headers);

    if (rateLimited(code, Number(env.RATE_PER_MIN) || 20))
      return json(429, { error: { message: 'Too many requests, slow down' } }, c.headers);

    if (isSync) return handleSync(req, env, code, c.headers);

    const maxBody = Number(env.MAX_BODY_BYTES) || 60000;
    const raw = await req.text();
    if (raw.length > maxBody) return json(413, { error: { message: 'Request too large' } }, c.headers);

    let body;
    try { body = JSON.parse(raw); } catch { return json(400, { error: { message: 'Invalid JSON' } }, c.headers); }
    const models = csv(env.ALLOWED_MODELS);
    if (models.length && !models.includes(body.model))
      return json(400, { error: { message: 'Model not allowed. Allowed: ' + models.join(', ') } }, c.headers);
    const cap = Number(env.MAX_TOKENS) || 4096;
    for (const k of ['max_tokens', 'max_completion_tokens']) if (body[k] && body[k] > cap) body[k] = cap;
    if (!body.max_tokens && !body.max_completion_tokens) body.max_tokens = cap;
    delete body.stream; // the app does not stream; keeps accounting simple

    const base = String(env.UPSTREAM_BASE || 'https://api.openai.com/v1').replace(/\/+$/, '');
    let up;
    try {
      up = await fetch(base + '/chat/completions', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + env.UPSTREAM_KEY },
        body: JSON.stringify(body),
      });
    } catch {
      return json(502, { error: { message: 'Upstream unreachable' } }, c.headers);
    }
    // pass the upstream status/body through but never leak upstream headers
    return new Response(await up.text(), { status: up.status, headers: { 'Content-Type': 'application/json', ...c.headers } });
  },
};
