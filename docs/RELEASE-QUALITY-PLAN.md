# Release-quality improvements: separate review track

Repository: ekene966/cert-terminal
Working branch: improvements/release-quality

## Scope
This track contains the seven recommendations added after the original 14-task stabilization brief. Do not duplicate or overwrite Claude's active sync, storage, readiness, deployment-gating, or service-worker stabilization work. Coordinate before editing overlapping files. No merge or deployment is authorized by this document.

## Status of this proposed commit
Adds dependency-update configuration, a bug-report template, a PR checklist, and this plan. It does not implement runtime changes or establish that any tests pass. No full application suite, browser test, hosted integration, or native-device check has been run for this proposal. Existing application files and workflow jobs are unchanged.

## 1. Dependency maintenance
Proposed: .github/dependabot.yml schedules weekly npm and GitHub Actions updates. Related minor/patch updates are grouped; major updates remain separate. No auto-merge is configured. Before enabling on the default branch, verify GitHub accepts the configuration and required tests apply to dependency PRs. This file does not itself enforce branch protection or test-gated merging. Owner review and passing checks remain required.

## 2. Release identity and changelog
Pending implementation. Establish one authoritative app version and generate build metadata with the commit identifier. Show version/build in Settings and diagnostics. Maintain a concise changelog and document how to identify and restore a previous deployable release. Coordinate with build and deployment work before changing files. Acceptance: a reported problem can be tied to the exact deployed build.

## 3. Privacy-safe diagnostics
Pending implementation. Reuse js/32-diagnostics.js rather than creating duplicate telemetry. Add application/build identity, active service-worker version, and safe screen/operation context. Test redaction using synthetic custom keys, access codes, and other secrets. Keep diagnostics local unless the user explicitly shares them. Never include study content or credentials. Acceptance: useful reproducibility information without sensitive values.

## 4. Performance baseline and regression limits
Pending measurement. Record initial load, dashboard render, content load, session start, and transfer sizes under repeatable representative mobile constraints. Set limits from measurements, not arbitrary claims. Consider deferred loading only after identifying a bottleneck. Acceptance: reproducible before/after results and an explicit regression policy. No current performance defect is asserted.

## 5. Cross-browser verification
Pending implementation and execution. Define supported browsers/devices. Add focused Firefox and WebKit smoke coverage alongside Chromium for onboarding, answers, save/restore, and navigation. Verify install/offline behavior on supported real devices where needed. Report skipped environments honestly. Acceptance: documented evidence for supported platforms, not assumed compatibility.

## 6. Accessibility beyond automated scans
Pending manual verification. Complete a session with keyboard only; check modal focus trapping/restoration, screen-reader feedback/status changes, zoom, reduced motion, and non-drag alternatives where applicable. Reuse existing accessibility tests and preserve strict CSP. Acceptance: core workflows are usable without a mouse or visual-only feedback. Do not claim screen-reader validation without performing it.

## 7. Structured reports and PR review
Proposed: .github/ISSUE_TEMPLATE/bug_report.md and .github/pull_request_template.md request reproduction details, build/platform identity, actual verification, compatibility risks, and sensitive-data checks. Verify rendering and availability in GitHub before declaring integration complete. Acceptance: actionable reports and reviewable changes without private data.

## Sequence and completion rules
1. Review these four additive files; they avoid application-code overlap.
2. After stabilization changes settle, implement release identity and diagnostics with focused regression tests.
3. Add browser coverage and carry out manual accessibility verification before a broader release.
4. Establish performance measurements before optimizing.
5. For each item report changed files, actual checks, skipped verification, blockers, and rollback implications. Update project tracking when implementation work is completed; do not mark pending tasks as done.

## Review before merging
- Confirm this branch contains only the intended changes and reconcile any new default-branch changes.
- Validate Dependabot configuration and template rendering in GitHub.
- Verify required checks apply to dependency PRs; do not assume configuration enforces them.
- Record all unperformed checks. Obtain owner approval before merge or deployment.
