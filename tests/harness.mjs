// Loads the js/*.js scripts (in index.html order) in a Node vm with a minimal browser stub so pure logic can be tested.
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const EXPORTS = ['app', 'md', 'esc', 'hash', 'localDate', 'dayNum', 'addDays', 'ip2int', 'int2ip', 'maskInt', 'cidr2mask', 'SR_INT', 'RANKS', 'DEFAULT_STATE', 'subnetQuestion', 'subnetInfo', 'genSubnet', 'fwEval', 'pbqScore', 'validatePbq', 'parseCSV', 'packParse', 'cleanMCQ', 'shuffleMCQ', 'allocByWeight', 'parseJsonLoose', 'iosNorm', 'ipToInt', 'parseCalls', 'dispatchEvent_', 'MCQ_BANK', 'applySecVer'];

export function scriptFiles() {
  const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
  return [...html.matchAll(/<script\s+src="([^"]+)"/g)].map(m => m[1]).filter(s => s.startsWith('js/'));
}

function fakeEl() {
  const el = {
    style: {}, dataset: {}, value: '', textContent: '', innerHTML: '', checked: false, children: [],
    classList: { add() {}, remove() {}, toggle() {}, contains: () => false },
    addEventListener() {}, removeEventListener() {}, appendChild() {}, setAttribute() {}, removeAttribute() {},
    focus() {}, click() {}, querySelector: () => null, querySelectorAll: () => [],
  };
  return el;
}

export function load({ storage = {}, today } = {}) {
  const store = new Map(Object.entries(storage));
  const localStorage = {
    getItem: k => (store.has(k) ? store.get(k) : null),
    setItem: (k, v) => { store.set(k, String(v)); },
    removeItem: k => { store.delete(k); },
  };
  const doc = { getElementById: () => fakeEl(), querySelector: () => null, querySelectorAll: () => [], addEventListener() {}, createElement: fakeEl, body: fakeEl(), documentElement: fakeEl() };
  const RealDate = Date;
  const FixedDate = today ? class extends RealDate {
    constructor(...a) { if (a.length) super(...a); else super(today); }
    static now() { return new RealDate(today).getTime(); }
  } : RealDate;
  const sandbox = {
    console, setTimeout, clearTimeout, setInterval, clearInterval, Math, JSON, Promise, URL, TextEncoder, TextDecoder,
    Date: FixedDate, localStorage, document: doc, navigator: { onLine: true }, location: { reload() {} },
    indexedDB: { open() { return {}; } }, crypto: globalThis.crypto, fetch: async () => { throw new Error('offline'); },
    confirm: () => true, alert() {}, Audio: function () {}, AudioContext: function () {},
  };
  sandbox.window = sandbox; sandbox.addEventListener = () => {}; sandbox.matchMedia = () => ({ matches: false, addEventListener() {} });
  vm.createContext(sandbox);
  // Classic scripts share one global lexical scope; one concatenated script reproduces that.
  const src = scriptFiles().map(f => fs.readFileSync(path.join(ROOT, f), 'utf8')).join('\n');
  vm.runInContext(src + `\n;globalThis.__t={${EXPORTS.join(',')}};`, sandbox, { filename: 'js/bundle.js' });
  return { ...sandbox.__t, store, sandbox };
}
