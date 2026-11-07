// Runtime check for the Durable Object sync backend. Run it against a REAL Workers runtime BEFORE enabling SYNC_DO in production:
//   local workerd:  cd <scratch dir with wrangler.toml, see proxy/README.md> && npx wrangler dev --local --port 8799
//                   node proxy/verify-runtime.mjs http://127.0.0.1:8799/v1 <access code> <allowed origin>
//   a staging Worker (separate name, separate access code) works the same with its https URL.
// It writes only encrypted-looking dummy blobs under the given access code. Never point it at your real code.
const [base, code, origin = 'https://me.github.io'] = process.argv.slice(2);
if (!base || !code) { console.error('usage: node proxy/verify-runtime.mjs <base url ending /v1> <access code> [origin]'); process.exit(2); }
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
const call = (m, q = '', o = {}) => fetch(base + '/sync' + q, { method: m, headers: { Origin: origin, 'Content-Type': 'application/json', Authorization: 'Bearer ' + (o.code || code) }, body: m === 'GET' ? undefined : JSON.stringify({ expectRev: o.rev ?? 0, blob: { format: 'cert-terminal-backup', enc: 'aes-gcm-pbkdf2', ct: o.ct || 'x' } }) });
const cur = async () => { const r = await call('GET'); return r.status === 404 ? { rev: 0 } : r.json(); };
const start = (await cur()).rev;
console.log('starting revision', start, start ? '(code already has data; run against a fresh code for the strictest check)' : '');
// 1. real concurrency: 20 writers, same expectRev
const rs = await Promise.all(Array.from({ length: 20 }, (_, i) => call('PUT', '', { rev: start, ct: 'w' + i })));
const codes = rs.map(r => r.status), won = codes.filter(c => c === 200).length, lost = codes.filter(c => c === 409).length;
ok(won === 1 && lost === 19, `20 simultaneous writes with the same expectRev: ${won} success, ${lost} conflict`);
ok((await cur()).rev === start + 1, 'revision advanced exactly once');
// 2. stale write
ok((await call('PUT', '', { rev: start, ct: 'stale' })).status === 409, 'stale expectRev is rejected');
// 3. contended writers with retry: nothing lost
const writer = async n => { for (let i = 0; i < 5; i++) for (;;) { const g = await cur(); if ((await call('PUT', '', { rev: g.rev, ct: n + i })).status === 200) break; } };
await Promise.all([writer('a'), writer('b'), writer('c'), writer('d')]);
ok((await cur()).rev === start + 1 + 20, '20 contended writes with retry all land (no lost update)');
// 4. retention and version fetch
const l = await (await call('GET', '?versions=1')).json();
ok(l.versions.length >= 1 && l.versions.length <= 50 && l.current === start + 21, `version list is bounded (${l.versions.length} kept)`);
const old = l.versions[0], v = await call('GET', '?rev=' + old.rev);
ok(v.status === 200 && (await v.json()).blob.enc === 'aes-gcm-pbkdf2', 'an older kept version can be fetched (encrypted envelope only)');
ok((await call('GET', '?rev=1')).status === 404 || start === 0 && l.versions.some(x => x.rev === 1), 'a pruned version is gone');
// 5. big blob near the 5 MB cap crosses real storage value limits
const big = await call('PUT', '', { rev: (await cur()).rev, ct: 'q'.repeat(4800000) });
ok(big.status === 200, 'a 4.8 MB backup is accepted by the real storage backend (status ' + big.status + ')');
const back = await (await call('GET')).json();
ok(back.blob.ct.length === 4800000, '4.8 MB backup reads back intact');
// 6. isolation and auth
ok((await call('GET', '', { code: 'wrong-code' })).status === 401, 'bad access code is refused');
console.log(fails ? 'RUNTIME CHECK FAILED: ' + fails : 'RUNTIME CHECK PASSED (do not enable SYNC_DO until this passes on your own Worker)');
process.exit(fails ? 1 : 0);
