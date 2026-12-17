# CERT//TERMINAL

An offline-first study app for IT certifications. It combines spaced repetition, drills by exam objective, scenario and choose-TWO questions, performance-based questions (ordering, matching, firewall rules, subnetting), fixed and random timed mock exams, a readiness check, a simulated Cisco IOS command line with 12 CCNA labs, optional AI practice and an optional AI tutor. It is a static site (no build step to run it) and works offline once installed. Several people can share one device, each with their own profile.

**Live app:** https://ekene966.github.io/cert-terminal/ (open it online twice so it installs for offline use).

## Question banks
23,723 questions across 22 exams, all AI-written and AI-checked, **not expert-reviewed**. Use the report flag on anything that looks wrong. They are practice questions in original wording, not real exam questions.

| Core track | Exam | Questions |
|---|---|---|
| CompTIA Security+ | SY0-801 (V8, default) and SY0-701 (V7, selectable in Settings) | 2,239 |
| Cisco CCNA | 200-301 v1.1 | 2,429 |
| AWS Cloud Practitioner | CLF-C02 | 1,120 |
| CompTIA Linux+ | XK0-006 | 1,799 |
| ISC2 CISSP | 2024 outline | 3,076 |

Also included (500 to 1,460 questions each): CompTIA A+ Core 1 and Core 2, Network+, CySA+; Cisco CCNA Cybersecurity, CCNA Automation, CCNP ENCOR, CCST Networking; AWS AI Practitioner, Solutions Architect, Developer, CloudOps; Microsoft AZ-900, AZ-104, AZ-305, SC-900, SC-300. Domain weights are the vendors' published ones where fixed; Microsoft and CCST weights are estimates and are labelled as such in the Exam Simulator.

## What it does
- **Daily sessions and review queue** with spaced repetition and a streak.
- **Objective-level drills and levels**, a weakest-objectives drill and a Scenario practice drill.
- **Exam Simulator:** the real question count and time limit, a random mix or **Fixed mock 1 to 5** (same questions each time, balanced across every objective), by-domain and by-objective results.
- **Readiness check** that needs several timed full-length mocks, a score from the vendor's own sample test and confident answers that hold up. It is a rule of thumb, not a pass prediction.
- **Performance-based questions** and a simulated IOS command line with labs.
- **Backup and sync:** encrypted backup files, plus optional end-to-end encrypted cloud sync through your own Cloudflare Worker (see `proxy/README.md`). The atomic sync backend is written but not deployed until you bind it.
- **Profiles** with an optional PIN (a privacy gate on a shared device, not encryption).
- **Android app** (Capacitor) built by a GitHub Action; not published to a store.
- **Bring-your-own AI key** (optional). Everything above works without it.

## Honest status
Verified by automated tests (about 65 test files plus real-browser tests under a strict Content-Security-Policy). **Not yet verified:** use on a real phone, installing and offline use on a real device, live Cloudflare sync, and the Android app on a device. See `PROGRESS.md` and `features.json` for the current status of each feature.

## Run it
Open `index.html`, or serve the folder over https or localhost to install it as an offline app. See [DEPLOY.md](DEPLOY.md) for hosting, the optional AI proxy, encrypted sync, the Android app and the release checklist. Security notes are in [SECURITY.md](SECURITY.md).

## Develop
```
npm ci
npm test                          # logic tests, content checks, duplicate-name check, proxy test, real-browser tests with the CSP enforced (about 10 minutes)
python3 content-src/build.py . <slug>   # rebuild content/<slug>.json (and the manifest) from content-src/<slug>/
node tools/build-web.js           # copy only the deploy files into www/
```
Code lives in `js/` as plain scripts loaded in a fixed order (see `index.html`; every file is also listed in the `sw.js` SHELL). Buttons use `data-click` style attributes handled by `js/19-events.js`, so the page runs under a strict Content-Security-Policy. Bump `VER` in `sw.js` on every release that changes a cached file. Never edit `content/*.json` by hand. Project rules for the coding agent are in `CLAUDE.md`.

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
