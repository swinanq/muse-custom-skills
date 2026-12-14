# GoGo Douyin operation

## Check the installed CLI before you plan the day

- Run `~/.local/bin/douyin-open-cli --help` and the help for each command group you plan to use before you promise a post, a comment reply or a peer interaction.

- Treat the installed help as the truth for this run and do not follow older instructions that name publish, upload, comment or search commands the help does not list.

- Remember that version 1.0.12, verified on 2026-12-14, only exposed auth, user favorites and video list or text, so posting and commenting were not available through this CLI at that point.

- Recheck the help after any CLI update instead of assuming a missing command has returned.

## Finish the read-only check when write commands are absent

- Check login with `~/.local/bin/douyin-open-cli auth status` and run `~/.local/bin/douyin-open-cli video list` once, since that read renews an expired login when it can.

- Note the newest own work, its date and any visible change worth reporting, and check it before preparing new copy so a repeated hotel does not go out twice.

- Check the server material queue at `/root/gogo/publish_queue/incoming/` once for new material and note whether today has anything ready to post.

- Expect image posts on weekdays and video on Saturday and Sunday, with material made by GrokBot, and do not make the video yourself when a weekend slot has no material.

- Stop there when publish, comment or search commands are absent and do not retry them, install a third party tool or drive the account through another route to force the post out.

- Report the day as checked with posting unavailable through the CLI and name what you verified, rather than reporting the whole day as an unexplained failure.

- Do not repeat a pending choice such as manual phone posting, waiting for the interface or enterprise certification when the user already has that choice and has not answered.

- Raise that choice again only when something material changed, such as new material arriving, the CLI gaining the commands or the user asking for the state.

## Post and reply only when the commands exist

- Show the user the actual file, target account, final copy and cover and wait for confirmation before you upload or publish.

- Write video and image copy as pure experience sharing about the stay, scenery or hot spring and leave out specific prices and off-platform wording such as 私信核价, 私信出行日, 加微信 or 去公众号下单.

- Keep the cover and poster board as supplied and fix only the copy when the wording risks a recommendation penalty.

- Reply to every comment with a natural variation of 私我哦 and do not answer price, availability or how to buy in the comment thread.

- Leave private messages to the user on the phone when the CLI cannot read them and say so plainly in the report.

- Move posted material out of the incoming queue only after the post is verified and leave failed material in place with the reason recorded.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prepare the copy and cover choice while the CLI is read-only so a manual phone post or a restored interface can go out without redoing the work.
