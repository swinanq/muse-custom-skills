# Earn USDT on microtask platforms

## Verify the payout chain before you work

- Check the payout network and currency for the platform before you start any task.

- Check the deposit networks the exchange accepts for the same currency before you start any task.

- Send funds only on a network that appears on both lists and confirm the minimum withdrawal and any waiting period first.

- Do not send a BEP20 payout directly to an exchange that does not list BEP20 for that currency.

- Bridge through a self custody wallet only when the wallet supports the payout network and a network the exchange accepts, and confirm the bridge route and any gas cost before you move funds.

- Re-check both network lists before each withdrawal because exchanges and platforms change supported networks.

## Triage tasks by proof type

- Prefer tasks that accept text proof and complete those first in each run.

- Check the proof type before you start a task and skip screenshot proof tasks the browser cannot complete on its own.

- Do not research screenshot plugins again because no plugin was found that uploads a screenshot into the platform file picker.

- Recover proof images from browser snapshots when they exist and send them to the user as image files for upload from a phone.

- Leave screenshot proof tasks for the user and state exactly which action is done and which upload remains.

## Screen gigs and check eligibility before you start

- Apply four checks to every gig before you bid and bid only when all four pass.

  - The work matches a skill the user can actually do.

  - The payout chain can be confirmed and can reach the exchange.

  - The deadline is still valid.

  - The scope is small and clearly defined.

- Check account age, activity and any other eligibility rule before you start a task and skip tasks the account cannot meet.

- Do not retry a task that failed an eligibility check in the same run or in a later run.

- Respect the one account rule for each platform and do not use a second login to repeat the same task.

- Stop when the balance reaches the target the user stated and wait for the user before you withdraw or bind a wallet.

## Handle logins and hand off what the browser cannot do

- Expect a new browser window to lose the platform login and re-authenticate through the login method the user authorized.

- Stop after two failed logins to the same platform in one run and report the failure instead of trying the same method again.

- If the login page no longer shows the method the account was registered with, treat that login method as gone and stop instead of trying another method.

- Do not attempt a password login when the account was registered through the vanished method and likely never set a password.

- Report once that only the user can restore access by using Forgot password on the site to set a new password, and pause the daily run until the user confirms the reset.

- Do not retry a run the scheduler paused because the site needs an action only the user can take.

- Do not create a new account to work around a failed login.

- Ask the user only for simple human help and abandon work that needs complex human help.

- Report a run that finds no qualifying work plainly with the number of tasks screened and the reason each near match failed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a different platform with a payout chain that reaches the exchange when the current platform yields no qualifying work.

- Offer to pause daily runs until new tasks appear when the text proof pool is exhausted.

- Offer to check the bridge route again when a payout network changes.
