# PROGRESS

## Current: v13.0.0 (baseline, step 1 of roadmap done)
- Green baseline: `npm test` all passed (24 test files incl. Chromium e2e under CSP).
- Content: 1,164 questions (Sec+ 298, CCNA 246, CISSP 228, Linux+ 200, AWS CCP 192), 12 IOS labs, 32 Sec+ PBQs.
- SW VER: cert-terminal-v13-0.

## Done this session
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
