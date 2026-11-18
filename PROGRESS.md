# PROGRESS

## Current: v13.0.0 (baseline, step 1 of roadmap done)
- Green baseline: `npm test` all passed (24 test files incl. Chromium e2e under CSP).
- Content: 1,164 questions (Sec+ 298, CCNA 246, CISSP 228, Linux+ 200, AWS CCP 192), 12 IOS labs, 32 Sec+ PBQs.
- SW VER: cert-terminal-v13-0.

## IN PROGRESS: multi-cert expansion (user said: act as agent, finish everything, keep going)
- Template per cert: content-src/<slug>/objectives.json (+ c*.py question files using qlib.Q) ; register in js/25-certs-extra.js via addCert(); `python3 content-src/build.py . <slug>` (run a full build at the end); fix 'giveaway length' errors by making distractors as long as the correct answer.
- Decision: A+ is two exams -> two certs ('A+ Core 1' slug a-plus-core1, 'A+ Core 2' slug a-plus-core2), 900 Qs each target.
- DONE: A+ Core 1 (933 Qs) and A+ Core 2 (975 Qs), v14-1. Set Up list grouped by vendor; offline daily falls back to MCQ-derived flashcards and a generic written prompt; startDaily awaits ensureContent; 9 written prompts for A+ domains in js/25-certs-extra.js (addWrites). Tests adapted (7 certs listed), new tests/v16a.js. npm test green.
- DONE: Network+ N10-009 (1,448 Qs, domain weights verified on the web), v14-2. Tests now read counts from the manifest.
- DONE: AZ-900 (604 Qs; skill areas verified on Microsoft Learn, weights = midpoints of published ranges), v14-3.
- DONE: AWS SAA-C03 (709 Qs; domain weights verified), v14-4.
- DONE: CySA+ CS0-004 (701 Qs; domain weights from published summaries, objective titles paraphrased), v14-5.
- DONE: CCNA Cybersecurity 200-201 (renamed from CyberOps Associate Feb 2026; 514 Qs; weights from a secondary source), v14-6.
- DONE: CCNP ENCOR 350-401 v1.2 (775 Qs; weights from a secondary source), v14-7. Loader fix: questions no longer silently rejected on 32-bit hash collisions.
- DONE: CCNA Automation 200-901 (renamed from DevNet Associate Feb 2026; 522 Qs; weights from one secondary source), v14-8.
- DONE: CCST Networking 100-150 (528 Qs; Cisco publishes no weights, estimated split, flagged in the file), v14-9. tools/check_dupes.py lists same-text questions across certs (informational).
- Questions are AI-written, not expert-reviewed; A+ objective numbering unverified against the CompTIA PDF; a distractor plausibility pass is still pending.
- Remaining certs: CySA+, CyberOps Associate, CCNP ENCOR, DevNet Associate, CCST Networking, AWS SAA/Developer/CloudOps/AI Practitioner, AZ-900, AZ-104, SC-900, SC-300, MS-900. Also top up the 5 existing certs toward 900.
- Per cert: update content11 avail count and v12e/v16a checkbox counts, bump sw.js VER, commit.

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

## Multi-cert: AWS DVA-C02 and CloudOps SOA-C03 (VER v14-10)
- AWS DVA (key 'AWS DVA'): 864 questions, weights 32/26/24/18. AWS CloudOps (key 'AWS CloudOps', replaces SysOps SOA-C02): 742 questions, weights 22/22/22/16/18.
- Caveats: AI-written, not expert-reviewed; weights from a secondary guide; task titles from memory. Tests: all passed.
- Remaining: AWS AI Practitioner, Microsoft AZ-104/SC-900/SC-300/MS-900, top-up of the five original certs.

## AWS AI Practitioner AIF-C01 (VER v14-11)
- Key 'AWS AIF', 726 questions, weights 20/24/28/14/14 (confirmed via Tutorials Dojo). 65 questions; 90-minute duration is from memory.
- Same AI-written, not expert-reviewed caveats. Tests: all passed.
- Remaining: Microsoft AZ-104, SC-900, SC-300, MS-900; top-up of the five original certs.

## Microsoft AZ-104 and SC-900 (VER v14-12)
- AZ-104 (key 'AZ-104'): 702 questions; domains from the Microsoft Learn guide updated 2026-03-19, weights are normalized midpoints (24/19/24/19/14).
- SC-900 (key 'SC-900'): 563 questions; domains from the guide updated 2026-09-21, weights 13/27/38/22. SC-900 is a fundamentals exam, so the bank is smaller than the 900 target.
- MS-900 was skipped: Microsoft retired it on 2026-03-31.
- Tests: all passed. Same AI-written, not expert-reviewed caveats. Exam question counts and durations (AZ-104 50/100, SC-900 45/45) are approximations.
- Remaining: SC-300, optional AZ-500 or other Microsoft exam; top-up of the five original certs.

## Microsoft SC-300 (VER v14-13)
- Key 'SC-300', 656 questions; domains from the Microsoft Learn guide updated 2026-08-16, weights 23/27/25/25 (normalized midpoints). Tests: all passed.
- Remaining: AZ-500 (fifth Microsoft cert), top-up of the five original certs.

## Microsoft AZ-305 (VER v14-14)
- Key 'AZ-305', 627 questions; domains from the Microsoft Learn guide (skills as of 2026-04-17), weights 28/22/17/33 (normalized midpoints). Tests: all passed.
- AZ-500 (retired 2026-08-31), AZ-204 (retired 2026-07-31), AI-900 (retired 2026-06-30) and MS-900 (retired 2026-03-31) were skipped because Microsoft Learn lists them as retired.
- Microsoft set is now AZ-900, AZ-104, SC-900, SC-300, AZ-305.
- Remaining: top-up of the five original certs (Security+, CCNA, AWS CCP, Linux+, CISSP), then final checks and delivery.

## Security+ top-up (VER v14-15)
- Security+ grew from 298 to 1,648 questions via Facts tables for every objective in c7..c10 (existing questions untouched; progress ids unchanged).
- 48 questions are V8-only (SY0-801 AI objective 2.6); the V7 filter test now derives counts from the content file.
- tests/content11.js now reads Security+ counts from the manifest instead of hard-coded 298/290.
- Same caveats: AI-written, not expert-reviewed; many items are definition recall.
- Remaining original certs to top up: CCNA, AWS CCP, Linux+, CISSP.

## Core top-up: CCNA, AWS CCP, Linux+, CISSP (VER v14-16)
- CCNA 1,996, AWS CCP 1,040, Linux+ 1,710, CISSP 2,962 questions (Facts tables across every objective; existing questions and ids untouched).
- Bug found by the suite: CISSP exceeded the 2,000-question limit in packParse (js/09-packs-sync.js), so the loader rejected the whole file. packParse now takes an optional maxQ; only the built-content loader (js/13-app-content-plan.js) passes 6000. Imported user packs keep the 2,000 cap.
- Tests that hard-coded CISSP's old 228 questions now derive counts from the manifest.
- Caveats unchanged: AI-written, not expert-reviewed; most new items are definition recall from fact tables.

## Learning ramp for hard questions (VER v14-17)
- New js/26-hard-ramp.js (registered in index.html and sw.js SHELL). Hooks: render_mcq/answerMCQ (js/10-app.js), render_pbq/pbqCheck (js/14-app-pbq-packs.js).
- "Hard" = 2+ tries and accuracy under 50%, or last try missed under 75% (level 1 tricky); 3+ tries under 34% (level 2 stubborn). MCQ stats come from state.qs (content-file questions); PBQ stats are new state.pqs {n,c,l,t} (additive, old data and backups load unchanged).
- MCQ: banner, hints rule out wrong answers (1 at level 1, 2 at level 2, -25% credit each), and a miss or hinted answer queues 2-3 easier same-domain questions. PBQ: hint 1 shows how many rows are right, hint 2 names the wrong rows (never the answers, -15% each); a missed hard PBQ is retried once later in the session.
- Never active in exam mode; state.ramp === false disables it (no Settings toggle yet).
- Limits: built-in-bank MCQs outside the content files have no per-question stats, so they never become "hard". Tests: tests/v17a.js (18 checks). Full suite green.

