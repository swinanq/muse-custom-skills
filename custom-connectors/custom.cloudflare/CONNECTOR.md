# Cloudflare

- `custom.cloudflare` connects Muse to Cloudflare through its REST API. It authenticates with the registered `api_key` credential and calls only `api.cloudflare.com`.

- Helpers live in `~/workspace/custom-connectors/custom.cloudflare/bin/`. `cf.py` runs read and write calls against the API. `deploy_pages.py` deploys a Cloudflare Pages project with wrangler using a surrogate token.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "cloudflare",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["api.cloudflare.com"]
}
```

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py verify
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Verify the token

- Checks that the stored API token is valid and active. This is a read.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py verify
```

- A valid token returns `success: true` with `result.status: "active"`.

## List accounts

- Lists the Cloudflare accounts the token can see. This is a read. Keep the account id for later calls.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py get /client/v4/accounts
```

- The response `result` array holds each account `id` and `name`.

## Create a KV namespace

- Creates a Workers KV namespace under an account. This is a write. Keep the returned namespace `id` for `wrangler.toml`.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/cf.py post /client/v4/accounts/<account_id>/storage/kv/namespaces '{"title":"<name>"}'
```

- The response `result` holds the namespace `id` and `title`.

## Deploy a Pages project

- Deploys a local `public/` directory and its `functions/` to a Cloudflare Pages project with wrangler. This is a write. The helper fetches a fresh surrogate, passes it to wrangler as `CLOUDFLARE_API_TOKEN` with `CLOUDFLARE_ACCOUNT_ID`, creates the project on first run, then deploys.

```text
python3 ~/workspace/custom-connectors/custom.cloudflare/bin/deploy_pages.py --dir <site-dir> --project <name> --account <account_id>
```

- The deploy prints the live preview URL. The production URL is `https://<project>.pages.dev`.

- Pages Functions import paths are relative to their own file. A file at `functions/api/order/[id].js` reaches `functions/_lib/` with `../../_lib/`, while a file one level deep such as `functions/d/[token].js` uses `../_lib/`. A wrong depth fails the build.

- A Functions bundle that references `node:stream` needs `compatibility_date` and `compatibility_flags = ["nodejs_compat"]` in `wrangler.toml`, or the publish step fails.

## Recover from errors

- `401` means the token is missing, expired or revoked. Reconnect with `credentials.request_api_access` and `"reconnect": true`.

- `403` means the token lacks a permission for that call. Check which permission the endpoint needs, then have the user add it to the token or create a token with the matching template.

- `The Pages project does not exist` means the project was never created. Run the deploy helper once, which creates it, then deploys.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- The connector cannot create an API token. The user creates one in the Cloudflare dashboard and stores it through the secure flow.

- Wrangler needs the surrogate at deploy time. The deploy helper fetches a fresh one per run. A surrogate is not the real token and only works on approved egress to `api.cloudflare.com`.

- The connector has not been used for Workers scripts, DNS, R2 or email routing. Those operations are untested.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
