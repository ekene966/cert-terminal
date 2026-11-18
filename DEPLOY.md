# Installing CERT//TERMINAL as an offline app

The single file `index.html` still works by double-clicking it. To **install** it and use it **offline**, it has to be served over https (service workers do not run from `file://`). Free, simple option: GitHub Pages.

1. Create a GitHub repository and push this whole folder (the repo keeps everything; only the deploy files are published).
2. Every push to `main` runs `.github/workflows/pages.yml`. Its `test` job calls `test.yml` (full `npm test`, same commit) and the `deploy` job `needs` it, so a failing test blocks the publish. Deploy then runs `node tools/build-web.js` (copies only index.html, sw.js, manifest, icons, css/, js/, content/ into `www/`) and publishes it. The workflow enables GitHub Pages automatically when repository permissions and the plan allow it; otherwise set Repository Settings -> Pages -> Source to **GitHub Actions** once. Address: `https://YOURNAME.github.io/REPO/`. Local preview: `npm run build:web`, then serve `www/`.
3. Chrome/Edge: use the install icon in the address bar (or Settings -> Offline & install -> Install app). On Android: browser menu -> Install app. On iPhone/iPad: Share -> Add to Home Screen.
4. Open Settings -> **Download Python for offline use** once while online (about 13 MB). After that the app, the exam simulator, PBQs, packs and Python tickets all work with no connection. AI features still need internet (or a local model such as Ollama).
5. Optional: Settings -> **Keep my data** asks the browser not to clear your progress when space is low.

## Updating
Upload the new `index.html` (and bump `VER` in `sw.js` if you change the other files). Online, the app picks up the new version on the next load; the app tells you when to reload.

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
- Authored sources are in `content-src/`; run `python3 content-src/build.py <bundle folder>` to rebuild.

## v11.1 content (1,110 questions)
content/ now holds five files: security-plus (291), linux-plus XK0-006 (200), aws-ccp CLF-C02 (169), ccna 200-301 (204), cissp (216).
All are AI-written, AI-checked, NOT expert-reviewed. Unverified: CCNA objective list/version (Cisco page would not load), CISSP weights and sub-objective numbering, Security+ V7 objective list, Linux+ numbering.
Rebuild with: python3 content-src/build.py <bundle-folder>   (then bump the cache name in sw.js)

## v12
Coverage tab now has, per cert you are studying: a study plan from your exam date (new questions/day to see everything once), "Drill weakest objectives (10)" and "Retry my misses". Targeted practice counts toward the daily drill XP cap. Cache name: cert-terminal-v12.
v12 also adds: dashboard "Targeted practice" box, a Mistakes Notebook on the Coverage tab (answer + why + reference) and "Export for Anki" (tab-separated, front/back/tag).
v12 also adds per-cert exam dates (default 2026-12-31), a readiness estimate (shown after ~20 answers), suggested mock dates at T-21 and T-7, and a "Real format" exam length per cert (Security+ 90q/90min, CCNA 100q/120min, AWS CCP 65q/90min, Linux+ 90q/90min, CISSP 125q/180min; approximate, confirm with the exam provider).
v12 also adds: a 30-day Progress chart on the Coverage tab (questions/day + readiness per cert) and richer question reports (file, objective, options, marked answer) with a "Download report file" button in Settings, so errors can be sent back for fixing.
v12 usability pass: first-run Set Up (pick certs + exam date), a single Today card with extras under "More practice", a 5-minute session, session progress bar, sticky Next and swipe-left to continue, AI marked optional.

## Code layout (v12.1)
index.html (markup only) + css/app.css + js/01..17 (loaded in order as plain scripts, so everything shares globals exactly as before). No build step is needed to deploy: upload the folder as it is.
tools/single.py <bundle> <outdir> builds a single-file copy for the jsdom tests. When you add a js file, add its <script> tag in index.html AND its path in the SHELL list in sw.js, then bump VER in sw.js.

## Objective lists verified (2026-10-25)
CCNA v1.1 (200-301) and CISSP (outline effective 2024-04-15) objective lists, weights and numbering were checked against the official documents. Now 1,126 questions: Security+ 298, Linux+ 200, AWS CCP 192, CCNA 208, CISSP 228. Still unverified: Security+ V7 objectives, Linux+ sub-objective numbering.

