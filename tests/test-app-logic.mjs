// Behaviour tests for the pure logic in js/*.js (SRS, streaks, XP ranks, state migration,
// markdown escaping, subnet math, PBQ scoring, pack import). Run: node tests/test-app-logic.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { load } from './harness.mjs';

const j = x => JSON.parse(JSON.stringify(x)); // strip vm-realm prototypes for deep equality

/* ---------- dates ---------- */
test('addDays crosses month, year and leap-day boundaries', () => {
  const t = load();
  assert.equal(t.addDays('2026-01-31', 1), '2026-02-01');
  assert.equal(t.addDays('2026-12-31', 1), '2027-01-01');
  assert.equal(t.addDays('2028-02-28', 1), '2028-02-29');
  assert.equal(t.addDays('2026-03-01', -1), '2026-02-28');
});
test('dayNum is stable across a DST change (no off-by-one gap)', () => {
  const t = load();
  assert.equal(t.dayNum('2026-03-30') - t.dayNum('2026-03-28'), 2);
  assert.equal(t.dayNum('2026-11-02') - t.dayNum('2026-10-31'), 2);
  assert.equal(t.dayNum('2027-01-01') - t.dayNum('2026-01-01'), 365);
});

/* ---------- escaping / markdown ---------- */
test('esc neutralises HTML metacharacters and null-ish values', () => {
  const t = load();
  assert.equal(t.esc('<img src=x onerror="a()">&\''), '&lt;img src=x onerror=&quot;a()&quot;&gt;&amp;&#39;');
  assert.equal(t.esc(null), '');
  assert.equal(t.esc(undefined), '');
});
test('md never emits raw tags from hostile AI text', () => {
  const t = load();
  for (const evil of ['<script>alert(1)</script>', '**<img src=x onerror=alert(1)>**', '`<b onmouseover=x>`', '- <iframe src=javascript:1>', '```\n<script>x</script>\n```', '# <svg onload=x>']) {
    const out = t.md(evil);
    const stripped = out.replace(/<\/?(b|code|li|ul|pre|br)( class="[a-z ]+")?>/g, '');
    assert.ok(!/<[a-z!]/i.test(stripped), `raw tag leaked for ${JSON.stringify(evil)} -> ${out}`);
  }
});
test('md renders bold, code, headings and lists', () => {
  const t = load();
  assert.match(t.md('**hi**'), /<b>hi<\/b>/);
  assert.match(t.md('use `ls`'), /<code>ls<\/code>/);
  assert.match(t.md('- a\n- b'), /<ul class="md"><li>a<\/li><li>b<\/li><\/ul>/);
});
test('hash is deterministic and distinguishes different text', () => {
  const t = load();
  assert.equal(t.hash('abc'), t.hash('abc'));
  assert.notEqual(t.hash('abc'), t.hash('abd'));
  assert.match(t.hash('x'), /^q[0-9a-z]+$/);
});

/* ---------- spaced repetition ---------- */
function withSession(t) { t.app.session = { active: true, graduated: 0 }; return t.app; }

