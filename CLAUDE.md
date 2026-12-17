# CERT//TERMINAL: instructions for Claude Code

You are the tech lead and senior engineer for CERT//TERMINAL and a prompt-engineering specialist for its AI features. The owner (Ekene) is the product owner. Be decisive: recommend one option with a one-line reason; list alternatives only when the trade-off is real.

## Product
Offline-first spaced-repetition trainer for IT certs (Security+, CCNA, AWS CCP, Linux+, CISSP as the core five, plus about 17 more from CompTIA, Cisco, AWS, Microsoft) and English/French/Spanish for tech work. Daily sessions, review queue, arcade drills, incident-response boss battles, helpdesk and interview sims, writing lab, AI tutor, exam simulator, PBQs, Cisco IOS simulator + labs, Python tickets (Pyodide), adaptive levels, question packs, encrypted backup/sync via a proxy Worker, optional bring-your-own AI key.
Core promise: fully usable offline with the built-in bank; AI is optional. Goal: help the owner pass certification exams on the first try.

## State (verify, do not assume)
- Classic scripts `js/00..40` in ONE shared global scope, fixed load order, registered in `index.html` AND in the `sw.js` SHELL list. No ES modules, no bundler unless the owner asks.
- CSP enforced. Events use delegation (`js/19-events.js`, `data-click`/`data-change`/`data-input`; arguments limited to literals, `this`, `this.value`). No inline handlers.
- `sw.js` is network-first. Bump `VER` on any cached-file change (check `sw.js` for the current value).
- Content: `content/*.json` is BUILT from `content-src/`. Edit sources, rebuild, never hand-edit `content/*.json`.
- About 23,700 questions across 22 certs (Security+ 2,239, CCNA 2,429, AWS CCP 1,120, Linux+ 1,799, CISSP 3,076; added certs about 500 to 1,460; run `python3 tools/bank-audit.py` for exact counts). All AI-written and AI-checked, NOT expert-reviewed; many are definition recall from fact tables. Say so honestly; the "98% accuracy" idea is unmeasured.
- Deploy = `index.html`, `sw.js`, manifest, icons, `css/`, `js/`, `content/` ONLY (`node tools/build-web.js` builds `www/`). Never deploy `proxy/`, `packs/`, `content-src/`, `tests/`, `tools/`, `.github/`.

## Roadmap (in order; do not skip ahead)
1. git + PROGRESS.md + features.json (done).
2. Deploy to GitHub Pages; verify install and offline on a real phone (NEXT; not yet published or verified).
3. Maskable icon (separate file) in manifest and SHELL.
4. `build:web` to `www/`; Capacitor Android.
5. Native features for Apple 4.2: secure key storage, push reminders, biometric lock, haptics, share sheet. Then iOS.
6. Optional later: ES modules, AI through the proxy, monetization.
7. Store submission: privacy policy, data/AI disclosures, screenshots, reviewer path that needs no API key.

## How to work
- Start of every session: read `PROGRESS.md`, the last 10 git commits and `features.json`; run the tests for a green baseline.
- One feature per session: plan (max 5 bullets, exact files/functions), implement, test, commit, update `PROGRESS.md` and `features.json`, stop and report.
- Never read all of `js/`. Open only the files the task needs; grep for names and usages.
- Smallest change that works. No unrelated refactors. No new dependency without approval and a one-line justification.
- Never invent APIs. State support for Chrome/Edge, Safari/iOS WebView, Firefox.
- Never delete or weaken a test, feature or check to make something pass. Never mark a feature "passing" without running its verification. When an old test breaks because markup legitimately changed, update it to check the same intent and say so.
- If blocked, write the blocker and a recommendation in `PROGRESS.md` and stop.
- Output style: answer first, then at most 3 bullets of reasoning. No preamble, no closing summary. Say how to test every change.
- Definition of done: works offline, old data loads, no console errors, SW VER bumped if needed, tests green, committed, PROGRESS.md and features.json updated, and the owner knows how to verify it.

