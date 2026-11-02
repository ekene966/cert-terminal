# CERT//TERMINAL AI proxy (keeps your real API key off the browser)

Deploy `proxy-worker.js` as a Cloudflare Worker (free tier is enough):

1. `npm i -g wrangler && wrangler login`, then in an empty folder put `proxy-worker.js` and a `wrangler.toml`:
   ```
   name = "cert-terminal-proxy"
   main = "proxy-worker.js"
   compatibility_date = "2025-01-01"
   [vars]
   UPSTREAM_BASE = "https://api.openai.com/v1"      # any OpenAI-compatible endpoint
   ALLOWED_ORIGINS = "https://YOURNAME.github.io,https://localhost"    # where you host the app, plus https://localhost for the Android app; NOT "*"
   ALLOWED_MODELS = "gpt-4o-mini"
   MAX_TOKENS = "4096"
   RATE_PER_MIN = "20"
   ```
2. `wrangler secret put UPSTREAM_KEY` (your real provider key) and `wrangler secret put ACCESS_CODES` (e.g. `my-laptop,friend-ada`, long random strings).
3. `wrangler deploy`.
4. In the app: Settings -> provider **My own proxy**, Base URL `https://cert-terminal-proxy.YOU.workers.dev/v1`, Access code = one of your codes, Model = a whitelisted model.

Revoke a person by deleting their code from `ACCESS_CODES`. The real key never reaches a browser.
Also set a monthly budget on the provider key itself: the proxy limits abuse, the provider limits money.
Rate limits are per Worker instance (best effort); use Cloudflare's rate-limiting rules for strict limits.
Opening the app from `file://` sends `Origin: null`; host the app (GitHub Pages) and list that origin.

## Optional: cloud sync of your progress (v10)
The same Worker can store your progress so your phone and laptop stay in step. The app encrypts everything in the browser with your passphrase first, so the Worker (and Cloudflare) only ever hold ciphertext. Each access code gets its own private slot.

1. `wrangler kv namespace create SYNC`, then add the printed binding to `wrangler.toml`:
   ```
   [[kv_namespaces]]
   binding = "SYNC"
   id = "<the id wrangler printed>"
   ```
2. `wrangler deploy` again.
3. In the app: Settings -> My own proxy (Base URL + access code, press Save), then Settings -> Cloud sync: enter a passphrase and press **Sync now**. Use the same passphrase on every device.

Notes: a forgotten passphrase cannot be recovered. A wrong passphrase can never overwrite the cloud copy. If both devices changed, the app shows both summaries and you choose which one wins. The size limit is about 5 MB (`SYNC_MAX_BYTES`); remove large question packs if you hit it.