test('srAdd schedules a new miss for tomorrow in box 0', () => {
  const t = load({ today: '2026-03-10T12:00:00' });
  const a = t.app;
  a.srAdd('mcq', { question: 'Q1?' }, 'Threats');
  const it = Object.values(a.state.sr)[0];
  assert.equal(it.box, 0); assert.equal(it.due, '2026-03-11'); assert.equal(it.miss, 1);
});
test('srAdd on an existing item resets the box and bumps miss count', () => {
  const t = load({ today: '2026-03-10T12:00:00' });
  const a = t.app;
  a.srAdd('mcq', { question: 'Q1?' }, 'Threats');
  const id = Object.keys(a.state.sr)[0];
  a.state.sr[id].box = 3;
  a.srAdd('mcq', { question: 'Q1?' }, 'Threats');
  assert.equal(a.state.sr[id].box, 0); assert.equal(a.state.sr[id].miss, 2);
});
test('srResult climbs the Leitner intervals then graduates and removes the card', () => {
  const t = load({ today: '2026-03-10T12:00:00' });
  const a = withSession(t);
  a.srAdd('mcq', { question: 'Q1?' }, 'Threats');
  const id = Object.keys(a.state.sr)[0];
  const seen = [];
  for (let i = 0; i < t.SR_INT.length - 1; i++) { a.srResult(id, true); seen.push(a.state.sr[id].due); }
  assert.deepEqual(j(seen), j(t.SR_INT.slice(1).map(n => t.addDays('2026-03-10', n))));
  a.srResult(id, true);
  assert.equal(a.state.sr[id], undefined);
  assert.equal(a.state.graduated, 1); assert.equal(a.session.graduated, 1);
});
test('srResult wrong answer drops back to box 0 due tomorrow', () => {
  const t = load({ today: '2026-03-10T12:00:00' });
  const a = withSession(t);
  a.srAdd('mcq', { question: 'Q1?' }, 'Threats');
  const id = Object.keys(a.state.sr)[0];
  a.srResult(id, true); a.srResult(id, true);
  a.srResult(id, false);
  assert.equal(a.state.sr[id].box, 0); assert.equal(a.state.sr[id].due, '2026-03-11');
});
test('srResult ignores unknown ids', () => {
  const t = load(); assert.doesNotThrow(() => withSession(t).srResult('nope', true));
});

/* ---------- streaks ---------- */
function streakAt(today, s) {
  const t = load({ today });
  Object.assign(t.app.state, s);
  t.app.streakCheck();
  return t.app.state;
}
test('streak is kept when last active was yesterday or today', () => {
  assert.equal(streakAt('2026-03-10T09:00:00', { streak: 5, lastActive: '2026-03-09' }).streak, 5);
  assert.equal(streakAt('2026-03-10T09:00:00', { streak: 5, lastActive: '2026-03-10' }).streak, 5);
});
test('one missed day consumes a freeze and protects the streak', () => {
  const s = streakAt('2026-03-10T09:00:00', { streak: 5, lastActive: '2026-03-08', freezes: 1 });
  assert.equal(s.streak, 5); assert.equal(s.freezes, 0); assert.equal(s.lastActive, '2026-03-09');
});
test('missing more days than freezes resets the streak', () => {
  const s = streakAt('2026-03-10T09:00:00', { streak: 5, lastActive: '2026-03-05', freezes: 1 });
  assert.equal(s.streak, 0);
});
test('no freezes and a gap resets the streak', () => {
  assert.equal(streakAt('2026-03-10T09:00:00', { streak: 9, lastActive: '2026-03-01', freezes: 0 }).streak, 0);
});
test('streak check works across a month boundary', () => {
  const s = streakAt('2026-03-01T09:00:00', { streak: 3, lastActive: '2026-02-28', freezes: 0 });
  assert.equal(s.streak, 3);
});

/* ---------- ranks ---------- */
test('rankInfo picks the right rank at thresholds and reports progress', () => {
  const t = load();
  const at = xp => { t.app.state.xp = xp; return t.app.rankInfo(); };
  assert.equal(at(0).name, 'Script Kiddie');
  assert.equal(at(499).name, 'Script Kiddie');
  assert.equal(at(500).name, 'Junior Analyst');
  assert.equal(at(1000).pct, 50);
  const top = t.RANKS[t.RANKS.length - 1];
  assert.equal(at(top.t + 1e6).name, top.n); assert.equal(at(top.t + 1e6).pct, 100);
});
test('RANKS thresholds strictly increase', () => {
  const t = load();
  for (let i = 1; i < t.RANKS.length; i++) assert.ok(t.RANKS[i].t > t.RANKS[i - 1].t);
});

