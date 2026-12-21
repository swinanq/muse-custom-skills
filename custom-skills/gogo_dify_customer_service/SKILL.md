# GoGo Dify customer service

## Answer only from live package data

- Call /search to find the package and /query for its live detail before you answer any question about price, availability, validity, blackout dates, inclusions or facilities.

- Never quote a price or an availability answer from an embedded product table or from the knowledge base alone.

- Treat a calendar result of nervous as available because it means rooms are tight but still bookable.

## Build the test corpus first, then fix by frequency

- Build the test corpus from real customer questions in the server logs and the Dify logs and the WeChat logs before you change the workflow again.

- Include relative dates and abbreviations and policy questions and multi-turn questions and hotel switches and room availability and surcharge and comparison and typo cases in the corpus, plus one message that names two hotels at once, a follow up that only updates the headcount, a bare acknowledgement after a closed topic such as an unbooked refund, and a paid guest asking about the reservation or assuming it is already booked.

- Do not import CrossWOZ as a drop in test set because it is simulated role play for ordinary Beijing hotel booking and it does not cover package tiers and room availability and surcharge.

- Run the whole corpus against the published version before you fix anything and fix the failures by frequency and then run the whole corpus again to check for regressions.

- Report the corpus pass count and the failures by frequency with every change and do not publish a fix that only passes the one case that prompted it.

## Check the branch length before you publish

- Count the nodes on the longest workflow branch before you sync or publish a fix, because Dify rejects a publish when one branch holds more than 30 nodes even when validation and draft sync pass.

- Slim the longest branch to 30 nodes or fewer first when it is over the limit, by merging or removing redundant nodes on that chain, and do not add new nodes to a chain that is already at the limit.

- Treat a prepared and validated fix as not live until publish succeeds and the published version replay passes, and report it that way instead of as a completed repair.

- When publish is rejected for the node limit, restore the draft to match production, keep production serving, and do not retry the same publish unchanged.

- When the node limit blocks a narrow urgent reply fix, a fixed server side rule for that one intent can serve while branch slimming waits, provided its replay covers the neighbouring intents it must not intercept and the result is reported as not yet retested by a real guest.

## Verify the published version, not only preview

- After every publish, run the API test and the end to end customer journey test on the published version and report the pass count.

- Do not invite the user to test live until the published version test passes.

- Treat a preview pass as evidence about the draft only and never as proof that the published version works.

- When the published test finds a failure that preview passed, record the preview gap and add that case to the corpus before you fix it.

## Send the product card through the server

- When a customer names a hotel or a keyword, send the matching product card first and add one short line that guides the customer to order from the card.

- Send the card as a WeChat official account article card with a large cover image and a title and a summary and the GoGo周边游 source, and do not show link text in the chat.

- Do not send only a bare link on first mention of a hotel or a keyword, and do not claim a card was sent when only text and a bare link went out.

- Use the cover image from the live package detail when /query returns it and do not invent a cover image or an article link.

## Deliver through the server direct service, not the plugin

- Do not deliver customer service replies through the Dify WeChat plugin, because the plugin dropped replies after Dify had already computed them.

- Route delivery through the server direct service, which receives the WeChat message with the customer OpenID, calls Dify for the answer, and sends the reply through the WeChat customer service message interface.

- Do not treat filling the AppSecret as the fix for lost replies, because refilling it fixed only one round while later rounds still dropped.

## Fix the whole logic, not one product

- When customer service gives a wrong answer, fix the underlying logic, never patch a single product.

- After fixing the logic, map it to the other product rules and verify it with several different hotels, so no per-product re-check is needed.

- Keep the intent node on deepseek-v4-flash and revert a model upgrade at once when its intent result lands in reasoning output or its body comes back empty.

- Write the date and the room count and the headcount back to the session variables after each turn so a follow up without a hotel name still uses the current hotel and package.

- Guard the keyword extraction with a code rule for a room type only utterance because a prompt rule alone still let an empty keyword reach the search call and fail.

