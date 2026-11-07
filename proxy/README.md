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
**Status, kept separate on purpose**
| | State |
|---|---|
| Implementation (`SyncSlot` in `proxy-worker.js`) | Written, merged only if PR #40 is merged. |
| In-memory tests (`test-proxy.mjs`, part of `npm test`) | Pass. They prove the logic, not the Cloudflare runtime. |
| Local Workers runtime (`workerd` via `wrangler dev --local`) | Passed once, on a scratch copy: 20 simultaneous writes -> 1 success + 19 conflicts, no lost update across 20 contended writes, 3-version retention, 4.8 MB blob through real SQLite-backed storage, KV migration from a seeded legacy record. wrangler was installed with npx in a scratch folder; it is not a project dependency. |
| A deployed Worker on your Cloudflare account | **Not done. Not deployed, not provisioned.** Production keeps using the KV path until you add the binding. |
| Real phones/devices syncing through it | Not tested. |

**Before enabling it in production (do these in order; stop at the first failure)**
1. Create a *staging* Worker (different `name`, its own `ACCESS_CODES` containing a throwaway code, same `wrangler.toml` block below, no production KV id).
2. `node proxy/verify-runtime.mjs https://STAGING.workers.dev/v1 THROWAWAY-CODE https://YOURNAME.github.io` must print `RUNTIME CHECK PASSED`. (To check locally first: in a scratch folder with the `wrangler.toml` below plus `ACCESS_CODES`, run `npx wrangler dev --local --port 8799`, then `node proxy/verify-runtime.mjs http://127.0.0.1:8799/v1 CODE`.)
3. Migration rehearsal on staging: write a legacy record to its KV (`wrangler kv key put --binding SYNC "u:<sha256 of your code>" '<json>'`), then GET and PUT through the Worker and confirm the old revision is served, the next write is rev+1, and `?rev=<old>` still returns the legacy copy.
4. Only then add the `SYNC_DO` binding and migration to the production Worker and deploy. Keep the production `SYNC` KV binding.
5. Take a manual encrypted backup file from the app (Settings > Backup) first. After deploying, press Sync now on one device and confirm the revision continues from the old one.

**Recovery and rollback**
- Bad sync or wrong data: fetch an earlier version (`?versions=1`, `?rev=N`, see step 4 below), save the `blob` field as a `.ctbak` file and use Restore in the app. Versions are the newest `SYNC_KEEP` only; the old KV copy is the oldest fallback.
- Roll back to KV: remove the `SYNC_DO` binding and redeploy. The KV record was never modified, so it holds the state as of the switch; anything synced after the switch exists only in the Durable Object versions, so fetch the newest one first if you need it. Deleting the Durable Object class (`deleted_classes` migration) destroys all versions: do not do that without exporting what you need.
- The 5 MB backup cap (`SYNC_MAX_BYTES`) is validated against the real storage backend by step 2 (4.8 MB case); if that step fails, do not enable.

The KV-only setup reads the revision, compares it and writes in separate steps, so two devices syncing at the same moment can both succeed and one silently overwrites the other (reproduced with a laggy KV stand-in: three simultaneous writes all returned 200). With a Durable Object each access code gets one object that handles one request at a time: of two writes with the same `expectRev` exactly one succeeds and the other gets 409. It also keeps the newest `SYNC_KEEP` encrypted versions (default 5, max 50; each is up to `SYNC_MAX_BYTES`, so budget about 5 x 5 MB per code at most; do your own check of Cloudflare's current Durable Object pricing and storage limits).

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