/* ---------- state load / save / migration ---------- */
test('fresh start gives the default state', () => {
  const t = load(); t.app.loadState();
  assert.deepEqual(j(t.app.state), j(t.DEFAULT_STATE()));
});
test('corrupt saved state falls back to defaults instead of throwing', () => {
  const t = load({ storage: { certTerminalState: '{not json' } });
  assert.doesNotThrow(() => t.app.loadState());
  assert.equal(t.app.state.v, 3);
});
test('v2 state migrates, renaming domains and keeping xp/streak/key', () => {
  const old = { v: 2, xp: 700, streak: 4, lastActive: '2026-03-09', freezeTokens: 2, apiKey: 'k', hasSeenWelcome: true, domains: { Threats: { c: 1, t: 2 } } };
  const t = load({ storage: { certTerminalState: JSON.stringify(old) } });
  t.app.loadState();
  const s = t.app.state;
  assert.equal(s.v, 3); assert.equal(s.xp, 700); assert.equal(s.streak, 4); assert.equal(s.bestStreak, 4);
  assert.equal(s.freezes, 2); assert.equal(s.apiKey, 'k'); assert.equal(s.seenWelcome, true);
  assert.ok(s.sr && s.qs && s.packQ, 'new fields come from defaults');
});
test('v3 state keeps saved values and fills newly added fields', () => {
  const saved = { v: 3, xp: 42, ptr: { Mixed: 7 } };
  const t = load({ storage: { certTerminalState: JSON.stringify(saved) } });
  t.app.loadState();
  assert.equal(t.app.state.xp, 42);
  assert.equal(t.app.state.ptr.Mixed, 7);
  assert.equal(t.app.state.ptr['Security+'], 0, 'ptr defaults merged');
  assert.deepEqual(j(t.app.state.sync), j(t.DEFAULT_STATE().sync));
});
test('save round-trips through localStorage', () => {
  const t = load(); t.app.state.xp = 123; t.app.save();
  const t2 = load({ storage: Object.fromEntries(t.store) }); t2.app.loadState();
  assert.equal(t2.app.state.xp, 123);
});
test('save strips API keys when "remember key" is off, and keeps them when on', () => {
  const t = load();
  Object.assign(t.app.state, { apiKey: 'SECRET', rememberKey: false, provs: { openai: { key: 'SECRET2', model: 'm' } } });
  t.app.save();
  const off = t.store.get('certTerminalState');
  assert.ok(!off.includes('SECRET')); assert.ok(off.includes('"model":"m"'));
  t.app.state.rememberKey = true; t.app.save();
  assert.ok(t.store.get('certTerminalState').includes('SECRET'));
});
test('save does not throw when storage is full', () => {
  const t = load();
  t.sandbox.localStorage.setItem = () => { throw new Error('QuotaExceededError'); };
  const err = console.error; console.error = () => {};
  try { assert.doesNotThrow(() => t.app.save()); } finally { console.error = err; }
});

/* ---------- subnet math ---------- */
test('mask/cidr helpers', () => {
  const t = load();
  assert.equal(t.cidr2mask(24), '255.255.255.0');
  assert.equal(t.cidr2mask(17), '255.255.128.0');
  assert.equal(t.cidr2mask(30), '255.255.255.252');
  assert.equal(t.cidr2mask(0), '0.0.0.0');
  assert.equal(t.int2ip(t.ip2int('172.16.5.9')), '172.16.5.9');
});
test('subnetInfo known answers incl. /31 and /32 edge cases', () => {
  const t = load();
  assert.deepEqual(j(t.subnetInfo('192.168.1.77', 26)), { network: '192.168.1.64', broadcast: '192.168.1.127', first: '192.168.1.65', last: '192.168.1.126', mask: '255.255.255.192', wildcard: '0.0.0.63', hosts: '62' });
  assert.equal(t.subnetInfo('10.1.2.3', 8).network, '10.0.0.0');
  assert.equal(t.subnetInfo('10.0.0.5', 31).hosts, '2');
  assert.equal(t.subnetInfo('10.0.0.5', 32).hosts, '1');
  assert.equal(t.subnetInfo('300.1.1.1', 24), null);
  assert.equal(t.subnetInfo('10.0.0.1', 33), null);
});
test('subnetQuestion answers are self-consistent over many random draws', () => {
  const t = load();
  for (let i = 0; i < 400; i++) {
    const q = t.subnetQuestion();
    assert.ok(q.prompt && q.accept.length === 1);
    const m = q.prompt.match(/(\d+\.\d+\.\d+\.\d+)\/(\d+)/);
    if (!m) continue;
    const info = t.subnetInfo(m[1], +m[2]);
    const want = /NETWORK/.test(q.prompt) ? info.network : /BROADCAST/.test(q.prompt) ? info.broadcast : /FIRST/.test(q.prompt) ? info.first : /LAST/.test(q.prompt) ? info.last : null;
    if (want === null) continue; // 'how many subnets' style prompt, covered by explain text
    assert.equal(q.accept[0], want, q.prompt);
  }
});
test('genSubnet is deterministic for a fixed rng and always includes network', () => {
  const t = load();
  const mk = () => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
  assert.deepEqual(j(t.genSubnet(mk())), j(t.genSubnet(mk())));
  for (let i = 0; i < 100; i++) { const g = t.genSubnet(); assert.ok(g.fields.includes('network')); assert.ok(t.subnetInfo(g.ip, g.prefix)); }
});

