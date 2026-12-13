# Mr.G · GA-001 · Learn from Transcript

[Catalog](../../README.md) / Knowledge extraction / **v3.0.1** · [Download current ZIP](https://raw.githubusercontent.com/Mr-G-Labs/Mr.G-AI/main/downloads/learn-from-transcript.zip) · [All versions](../../ARCHIVE.md#ga-001)

Build or update a Claude skill from a spoken method. Read the source in its original language and request the output in your preferred language.

## Install

- **Claude.ai** — If your account supports custom skills, upload the linked ZIP in Skills. Start with pasted text or an attached transcript.
- **Claude Code** — Extract the ZIP into your project's `.claude/skills/` directory. Confirm that `.claude/skills/learn-from-transcript/SKILL.md` exists. Start a new session.

Use the skill ZIP above. GitHub’s automatic source archives contain the entire library.

## Choose your input

| Input | Requirements for local preparation |
| --- | --- |
| Pasted text | No local helper needed |
| TXT, SRT, VTT | Python 3.9+ |
| Public YouTube link | Python, Node.js, Playwright and Chromium with network access |
| Local audio or video | Python, FFmpeg, faster-whisper and a cached small model |

A link may fail if captions or the player are unavailable. Try **Show transcript** on YouTube and paste the text. The helper uses speech and text only. It cannot infer a demonstration shown only on screen.

## Try it

> Learn from this transcript. Build a skill that turns an interview into a short video outline. Cite the speaker’s rules, flag missing steps and test the result on a new topic.

> Update the attached skill using this second transcript. Keep the original intact and show which rules conflict before changing them.

Review the resulting rules and files before installing a generated skill. Automatic transcripts can mishear numbers and negations.

[Skill instructions](SKILL.md) · [Source acquisition](references/acquire.md) · [Build and verify](references/build.md) · [Attribution](NOTICE.md)

## Check your installation

Paste this fictional transcript into a new session and ask Claude to turn it into a reusable skill.

> Record the quote date. Follow up after two business days if the buyer has not replied. If the buyer opts out, stop immediately.

Test an opt-out first. The generated skill should stop without drafting a message. Then omit the quote date and ask for a calendar deadline. The skill should ask for the missing date.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Claude cannot find the skill | Check for an extra folder around the extracted skill and start a fresh session. |
| YouTube returns 403 or no captions | Use the publisher transcript or paste the text from Show transcript. |
| A timing gap is flagged | Compare the passage with the recording. Silence can also cause a gap. |
| Local audio processing fails | Confirm FFmpeg, faster-whisper and the cached small model are available to the same environment. |

Use a private working folder outside the repository. Review generated instructions before installing them. [License and attribution](NOTICE.md)
