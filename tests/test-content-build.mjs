import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { cp, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const project = join(fileURLToPath(new URL('..', import.meta.url)));
const source = join(project, 'content-src');
const python = process.env.PYTHON || 'python';

function runBuild(sourceCopy, output) {
  const script = join(sourceCopy, 'build.py');
  try {
    return { status: 0, output: execFileSync(python, [script, output], { encoding: 'utf8', stdio: 'pipe' }) };
  } catch (error) {
    return {
      status: error.status ?? 1,
      output: `${error.stdout ?? ''}${error.stderr ?? ''}`,
    };
  }
}

async function withSourceCopy(test) {
  const root = await mkdtemp(join(tmpdir(), 'cert-terminal-content-test-'));
  const sourceCopy = join(root, 'content-src');
  const output = join(root, 'bundle');
  await cp(source, sourceCopy, { recursive: true });
  try {
    await test(sourceCopy, output);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
}

await withSourceCopy(async (sourceCopy, output) => {
  const result = runBuild(sourceCopy, output);
  assert.equal(result.status, 0, result.output);
  const manifest = JSON.parse(await readFile(join(output, 'content', 'manifest.json'), 'utf8'));
  const MIN_EXAM = { 'security-plus.json:SY0-801': 300, 'security-plus.json:SY0-701': 280 };
  const MIN = { 'security-plus.json': 300, 'ccna.json': 200, 'aws-ccp.json': 140, 'linux-plus.json': 100 };
  assert.deepEqual([...manifest.files].sort(), Object.keys(MIN).sort(), 'manifest must list every certificate bundle');
  for (const file of manifest.files) {
    const content = JSON.parse(await readFile(join(output, 'content', file), 'utf8'));
    const qs = content.questions;
    assert.ok(qs.length >= MIN[file], `${file}: expected at least ${MIN[file]} curated questions, got ${qs.length}`);
    assert.ok(qs.every(q => q.exams?.length), `${file}: every question names its exam version`);

    // checks run once per exam version, using each question's domain/objective for that version
    for (const [code, exam] of Object.entries(content.exams)) {
      const inExam = qs.filter(q => q.exams.includes(code)).map(q => ({ ...q, ...(q.map?.[code] || {}) }));
      assert.ok(inExam.length >= (MIN_EXAM[`${file}:${code}`] ?? 1), `${file} ${code}: only ${inExam.length} questions`);
      const perObjective = new Map();
      for (const q of inExam) if (q.objective) perObjective.set(q.objective, (perObjective.get(q.objective) || 0) + 1);
      for (const d of exam.domains) for (const o of d.objectives) {
        assert.ok((perObjective.get(o.id) || 0) >= 3, `${file} ${code}: objective ${o.id} has fewer than 3 questions`);
      }
      for (const d of exam.domains) {
        const share = 100 * inExam.filter(q => q.domain === d.short).length / inExam.length;
        assert.ok(Math.abs(share - d.weight) <= 6, `${file} ${code} ${d.short}: ${share.toFixed(1)}% of questions vs ${d.weight}% exam weight`);
      }
    }
    // the correct answer must not sit in one slot
    const slots = [0, 1, 2, 3].map(i => qs.filter(q => q.correctIndex === i).length);
    assert.ok(Math.min(...slots) / qs.length > 0.18, `${file}: correct answers are skewed across slots: ${slots}`);
    // the correct option must not give itself away by being the longest one (a test-taking tell)
    const longest = qs.filter(q => q.options[q.correctIndex].length >= Math.max(...q.options.map(o => o.length))).length;
    assert.ok(longest / qs.length < 0.45, `${file}: the correct option is the longest in ${Math.round(100 * longest / qs.length)}% of questions`);
    // exactly one blank "wrong" explanation per question, at the correct index
    for (const q of qs) {
      assert.equal(q.wrong[q.correctIndex], '', q.question);
      assert.ok(q.wrong.every((w, i) => i === q.correctIndex || w.trim()), `${file}: missing wrong-answer explanation: ${q.question}`);
    }
    // the bundle shipped in content/ must match what the sources build today
    const shipped = JSON.parse(await readFile(join(project, 'content', file), 'utf8'));
    assert.deepEqual(shipped, content, `content/${file} is stale: run python content-src/build.py .`);
  }
  const shippedManifest = JSON.parse(await readFile(join(project, 'content', 'manifest.json'), 'utf8'));
  assert.deepEqual(shippedManifest, manifest, 'content/manifest.json is stale');
});

const cases = [
  ['unknown objective', questions => { questions[0].objective = '9.9'; }],
  ['duplicate question', questions => { questions.push({ ...questions[0] }); }],
  ['duplicate option', questions => { questions[0].options[1] = questions[0].options[0]; }],
  ['unknown exam', questions => { questions[0].exams = ['NO-SUCH-EXAM']; }],
];

for (const [label, mutate] of cases) {
  await withSourceCopy(async (sourceCopy, output) => {
    const path = join(sourceCopy, 'security-plus-questions.json');
    const data = JSON.parse(await readFile(path, 'utf8'));
    mutate(data.questions);
    await writeFile(path, JSON.stringify(data));
    const result = runBuild(sourceCopy, output);
    assert.notEqual(result.status, 0, `${label} was accepted`);
    assert.match(result.output, /questions\[\d+\]/, `${label} did not identify a question`);
  });
}

// a malformed batch file in content-src/questions/ must fail the build, naming the offending question
await withSourceCopy(async (sourceCopy, output) => {
  const path = join(sourceCopy, 'questions', 'threats.json');
  const data = JSON.parse(await readFile(path, 'utf8'));
  data.questions[0].correctIndex = 7;
  await writeFile(path, JSON.stringify(data));
  const result = runBuild(sourceCopy, output);
  assert.notEqual(result.status, 0, 'bad batch file was accepted');
  assert.match(result.output, /correctIndex/);
});

console.log(`Content build tests passed (${cases.length + 2} cases)`);
