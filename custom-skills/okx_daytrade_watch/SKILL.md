# OKX day trade watch

## Reconcile the ledger with the live account first

- Read the day trade ledger and then the live OKX account state for balance, positions and open orders before you scan or place anything.

- Keep the day trade pot and its ledger strictly separate from any long term positions, and never change long term leverage, size or stops during a day trade run.

- Treat a fill, close or cancellation as an event only after the live account confirms it, and do not place a replacement order while the state of an existing order is unknown.

- Cancel a resting limit order when price has already passed its take profit level or its structure has broken, rather than chasing the move or widening the plan to keep the order alive.

## Get market data through the client first

- Fetch public candles and indicators through the server client public route, such as OkxClient.public_get, or with a browser style User-Agent header from the first request.

- Do not probe the public API with a bare urllib request first, because its default header draws a 403 that the client route then has to recover from.

## Size from planned net loss, not from leverage

- Compute net take profit and net stop loss before ordering, including entry and exit fees with the exit at taker rate, funding and a slippage buffer.

- Reverse the notional amount from the stop distance and the planned net loss cap in the current plan, and shrink the notional when the structural stop is wider instead of widening the stop or breaking the cap.

- Use leverage only as a margin tool within the current plan cap and isolated margin, and require the net take profit to planned net loss ratio to meet the current plan minimum before ordering.

- Place a trade only when the current plan quality gate is met, such as at least four of trend, higher timeframe agreement, lower timeframe trigger, volume or volatility expansion, and no strong opposing market, funding or RSI extreme.

- Stop for the day at the current plan daily loss limit, profit drawdown protection or maximum trade count, whichever comes first, and leave an open position with its attached take profit and stop loss unchanged when the plan changes mid trade.

## Fail over once per proxy outage episode

- Distinguish a private API 401, which points at the egress address and its whitelist state, from a TLS reset after the proxy tunnel connects, which points at a dead upstream node.

- On a TLS reset, try the known whitelisted backup node once for that outage episode before asking the user to whitelist anything.

- Back up the broken proxy configuration before switching, verify the new egress address is already whitelisted, and only then retry the private API.

- When the backup also fails, restore the prior configuration, log the episode with the last verified account state and its time, and do not repeat the same node switches on every following run.

- Pull a renewed subscription with the client User-Agent the provider expects, and treat conflicting expiry wording in the subscription as unconfirmed until a node actually connects or the provider account settles it.

- Ask the user to act only when both whitelisted routes are dead or the subscription itself needs renewal, and state the open position and open order risk in that ask.

## Report events and keep repeats quiet

- Report a fill, a close with net profit or loss, a new order, a daily stop and the first outage of an episode at once, with the ledger totals the current plan requires.

- Log later runs that hit the identical outage with no position or order change, and report again only when access recovers, the risk state changes or the user action needed changes.

- State plainly when a run could not verify the live account, naming the last verified state and time instead of presenting ledger state as live state.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Backtest a new signal or sizing change on recorded trades before it governs live orders, and keep an unproven variant in simulation until it clears the plan threshold.

- Review the day ledger after a run of same direction stop outs and require fresh multi timeframe and volume confirmation before the next trade in that direction.
