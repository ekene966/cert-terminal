# CERT//TERMINAL

A gamified study app for IT certifications: spaced repetition, learning levels per exam objective, unlimited AI practice, timed mock exams in the real exam format, performance-based questions, a simulated Cisco IOS command line with 12 CCNA labs, and an optional AI tutor. It is a static site (no build step) and works offline once installed.

**Question banks** (AI-written and AI-checked, not expert-reviewed; use the report flag on anything wrong):

| Track | Exam | Questions |
|---|---|---|
| CompTIA Security+ | SY0-801 (V8) and SY0-701 (V7) | 298 |
| Cisco CCNA | 200-301 v1.1 | 246 |
| AWS Cloud Practitioner | CLF-C02 | 192 |
| CompTIA Linux+ | XK0-006 | 200 |
| ISC2 CISSP | 2024 outline | 228 |

## Run it
Open `index.html`, or serve the folder over https or localhost to install it as an offline app. See [DEPLOY.md](DEPLOY.md) for hosting, the optional AI proxy, encrypted sync and the release checklist.

## Develop
```
npm install
npm test        # logic tests, content checks, duplicate-name check, real-browser test with the CSP enforced
python3 content-src/build.py .   # rebuild content/*.json from content-src/
```
Code lives in `js/` as plain scripts loaded in a fixed order (see `index.html`). Buttons use `data-click` style attributes handled by `js/19-events.js`, so the page runs under a strict Content-Security-Policy. Bump `VER` in `sw.js` on every release.
