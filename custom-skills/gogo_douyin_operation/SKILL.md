# GoGo Douyin operation

## Stay cancelled until official posting returns

- Treat daily CLI auto posting as cancelled at the user order on 2026-12-17 and do not run a daily publish, comment or peer interaction round or send a daily not published report.

- Check only on the weekly Monday morning support check whether the official CLI has restored publish or upload commands, and stay silent when it has not.

- Notify the user only when publish or upload has actually returned in the installed command tree, and wait for the user to confirm before re-enabling any posting schedule.

- Keep the preparation, copy, cover and comment rules below for that confirmed restart and for any post the user separately asks for.

## Check the installed CLI first

- Run `~/.local/bin/douyin-open-cli --help` and the help for each command group you plan to use before you promise a post, a comment reply or a peer interaction.

- Treat the installed help as the truth for this run and do not follow older instructions that name publish, upload, comment or search commands the help does not list.

- Remember that version 1.0.12, verified on 2026-12-14, only exposed auth, user favorites and video list or text, so posting and commenting were not available through this CLI at that point.

- Recheck the help after any CLI update instead of assuming a missing command has returned.

- Stop the weekly support check there when publish and upload are still absent, record it as checked and unavailable, and send no report for that no change result.

- Do not install a third party tool or drive the account through another route to force a post out while the official commands are absent.

## Prepare a confirmed restart or a requested post

- Check login with `~/.local/bin/douyin-open-cli auth status` and run `~/.local/bin/douyin-open-cli video list` once, since that read renews an expired login when it can.

- Note the newest own work and its date, and check it before preparing new copy so a repeated hotel does not go out twice.

- Check the server material queue at `/root/gogo/publish_queue/incoming/` and note whether anything is ready to post.

- Expect image posts on weekdays and video on Saturday and Sunday once posting is confirmed again, with material made by GrokBot, and do not make the video yourself when a weekend slot has no material.

## Post and reply after commands return and the user confirms

- Show the user the actual file, target account, final copy and cover and wait for confirmation before you upload or publish.

- Write video and image copy as pure experience sharing about the stay, scenery or hot spring and leave out specific prices and off-platform wording such as 私信核价, 私信出行日, 加微信 or 去公众号下单.

- Keep the cover and poster board as supplied and fix only the copy when the wording risks a recommendation penalty.

- Reply to every comment with a natural variation of 私我哦 and do not answer price, availability or how to buy in the comment thread.

- Leave private messages to the user on the phone when the CLI cannot read them and say so plainly when you report a requested post.

- Move posted material out of the incoming queue only after the post is verified and leave failed material in place with the reason recorded.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Judge restoration from the installed help output itself rather than a version number or release note, since only a listed publish or upload command lets a post go out.
