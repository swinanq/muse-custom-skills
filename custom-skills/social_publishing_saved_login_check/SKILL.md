# Social publishing saved login check

## Verify the saved login before later work depends on it

- Apply this correction when a new social account is registered for later publishing, when its login is saved for scheduled use, or when an approval check or first post will sign in without the user present.

- Treat a save confirmation alone as unverified, since an entry can hold a password with no account name or email and still look saved.

- Check that the saved entry carries the account identifier the sign in page asks for, and confirm it by a harmless sign in that reaches the account, its approval state or the expected review page.

- Record the login as complete only after that check passes, and name what was verified rather than repeating that it was saved.

## Recover in the same turn when the identifier is missing

- Ask the user in the same turn to save the login again through secure entry, naming both fields to fill, the account identifier and the password.

- Pause or disable any scheduled approval check that needs that login in the same turn as the re-save ask, hold profile setup and the first post, and resume only after the re-save is verified, instead of letting the schedule rediscover the same block on a later day.

- When a scheduled run still fires while a re-save card is outstanding, check only what is public, pause or disable that dependent check in the handling turn and verify the paused state before ending quietly, instead of leaving the schedule retained to fire again on the same known block.

- Do not send another card or report that same known block as a new failure while the earlier re-save card is outstanding.

- Report an approval email that arrives while the login is still unverified as approved but blocked on the login, and do not claim the profile or first post is done.

- Treat a missing public profile page as inconclusive about approval, since it does not distinguish an account still in review from one that was rejected.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Verify the login while the user is still present at registration, when a missing identifier can be fixed in one step instead of after a scheduled check fails.
