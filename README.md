# CERT//TERMINAL

A daily micro-learning app for IT certifications and automation skills: spaced repetition, a timed exam simulator, performance-based questions, labs, Python tickets and optional AI tutoring. It is a static site (no build step) that works offline once installed.

**Curated question banks** (AI-written, not expert-reviewed; use the report flag on anything wrong):

| Track | Exam | Questions |
|---|---|---|
| CompTIA Security+ | SY0-801 (V8) and SY0-701 (V7) | 306 |
| Cisco CCNA | 200-301 v1.1 | 237 |
| AWS Cloud Practitioner | CLF-C02 | 153 |
| CompTIA Linux+ | XK0-006 (domain-level) | 113 |

Other tracks (Cloud, Software Engineering, Automation, CISSP, English/French/Spanish for tech) use the built-in banks and optional AI generation.

## Run it
Open `index.html`, or serve the folder over https/localhost to install it as an offline app. See [DEPLOY.md](DEPLOY.md) for GitHub Pages hosting, the optional AI proxy and encrypted cloud sync.

## Develop
```
npm test        # syntax check, behaviour tests, proxy tests, content-build validation
python content-src/build.py .   # rebuild content/*.json from content-src/
```
Code lives in `js/` as plain scripts loaded in a fixed order (see `index.html`); handlers are `data-click` / `data-change` attributes handled by `js/events.js` so the page can run under a strict Content-Security-Policy. Question sources are in `content-src/`.
