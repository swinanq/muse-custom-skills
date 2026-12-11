# Brevo

- `custom.brevo` connects Muse to Brevo through its REST API. It authenticates with the registered `api_key` credential and calls only `api.brevo.com`.

- Helpers live in `~/workspace/custom-connectors/custom.brevo/bin/`. `brevo_send.py` sends a transactional email through Brevo.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect.

```json
{
  "provider": "brevo",
  "auth_scheme": "api_key",
  "placement": "custom_header:api-key",
  "api_hosts": ["api.brevo.com"]
}
```

- The API key is named salefeet, valid to 2027-11-19, restricted to Transactional email only. The verified sender is salefeet <chenwenjie19910121@gmail.com>. The account is on the Brevo free plan, 300 emails per day.

- Before the first change in a conversation, prove access with a harmless send to the user's own address and confirm the messageId comes back:

```text
python3 ~/workspace/custom-connectors/custom.brevo/bin/brevo_send.py --to chenwenjie19910121@gmail.com --subject "test" --text "test"
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Send a transactional email

- Sends one transactional email from the verified sender. Use it for order delivery links and other transactional mail. This changes data by sending an email.

```text
python3 ~/workspace/custom-connectors/custom.brevo/bin/brevo_send.py --to recipient@example.com --subject "Subject" --text "Plain-text body"
```

- Inputs are the recipient address, the subject and the plain-text body. Use `--text-file /path/to/body.txt` instead of `--text` for a long body.

- A successful send returns a JSON object with a `messageId`, for example `{"messageId": "<202611190717.67110921910@smtp-relay.mailin.fr>"}`. Keep the messageId as the delivery receipt.

- The sender is fixed to salefeet <chenwenjie19910121@gmail.com>. Do not put a postal address in the email footer.

## Recover from errors

- A 401 or 403 means the API key is missing, wrong or lacks the Transactional email scope. Check that the request carried the credential and that the placement matches `custom_header:api-key`. Only then reconnect.

- A 400 means the request body is invalid, for example a missing recipient or an unverified sender. Check the sender is still Verified in the Brevo dashboard.

- After a failed or timed-out send, check whether the email arrived before trying again, because the first request may have completed.

## Limits

- The free plan allows 300 emails per day. Do not use it for bulk marketing mail.

- The sender is a free Gmail address, so Brevo does not recommend it for DKIM and DMARC authentication. Brevo warns it may not meet Google, Yahoo and Microsoft requirements and deliverability may suffer. A custom domain sender would fix this.

- This connector only sends transactional email. It does not manage contacts, campaigns or templates.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
