# GoGo chuanhuo listing

## Verify the supplier product first

- Search the merchant product library under the default all filter before you bind any supplier number.

- Fill the key field and click the search product button because the first text box and the enter key do not return a result.

- Treat a supplier number that returns zero results under every filter combination as invalid and do not bind it again.

- Never re bind a supplier number that already produced a local product unless the user gives a new supplier number.

- Record the supplier number and the search result so the next run can see why a number was rejected.

## Run the binding in the merchant backend

- Open product management by clicking the backend entry so the new window loads with its encrypted parameter.

- Do not paste the new window link directly because the backend returns 404 for a pasted encrypted parameter.

- Use the shop product page route for product management and check the status filter before you conclude a product is missing.

- Click the quote action on the supplier row to create a new local product and read the new local number from the dialog.

- Do not click the bind action for a new local product because the bind action binds an existing local product.

- Expect a new local product to start in down status and list it manually before you verify it.

- Run the binding once for the confirmed supplier number and keep the new local product number from the result page.

## Prove the new local product before submit

- Read back the new local product number and its detail page before you submit any write operation.

- Check the listing status and the calendar range and the price on the detail page and report them to the user.

- Check whether the product is peer only because a peer only product jumps home on the tourist page and stays invisible to the server query.

- Report the new product number and the detail to the user and wait for the keep or takedown decision before you run a batch or a repeat binding.

- Run the server script in dry run mode first and read its report before you allow a live run.

- Click the inline list action in the product row and wait for the Ext popup that confirms the list succeeded.

- Read the listing status from the dedicated status cell in the inner row and not from the outer table container.

## Keep the merchant session alive on the server

- Keep one merchant backend browser open on the server in persistent mode and let the script connect through CDP on the local debug port.

- Reuse the live browser session for every listing run and do not relaunch or close the browser between runs.

- Log in again only when the session expires or the server restarts and then keep the browser open again.

- Do not export a storage state file for the merchant backend because the backend binds the session to the browser and device and rejects an exported session with a new login popup.

- Do not retry a server password login after the persistent browser route is chosen because the merchant login needs a graphic captcha that the server cannot complete.

- Transfer script files by encoded payload instead of piping text through a shell so indentation and special characters survive.

- Append every binding and listing result to the long term records library and keep earlier records unchanged.

- Use an independent browser instance for listing work so it does not block the single query lock on the price check service.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a dry run report with the new product number when the user wants to review before any live listing.

- Offer the persistent server browser when the server login needs captcha or QR that the server cannot complete.

- Offer to recheck the merchant library under the default all filter when a supplier number looks missing so a hidden status filter does not cause a false rejection.