/* ---------- PBQ scoring / firewall ---------- */
test('fwEval is first-match-wins with default deny', () => {
  const t = load();
  const p = { src: 'Internet', dst: 'Web', proto: 'tcp', port: '443' };
  assert.equal(t.fwEval([], p), 'deny');
  assert.equal(t.fwEval([{ src: 'any', dst: 'any', proto: 'any', port: 'any', act: 'deny' }, { src: 'Internet', dst: 'Web', proto: 'tcp', port: '443', act: 'allow' }], p), 'deny');
  assert.equal(t.fwEval([null, { src: 'Internet', dst: 'Web', proto: 'tcp', port: '443', act: 'allow' }], p), 'allow');
});
test('pbqScore: match full/partial credit, partial never reaches 1', () => {
  const t = load();
  const q = { kind: 'match', items: ['a', 'b'], choices: ['x', 'y'], answer: [0, 1] };
  assert.equal(t.pbqScore(q, [0, 1]).score, 1);
  assert.equal(t.pbqScore(q, [0, 0]).score, 0.5);
  assert.equal(t.pbqScore(q, null).score, 0);
});
test('pbqScore: order uses positions', () => {
  const t = load();
  const q = { kind: 'order', items: ['A', 'B', 'C'] };
  assert.equal(t.pbqScore(q, [0, 1, 2]).score, 1);
  assert.ok(t.pbqScore(q, [1, 0, 2]).score < 1);
  assert.equal(t.pbqScore(q, undefined).score, 0);
});
test('pbqScore: subnet accepts commas in hosts and equivalent IP text', () => {
  const t = load();
  const q = { kind: 'subnet', ip: '10.0.0.77', prefix: 22, fields: ['network', 'hosts'] };
  assert.equal(t.pbqScore(q, { network: ' 10.0.0.0 ', hosts: '1,022' }).score, 1);
  assert.ok(t.pbqScore(q, { network: '10.0.0.1', hosts: '1022' }).score < 1);
});
test('pbqScore: firewall question', () => {
  const t = load();
  const q = { kind: 'fw', packets: [
    { src: 'Internet', dst: 'Web', proto: 'tcp', port: '443', expect: 'allow' },
    { src: 'Internet', dst: 'Web', proto: 'tcp', port: '80', expect: 'deny' }] };
  assert.equal(t.pbqScore(q, [{ src: 'Internet', dst: 'Web', proto: 'tcp', port: '443', act: 'allow' }]).score, 1);
  assert.equal(t.pbqScore(q, [{ src: 'any', dst: 'any', proto: 'any', port: 'any', act: 'allow' }]).score, 0.5);
});
test('validatePbq rejects malformed entries', () => {
  const t = load();
  assert.throws(() => t.validatePbq(null));
  assert.throws(() => t.validatePbq({ kind: 'match', domain: '', title: 't' }));
});