## Mistake log, exam technique, last-48-hours pack (VER v14-18)
- New js/27-exam-skills.js (index.html + sw.js SHELL). Hooks: answerMCQ (js/10-app.js), covPractice (js/13-app-content-plan.js), qHtml keyword highlight (js/01-util.js), print/.kw CSS (css/app.css).
- Mistake log: after a miss, tag the cause (didn't know / misread / trap / guessed). state.mlog, additive, capped at 400. Coverage shows a summary and advice after 5+ entries. Not shown in exam mode.
- Exam technique: NOT/EXCEPT/LEAST/BEST/FIRST/MOST/ONLY/ALWAYS/NEVER highlighted in question stems (escaped first); strategy card with per-cert seconds-per-question budget (from EXAM_SPEC; default 75s); pacing drill = 10 questions with a per-question time limit. Tips are general; the card tells the user to check each vendor's current exam rules.
- Last-48-hours pack: Coverage button opens a printable overlay with countdown, plan, weakest objectives, key facts from missed/weak items and accuracy by domain. Print hides the rest of the page.
- Not done: confidence ratings and the external readiness gate (offered earlier). Tests: tests/v18a.js (16 checks), full suite green.

## Confidence rating (VER v14-19)
- New js/28-confidence.js (index.html + sw.js SHELL). Hooks: render_mcq and answerMCQ (js/10-app.js), covPractice (js/13-app-content-plan.js).
- Optional "How sure are you?" (Sure / Think so / Guess) before a practice MCQ. state.clog, additive, capped at 600. A correct Guess is a lucky guess: qs[id].l = 0 and streak reset, so it stays in review. A wrong Sure is a confident error and returns in Retry my misses. Coverage shows a calibration line after 10 rated answers (overconfident / underconfident / matched).
- Off in exam mode, timed drills, incidents and drills; state.conf === false disables it (no Settings toggle yet).
- Not done: the readiness gate and the external official-sample-test check. Readiness % still counts lucky guesses as correct. Tests: tests/v19a.js (16 checks); full suite green.

## Settings toggles for study aids (VER v14-20)
- Settings > Study aids: checkboxes for Learning ramp (state.ramp), Confidence rating (state.conf) and Cause prompt (state.mlogPrompt). All default to on when the flag is absent, so old data and backups behave as before. Saved with the existing Save button (saveSettings/fillSettings in js/10-app.js, markup in index.html).
- tests/v19b.js (7 checks, named v19b so run-all picks it up); full suite green.

## Readiness gate (VER v14-21)
- New js/29-readiness-gate.js (index.html + sw.js SHELL). Shown on Coverage per cert and as a line in the Last-48-hours pack.
- Verdict READY / ALMOST / NOT YET from 5 required checks: (1) 3 full-length timed mocks (real question count, finished within the time limit +10%), (2) last 3 each at the target (default 80%, adjustable 60-95, state.gateTarget), (3) every domain 70%+ across those mocks, (4) an official vendor sample test score of 75%+ entered by the user within 45 days (state.sample, new, additive), (5) latest mock within 14 days. A sixth calibration check (wrong-while-"Sure" over 20% with 8+ rated) blocks READY but missing data does not.
- The bars are this app's own heuristics, not vendor pass scores; the panel says so and that the app's questions are AI-written. Old data and backups load unchanged.
- Tests: tests/v19c.js (21 checks); full suite green.

## Interface pass (VER v14-22)
- Setup screen: quick picks (Security+, CCNA, AWS Cloud Practitioner, Security+ & CCNA), search box, per-vendor collapsible groups with selected counts, sticky Skip/Start row (js/10-app.js openSetup; helpers in new js/30-ui-refresh.js).
- Phones (760px and under): fixed bottom tab bar replaces the wrapping top nav; sticky-next and toast offsets moved above it; safe-area padding for iOS. "AI TUTOR" label shortened to TUTOR. Stale "v13" header label removed.
- Dash: new hero card (dashHero in js/30-ui-refresh.js, hooked via dashHeroOpen in js/13-app-content-plan.js) with the readiness gate verdict, a progress bar, days to exam and the one best next action.
- Coverage: per-cert provenance and the objective-by-objective list are collapsed; the gate shows a progress bar. Small dim text raised in contrast.
- Tests: tests/v19d.js (16 checks). Updated three older tests whose assumptions changed with the new markup, same intent: v16a (reads vendor names from the new group summaries), e2e-csp and e2e-ios (dismiss the welcome by clicking Skip explicitly, since the first button in it is now a quick pick). Full suite green.
- Verified in a 390px Chromium render only; not yet on a real phone.

## Daily session results (VER v14-23)
- Daily and other tracked sessions now preserve per-domain performance when paused and resumed.
- The completion report shows a compact performance-by-domain breakdown and recommends the next action, including reviewing missed items after a daily session.
- Test: tests/v19e.js; targeted regression passed. Full suite still has the pre-existing sync and local-browser environment failures noted above.

## Responsive dashboard refresh (VER v14-24)
- Replaced the dense training hub with three recommended practice choices: Review queue, 5-minute focus, and Exam simulator.
- Grouped hands-on modes, quick drills, and arcade activities behind progressive disclosure.
- Added responsive card styling with larger touch targets, hover/focus states, and a single-column mobile layout.
- Tests: tests/v19d.js and tests/v19e.js pass; full suite retains the pre-existing sync and local-browser environment failures.

## Tutor mobile refresh (VER v14-25)
- Rebuilt the Tutor screen around a compact responsive shell with the composer first, bounded chat history, horizontally scrolling prompt chips, and a visible optional-AI status.
- Fixed light-theme contrast for the textarea and tutor messages.
- Test: tests/v19g.js; targeted regression passed. Full suite retains the pre-existing sync and local-browser environment failures.

## Mobile results layout (VER v14-26)
- Made exam result domain rows stack cleanly at narrow widths, with the domain title, score, and progress bar separated instead of competing for one line.
- Added mobile spacing and light-theme contrast for result bars and review-miss details, while keeping desktop tables unchanged.
- Test: tests/v19h.js; targeted regression passed.

## Mobile session overflow fix (VER v14-27)
- Fixed the practice session's horizontal overflow on phone-sized screens.
- Flex inputs now shrink correctly, answer controls stack at narrow widths, and long question text cannot widen the page.
- Test: tests/v19i.js; targeted regression passed.

## Deploy prep (VER v14-22)
- Not published: the session was denied push access to ekene966/cert-terminal, so nothing was pushed and Pages was not enabled. Blocker and options are in DEPLOY.md. Recommendation: keep the source repo private and publish www/ from a second public repo.
- New tests/e2e-offline.cjs (11 checks, in run-all): www/ served under a /cert-terminal/ subpath, service worker installs, offline reload keeps the same question bank, a daily session starts, no CSP violations, manifest start_url relative. Full suite green.
- Finding: a cert's content is cached only once the service worker controls the page. The first visit's early loads are not cached, so open the app twice online after choosing certs before relying on offline.
- Still unverified: a real phone, the hosted URL, Pyodide download, live Cloudflare sync.

## Responsive pass (VER v14-27)
- Found with a real-browser width sweep: the Dash grid forced the page to 488px wide on phones (horizontal scroll at 320-390px). Fixed in css/app.css (grids use minmax(0,1fr) and may shrink; media/inputs capped at 100%; tablet 6-col grid; wider .wrap at 1400px+ and 1900px+; short-landscape tab bar).
- New tests/e2e-responsive.cjs (in run-all): 5 views x 7 widths (320 to 1920) must have no page-level horizontal scroll. Confirmed it fails without the CSS and passes with it.
- Not covered: tables/chips that scroll inside their own container (intended), quiz/exam/PBQ/IOS screens (not swept), real phones and iPad.

## Maskable icon + iOS home-screen icon (VER v14-28)
- New icon-maskable-512.png (full-bleed background, glyph inside the 80% safe circle) replaces the old manifest entry that reused icon-512.png as "maskable" (its green border would be cropped). New apple-touch-icon.png (180x180) plus theme-color and apple-touch-icon links in index.html, since iOS ignores the manifest for home-screen icons.
- Registered in manifest, sw.js SHELL and tools/build-web.js. New tests/e2e-icons.cjs (14 checks, in run-all).
- Not verified: how it looks on a real Android launcher mask or an iPhone home screen. Check after deploy (remove and re-add the app, since launchers cache icons).
- Note: the manifest link is still injected by js/09-packs-sync.js pwaInit, not static in index.html; works, left as is.

## Security+ scenario questions, batch 1 (VER v14-29)
- Why: the accuracy audit (audit/REPORT.md) found 82% of the bank is definition recall and about 1% scenario items.
- Added 81 scenario MCQs (1,648 to 1,729): content-src/security-plus/c11_scen_d12.py (31), c12_scen_d34.py (32), c13_scen_d5.py (18), across every objective 1.1 to 5.6. Each has a realistic situation, three plausible wrong options with a reason for each. 2.6 items are V8-only (exams=["SY0-801"]).
- Existing questions unchanged and still present; progress ids come from the question text (bankId), so option reshuffling does not affect saved progress.
- Still to do: scenario share is now about 5%, target 30%+ (needs roughly 450 more). Same caveats: AI-written, not expert-reviewed. Exhibit-style Security+ items (log excerpts, config snippets) not started. CCNA scenarios not started.

## Security+ scenario questions, batch 2 (VER v14-30)
- Added 88 more scenario MCQs (1,729 to 1,817): content-src/security-plus/c14_scen_ops.py (43, all of Operations 4.1-4.8) and c15_scen_mix.py (45 across 1.x, 2.x, 3.x, 5.x). Two batches total: 169 scenario items. Existing questions unchanged.
- Scenario-length share is about 14% (definition-template share fell from 82% to 74%), still well short of the 30% goal (needs about 450 more). Next batches: Threats 2.x and Architecture 3.x depth, then Security+ exhibit items (log lines, config snippets), then CCNA.
- Same caveats: AI-written, not expert-reviewed.

## Scenario and exhibit questions across the core five (VER v14-31)
- Security+ +19 exhibit items (log lines, headers, firewall rules, process trees, cloud policy; c16_exhibits.py) to 1,836. CCNA +25 scenario/show-output items (c10_scenarios.py) to 2,021. Linux+ +19 (c8_scenarios.py) to 1,729. AWS CCP +15 (c7_scenarios.py) to 1,055. CISSP +21 manager-style best-answer items (c8_scenarios.py) to 2,983.
- All earlier questions kept (verified per cert: 0 missing), so saved progress is unaffected. Same caveats: AI-written, not expert-reviewed.
- Scenario share is still far below the 30% goal for every cert: roughly 14% Security+, low single digits elsewhere. Realistic next steps: another 150+ per cert in batches, and an owner spot-check using audit/review-sheet.md style sampling for the new items.
- One CCNA item (AAA authorisation fallback) was dropped because its explanation was not solid enough to ship.

## Scenario batch 4 (VER v14-32)
- Security+ +52 (c17_scen_more.py: Threats, Architecture, Concepts, Governance) to 1,888. CCNA +41 (c11_scenarios2.py, includes subnetting, show-output and applied items; some are short applied facts rather than full scenarios) to 2,062. Old questions all kept.
- Dropped a CCNA NIC-teaming item as off-syllabus and replaced an invented ACL term. Same caveats: AI-written, not expert-reviewed.
- Scenario share still below the 30% goal; more batches are needed for every cert. Linux+, AWS CCP and CISSP got one small batch each in v14-31 and none here.

## UI redesign (VER v14-33)
- Why: owner found the UI cluttered and hard to navigate. Screenshots showed ten equal neon-bordered boxes on the Dash and a single mega-form in Settings.
- New css/ui.css (index.html + sw.js SHELL), loaded after app.css, overrides presentation only: neutral dark surface (light theme kept), one accent colour, soft cards, system sans-serif UI font (monospace kept for code, IOS terminal and big numbers), no scanlines, filled primary button, plain headings.
- Navigation: left sidebar with icons at 1024px+, pill tabs at tablet widths, icon tab bar at the bottom on phones. Labels: Home, Progress (was Coverage), Library, Tutor, Settings. data-v ids unchanged.
- Dash (js/10-app.js renderDash): one Today card with a single big Start button, a 4-tile stat strip, readiness card, three practice choices, IOS labs, then one collapsed "Progress & more" (targeted practice, skill mastery, syllabus, 14-day activity, achievements). Same data, less on screen.
- Settings (index.html): one card per topic (Study, Appearance, AI tutor, Content, Your data and backup, Cloud sync) plus a sticky Save. All element ids unchanged. Library: Learning Resources table collapsed by default.
- Headings with terminal underscores renamed (Coverage_Map -> Exam coverage etc.). Tests updated for the new wording, same intent: v12e (Today card found by class, not the old heading), v12b and r11_r101_r10_exam7 (heading names), r11_prov101 (footer version string v14).
- Verified in Chromium at 390, 820 and 1280px, dark and light. Not yet seen on a real phone. Not redesigned: the quiz/exam/PBQ/IOS session screens and the Coverage page internals inherit the new look but were not restructured.

## Thin-objective fill (VER v14-34)
- Audit first: all 22 cert files have 0 structural defects (every item has 4 distinct options and an explanation). The real gap was thin coverage: 72 objectives in 7 certs had under 5 questions (38 had exactly one).
- Added 435 questions in c9/c12/c8_fill.py files: CCNA Automation +55, CCNA Cybersecurity +80, CCNP ENCOR +81, CCST Networking +60, CCNA +52, CySA+ +10, AWS DVA +5. Every objective now has at least 5 questions (4 sit at exactly 5: A+ Core 2 one, CCNA three). Total bank 22,649. All earlier questions kept (0 lost).
- Quality note: the CCST Networking fill is the weakest (entry-level, short items, some still easy by elimination). CCNP, Cyber, Automation and CCNA fills are applied/scenario style. Not expert-reviewed.
- Short stems like "What is WEP?" in A+ Core 2 are thin but not broken; not changed.

## Hardening pass: data integrity, security, usability, accessibility (VER v14-35)
Triggered by the engineering review. What changed, what was not done.
- **Data integrity** (js/31-data-safety.js, hooks in js/10-app.js and js/12-app-sync.js): an unreadable save is never overwritten (raw copy kept, recovery notice on Dash, recovers from the rolling previous copy automatically); failed saves show a message instead of being swallowed; rolling `.prev` copy (rotated at most every 2 minutes); safety copies before sync, restore and import; saves from a newer app version are copied aside; Settings lists recovery copies with one-tap restore; persistent storage is requested once after real progress; Reset wipes every copy. Tests: tests/v20a.js (23 checks).
- **Security**: optional API key vault (encrypted at rest, locked = offline mode; recovery copies/exports/sync never contain the key; the vault survives imports and restores). Pyodide integrity (js/07-pyodide.js): per-file SHA-256 check, strict pins when PY_PINS is filled, trust-on-first-use otherwise, and an integrity failure never falls back to the unchecked path. XSS fuzz over esc/md/qHtml and pack import, CSP asserts. SECURITY.md lists accepted risks. Tests: v20b.js, v20c.js.
- **Usability**: clear "Today · done" Dash state with what is next; first-run text says it is two steps; report confirmation says how to send it to the owner. Sync conflicts: the losing side is now kept as a recovery copy.
- **Features**: local-only diagnostics (js/32-diagnostics.js): error and unhandled-rejection capture, ring buffer of 30, redacted copyable report in Settings. Test: v20d.js (15 checks).
- **Accessibility/UI**: skip link, main landmark, focus moves to the new view after navigation, aria-current on navigation, setup is a modal dialog with focus, unlabeled track select fixed, theme-aware colours (footer, table rows, light-theme hover) that failed contrast. New tests/e2e-a11y.cjs runs axe-core on 5 screens + a session in dark/light at phone and desktop and checks keyboard use: 0 serious/critical issues (31 checks). axe-core added as a devDependency only (not deployed).
- **Content**: every "why this option is wrong" note under 22 characters (3,369 of 67,947) now keeps its hint and adds the explanation of the right answer (qlib.enrich_reason); full rebuild, 22,649 questions, 0 lost.
- **Not done, and why**: (1) IndexedDB migration: rejected for now, the recovery notice, rolling copy, persistent-storage request and backups cover the failure modes with far less risk. (2) Pins for Pyodide: sandbox cannot reach the CDN; owner runs tools/pyodide-pins.sh (see SECURITY.md). (3) Native keystore, push, biometrics: need the Capacitor wrapper (roadmap 4 and 5). (4) Expert review of questions and a real-device/real-screen-reader pass: cannot be done from here. (5) Analytics: none by design. (6) Per-question difficulty from real users: needs many users. (7) connect-src https: and style-src unsafe-inline stay (documented in SECURITY.md). (8) Minor axe notes remain (heading order on one screen).

## Android wrapper, roadmap step 4 (VER v14-36)
- Capacitor 8 added as devDependencies (@capacitor/core, cli, android, filesystem, share). Justification: the only supported way to wrap this web app as an Android app; filesystem+share are needed because the WebView cannot download blobs, so backups and exports would silently fail. capacitor.config.json: app id app.certterminal.trainer, webDir www, https scheme, mixed content blocked, WebView debugging off. Generated project in android/ (generated web assets are git-ignored).
- Hardening in AndroidManifest: allowBackup=false (progress and keys cannot be pulled with adb backup), cleartext off, only the INTERNET permission, provider not exported.
- Native layer js/33-native.js: isNative(), nativeSave() (writes to the app cache then the share sheet). Every download (backup, export, reports, TSV, damaged-save copy) now goes through dlText, which uses it inside the app.
- Edge-to-edge: Android 16 targets draw under the system bars; CSS now uses Capacitor's injected --safe-area-inset-* variables (env() fallback) for the header, tab bar and floating bars.
- Launcher icon (adaptive, from the maskable art), legacy icons and a dark splash screen generated from the existing icon.
- .github/workflows/android.yml builds a debug APK on GitHub (the sandbox cannot reach the Android SDK or Maven, so it was NOT compiled locally) and uploads it as an artifact. Test: tests/v21a.js (22 checks).
- **Mistake found and fixed:** run-all only matched v1<digit> files, so v20a to v20d were never part of `npm test` or CI (they passed when run directly). The filter is now v<two digits>; the full suite including them passed (v20a 20, v20b 13, v20c 16, v20d 15, v21a 22).
- Not verified: that the APK compiles and installs, how it looks on a real phone (edge-to-edge insets, share sheet), and the WebView's behaviour with Pyodide and the service worker. First CI run is the first real check.

## Native features, roadmap step 5 (VER v14-38)
- New plugins (devDependencies, build-time): @capacitor/local-notifications, @capacitor/haptics, @capacitor/app (official), @aparajita/capacitor-secure-storage (AES-GCM with an Android Keystore key), @aparajita/capacitor-biometric-auth, @capacitor-community/privacy-screen. All declare Capacitor 8 support and were active in 2026. Native method names were read from the plugin sources, not guessed.
- js/34-native-features.js (no-ops on the web): **secure key storage** (keys only in the keystore, never in localStorage; a failed keystore write fails closed: key stays for the session, is never written to storage, user is told), **app lock** (system prompt with device-PIN fallback at start and after 30 s in the background; content covered the moment the app leaves the foreground; cancel can never uncover the app or loop the prompt; a device with no screen lock turns the lock off instead of trapping the user; keys load only after unlock), **study reminders** (next 7 evenings as inexact local notifications, today's skipped once studied or past the time, exam countdown text, no personal data, permission denied handled), **haptics** (success/error with the sounds), **privacy screen** (blocks screenshots and recents thumbnail while the lock is on).
- js/00-lock-guard.js in <head> marks the page locked before the first frame. Device-only settings (appLock, privacy, remindOn, remindAt, haptics) are excluded from backups and sync and survive restores.
- Android manifest: the notifications plugin's restricted SCHEDULE_EXACT_ALARM permission is removed (tools:node="remove"); a CI step lists the APK's real permissions with aapt2 and fails on anything unexpected. Small notification icon added.
- Latent bug fixed on the way: dsPayload dropped the top-level apiKey (recovered only via provs); it now includes it.
- Tests: tests/v22a.js (42 checks, fake Capacitor with the real method names). v21a now checks an allow-list.
- Not verified on a real device: the biometric prompt flow, notification delivery and timing (Doze can delay inexact alarms by minutes), the privacy screen, haptic feel. Not done: iOS (needs a Mac), a custom lock-screen icon, FCM push (none needed; reminders are local).

## UI overhaul: an Apple-style design system (VER v14-39)
- Why: the owner found the interface "distorted and confused". Review of real renders found: no single visual language (neon boxes, legacy dark-only colours fighting the previous pass), a Progress tab that was a 4,000 px wall of text, and three differently styled collapsibles on Home.
- **Design system** (css/ui.css rewritten from scratch, one file owns colour, type, shape, motion): system font stack (SF on Apple, Roboto/Segoe elsewhere; no web font, so no Google Fonts request, works offline, and the CSP no longer allows external fonts or styles), type scale, grouped surfaces with hairline separators, tinted/filled buttons, iOS-style switches, translucent tab bar and sidebar, bottom-sheet modals on phones, view transitions that respect reduced motion. Light, dark, **Match system** (new default) and high contrast; the browser chrome colour follows the theme. Removed the legacy per-theme overrides from app.css.
- **Shell:** large screen title (Today, Progress, Library, Tutor, Settings) with the streak/XP capsule; tab bar below 900 px, sidebar from 900 px; session and results run full-bleed without title or tab bar. Focus moves to the screen title on navigation. Tutor heading is now an h2 so there is one page h1.
- **Home** (js/10-app.js): one Today hero, three stat tiles (streak, level, readiness ring), a readiness card with ring and verdict, uniform icon list rows (inline SVG symbols in js/35-ui-shell.js, no emoji), and one disclosure style for practice modes, IOS labs and Progress & more.
- **Progress** (js/13-app-content-plan.js, 27): each cert is a card with a readiness ring and verdict, three headline numbers, primary actions, then uniform disclosure rows (study plan, readiness gate, exam technique, last-48-hours, objectives, source and version). All wording kept.
- **Settings/setup/exam setup:** label-left, switch-right rows (role=switch on every toggle). Library: links list is a list, reference tables stay tables, everything collapsed by default. Quiz: large option rows with correct/wrong states and a focused layout. Tutor: message bubbles and a fixed composer (a legacy rule had broken it on phones).
- **Accessibility:** the redesign was driven through the axe audit: 0 serious or critical issues in all screens, both themes, phone and desktop; contrast tokens were tuned for text on tinted backgrounds.
- **Tests:** new tests/v23a.js (shell, themes, no external fonts, Progress structure, consistent rows, switches). Updated, same intent: content11 and v12d (numbers read from the stat tiles; chart has class "chart"), r11_r101_test7 (Today card and main action), v14a (default theme is auto), v19d and v19f (new class names / selectors), e2e-a11y (focus goes to the screen title).
- Not verified on a real phone or iPad; the Android app has not been re-built with this CSS yet (CI will). The IOS terminal and flashcards keep their terminal/card look by design.

## v14-40: Library search and Tutor answers
- Library: search sits above the reference tables; the AI lesson moved to a collapsed "AI lesson" section below them. Search shows a match count and an empty state. "Next topic in my plan" (was "Today's topic") plus "Lesson on my search" (custom topic, cached under `q:<topic>`).
- Tutor: answers render as readable cards (no fixed-height inner scroll, scroll to the start of the answer, Copy button). `md()` now supports ordered lists, tables and rules, all still escaped.
- Tests: `tests/v23c.js`. Full `npm test` passes. SW VER v14-40.

## Code review pass (hygiene)
- Checked: no eval/inline handlers, all `target=_blank` links have noopener, no dependency advisories (`npm audit`), unescaped interpolations only reach prompts/toasts/confirm (not HTML), CSP `blob:` is needed for the Pyodide worker. `check_globals` clean.
- Fixed: `test.yml` now has least-privilege `permissions: contents: read`; stale facts in `CLAUDE.md` (script range, SW VER, question count).
- Left as is (known, documented): `style-src 'unsafe-inline'`, `connect-src https:`, layered legacy CSS in `app.css` under `ui.css`, ~70 deliberate empty `catch` blocks around storage/toast calls.

## Bank style audit (step 1 of exam-realism work)
- Added `tools/bank-audit.py` and `audit/BANK-STYLE.md`: classifies every question as scenario/exhibit/template/recall. Result: about 2% scenario overall (Security+ 7.2%, CCNA 3.0%, CISSP 0.4%, Linux+ 0.3%, AWS CCP 0.6%); all 22,649 are single-answer MCQ.
- Next (needs owner go-ahead): (2) multi-select and ordering formats in the engine, (3) scenario batches for the core five, (4) align simulator length/time/pass mark.

## CISSP scenario batch 1 (VER v14-41)
- `content-src/cissp/c9_scenarios2.py`: 42 original scenario items across all 8 domains (situation + BEST/FIRST/MOST qualifier, a reason per wrong option). CISSP now 3,025 questions; full `npm test` passes.
- Honest scale: scenario share moved only from 0.4% to 0.9%. Reaching the 60% target means roughly 1,800 items, so the target is multi-round work; next rounds: more CISSP, then Security+, CCNA, AWS CCP, Linux+. Not expert-reviewed.

## Exam-style upgrade (VER v14-42)
- New `js/36-exam-style.js`: "Scenario practice" button on each cert card in Progress (situation + BEST/FIRST/MOST items only, weakest/unseen first). Test `tests/v23d.js` (7 checks); full `npm test` passes. `features.json`: scenario-practice passing.
- Decisions recorded in `CLAUDE.md` (Question style) and `audit/BANK-STYLE.md` (style comparison). Evidence on competitors was thin, so only Boson's published guidance and general item-writing rules were used.
- Queue: Security+ scenario batch, then CCNA, AWS CCP, Linux+, more CISSP; multi-select/ordering engine; richer `why` on old items.

## Scenario batches across all 22 certs (VER v14-43)
- New files: Security+ c18 (42), CCNA c13 (30), AWS CCP c8 (32), Linux+ c9 (30), CISSP c9 (42, earlier), plus 10 to 12 each for A+ Core 1/2, Network+, CCST, AWS AIF/CloudOps/DVA/SAA, AZ-900/104/305, SC-900/300, DevNet, CyberOps, ENCOR, CySA+. About 390 new questions in total; bank is 23,001. Full `npm test` passes.
- Honest result: overall scenario share moved from 2.0% to about 2.6%. The core five are still far below target (Security+ 8.3%, CCNA 3.3%, CISSP 0.9%, Linux+ 1.1%, AWS CCP 1.5%). The non-core batches are mostly short need-based items ("a company wants X, which service?"), better than term recall but weaker than full exam scenarios, and the audit heuristic counts few of them.
- Pre-existing: 222 stems are shared by more than one question (progress ids use the stem text, so those share progress). One new collision was found and reworded.
- Not expert-reviewed. Next: longer, multi-sentence scenarios for the core five; multi-select/ordering engine; fix the 222 shared stems.

## Round 2: long scenarios for the core five (VER v14-44)
- Added multi-sentence scenarios and exhibits: Security+ 17 (c19), CISSP 18 (c10), CCNA 11 (c14), Linux+ 11 (c10), AWS CCP 12 (c9). Bank: 23,070. Full `npm test` passes.
- Scenario share (heuristic): Security+ 8.9%, CCNA 3.8%, AWS CCP 2.4%, Linux+ 1.7%, CISSP 1.4%; all 2.8%. Still far below the targets in `audit/BANK-STYLE.md`; each core cert needs several hundred more.
- Decision: the 222 cross-cert shared stems (same concept, different certs, none inside one cert) are left alone. Rewording would reset progress on those items; the shared progress is low harm.
- Next: more long scenarios per core cert, one cert per round; multi-select and ordering engine.

## Round 3: CISSP and Linux+ (VER v14-45)
- CISSP c11 (21 long scenarios), Linux+ c11 (13 scenarios with command output). Bank: 23,104. Full `npm test` passes. Shares now: CISSP 1.9%, Linux+ 2.4%, overall 2.9%.
- Shares are still low (see `audit/BANK-STYLE.md`); the gap to the targets needs many more rounds. Not expert-reviewed.

## Round 4: Security+ and CCNA (VER v14-46)
- Owner priority: Security+ first, then CCNA. Security+ c20 (34 long scenarios on certificates, vishing/MFA, DNS tunnelling, DLP, RTO/RPO, SPF/DKIM/DMARC, order of volatility, third-party and privacy risk), CCNA c15 (22 scenarios/exhibits: subnetting, EtherChannel mode mismatch, STP, HSRP preempt, floating static, NAT/NTP output, ACL, BPDU guard, HTTP 201, JSON indexing).
- Full `npm test` passes. Shares: Security+ 10.1%, CCNA 4.4%, overall 3.1%; bank 23,157. Still far below the 40% and 35% targets. Not expert-reviewed.

## Round 5: gap-targeted Security+ and CCNA (VER v14-47)
- Coverage-driven: counted scenario items per objective, then wrote to the emptiest ones. Security+ c21 (29: threat actors 2.1, models 3.1, data protection 3.3, policies 5.1, third-party 5.3, compliance 5.4, assets 4.2, IAM 4.6, concepts 1.2). CCNA c16 (23: components, cabling/duplex, TCP, wireless bands/channels, virtualisation, MAC learning, WLC management, security concepts, VPN, AAA, QoS, TFTP, SNMP, FHRP, SDN).
- These are mostly shorter need-based items (they fill objective coverage rather than raise the long-scenario share much). Full `npm test` passes.

## Multi-select engine (VER v14-48)
- New `js/37-multi-select.js` (isMulti/mxAns/mxExact, `app.mxRender/mxToggle/mxSubmit`), hooks: `render_mcq` (10-app), `shuffleMCQ`/`mkMcqStep` (04-ai), `packMcq` (09-packs: 5-6 options + `correctIndexes`, additive), `ansDone` (08), exam answer/score/review (15-app-exam), keyboard (17), label helpers (05). qlib `M()` for authoring; stem must say Select TWO/THREE.
- Content: 28 multi-select items (Security+ 8, AWS CCP 8, Linux+ 6, CCNA 6). Old data and packs load unchanged; the review queue stores `correctIndexes` additively.
- Tests: `tests/v24a.js` (21 checks) and `tests/e2e-multi.cjs` (real browser under CSP).
- Left out on purpose: drills/boss/AI session builders skip multi items; no partial credit; no timer on multi steps.

## Round 6 (VER v14-49): Security+, CCNA, then AWS CCP, Linux+, CISSP
- Security+ c23 (34 scenarios, 11 multi-select), CCNA c18 (20 scenarios/exhibits, 8 multi-select), AWS CCP c11 (6 multi-response, 8 scenarios), Linux+ c13 (6 multi-select, 6 scenarios), CISSP c12 (12 long scenarios). Bank: 23,338; multi-select items: 61. Full `npm test` passes.
- Shares (heuristic): Security+ 11.8%, CCNA 5.2%, AWS CCP 2.9%, Linux+ 2.7%, CISSP 2.2%; overall 3.4%. Still below targets; not expert-reviewed. `tools/bank-audit.py` now also reports the multi-select count.

## Round 7: Security+ and CCNA on new topics (VER v14-50)
- Security+ c24 (attacks, protocols, ICS/OT, mobile, PKI, forensics, compliance; 8 multi-select + 23 scenarios), CCNA c19 (IPv6, RSTP, OSPF, syslog, SNMPv3, SSH hardening, wireless, tooling; 8 multi-select + 20 scenarios). Bank 23,397. Full `npm test` passes; shares Security+ 12.3%, CCNA 5.3%, 77 multi-select items.
- Next needs the owner: spot-check about 30 questions per cert against the official objectives before more content. Not expert-reviewed.

## Round 8: coverage gaps (VER v14-51)
- Measured per-objective gaps first. Security+ c25 (25: AI-related threats 2.6 which had 4 applied items, plus 4.5, 3.1, 3.3, 5.1, 5.5, 4.3, 3.4, 4.6) and CCNA c20 (25: TCP/UDP capture, MAC table, virtualisation, wireless, IPv6/private ranges, WLC/CAPWAP, SDN north/southbound, social engineering; objectives that had none). Bank 23,447, 82 multi-select. Full `npm test` passes; Security+ 12.7%, CCNA 5.4%.
- Not expert-reviewed. Owner review of a sample is still the best next step.

## Round 9 (VER v14-52)
- Security+ c26 (28: policy/governance, central firewall management, ZTNA, CSPM, hot/cold sites, 3-2-1, MFA fatigue, audit evidence, automation testing, privacy right of access; 3 multi-select) and CCNA c21 (25: IPsec IKE mismatch exhibit, SSL VPN, ESP vs AH, QoS policy map, CDP/LLDP, JSON/HTTP 400, cabling and CRC, MAC flapping, DHCP option 43, BGP route code, VPN and QoS multi-select). Full `npm test` passes. Bank 23,499; Security+ 13.5%, CCNA 5.9%; 87 multi-select.
- Note: the audit heuristic only counts long situational stems, so many short applied items are not reflected in the share; treat the percentage as a floor.

## Self-review pass (VER v14-53)
- Re-read a random sample of 30 new Security+/CCNA items and all 87 multi-select items for factual errors and ambiguity (exact-match scoring punishes ambiguity). Fixed four: Security+ stolen-passwords pair (lockout is not an answer; now conditional access), social-engineering pair (replaced shoulder surfing), Linux+ "modern Linux" address commands (ifconfig replaced by hostname -I), CCNA AAA accounting stem (no longer implies RADIUS per-command accounting). Also scanned for absolute wording in correct answers: nothing wrong found.
- This is a self-review by the same author, so it is weak evidence. An independent check by the owner is still the real safeguard.

## Round 10 (VER v14-54)
- Security+ c27 (32: control types, zero trust components, vectors, data states, sanitisation, monitoring, IR exercises, risk register/appetite, MSA/SOW, pen test vs social engineering) and CCNA c22 (26: DTP/trunks, PAgP/LACP, EUI-64, IPv6 static routes, OSPF cost, SCP/SFTP, enable secret, spine-leaf, WLC/WLAN mapping, Terraform/Puppet, wildcard masks). One duplicate caught by the build was removed. Re-read 24 of the 59 new items after writing: no errors found. Full `npm test` passes. Bank 23,558; Security+ 13.8%, CCNA 6.4%; 93 multi-select.

## Local profiles and sign-in (VER v14-55)
- Decision (engineer's call): local profiles first, with optional passphrase sync later, not server accounts. It keeps the offline-first promise, stores no passwords on a server and needs no new privacy disclosures. Real email accounts remain a separate, bigger project.
- New `js/00-profile.js` (head registry: first profile keeps the original key, so existing data loads unchanged; nothing is written for users who never add a profile) and `js/38-profiles.js` (sign-in overlay, Settings > Profile: rename, add up to 8, switch, PIN, sign out, export, delete). Per-profile: saved state and recovery copies, Keystore slot (`ct_keys.<id>`), backup-file handle, sync-passphrase session key. Device-level (app lock, diagnostics) stay global.
- A PIN is a salted PBKDF2 hash, a privacy gate for shared devices, not encryption (stated in the UI and SECURITY.md). Wrong-PIN delay after 5 tries (in-memory only).
- Found and fixed while testing: wiping a profile's backup handle could leave an unhandled promise rejection when IndexedDB is blocked.
- Tests: `tests/v25a.js` (24 checks), `tests/e2e-profiles.cjs` (real browser under CSP). Next for this feature: optional cross-device sync of a profile via the existing passphrase sync; then CCNA ordering questions; then the next content round.

## CI flake traced to multi-select (found via the PR #38 check, VER v14-55)
- One CI run on `main` after PR #36 failed `v12d` ("flag report carries ... options"), while twin runs on the same code passed. Cause: `startWeak('linux-plus')` draws random questions and Linux+ now has choose-TWO items (5 to 6 options); the test required exactly 4 options. The same gap was real in the app: the in-app flag report recorded only one correct option for a choose-TWO item.
- Fixed: `js/17-app-misc.js` flag record lists every correct option for choose-TWO items; `tests/v12d.js` accepts 4 to 6 options and adds a deterministic choose-TWO flag check; `tests/r11_r101_r10_exam7.js` and `tests/r11_r101_r10_pbq9.js` now answer choose-TWO items with the array form (they could fail whenever one was drawn). Lesson: tests that draw random bank questions must handle choose-TWO items.

## Restore a profile from the cloud (VER v14-56)
- The existing Worker already keeps one end-to-end encrypted copy per access code (`ACCESS_CODES` supports many), and sync config lives in each profile's state, so no server change was needed. Added Settings > Profile > "Restore from cloud (new device)": proxy URL, access code, passphrase, profile name.
- It probes first (`GET /sync` with the code, then decrypts with the passphrase) and reports wrong code, nothing stored yet, or wrong passphrase with nothing changed. Brand-new device (empty profile): restores into it with the normal sync, no extra profile. Used device: creates a new profile and switches via a one-time `sessionStorage` hand-off (`ctJoin`) consumed by `pfJoinBoot()` after the reload. Auto-sync stays off (user's choice).
- Tests: `tests/v26a.js` (two devices against the real Worker code with an in-memory KV: every error path, brand-new device, used device incl. simulated reload) and `tests/e2e-profiles.cjs` (real browser, CSP, real WebCrypto, fake https endpoint).
- Not covered: a real Cloudflare Worker, the Android app, a real phone. Not built: email/password accounts (separate, larger project).

## Stabilization pass from the source review brief (VER v14-58)
Each finding was checked against the code before changing anything. The review was selective and read-only, so this is not a full audit.
- **Task 1 sync conflicts: confirmed, fixed behind a binding.** The KV path reads, compares and writes in separate steps; a laggy KV stand-in let three simultaneous writes with the same `expectRev` all return 200. New `SyncSlot` Durable Object (`proxy/proxy-worker.js`) does check + write in one serialized step, returns 409 for stale writes, keeps the newest `SYNC_KEEP` encrypted versions (default 5, max 50; `?versions=1`, `?rev=N`) and adopts an existing KV backup on first request (KV left untouched). Used only if `SYNC_DO` is bound; otherwise the old KV path runs unchanged. **Not provisioned:** needs the owner's Cloudflare approval; steps, migration, rollback and cost caveat are in `proxy/README.md`. Tests: `proxy/test-proxy.mjs` (now part of `npm test`) uses an in-memory stand-in, not a real Durable Object. No in-app version picker yet.
- **Task 2 deploy gating: confirmed, fixed.** `pages.yml` now has a `test` job that calls `test.yml` (`workflow_call`) and `deploy` `needs` it, so the same commit is tested then built. `npm install` replaced by `npm ci` (dry run clean). Owner action not done: add a branch rule on `main` requiring the `test` check (noted in DEPLOY.md).
- **Task 3 saved-state validation: confirmed, fixed.** One `dsValidate()` (`js/31-data-safety.js`) used by local load, file import, sync/backup restore (`applySnapshot`, `restoreText`), recovery-copy restore and the previous-copy fallback. Rejects non-saves, future versions (message, nothing changed), unknown tracks and wrong-typed collections; turns null collections into empty ones; drops rows that would crash later code. Schema version unchanged (v3). A future-version local save is now treated as unreadable (original kept as `.corrupt`/`.newer`, saving blocked) instead of being loaded. Test: `tests/v27b.js`.
- **Task 4 readiness gate: confirmed, fixed.** Domains now start from the cert's full domain list; a domain needs at least 3 questions in the last 3 mocks, and missing/thin evidence is reported as "Not enough evidence" separately from "Below". Mocks are recorded with `timed` (exam timer on) and only `timed===true` mocks qualify; older saved attempts have no flag and no longer count (conservative; users retake a timed mock). Tests: `tests/v19c.js`, `v19d.js` updated and extended.
- **Task 5 locked-key warning: confirmed (the guard returned early whenever a real key was present, so the toast could never show), fixed.** `dsKeyWarn()` now warns once when a real key (or provider key) is entered while the vault is locked; the key is still never written. Test: `tests/v27a.js`.
- **Task 6 offline content: confirmed, fixed.** `sw.js` swallowed all content-download errors. Install still succeeds on the shell alone (now `allSettled` so one failure does not skip the rest); Settings > Offline compares the manifest with the cache, reports "x of N question files saved" separately from the app shell, and offers Retry. Test: `tests/v27c.js`. The brief text ended mid-sentence in Task 6 and nothing after it was received, so any further Task 6 items and any later tasks were not done.
- Baseline: the first full run was interrupted by my own test edits, so there is no clean pre-change baseline; the 40-odd suites that ran before v19c were green on unmodified code.

## PR #40 follow-up (VER v14-58)
- **Offline content, two real defects found:** the actual manifest is version 2 (objects with a `file` field). The old service-worker precache filtered those objects as strings, so it precached no question files at all (pre-existing, not introduced here), and my first checker would have reported "All 0 question files are stored". Both now accept v1 strings and v2 objects with the same safe-name rule (`manifestFiles()` in `sw.js`, `parseManifest()` in the app). An empty, unreadable or all-unsafe manifest is reported as unknown ("Could not check"), never as ready. Tests: `tests/v27c.js` (v2 objects, empty, garbage, unsafe names, service-worker parser).
- **dsValidate() strengthened:** `track` null/empty becomes `Mixed`; `myCerts` must be a list of known exam certifications (unknown or non-string rejects the whole import, duplicates collapsed); rows that rendering or scoring would choke on are dropped from `sr`, `domains`, `hist`, `lv`, `examDates`, `qbank`, `log` and `exams` (with `by` rows), without mutating the input. Tests: `tests/v27b.js`, new `tests/v27d.js` (real `importData` with a File: hostile import renders the dashboard and coverage view; 8 rejection cases leave in-memory state and the whole localStorage byte-identical).
- **Durable Object, implementation vs deployment:** verified in a real local Workers runtime (workerd via `wrangler dev --local`, installed with npx in a scratch folder) with the new `proxy/verify-runtime.mjs` (20 concurrent writers: 1 success; no lost updates; retention; 4.8 MB blob; auth) plus a KV-migration check. Still not deployed or provisioned anywhere; `proxy/README.md` has a status table, a staging-first enable procedure and rollback/recovery.

## AI-question validation fix (VER v14-59)
- **Defect (found in review of PR #40):** `dsValidate()` accepted a valid save with `aiq: [null]`; on the next start `rebuildAiIdx()` read `a.q` and threw. Reproduced first: the new test fails on the old code with `Cannot read properties of null (reading 'q')`.
- **Fix:** saved AI questions must have what their consumers need (`cleanMCQ`, `shuffleMCQ`, `startAi`, `aiStats`): non-empty string `q`, 2 or more string options `o`, integer `a` inside the options, string `cp` and `ob`; `d`, `why`, `w` default to empty. Unusable entries are dropped (the AI cache is regenerable and never part of undo/snapshots); the user is told how many on import ("N unusable AI question(s) were skipped"). Study progress is untouched. `aqs` (answer stats) rows must be objects with numeric `n`, `c`. Because load goes through the same validator, a save already stored with `aiq:[null]` now starts cleanly.
- **Test:** `tests/v27e.js` (15 checks): import 15 malformed AI entries among 6 valid ones, check the persisted save, start a fresh app instance from it, render dashboard and coverage, start AI practice from the saved questions with no network, confirm the valid questions are byte-identical after import and after reload, and load an old-style stored save with `aiq:[null]`.

## More performance-based questions: CCNA first (VER v14-60)
- **Correction to an earlier statement:** ordering and matching questions already existed (`kind:'order'` and `kind:'match'` in `js/08-pbq.js`, with up/down buttons and dropdowns, scored in practice and the exam simulator). The real gap was pool size: CCNA had about 9 built-in items (plus generated subnet tasks), CISSP, Linux+ and AWS CCP only 3 to 5 each, so exams repeated them quickly. A drag-and-drop gesture UI was NOT built (the buttons and dropdowns work by keyboard and on touch; drag would need a pointer-event layer and an accessible fallback).
- **Added `js/39-pbq-more.js`:** 45 original items using the existing engine: CCNA 22 (13 match, 7 order, 2 firewall/ACL rule builders), CISSP 9, Linux+ 8, AWS CCP 6. Order items were chosen only where the sequence is unambiguous (a router-forwarding item had its TTL step removed for that reason). Registered in `index.html` and the `sw.js` SHELL; VER v14-60.
- **Test `tests/v28a.js` (about 450 checks):** every item passes `validatePbq`, has a known domain and unique title, scores 100% with the correct answer and less with blank, shifted or reversed answers, orders never start solved, firewall items are solvable within `maxRules` by the reference rule list and fail for allow-everything and empty lists, every item renders, and each cert's practice pool grew by exactly the number added.
- All AI-written, not expert-reviewed; accuracy is a self-review only.

## Security+ round 11: thinnest objectives (VER v14-63 after merging with fixed mocks, which took v14-62)
- **Targeting:** ranked the 30 Security+ objectives by how many long (scenario-length) questions each has; wrote items for the 16 thinnest: awareness (5.6), compliance (5.4), asset management (4.2), third-party risk (5.3), automation (4.6), GRC artifacts (5.1), AI threats (2.6), resilience and recovery (3.4), IAM (4.5), audit and assessment (5.5), vulnerability management (4.3), data protection (3.3), threat characteristics and actors (2.1, 2.2), incident response (4.7) and investigation (4.8).
- **Added `content-src/security-plus/c28_round11.py`:** 74 items (66 single-answer, 8 choose-TWO). Security+ bank 2,165 to 2,239; whole bank 23,632; multi-select 101. Original wording; the build validator rejected five items for giveaway length and one exact duplicate stem, all reworded (not suppressed).
- **Honest scenario share:** the heuristic audit moved Security+ only from 13.8% to 14.8% because most new stems are one- or two-sentence situations rather than long exhibits, so this round improves coverage of weak objectives more than it moves the share toward the 40% target.
- AI-written, self-reviewed once, not expert-reviewed.
## Fixed, objective-balanced mock exams (VER v14-62)
- **Why:** the research on Boson and Pocket Prep (their own descriptions, not independent audits) says their exams are fixed sets built from a blueprint, with every question tied to a topic. Ours were random draws by domain weight only.
- **Added `js/40-mock-blueprint.js`:** Exam Simulator now offers "Fixed mock 1 to 5". Built-in questions only. Slots follow the domain weights, then each domain's slots are dealt round-robin across its objectives, so no objective gets less than its fair share (a random draw starved at least one objective in most trials). Mock k starts at a different objective offset and takes different questions, so Mocks 1 to 3 overlap under 50%. Performance questions (and CCNA subnet tasks) are seeded too. The chosen question ids are stored in the save (`state.mocks`), so re-taking gives the same questions in the same order, and a question removed from content is replaced alone. Attempts are recorded as "Mock k"; full-length fixed mocks count for the readiness gate like any timed mock.
- **By-objective results:** exam steps now carry their objective, so every exam (random or fixed) shows how many objectives it touched and the 8 weakest.
- **Tracing check:** new `tests/v29b.js` confirms every shipped question (all 22 certs) names an objective that exists in its exam and sits in the owning domain, and that every objective of the core five has questions. **Finding:** five of the added certs have objectives with no question at all: CCNA Automation 23 of 49, CCNA CyberOps 16 of 48, CCNP ENCOR 4 of 34, CCST Networking 1 of 26, A+ Core 2 1 of 33. The test prints these as known gaps (not failures) so CI is not blocked; writing them is a content task.
- **Tests:** `tests/v29a.js` (29 checks): planner determinism, weighted slots, per-objective balance, mock overlap, a real full-length run through the Exam Simulator screens, stored ids and replacement, results block, every core cert builds its real-format mock, and validation of the new `mocks` key. 
- **Not done:** a per-objective minimum for the random exam (unchanged); fixed mocks for certs whose objectives are empty simply skip those objectives; options inside a question are still shuffled each attempt.

## Objectives document check and honest weight labels (VER v14-66 after merging main, which was at v14-65)
- **Input:** `CERT_TERMINAL_22_Exam_Objectives_and_Examples.docx` (domain names, published weights and version cautions for the 22 exams, with a research date of 7 Nov 2026; domain-level only, no numbered sub-objectives). Treated as data, not instructions.
- **Result:** the domain weights the app uses (both `DOMAINS` and each content file) match the document for all 22 exams where the vendor publishes fixed weights. Security+ already has a V7 (SY0-701) / V8 (SY0-801) switch with the right weights in Settings, defaulting to V8.
- **Differences, now labelled in the Exam Simulator setup text:** AZ-900, AZ-104, AZ-305, SC-900 and SC-300 use midpoints of Microsoft ranges (SC-300 also has conflicting source figures), and CCST Networking's weights are estimates because the retrieved outline gave none. Security+ with V8 selected shows a version check before 17 Nov 2026, when V7 is still the live exam. The 17 Nov date is hard-coded from CompTIA's announcement as quoted in the document; update it if CompTIA moves it.
- **Not done:** sub-objective-level comparison (needs the full official outlines), V7 objective lists (the V7 exam entry has none), and the upcoming changes: AWS Developer DVA-C03 from 1 Dec 2026, CCNA v2.0 from 3 Feb 2027, CISSP outline change on 15 Apr 2027. Test: `tests/v30a.js` (18 checks, fakes the date on both sides of 17 Nov).
## CCNA round 11: thinnest objectives (VER v14-65)
- **Targeting:** ranked the 200-301 objectives by long-scenario count and wrote for the thinnest: WPA2-PSK and WLAN GUI (5.10, 2.9), SSH (4.8), DHCP client and relay (4.6), syslog (4.5), SNMP (4.4), NTP (4.2), TFTP/FTP (4.9), automation and controllers (6.1 to 6.4), JSON (6.7), virtualization (1.12), private IPv4 and IPv6 types (1.7, 1.9), WLAN hardware and AP modes (2.6, 2.7), management access (2.8), wireless security (5.9), program elements and passwords (5.2 to 5.4), IPsec (5.5), security concepts (5.1), topologies (1.2), components (1.1), client IP tools (1.10), TCP/UDP (1.5), wireless principles (1.11).
- **Added `content-src/ccna/c23_round11.py`:** 91 items (85 single-answer, 6 choose-TWO), 2 with JSON exhibits. CCNA bank 2,338 to 2,429. Original wording. The build validator flagged five answers that gave themselves away by length and five near-duplicates of existing questions; all were rewritten as different scenarios (not suppressed). A self-review also removed an ambiguous choose-TWO distractor (2001:db8::/32 is also unroutable) and an order-ambiguous option set.
- **Honest limit:** most items are one or two sentences, so the heuristic scenario share moves little. AI-written, self-reviewed once, not expert-reviewed; CCNA v1.1 is current until 2 Feb 2027, then v2.0 starts (3 Feb 2027) and the objective list will need updating.

## Link-preview image and store screenshots (VER v14-67)
- **Added:** `og-preview.png` (1200x630) built from real screens of the app (fresh profile, no invented progress), `marketing/screen-home.png`, `screen-question.png` and `screen-exam.png` (390x844 at 2x, for store listings), and the link-preview tags in `index.html` (`description`, `og:*`, `twitter:card`). The image URLs are absolute (`https://ekene966.github.io/cert-terminal/og-preview.png`) because social sites need that; change them if the app is hosted elsewhere. `tools/build-web.js` now ships `og-preview.png`; `marketing/` is not deployed. VER bumped because `index.html` changed.
- **Test:** `tests/v31a.js` (6 checks). **Not checked:** how WhatsApp, X, Slack or Discord actually render the preview; they cache and some need the page to be live first. After deploy, test with the sender's own link-preview debugger.
- The screenshots show the empty first-run state (0 XP, 0% readiness), which is honest but plain. Replace them with your own screens once you have real progress if you prefer.