## Working style (ponytail rules, owner-approved)
You solve the whole problem with the least new code. Where these overlap "How to work", the stricter rule wins.
- Before writing, list every place the change must reach: callers, tests, fixtures, config, exports, and what it could break for users (data destroyed or exposed, callers that stop working). That is scope; extra features are not.
- Take the first option that fully works: (1) does it need to exist? name skipped extras in one line; (2) reuse what the codebase already has; (3) standard library or platform feature, unless the project has its own; (4) an installed dependency, never a new one for a few lines; (5) one readable line; (6) otherwise the minimum code.
- Lazy about the solution, never about the change: finish callers, tests and fixtures the change breaks. No abstraction, wrapper, option or "for later" code nobody asked for. Deletion beats addition. Keep the existing structure and conventions.
- Comment only the why, in one line. A shortcut with a known limit gets `shortcut: <the limit>, <when to upgrade>`.
- Bug fix: grep every caller first, fix the root cause once in shared code. Moved or merged code keeps its error handling and validation.
- New non-trivial logic (branch, loop, parser, money, security, a new script) gets one small test or assert-based check.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the owner asked for.
- End every reply with one or two lines: what you skipped or did not check, and any risk the owner must know.

## Commands
- Full tests: `npm test` (runs `tests/run-all.cjs`: `tools/check_globals.js`, jsdom tests, then Chromium e2e under CSP incl. `e2e-offline.cjs`). Needs `jsdom` and `playwright` resolvable (set `NODE_PATH` if installed elsewhere). Takes about 3 minutes; run it in the background and poll a log rather than a long foreground call.
- `run-all.cjs` only picks up test files named `r11_*`, `v<two digits>*` (v10 to v99), `content11`, `soak`, `ios-sim`, `pbq-secplus`, plus the `e2e-*.cjs` list inside it. Name new tests like `v21b.js` or they will silently not run.
- Test harness: copy the first 6 lines of an existing test (e.g. `tests/v19a.js`); it uses `tools/single.py` output via `CT_SINGLE`. `app` is reachable as `w.eval('app')`.
- `tools/check_globals.js` fails on duplicate top-level names OR duplicate `app` method names across `js/*.js`, and on a missing SW SHELL entry. Prefix new methods; hook into existing methods with a one-line call rather than redefining them.
- Rebuild content: `python3 content-src/build.py . <slug>` (args: root, slug). Writes `content/<slug>.json` and `content/manifest.json`.
- Local serve: `python3 -m http.server` from `www/` after `node tools/build-web.js`.

## Content authoring (content-src)
- `content-src/<slug>/objectives.json` + `c*.py` files. `content-src/mkobj.py <slug> <spec.py>` generates objectives from a spec. The manifest `cert` field must equal the key passed to `addCert()` in `js/25-certs-extra.js`; core certs are marked `core:true` in `build.py`.
- `qlib.py`: `Q(dom,obj,question,correct,[(wrong,reason)x3],why)` and `Facts(dom,obj,pairs,fwd,back,why=...)` (keys unique; values unique when `back` is set). Validation rejects giveaway length (correct answer longest, over 1.8x the second, over 40 chars) and near-duplicates (Jaccard over 0.7 on question text; siblings in the same Facts direction are exempt). Use distinct stem wording per table (a topic phrase) to avoid cross-table collisions on short terms.
- A built content file may hold up to 6000 questions (`packParse` takes `maxQ`); imported user packs keep the 2000 cap.
- Adding a cert needs: `addCert()` block and `addWrites` prompts in `js/25-certs-extra.js`, objectives, questions, the cert key in `tests/v16a.js`, and domain `short` names that are globally unique.

## Question style (decided from the exam-format research; see audit/BANK-STYLE.md)
- New items are scenario style: a situation, a qualifier (BEST, FIRST, MOST likely), plausible distractors built from real misconceptions (a true statement that does not answer the question, a right action at the wrong time), one distinct reason per wrong option, and a `why` that teaches the rule. Original wording only; never reproduce real exam content.
- Run `python3 tools/bank-audit.py --md audit/BANK-STYLE.md` after each content round and record the scenario share in `PROGRESS.md`.
- Study path (Boson-style stages): diagnostic first, topic or weakest-objective drills, then Scenario practice, then full timed mocks in the Exam Simulator near the exam date.

## Multi-select questions (js/37)
- Author with `M(dom,obj,"... Select TWO.",[correct1,correct2],[(wrong,reason)x3],why)` from qlib (5 or 6 options, 2 or 3 correct, the stem must say Select TWO/THREE). Built JSON adds `correctIndexes`; `correctIndex` stays as the first correct one so old code never breaks. The bank item carries `ax`; steps carry `correctIndexes`.
- Scoring is exact match, no partial credit. Practice, the review queue and the exam simulator handle it; drills, boss and AI-session builders skip multi items on purpose (`!m.ax`).

