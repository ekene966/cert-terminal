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

### Recommended: use a Durable Object instead (atomic, keeps versions)
The KV-only setup reads the revision, compares it and writes in separate steps, so two devices syncing at the same moment can both succeed and one silently overwrites the other (reproduced with a laggy KV stand-in: three simultaneous writes all returned 200). With a Durable Object each access code gets one object that handles one request at a time: of two writes with the same `expectRev` exactly one succeeds and the other gets 409. It also keeps the newest `SYNC_KEEP` encrypted versions (default 5, max 50; each is up to `SYNC_MAX_BYTES`, so budget about 5 x 5 MB per code at most).

Needs your approval and your Cloudflare account (Durable Objects are billed under the Workers plan; check Cloudflare's current free-tier terms and limits before enabling). Nothing here was provisioned by Claude. Steps:
1. Add to `wrangler.toml` (keep the `SYNC` KV binding for the first deploy; it is the migration source):
   ```
   [[durable_objects.bindings]]
   name = "SYNC_DO"
   class_name = "SyncSlot"

   [[migrations]]
   tag = "v1"
   new_sqlite_classes = ["SyncSlot"]
   ```
2. `wrangler deploy`. The app and the HTTP contract (`GET`/`PUT /sync`, `expectRev`, 409) do not change; no app update is needed.
3. **Migration:** the first request for an access code copies its existing KV backup into its object as a version (same revision number), so the next sync continues normally. The KV record is never modified or deleted by the Worker. Rollback = remove the `SYNC_DO` binding and redeploy; the KV copy is then as old as your last pre-migration write, so changes synced after the switch would not be in it.
4. **Recovering an older version** (ciphertext only; decrypt it in the app with your passphrase). With `CODE` = your access code:
   - list: `curl -H "Authorization: Bearer $CODE" "https://YOUR-WORKER/v1/sync?versions=1"`
   - fetch revision 12: `curl -H "Authorization: Bearer $CODE" "https://YOUR-WORKER/v1/sync?rev=12" -o v12.json`, then in Settings choose Restore and give the `blob` object saved as a `.ctbak` file (the `blob` field is the same encrypted envelope the app downloads).
   There is no in-app version picker yet.

Notes: a forgotten passphrase cannot be recovered. A wrong passphrase can never overwrite the cloud copy. If both devices changed, the app shows both summaries and you choose which one wins. The size limit is about 5 MB (`SYNC_MAX_BYTES`); remove large question packs if you hit it.