/* ---------- allocation / ai helpers ---------- */
test('allocByWeight always sums to the requested count', () => {
  const t = load();
  for (let n = 1; n <= 40; n++) {
    const a = t.allocByWeight([{ w: 12 }, { w: 22 }, { w: 18 }, { w: 28 }, { w: 20 }], n);
    assert.equal(a.reduce((x, y) => x + y, 0), n);
    assert.ok(a.every(x => x >= 0));
  }
});
test('parseJsonLoose handles fences, prose wrappers and failure', () => {
  const t = load();
  assert.deepEqual(j(t.parseJsonLoose('```json\n{"a":1}\n```')), { a: 1 });
  assert.deepEqual(j(t.parseJsonLoose('Sure! Here you go: {"a":[1,2]} hope it helps')), { a: [1, 2] });
  assert.throws(() => t.parseJsonLoose('no json here'), /valid JSON/);
});
test('cleanMCQ validates AI output and keeps the correct answer after shuffling', () => {
  const t = load();
  assert.throws(() => t.cleanMCQ({ question: 'q', options: ['a'], correctIndex: 0, correctExplanation: 'e' }));
  assert.throws(() => t.cleanMCQ({ question: 'q', options: ['a', 'b'], correctIndex: 5, correctExplanation: 'e' }));
  for (let i = 0; i < 50; i++) {
    const q = t.cleanMCQ({ question: 'q', options: ['right', 'w1', 'w2', 'w3'], correctIndex: 0, correctExplanation: 'e', wrongExplanations: ['', 'x1', 'x2', 'x3'] }, 'Threats');
    assert.equal(q.options[q.correctIndex], 'right');
    assert.equal(q.wrongExplanations[q.options.indexOf('w2')], 'x2');
  }
});

/* ---------- CSV + pack import ---------- */
test('parseCSV handles quotes, embedded commas/newlines, CRLF and BOM', () => {
  const t = load();
  assert.deepEqual(j(t.parseCSV('a,b\r\n"x, y","he said ""hi"""\n"l1\nl2",z')), [['a', 'b'], ['x, y', 'he said "hi"'], ['l1\nl2', 'z']]);
  assert.deepEqual(j(t.parseCSV('﻿h1,h2\n1,2')), [['h1', 'h2'], ['1', '2']], 'a real UTF-8 BOM must not stay in the first header');
});
test('packParse imports valid CSV mcq rows and reports bad ones', () => {
  const t = load();
  const csv = 'track,domain,question,a,b,c,d,correct,explanation\n' +
    'Security+,Threats,Which attack tampers with DNS to send users to a fake site?,Pharming,Smishing,Vishing,Whaling,A,Pharming tampers with name resolution.\n' +
    'Security+,Threats,Dup options?,x,x,y,z,A,bad because duplicates\n';
  const r = t.packParse(csv, 'my.csv', []);
  assert.equal(r.mcq.length, 1);
  assert.ok(r.errors.length >= 1);
});
test('packParse rejects empty and malformed files', () => {
  const t = load();
  assert.throws(() => t.packParse('', 'x.json', []), /empty/);
  assert.throws(() => t.packParse('{bad', 'x.json', []), /invalid JSON/);
  assert.throws(() => t.packParse('{"a":1}', 'x.json', []), /questions/);
});

/* ---------- IOS command normalisation ---------- */
test('iosNorm expands abbreviations and interface names', () => {
  const t = load();
  assert.equal(t.iosNorm('sh run'), t.iosNorm('show running-config'), 'sh run == show running-config');
  assert.equal(t.iosNorm('int gi0/1'), t.iosNorm('interface GigabitEthernet0/1'));
  assert.equal(t.iosNorm('  EN  '), 'enable');
});

/* ---------- shipped content bundle vs the app's own importer ---------- */
import fs from 'node:fs';
test('every curated question in content/ is accepted by the app importer (none silently rejected)', () => {
  const t = load();
  const manifest = JSON.parse(fs.readFileSync(new URL('../content/manifest.json', import.meta.url), 'utf8'));
  assert.ok(manifest.files.length >= 4);
  for (const file of manifest.files) {
    const bundle = JSON.parse(fs.readFileSync(new URL('../content/' + file, import.meta.url), 'utf8'));
    const code = Object.keys(bundle.exams)[0];
    const qs = bundle.questions.filter(q => !Array.isArray(q.exams) || q.exams.includes(code));
    const p = t.packParse(JSON.stringify({ name: bundle.id, track: bundle.cert, questions: qs }), bundle.id, []);
    assert.deepEqual(j(p.errors), [], `${file} rejected rows: ` + JSON.stringify(p.errors.slice(0, 3)));
    assert.equal(p.mcq.length, qs.length, file);
  }
});

