// Syntax-checks every script index.html loads, and fails if one is missing, unlisted in the
// service worker's offline shell, or if index.html references no scripts.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { scriptFiles } from './harness.mjs';

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const files = scriptFiles();
if (!files.length) { console.error('index.html loads no js/ scripts'); process.exit(1); }
const sw = fs.readFileSync(path.join(ROOT, 'sw.js'), 'utf8');
let bad = 0;
for (const f of files) {
  const p = path.join(ROOT, f);
  if (!fs.existsSync(p)) { console.error('missing: ' + f); bad++; continue; }
  try { execFileSync(process.execPath, ['--check', p], { stdio: 'pipe' }); } catch (e) { console.error('syntax error in ' + f + '\n' + e.stderr); bad++; }
  if (!sw.includes("'./" + f + "'")) { console.error('not in sw.js SHELL (offline start would break): ' + f); bad++; }
}
const onDisk = fs.readdirSync(path.join(ROOT, 'js')).filter(f => f.endsWith('.js')).map(f => 'js/' + f);
for (const f of onDisk) if (!files.includes(f)) { console.error('js file not loaded by index.html: ' + f); bad++; }
if (bad) process.exit(1);
console.log('Syntax OK: ' + files.length + ' scripts');