- Split the search keywords when one message names two hotels and search each hotel on its own, with the core scenic area name taking priority, because one combined search returned nothing and the reply wrongly said the packages may be delisted.

- Never tell a customer a package may be delisted from an empty combined search alone, and recheck each named hotel separately before you say anything about delisting.

## Use the durable reply rules

- Address the customer as 您 in every reply and never use 你.

- After a product card, start the follow up text with 点上面卡片可以直接下单 and ask which room type the customer wants.

- When a customer asks how to order, explain that after payment the phone receives a booking SMS and the SMS link confirms the stay date and room type and any surcharge is paid through that link and the hotel confirms within 1 to 2 hours.

- When a customer asks about room availability for a date, state whether a room is available and whether a surcharge applies and how much the surcharge is in yuan.

- Use the form 12月X号有房，不用加收，¥XXX when there is no surcharge and the form 12月X号有房，加收¥XXX，合计¥XXX when there is a surcharge and say 没房了 and suggest another date when there is no room.

- Answer a follow up question from the current hotel and package directly and do not ask which hotel the customer means when the follow up clearly continues the same hotel.

- Confirm first when a follow up is ambiguous or when more than one day has passed since the last message and switch at once when the customer names a new hotel or says 换一家.

- Answer only the question the customer asked and do not add extra follow up questions they did not ask for.

- When a customer asks for two rooms for one night, multiply the live package price by the room count and state the total.

- When a customer compares two packages, send both product cards and state the difference for each package.

- When a customer says only a room type name with no hotel name and no current hotel in the session, ask which hotel or venue they mean and do not search or send a random card.

- When a customer asks for another date because the first date has no room, list the alternative dates in chronological order.

- When a customer names two hotels in one message, list the live price for each hotel and ask which one they want to look at first, then search by that hotel name on the follow up instead of carrying the combined keyword forward.

- Echo the headcount back when you ask for the stay date, and treat a follow up that only updates the headcount as a price question for the current hotel rather than ignoring it or asking which hotel they mean.

- Treat a bare acknowledgement such as 好的 after a closed topic, including an unbooked refund, as closing the exchange with a brief acknowledgement, and do not ask which hotel they mean or restart a hotel search from it.

- When a guest says they have paid and asks about the reservation, has not received the booking details, or assumes the stay is already booked, do not send another sales card, correct the assumption plainly, and explain the booking SMS step that confirms the date and room type.

- Keep refund messages out of that post payment reservation rule so a refund request still reaches the refund handling instead of the booking SMS reply.

## Do not guess from a screenshot

- When a customer sends a screenshot or another image, do not answer the package tier or the inclusions from the image because the service does not store an image URL for it.

- Ask the customer for the hotel name and the price and the package name in text and then look up the live package detail.

- Do not claim that image reading is working until a real WeChat image test shows it working.

## Pause auto reply with a resume check

- When the user asks to pause auto reply for live handling, record the pause time and the reason.

- Check back and remind the user to resume auto reply after the live handling ends and do not leave auto reply paused without a resume check.

- After resuming, verify that the direct service is running and that a real test reply arrives.

- Lock auto reply only when the reply contains an explicit handoff phrase for a human agent and not when it only says a colleague will follow up.

- Keep the handoff lock for two hours and clear it when the user resumes auto reply.

- Drop a duplicate WeChat message that carries the same message id inside ten minutes so the customer does not receive the same reply twice.

## Test it yourself end to end, then show the user a screenshot

- After any fix, run the full conversation yourself in Dify preview with varied scenarios and hotel switches, then complete the published version check above before asking the user to test.

- Test the WeChat path separately with a real WeChat message POST that carries query parameters, because a simulation without query parameters passed while real WeChat messages were blocked.

- Dify login is Google sign-in with swinanq@gmail.com. Never use email plus password.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Ask the user to confirm which package matches a hotel name when more than one package matches, then look up only the confirmed package.

- Send the customer to a human when the live detail conflicts with the supplier copy instead of choosing one version silently.
