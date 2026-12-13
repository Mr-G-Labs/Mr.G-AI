# Mr.G Labs · Claude Skills

Turn a tutorial or podcast into a reusable Claude skill. Learn from Transcript extracts the speaker’s decisions, exceptions and examples, then links each rule to the passage that supports it.

**[Download the current ZIP](https://raw.githubusercontent.com/Mr-G-Labs/Mr.G-AI/main/downloads/learn-from-transcript.zip)** · [Installation guide](skills/learn-from-transcript/) · [Version archive](ARCHIVE.md) · [Release notes](https://github.com/Mr-G-Labs/Mr.G-AI/releases)

## Skill catalog

| Reference | Skill | Current release | Inputs |
| --- | --- | --- | --- |
| GA-001 | [Learn from Transcript](skills/learn-from-transcript/) | [v3.0.1](https://github.com/Mr-G-Labs/Mr.G-AI/releases/tag/learn-from-transcript-v3.0.1) | YouTube captions, podcast transcripts, TXT, VTT, SRT and local recordings |

## Your first run

1. Upload the skill ZIP in Claude.ai if custom skills are available, or extract it into your project’s `.claude/skills/` folder for Claude Code.
2. Attach a transcript you have permission to use. Pasted text works without extra tools.
3. Ask Claude to generate a skill and test it on a new case.

> Turn this sales workshop into a follow-up skill. Cite the timing rules, preserve opt-out instructions and flag any missing conditions. Test it on an unanswered quote and a customer who declined further contact.

Expect a draft with required inputs, decision rules, references and test cases. Check numbers against the source before using the result. YouTube retrieval depends on accessible captions and [local prerequisites](skills/learn-from-transcript/README.md#choose-your-input). The skill uses speech and text and cannot interpret silent demonstrations.

## Share a version

For a channel description, share the [current guide](https://github.com/Mr-G-Labs/Mr.G-AI/tree/main/skills/learn-from-transcript). For a tutorial, cite **GA-001 v3.0.1** and copy the matching ZIP link from the [archive](ARCHIVE.md#ga-001). On GitHub, choose **Watch → Custom → Releases** for updates.

## License and support

Free for noncommercial use under [CC BY-NC 4.0](LICENSE). When sharing, credit [Mr.G](https://github.com/Mr-G-Labs), link the source and license, and identify any changes. Commercial use requires separate permission. Third-party tools and source material retain their own terms.

[Report a problem](https://github.com/Mr-G-Labs/Mr.G-AI/issues/new) with the skill ID, version, platform and a minimal example. Keep private transcripts, credentials and personal data out of public reports.
