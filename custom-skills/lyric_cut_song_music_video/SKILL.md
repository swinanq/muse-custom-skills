# Lyric cut song music video

## Measure the lyric window

- Ask for the song and the exact lyric span when the user has not named both.

- Measure the window from the official recording and record the start time, the end time, the duration, the lyric lines and the tempo.

- Cut leading silence only when the user directs it and record the new start time after the cut.

- Keep the window, the segment boundaries and the title card fixed across every later version unless the user changes them.

## Generate native vertical clips

- Generate each clip natively vertical and fill the full frame with no blurred side bars.

- Use the supplied cover only as a style reference and keep it out of the finished video unless the user explicitly directs a cover fusion.

- Vary camera angle and framing across clips and keep the performer size consistent between adjacent clips.

- Change a refused pose or action after one refusal and disclose the substitute in the delivery note instead of retrying the same prompt.

## Assemble and verify the cut

- Build the cut from the measured window at 24 frames per second and add the title card exactly as the user approved it.

- Pass any title text that contains an apostrophe through a text file for drawtext instead of embedding the apostrophe in the filter.

- After any zoompan step, apply fps 24 and then renumber timestamps by frame index before the final encode.

- Verify the finished file by checking that the frame count matches the duration, that frame timestamps sit on the expected grid and that adjacent frames show no duplicated frame.

- Fix any timestamp or duplication failure before delivery and recheck after the fix.

## Deliver and re-deliver

- Deliver the finished file under a fresh dated filename and state the window, the duration and the frame check result.

- Present the finished video for a verdict before posting or publishing it anywhere.

- Give a corrected version a new filename and state what changed and where in the video to look for the change.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a restage of the setting or the story when the user wants a different look and keep the measured window unchanged for that restage.

- Offer a shorter or longer lyric span when the chosen span does not close cleanly on a lyric line.
