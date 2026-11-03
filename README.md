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

## Optional: ponytail (developer tooling, not part of the app)
[ponytail](https://github.com/DietrichGebert/ponytail) is a third-party Claude Code plugin that nudges the agent toward the smallest working change. It is optional, is not a dependency, and is never shipped in the app. It works only in **local** Claude Code sessions (terminal or desktop app), not in cloud sessions.

Install it in a local session, as two separate prompts:
```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```
Before you install, know that:
- its hooks run Node.js scripts with your full user permissions, so `node` must be on your PATH and you are trusting the author and future updates;
- it logs per-turn cost and the first line of each prompt to `~/.config/ponytail/band/` by default (turn off with its `ledger` option), and sends data out only if you set a webhook;
- it was reviewed read-only, not exhaustively: its webhook and statusline scripts were not read. Keep it on `lite` here and review diffs; this project's `CLAUDE.md` already asks for the smallest change that works.
