# GoGo WeChat publishing

## Keep the two accounts on different routes

- Treat Qiyu player and GoGo周边游 as two different routes and never apply one route to the other account.

- Let new Qiyu player material publish directly through the server queue check that runs every three hours and keep one package to one post with one price.

- Keep GoGo周边游 as draft only and let GrokBot store a draft only after the user gives the store draft command.

- Do not store or publish a GoGo周边游 draft yourself and never call the publish confirm route for that account.

- Have GrokBot merge all package images for one GoGo hotel into one multi image draft in package order.

## Save a multi image draft without a 524

- Give GrokBot a copy paste handoff with these steps instead of running them yourself.

- Have GrokBot compress each image to a small size before upload and keep the total request small.

- Have GrokBot upload images one by one to https://methods-experiencing-london-rna.trycloudflare.com/publish/upload and name each file with the draft prefix so the queue check does not take it as a Qiyu player post.

- Have GrokBot build the draft from https://methods-experiencing-london-rna.trycloudflare.com/publish/wechat/newspic/from-folder with the folder name and the ordered image list.

- Have GrokBot keep the title within 64 characters and the digest within 120 characters.

- Have GrokBot poll https://methods-experiencing-london-rna.trycloudflare.com/publish/status every five seconds for up to three minutes to read the job result.

- Have GrokBot switch to the split upload route when a single request times out without a job id and not resend it.

## Verify the result before you report it

- Ask GrokBot for the job status and check the server status file before you report a draft as stored.

- Report a GoGo draft as stored and not published and state the hotel and the image count.

- Report a Qiyu player post as published only after the status file records it and do not rerun a published folder.

- When SSH drops during a publish, check the status file on the server instead of resending the publish.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask GrokBot to offer a single image test draft first when a new hotel batch looks large and confirm the route before the full batch.

- Offer to check the queue status file when the user asks whether a post went out instead of rerunning the publish.