## Learning curve and AI practice (v12.2)
Each official objective has a level: New, Learning, Practising, Strong (from your answers; shown on the Coverage tab, with a "Level up" message when it changes). Missed questions come back sooner, correct ones at 1, 3, 7 and 14 day gaps. "Drill weakest objectives" and the 5-minute session pick due reviews first, then new material from your weakest objectives.
With an API key, "AI +5" next to an objective writes 5 original questions on exactly that objective, harder as your level rises, fact-checks them (failures are dropped), de-duplicates against the built-in set, and saves up to 300 for reuse. AI answers are tracked separately and never change your built-in levels. Any AI question can be reported with the Report button (hidden afterwards).
js/18-app-levels.js holds this code.

## Release checklist (v12.3)
- Bump `VER` in `sw.js` on every release, or visitors keep old files.
- Run `node tools/check_globals.js` (duplicate top-level names across js files, and sw.js file list).
- The sync passphrase "remember" option now lasts only until the tab closes (sessionStorage). Older saved copies are deleted on opening Settings.
- Service worker updates no longer take over a running session. They apply the next time the app is opened.

## Security: Content-Security-Policy (v12.4)
`index.html` now carries a strict CSP: no inline scripts, scripts only from this site and cdn.jsdelivr.net (Python runtime), network calls only over https or to localhost (Ollama). Buttons use `data-click`, `data-change`, `data-input` and `data-keydown` attributes handled by `js/19-events.js`. That file does not run the attribute as code. It parses it and only allows calls to `app.method(...)` with plain values. If you add a button, write `data-click="app.yourMethod(1,'x')"`, never `onclick`.
The design comes from a sibling branch of the app. I removed its `http://[::1]:*` entry because Chromium rejects it. A test injects an inline handler into the page and checks the browser blocks it.

## Tests (v12.4)
`npm install` then `npm test`. It builds the single-file copy, runs 17 test files (about 600 checks), the duplicate-name check, and a real-Chromium test with the CSP enforced (clicks through navigation and a flashcard, checks for CSP violations). GitHub Actions (`.github/workflows/test.yml`, installed with `npm ci`) runs the same on every push and pull request. **Owner action (not done by Claude):** in Settings -> Branches add a rule for `main` that requires the `test` status check before merging. Not covered: Pyodide download, live sync, real phones.

## Comfort features (v12.5)
- Settings > Display: text size (small to extra large), theme (dark terminal, light, high contrast) and an effects switch that turns off scanlines and animation. Changes apply at once and are remembered. If your device asks for reduced motion, animation is already off unless you turn effects on.
- Undo answer (button or the U key) takes back the last plain multiple-choice answer and puts the same question back. It restores your question stats, domain totals, history and the session score. It is not offered in mock exams, boss fights, incidents or timed questions.
- Backup reminder: after 3 days of activity, the dashboard shows a banner if you have no linked backup file and have not saved a backup in 7 days. Exporting a save file, downloading a backup or a successful auto-backup write all reset it. "Remind me in 3 days" hides it.

## v13: IOS labs, exhibit questions, more Security+ PBQs
- **IOS simulator** (`js/21-ios-sim.js`, engine; `js/22-ios-labs.js`, 12 labs; `js/23-app-ios.js`, screen). Dashboard > "CCNA hands-on: IOS labs". It keeps real device state and builds `show` output from it, so any correct way of reaching the goal passes (you do not have to type one expected command). Supported: user/privileged/config modes and sub-modes, abbreviations, `no` forms, `do`, `?` help, Tab completion, history, `| include / exclude / begin / section`, error carets, `hostname`, `enable secret`, banners, line passwords, VLANs, access and trunk ports, `interface range`, router subinterfaces, static and default routes (with distance), single-area OSPF (`network`, `router-id`, `passive-interface`), standard and extended ACLs (numbered and named), NAT overload and pools, DHCP pools, helper address, SSH setup, port security. `show` commands: running-config, ip interface brief, vlan brief, interfaces trunk, ip route, ip protocols, ip ospf neighbor, access-lists, ip nat translations, ip dhcp pool, ip ssh, port-security, and ping. Anything else prints "% Invalid input detected". Remote devices (OSPF neighbours, ping targets) are scripted per lab, not simulated.
- Each lab scores the fraction of tasks done, minus 5% per hint. Best score per lab is kept in `state.ios`.
- To add a lab, add an object to `IOS_LABS` in `js/22-ios-labs.js` with a `solution` list. `tests/ios-sim.js` runs every solution through the engine and requires all tasks to pass.
- **Exhibit questions:** a question may contain a fenced block (three backticks) that is shown as a monospaced exhibit. 38 CCNA questions use this to read `show` output (routing table, interface status, VLAN, trunk, OSPF, ACL, NAT, spanning tree, EtherChannel, CDP). The question limit is now 900 characters.
- **Security+ PBQs:** 25 added (`js/24-pbq-secplus.js`), so Security+ has 32. CCNA, AWS, Linux+ and CISSP have fewer, from `js/08-pbq.js`.
- Totals: 1,164 questions (Security+ 298, CCNA 246, AWS 192, Linux+ 200, CISSP 228).
- Not covered: Packet Tracer style topologies, multi-device labs, IPv6, EIGRP, STP configuration, wireless. The simulator is practice for commands and output reading, not a substitute for real gear.