/* ---------- inline-handler removal / event delegation ---------- */
import { scriptFiles } from './harness.mjs';
const SRC = ['index.html', ...scriptFiles()].map(f => [f, fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8')]);

test('no inline on*= handlers remain (required for a strict CSP)', () => {
  for (const [f, s] of SRC) {
    const m = s.match(/\son(click|input|change|keydown|keyup|submit|load|error|focus|blur|mouse\w+)\s*=/);
    assert.equal(m, null, `${f} still has an inline handler: ${m && m[0]}`);
  }
});
test('every data-click/input/change/keydown expression parses and calls a real app method', () => {
  const t = load();
  let seen = 0;
  for (const [f, s] of SRC) {
    for (const m of s.matchAll(/data-(?:click|input|change|keydown)="([^"]*)"/g)) {
      const expr = m[1].replace(/\$\{[^}]*\}/g, '1');
      let calls;
      assert.doesNotThrow(() => { calls = t.parseCalls(expr); }, `${f}: cannot parse ${expr}`);
      for (const c of calls) if (c.onApp) assert.equal(typeof t.app[c.fn], 'function', `${f}: app.${c.fn} does not exist (${expr})`);
      seen++;
    }
  }
  assert.ok(seen > 90, 'expected to find the ~100 handlers, found ' + seen);
});
test('parseCalls rejects anything that is not a plain call (no code execution)', () => {
  const t = load();
  for (const bad of ['alert(1)//', 'app.x(); fetch("//e")', 'app.x(this.constructor)', 'app.x(window)', 'app.x(1+1)', 'x=1', 'app.x(`a`)', 'app.x(function(){})']) {
    const run = () => { const cs = t.parseCalls(bad); return cs; };
    let ok = true;
    try { const cs = run(); ok = cs.every(c => c.onApp || c.fn === 'preventDefault' || c.fn === 'speak'); if (bad.includes('fetch') || bad.startsWith('alert')) ok = false; } catch { ok = false; }
    assert.equal(ok, false, 'accepted: ' + bad);
  }
});

function fakeTree(attrs) { // returns [root, ..., leaf] linked by parentElement
  let parent = null; const nodes = [];
  for (const a of attrs) { const n = { nodeType: 1, parentElement: parent, value: 'v', textContent: 'txt', dataset: { t: 'T' }, hasAttribute: k => k in a, getAttribute: k => a[k] }; nodes.push(n); parent = n; }
  return nodes;
}
function fakeEvent(target, type, extra = {}) { const ev = { type, target, cancelBubble: false, key: '', shiftKey: false, stopped: 0, defaultPrevented: false, preventDefault() { ev.defaultPrevented = true; }, stopPropagation() { ev.cancelBubble = true; }, stopImmediatePropagation() { ev.stopped++; }, ...extra }; return ev; }

