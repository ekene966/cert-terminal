# Installing CERT//TERMINAL v11 as an offline app

The single file `index.html` still works by double-clicking it. To **install** it and use it **offline**, it has to be served over https (service workers do not run from `file://`). Free, simple option: GitHub Pages.

1. Create a GitHub repository, upload everything in this folder except `proxy/` and `packs/` (keep the `js/` folder, `index.html`, `sw.js`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png` together in the same folder).
2. Repository Settings -> Pages -> deploy from the main branch. Open the `https://YOURNAME.github.io/REPO/` address.
3. Chrome/Edge: use the install icon in the address bar (or Settings -> Offline & install -> Install app). On Android: browser menu -> Install app. On iPhone/iPad: Share -> Add to Home Screen.
4. Open Settings -> **Download Python for offline use** once while online (about 13 MB). After that the app, the exam simulator, PBQs, packs and Python tickets all work with no connection. AI features still need internet (or a local model such as Ollama).
5. Optional: Settings -> **Keep my data** asks the browser not to clear your progress when space is low.

## Updating
Upload the changed files (including everything in `js/` and `styles.css`) and bump `VER` in `sw.js` when app, styles, or content files change. Online, the app picks up the new version on the next load; the app tells you when to reload.

## What works where
- Chrome / Edge (desktop and Android): everything, including auto-backup to a file you choose.
- Safari / Firefox: app, offline and encrypted backup files work; "auto-backup to a file" is not available (use Back up now).
- Opened as a local file: app works; install, offline caching and the Python download button need hosting.
- If you host the app under a different address, add that exact origin to `ALLOWED_ORIGINS` in your proxy Worker.

## v11: question content files

Questions now live in `content/` instead of your browser's storage:

- `content/manifest.json` lists the files to load (`{"files":["security-plus.json"]}`).
- Each file is one certificate: its official objectives per exam version (with the date they were checked), plus the questions. Each question has an `objective` id, optional official `ref` link (https only), and optional `exams` list to restrict it to certain exam versions.
- The service worker stores the files, so they work offline after the first visit.
- To update content after an exam change, replace the file on your host and bump its `rev`. Your progress is kept per question, so only questions you actually reworded start from zero.
- Opened straight from disk (`file://`) the files cannot load. Host the app (see above) or import a pack in Settings.
- Four certificates ship as curated content: Security+ (V8 and V7), CCNA 200-301 v1.1, AWS Cloud Practitioner CLF-C02 and Linux+ XK0-006. `content/manifest.json` lists the files.
- Authored sources are in `content-src/`. Security+ keeps its original files (objectives, a base question file, `questions/*.json`); every other cert has its own folder: `content-src/<cert>/objectives.json` and `content-src/<cert>/questions/*.json`. The `CERTS` table at the top of `build.py` lists them; add a row to add a certificate (its `cert` name must exist in `TRACK_META` and each domain `short` must match a `DOMAINS` entry in `js/syllabus.js`). Everything is merged and validated together; run `python3 content-src/build.py <bundle folder>` to rebuild. The build validates exam versions, domain weights, objective IDs, question structure, duplicate questions, and V8/V7 question assignments before writing the bundle. A validation error stops the build and reports the source location.
- If Node.js is installed, run `npm test` to run the proxy regression tests and content-build validation tests together.

## Code layout
`index.html` loads the classic scripts in `js/` in a fixed order (util, syllabus, offline-content, ai, helpers, content-v5, python, pbq, packs, sync, app). They share one global scope, so keep that order and list any new file in both `index.html` and the `SHELL` list in `sw.js` (`npm test` fails if you forget).

## Content Security Policy
`index.html` carries a CSP that forbids inline scripts. Handlers are `data-click` / `data-input` / `data-change` / `data-keydown` attributes handled by `js/events.js`, which only accepts `app.method(simple literal arguments)` and never evaluates text as code. The policy allows `'wasm-unsafe-eval'` and `blob:` scripts for the Python sandbox (Pyodide). If Python tickets fail with a CSP error in the browser console, that is the place to look; do not add `'unsafe-inline'`.

## Content notes
- Linux+ is domain-level only (no numbered objective list) because the XK0-006 objective list could not be read when the content was built. To add it, fill in `objectives` for each domain in `content-src/linux-plus/objectives.json` and give each question an `objective`.
- CCNA and AWS objective titles are summaries of the published blueprints, not verbatim. Re-check them against Cisco's and AWS's current exam guides before relying on the exact wording.
- All questions are AI-written and not expert-reviewed. The correct answer is the longest option in more than half of them (`build.py` prints a warning); rewrite distractors when you review a batch.