## v14: per-cert content loading
`content/manifest.json` is now v2: `{"v":2,"files":[{"file","cert","title","q","core"}]}`. The app downloads only the cert files it needs (your selected certs, the active track, or a cert you open in the Exam Simulator); everything downloaded is cached for offline use. Old v1 manifests (a plain list of file names) still load everything. `build.py` merges the manifest on partial builds. To add a cert: add `content-src/<slug>/`, a `TRACK_META` entry, then run `python3 content-src/build.py .`. Bump `VER` in `sw.js`.

## Publishing to GitHub Pages (v14-22)
- `node tools/build-web.js` builds `www/` (deploy files only). `tests/e2e-offline.cjs` builds it, serves it under a `/cert-terminal/` subpath in real Chromium, installs the service worker, goes offline, reloads and starts a session.
- GitHub Pages on a **private** repo needs a paid GitHub plan. Options: (a) make the source repo public (this publishes content-src/, proxy/, tests/ and tools/ as source, but the app files are the same either way); or (b) keep the source repo private and create a second public repo that holds only the contents of `www/` (set Pages source to "Deploy from a branch", main, / (root)).
- Add the final site origin (for example `https://<user>.github.io`) to `ALLOWED_ORIGINS` in the proxy Worker before using sync from the hosted app.
- First visit must be online; open the app once more (or reload) so the service worker holds the files, then check Settings > Offline & install.

## Security and recovery (v14-35)
See SECURITY.md. Owner tasks before store submission: run `bash tools/pyodide-pins.sh` online and paste the pins into js/07-pyodide.js, add the deployed origin to the proxy `ALLOWED_ORIGINS`, and rotate any key ever pasted into a chat.

## Android app (Capacitor)
- The Android project lives in `android/` and is never published to Pages (`tools/build-web.js` only copies the web files). App id `app.certterminal.trainer`, web files from `www/`, served inside the app as `https://localhost`.
- **Get an installable APK without installing Android Studio:** GitHub repo, Actions tab, "Android debug APK", Run workflow. When it finishes, download the artifact `cert-terminal-debug-apk`, unzip it, copy the `.apk` to the phone and open it (allow "install unknown apps" for your file manager or browser once). It is signed with a debug key: fine for testing, not for the Play Store.
- Local build (needs JDK 21 and the Android SDK): `npm ci && node tools/build-web.js && npx cap sync android && cd android && ./gradlew assembleDebug`.
- After changing web files, run `node tools/build-web.js && npx cap sync android` so the app bundle picks them up.
- **Proxy Worker:** add `https://localhost` to `ALLOWED_ORIGINS` (this is the origin of the Android app) next to your GitHub Pages origin.
- Files the app saves (backups, exports, reports) open the Android share sheet instead of downloading, because the WebView cannot download blobs.
- Not done yet: release signing and an `.aab` for Google Play (needs a keystore kept outside the repo), push reminders, biometric lock and the native key store (roadmap step 5), iOS.

## Native features (v14-38)
- Settings, "On this device" (Android app only): app lock, hide in recents and block screenshots, daily reminder with a time, haptics. The API key is stored in the Android Keystore automatically.
- Reminders are local notifications planned for the next 7 days each time the app opens or you finish a session. Android may deliver them a few minutes late when the phone is idle (they are intentionally not exact-time alarms).
- The APK build fails in CI if it requests an unexpected permission (see "Check the permissions" in `.github/workflows/android.yml`).

## Link preview image
`og-preview.png` (1200x630) is the picture shown when the link is shared. The `og:image` and `twitter:image` tags in `index.html` use the absolute GitHub Pages URL (`https://ekene966.github.io/cert-terminal/og-preview.png`) because social sites need an absolute address. If you host the app somewhere else, change those two URLs. `marketing/` holds the phone screenshots it was built from; it is not deployed.
