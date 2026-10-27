# PROGRESS

## Current: v13.0.0 (baseline, step 1 of roadmap done)
- Green baseline: `npm test` all passed (24 test files incl. Chromium e2e under CSP).
- Content: 1,164 questions (Sec+ 298, CCNA 246, CISSP 228, Linux+ 200, AWS CCP 192), 12 IOS labs, 32 Sec+ PBQs.
- SW VER: cert-terminal-v13-0.

## Done: v14.0 per-cert loading (step 1 of the multi-cert expansion)
- Manifest v2, `ensureContent()`, loads only needed certs; Exam Simulator loads the chosen cert on demand; retry replaces old errors. VER = cert-terminal-v14-0. npm test green; real-browser check: choose CISSP, go offline, reload, 228 CISSP questions present.
- Tests adapted to the new behaviour (tracks now load on demand); no assertion removed.
- NEXT: cert expansion, one cert per session, order: A+ (220-1201/1202), Network+, AZ-900, AWS SAA, CySA+. A new cert needs: TRACK_META entry, DOMAINS entries (js/02-syllabus.js), EXAM_SPEC (exam length), content-src/<slug>/ (objectives.json + c*.py), ~900 original questions, an audit pass, tests.

## Done earlier
- Added tools/build-web.js (+ `npm run build:web`) and .github/workflows/pages.yml (publishes only deploy files). Verified locally: www/ served under /REPO/, SW installs (36 cached entries), offline reload works. NOT yet verified on GitHub or a phone.

## Next (roadmap)
2. Deploy to GitHub Pages; verify install + offline on a real phone (also tests Pyodide under CSP and live sync).
3. Maskable icon.
4. build:web -> www/; Capacitor Android.

## Known caveats / blockers
- All questions and the IOS simulator are AI-written; not expert-reviewed, not checked against a real device.
- Untested: hosted deploy, real phone install, Pyodide under CSP, live Cloudflare sync.
- `crypto key generate rsa` auto-picks 1024 bits; IOS sim is a documented subset.
- Security+ V7 objective codes and Linux+ numbering unverified.
- One unexplained "1 FAILED" test run seen once earlier; 3+ repeats passed. Investigate if it recurs.
- Gemini and Groq keys pasted earlier in chat must be rotated by the owner.

## Log
- v13.0.0: IOS simulator + 12 labs, 38 CCNA exhibit Qs, 25 Sec+ PBQs.
- v12.5: display settings, undo, backup reminder.
- v12.4: strict CSP, event delegation, CI, npm test.
- v12.3: passphrase, SW and duplicate-name fixes.
- Setup: PROGRESS.md, features.json, git init.