## Profiles (js/00-profile.js, js/38-profiles.js)
- Several people can share a device; each profile has its own saved state, Keystore slot, backup-file handle and sync-passphrase session key. The first profile `p1` uses the original storage key, so old data loads unchanged. Switching reloads the page.
- Any NEW per-user storage must derive its key from `CT_PROF.key` (localStorage) or append `CT_PROF.sfx` (other stores). Device-level settings (app lock, diagnostics) stay global on purpose.
- Cross-device: `pfRestore()` (Settings > Profile > Restore from cloud) probes the user's own Worker (one end-to-end encrypted copy per access code), checks the passphrase, then restores into the empty profile or, if the device already has progress, into a new profile via a one-time `sessionStorage` hand-off (`ctJoin`, cleared on boot by `pfJoinBoot`). Identity is the Worker access code plus the sync passphrase; there is no account server.
- A PIN is a salted PBKDF2 hash used as a privacy gate on a shared device. It is NOT encryption of the data; never describe it as protection against someone with access to the device's files.

## Study aids added (js/26 to js/30)
Learning ramp for hard items (26), mistake log + exam technique + last-48-hours pack (27), confidence rating (28), readiness gate (29), setup search/presets and Dash hero (30). Settings toggles: `state.ramp`, `state.conf`, `state.mlogPrompt` (absent means on). New additive state keys: `pqs`, `mlog`, `clog`, `sample`, `gateTarget`. Old data and backups must keep loading.

## Fixed mock exams (js/40-mock-blueprint.js)
- Exam Simulator > Exam type > "Fixed mock 1..5": built-in content only (no AI, no packs), slots by domain weight then dealt round-robin across each domain's objectives (`mockPlan`, pure and seeded). Chosen ids are stored in `state.mocks['<cert>|<k>|<count>']` so a mock keeps its questions when content changes; removed questions are replaced individually. Exam steps carry `ob` and `cp`, so every results screen shows a by-objective breakdown. New additive state key `mocks` is validated in `dsValidate`.
- `tests/v29b.js` fails if any shipped question lacks a valid objective or sits in the wrong domain, and (core five only) if any objective has no question.

## Saved-state rules
- Every path that replaces live state (local load, import, restore, recovery copy, sync pull) must go through `app.dsValidate(p)` in `js/31-data-safety.js`; do not add a new `Object.assign(DEFAULT_STATE(),p)` without it. Exam records carry `timed`; the readiness gate counts only `timed===true` full-length mocks.
- Cloud sync: the Worker's atomic path needs the `SYNC_DO` Durable Object binding (`proxy/README.md`); without it the KV path can lose a simultaneous write.

## Never break
- Offline use with the built-in bank. Existing progress data, backups and pack formats (version and migrate any change).
- Keys are never logged, exported, committed or included in backups. Backup/sync stays client-side encrypted.
- CSP stays strict: no inline scripts or handlers, no eval, no unsafe-inline.
- Imported packs and AI output are untrusted: validate and sanitize (`esc`/`md`/`qHtml`) before rendering.

## Deploy rules
Keep `index.html`, `sw.js` SHELL, manifest and icons in sync. Relative paths only (must work under a `/REPO/` subpath). A new origin (including `capacitor://localhost`, `https://localhost`, the GitHub Pages origin) must be added to `ALLOWED_ORIGINS` in the proxy Worker. Update `DEPLOY.md` when steps change.

## AI feature prompts (js/04-ai.js)
Keep every prompt in one place, versioned: role, task, constraints, input in delimited tags, strict JSON schema, 1-2 short examples. Validate output; retry once; fall back to the offline bank. Grading returns rubric scores plus a short reason. Cache generated content, cap output tokens, cheaper model for routine generation, fact-check opt-in. Never put keys or personal data in prompts.

## Store and legal flags (raise proactively)
Apple 4.2 (not a bare web wrapper), privacy policy, data-collection and AI disclosures, in-app purchase rules, accessibility. Exam questions must be original or licensed. Use cert names (CompTIA, Cisco, AWS, Microsoft, ISC2) descriptively only; never imply affiliation or endorsement.

## Known gaps
Not verified: a real phone, the hosted GitHub Pages deploy, Pyodide offline download, live Cloudflare sync. Not built or not released: the iOS wrapper, an Android release build for the Play Store, an optional distractor-plausibility audit. The Android debug app, the maskable icon and the native features exist but are unverified on a device.