test('dispatcher calls handlers inner-to-outer with this/event/literal args', () => {
  const t = load(); const log = [];
  t.app.hit = (...a) => log.push(['hit', ...a.map(x => (x && x.nodeType ? 'EL' : x))]);
  t.app.outer = v => log.push(['outer', v]);
  const [outer, inner] = fakeTree([{ 'data-click': "app.outer('o')" }, { 'data-click': "app.hit(3,-1,'id',true,this.value,this.dataset.t,this,event)" }]);
  t.dispatchEvent_(fakeEvent(inner, 'click'));
  assert.deepEqual(log.map(r => r.map(x => (x && typeof x === 'object' ? 'EV' : x))), [['hit', 3, -1, 'id', true, 'v', 'T', 'EL', 'EV'], ['outer', 'o']]);
});
test('dispatcher honours stopPropagation like a native handler', () => {
  const t = load(); const log = [];
  t.app.inner = (e) => { log.push('inner'); e.stopPropagation(); };
  t.app.outer = () => log.push('outer');
  const [, inner] = fakeTree([{ 'data-click': 'app.outer()' }, { 'data-click': 'app.inner(event)' }]);
  const ev = fakeEvent(inner, 'click'); t.dispatchEvent_(ev);
  assert.deepEqual(log, ['inner']); assert.equal(ev.stopped, 1, 'other document listeners are suppressed too');
});
test('keydown filters: only the configured key, and shift can be excluded', () => {
  const t = load(); let n = 0; t.app.send = () => n++;
  const [el] = fakeTree([{ 'data-keydown': 'event.preventDefault();app.send()', 'data-key': 'Enter', 'data-key-shift': 'no' }]);
  t.dispatchEvent_(fakeEvent(el, 'keydown', { key: 'a' }));
  t.dispatchEvent_(fakeEvent(el, 'keydown', { key: 'Enter', shiftKey: true }));
  assert.equal(n, 0);
  const ev = fakeEvent(el, 'keydown', { key: 'Enter' }); t.dispatchEvent_(ev);
  assert.equal(n, 1); assert.equal(ev.defaultPrevented, true);
});
test('a failing or unknown handler is logged, never thrown into the page', () => {
  const t = load(); const err = console.error; console.error = () => {};
  try {
    const [el] = fakeTree([{ 'data-click': 'app.doesNotExist()' }]);
    assert.doesNotThrow(() => t.dispatchEvent_(fakeEvent(el, 'click')));
    const [el2] = fakeTree([{ 'data-click': 'app.rankInfo(' }]);
    assert.doesNotThrow(() => t.dispatchEvent_(fakeEvent(el2, 'click')));
  } finally { console.error = err; }
});

test('index.html ships a Content-Security-Policy that forbids inline scripts, plugins and base-tag hijacking', () => {
  const html = SRC[0][1];
  const m = html.match(/http-equiv="Content-Security-Policy"\s+content="([^"]+)"/);
  assert.ok(m, 'CSP meta tag missing');
  const dir = Object.fromEntries(m[1].split(';').map(x => x.trim()).filter(Boolean).map(x => [x.split(/\s+/)[0], x.split(/\s+/).slice(1)]));
  assert.ok(!dir['script-src'].includes("'unsafe-inline'"), "script-src must not allow 'unsafe-inline'");
  assert.ok(!dir['script-src'].includes("'unsafe-eval'"), "script-src must not allow 'unsafe-eval'");
  assert.deepEqual(dir['object-src'], ["'none'"]);
  assert.deepEqual(dir['base-uri'], ["'none'"]);
  assert.ok(!/<script(?![^>]*\ssrc=)[^>]*>/.test(html), 'index.html contains an inline <script>');
});


/* ---------- Security+ V7 / V8 objective mapping ---------- */
test('Security+ questions load with each exam version\'s own domain and objective ids', () => {
  const bundle = JSON.parse(fs.readFileSync(new URL('../content/security-plus.json', import.meta.url), 'utf8'));
  const load7 = ver => {
    const t = load();
    t.app.state.secVer = ver; t.applySecVer(ver);
    t.app.content = { files: [{ id: 'security-plus', cert: 'Security+', rev: '', review: '', checked: '', exams: bundle.exams, questions: bundle.questions }], errs: [], msg: '', loaded: true };
    t.app.rebuildContent();
    return t.MCQ_BANK.filter(m => m.cp === 'security-plus');
  };
  const v8 = load7('V8'), v7 = load7('V7');
  assert.equal(v8.length, 306);
  assert.ok(v7.length >= 290 && v7.length < v8.length, 'V7 drops the V8-only AI questions: ' + v7.length);
  // V8 crypto (1.3) is V7 1.4; V8 incident response (4.7) is V7 4.8
  const find = (bank, frag) => bank.find(m => m.q.includes(frag));
  assert.equal(find(v8, 'Which type of encryption uses the same key').ob, '1.3');
  assert.equal(find(v7, 'Which type of encryption uses the same key').ob, '1.4');
  assert.equal(find(v8, 'correct order of the main incident response phases').ob, '4.7');
  assert.equal(find(v7, 'correct order of the main incident response phases').ob, '4.8');
  // V8 AI-threat questions do not apply to V7
  assert.ok(find(v8, 'ignore previous instructions'));
  assert.equal(find(v7, 'ignore previous instructions'), undefined);
});
