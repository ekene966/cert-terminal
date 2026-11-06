# Security notes

What the app protects, what it does not, and the choices that were made on purpose.

## What is protected
- **CSP is strict for scripts:** no inline scripts, no `unsafe-eval`; `object-src`, `base-uri` and `form-action` are `none`. Tests assert this (`tests/v20b.js`, `tests/e2e-csp.cjs`).
- **Untrusted text is escaped before it is rendered:** question packs, AI output and user input go through `esc`, `md` or `qHtml`. `tests/v20b.js` feeds them XSS payloads.
- **Backups and cloud sync are encrypted on the device** (AES-GCM with a PBKDF2 key from your passphrase). API keys are never exported, backed up or synced.
- **Optional API key vault** (Settings, AI tutor, Protect key): the key is stored only as an encrypted envelope. After a reload the key is locked and the app runs in offline mode until the passphrase is entered. Recovery copies and exports never contain the key.
- **Saved progress is never overwritten when it cannot be read.** See `js/31-data-safety.js`.

- **Android app:** API keys are stored in the Android Keystore (AES-GCM, hardware-backed where available) and never written to the app's normal storage; the web passphrase vault is not used there. **App lock** (fingerprint, face or device PIN, with a 30-second grace) hides the content from the first frame and in the recent-apps view, and blocks screenshots while on. Android backup is disabled, so progress and keys cannot be pulled with adb. Permissions are limited to internet, notifications, vibration, boot/wake (for reminders) and biometrics; the exact-alarm permission is removed.

- **Local profiles and PINs:** profiles keep each person's progress, settings, API key and backups apart on a shared device. A profile PIN is stored only as a salted PBKDF2 hash and gates the sign-in screen. It is a privacy gate, not encryption: someone with access to the browser's or device's files can still read the data. For stronger protection use the passphrase-encrypted backup or sync, the optional API-key vault, and the device lock (the Android app also has a biometric app lock).

- **Restore from cloud:** the cloud copy is the existing end-to-end encrypted sync (the server only ever holds ciphertext). The restore screen checks the access code and passphrase before anything on the device changes. When it has to create a new profile it hands the access code to the next page load through `sessionStorage` for a moment (and the passphrase through the existing "remember until I close this tab" slot), never `localStorage`.

## Accepted risks (and why)
- **API key in the browser.** On the web without the vault, a key sits unencrypted in `localStorage`; any script running on the page (including a browser extension) could read it. The vault reduces this but cannot defend against malware on the device. Use a restricted key with a spending cap. The native app (roadmap step 5) should use the system keychain/keystore.
- **`connect-src https:`** allows connections to any HTTPS host. This is needed for the bring-your-own-provider feature (custom Base URL, own proxy). Removing custom providers would allow a fixed allow-list.
- **`style-src 'unsafe-inline'`.** The UI uses inline `style` attributes in many places. Scripts remain locked down; moving all styles to classes would let this be removed.
- **Pyodide from a CDN.** The Python runtime (about 13 MB) is fetched from jsDelivr on first use, then cached. Every file is verified: with trust-on-first-use by default, and against fixed SHA-256 pins once the owner fills `PY_PINS` in `js/07-pyodide.js`.

## Owner tasks
1. **Pin Pyodide.** On a machine with internet: `bash tools/pyodide-pins.sh`, paste the output over `const PY_PINS={};` in `js/07-pyodide.js`, bump `VER` in `sw.js`, deploy. This closes the first-download gap (until then a malicious CDN response on the very first download would be trusted).
2. **Rotate any API key ever pasted into a chat or committed.**
3. **Add the deployed origin to `ALLOWED_ORIGINS`** in the proxy Worker.

## Reporting
Use Settings, Diagnostics, Copy report for crashes (no progress data or keys are included).
